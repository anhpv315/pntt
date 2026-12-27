"""Phiếu thô cho từng lô đợt 4 (bài học lô 4-02, G-146): mô tả DB, câu tả đã trích, đoạn chương gốc quanh tên gọi, và ứng viên TRÙNG với hình đã xuất (HINH) hoặc đã vẽ ở lô trước.
  python3 -B phieu4.py 4-03 [4-04 ...]   -> phieu4/<lô>.md        (không tham số: mọi lô chưa có file)
Đọc hết mỗi phiếu trước khi vẽ; đoạn chương là bản gốc, DB chỉ là tóm tắt."""
import json
import pathlib
import re
import sqlite3
import sys

D = pathlib.Path(__file__).parent
ROOT = D.parents[1]
db = sqlite3.connect(f"file:{ROOT / 'data/pntt.db'}?mode=ro", uri=True)
TU = r'màu|đầu|cánh|đuôi|thân|mắt|sừng|vảy|lông|chân|trượng|thước|giáp|móng|vuốt|răng|miệng|hình|dáng|to lớn|cầm|trắng|đen|đỏ|xanh|vàng|tím|bạc'


def hinh_da_co():
    """id -> (tên, mốc) của hình đã xuất web, cộng các con đã vẽ trong dot4.json lô trước (đã duyệt)."""
    src = (ROOT / 'tools/xuat_linh_thu.py').read_text(encoding='utf8')
    return {m[1]: (m[2], int(m[3])) for m in re.finditer(r"'(x\d+)': \('([^']*)', [^,]+, (\d+)\)", src)}


def loi(ten):
    """Các tên gọi để dò: tên đủ, tên bỏ phần ngoặc, và các tên trong entity_mentions."""
    t = {ten, re.sub(r'\s*\(.*?\)', '', ten).strip()}
    return sorted({x for x in t if len(x) > 2}, key=len, reverse=True)


def doan_chuong(ten_goi, fr, n=3):
    ra = []
    for ro, txt in db.execute('select read_order, text from chapters where read_order between ? and ? order by read_order', (max((fr or 0) - 3, 0), (fr or 0) + 60)):
        low = txt.lower()
        for name in ten_goi:
            for m in re.finditer(re.escape(name.lower()), low):
                a, b = max(0, m.start() - 170), min(len(txt), m.end() + 230)
                w = txt[a:b].replace('\n', ' ')
                if re.search(TU, w) and not any(abs(a - x) < 400 and ro == r for r, x, _ in ra):
                    ra.append((ro, a, w))
                if len(ra) >= n:
                    return ra
    return ra


def trung(i, ten, mo_ta, fr, hinh):
    """Ứng viên trùng: hình đã có cùng tên lõi, hoặc mô tả nói 'thực ra là'/'chính là' tên một hình đã có, hoặc cùng chủ + cùng loài."""
    loi_ = re.sub(r'\s*\(.*?\)', '', ten).strip().lower()
    ra = []
    for j, (tj, mj) in hinh.items():
        t = tj.lower()
        if j != i and (t == loi_ or (len(loi_) > 3 and (loi_ in t or t in loi_)) or (mo_ta and len(t) > 3 and t in mo_ta.lower())):
            ra.append(f'{j} {tj} (mốc {mj})')
    return ra


def phieu(lo, con, hinh):
    md = [f'# Phiếu thô lô {lo} ({len(con)} con)', '']
    for c in con:
        i = c['id']
        r = db.execute('select name, first_ro, description, extra from entities where id=?', (i,)).fetchone() or (c['ten'], c.get('ro'), '', '')
        ten, fr, mo_ta, extra = r
        ten_goi = loi(ten) + [n for (n,) in db.execute('select distinct name from entity_mentions where entity_id=?', (i,)) if n and len(n) > 2 and n not in loi(ten)]
        md += [f'## {i} {ten} (ro {fr}; gợi ý dáng: {c.get("hinh", "-")})', f'- DB: {mo_ta or "-"}' + (f' | {extra}' if extra else '')]
        md += [f'- A{ro}: {t[:300]}' for ro, t in db.execute('select ro, text from appearances where ref_id=? order by ro limit 4', (i,))]
        md += [f'- C{ro}: …{w}…' for ro, _, w in doan_chuong(ten_goi[:4], fr)]
        tr = trung(i, ten, mo_ta, fr, hinh)
        if tr:
            md.append('- **TRÙNG?** ' + '; '.join(tr[:4]))
        md.append('')
    (D / 'phieu4').mkdir(exist_ok=True)
    (D / 'phieu4' / f'{lo}.md').write_text('\n'.join(md), encoding='utf8')


if __name__ == '__main__':
    ds = {x['lo']: x['con'] for x in json.loads((D / 'dot4.json').read_text(encoding='utf8'))}
    hinh = hinh_da_co()
    chon = sys.argv[1:] or [k for k in ds if not (D / 'phieu4' / f'{k}.md').exists() and k not in ('4-01', '4-02')]
    for k in chon:
        phieu(k, ds[k], hinh)
    print(len(chon), 'lô ->', D / 'phieu4')
