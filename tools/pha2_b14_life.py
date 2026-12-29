"""Pha 2 - B14: Dòng đời (tiểu sử theo thời gian) của nhân vật / linh thú-linh trùng / bảo vật.

Khác B13 (chỉ biến đổi lâu dài): B14 dựng các mốc đời — kiếp trước / bản thể trước khi gặp Hàn Lập, xuất thân,
địa điểm, cảnh giới, thế lực, danh xưng, biến đổi, sự kiện lớn, kết cục — mỗi mốc có chương xảy ra (`at`, hoặc
`pre` = trước truyện) và chương TIẾT LỘ (`reveal`, để chống spoiler).

  python tools/pha2_b14_life.py tasks   -> data/audit/b14/task_*.json (đợt thử: Hàn Lập 4 phần, Ngân Nguyệt, Phệ Kim Trùng)
  python tools/pha2_b14_life.py tier D1 [list|N] -> task_D1_<id>.json (D1 >=20 lô | D2 10-19 | D3 5-9 | D4 2-4; N = chỉ N đối tượng đầu)
  python tools/pha2_b14_life.py load    -> kiểm tra data/audit/b14/result_*.json, nạp bảng life_events

Gợi ý trong task (dựng từ DB, có thể sai, subagent phải đối chiếu văn bản): tên gọi + chương đầu, cảnh giới đáng tin,
thế lực, địa điểm theo arc, các chương tóm tắt có nhắc, giai đoạn B13 đã có.
"""
import glob
import json
import os
import re
import sqlite3
import subprocess
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'data/pntt.db')
OUT = os.path.join(ROOT, 'data/audit/b14')
TYPES = ('kiep_truoc', 'xuat_than', 'dia_diem', 'canh_gioi', 'the_luc', 'danh_xung', 'bien_doi', 'su_kien', 'ket_cuc')

PILOT = [
    # (tên file, id, các id liên quan gộp vào cùng dòng đời, các arc (ord) phụ trách, ghi chú)
    ('task_01.json', 'c00001', [], [1, 2], 'Hàn Lập phần 1/4'),
    ('task_02.json', 'c00001', [], [3, 4], 'Hàn Lập phần 2/4'),
    ('task_03.json', 'c00001', [], [5, 6, 7], 'Hàn Lập phần 3/4'),
    ('task_04.json', 'c00001', [], [8, 9, 10], 'Hàn Lập phần 4/4'),
    ('task_05.json', 'c00002', [], list(range(1, 11)), 'Ngân Nguyệt: toàn truyện, gồm kiếp trước'),
    ('task_06.json', 'x00001', ['x00005', 'x00395', 'x00420', 'x00859', 'x00967'], list(range(1, 11)),
     'Phệ Kim Trùng (đàn của Hàn Lập): toàn truyện, gồm nguồn gốc và lúc thành thục'),
]


