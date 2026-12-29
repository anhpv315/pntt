"""Pha 2 - B16: tách / gộp thực thể đã duyệt (data/audit/curate.json), chạy SAU B14.

  python3 tools/pha2_b16_curate.py split|merge|cross|strip|va|hidden [--db PATH] [--write]

Không có --write: chạy trong transaction rồi rollback, chỉ in số liệu. Có --write: commit và (chỉ với DB chính)
cập nhật data/pha2/{char,ent}_redirects.json. Chạy lại được: id đã gộp thì chỉ đổi các dòng còn sót (vd sau B14 load).
Dòng đời khi gộp: giữ trọn bộ của id nhiều mốc nhất, chỉ thêm mốc của id khác nếu cách mọi mốc đã giữ > 1 chương.
"""
import json
import os
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIN = os.path.join(ROOT, 'data/pntt.db')
REFS = [('relations', 'source_id'), ('relations', 'target_id'), ('events', 'location_id'),
        ('event_participants', 'ref_id'), ('state_changes', 'entity_id'), ('state_changes', 'value_id'),
        ('transforms', 'subj_id'), ('transforms', 'rel_id'), ('appearances', 'ref_id'), ('appearance_parts', 'ref_id'),
        ('life_events', 'place_id'), ('life_looks', 'subj_id'), ('entities', 'parent_id')]


def is_char(i):
    return i[0] == 'c'


def tabs(i):
    return ('characters', 'character_names', 'character_mentions', 'char_id') if is_char(i) else \
        ('entities', 'entity_names', 'entity_mentions', 'entity_id')


def refresh(con, i, ro):
    """Tính lại first/last/n_batches từ lần nhắc."""
    main, _, men, col = tabs(i)
    ms = con.execute(f'SELECT batch, first_chapter FROM {men} WHERE {col}=?', (i,)).fetchall()
    rs = [ro[s] for _, s in ms if s in ro]
    if not rs:
        return
    con.execute(f'UPDATE {main} SET first_ro=?, last_ro=?, n_batches=? WHERE id=?',
                (min(rs), max(rs), len({b for b, _ in ms}), i))
    if is_char(i):
        con.execute('UPDATE characters SET n_mentions=? WHERE id=?', (len(ms), i))
        con.execute('UPDATE web_char SET first_ro=?, last_ro=?, n_mentions=? WHERE id=?', (min(rs), max(rs), len(ms), i))


def mention_desc(con, i):
    """Mô tả của lần nhắc đầu, lấy từ file trích xuất."""
    for b, n, fc in con.execute('SELECT batch, name, first_chapter FROM entity_mentions WHERE entity_id=? ORDER BY first_chapter', (i,)):
        p = os.path.join(ROOT, f'data/extract/{b}.json')
        d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
        for k in ('items', 'creatures', 'techniques'):
            for e in d.get(k, []):
                if (e.get('name') or '').strip() == n and e.get('first_chapter') == fc:
                    t = e.get('description') or e.get('effects') or e.get('abilities')
                    if t:
                        return t[:400]
    return ''


def resplit_life(con, s):
    """Đối tượng đã tách từ trước: B14 load nạp lại mốc dưới id gốc, chuyển lại sang id đã tách (G-112)."""
    src, seqs, new = s['from'], s['seqs'], s.get('to')
    main, _, men, col = tabs(src)
    if not new:
        ids = [r[0] for r in con.execute(f'SELECT id FROM {main} WHERE name=?', (s['name'],))]
        if len(ids) != 1:
            return f'KHÔNG CHUYỂN được mốc: {len(ids)} id tên {s["name"]}'
        new = ids[0]
    # như split gốc (theo lần nhắc gần nhất) nhưng giới hạn khoảng cách: file kết quả sinh SAU khi tách không được kéo đi.
    # Gốc đã bị gộp đi (hết lượt nhắc) thì không so được, chỉ chuyển mốc sát chương đã tách.
    rest = {r[0] for r in con.execute(f'SELECT DISTINCT first_chapter FROM {men} WHERE {col}=?', (src,))}
    far = 150 if rest else 3
    n = 0
    for rid, at in con.execute('SELECT rowid, at_seq FROM life_events WHERE subj_id=? AND at_seq IS NOT NULL', (src,)).fetchall():
        near = min(sorted(rest | set(seqs)), key=lambda x: abs(x - at))
        if near in seqs and abs(near - at) <= far:
            n += con.execute('UPDATE life_events SET subj_id=? WHERE rowid=?', (new, rid)).rowcount
    return f'chuyển {n} mốc {src} -> {new}'


