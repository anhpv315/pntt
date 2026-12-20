"""Pha 2 - B13: tiến hoá / biến đổi / trùng sinh / hoá thân của nhân vật, linh thú-linh trùng, bảo vật-vũ khí.

Bước:
  python tools/pha2_b13_transforms.py cands         -> data/audit/b13/cands.json: đối tượng + các chương (seq) nghi có
                                                       biến đổi, gom từ dữ liệu Pha 1/Pha 2 (không đọc chương)
  python tools/pha2_b13_transforms.py tasks [N]     -> data/audit/b13/task_NN.json (chia theo khối lượng chương)
  python tools/pha2_b13_transforms.py load          -> kiểm tra data/audit/b13/result_*.json, nạp bảng `transforms`

Nguồn ứng viên (mỗi nguồn ghi lại để subagent biết vì sao chương được chọn):
  sc   state_changes (new_value/note/old_value) khớp từ khoá biến đổi
  look appearance_parts kind='change' (B12)
  ev   events (tên/kết quả/hệ quả) khớp từ khoá, đối tượng là người tham gia
  prof character_profiles (mô tả/identity_hints) khớp từ khoá
Không lấy đột phá cảnh giới thông thường của nhân vật (đã có ở B2/Hành trình).

Kết quả subagent (`result_*.json`), mỗi đối tượng: {"id", "stages": [{"seq", "kind", "form", "cause", "quote",
"rel_id"?, "rel_name"?, "conf"}]} — xem tools/b13_prompt.md.
"""
import glob
import json
import os
import re
import sqlite3
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'data/pntt.db')
OUT = os.path.join(ROOT, 'data/audit/b13')

KW_COMMON = (r'đoạt xá|trùng sinh|chuyển thế|luân hồi|tái sinh|sống lại|hồi sinh|ho[áa] hình|ho[áa] thân|phân thân|'
             r'thân ngoại|ti[ếế]n ho[áa]|biến dị|lột xác|thoát xác|nhục thân mới|tái tạo nhục thân|thân thể mới|'
             r'ma ho[áa]|thi ho[áa]|quỷ ho[áa]|dung hợp|hợp nhất|hợp thể với|nhập thể|phụ thể|bản thể|nguyên hình|'
             r'phản lão|trẻ lại|già đi|khí linh|linh trí|khai linh|thức tỉnh|huyết mạch')
KW_ITEM = (r'tấn cấp|thăng cấp|luyện chế lại|luyện lại|tế luyện thêm|gia luyện|dung nhập|dung luyện|khôi phục|'
           r'phục hồi|chữa trị|vỡ|gãy|nứt|hư hại|tổn hại|hỏng|tan nát|nổ tung|tự bạo|bị hủy|bị huỷ|'
           r'linh tính|uy năng tăng|tăng uy|phẩm cấp|thành linh bảo|thành tiên khí|thành pháp bảo|phỏng chế')
KW_CREATURE = r'tấn cấp|thăng cấp|lên cấp|cấp [0-9a-zđ]+|đột phá|nuốt|thôn phệ|đổi màu|màu sắc|kim sắc|ngân sắc|tam sắc'
ETYPE = {'item': 'item', 'creature': 'creature'}
NOISE = re.compile(r'chưa đoạt xá|không thể đoạt xá|định đoạt xá|muốn đoạt xá|ý định|nghi ngờ|có thể là|tin đồn', re.I)


def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def kind_of(con):
    k = {r['id']: 'character' for r in con.execute("SELECT id FROM web_char")}
    k.update({r['id']: r['etype'] for r in con.execute("SELECT id, etype FROM entities WHERE etype IN ('item','creature')")})
    return k


