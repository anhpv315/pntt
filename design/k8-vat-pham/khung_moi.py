"""Khung dáng bổ sung 34-56, cùng quy ước với khung_vat.py. User chọn mẫu 2026-12-30 (vong-1/): 34A 35A 36C 38C 39B 45A 48B 51C, bỏ 47 Linh khí.
Số 47 để trống, không dùng lại. Vòng 2 (vong-2/): 41A 46A 49B. Vòng 3 (vong-3/): 43C. Bảng chung: khung_vat.bang_khung().
Quy tắc: nét chính ít, không hoa văn thừa, không vệt bóng; mảng tối chỉ cho khối cong hoặc mặt gấp. Chạy: python3 khung_moi.py -> khung-moi.png"""
import math, random
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from van_may import cuon as xoay

guong = lambda s: s + G(s, 'matrix(-1 0 0 1 160 0)')
def trong(i, d, s):
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
def la(x, y, a, d, w, f, gan=True):
    """Phiến lá gốc (x,y), nghiêng a độ, dài d, nửa rộng w."""
    return G(P(f'M0 0 C{-w} {-d*.25:.0f} {-w} {-d*.7:.0f} 0 {-d} C{w} {-d*.7:.0f} {w} {-d*.25:.0f} 0 0 Z', f, 3.2) + (L(f'M0 -4 V{-d*.68:.0f}', NET, 2.2) if gan else ''), f'translate({x} {y}) rotate({a})')

BONG = '#D9D2C2'   # bóng đổ trên mặt bàn
_n = [0]
def cat(d, s):     # cắt theo vùng d, id không trùng
    _n[0] += 1
    return f'<clipPath id="kc{_n[0]}"><path d="{d}"/></clipPath><g clip-path="url(#kc{_n[0]})">{s}</g>'
def tron(x, y, r): return f'M{x-r:.1f} {y:.1f} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z'
def day(d, f, w):  return L(d, NET, w + 6) + L(d, f, w)     # thân dạng ống có viền

# ---------- ĐAN, DƯỢC ----------
def vien(m, x, y, r, van=False):
    return (E(x + r*.18, y + r*.9, r*1.02, r*.26, BONG, 0) + C(x, y, r, m.c, 0)
        + cat(tron(x, y, r), P(f'M{x+r*.62:.1f} {y-r:.1f} Q{x+r*.75:.1f} {y+r*.6:.1f} {x-r*.7:.1f} {y+r*.8:.1f} L{x+r} {y+r*1.2:.1f} L{x+r*1.2:.1f} {y-r} Z', m.t, 0))
        + C(x, y, r, 'none', 3.6 if r > 16 else 3) + (P(xoay(x - r*.12, y - r*.05, r*.46, 200, 1, 1.4), 'none', max(2.6, r*.11), m.p) if van else ''))
def dan(m): return vien(m, 118, 42, 15) + vien(m, 40, 60, 22) + vien(m, 96, 104, 38, True)
def co(m):    # lan cỏ: lá dài rủ lệch nhau, một cành bông nhỏ
    l = lambda d, f: P(d, f, 3.4)
    bong = lambda x, y, a: G(P('M0 0 C-11 -3 -10 -15 0 -20 C10 -15 11 -3 0 0 Z', m.p, 3), f'translate({x} {y}) rotate({a})')
    return (l('M76 146 C70 104 44 72 8 84 C44 56 82 86 86 146 Z', m.t) + l('M78 146 C86 98 116 78 154 98 C122 62 78 82 72 146 Z', m.t)
        + day('M80 140 C82 100 92 62 88 22', m.t, 3) + bong(88, 24, 0) + bong(90, 44, 58) + bong(90, 60, -58) + bong(88, 78, 58)
        + l('M74 146 C74 92 52 40 20 22 C64 32 88 88 86 146 Z', m.c) + l('M78 146 C88 104 112 58 142 46 C122 74 98 108 90 146 Z', m.c)
        + P('M46 150 Q56 136 68 142 Q80 132 92 142 Q106 136 114 150 Z', m.p))
