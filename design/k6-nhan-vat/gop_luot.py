"""Ghép phiếu của một lượt vào bang_them.py: python3 gop_luot.py <lượt>
Đọc hang-doi/phieu-L<lượt>-*.md, thử render từng người, chia bảng 20 người theo giới, ghi nguồn và tiến độ.
Báo cáo ở hang-doi/bao-cao-L<lượt>.md (người lỗi cần sửa tay, người bỏ)."""
import re, sys, pathlib
D = pathlib.Path(__file__).parent; H = D / 'hang-doi'
n = int(sys.argv[1])
import luot_lon as L, ve_nhan_vat as v
ns = vars(L)
co = {c.ten for c in v.NV} | {c.ten for _, ds in L.BANG.values() for c in ds}
ok, loi, bo = [], [], []
for f in sorted(H.glob(f'phieu-L{n}-*.md')):
    cur = None
    for l in f.read_text(encoding='utf8').splitlines():
        if l.startswith('### '): cur = dict(ten=l[4:].strip(), row=None, nhom='')
        elif cur is None: continue
        elif l.startswith('|') and cur['row'] is None and not l.startswith('|-') and not l.startswith('| Nhân vật'): cur['row'] = l.strip()
        elif l.startswith('nhom:'): cur['nhom'] = l[5:].strip()
        elif l.startswith('BỎ'): bo.append(f"{cur['ten']}: {l}"); cur = None
        elif re.match(r"\s+[MF]\('", l):
            src = l.strip().rstrip(',')
            try:
                c = eval(src, ns)
                if c.ten in co: raise ValueError('trùng tên đã có')
                la = [x for x in c.phu if not any(x in b for b in (v.SAU, v.TRUOC, v.NEN_DAU, v.DAU))]
                if la: raise KeyError(f'phu chưa có {la}')
                v.bang([c])
                co.add(c.ten); ok.append((cur, src))
            except Exception as e: loi.append(f"{cur['ten']}: {type(e).__name__}: {e}\n    {src}")
            cur = None
GIOI = lambda s: 'Nhân giới' if 'Nhân' in s else 'Ma giới' if 'Ma giới' in s else 'Tiên giới' if 'Tiên' in s else 'Linh giới'
ok.sort(key=lambda x: ('Nhân giới', 'Linh giới', 'Ma giới', 'Tiên giới').index(GIOI(x[0]['nhom'])))
k0 = max(L.BANG) + 1; khoi, nguon = '', ''
for i in range(0, len(ok), 20):
    ds = ok[i:i+20]; k = k0 + i // 20
    ten = ', '.join(dict.fromkeys(GIOI(x[0]['nhom']) for x in ds)) + f' (lượt {n})'
    khoi += f"BANG[{k}] = ('{ten}', [\n" + ''.join(f'    {s},\n' for _, s in ds) + '])\n'
    nguon += f'\n## Bảng {k}: {ten}\n| Nhân vật | Truyện tả | Cách vẽ |\n|---|---|---|\n' + ''.join((x['row'] or f"| {x['ten']} | ? | ? |") + '\n' for x, _ in ds)
with open(D / 'bang_them.py', 'a', encoding='utf8') as f: f.write(khoi)
with open(D / 'nguon-luot-lon.md', 'a', encoding='utf8') as f: f.write(nguon)
(H / f'bao-cao-L{n}.md').write_text(f'# Lượt {n}\nghép: {len(ok)} · lỗi: {len(loi)} · bỏ: {len(bo)}\n\n## Lỗi (sửa tay rồi ghép lại)\n' + '\n'.join(loi) + '\n\n## Bỏ\n' + '\n'.join(bo) + '\n', encoding='utf8')
print(f'lượt {n}: ghép {len(ok)} vào bảng {k0}..{k0 + (len(ok) - 1) // 20}, lỗi {len(loi)}, bỏ {len(bo)}')
