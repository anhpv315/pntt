"""Pha 2 - B12: tách và gắn nhãn mô tả ngoại hình để web ghép ngoại hình tổng hợp theo mốc đọc.

Nguồn: character_profiles.appearance (Pha 1, nhân vật) + appearances.text (B10, nhân vật lẫn thực thể).
Mỗi mô tả (khác nhau theo fold) được subagent tách thành các mệnh đề, mỗi mệnh đề có:
  a (khía cạnh): dang | mat | da | mat2 | toc | y | khi | than | khac
      dang = tuổi, giới, vóc dáng, chiều cao;  mat = gương mặt, tướng mạo, râu;  da = làn da;
      mat2 = đôi mắt, ánh mắt;  toc = tóc;  y = y phục, trang sức, đồ mang theo;  khi = khí chất, thần thái;
      than = hình dạng/thân thể/màu sắc/kích thước (thú, vật, dị tộc: sừng, cánh, vảy...);  khac = còn lại
  k (loại):  base   = đặc điểm thường thấy / dạng thật ở lúc đó
             change = biến đổi lâu dài (già đi, mất tay, tiến hoá, đoạt xá thân mới, hoá hình lâu dài)
             temp   = tạm thời (biến thân, hoá thân chốc lát, pháp tướng, cải trang, dịch dung, che mặt,
                      "khi thi triển...", "có thể biến...", đang bị thương)
  t: lời của mệnh đề (cắt từ câu gốc, không thêm thông tin)
Mệnh đề không phải ngoại hình thì bỏ.

Chạy:
  python tools/pha2_b12_looks.py tasks [số_lô]   -> data/audit/b12/task_NN.json (chỉ mô tả chưa có kết quả)
  python tools/pha2_b12_looks.py load            -> kiểm tra data/audit/b12/result_*.json, nạp bảng appearance_parts
                                                    (rồi tự áp bản sửa G-118)
  python tools/pha2_b12_looks.py fixes           -> áp data/audit/looks/look_fixes.json (G-118) lên appearance_parts
Kết quả khoá theo fold(mô tả) nên chạy lại B3/B10 không mất nhãn.
"""
import glob
import json
import os
import sqlite3
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.environ.get('PNTT_DB') or os.path.join(ROOT, 'data/pntt.db')
OUT = os.path.join(ROOT, 'data/audit/b12')
ASPECTS = ('dang', 'mat', 'da', 'mat2', 'toc', 'y', 'khi', 'than', 'khac')
KINDS = ('base', 'change', 'temp')


def fold(s):
    s = (s or '').replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    return ' '.join(unicodedata.normalize('NFC', s).lower().split()).strip(' .;,')


def sources(con):
    """[(ref_id, ro, text)] mọi mô tả ngoại hình."""
    rows = [tuple(r) for r in con.execute(
        "SELECT char_id, ro, appearance FROM character_profiles WHERE appearance<>''")]
    if con.execute("SELECT 1 FROM sqlite_master WHERE name='appearances'").fetchone():
        rows += [tuple(r) for r in con.execute("SELECT ref_id, ro, text FROM appearances WHERE text<>''")]
    return [(a, b, t.strip()) for a, b, t in rows if t and t.strip()]


def results():
    out = {}
    for p in sorted(glob.glob(os.path.join(OUT, 'result_*.json'))):
        with open(p, encoding='utf-8') as f:
            for r in json.load(f):
                out[r['key']] = r.get('parts') or []
    return out