def canh(x, y, a, d, w, f, nhon=True):
    t = f'M0 0 C{-w*1.1:.1f} {-d*.3:.1f} {-w:.1f} {-d*.8:.1f} 0 {-d} C{w:.1f} {-d*.8:.1f} {w*1.1:.1f} {-d*.3:.1f} 0 0 Z' if nhon else f'M0 0 C{-w*1.2:.1f} {-d*.35:.1f} {-w*1.15:.1f} {-d:.1f} {-w*.25:.1f} {-d:.1f} Q0 {-d*.86:.1f} {w*.25:.1f} {-d:.1f} C{w*1.15:.1f} {-d:.1f} {w*1.2:.1f} {-d*.35:.1f} 0 0 Z'
    return G(P(t, f, 3.2), f'translate({x} {y}) rotate({a})')
def hoa(m):   # bách hợp: phễu hoa nghiêng, đầu cánh cong ra, nhị dài, một nụ
    s = day('M70 154 C78 132 78 112 70 92', m.t, 4) + day('M76 124 C96 118 116 108 128 88', m.t, 3) + la(74, 146, -66, 50, 11, m.t) + la(76, 142, 70, 58, 12, m.t)
    s += G(canh(0, 0, -10, 36, 8, m.t) + canh(0, 0, 10, 38, 9, m.c), 'translate(127 92) rotate(18)')
    s += P('M70 90 C52 70 58 40 40 22 C62 20 72 36 74 60 Z', m.t) + P('M70 90 C88 68 86 44 106 26 C82 20 70 38 68 60 Z', m.t)
    nhi = ''.join(L(f'M70 74 Q{70+k*.5} 50 {70+k} {30+abs(k)*.3}', NET, 2.8) + E(70+k, 29+abs(k)*.3, 5, 3.2, m.p, 2.4) for k in (-13, 0, 13))
    return s + nhi + P('M70 96 C44 92 40 62 8 62 C22 44 58 46 70 78 Z', m.c) + P('M70 96 C98 92 100 64 130 62 C116 44 82 48 70 78 Z', m.c) + P('M70 98 C54 84 56 66 70 54 C84 66 86 84 70 98 Z', m.c)
def qua(m):       # linh quả: cuống, hai lá
    than = 'M80 52 C96 38 138 44 136 90 C134 126 104 150 80 146 C56 150 26 126 24 90 C22 44 64 38 80 52 Z'
    return P(than, m.c, 0) + P('M116 47 C142 60 138 128 84 147 C116 128 126 92 116 47 Z', m.t, 0) + P(than, 'none') + L('M80 54 Q78 34 88 14', NET, 6) + la(83, 34, 62, 48, 13, m.p) + la(81, 36, -66, 38, 11, m.p)
def cay(m):   # cổ thụ: gốc bè, rễ nổi, tán rộng một khối
    than = P('M20 150 C44 146 56 130 58 108 C58 94 50 84 40 76 L48 68 C58 74 66 80 70 86 L74 58 H88 L90 86 C96 78 104 74 112 68 L120 76 C108 86 102 96 102 108 C104 130 116 146 140 150 Q120 154 104 146 L96 154 L80 144 L64 154 L56 146 Q40 154 20 150 Z', m.p)
    tan = P('M26 86 C6 80 6 56 24 50 C22 30 44 20 56 28 C66 6 98 6 106 26 C122 18 142 32 136 50 C156 58 152 82 132 86 C118 94 106 86 100 82 C90 92 70 92 60 82 C52 90 38 92 26 86 Z', m.c)
    return than + tan + L('M38 62 Q48 72 60 62 M70 42 Q82 54 94 42 M102 64 Q112 74 124 62', m.t, 3.6) + L('M72 112 Q76 126 70 138 M88 110 Q86 124 92 136', NET, 2.6)
def reu(m, ds): return ''.join(L(d, NET, 6.6) + L(d, m.c, 2.4) for d in ds)
def tan_sam(m, x, y, k=1):   # tán sâm: cuống, ba chùm lá, chùm quả
    l = ''.join(la(0, -26, a, d, d*.27, m.t) for a, d in ((-98, 34), (98, 34), (-58, 38), (58, 38)))
    return G(day('M0 0 V-28', m.t, 3) + l + ''.join(C(a, b, 6, m.p, 2.8) for a, b in ((-6, -34), (6, -34), (0, -43))), f'translate({x} {y}) scale({k})')
