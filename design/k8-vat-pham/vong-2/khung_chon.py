"""Vòng 2: các khung user chưa chốt (góp ý ở vong-1/chon-khung.json). Chọn trên trang chon_server.py.
Chạy: python3 khung_chon.py -> khung-chon.png"""
import math, pathlib, random
from khung_vat import P, L, C, E, R, G, Mau, o, xuat, NET
from khung_moi import cat, tron, CHU, KHUNG_MOI

# 41: dáng D vòng 1, dựng thẳng
def khoi_a(m):  # giữ nguyên các mặt cắt của D, chỉ dựng thẳng
    v = 'M80 4 L104 34 L120 64 L112 100 L94 130 L80 156 L62 126 L44 98 L42 60 L60 32 Z'
    return P(v, m.c) + P('M80 4 L104 34 L120 64 L112 100 L94 130 L80 156 L86 106 L92 60 Z', m.t, 2.8) + L('M60 32 L92 60 L120 64 M44 98 L86 106 L112 100 M42 60 L86 106', NET, 2.8) + P('M60 32 L92 60 L86 106 L42 60 Z', m.p, 2.8) + P(v, 'none')
def khoi_b(m):  # cân đối hai bên hơn, mặt vàng chính giữa
    v = 'M80 4 L108 36 L122 70 L112 108 L80 156 L48 108 L38 70 L52 36 Z'
    return P(v, m.c) + P('M80 4 L108 36 L122 70 L112 108 L80 156 L98 104 L100 52 Z', m.t, 2.8) + L('M52 36 L62 52 L38 70 M48 108 L64 104 L80 156 M108 36 L100 52 L122 70 M98 104 L112 108', NET, 2.8) + P('M80 4 L100 52 L98 104 L80 156 L64 104 L62 52 Z', m.c, 2.8) + P('M62 52 H100 L98 104 H64 Z', m.p, 2.8) + P(v, 'none')
def khoi_c(m):  # thon hơn, ít mặt cắt
    v = 'M80 2 L106 50 L112 82 L98 118 L80 158 L60 116 L48 78 L56 46 Z'
    return P(v, m.c) + P('M80 2 L106 50 L112 82 L98 118 L80 158 L88 90 Z', m.t, 2.8) + L('M48 78 L88 90 L112 82', NET, 2.8) + P('M56 46 L80 2 L88 90 L48 78 Z', m.p, 2.8) + P(v, 'none')

# 43: bình Chưởng Thiên Bình không họa tiết, nghiêng rót, ba giọt
def binh_ct(m):  # đúng nét thân và miệng ở mau_han_lap.chuong_thien_binh, bỏ nắp vì đang rót
    than = 'M71 20 C71 52 65 68 55 80 C44 92 37 102 37 120 Q37 152 80 152 Q123 152 123 120 C123 102 116 92 105 80 C95 68 89 52 89 20 Z'
    return (P(than, m.c) + P('M105 80 C116 92 123 102 123 120 Q123 152 82 152 Q113 142 112 114 Q111 96 105 80 Z', m.t, 0) + P(than, 'none')
        + P('M65 12 H95 Q94 24 88 28 Q80 32 72 28 Q66 24 65 12 Z', m.t, 3.4))
def giot(m, x, y, k):
    return G(P('M0 -46 C8 -26 28 -6 28 14 A28 28 0 0 1 -28 14 C-28 -6 -8 -26 0 -46 Z', m.p, 3.6/k), f'translate({x} {y}) scale({k})')
def nghieng(m, a, k, x, y): return G(binh_ct(m), f'translate({x} {y}) rotate({a}) scale({-k} {k}) translate(-80 -86)')
def dich_a(m): return nghieng(m, -68, .8, 98, 48) + giot(m, 42, 118, .8) + giot(m, 14, 72, .36) + giot(m, 78, 134, .3)
def dich_b(m): return nghieng(m, -112, .8, 98, 50) + giot(m, 40, 122, .72) + giot(m, 72, 114, .36) + giot(m, 14, 100, .3)
def dich_c(m): return nghieng(m, -48, .92, 98, 76) + giot(m, 32, 116, .86) + giot(m, 12, 74, .36) + giot(m, 36, 56, .27)