def move_alias(con, src, new, items):
    """Chuyển (new) hoặc bỏ (new=None) tên gọi khác không có lần nhắc riêng: items = [tên | [tên, first_ro]]."""
    n = 0
    for x in items:
        nm, fro = (x, None) if isinstance(x, str) else x
        w, a = 'char_id=? AND name=?' + (' AND first_ro=?' if fro else ''), (src, nm) + ((fro,) if fro else ())
        if new:
            n += con.execute(f'UPDATE character_names SET char_id=? WHERE {w}', (new, *a)).rowcount
        else:
            n += con.execute(f'DELETE FROM character_names WHERE {w}', a).rowcount
    return n


def fix_name_ro(con, i, names, ro):
    """first_ro của tên (loại 'name') = lần nhắc sớm nhất còn lại của chính id này."""
    for nm in names:
        rs = [ro[r[0]] for r in con.execute('SELECT first_chapter FROM character_mentions WHERE char_id=? AND name=?', (i, nm)) if r[0] in ro]
        if rs:
            con.execute('UPDATE character_names SET first_ro=? WHERE char_id=? AND name=?', (min(rs), i, nm))


def split_names(con, s, ro):
    """Hai người chung chương/lô: tách theo tên lần nhắc (s['names']), bản ghi đi theo tên nguồn."""
    src, names = s['from'], s['names']
    q = ','.join('?' * len(names))
    if not con.execute(f'SELECT 1 FROM character_mentions WHERE char_id=? AND name IN ({q})', (src, *names)).fetchone():
        return 'đã tách'
    new = clone_char(con, src, s['name'])
    for t in ('character_mentions', 'character_profiles'):
        con.execute(f'UPDATE {t} SET char_id=? WHERE char_id=? AND name IN ({q})', (new, src, *names))
    move_alias(con, src, new, names + s.get('aliases', []))
    n = 0
    for t, c, k in (('state_changes', 'entity_id', 'entity'), ('state_changes', 'value_id', 'new_value'),
                    ('relations', 'source_id', 'source'), ('relations', 'target_id', 'target'), ('event_participants', 'ref_id', 'name')):
        n += con.execute(f'UPDATE {t} SET {c}=? WHERE {c}=? AND {k} IN ({q})', (new, src, *names)).rowcount
    finish(con, s, src, new, ro)
    return f'-> {new} (theo tên), {n} bản ghi chuyển theo'


def clone_char(con, src, name):
    n = con.execute("SELECT max(CAST(substr(id,2) AS INTEGER)) FROM characters WHERE id GLOB 'c[0-9]*'").fetchone()[0]
    new = f'c{n + 1:05d}'
    for t in ('characters', 'web_char'):
        cols = [r[1] for r in con.execute(f'PRAGMA table_info({t})')]
        con.execute(f"INSERT INTO {t} SELECT {','.join('?' if c == 'id' else c for c in cols)} FROM {t} WHERE id=?", (new, src))
        con.execute(f'UPDATE {t} SET name=? WHERE id=?', (name, new))
    con.execute('UPDATE web_char SET death_ro=NULL, death_note=NULL, death_low=0 WHERE id=?', (new,))
    return new


def finish(con, s, src, new, ro):
    for k, v in s.get('set', {}).items():       # thuộc tính của người tách ra (chủng tộc, giới...)
        for t in ('characters', 'web_char'):
            con.execute(f'UPDATE {t} SET {k}=? WHERE id=?', (v, new))
    if s.get('rename'):
        for t in ('characters', 'web_char'):
            con.execute(f'UPDATE {t} SET name=? WHERE id=?', (s['rename'], src))
    for i in (src, new):
        refresh(con, i, ro)