def sam(m):   # củ sâm dài, đầu có đốt, chùm rễ dài buông xuống
    than = 'M68 44 C64 36 96 36 92 44 C108 48 110 66 104 80 C100 94 98 104 102 118 Q104 134 98 152 Q88 136 84 116 L80 108 C76 124 66 136 54 146 Q62 128 62 112 C62 98 58 92 54 80 C48 64 52 48 68 44 Z'
    r = reu(m, ('M104 74 C120 78 124 96 138 100', 'M100 96 C114 104 112 122 126 132', 'M56 76 C42 82 38 98 24 104', 'M60 98 C48 106 48 122 34 128', 'M92 130 Q100 142 114 150'))
    return r + tan_sam(m, 80, 42, .82) + P(than, m.c) + L('M62 58 Q78 64 96 58 M62 72 Q74 77 86 73 M72 88 Q84 92 96 87', m.p, 3.2)
# ---------- KHOÁNG, VẬT LIỆU ----------
def tinh_the(m):  # cụm tinh thể lăng trụ
    tru = lambda x, a, d, w: G(P(f'M{-w} 0 V{-d+w*1.3:.0f} L0 {-d} L{w} {-d+w*1.3:.0f} V0 Z', m.c) + P(f'M{w*.25:.0f} 0 V{-d+w*1.5:.0f} L0 {-d} L{w} {-d+w*1.3:.0f} V0 Z', m.t, 2.6), f'translate({x} 136) rotate({a})')
    return tru(62, -34, 82, 13) + tru(100, 34, 78, 13) + tru(80, 0, 122, 19) + tru(52, -14, 56, 11) + tru(108, 13, 60, 11) + P('M26 140 Q40 124 56 130 Q80 120 104 130 Q122 124 134 140 Q80 158 26 140 Z', m.p)
def khoi(m):  # giữ nguyên các mặt cắt của D, chỉ dựng thẳng
    v = 'M80 4 L104 34 L120 64 L112 100 L94 130 L80 156 L62 126 L44 98 L42 60 L60 32 Z'
    return P(v, m.c) + P('M80 4 L104 34 L120 64 L112 100 L94 130 L80 156 L86 106 L92 60 Z', m.t, 2.8) + L('M60 32 L92 60 L120 64 M44 98 L86 106 L112 100 M42 60 L86 106', NET, 2.8) + P('M60 32 L92 60 L86 106 L42 60 Z', m.p, 2.8) + P(v, 'none')
def soi_to(m):    # nắm tơ: bó sợi thắt giữa
    bo = 'M72 80 C40 66 30 36 44 18 Q80 6 116 18 C130 36 120 66 88 80 C120 94 130 124 116 142 Q80 154 44 142 C30 124 40 94 72 80 Z'
    soi_ = ''.join(L(f'M80 80 C{80+k*1.1} 60 {80+k*1.3} 36 {80+k} 14 M80 80 C{80+k*1.1} 100 {80+k*1.3} 124 {80+k} 146', m.t, 2.8) for k in (-22, -9, 9, 22))
    return P(bo, m.c, 0) + soi_ + P(bo, 'none') + R(60, 70, 40, 20, m.p, 7) + L('M98 84 Q116 92 128 84 Q138 78 146 86', NET, 7) + L('M98 84 Q116 92 128 84 Q138 78 146 86', m.p, 3)
# ---------- PHÙ, LỬA, LÔI, KHÍ, DỊCH ----------
def phu(m):       # lá phù dựng đứng, nét phù giả (không phải chữ)
    return G(P('M50 8 H110 V152 L100 146 L90 152 L80 146 L70 152 L60 146 L50 152 Z', m.c) + L('M59 18 H101 V134 M59 18 V134', m.p, 3)
        + L('M68 36 Q74 26 80 36 Q86 46 92 36 M80 46 Q62 54 80 62 Q98 70 80 78 Q62 86 80 94 Q98 102 80 110 V130 M66 122 Q66 132 74 130 M94 122 Q94 132 86 130', NET, 4), 'rotate(8 80 80)')
def lua(m):   # nhiều lưỡi lửa, ba lớp
    return (P('M80 154 C36 154 14 126 22 94 C26 78 36 72 34 52 C46 58 52 68 52 78 C62 62 54 36 74 6 C76 30 98 38 100 62 C106 56 108 46 106 34 C124 48 122 66 130 78 C136 72 138 66 137 58 C150 80 148 104 140 120 C130 144 108 154 80 154 Z', m.c)
        + P('M80 150 C50 150 36 130 42 108 C45 96 54 92 56 80 C64 86 66 94 66 100 C76 90 74 70 80 56 C86 72 98 82 100 98 C106 94 108 88 108 82 C122 100 122 120 114 134 C106 146 94 150 80 150 Z', m.t, 3)
        + P('M80 148 C62 148 56 134 60 122 C64 112 76 108 78 90 C88 102 102 114 100 130 C98 142 90 148 80 148 Z', m.p, 3))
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
def loi_cau(m):   # tỏa từ tâm, tám tia sét rời quanh cầu
    return cau(m, 50, m.t) + toa(m, random.Random(4), 7, 3, 47) + C(80, 80, 50, 'none') + ''.join(tia_ngoai(m, a, 54, .95 if i % 2 else .75) for i, a in enumerate(range(0, 360, 45)))