def cands():
    con = connect()
    kinds = kind_of(con)
    ro2seq = {r['read_order']: r['seq'] for r in con.execute("SELECT read_order, seq FROM chapters")}
    names = {r['id']: r['name'] for r in con.execute("SELECT id, name FROM web_char")}
    names.update({r['id']: r['name'] for r in con.execute("SELECT id, name FROM entities")})
    re_c = re.compile(KW_COMMON, re.I)
    re_i = re.compile(KW_COMMON + '|' + KW_ITEM, re.I)
    re_k = re.compile(KW_COMMON + '|' + KW_CREATURE, re.I)
    rx = {'character': re_c, 'item': re_i, 'creature': re_k}
    hits = defaultdict(lambda: defaultdict(list))        # id -> seq -> [lý do]

    for r in con.execute("SELECT entity_id, attribute, old_value, new_value, note, seq FROM state_changes "
                         "WHERE entity_id IS NOT NULL AND seq IS NOT NULL"):
        k = kinds.get(r['entity_id'])
        if not k or (k == 'character' and r['attribute'] == 'cultivation'):
            continue
        txt = ' '.join(x or '' for x in (r['new_value'], r['note'], r['old_value']))
        if rx[k].search(txt) and not NOISE.search(txt):
            hits[r['entity_id']][r['seq']].append(f"sc/{r['attribute']}: {(r['new_value'] or '')[:90]}")
    for r in con.execute("SELECT ref_id, ro, text FROM appearance_parts WHERE kind='change'"):
        if r['ref_id'] in kinds and r['ro'] in ro2seq:
            hits[r['ref_id']][ro2seq[r['ro']]].append(f"look: {r['text'][:90]}")
    for r in con.execute("""SELECT p.ref_id, e.start_seq, e.name, e.outcome, e.consequences FROM events e
                            JOIN event_participants p ON p.event_id = e.id WHERE p.ref_id IS NOT NULL"""):
        k = kinds.get(r['ref_id'])
        txt = ' '.join(x or '' for x in (r['name'], r['outcome'], r['consequences']))
        if k and rx[k].search(txt) and not NOISE.search(txt) and r['start_seq']:
            hits[r['ref_id']][r['start_seq']].append(f"ev: {(r['name'] or '')[:90]}")
    for r in con.execute("SELECT char_id, ro, description, identity_hints FROM character_profiles"):
        txt = (r['description'] or '') + ' ' + (r['identity_hints'] or '')
        if r['char_id'] in kinds and re_c.search(txt) and not NOISE.search(txt) and r['ro'] in ro2seq:
            hits[r['char_id']][ro2seq[r['ro']]].append(f"prof: {txt.strip()[:90]}")

    out = []
    for id_, by in hits.items():
        seqs = sorted(by)
        out.append({'id': id_, 'name': names.get(id_, id_), 'kind': kinds[id_], 'n': sum(len(v) for v in by.values()),
                    'chapters': [{'seq': s, 'why': by[s][:4]} for s in seqs]})
    out.sort(key=lambda x: -x['n'])
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'cands.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    from collections import Counter
    print('đối tượng:', len(out), dict(Counter(x['kind'] for x in out)))
    print('chương (đối tượng × chương):', sum(len(x['chapters']) for x in out),
          '; chương khác nhau:', len({c['seq'] for x in out for c in x['chapters']}))
    for x in out[:25]:
        print(f"  {x['kind'][:4]} {x['name'][:28]:28} {len(x['chapters']):3} chương, {x['n']} dấu hiệu")


def tasks(per=80):
    con = connect()
    with open(os.path.join(OUT, 'cands.json'), encoding='utf-8') as f:
        cs = json.load(f)
    al = defaultdict(list)
    for r in con.execute("SELECT char_id id, name FROM character_names UNION ALL SELECT entity_id, name FROM entity_names"):
        if r['name'] not in al[r['id']] and len(al[r['id']]) < 8:
            al[r['id']].append(r['name'])
    done = {x['id'] for p in glob.glob(os.path.join(OUT, 'result_*.json')) for x in json.load(open(p, encoding='utf-8'))}
    batches, cur, size = [], [], 0
    for x in cs:                                   # nhiều chương trước; đối tượng không tách qua lô
        if x['id'] in done:
            continue
        n = len(x['chapters'])
        if cur and size + n > per:
            batches.append(cur)
            cur, size = [], 0
        cur.append({'id': x['id'], 'name': x['name'], 'kind': x['kind'],
                    'aliases': [a for a in al.get(x['id'], []) if a != x['name']],
                    'chapters': [{'seq': c['seq'], 'file': f"data/chapters/{c['seq']:04d}.txt", 'why': c['why']}
                                 for c in x['chapters']]})
        size += n
    if cur:
        batches.append(cur)
    for i, b in enumerate(batches, 1):
        with open(os.path.join(OUT, f'task_{i:02d}.json'), 'w', encoding='utf-8') as f:
            json.dump(b, f, ensure_ascii=False, indent=1)
    print(len(batches), 'lô:', [(len(b), sum(len(x['chapters']) for x in b)) for b in batches])


KINDS = ('doat_xa', 'trung_sinh', 'hoa_than', 'phan_than', 'nhuc_than', 'bien_the', 'hoa_hinh', 'tien_hoa', 'tan_cap',
         'luyen_lai', 'dung_hop', 'khi_linh', 'hu_hai', 'khoi_phuc', 'bi_huy', 'khac')


