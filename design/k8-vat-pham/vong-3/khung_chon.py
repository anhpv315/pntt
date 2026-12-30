"""Vòng 3: khung 43 Linh dịch. Chọn trên trang chon_server.py. Chạy: python3 khung_chon.py -> khung-chon.png"""
import importlib.util, pathlib
from khung_vat import P, L, R, G, Mau, o, xuat, NET

THAN = 'M71 22 C71 52 65 68 55 80 C44 92 37 102 37 120 Q37 152 80 152 Q123 152 123 120 C123 102 116 92 105 80 C95 68 89 52 89 22 Z'   # thân Chưởng Thiên Bình
def binh_ct(m, mieng):
    return P(THAN, m.c) + P('M105 80 C116 92 123 102 123 120 Q123 152 82 152 Q113 142 112 114 Q111 96 105 80 Z', m.t, 0) + P(THAN, 'none') + mieng
def giot(m, x, y, k):
    return G(P('M0 -46 C8 -26 28 -6 28 14 A28 28 0 0 1 -28 14 C-28 -6 -8 -26 0 -46 Z', m.p, 3.6/k), f'translate({x} {y}) scale({k})')
def dich(m, mieng):   # bình cỡ C, nghiêng như A; ba giọt như C
    return G(binh_ct(m, mieng), 'translate(94 52) rotate(-68) scale(-.92 .92) translate(-80 -86)') + giot(m, 38, 114, .84) + giot(m, 11, 72, .36) + giot(m, 35, 58, .27)
def dich_a(m): return dich(m, R(65, 13, 30, 11, m.t, 4))                                   # một gờ như D, thu gọn
def dich_b(m): return dich(m, R(65, 12, 30, 9, m.t, 4) + R(69, 21, 22, 7, m.p, 2, 3))      # gờ và đai nhấn
def dich_c(m): return dich(m, P('M72 30 L69 22 H91 L88 30 Z', m.c, 3) + R(64, 13, 32, 9, m.t, 4.5))   # gờ mỏng, cổ loe nhẹ

CHON = [(43, 'Linh dịch', 'Mẫu C nhưng bình nghiêng giống mẫu A, nắp bình đẹp hơn, giống mẫu D nhưng gọn',
         [('A', 'Một gờ miệng như D, thu gọn', dich_a), ('B', 'Gờ miệng thêm đai vàng', dich_b), ('C', 'Gờ mỏng, cổ loe nhẹ', dich_c)])]
GHI_CHU = {}
_s = importlib.util.spec_from_file_location('vong2', pathlib.Path(__file__).parent.parent / 'vong-2' / 'khung_chon.py')
def _cu():
    m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)
    return {43: m.dich_c}
if __name__ == '__main__':
    xuat('khung-chon', G(''.join(o(10 + k*192, 10, f'43{a} Linh dịch', f(Mau())) for k, (a, _, f) in enumerate(CHON[0][3])), 'scale(1.8)'), 1060, 396)
else:
    CU = _cu()