def strip(con, s, ro):
    """Gỡ/chuyển tên gọi khác gán nhầm; 'to_alias': hạ tên riêng xuống tên gọi khác (thân phận nhất thời);
    'death': null = xoá thông tin tử vong gán nhầm, {seq, note} = ghi chương chết."""
    n = move_alias(con, s['from'], s.get('to'), s.get('aliases', []))
    for nm in s.get('to_alias', []):
        n += con.execute("UPDATE character_names SET kind='alias' WHERE char_id=? AND name=?", (s['from'], nm)).rowcount
    if 'death' in s:
        d = s['death'] or {}
        con.execute('UPDATE web_char SET death_ro=?, death_note=?, death_low=0 WHERE id=?',
                    (ro[d['seq']] if d else None, d.get('note'), s['from']))
    return f"{s['from']}: {n} tên"


def add_relations(con, rows, ro):
    """Quan hệ thêm tay (batch='tay'): xoá rồi nạp lại nên chạy lại được."""
    con.execute("DELETE FROM relations WHERE batch='tay'")
    for r in rows:
        nm = [con.execute('SELECT name FROM characters WHERE id=? UNION SELECT name FROM entities WHERE id=?', (r[k],) * 2).fetchone()[0]
              for k in ('source_id', 'target_id')]
        con.execute('INSERT INTO relations(batch, source, source_id, relation, rel_group, target, target_id, start_seq, start_ro, note, quote, kind) '
                    "VALUES('tay',?,?,?,?,?,?,?,?,?,?,?)", (nm[0], r['source_id'], r['relation'], r['rel_group'], nm[1], r['target_id'],
                                                         r['seq'], ro[r['seq']], r.get('note', ''), r.get('quote', ''), r['kind']))
    return len(rows)


def fix_relations(con, rows):
    """G-055: quan hệ ghi 'khác' hoặc ngược chiều -> đúng vai trò (data/audit/relations_fix.json). Đã áp thì không khớp nữa."""
    n = 0
    for b, s, t, seq, old, note, rel, g in rows:
        n += con.execute('UPDATE relations SET relation=?, rel_group=? WHERE batch=? AND source=? AND target=? AND start_seq=? '
                         'AND relation=? AND note=?', (rel, g, b, s, t, seq, old, note)).rowcount
    return n


def add_looks(con, rows, ro):
    """Ngoại hình thêm tay (G-076): {id, seq, parts [[lời, khía cạnh]], quote}. Xoá rồi nạp lại nên chạy lại được."""
    con.execute("DELETE FROM appearance_parts WHERE (ref_id, src) IN (SELECT ref_id, text FROM appearances WHERE source='tay')")
    con.execute("DELETE FROM appearances WHERE source='tay'")
    for x in rows:
        src = '; '.join(t for t, _ in x['parts'])
        con.execute("INSERT INTO appearances VALUES(?,?,?,'tay')", (x['id'], ro[x['seq']], src))
        con.executemany("INSERT INTO appearance_parts VALUES(?,?,?,?,?,?,'base')",
                        [(x['id'], ro[x['seq']], src, k, t, a) for k, (t, a) in enumerate(x['parts'])])
    return len(rows)


def fix_looks(con, rows):
    """Chốt tay ngoại hình sau khi gộp: [id, ro, text cũ, text mới | null = bỏ, kind]. Đã áp thì không khớp nữa."""
    n = 0
    for i, r, old, new, kind in rows:
        w = 'WHERE ref_id=? AND ro=? AND text=?'
        n += (con.execute(f'UPDATE appearance_parts SET text=?, kind=? {w}', (new, kind, i, r, old)) if new else
              con.execute(f'DELETE FROM appearance_parts {w}', (i, r, old))).rowcount
    return n