def tasks(n_batches):
    con = sqlite3.connect(DB)
    names = {r[0]: (r[1], 'nhân vật') for r in con.execute("SELECT id, name FROM characters")}
    names.update({r[0]: (r[1], r[2]) for r in con.execute("SELECT id, name, etype FROM entities")})
    done = results()
    items = {}
    for ref, _ro, t in sources(con):
        k = fold(t)
        if k and k not in done and k not in items:
            nm, kind = names.get(ref, ('?', '?'))
            items[k] = {'key': k, 'who': f'{nm} ({kind})', 'text': t}
    items = list(items.values())
    os.makedirs(OUT, exist_ok=True)
    size = -(-len(items) // n_batches) if items else 0
    for i in range(n_batches):
        part = items[i * size:(i + 1) * size]
        if part:
            with open(os.path.join(OUT, f'task_{i + 1:02d}.json'), 'w', encoding='utf-8') as f:
                json.dump(part, f, ensure_ascii=False, indent=0)
    print(f'{len(items)} mô tả chưa làm -> {n_batches} lô ~{size}')


def load():
    con = sqlite3.connect(DB)
    res = results()
    bad, miss = [], 0
    for k, parts in res.items():
        for p in parts:
            if p.get('a') not in ASPECTS or p.get('k') not in KINDS or not (p.get('t') or '').strip():
                bad.append((k, p))
    con.executescript("""
    DROP TABLE IF EXISTS appearance_parts;
    CREATE TABLE appearance_parts(ref_id TEXT, ro INTEGER, src TEXT, ord INTEGER, text TEXT, aspect TEXT, kind TEXT);
    CREATE INDEX appearance_parts_ref ON appearance_parts(ref_id, ro);
    """)
    rows = []
    for ref, ro, t in sources(con):
        parts = res.get(fold(t))
        if parts is None:
            miss += 1
            continue
        for i, p in enumerate(parts):
            if p.get('a') in ASPECTS and p.get('k') in KINDS and (p.get('t') or '').strip():
                rows.append((ref, ro, t, i, p['t'].strip(), p['a'], p['k']))
    con.executemany("INSERT INTO appearance_parts VALUES(?,?,?,?,?,?,?)", rows)
    con.commit()
    from collections import Counter
    print(f'kết quả {len(res)} mô tả; mệnh đề nạp {len(rows)}; mô tả chưa có kết quả {miss}; mệnh đề lỗi {len(bad)}')
    print('khía cạnh:', Counter(r[5] for r in rows).most_common())
    print('loại:', Counter(r[6] for r in rows).most_common())
    for k, p in bad[:10]:
        print('  lỗi:', k[:60], p)
    apply_fixes(con)


FIXES = os.path.join(ROOT, 'data/audit/looks/look_fixes.json')


def apply_fixes(con):
    """G-118: áp bản sửa sau rà chương gốc. Khoá (char, ro, fold(src), ord); char có thể đã gộp (char_redirect).
    sua_ro: đổi ro | sua: đổi lời (+ro) | xoa: bỏ | chuyen: sang target_id (không rõ người thì bỏ).
    Mô tả gốc mà mọi mệnh đề đã bị chuyển/xoá ghi vào look_src_hidden (web không hiện ở 'mô tả gốc')."""
    if not os.path.exists(FIXES):
        return
    fx = json.load(open(FIXES, encoding='utf-8'))['fixes']
    red = {}
    if con.execute("SELECT 1 FROM sqlite_master WHERE name='char_redirect'").fetchone():
        red = dict(con.execute('SELECT old_id, new_id FROM char_redirect'))
    alias = {}
    for o, n in red.items():
        alias.setdefault(n, set()).add(o)
    rows = {}
    for rid, ref, ro, src, o in con.execute('SELECT rowid, ref_id, ro, src, ord FROM appearance_parts'):
        rows.setdefault((red.get(ref, ref), ro, fold(src), o), []).append(rid)
    res = results()
    before = {(red.get(r, r), fold(t)) for r, _, t in sources(con) if res.get(fold(t))}
    from collections import Counter
    cnt, miss = Counter(), 0
    for f in fx:
        ids = rows.get((red.get(f['char'], f['char']), f['ro'], fold(f['src']), f['ord']))
        if not ids:         # nhân vật đã tách (B16): mô tả nằm dưới id mới, nhận nếu chỉ 1 người có đúng câu tả này
            own = {k[0] for k in rows if k[1:] == (f['ro'], fold(f['src']), f['ord'])}
            ids = rows[(own.pop(), f['ro'], fold(f['src']), f['ord'])] if len(own) == 1 else None
        if not ids:
            miss += 1
            continue
        a = f['action']
        q = ','.join('?' * len(ids))
        if a == 'sua_ro':
            con.execute(f'UPDATE appearance_parts SET ro=? WHERE rowid IN ({q})', (f['new_ro'], *ids))
        elif a == 'sua':
            con.execute(f'UPDATE appearance_parts SET text=?, ro=coalesce(?, ro) WHERE rowid IN ({q})',
                        (f['new_text'], f.get('new_ro'), *ids))
        elif a == 'chuyen' and f.get('target_id'):
            con.execute(f'UPDATE appearance_parts SET ref_id=?, ro=coalesce(?, ro) WHERE rowid IN ({q})',
                        (red.get(f['target_id'], f['target_id']), f.get('new_ro'), *ids))
        elif a in ('xoa', 'chuyen'):
            con.execute(f'DELETE FROM appearance_parts WHERE rowid IN ({q})', ids)
        else:
            continue
        if f.get('new_kind'):
            con.execute(f'UPDATE appearance_parts SET kind=? WHERE rowid IN ({q})', (f['new_kind'], *ids))
        cnt[a if a != 'chuyen' or f.get('target_id') else 'chuyen_bo'] += 1
    after = {(red.get(r, r), fold(s)) for r, s in con.execute('SELECT DISTINCT ref_id, src FROM appearance_parts')}
    con.executescript('DROP TABLE IF EXISTS look_src_hidden; CREATE TABLE look_src_hidden(ref_id TEXT, fsrc TEXT);')
    hid = sorted(before - after)
    con.executemany('INSERT INTO look_src_hidden VALUES(?,?)', hid)
    con.commit()
    print(f'G-118 look_fixes: {dict(cnt)}; không khớp {miss}; mô tả gốc ẩn {len(hid)}')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'tasks':
        tasks(int(sys.argv[2]) if len(sys.argv) > 2 else 6)
    elif cmd == 'load':
        load()
    elif cmd == 'fixes':
        apply_fixes(sqlite3.connect(DB))
    else:
        print(__doc__)