def load():
    """Gộp result_*.json (một id có thể ở nhiều lô, vd Hàn Lập 3 phần) -> bảng transforms + transform_start."""
    con = connect()
    seq2ro = {r['seq']: r['read_order'] for r in con.execute("SELECT seq, read_order FROM chapters")}
    valid = set(kind_of(con))
    # tên -> id (chỉ tên trỏ về đúng 1 id), để nối rel_name
    by = defaultdict(set)
    for r in con.execute("SELECT n.char_id id, n.name FROM character_names n JOIN web_char w ON w.id = n.char_id "
                         "UNION ALL SELECT entity_id, name FROM entity_names"):
        by[r['name'].strip().lower()].add(r['id'])
    name_id = {k: next(iter(v)) for k, v in by.items() if len(v) == 1}
    fx = os.path.join(OUT, 'fixes.json')
    drop = set()
    if os.path.exists(fx):
        drop = {(d['id'], d['seq'], d['kind']) for d in json.load(open(fx, encoding='utf-8')).get('drop', [])}
    stages, start, bad = defaultdict(list), {}, []
    for p in sorted(glob.glob(os.path.join(OUT, 'result_*.json'))):
        for x in json.load(open(p, encoding='utf-8')):
            if x.get('id') not in valid:
                bad.append((os.path.basename(p), x.get('id'), 'id lạ'))
                continue
            if x.get('start') and x['id'] not in start:
                start[x['id']] = x['start'].strip()
            for st in x.get('stages') or []:
                if st.get('kind') not in KINDS or st.get('seq') not in seq2ro or not (st.get('form') or '').strip():
                    bad.append((os.path.basename(p), x['id'], st.get('kind'), st.get('seq')))
                    continue
                if (x['id'], st['seq'], st['kind']) in drop:
                    continue
                stages[x['id']].append(st)
    if os.path.exists(fx):
        for st in json.load(open(fx, encoding='utf-8')).get('add', []):
            if st.get('id') in valid and st.get('kind') in KINDS and st.get('seq') in seq2ro:
                stages[st['id']].append(st)
    con.executescript("""
    DROP TABLE IF EXISTS transforms; DROP TABLE IF EXISTS transform_start;
    CREATE TABLE transforms(subj_id TEXT, ord INTEGER, seq INTEGER, ro INTEGER, kind TEXT, from_form TEXT, form TEXT,
      descr TEXT, cause TEXT, quote TEXT, rel_name TEXT, rel_id TEXT, conf TEXT);
    CREATE INDEX transforms_subj ON transforms(subj_id, ro);
    CREATE TABLE transform_start(subj_id TEXT PRIMARY KEY, start TEXT);
    """)
    n = 0
    for sid, sts in stages.items():
        seen, rows = set(), []
        for st in sorted(sts, key=lambda s: s['seq']):
            k = (st['seq'], st['kind'], st['form'].strip().lower())
            if k in seen:
                continue
            seen.add(k)
            rel = (st.get('rel_name') or '').strip()
            rid = name_id.get(rel.lower()) if rel else None
            rows.append((sid, len(rows), st['seq'], seq2ro[st['seq']], st['kind'], (st.get('from') or '').strip(),
                         st['form'].strip(), (st.get('desc') or '').strip(), (st.get('cause') or '').strip(),
                         (st.get('quote') or '').strip(), rel, rid if rid != sid else None, st.get('conf') or 'med'))
        con.executemany("INSERT INTO transforms VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)", rows)
        n += len(rows)
    con.executemany("INSERT INTO transform_start VALUES(?,?)", [(k, v) for k, v in start.items() if k in stages])
    con.commit()
    from collections import Counter
    print(f'đối tượng có biến đổi: {len(stages)}; giai đoạn: {n}; lỗi bỏ qua: {len(bad)}')
    print('loại:', Counter(r[0] for r in con.execute("SELECT kind FROM transforms")).most_common())
    print('có rel_id:', con.execute("SELECT count(*) FROM transforms WHERE rel_id IS NOT NULL").fetchone()[0])
    for b in bad[:10]:
        print('  lỗi:', b)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'cands':
        cands()
    elif cmd == 'load':
        load()
    elif cmd == 'tasks':
        tasks(int(sys.argv[2]) if len(sys.argv) > 2 else 80)
    else:
        print(__doc__)
