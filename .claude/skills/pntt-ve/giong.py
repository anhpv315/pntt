"""Đo độ giống nhau giữa các nhân vật trong tat-ca.png (điểm thấp = giống). Chạy: python3 -B .claude/skills/pntt-ve/giong.py [số cặp]"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
D = Path(__file__).resolve().parents[3] / 'design/k6-nhan-vat'
sys.path.insert(0, str(D))
import luot_lon as L, ve_nhan_vat as v
ten = [c.ten for c in list(v.NV) + [c for _, ds in L.BANG.values() for c in ds]]
im = Image.open(D / 'tat-ca.png').convert('RGB')
n = len(ten); W = im.width / 12; H = im.height / ((n + 11) // 12)
A = [np.asarray(im.crop((int(i % 12 * W), int(i // 12 * H), int(i % 12 * W + W), int((i // 12 + .88) * H))).resize((38, 54), Image.BOX), float) for i in range(n)]
R = sorted((np.abs(A[i] - A[j]).mean(), ten[i], ten[j]) for i in range(n) for j in range(i))
for d, a, b in R[:int(sys.argv[1]) if len(sys.argv) > 1 else 15]: print(f'{d:5.1f}  {a} ~ {b}')
