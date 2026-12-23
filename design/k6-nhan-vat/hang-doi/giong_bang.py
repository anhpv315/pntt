"""Đo độ giống giữa các nhân vật từ ảnh từng bảng (khung-a.png, bang-*.png; ô 380x620, 4 cột), thay tat-ca.png khi bộ quá lớn.
Chạy (cần numpy, pillow): python -B giong_bang.py [bảng_từ] [số cặp] -> chỉ in cặp có ít nhất 1 người ở bảng >= bảng_từ."""
import re, sys
from pathlib import Path
import numpy as np
from PIL import Image
D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D))
import luot_lon as L, ve_nhan_vat as v
tu = int(sys.argv[1]) if len(sys.argv) > 1 else 13
so = int(sys.argv[2]) if len(sys.argv) > 2 else 15
o = [('khung-a', 0, c.ten) for c in v.NV] + [(f'bang-{k}', k, c.ten) for k, (_, ds) in sorted(L.BANG.items()) for c in ds]
A, ten, bg = [], [], []
anh = {}
for f, k, t in o:
    if f not in anh: anh[f] = (Image.open(D / f'{f}.png').convert('RGB'), 0)
    im, i = anh[f]; anh[f] = (im, i + 1)
    x, y = i % 4 * 380, i // 4 * 620
    A.append(np.asarray(im.crop((x, y, x + 380, int(y + 620 * .88))).resize((38, 54), Image.BOX), float)); ten.append(t); bg.append(k)
n = len(A)
R = sorted((np.abs(A[i] - A[j]).mean(), ten[i], ten[j]) for i in range(n) for j in range(i) if max(bg[i], bg[j]) >= tu)
for d, a, b in R[:so]: print(f'{d:5.1f}  {a} ~ {b}')