def va(con, s, ro):
    """Sửa lẻ, chạy lại được: bo_nhac [id, [seq]] (lần nhắc của vật khác) · ten [id, tên] · them_ten [id, tên]
    · bo_chu [id, chủ] · bo_moc [id, at_seq, type] · loai_moc [id, at_seq, type cũ, type mới] · mo_ta [id, lời] · bo_transform [id, seq] · ckind [id, nhóm]."""
    out = {}
    for k, rows in s.items():
        n = 0
        for i, *a in rows:
            main, nam, men, col = tabs(i)
            if k == 'bo_nhac':
                q = ','.join('?' * len(a[0]))
                n += con.execute(f'DELETE FROM {men} WHERE {col}=? AND first_chapter IN ({q})', (i, *a[0])).rowcount
                if con.execute(f'SELECT 1 FROM {men} WHERE {col}=?', (i,)).fetchone():
                    refresh(con, i, ro)
            elif k == 'ten':
                for t in [main] + (['web_char'] if is_char(i) else []):
                    n += con.execute(f'UPDATE {t} SET name=? WHERE id=? AND name<>?', (a[0], i, a[0])).rowcount
            elif k == 'them_ten':  # thực thể: khoá tìm kiếm lấy như tên sẵn có
                if not con.execute(f'SELECT 1 FROM {nam} WHERE {col}=? AND name=?', (i, a[0])).fetchone():
                    n += con.execute(f'INSERT INTO {nam}({col}, etype, name, key) SELECT id, etype, ?, ? FROM entities WHERE id=?',
                                     (a[0], a[1], i)).rowcount
            elif k == 'bo_chu':
                r = con.execute('SELECT extra, extra_ro FROM entities WHERE id=?', (i,)).fetchone()
                if r and f'owner:{a[0]}' in (r[0] or '').split('|'):
                    d = json.loads(r[1] or '{}')
                    d.pop(f'owner:{a[0]}', None)
                    n += con.execute('UPDATE entities SET extra=?, extra_ro=? WHERE id=?',
                                     ('|'.join(x for x in r[0].split('|') if x != f'owner:{a[0]}'), json.dumps(d, ensure_ascii=False), i)).rowcount
            elif k == 'bo_moc':
                n += con.execute('DELETE FROM life_events WHERE subj_id=? AND at_seq IS ? AND type=?', (i, *a)).rowcount
            elif k == 'loai_moc':
                n += con.execute('UPDATE life_events SET type=? WHERE subj_id=? AND at_seq=? AND type=?', (a[2], i, a[0], a[1])).rowcount
            elif k == 'mo_ta':
                n += con.execute('UPDATE entities SET description=? WHERE id=? AND description<>?', (a[0], i, a[0])).rowcount
            elif k == 'ckind':  # nhóm linh thú ghi sai ở bảng phân loại
                n += con.execute('UPDATE entity_class SET ckind=?, note=NULL WHERE entity_id=? AND ckind<>?', (a[0], i, a[0])).rowcount
            elif k == 'bo_transform':
                n += con.execute('DELETE FROM transforms WHERE subj_id=? AND seq=?', (i, a[0])).rowcount
            else:
                raise SystemExit(f'va: không hiểu {k}')
        out[k] = n
    return out