THAN_BINH = 'M71 22 C71 52 65 68 55 80 C44 92 37 102 37 120 Q37 152 80 152 Q123 152 123 120 C123 102 116 92 105 80 C95 68 89 52 89 22 Z'   # thân Chưởng Thiên Bình
def giot_dich(m, x, y, k):
    return G(P('M0 -46 C8 -26 28 -6 28 14 A28 28 0 0 1 -28 14 C-28 -6 -8 -26 0 -46 Z', m.p, 3.6/k), f'translate({x} {y}) scale({k})')
def dich(m):      # bình nghiêng rót, gờ miệng mỏng cổ loe; ba giọt rời khỏi miệng bình
    b = (P(THAN_BINH, m.c) + P('M105 80 C116 92 123 102 123 120 Q123 152 82 152 Q113 142 112 114 Q111 96 105 80 Z', m.t, 0) + P(THAN_BINH, 'none')
        + P('M72 30 L69 22 H91 L88 30 Z', m.c, 3) + R(64, 13, 32, 9, m.t, 4.5))
    return G(b, 'translate(94 43) rotate(-68) scale(-.92 .92) translate(-80 -86)') + giot_dich(m, 42, 125, .7) + giot_dich(m, 16, 88, .3) + giot_dich(m, 38, 69, .23)
# ---------- GIẢN, SÁCH, LỆNH ----------
def the(m, trong='', dai=0):   # quai khoét lỗ, vai bậc, đáy nhọn như logo
    return (P('M46 40 V28 Q46 21 53 21 H58 V14 Q58 6 66 6 H94 Q102 6 102 14 V21 H107 Q114 21 114 28 V40 Z M69 15 H91 Q95 15 95 20 Q95 25 91 25 H69 Q65 25 65 20 Q65 15 69 15 Z', m.t).replace('<path', '<path fill-rule="evenodd"')
        + P(f'M38 38 H122 V{116+dai} L80 {144+dai} L38 {116+dai} Z', m.c) + trong)
CHU = 'M-9 -7 H9 M0 -12 V11 M-8 3 L-10 10 M8 3 L10 10'   # nét chữ giả
def ngoc_gian(m):  # hàng văn tự dọc chạy trên thẻ
    c = lambda x, y, k: G(L(CHU, NET, 3.2), f'translate({x} {y}) scale({k})')
    return quay(the(m, L('M47 47 H113 V111 L80 133 L47 111 Z', m.p, 3) + c(66, 65, .8) + c(94, 65, .8) + c(66, 90, .8) + c(94, 90, .8) + c(80, 113, .7)), 14)
CH = [CHU, 'M-8 -9 H8 V0 H-8 Z M0 -9 V10 M-10 10 H10', 'M-9 -6 H9 M-4 -11 V-2 M4 -11 V-2 M0 -6 L-9 9 M0 -2 L9 9']
def bia(m, x, y, w, h, k, ds):
    b = h / len(ds)
    nhan = R(x, y, w, h, m.p, 2, 2.8) + ''.join(G(L(d, NET, 2.1/k), f'translate({x+w/2} {y+b*(i+.5)}) scale({k})') for i, d in enumerate(ds))
    return G(P('M36 22 H128 V142 H36 Z', '#F4EFE2') + L('M34 139 H124 M125 26 V140', m.t, 2.4) + P('M28 14 H120 V134 H28 Z', m.c) + L('M44 14 V134', NET, 3) + ''.join(L(f'M28 {q} H44', NET, 3) for q in (32, 60, 88, 116)) + nhan, 'rotate(-6 80 80)')
