"""B9 đợt 4: gán dáng khung + chia lô cho các con cần vẽ (sau khi lọc G-143).
  .venv/bin/python -B design/k7-linh-thu/lap_dot4.py [--per 15]  -> dot4.json, ke-hoach-dot4.md

Nguồn: loc4/kq-*.json (+ loc4/sua-tay.json) loại VE, bỏ con đã có hình ở web/static/linhthu.
Dáng đoán bằng từ khóa trên tên, rồi tới nét tả hình (cột hinh) và mô tả DB; chỉ để chia lô, khi vẽ đọc chương rồi sửa
bằng bảng SUA (id -> dáng). Thứ tự trong lô theo read_order đầu.
"""
import json
import re
import sqlite3
import sys
from pathlib import Path

D = Path(__file__).parent
ROOT = D.parents[1]
DANG = {'rong': 'rồng', 'ran': 'rắn, giao', 'rua': 'rùa', 'coc': 'cóc, ếch', 'nhen': 'nhện, cua, bọ cạp, thằn lằn, cá sấu',
        'sau': 'rết, tằm, sâu, đỉa', 'bo': 'bọ, kiến, ong, bướm, trùng', 'chim': 'chim', 'vuon': 'vượn, khỉ, gấu',
        'nguoi': 'dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc)', 'rieng': 'dáng riêng (cá, cây, hoa, mực...)', 'thu': 'thú bốn chân'}
# thứ tự xét: cụ thể trước, chung sau
TU = [
    ('nguoi', r'khôi lỗi (?:hình )?người|nhân hình|giáp sĩ|cự nhân|dạ xoa|cương thi|luyện thi|yêu thi|đô thi|thi vương|quỷ vương|khô lâu|bộ xương|nhân tộc|tộc nhân|bán yêu nhân'),
    ('rong', r'(?<!ô )\blong\b|rồng'),
    ('ran', r'\bxà\b|rắn|mãng|\bgiao\b|trăn'),
    ('rua', r'\bquy\b|rùa|miết|ba ba'),
    ('coc', r'thiềm|cóc|ếch'),
    ('nhen', r'tri thù|tri chu|\bchu\b|nhện|\bthù\b|giải|\bcua\b|\byết\b|\bhạt\b|bọ cạp|tích dịch|thằn lằn|\bngạc\b|cá sấu'),
    ('sau', r'ngô công|\brết\b|\btằm\b|\btàm\b|\bsâu\b|\bđỉa\b'),
    ('bo', r'\btrùng\b|kiến|\bnghĩ\b|\bong\b|điệp|bướm|\bnga\b|\bbọ\b|đường lang|bọ ngựa|\bve\b|muỗi|ruồi|giáp trùng|cổ trùng'),
    ('chim', r'điểu|\bchim\b|\bưng\b|\bhạc\b|phượng|phụng|\btước\b|\bnha\b|\bquạ\b|\byến\b|\bbằng\b|thứu|\bđiêu\b|\bcầm\b|\bdơi\b|\bbức\b|khổng tước|\bkê\b|\bgà\b'),
    ('vuon', r'\bviên\b|vượn|\bkhỉ\b|\bhầu\b|\bgấu\b|\bhùng\b'),
    ('rieng', r'\bngư\b|\bcá\b|\bhoa\b|\bthụ\b|\bcây\b|\bsâm\b|mực|bạch tuộc|chương ngư|\bsứa\b|\bốc\b|\btrai\b|\bbạng\b|\bthảo\b|\bnấm\b'),
    ('nguoi', r'khôi lỗi|\bthi\b|\bquỷ\b|\bma\b|\bnhân\b|\btộc\b'),
]
SUA = {}       # id -> dáng, sửa tay khi vẽ


def doan(*ts):
    for t in ts:
        t = (t or '').lower()
        for dang, re_ in TU:
            if re.search(re_, t):
                return dang
    return 'thu'


def main(per):
    sua = {k: v for k, v in json.loads((D / 'loc4/sua-tay.json').read_text(encoding='utf8')).items() if not k.startswith('_')}
    ve = {}
    for f in sorted((D / 'loc4').glob('kq-*.json')):
        for r in json.loads(f.read_text(encoding='utf8')):
            if sua.get(r['id'], [r['loai']])[0] == 'VE':
                ve[r['id']] = r
    co_hinh = {f.stem for f in (ROOT / 'web/static/linhthu').glob('x*.svg')}
    db = sqlite3.connect(f"file:{ROOT / 'data/pntt.db'}?mode=ro", uri=True)
    ds = []
    for i, r in ve.items():
        if i in co_hinh:
            continue
        ten, ro, mt, fl = db.execute("select name, first_ro, coalesce(description,''), coalesce(flags,'') from entities where id=?", (i,)).fetchone()
        if 'hidden' in fl:
            continue
        dang = SUA.get(i) or doan(ten, r.get('hinh'), mt)
        ds.append({'id': i, 'ten': ten, 'ro': ro, 'seq': r.get('seq'), 'dang': dang, 'hinh': r.get('hinh', ''), 'ly_do': r.get('ly_do', '')})
    lo = []
    for dang in DANG:
        nhom = sorted((x for x in ds if x['dang'] == dang), key=lambda x: (x['ro'] or 0, x['id']))
        n = max(1, round(len(nhom) / per)) if nhom else 0
        for k in range(n):
            phan = nhom[k * len(nhom) // n:(k + 1) * len(nhom) // n]
            lo.append({'lo': f'4-{len(lo) + 1:02d}', 'dang': dang, 'con': phan})
    (D / 'dot4.json').write_text(json.dumps(lo, ensure_ascii=False, indent=1), encoding='utf8')
    md = ['# Kế hoạch đợt 4 (B9)', '', f'Sinh từ `lap_dot4.py`. {len(ds)} con, {len(lo)} lô. Dáng đoán theo từ khóa, sửa ở `SUA` khi đọc chương.',
          'Trạng thái lô ghi ở cột cuối (chưa vẽ / đang vẽ / chờ duyệt / đã duyệt).', '', '| Lô | Dáng | Số con | Trạng thái |', '|---|---|---|---|']
    md += [f'| {x["lo"]} | {DANG[x["dang"]]} | {len(x["con"])} | chưa vẽ |' for x in lo]
    for x in lo:
        md += ['', f'## Lô {x["lo"]}: {DANG[x["dang"]]} ({len(x["con"])})', '']
        md += [f'- {c["id"]} **{c["ten"]}** (ro {c["ro"]}){": " + c["hinh"] if c["hinh"] else ""}' for c in x['con']]
    (D / 'ke-hoach-dot4.md').write_text('\n'.join(md) + '\n', encoding='utf8')
    from collections import Counter
    print(len(ds), 'con,', len(lo), 'lô;', dict(Counter(x['dang'] for x in ds)))


if __name__ == '__main__':
    main(int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 15)