def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def tasks(entries=None):
    con = connect()
    arcs = {r['ord']: dict(r) for r in con.execute("SELECT * FROM arcs")}
    arc_seq = defaultdict(list)
    for r in con.execute("SELECT seq, a.ord FROM chapters c JOIN arcs a ON a.id = c.arc_id"):
        arc_seq[r['ord']].append(r['seq'])
    summ = {r['seq']: r['summary'] or '' for r in con.execute("SELECT seq, summary FROM chapter_summaries")}
    b13 = defaultdict(list)
    if con.execute("SELECT 1 FROM sqlite_master WHERE name='transforms'").fetchone():
        for r in con.execute("SELECT * FROM transforms ORDER BY seq"):
            b13[r['subj_id']].append({'seq': r['seq'], 'kind': r['kind'], 'form': r['form'], 'desc': r['descr']})
    os.makedirs(OUT, exist_ok=True)
    for fname, sid, rel, ords, note in (entries or PILOT):
        ids = [sid] + rel
        seqs = sorted(s for o in ords for s in arc_seq[o])
        lo, hi = seqs[0], seqs[-1]
        names = []
        for i in ids:
            names += [(r['name'], r['seq']) for r in con.execute(
                "SELECT n.name, min(c.seq) seq FROM character_names n JOIN chapters c ON c.read_order = n.first_ro "
                "WHERE n.char_id=? GROUP BY n.name UNION ALL "
                "SELECT n.name, min(m.first_chapter) FROM entity_names n LEFT JOIN entity_mentions m "
                "ON m.entity_id = n.entity_id AND m.name = n.name WHERE n.entity_id=? GROUP BY n.name", (i, i))]
        names = sorted({n: s for n, s in names}.items(), key=lambda x: (x[1] or 0))
        keys = [n for n, _ in names if len(n) >= 3 and n not in ('chủ nhân', 'tại hạ', 'tiền bối', 'công tử')]
        rx = re.compile('|'.join(re.escape(k) for k in sorted(keys, key=len, reverse=True)), re.I) if keys else None
        mention = [s for s in seqs if rx and rx.search(summ.get(s, ''))] if sid != 'c00001' else []
        hint = {'names': [{'name': n, 'first_seq': s} for n, s in names][:60]}
        if sid.startswith('c'):
            hint['realms'] = [{'realm': r['name'], 'first_seq': r['s']} for r in con.execute(
                "SELECT r.name, min(s.seq) s FROM state_changes s JOIN realms r ON r.id = s.realm_id "
                "WHERE s.entity_id=? AND s.reliable=1 AND s.seq BETWEEN ? AND ? GROUP BY r.id ORDER BY s", (sid, lo, hi))]
            aff, last = [], None
            for r in con.execute("SELECT seq, new_value FROM state_changes WHERE entity_id=? AND attribute='affiliation' "
                                 "AND seq BETWEEN ? AND ? ORDER BY seq", (sid, lo, hi)):
                if r['new_value'] != last:
                    aff.append({'seq': r['seq'], 'value': (r['new_value'] or '')[:100]})
                    last = r['new_value']
            hint['affiliations'] = aff[:80]
        hint['locations_by_arc'] = {}
        for o in ords:
            a, b = min(arc_seq[o]), max(arc_seq[o])
            locs = Counter()
            first = {}
            for r in con.execute(f"SELECT seq, new_value FROM state_changes WHERE entity_id IN ({','.join('?' * len(ids))}) "
                                 "AND attribute='location' AND seq BETWEEN ? AND ?", (*ids, a, b)):
                v = (r['new_value'] or '')[:60]
                locs[v] += 1
                first.setdefault(v, r['seq'])
            hint['locations_by_arc'][arcs[o]['name']] = [{'place': v, 'first_seq': first[v], 'n': n}
                                                       for v, n in locs.most_common(12)]
        hint['b13_draft'] = [x for i in ids for x in b13.get(i, []) if lo <= x['seq'] <= hi]
        task = {'id': sid, 'related_ids': rel, 'note': note,
                'arcs': [{'name': arcs[o]['name'], 'seq_from': min(arc_seq[o]), 'seq_to': max(arc_seq[o])} for o in ords],
                'seq_range': [lo, hi], 'summary_mentions': mention, 'hints': hint}
        with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
            json.dump(task, f, ensure_ascii=False, indent=1)
        print(fname, sid, note, 'seq', lo, '-', hi, '| tóm tắt nhắc:', len(mention), '| tên:', len(names))