# 46: sét mảnh tỏa trong vòng tròn, tia sét quanh vòng tròn
def diem(r, a): a = math.radians(a); return 80 + r*math.sin(a), 80 - r*math.cos(a)
def nhanh(rd, r0, r1, a, lech, n):   # một tia gấp khúc từ r0 ra r1
    q = [diem(r0 + (r1-r0)*i/n, a + (0 if i in (0, n) else rd.choice((-1, 1))*lech*(1 - i/n*.55)*rd.uniform(.6, 1))) for i in range(n+1)]
    return q
duong = lambda q: 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in q)
def toa(m, rd, so, r0, r1, tam=(80, 80), day=3):   # chùm tia có nhánh, nét mảnh
    s = ''
    for k in range(so):
        a = k*360/so + rd.uniform(-7, 7); q = nhanh(rd, r0, r1, a, 13, 5); s += L(duong(q), m.p, day)
        for i, d in ((2, 1), (3, -1)):
            x, y = q[i]; g = a + d*rd.uniform(26, 38); l = (r1 - r0)*.34; gx, gy = math.sin(math.radians(g)), -math.cos(math.radians(g))
            s += L(f'M{x:.1f} {y:.1f} L{x+gx*l*.5+gy*2.5:.1f} {y+gy*l*.5-gx*2.5:.1f} L{x+gx*l:.1f} {y+gy*l:.1f}', m.p, day*.7)
    return s
def cau(m, r, f): return C(80, 80, r, f, 0)
def tia_ngoai(m, a, r0, k=1):   # tia sét nhọn đuôi, có viền, chĩa ra ngoài
    return G(P('M-6 0 L-2 -11 L-8 -10 L3 -27 L1 -16 L8 -17 L3 0 Z', m.p, 2.6), f'rotate({a} 80 80) translate(80 {80-r0}) scale({k})')
def loi_a(m):   # tỏa từ tâm, tám tia sét rời quanh cầu
    return cau(m, 50, m.t) + toa(m, random.Random(4), 7, 3, 47) + C(80, 80, 50, 'none') + ''.join(tia_ngoai(m, a, 54, .95 if i % 2 else .75) for i, a in enumerate(range(0, 360, 45)))
def ho_quang(m, a, r, cung):    # điện hồ gấp khúc chạy men theo vòng
    q = [diem(r + (4 if i % 2 else -3), a + cung*i/6) for i in range(7)]
    return L(duong(q), NET, 7.4) + L(duong(q), m.p, 3)
def loi_b(m):   # tỏa từ tâm sáng, điện hồ chạy men quanh vòng
    return cau(m, 52, m.t) + toa(m, random.Random(11), 6, 6, 49) + C(80, 80, 7, m.p, 2.6) + C(80, 80, 52, 'none') + ''.join(ho_quang(m, a, 65, 62) for a in (-20, 70, 160, 250)) + ''.join(tia_ngoai(m, a, 57, .7) for a in (56, 146, 236, 326))
def loi_c(m):   # sét tỏa trong cầu, bốn tia lớn bắn từ vỏ ra kèm nhánh
    s = ''
    for i, a in enumerate((18, 78, 138, 198, 258, 318)):
        p = [diem(48, a), diem(58, a+6), diem(61, a-3), diem(76, a+3)]; n = [p[2], diem(69, a-11)]
        s += ''.join(L(duong(q), NET, w+4.6) for q, w in ((p, 3.4), (n, 2.4))) + ''.join(L(duong(q), m.p, w) for q, w in ((p, 3.4), (n, 2.4)))
    return s + cau(m, 48, m.t) + toa(m, random.Random(23), 8, 2, 45, day=2.6) + C(80, 80, 48, 'none')