def split(con, s, ro):
    if s.get('names'):
        return split_names(con, s, ro)
    src, seqs = s['from'], s['seqs']
    main, nam, men, col = tabs(src)
    q = ','.join('?' * len(seqs))
    moved = con.execute(f'SELECT DISTINCT name FROM {men} WHERE {col}=? AND first_chapter IN ({q})', (src, *seqs)).fetchall()
    if not moved:
        return 'đã tách; ' + resplit_life(con, s)
    allm = [r[0] for r in con.execute(f'SELECT DISTINCT first_chapter FROM {men} WHERE {col}=?', (src,))]
    batches = [r[0] for r in con.execute(f'SELECT DISTINCT batch FROM {men} WHERE {col}=? AND first_chapter IN ({q})', (src, *seqs))]
    new = s.get('to')
    if not new:
        n = con.execute(f"SELECT max(CAST(substr(id,2) AS INTEGER)) FROM {main} WHERE id GLOB ?", (src[0] + '[0-9]*',)).fetchone()[0]
        new = f'{src[0]}{n + 1:05d}'
        for t in [main] + (['web_char'] if is_char(src) else ['entity_class']):
            k = 'entity_id' if t == 'entity_class' else 'id'
            cols = [r[1] for r in con.execute(f'PRAGMA table_info({t})')]
            con.execute(f"INSERT INTO {t} SELECT {','.join('?' if c == k else c for c in cols)} FROM {t} WHERE {k}=?", (new, src))
        con.execute(f'UPDATE {main} SET name=? WHERE id=?', (s['name'], new))
        if is_char(src):
            con.execute('UPDATE web_char SET name=? WHERE id=?', (s['name'], new))
        else:  # mô tả/chủ của thực thể gốc không chắc thuộc phần tách
            con.execute("UPDATE entities SET description='', extra='', extra_ro='{}' WHERE id=?", (new,))
    con.execute(f'UPDATE {men} SET {col}=? WHERE {col}=? AND first_chapter IN ({q})', (new, src, *seqs))
    if is_char(src):
        con.execute(f"UPDATE character_profiles SET char_id=? WHERE char_id=? AND batch IN ({','.join('?' * len(batches))})",
                    (new, src, *batches))
    ncols = [r[1] for r in con.execute(f'PRAGMA table_info({nam})')]
    cut = min((ro[x] for x in seqs if x in ro), default=0)
    for (nm,) in moved:
        con.execute(f"INSERT INTO {nam} SELECT {','.join('?' if c == col else c for c in ncols)} FROM {nam} WHERE {col}=? AND name=?",
                    (new, src, nm))
        if not con.execute(f'SELECT 1 FROM {men} WHERE {col}=? AND name=?', (src, nm)).fetchone():
            # s['v'] >= 2: giữ tên gọi khác mà gốc đã có từ trước phần tách
            keep = " AND NOT (kind='alias' AND first_ro<?)" if s.get('v') else ''
            con.execute(f'DELETE FROM {nam} WHERE {col}=? AND name=?{keep}', (src, nm, cut) if keep else (src, nm))
    if s.get('v'):
        move_alias(con, src, new, s.get('aliases', []))
        for i in (src, new):
            fix_name_ro(con, i, [r[0] for r in moved], ro)
        if not s.get('to'):
            con.execute('UPDATE web_char SET death_ro=NULL, death_note=NULL, death_low=0 WHERE id=?', (new,))
    # bản ghi của cùng lô trích xuất đi theo lần nhắc
    left = {r[0] for r in con.execute(f'SELECT batch FROM {men} WHERE {col}=?', (src,))}
    n = 0
    for b in batches:
        if b in left:
            continue
        for t, c in (('state_changes', 'entity_id'), ('state_changes', 'value_id'), ('relations', 'source_id'), ('relations', 'target_id')):
            n += con.execute(f'UPDATE {t} SET {c}=? WHERE {c}=? AND batch=?', (new, src, b)).rowcount
        n += con.execute('UPDATE event_participants SET ref_id=? WHERE ref_id=? AND event_id IN (SELECT id FROM events WHERE batch=?)',
                         (new, src, b)).rowcount
    for rid, at in con.execute('SELECT rowid, at_seq FROM life_events WHERE subj_id=? AND at_seq IS NOT NULL', (src,)).fetchall():
        if min(allm, key=lambda x: abs(x - at)) in seqs:  # mốc đi theo lần nhắc gần nhất
            n += con.execute('UPDATE life_events SET subj_id=? WHERE rowid=?', (new, rid)).rowcount
    if not is_char(new) and not s.get('to'):
        con.execute('UPDATE entities SET description=? WHERE id=?', (mention_desc(con, new), new))
    if s.get('rename'):
        con.execute(f'UPDATE {main} SET name=? WHERE id=?', (s['rename'], src))
    if s.get('v'):
        finish(con, s, src, new, ro)
    for i in (src, new):
        refresh(con, i, ro)
    return f'-> {new}, {n} bản ghi chuyển theo'