def tier_entries(tier):
    """Danh sách đối tượng theo nhóm số lô nhắc tên (user chốt 2026-12-20: làm đầy đủ, nhắc nhiều làm trước).
    D1 >=20 lô | D2 10-19 | D3 5-9 | D4 2-4. Bỏ đối tượng đã có life_events. Chỉ tính nhân vật (web_char) và
    thực thể item/creature không generic. Mỗi đối tượng 1 task, các arc giao với [first_ro, last_ro] của đối tượng."""
    lo, hi = {'D1': (20, 10 ** 6), 'D2': (10, 19), 'D3': (5, 9), 'D4': (2, 4)}[tier]
    con = connect()
    done = {r[0] for r in con.execute("SELECT DISTINCT subj_id FROM life_events")} | \
        {os.path.basename(p)[:-5].split('_')[-1] for p in glob.glob(os.path.join(OUT, 'result_*.json'))}
    arc_rng = {}
    for r in con.execute("SELECT a.ord, min(c.read_order) a, max(c.read_order) b FROM chapters c JOIN arcs a ON a.id=c.arc_id GROUP BY a.ord"):
        arc_rng[r['ord']] = (r['a'], r['b'])
    cand = []
    for r in con.execute("SELECT w.id, w.name, c.first_ro, c.last_ro, (SELECT count(DISTINCT batch) FROM character_mentions m "
                         "WHERE m.char_id=w.id) nb FROM web_char w JOIN characters c ON c.id=w.id"):
        cand.append((r['id'], r['name'], r['first_ro'], r['last_ro'], r['nb']))
    for r in con.execute("SELECT id, name, first_ro, last_ro, n_batches nb FROM entities WHERE etype IN ('item','creature') "
                         "AND coalesce(flags,'') NOT LIKE '%generic%'"):
        cand.append((r['id'], r['name'], r['first_ro'], r['last_ro'], r['nb'] or 0))
    out = []
    for sid, name, f, l, nb in sorted(cand, key=lambda x: -x[4]):
        if sid in done or not (lo <= nb <= hi) or sid == 'c00001':
            continue
        ords = [o for o, (a, b) in sorted(arc_rng.items()) if (f or 0) <= b and (l or 10 ** 9) >= a] or list(arc_rng)
        out.append((f'task_{tier}_{sid}.json', sid, [], ords, f'{name} ({nb} lô): từ chương đầu đến cuối của đối tượng'))
    return out