# 49: mẫu B vòng 1, ô nhãn và chữ nhỏ, lệch góc trên bên phải
CH = [CHU, 'M-8 -9 H8 V0 H-8 Z M0 -9 V10 M-10 10 H10', 'M-9 -6 H9 M-4 -11 V-2 M4 -11 V-2 M0 -6 L-9 9 M0 -2 L9 9']
def bia(m, x, y, w, h, k, ds):
    b = h / len(ds)
    nhan = R(x, y, w, h, m.p, 2, 2.8) + ''.join(G(L(d, NET, 2.1/k), f'translate({x+w/2} {y+b*(i+.5)}) scale({k})') for i, d in enumerate(ds))
    return G(P('M36 22 H128 V142 H36 Z', '#F4EFE2') + L('M34 139 H124 M125 26 V140', m.t, 2.4) + P('M28 14 H120 V134 H28 Z', m.c) + L('M44 14 V134', NET, 3) + ''.join(L(f'M28 {q} H44', NET, 3) for q in (32, 60, 88, 116)) + nhan, 'rotate(-6 80 80)')
def sach_a(m): return bia(m, 88, 24, 21, 58, .68, CH)
def sach_b(m): return bia(m, 93, 23, 17, 46, .54, CH)
def sach_c(m): return bia(m, 89, 24, 20, 42, .68, CH[:2])

CHON = [
 (41, 'Khối ngọc / kim', 'Dáng D nhưng quay thẳng', [('A', 'Đúng dáng D, dựng thẳng', khoi_a), ('B', 'Cân đối, mặt vàng chính giữa', khoi_b), ('C', 'Thon hơn, ít mặt cắt', khoi_c)]),
 (43, 'Linh dịch', 'Dáng D nhưng dùng bình của Chưởng Thiên Bình (không họa tiết), không có elip ở dưới, 3 giọt giống mẫu', [('A', 'Bình nghiêng như D', dich_a), ('B', 'Miệng bình chúc xuống', dich_b), ('C', 'Bình lớn hơn, nghiêng ít', dich_c)]),
 (46, 'Lôi cầu', 'Trong vòng tròn có hình sét tỏa, mảnh, quanh vòng tròn có tia sét', [('A', 'Sét tỏa từ tâm, tám tia sét rời quanh cầu', loi_a), ('B', 'Có tâm sáng, điện hồ chạy men quanh vòng', loi_b), ('C', 'Sét mảnh hơn, tia rẽ nhánh bắn từ vỏ', loi_c)]),
 (49, 'Sách', 'Mẫu B nhưng ô chữ nhật và chữ nhỏ thôi, lệch về góc trên bên phải một chút', [('A', 'Ô nhỏ, ba chữ', sach_a), ('B', 'Ô nhỏ nhất, sát góc', sach_b), ('C', 'Ô ngắn, hai chữ, nét rõ hơn', sach_c)]),
]
GHI_CHU = {43: 'Ba giọt lấy theo mẫu B vòng trước: một giọt lớn, hai giọt nhỏ. Bình bỏ nắp vì đang rót.'}
import importlib.util
_s = importlib.util.spec_from_file_location('vong1', pathlib.Path(__file__).parent.parent / 'vong-1' / 'khung_chon.py')
def _cu():
    m = importlib.util.module_from_spec(_s); _s.loader.exec_module(m)
    return {41: m.khoi_d, 43: m.dich_d, 46: m.loi_a, 49: m.sach_b}
CU = _cu()
if __name__ == '__main__':
    s = ''
    for h, (so, ten, _, ds) in enumerate(CHON):
        for k, (ma, _, f) in enumerate(ds):
            s += o(10 + (h % 2)*590 + k*192, 10 + h//2*208, f'{so}{ma} {ten}', f(Mau()))
    xuat('khung-chon', s, 1180, 426)