def merge(con, m, ro, red):
    keep, olds = m['keep'], m['from']
    okeep = keep   # dòng đời gộp theo keep GỐC rồi để bước cross chuyển tiếp: chạy lại sau load cho đúng thứ tự đã duyệt
    while True:  # keep đã gộp tiếp sang id khác (cross) -> theo redirect
        n = con.execute('SELECT new_id FROM ent_redirect WHERE old_id=? UNION SELECT new_id FROM char_redirect WHERE old_id=?',
                        (keep, keep)).fetchone()
        if not n:
            break
        keep = n[0]
    olds = [o for o in olds if o != keep]
    ids = [okeep] + [o for o in olds if o != okeep]
    # dòng đời
    by = {i: con.execute('SELECT rowid, at_seq FROM life_events WHERE subj_id=?', (i,)).fetchall() for i in ids}
    order = sorted(ids, key=lambda i: -len(by[i]))
    kept, drop = [], []
    for k, i in enumerate(order):
        add = []
        for rid, at in by[i]:
            if k and (at is None or any(abs(at - x) <= 1 for x in kept)):
                drop.append(rid)
            elif at is not None:
                add.append(at)
        kept += add
    con.executemany('DELETE FROM life_events WHERE rowid=?', [(r,) for r in drop])
    kt, kn, km, kc = tabs(keep)
    if not con.execute(f'SELECT 1 FROM {kt} WHERE id=?', (keep,)).fetchone():
        raise SystemExit(f'không có {keep}')
    for o in olds:
        con.execute('UPDATE life_events SET subj_id=? WHERE subj_id=?', (okeep, o))
        for t, c in REFS:
            con.execute(f'UPDATE {t} SET {c}=? WHERE {c}=?', (keep, o))
        con.execute('UPDATE OR IGNORE transform_start SET subj_id=? WHERE subj_id=?', (keep, o))
        con.execute('DELETE FROM transform_start WHERE subj_id=?', (o,))
        ot, on, om, oc = tabs(o)
        if not con.execute(f'SELECT 1 FROM {ot} WHERE id=?', (o,)).fetchone():
            continue  # đã gộp từ lần trước
        con.execute(f'INSERT INTO {km} SELECT ?, batch, name, first_chapter FROM {om} WHERE {oc}=?', (keep, o))
        if is_char(keep) and is_char(o):
            con.execute('UPDATE character_names SET char_id=? WHERE char_id=?', (keep, o))
            con.execute('UPDATE character_profiles SET char_id=? WHERE char_id=?', (keep, o))
        elif is_char(keep):
            f = con.execute('SELECT first_ro FROM entities WHERE id=?', (o,)).fetchone()
            con.execute("INSERT INTO character_names SELECT ?, name, key, 'alias', ? FROM entity_names WHERE entity_id=?",
                        (keep, f and f[0], o))
        else:
            et = con.execute('SELECT etype FROM entities WHERE id=?', (keep,)).fetchone()[0]
            con.execute(f'INSERT INTO entity_names SELECT ?, ?, name, key FROM {on} WHERE {oc}=?', (keep, et, o))
        con.execute(f'DELETE FROM {on} WHERE {oc}=?', (o,))
        con.execute(f'DELETE FROM {om} WHERE {oc}=?', (o,))
        if is_char(o):
            con.execute('DELETE FROM character_profiles WHERE char_id=?', (o,))
            d = con.execute('SELECT death_ro, death_note, death_low FROM web_char WHERE id=? AND death_ro IS NOT NULL', (o,)).fetchone()
            if d and is_char(keep):  # giữ thông tin tử vong của id bị gộp
                con.execute('UPDATE web_char SET death_ro=?, death_note=?, death_low=? WHERE id=? AND death_ro IS NULL', (*d, keep))
            con.execute('DELETE FROM web_char WHERE id=?', (o,))
        else:
            con.execute('DELETE FROM entity_class WHERE entity_id=?', (o,))
        con.execute(f'DELETE FROM {ot} WHERE id=?', (o,))
        t = 'char_redirect' if is_char(o) else 'ent_redirect'
        con.execute(f'UPDATE {t} SET new_id=? WHERE new_id=?', (keep, o))
        con.execute(f'INSERT OR REPLACE INTO {t} VALUES(?,?)', (o, keep))
    if is_char(keep):  # tên trùng giữa các id: giữ mốc lộ sớm nhất
        con.execute('UPDATE character_names SET first_ro=(SELECT min(x.first_ro) FROM character_names x WHERE x.char_id=character_names.char_id '
                    'AND x.name=character_names.name) WHERE char_id=?', (keep,))
    con.execute(f'DELETE FROM {kn} WHERE {kc}=? AND rowid NOT IN (SELECT min(rowid) FROM {kn} WHERE {kc}=? GROUP BY name)', (keep, keep))
    con.execute('DELETE FROM appearance_parts WHERE ref_id=? AND rowid NOT IN (SELECT min(rowid) FROM appearance_parts '
                'WHERE ref_id=? GROUP BY ro, text, aspect)', (keep, keep))
    con.execute('DELETE FROM transforms WHERE subj_id=? AND rowid NOT IN (SELECT min(rowid) FROM transforms '
                'WHERE subj_id=? GROUP BY seq, kind)', (keep, keep))
    for k, (rid,) in enumerate(con.execute('SELECT rowid FROM transforms WHERE subj_id=? ORDER BY ro, ord', (keep,)).fetchall()):
        con.execute('UPDATE transforms SET ord=? WHERE rowid=?', (k, rid))
    con.execute('DELETE FROM relations WHERE source_id=? AND target_id=?', (keep, keep))
    if m.get('named'):  # nhân vật có tên riêng bị gắn nhầm generic -> tạo trang
        con.execute("UPDATE characters SET flags=trim(replace(flags,'generic',''),',') WHERE id=?", (keep,))
        con.execute('INSERT OR IGNORE INTO web_char SELECT id, name, first_ro, last_ro, n_mentions, gender, race, flags, ?, ?, 0 '
                    'FROM characters WHERE id=?', (ro.get(m.get('death_seq')), m.get('death_note'), keep))
    refresh(con, keep, ro)
    if m.get('name'):
        con.execute(f'UPDATE {kt} SET name=? WHERE id=?', (m['name'], keep))
        if is_char(keep):
            con.execute('UPDATE web_char SET name=? WHERE id=?', (m['name'], keep))
            if m.get('tim'):  # tên mới do user đặt, chưa có trong truyện: thêm vào tên gọi để tìm kiếm ra
                con.execute("INSERT INTO character_names SELECT id, name, ?, 'name', first_ro FROM characters WHERE id=? "
                            'AND NOT EXISTS (SELECT 1 FROM character_names x WHERE x.char_id=characters.id AND x.name=characters.name)', (m['name'].lower(), keep))
    n = con.execute('SELECT count(*) FROM life_events WHERE subj_id=?', (keep,)).fetchone()[0]
    return f"{keep} <- {','.join(olds)} | dòng đời {'+'.join(str(len(by[i])) for i in ids)} -> {n}"