def load():
    con = connect()
    seq2ro = {r['seq']: r['read_order'] for r in con.execute("SELECT seq, read_order FROM chapters")}
    by = defaultdict(set)
    for r in con.execute("SELECT n.char_id id, n.name FROM character_names n JOIN web_char w ON w.id = n.char_id "
                         "UNION ALL SELECT entity_id, name FROM entity_names"):
        by[r['name'].strip().lower()].add(r['id'])
    name_id = {k: next(iter(v)) for k, v in by.items() if len(v) == 1}
    locs = defaultdict(set)  # place chỉ tra trong địa danh: tên trùng với thế lực vẫn nối được (G-075)
    for r in con.execute("SELECT n.entity_id id, n.name FROM entity_names n JOIN entities e ON e.id = n.entity_id "
                         "WHERE e.etype = 'location'"):
        locs[r['name'].strip().lower()].add(r['id'])
    loc_id = {k: next(iter(v)) for k, v in locs.items() if len(v) == 1}
    rows, bad = [], []
    for p in sorted(glob.glob(os.path.join(OUT, 'result_*.json'))):
        x = json.load(open(p, encoding='utf-8'))
        for it in x.get('items') or []:
            at, rv = it.get('at'), it.get('reveal')
            if it.get('type') not in TYPES or rv not in seq2ro or (at is not None and at not in seq2ro) \
                    or (at is None and not it.get('pre')) or not (it.get('title') or '').strip():
                bad.append((os.path.basename(p), it.get('type'), at, rv, (it.get('title') or '')[:40]))
                continue
            place = (it.get('place') or '').strip()
            rows.append((x['id'], 1 if it.get('pre') else 0, at, seq2ro[at] if at else None, rv, seq2ro[rv],
                         it['type'], it['title'].strip(), (it.get('desc') or '').strip(), place,
                         (loc_id.get(place.lower()) or name_id.get(place.lower())) if place else None, (it.get('quote') or '').strip(),
                         it.get('conf') or 'med'))
    con.executescript("""
    DROP TABLE IF EXISTS life_events;
    CREATE TABLE life_events(subj_id TEXT, pre INTEGER, at_seq INTEGER, at_ro INTEGER, reveal_seq INTEGER,
      reveal_ro INTEGER, type TEXT, title TEXT, descr TEXT, place TEXT, place_id TEXT, quote TEXT, conf TEXT);
    CREATE INDEX life_events_subj ON life_events(subj_id, reveal_ro);
    """)
    seen, keep = set(), []
    for r in sorted(rows, key=lambda r: (r[0], -r[1], r[3] or 0)):
        k = (r[0], r[2], r[6], r[7].lower())
        if k not in seen:
            seen.add(k)
            keep.append(r)
    con.executemany("INSERT INTO life_events VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)", keep)
    # ngoại hình theo giai đoạn: data/audit/b14/looks_<id>.json
    con.executescript("""
    DROP TABLE IF EXISTS life_looks;
    CREATE TABLE life_looks(subj_id TEXT, ord INTEGER, stage TEXT, at_ro INTEGER, reveal_ro INTEGER, look TEXT,
      quote TEXT, conf TEXT);
    CREATE INDEX life_looks_subj ON life_looks(subj_id, reveal_ro);
    """)
    nl = 0
    for p in sorted(glob.glob(os.path.join(OUT, 'looks_*.json'))):
        sid = os.path.basename(p)[6:-5]
        for i, x in enumerate(json.load(open(p, encoding='utf-8'))):
            at, rv = x.get('at'), x.get('reveal')
            if rv not in seq2ro or not (x.get('look') or '').strip():
                bad.append((os.path.basename(p), 'look', at, rv))
                continue
            con.execute("INSERT INTO life_looks VALUES(?,?,?,?,?,?,?,?)",
                        (sid, i, (x.get('stage') or '').strip(), seq2ro.get(at, seq2ro[rv]), seq2ro[rv],
                         x['look'].strip(), (x.get('quote') or '').strip(), x.get('conf') or 'med'))
            nl += 1
    con.commit()
    print('ngoại hình theo giai đoạn:', nl)
    print('mốc:', len(keep), '| lỗi:', len(bad), dict(Counter(r[0] for r in keep)))
    print('loại:', Counter(r[6] for r in keep).most_common())
    for b in bad[:15]:
        print('  lỗi:', b)
    con.close()
    # load dựng lại life_events từ file kết quả (id cũ) -> áp lại gộp/tách đã duyệt (G-112)
    for step in ('split', 'merge', 'cross', 'strip', 'va', 'hidden'):
        r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools/pha2_b16_curate.py'), step, '--write'],
                           capture_output=True, text=True, env=dict(os.environ, PYTHONUTF8='1'))
        if r.returncode:
            sys.exit(f'áp lại {step} LỖI (DB đang dở, sửa rồi chạy lại load):\n{r.stderr}')
        print(f'áp lại {step}:', r.stdout.strip().splitlines()[-1])
        for line in r.stdout.splitlines():
            if 'KHÔNG CHUYỂN' in line or (step == 'hidden' and line.startswith('MỒ CÔI')):   # mồ côi giữa chừng là bình thường
                print('  ', line)
    con = connect()
    print(f"TỔNG sau gộp/tách: {con.execute('SELECT count(*) FROM life_events').fetchone()[0]} mốc | lỗi nạp: {len(bad)}")


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'tasks':
        tasks()
    elif cmd == 'tier':
        ents = tier_entries(sys.argv[2])
        if len(sys.argv) > 3 and sys.argv[3] == 'list':
            for e in ents: print(e[1], e[4])
            print(len(ents), 'đối tượng')
        else:
            n = int(sys.argv[3]) if len(sys.argv) > 3 else None
            tasks(ents[:n] if n else ents)
    elif cmd == 'load':
        load()
    else:
        print(__doc__)
