"""In dữ liệu thô để lập phiếu linh thú: câu tả ngoại hình (bảng appearances) + câu trong chương gốc có nhắc tên.
  python3 .claude/skills/pntt-linh-thu/phieu_thu.py "Thiên Hổ Thú" x00131 ...      (tên hoặc mã)
  python3 .claude/skills/pntt-linh-thu/phieu_thu.py --dot 2 > scratchpad/mota.md    (cả đợt trong danh-sach.json)
A<ro> = câu tả đã trích; C<ro> = trích chương (ro = read_order). Đọc hết, đừng dừng ở mô tả DB một dòng."""
import json
import pathlib
import re
import sqlite3
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
db = sqlite3.connect(f"file:{ROOT / 'data/pntt.db'}?mode=ro", uri=True)
TU = r'màu|đầu|cánh|đuôi|thân|mắt|sừng|vảy|lông|chân|trượng|giáp|móng|vuốt|răng|miệng|hình|dáng|lớn|cầm'


def tim(q):
    r = db.execute("select id, name, first_ro, description from entities where etype='creature' and (id=? or name=?)", (q, q)).fetchall()
    return r or db.execute("select id, name, first_ro, description from entities where etype='creature' and name like ? order by n_batches desc limit 3", (f'%{q}%',)).fetchall()


def in_con(i, ten, fr, mo_ta, n_chuong=40, n_cau=5):
    print(f'\n## {i} {ten}\n- DB: {mo_ta or "-"}')
    for ro, t in db.execute('select ro, text from appearances where ref_id=? order by ro', (i,)).fetchall()[:8]:
        print(f'- A{ro}: {t[:300]}')
    ten_goi = sorted({n for (n,) in db.execute('select distinct name from entity_mentions where entity_id=?', (i,)) if n and len(n) > 2} | {ten}, key=len, reverse=True)[:4]
    dem = 0
    for ro, txt in db.execute('select read_order, text from chapters where read_order between ? and ? order by read_order', (max((fr or 0) - 2, 0), (fr or 0) + n_chuong)):
        cau = re.split(r'(?<=[.!?])\s+', txt)
        for k, s in enumerate(cau):
            if any(n.lower() in s.lower() for n in ten_goi):
                doan = ' '.join(cau[k:k + 3])
                if re.search(TU, doan):
                    print(f'- C{ro}: {doan[:400]}')
                    dem += 1
            if dem >= n_cau:
                return


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--dot']:
        ds = json.loads((ROOT / 'design/k7-linh-thu/danh-sach.json').read_text(encoding='utf8'))
        a = [x['id'] for x in ds if str(x['dot']) == a[1]]
    for q in a:
        rs = tim(q)
        if not rs:
            print(f'\n## {q}: không thấy')
        for r in rs:
            in_con(*r)