def sach(m): return bia(m, 93, 23, 17, 46, .54, CH)
def lenh(m):      # lệnh bài: đầu mây, lòng ấn hiệu, tua
    v = 'M80 12 Q90 24 104 22 Q120 22 118 38 Q130 42 124 56 V112 Q102 116 80 130 Q58 116 36 112 V56 Q30 42 42 38 Q40 22 56 22 Q70 24 80 12 Z'
    return P(v, m.c) + P('M50 52 H110 V100 Q94 104 80 113 Q66 104 50 100 Z', 'none', 3, m.p) + P('M80 60 L94 78 L80 96 L66 78 Z', m.p, 3) + C(80, 34, 6, m.p, 3) + L('M80 130 V138', NET, 4) + P('M73 137 H87 L91 157 H69 Z', m.p, 3)
# ---------- CÔNG CỤ ----------
def mat(m, x, y, a, d=19, w=11):   # một mắt xích (rỗng lòng), trục dài theo góc a
    q = lambda c, t: f'<rect x="{-d}" y="{-w}" width="{2*d}" height="{2*w}" rx="{w}" fill="none" stroke="{c}" stroke-width="{t}"/>'
    return G(q(NET, 11) + q(m.t, 5), f'translate({x:.1f} {y:.1f}) rotate({a:.1f})')
def xich(m, ds, kin=False):        # các mắt móc nhau: mỗi chỗ giao có một bên trên, một bên dưới
    s = ''.join(mat(m, *v) for v in ds)
    for p, q in list(zip(ds, ds[1:])) + ([(ds[-1], ds[0])] if kin else []):
        mx, my = (p[0]+q[0])/2, (p[1]+q[1])/2; g = math.atan2(q[1]-p[1], q[0]-p[0]) + math.pi/2
        s += cat(tron(mx + 10.5*math.cos(g), my + 10.5*math.sin(g), 10), mat(m, *p))
    return s
def quai(m, x, y, k): return G(L('M-22 34 V0 A22 22 0 0 1 22 0 V34', NET, 15) + L('M-22 36 V0 A22 22 0 0 1 22 0 V36', m.p, 8), f'translate({x} {y}) scale({k})')
def o_khoa(m, x, y, k): return G(R(-38, 0, 76, 58, m.c, 9) + R(-38, 0, 76, 11, m.t, 4, 3) + C(0, 28, 7.5, NET, 0) + P('M-4 30 H4 L7 47 H-7 Z', NET, 0), f'translate({x} {y}) scale({k})')
def moc(m, x, y, v):   # vẽ lại mắt v tại (x,y) để nửa đó nằm trên càng khóa
    return cat(tron(x, y, 9), mat(m, *v))
def khoa(m):  # vòng xích khép kín, hai mắt cuối cùng xỏ vào càng khóa
    n = 9; ds = []
    for k in range(n):
        g = math.radians(113 + k * (314 / (n - 1)))
        ds.append((80 + 54*math.cos(g), 54 + 44*math.sin(g), math.degrees(math.atan2(44*math.cos(g), -54*math.sin(g))), 16, 8.5))
    a, b = ds[0], ds[-1]
    return xich(m, ds) + quai(m, 80, 102, .85) + moc(m, 61, a[1] + 9, a) + moc(m, 99, b[1] + 9, b) + o_khoa(m, 80, 120, .66)
def nha(m):       # lâu các nhỏ
    return (R(18, 136, 124, 16, m.t, 3) + R(36, 84, 88, 52, m.c, 2) + R(66, 98, 28, 38, m.t, 3, 3) + L('M80 98 V136', NET, 2.6) + R(44, 98, 14, 18, m.p, 2, 2.6) + R(102, 98, 14, 18, m.p, 2, 2.6)
        + P('M8 82 Q30 78 42 56 H118 Q130 78 152 82 Q150 90 140 90 H20 Q10 90 8 82 Z', m.p) + R(54, 38, 52, 20, m.c, 2) + P('M34 40 Q58 34 72 12 H88 Q102 34 126 40 Q122 46 116 46 H44 Q38 46 34 40 Z', m.p) + C(80, 8, 5, m.p, 3))
def tui(m):       # túi trữ vật / linh thú: miệng rút dây
    than = 'M60 50 C34 70 18 96 22 122 Q26 150 80 150 Q134 150 138 122 C142 96 126 70 100 50 Z'
    return P('M54 44 Q46 26 52 14 Q62 22 70 13 Q80 22 90 13 Q98 22 108 14 Q114 26 106 44 Z', m.c) + P(than, m.c, 0) + P('M108 58 C142 88 144 148 84 150 Q126 126 108 58 Z', m.t, 0) + P(than, 'none') + L('M66 62 Q60 74 58 84 M94 62 Q98 72 100 80', NET, 3) + R(50, 40, 60, 13, m.p, 6) + L('M58 50 Q40 60 38 78', NET, 7) + L('M58 50 Q40 60 38 78', m.p, 3) + C(38, 82, 6, m.p, 3)
