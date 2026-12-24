"""Danh sách linh thú/linh trùng cần vẽ, từ 2 lô trở lên: phân đợt + dáng khung.
  python -B design/k7-linh-thu/lap_ds.py  -> danh-sach.json, danh-sach.md (sửa phân loại ở đây, không sửa file sinh ra)
Dáng và lý do bỏ là phân loại đọc tay từ mô tả, sửa được khi vẽ."""
import json
import sqlite3
from collections import Counter
from pathlib import Path

D = Path(__file__).parent
DANG = {'thu': 'thú bốn chân', 'vuon': 'vượn, gấu', 'chim': 'chim', 'ran': 'rắn, giao', 'rong': 'rồng', 'rua': 'rùa',
        'coc': 'cóc', 'nhen': 'nhện, cua, bọ cạp, thằn lằn nhiều chân', 'bo': 'bọ, kiến, ong, ngài', 'sau': 'tằm, rết, sâu',
        'nguoi': 'dáng người (dùng khung chibi sẵn có)', 'rieng': 'dáng riêng (cá, cây...)'}
# id số theo dáng
CHON = {
    'thu': '3 15 21 24 26 27 36 37 53 71 74 78 148 125 131 141 155 177 196 191 216 214 212 220',
    'vuon': '2 47 163 8 10 11 18 108 97 173 206',
    'chim': '6 7 22 25 30 39 42 43 44 46 73 102 109 122 123 133 135 136 137 140 143 152 160 162 178 180 187 189 202 229',
    'ran': '14 41 83 110 111 120 149 217 224 226 50 117 205',
    'rong': '23 104',
    'rua': '121 150 199 201 134 1253',
    'coc': '20 59 99 130',
    'nhen': '16 62 225 28 142 159 179 192',
    'bo': '1 57 63 81 93 106 114 119 128 167 168 186 222 223 218 48',
    'sau': '4 19 13',
    'nguoi': '5 9 45 54 67 82 90 116 118 126 132 169 176 185 193 207 209 156',
    'rieng': '32 52 65 88 107 174 198 12',
}
# Luật bỏ (user chốt 2026-12-24): hình thái phép; nhân vật đã có hình; không tả hình và tên không gợi dáng.
# BO thắng CHON. Đề Hồn, Báo Lân, Lục Dực có hình nhân vật nhưng user đã duyệt hình thú nên vẫn giữ.
BO = {
    'hình thái phép, hư ảnh (không phải một con vật)': '211 203 233 234 1254 46 117 9 212 229 45 143 140 39 226',
    'nhóm người, chủng tộc': '94 95 157 158',
    'không tả hình, tên không gợi dáng': '124 139 175 197 1255 74 167 132 177 223',
    'nhân vật đã có hình': '5 218 54 90 13 22 24 47 36 225 83 88 108 192 126 162 185 52',
}


def main():
    db = sqlite3.connect(f"file:{D.parents[1] / 'data/pntt.db'}?mode=ro", uri=True)
    rows = db.execute("""select e.id, e.name, e.n_batches, k.ckind, e.flags from entities e left join entity_class k on k.entity_id=e.id
        where e.etype='creature' and e.n_batches>=2 and e.flags not like '%hidden%' and e.flags not like '%generic%'
        order by e.n_batches desc, e.id""").fetchall()
    tra = {int(n): d for d, s in CHON.items() for n in s.split()}
    bo = {int(n): d for d, s in BO.items() for n in s.split()}
    ra, loi = [], []
    for i, ten, lo, nhom, co in rows:
        n = int(i[1:])
        if n not in tra and n not in bo:
            loi.append(f'{i} {ten}: chưa xếp dáng')
            continue
        dot = None if n in bo else 3 if nhom in ('khôi lỗi', 'quỷ/thi') else 1 if lo >= 3 else 2
        ra.append({'id': i, 'ten': ten, 'lo': lo, 'nhom': nhom, 'dot': dot, 'dang': None if n in bo else tra.get(n), 'bo': bo.get(n),
                   'cung_la_nhan_vat': 'also_character' in co})
    assert not loi, '\n'.join(loi)
    (D / 'danh-sach.json').write_text(json.dumps(ra, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    md = ['# Danh sách linh thú, linh trùng (từ 2 lô)', '']
    for dot in (1, 2, 3, None):
        ds = [x for x in ra if x['dot'] == dot]
        md += [f'## {"Đợt " + str(dot) if dot else "Bỏ qua"} ({len(ds)})', '']
        for d in (DANG if dot else BO):
            t = [x['ten'] + (' *' if x['cung_la_nhan_vat'] else '') for x in ds if (x['dang'] if dot else x['bo']) == d]
            if t:
                md.append(f'- **{DANG[d] if dot else d}** ({len(t)}): {", ".join(t)}')
        md.append('')
    md.append('`*` = cũng có trang nhân vật, soi hình đã có trước khi vẽ.')
    (D / 'danh-sach.md').write_text('\n'.join(md) + '\n', encoding='utf8')
    print(len(ra), 'mục; theo đợt', Counter(x['dot'] for x in ra))
    for dot in (1, 2, 3):
        print('đợt', dot, Counter(x['dang'] for x in ra if x['dot'] == dot))


main()