def main():
    cmd = sys.argv[1]
    db = sys.argv[sys.argv.index('--db') + 1] if '--db' in sys.argv else MAIN
    write = '--write' in sys.argv
    spec = json.load(open(os.path.join(ROOT, 'data/audit/curate.json'), encoding='utf-8'))
    con = sqlite3.connect(db)
    ro = dict(con.execute('SELECT seq, read_order FROM chapters'))
    before = con.execute('SELECT count(*) FROM life_events').fetchone()[0]
    if cmd == 'hidden':  # ẩn khỏi danh sách + tìm kiếm (web/db.py Meta.hidden); trang vẫn mở được từ liên kết
        for i in spec['hidden']:
            r = con.execute('SELECT flags FROM entities WHERE id=?', (i,)).fetchone()
            if not r:
                print('không có', i)
            elif 'hidden' not in (r[0] or ''):
                con.execute('UPDATE entities SET flags=? WHERE id=?', (','.join(x for x in (r[0], 'hidden') if x), i))
        for i, t in spec.get('retype', {}).items():
            con.execute('UPDATE entities SET type=? WHERE id=?', (t, i))
        for i, g in spec.get('gender', {}).items():   # giới tính sai trong DB, sửa theo chương gốc
            for t in ('characters', 'web_char'):
                con.execute(f'UPDATE {t} SET gender=? WHERE id=?', (g, i))
        for i in spec.get('not_char', {}):            # không phải nhân vật (vd người dịch): gỡ khỏi danh sách web
            con.execute('DELETE FROM web_char WHERE id=?', (i,))
        for i, b, r, d in spec.get('profiles', []):   # mô tả kể trước chuyện xảy ra sau: lùi mốc hiện, viết lại lời
            con.execute('UPDATE character_profiles SET ro=?, description=? WHERE char_id=? AND batch=?', (r, d, i, b))
        for i, r, a, old, new in spec.get('states', []):  # sửa giá trị trạng thái
            con.execute('UPDATE state_changes SET new_value=? WHERE entity_id=? AND ro=? AND attribute=? AND new_value=?', (new, i, r, a, old))
        con.execute("DELETE FROM state_changes WHERE batch='tay'")
        for x in spec.get('states_add', []):
            con.execute("INSERT INTO state_changes(batch, entity, entity_type, entity_id, attribute, new_value, seq, ro, quote, kind, value_id) "
                        "SELECT 'tay', name, 'character', id, ?, ?, ?, ?, ?, 'explicit', ? FROM characters WHERE id=?",
                        (x['attribute'], x['value'], x['seq'], ro[x['seq']], x['quote'], x.get('value_id'), x['id']))
        rf = json.load(open(os.path.join(ROOT, 'data/audit/relations_fix.json'), encoding='utf-8'))
        print('quan hệ sửa vai trò:', fix_relations(con, rf['fix']))
        print('quan hệ thêm tay:', add_relations(con, spec.get('relations_add', []) + rf['add'], ro),
              '| ngoại hình chốt tay:', fix_looks(con, spec.get('looks', [])),
              '| ngoại hình thêm tay:', add_looks(con, spec.get('looks_add', []), ro))
        print('đang ẩn:', con.execute("SELECT count(*) FROM entities WHERE flags LIKE '%hidden%'").fetchone()[0])
    if cmd == 'va':
        print('sửa lẻ:', va(con, spec.get('va', {}), ro))
    for x in spec[cmd] if cmd not in ('hidden', 'va') else []:
        print(x['code'], split(con, x, ro) if cmd == 'split' else strip(con, x, ro) if cmd == 'strip' else merge(con, x, ro, None))
    # không để id mồ côi
    ok = {r[0] for r in con.execute('SELECT id FROM entities UNION ALL SELECT id FROM characters')}
    for t, c in REFS + [('life_events', 'subj_id'), ('entity_names', 'entity_id'), ('character_names', 'char_id')]:
        bad = {r[0] for r in con.execute(f"SELECT DISTINCT {c} FROM {t} WHERE {c} GLOB '[cxitlf][0-9]*'")} - ok
        if bad:
            print('MỒ CÔI', t, c, len(bad), sorted(bad)[:5])
    print('mốc:', before, '->', con.execute('SELECT count(*) FROM life_events').fetchone()[0], '| GHI' if write else '| chạy thử')
    if not write:
        con.rollback()
        return
    con.commit()
    if os.path.abspath(db) == MAIN:
        for t, f in (('char_redirect', 'char_redirects.json'), ('ent_redirect', 'ent_redirects.json')):
            p = os.path.join(ROOT, 'data/pha2', f)
            d = json.load(open(p, encoding='utf-8'))
            d['redirects'] = dict(con.execute(f'SELECT old_id, new_id FROM {t} ORDER BY old_id'))
            with open(p, 'w', encoding='utf-8') as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