def thoi(m):      # thoi bay: hai đầu nhọn, lòng rỗng
    return quay(P('M80 2 C104 40 106 118 80 158 C54 118 56 40 80 2 Z', m.c) + P('M80 2 C104 40 106 118 80 158 Q90 80 80 2 Z', m.t, 0) + P('M80 2 C104 40 106 118 80 158 C54 118 56 40 80 2 Z', 'none') + P('M80 48 C92 64 92 96 80 112 C68 96 68 64 80 48 Z', m.p, 3))
def but(m):       # linh bút
    return quay(R(74, 6, 12, 92, m.c, 5) + R(72, 14, 16, 8, m.p, 3, 3) + R(70, 92, 20, 14, m.p, 4) + P('M70 106 H90 Q98 126 80 156 Q62 126 70 106 Z', m.t) + L('M80 112 V132', NET, 2.4), 40)
def si(m):        # đôi cánh, dáng Phong Lôi Sí đã duyệt
    w = f'stroke="{NET}" stroke-width="7" stroke-linejoin="round"'
    c = (f'<path d="M8,-136 C30,-106 80,-98 112,-108 C134,-113 155,-124 168,-148 C169,-116 146,-93 118,-88 C133,-87 146,-94 155,-108 C151,-78 124,-64 94,-67 C107,-64 118,-69 127,-80 C112,-42 34,-44 8,-136Z" fill="{m.t}" {w}/>'
         f'<path d="M8,-136 C22,-160 40,-177 62,-186 C96,-202 126,-216 146,-256 C156,-232 150,-208 136,-194 C146,-194 154,-198 160,-204 C162,-178 150,-160 130,-152 C140,-149 148,-151 158,-160 C154,-130 134,-114 112,-112 C84,-100 40,-104 8,-136Z" fill="{m.c}" {w}/>'
         f'<path d="M8,-136 C28,-160 58,-174 88,-184 C102,-190 111,-200 116,-214 C120,-192 112,-176 100,-168 C108,-167 114,-169 121,-177 C116,-150 102,-139 88,-135 C96,-131 102,-132 110,-139 C104,-112 92,-103 80,-101 C88,-97 95,-98 102,-104 C90,-70 34,-72 8,-136Z" fill="{m.p}" {w}/>')
    c = G(c, 'translate(8 0)')
    return G(c + G(c, 'scale(-1 1)'), 'translate(80 82) scale(.4) translate(0 150)')

KHUNG_MOI = [
 ('Đan, dược', [('Đan dược', dan), ('Linh thảo', co), ('Linh hoa', hoa), ('Linh quả', qua), ('Linh thụ / mộc', cay), ('Linh sâm', sam)]),
 ('Khoáng, vật liệu, dịch', [('Tinh thể', tinh_the), ('Khối ngọc / kim', khoi), ('Sợi tơ', soi_to), ('Linh dịch', dich)]),
 ('Phù, lửa, lôi, khí', [('Phù lục', phu), ('Linh hỏa', lua), ('Lôi cầu', loi_cau)]),
 ('Giản, sách, lệnh', [('Ngọc giản', ngoc_gian), ('Sách', sach), ('Lệnh bài', lenh)]),
 ('Công cụ', [('Xích khóa', khoa), ('Lâu các / phủ', nha), ('Túi', tui), ('Thoi (toa)', thoi), ('Bút', but), ('Sí (đôi cánh)', si)]),
]
if __name__ == '__main__':
    N, s, y, i = 7, '', 10, 33
    for nhom, ds in KHUNG_MOI:
        s += f'<text x="14" y="{y+18}" font-size="19" font-weight="bold" fill="{NET}">{nhom}</text>'
        y += 28
        for k, (ten, f) in enumerate(ds):
            i += 1 + (i == 46)   # 47 đã bỏ
            s += o(10 + (k % N) * 192, y + (k // N) * 208, f'{i} {ten}', f(Mau()))
        y += ((len(ds) - 1) // N + 1) * 208 + 8
    xuat('khung-moi', s, 10 + 6 * 192, y)
