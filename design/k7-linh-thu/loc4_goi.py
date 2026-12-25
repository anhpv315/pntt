"""G-143: đóng gói 999 mục đợt 4 cho worker phân loại (vẽ / phép / pháp khí / tên chung / thường / phân vân).

  .venv/bin/python -B design/k7-linh-thu/loc4_goi.py [--per 40]   -> loc4/goi-NN.md (đầu vào), worker ghi loc4/kq-NN.json
  .venv/bin/python -B design/k7-linh-thu/loc4_goi.py --gop         -> kiểm đủ mục, gộp thành loc4/ket-qua.md

Mỗi mục: tên + tên khác, read_order đầu, mô tả DB, tối đa 3 đoạn trích (±300 ký tự) quanh tên trong 3 chương từ mốc đầu.
Cùng truy vấn với loc_dot4.py (creature, chỉ 1 lô, chưa ẩn, không generic).
"""
import json
import re
import sqlite3
import sys
from pathlib import Path

D = Path(__file__).parent
OUT = D / 'loc4'
DB = D.parents[1] / 'data/pntt.db'
LOAI = ('VE', 'PHEP', 'PHAP_KHI', 'CHUNG', 'THUONG', 'NHAN_VAT', 'PHAN_VAN')


def muc(db):
    q = """select id, name, first_ro, coalesce(description,'') from entities where etype='creature' and n_batches<2
           and flags not like '%hidden%' and flags not like '%generic%' order by first_ro, id"""
    for i, ten, ro, mt in db.execute(q).fetchall():
        names = [ten] + [n for (n,) in db.execute('select distinct name from entity_names where entity_id=?', (i,)) if n and n != ten]
        trich = []
        for seq, t in db.execute('select seq, text from chapters where read_order between ? and ? order by read_order', (ro or 0, (ro or 0) + 2)):
            for n in sorted(set(names), key=len, reverse=True):
                for m in re.finditer(re.escape(n), t, re.I):
                    a = max(0, m.start() - 300)
                    if any(s == seq and abs(a - x) < 300 for s, x, _ in trich):
                        continue
                    trich.append((seq, a, ' '.join(t[a:m.end() + 300].split())))
                    if len(trich) >= 3:
                        break
                if len(trich) >= 3:
                    break
            if len(trich) >= 3:
                break
        yield i, names, ro, mt, trich


def goi(per):
    db = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
    ds = list(muc(db))
    OUT.mkdir(exist_ok=True)
    for k in range(0, len(ds), per):
        md = []
        for i, names, ro, mt, trich in ds[k:k + per]:
            md += [f'## {i} | {" / ".join(names)} | ro {ro}', f'Mô tả DB: {mt or "(trống)"}']
            md += [f'> [seq {s}] …{x}…' for s, _, x in trich] or ['> (không thấy tên trong 3 chương đầu)']
            md.append('')
        (OUT / f'goi-{k // per + 1:02d}.md').write_text('\n'.join(md), encoding='utf8')
    print(len(ds), 'mục,', (len(ds) + per - 1) // per, 'gói')


def gop():
    tong, thieu, nhom = 0, [], {k: [] for k in LOAI}
    for g in sorted(OUT.glob('goi-*.md')):
        ids = re.findall(r'^## (\S+) \|', g.read_text(encoding='utf8'), re.M)
        f = OUT / g.name.replace('goi-', 'kq-').replace('.md', '.json')
        kq = {r['id']: r for r in json.loads(f.read_text(encoding='utf8'))} if f.exists() else {}
        for i in ids:
            tong += 1
            r = kq.get(i)
            if not r or r.get('loai') not in LOAI:
                thieu.append(f'{g.name}:{i}')
                continue
            nhom[r['loai']].append(r)
    md = ['# Kết quả lọc đợt 4 (G-143)', '', f'{tong} mục; thiếu/sai loại: {len(thieu)}', '']
    for k, v in nhom.items():
        md += [f'## {k} ({len(v)})', '']
        md += [f'- {r["id"]} **{r["ten"]}** (seq {r.get("seq", "?")}): {r.get("ly_do", "")}' + (f' | Hình: {r["hinh"]}' if r.get('hinh') else '') for r in v]
        md.append('')
    (OUT / 'ket-qua.md').write_text('\n'.join(md), encoding='utf8')
    print(tong, 'mục;', {k: len(v) for k, v in nhom.items()}, '; thiếu', len(thieu), thieu[:10])


if __name__ == '__main__':
    if '--gop' in sys.argv:
        gop()
    else:
        goi(int(sys.argv[sys.argv.index('--per') + 1]) if '--per' in sys.argv else 40)
