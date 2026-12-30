"""Lập phiếu tra cứu hạng E, chia lô theo loại vật. Chỉ đọc DB. Chạy: python3 hang-e/lap_phieu.py [cỡ lô] -> hang-e/phieu/NN.txt"""
import csv, pathlib, re, sqlite3, sys, unicodedata
D = pathlib.Path(__file__).parent; G = D.parents[2]; N = lambda s: unicodedata.normalize('NFC', s or '')
c = sqlite3.connect(f'file:{G}/data/pntt.db?mode=ro', uri=True)
ds = [r for r in csv.DictReader(open(D.parent / 'phan-loai.tsv', encoding='utf-8'), delimiter='\t') if r['hang'] == 'E' and 'Khôi lỗi' not in r['khung']]
ds = [r for r in ds if c.execute('select 1 from entities where id=?', (r['id'],)).fetchone()]
M = re.compile(r'màu|sắc|trắng|đen|đỏ|xanh|vàng|tím|lam|bạc|hồng|lục|kim|ngân|hình|to bằng|lớn bằng|lớn cỡ|tựa|giống|lấp lánh|quang|trong suốt|cánh|lá|bình|hộp|viên|tấc|thước', re.I)
kho = {}
def ch(n):
    if n not in kho:
        p = G / f'data/chapters/{n:04d}.txt'; kho[n] = re.sub(r'\s+', ' ', N(p.read_text(encoding='utf-8', errors='replace'))) if p.exists() else ''
    return kho[n]
def trich(ten, n):
    ten = re.sub(r'\s*\(.*?\)', '', N(ten)).strip(); tu = ten.split(); ra = []
    for mau in dict.fromkeys([ten, ' '.join(tu[-3:]), ' '.join(tu[:3]), ' '.join(tu[-2:]), ' '.join(tu[:2])]):
        if len(mau) < 4: continue
        for k in (n, n + 1, n - 1, n + 2):
            for m in re.finditer(re.escape(mau), ch(k), re.I):
                w = ch(k)[max(0, m.start() - 110):m.end() + 170]; ra.append((-len({x.lower() for x in M.findall(w)}), k, m.start(), w))
        if ra: break
    ra.sort(); chon = []
    for s, k, v, w in ra:
        if all(k != k2 or abs(v - v2) > 250 for k2, v2, _ in chon): chon.append((k, v, w))
        if len(chon) == 2: break
    return chon
def phieu(r):
    i = r['id']; mo, ex = c.execute('select description, extra from entities where id=?', (i,)).fetchone(); s = f"## {i} {r['ten']} | gợi ý: {r['khung']} | loại: {r['type']}\n"
    if mo: s += f' mô tả: {mo[:220]}\n'
    s += ''.join(f' ngoại hình ch.{ro}: {N(t)[:200]}\n' for ro, t in c.execute('select ro, text from appearances where ref_id=? order by ro limit 4', (i,)))
    n = c.execute('select min(first_chapter) from entity_mentions where entity_id=?', (i,)).fetchone()[0]
    return s + (''.join(f' ch.{k}: …{w}…\n' for k, _, w in trich(r['ten'], n)) if n else '')
co = int(sys.argv[1]) if len(sys.argv) > 1 else 120; ds.sort(key=lambda r: (r['nhom'], r['khung'], r['ten']))
for f in (D / 'phieu').glob('*.txt'): f.unlink()
tr = 0
for b in range(0, len(ds), co):
    x = [phieu(r) for r in ds[b:b+co]]; tr += sum('\n ch.' in p for p in x); (D / 'phieu' / f'{b//co + 1:02d}.txt').write_text('\n'.join(x), encoding='utf-8')
print(len(ds), 'món', -(-len(ds)//co), 'lô, có trích chương', tr)
