"""Các phương án A/B/C/D cho những khung user chưa duyệt (góp ý 2026-12-30). Chọn trên trang chon_server.py.
Chạy: python3 khung_chon.py -> khung-chon.png"""
import math
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from van_may import cuon as xoay
from khung_moi import guong, la, KHUNG_MOI

BONG = '#D9D2C2'   # bóng đổ trên mặt bàn
_n = [0]
def cat(d, s):     # cắt theo vùng d, id không trùng
    _n[0] += 1
    return f'<clipPath id="kc{_n[0]}"><path d="{d}"/></clipPath><g clip-path="url(#kc{_n[0]})">{s}</g>'
def tron(x, y, r): return f'M{x-r:.1f} {y:.1f} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z'
def day(d, f, w):  return L(d, NET, w + 6) + L(d, f, w)     # thân dạng ống có viền

# ---------- 34 ĐAN ----------
def vien(m, x, y, r, van=False):
    return (E(x + r*.18, y + r*.9, r*1.02, r*.26, BONG, 0) + C(x, y, r, m.c, 0)
        + cat(tron(x, y, r), P(f'M{x+r*.62:.1f} {y-r:.1f} Q{x+r*.75:.1f} {y+r*.6:.1f} {x-r*.7:.1f} {y+r*.8:.1f} L{x+r} {y+r*1.2:.1f} L{x+r*1.2:.1f} {y-r} Z', m.t, 0))
        + C(x, y, r, 'none', 3.6 if r > 16 else 3) + (P(xoay(x - r*.12, y - r*.05, r*.46, 200, 1, 1.4), 'none', max(2.6, r*.11), m.p) if van else ''))
def dan_a(m): return vien(m, 118, 42, 15) + vien(m, 40, 60, 22) + vien(m, 96, 104, 38, True)
def dan_b(m): return vien(m, 80, 36, 13) + vien(m, 118, 48, 16) + vien(m, 42, 54, 18) + vien(m, 86, 78, 23) + vien(m, 126, 100, 25) + vien(m, 50, 112, 33, True)
def dan_c(m):   # bình đan đứng phía sau, đan lăn ra trước
    b = 'M88 34 H114 V46 C136 54 144 72 140 92 Q136 110 101 110 Q66 110 62 92 C58 72 66 54 88 46 Z'
    return (E(106, 108, 44, 8, BONG, 0) + P(b, m.t) + R(84, 28, 34, 10, m.p, 4) + P('M90 28 Q90 10 101 10 Q112 10 112 28 Z', m.p) + R(80, 66, 42, 26, m.c, 3, 3)
        + vien(m, 128, 122, 15) + vien(m, 88, 126, 20) + vien(m, 40, 118, 28, True))
def dan_d(m):   # đĩa ngọc đựng đan
    return (E(80, 146, 40, 7, BONG, 0) + P('M62 126 H98 L106 146 H54 Z', m.t) + E(80, 112, 70, 22, m.p) + E(80, 108, 56, 15, m.t, 3)
        + ''.join(vien(m, *v) for v in ((80, 72, 17), (48, 86, 18), (112, 86, 18))) + vien(m, 80, 94, 23, True))

# ---------- 35 LINH THẢO ----------
def co_a(m):    # lan cỏ: lá dài rủ lệch nhau, một cành bông nhỏ
    l = lambda d, f: P(d, f, 3.4)
    bong = lambda x, y, a: G(P('M0 0 C-11 -3 -10 -15 0 -20 C10 -15 11 -3 0 0 Z', m.p, 3), f'translate({x} {y}) rotate({a})')
    return (l('M76 146 C70 104 44 72 8 84 C44 56 82 86 86 146 Z', m.t) + l('M78 146 C86 98 116 78 154 98 C122 62 78 82 72 146 Z', m.t)
        + day('M80 140 C82 100 92 62 88 22', m.t, 3) + bong(88, 24, 0) + bong(90, 44, 58) + bong(90, 60, -58) + bong(88, 78, 58)
        + l('M74 146 C74 92 52 40 20 22 C64 32 88 88 86 146 Z', m.c) + l('M78 146 C88 104 112 58 142 46 C122 74 98 108 90 146 Z', m.c)
        + P('M46 150 Q56 136 68 142 Q80 132 92 142 Q106 136 114 150 Z', m.p))
def co_b(m):    # linh chi: hai mũ xếp tầng
    mu = lambda x, y, k: G(P('M-46 6 C-50 -22 -22 -38 2 -36 C30 -36 50 -20 46 6 C30 16 -30 16 -46 6 Z', m.c) + L('M-32 0 C-30 -16 -14 -24 2 -23 C20 -23 32 -14 33 0', m.t, 4) + P('M-46 6 C-30 16 30 16 46 6 Q42 18 0 20 Q-42 18 -46 6 Z', m.p, 3), f'translate({x} {y}) scale({k})')
    return day('M80 146 C84 118 74 92 88 56', m.t, 9) + day('M80 128 C70 116 56 112 46 104', m.t, 7) + mu(90, 48, 1.12) + mu(42, 100, .68) + P('M46 150 Q58 136 72 142 Q86 134 98 142 Q110 138 118 150 Z', m.p)
def co_c(m):    # cành lá mọc đối, ngọn cong
    s = day('M70 152 C78 116 72 70 98 18', m.t, 4)
    for x, y, a, d in ((74, 128, -78, 46), (75, 122, 66, 50), (76, 98, -66, 46), (78, 92, 72, 48), (81, 68, -54, 40), (84, 62, 80, 42), (90, 42, -40, 30), (92, 38, 86, 32)):
        s += la(x, y, a, d, d*.26, m.c if a > 0 else m.t)
    return s + la(97, 24, 22, 24, 7, m.p, False)
def co_d(m):    # khóm lá cuốn hình trụ (dáng Nghê Thường Thảo)
    ong = lambda x, a, h, w, f: G(P(f'M{-w*.6:.0f} 0 L{-w} {-h} Q0 {-h-w*.9:.0f} {w} {-h} L{w*.6:.0f} 0 Z', f) + E(0, -h, w, w*.42, m.p, 3) + L(f'M{-w*.1:.0f} {-h+w*.5:.0f} Q{w*.4:.0f} {-h*.5:.0f} 0 -8', NET, 2.4), f'translate({x} 142) rotate({a})')
    return ong(66, -38, 76, 12, m.t) + ong(94, 38, 76, 12, m.t) + ong(72, -17, 100, 13, m.c) + ong(90, 18, 94, 13, m.c) + ong(80, 0, 112, 15, m.c) + P('M44 150 Q54 134 68 141 Q80 131 92 141 Q106 134 116 150 Z', m.p)

# ---------- 36 LINH HOA ----------
def canh(x, y, a, d, w, f, nhon=True):
    t = f'M0 0 C{-w*1.1:.1f} {-d*.3:.1f} {-w:.1f} {-d*.8:.1f} 0 {-d} C{w:.1f} {-d*.8:.1f} {w*1.1:.1f} {-d*.3:.1f} 0 0 Z' if nhon else f'M0 0 C{-w*1.2:.1f} {-d*.35:.1f} {-w*1.15:.1f} {-d:.1f} {-w*.25:.1f} {-d:.1f} Q0 {-d*.86:.1f} {w*.25:.1f} {-d:.1f} C{w*1.15:.1f} {-d:.1f} {w*1.2:.1f} {-d*.35:.1f} 0 0 Z'
    return G(P(t, f, 3.2), f'translate({x} {y}) rotate({a})')
def hoa_a(m):   # sen nở nhìn ngang, nhiều lớp, lá sen dưới
    s = day('M80 104 Q86 128 78 152', m.t, 5) + P('M80 140 C58 122 24 122 12 136 C28 152 60 154 80 140 Z', m.t) + P('M80 146 C96 130 128 128 146 140 C130 156 98 158 80 146 Z', m.t)
    for a in (-84, 84): s += canh(80, 104, a, 70, 15, m.t)
    for a in (-60, 60): s += canh(80, 106, a, 80, 19, m.c)
    for a in (-20, 20): s += canh(80, 104, a, 92, 19, m.t)
    for a in (-37, 37): s += canh(80, 108, a, 82, 20, m.c)
    return s + canh(80, 108, 0, 84, 22, m.c) + canh(80, 110, -20, 46, 13, m.p) + canh(80, 110, 20, 46, 13, m.p)
def hoa_b(m):   # mẫu đơn: ba lớp cánh xếp so le
    s = la(52, 104, -118, 50, 16, m.t) + la(108, 104, 118, 50, 16, m.t) + la(80, 112, 180, 44, 14, m.t)
    for n, d, w, f, l in ((7, 64, 25, m.c, 0), (6, 45, 20, m.t, 26), (5, 29, 14, m.c, 0)):
        s += ''.join(canh(80, 72, l + k*360/n, d, w, f, False) for k in range(n))
    return s + C(80, 72, 10, m.p, 3)
def hoa_c(m):   # bách hợp: phễu hoa nghiêng, đầu cánh cong ra, nhị dài, một nụ
    s = day('M70 154 C78 132 78 112 70 92', m.t, 4) + day('M76 124 C96 118 116 108 128 88', m.t, 3) + la(74, 146, -66, 50, 11, m.t) + la(76, 142, 70, 58, 12, m.t)
    s += G(canh(0, 0, -10, 36, 8, m.t) + canh(0, 0, 10, 38, 9, m.c), 'translate(127 92) rotate(18)')
    s += P('M70 90 C52 70 58 40 40 22 C62 20 72 36 74 60 Z', m.t) + P('M70 90 C88 68 86 44 106 26 C82 20 70 38 68 60 Z', m.t)
    nhi = ''.join(L(f'M70 74 Q{70+k*.5} 50 {70+k} {30+abs(k)*.3}', NET, 2.8) + E(70+k, 29+abs(k)*.3, 5, 3.2, m.p, 2.4) for k in (-13, 0, 13))
    return s + nhi + P('M70 96 C44 92 40 62 8 62 C22 44 58 46 70 78 Z', m.c) + P('M70 96 C98 92 100 64 130 62 C116 44 82 48 70 78 Z', m.c) + P('M70 98 C54 84 56 66 70 54 C84 66 86 84 70 98 Z', m.c)
def hoa_d(m):   # cành hoa mai: cành gầy, bông năm cánh và nụ
    b = lambda x, y, k, q: G(''.join(G(C(0, -14, 11, m.c, 3), f'rotate({a+q})') for a in range(0, 360, 72)) + ''.join(L(f'M0 0 L{11*math.sin(a):.1f} {-11*math.cos(a):.1f}', NET, 2) for a in (0, 1.26, 2.51, 3.77, 5.03)) + C(0, 0, 5.5, m.p, 2.6), f'translate({x} {y}) scale({k})')
    return (day('M18 150 C48 132 56 112 82 94 C104 78 112 52 138 18', m.t, 6) + day('M62 112 C58 88 46 74 40 50', m.t, 4) + day('M94 84 C112 88 124 96 136 112', m.t, 4)
        + C(40, 44, 8, m.p, 3) + C(140, 118, 8, m.p, 3) + C(140, 16, 7, m.p, 3) + b(54, 84, .85, 20) + b(118, 48, 1, 0) + b(84, 98, 1.35, 10))

# ---------- 38 LINH THỤ / MỘC ----------
def cay_a(m):   # cổ tùng: thân uốn, tán từng tầng dẹt
    tan = lambda x, y, k: G(P('M-40 8 C-50 -4 -36 -16 -26 -12 C-22 -26 -2 -28 6 -18 C16 -26 34 -20 32 -8 C46 -8 48 8 36 10 Q0 16 -40 8 Z', m.c) + L('M-22 0 Q-14 -8 -4 -1 M8 -4 Q18 -10 24 -2', m.t, 3), f'translate({x} {y}) scale({k})')
    than = P('M62 152 C76 134 68 118 56 104 C44 88 60 72 78 62 C86 56 86 48 82 38 L92 34 C100 50 98 62 88 70 C74 80 66 88 74 98 C90 114 92 134 104 152 Q82 144 62 152 Z', m.p)
    return day('M64 102 C48 100 40 96 34 88', m.p, 5) + day('M80 70 C100 76 112 78 122 74', m.p, 5) + than + tan(34, 82, .72) + tan(122, 70, .78) + tan(86, 34, 1.12)
def cay_b(m):   # trúc: ba thân có đốt, lá mũi mác
    def ong(x, h, w, a, f):
        n = 4; q = h / n
        return G(''.join(R(-w/2, -(k+1)*q + 1, w, q - 2, f, 3, 3.2) for k in range(n)) + ''.join(R(-w/2-2, -k*q - 2.5, w+4, 5, m.p, 2, 2.4) for k in range(1, n)), f'translate({x} 152) rotate({a})')
    ch = lambda x, y, *a: ''.join(la(x, y, k, 38, 7.5, m.c, False) for k in a)
    return ong(52, 118, 13, -7, m.t) + ong(112, 112, 13, 8, m.t) + ong(80, 142, 18, 0, m.c) + ch(42, 64, -118, -84, -48) + ch(122, 66, 116, 82, 46) + ch(90, 46, 62, 98, 30)
def cay_c(m):   # cổ thụ: gốc bè, rễ nổi, tán rộng một khối
    than = P('M20 150 C44 146 56 130 58 108 C58 94 50 84 40 76 L48 68 C58 74 66 80 70 86 L74 58 H88 L90 86 C96 78 104 74 112 68 L120 76 C108 86 102 96 102 108 C104 130 116 146 140 150 Q120 154 104 146 L96 154 L80 144 L64 154 L56 146 Q40 154 20 150 Z', m.p)
    tan = P('M26 86 C6 80 6 56 24 50 C22 30 44 20 56 28 C66 6 98 6 106 26 C122 18 142 32 136 50 C156 58 152 82 132 86 C118 94 106 86 100 82 C90 92 70 92 60 82 C52 90 38 92 26 86 Z', m.c)
    return than + tan + L('M38 62 Q48 72 60 62 M70 42 Q82 54 94 42 M102 64 Q112 74 124 62', m.t, 3.6) + L('M72 112 Q76 126 70 138 M88 110 Q86 124 92 136', NET, 2.6)
def cay_d(m):   # đoạn linh mộc: khúc gỗ có vòng năm, một nhánh lá
    return (E(86, 134, 60, 9, BONG, 0) + day('M96 70 C100 56 112 48 118 36', m.t, 6) + la(116, 42, -38, 34, 9, m.c) + la(116, 42, 48, 36, 9, m.c)
        + G(P('M-48 -28 H52 A15 28 0 0 1 52 28 H-48 Z', m.t) + L('M-22 -14 H26 M-10 0 H44 M-24 14 H16', NET, 2.6) + E(-48, 0, 17, 28, m.p) + E(-48, 0, 10, 17, 'none', 2.6) + E(-48, 0, 4, 7, 'none', 2.4), 'translate(82 98) rotate(-14)'))

# ---------- 39 LINH SÂM ----------
def reu(m, ds): return ''.join(L(d, NET, 6.6) + L(d, m.c, 2.4) for d in ds)
def tan_sam(m, x, y, k=1):   # tán sâm: cuống, ba chùm lá, chùm quả
    l = ''.join(la(0, -26, a, d, d*.27, m.t) for a, d in ((-98, 34), (98, 34), (-58, 38), (58, 38)))
    return G(day('M0 0 V-28', m.t, 3) + l + ''.join(C(a, b, 6, m.p, 2.8) for a, b in ((-6, -34), (6, -34), (0, -43))), f'translate({x} {y}) scale({k})')
def sam_a(m):   # nhân sâm hình người: vai, hai tay, hai chân, rễ tơ
    than = 'M72 56 C70 48 90 48 88 56 C90 62 98 64 106 70 C120 78 128 90 140 94 C126 100 112 94 101 88 C102 98 100 104 102 112 C106 128 114 138 118 154 C104 144 92 134 84 118 L80 114 L76 118 C70 134 58 146 42 154 C50 138 56 126 58 112 C60 104 58 98 59 88 C48 96 34 102 20 98 C34 90 42 78 54 70 C62 64 70 62 72 56 Z'
    return reu(m, ('M136 94 Q146 94 152 104', 'M24 98 Q14 98 8 108', 'M108 136 Q122 134 130 142', 'M54 134 Q40 132 32 140')) + tan_sam(m, 80, 54, .95) + P(than, m.c) + L('M70 76 Q78 80 88 76 M72 94 Q82 98 90 93 M66 106 Q72 109 78 106', m.p, 3.2)
def sam_b(m):   # củ sâm dài, đầu có đốt, chùm rễ dài buông xuống
    than = 'M68 44 C64 36 96 36 92 44 C108 48 110 66 104 80 C100 94 98 104 102 118 Q104 134 98 152 Q88 136 84 116 L80 108 C76 124 66 136 54 146 Q62 128 62 112 C62 98 58 92 54 80 C48 64 52 48 68 44 Z'
    r = reu(m, ('M104 74 C120 78 124 96 138 100', 'M100 96 C114 104 112 122 126 132', 'M56 76 C42 82 38 98 24 104', 'M60 98 C48 106 48 122 34 128', 'M92 130 Q100 142 114 150'))
    return r + tan_sam(m, 80, 42, .82) + P(than, m.c) + L('M62 58 Q78 64 96 58 M62 72 Q74 77 86 73 M72 88 Q84 92 96 87', m.p, 3.2)
def sam_c(m):   # Cửu Khúc: củ uốn khúc, thon dần xuống đuôi
    ds = [(80 + 22*math.sin(t*3*math.pi)*(1 - t*.3), 50 + 98*t, 16*(1 - t)**.55 + 2.5) for t in (i/60 for i in range(61))]
    than = ''.join(C(f'{x:.1f}', f'{y:.1f}', f'{r+3.6:.1f}', NET, 0) for x, y, r in ds) + ''.join(C(f'{x:.1f}', f'{y:.1f}', f'{r:.1f}', m.c, 0) for x, y, r in ds)
    return reu(m, ('M112 62 Q130 58 144 68', 'M60 92 Q42 86 28 98', 'M62 104 Q46 112 40 126', 'M96 122 Q114 120 126 130')) + tan_sam(m, 80, 40, .8) + than + L('M88 58 Q96 64 106 60 M58 84 Q66 90 74 86 M88 114 Q94 119 100 115', m.p, 3.2)

# ---------- 41 KHỐI NGỌC / KIM ----------
def thoi_goc(m, w=34, h=72):  # thoi mặt cắt: hai đầu nhọn, thắt đai mặt phẳng giữa
    v = f'M0 {-h} L{w} {-h*.28:.0f} V{h*.28:.0f} L0 {h} L{-w} {h*.28:.0f} V{-h*.28:.0f} Z'
    k = w * .3
    return P(v, m.c, 0) + P(f'M0 {-h} L{w} {-h*.28:.0f} V{h*.28:.0f} L0 {h} L{k:.0f} {h*.28:.0f} V{-h*.28:.0f} Z', m.t, 2.8) + L(f'M0 {-h} L{-k:.0f} {-h*.28:.0f} V{h*.28:.0f} L0 {h} M{-w} {-h*.28:.0f} H{w} M{-w} {h*.28:.0f} H{w}', NET, 2.8) + P(v, 'none')
def khoi_a(m): return G(thoi_goc(m), 'translate(80 80) rotate(28)')
def khoi_b(m):  # ba thoi chụm, lớn nhỏ
    return G(thoi_goc(m, 17, 42), 'translate(38 98) rotate(-24)') + G(thoi_goc(m, 17, 42), 'translate(124 94) rotate(26)') + G(thoi_goc(m, 27, 70), 'translate(80 78)')
def khoi_c(m):  # thỏi đúc hình thoi nằm, đặt trên mặt bàn
    v = 'M6 92 L46 58 H112 L154 80 L116 122 H48 Z'
    return E(84, 126, 62, 9, BONG, 0) + P(v, m.t) + P('M6 92 L46 58 H112 L154 80 L112 92 H48 Z', m.c, 3) + L('M48 92 V122 M112 92 L116 122', NET, 3) + P('M44 82 L62 68 H98 L118 76 L100 84 H60 Z', m.p, 3)
def khoi_d(m):  # quặng thô hình thoi, vân kim loại chạy trong
    v = 'M84 6 L106 34 L122 62 L114 98 L92 130 L74 154 L58 124 L40 96 L46 58 L64 32 Z'
    return quay(P(v, m.c) + P('M84 6 L106 34 L122 62 L114 98 L92 130 L74 154 L86 104 L92 58 Z', m.t, 2.8) + L('M64 32 L92 58 L122 62 M40 96 L86 104 L114 98 M46 58 L86 104', NET, 2.8) + P('M64 32 L92 58 L86 104 L46 58 Z', m.p, 2.8) + P(v, 'none'), 24)

# ---------- 43 LINH DỊCH ----------
def giot(m, x, y, k):
    d = 'M0 -46 C8 -26 28 -6 28 14 A28 28 0 0 1 -28 14 C-28 -6 -8 -26 0 -46 Z'
    return G(P(d, m.p, 0) + P(d, 'none', 3.6/k), f'translate({x} {y}) scale({k})')
def dich_a(m):  # bình tròn cổ ngắn phía sau, giọt lớn phía trước
    b = 'M66 32 H102 V48 C132 58 146 80 142 106 Q136 140 84 140 Q32 140 26 106 C22 80 36 58 66 48 Z'
    return E(84, 142, 56, 8, BONG, 0) + P(b, m.c) + cat(b, P('M112 40 Q132 100 80 146 H150 V40 Z', m.t, 0)) + P(b, 'none') + R(60, 24, 48, 12, m.t, 5) + giot(m, 58, 112, .92)
def dich_b(m):  # bình cổ cao lệch phải, ba giọt lớn nhỏ
    b = 'M90 12 H118 L112 24 V54 C136 64 146 84 142 110 Q138 142 104 142 Q70 142 66 110 C62 84 72 64 96 54 V24 Z'
    return E(100, 144, 48, 8, BONG, 0) + P(b, m.c) + cat(b, P('M116 40 Q136 104 96 146 H150 V40 Z', m.t, 0)) + P(b, 'none') + L('M96 54 H112', NET, 3) + giot(m, 50, 106, 1.02) + giot(m, 24, 62, .42) + giot(m, 50, 40, .3)
def dich_c(m):  # hồ lô phía sau, giọt phía trước
    b = 'M84 26 H100 C118 32 120 52 108 62 C138 70 148 96 138 120 Q128 142 92 142 Q56 142 46 120 C36 96 46 70 76 62 C64 52 66 32 84 26 Z'
    return E(92, 144, 50, 8, BONG, 0) + P(b, m.c) + cat(b, P('M108 24 Q112 60 112 62 Q142 108 92 148 H150 V24 Z', m.t, 0)) + P(b, 'none') + L('M74 63 H110', NET, 9) + L('M75 63 H109', m.p, 4) + R(83, 12, 18, 14, m.p, 4) + giot(m, 52, 110, .95)
def dich_d(m):  # bình nghiêng rót, giọt lớn hứng dưới, giọt vẫn ở trước
    b = 'M-14 -62 H14 V-44 C40 -36 48 -14 44 10 Q38 36 0 36 Q-38 36 -44 10 C-48 -14 -40 -36 -14 -44 Z'
    return G(P(b, m.c) + cat(b, P('M-50 6 Q0 26 50 6 V40 H-50 Z', m.t, 0)) + P(b, 'none') + R(-19, -70, 38, 11, m.t, 4), 'translate(98 62) rotate(-68)') + E(46, 146, 32, 7, m.p, 3) + giot(m, 38, 106, .8)

# ---------- 45 LINH HỎA ----------
def lua_a(m):   # nhiều lưỡi lửa, ba lớp
    return (P('M80 154 C36 154 14 126 22 94 C26 78 36 72 34 52 C46 58 52 68 52 78 C62 62 54 36 74 6 C76 30 98 38 100 62 C106 56 108 46 106 34 C124 48 122 66 130 78 C136 72 138 66 137 58 C150 80 148 104 140 120 C130 144 108 154 80 154 Z', m.c)
        + P('M80 150 C50 150 36 130 42 108 C45 96 54 92 56 80 C64 86 66 94 66 100 C76 90 74 70 80 56 C86 72 98 82 100 98 C106 94 108 88 108 82 C122 100 122 120 114 134 C106 146 94 150 80 150 Z', m.t, 3)
        + P('M80 148 C62 148 56 134 60 122 C64 112 76 108 78 90 C88 102 102 114 100 130 C98 142 90 148 80 148 Z', m.p, 3))
def lua_b(m):   # lửa cuộn: lưỡi uốn móc như lửa trong tranh cổ
    ngoai = P('M82 154 C44 156 18 132 24 100 C28 82 44 78 40 62 C38 54 30 52 24 56 C28 40 48 38 56 52 C60 60 58 68 60 74 C74 62 60 34 84 8 C80 28 90 34 100 40 C116 50 112 70 104 82 C116 80 124 70 120 60 C118 54 112 54 108 56 C114 42 134 46 136 64 C138 78 146 88 142 110 C138 138 114 154 82 154 Z', m.c)
    return ngoai + P('M82 148 C58 148 44 132 50 112 C54 100 68 98 70 84 C78 88 82 96 80 104 C90 102 94 92 92 84 C108 94 116 108 112 124 C108 140 98 148 82 148 Z', m.p, 3) + P(xoay(82, 124, 12, 90, 1, 1.3), 'none', 3.6, NET)
def lua_c(m):   # ngọn lửa lơ lửng: hạt lửa tròn, đuôi vút, tàn lửa rời
    tan = lambda x, y, k, a: G(P('M0 -14 C4 -6 9 -2 9 5 A9 9 0 0 1 -9 5 C-9 -2 -4 -6 0 -14 Z', m.p, 3), f'translate({x} {y}) rotate({a}) scale({k})')
    return (P('M74 152 C38 150 22 124 32 98 C40 78 62 74 68 52 C70 38 66 28 58 18 C84 20 98 38 96 58 C106 52 110 42 108 30 C130 48 142 80 134 110 C126 138 104 154 74 152 Z', m.c) + P('M56 140 C40 122 48 102 64 94 C78 86 86 78 88 68 C104 84 124 100 112 124 C104 142 76 150 56 140 Z', m.t, 3)
        + C(80, 118, 19, m.p, 3) + tan(36, 58, .9, -14) + tan(134, 34, .8, 16) + tan(86, 10, .55, 6))
def lua_d(m):   # hỏa liên: lửa mọc từ đài sen
    s = P('M80 116 C50 116 42 92 52 74 C56 66 60 62 60 50 C68 54 72 60 72 68 C82 54 72 30 84 6 C90 30 112 44 112 74 C116 98 104 116 80 116 Z', m.c) + P('M80 114 C64 114 60 100 66 90 C70 82 80 78 82 60 C92 74 102 86 98 100 C94 110 88 114 80 114 Z', m.p, 3)
    for a in (-80, 80): s += canh(80, 146, a, 66, 14, m.t)
    for a in (-52, 52): s += canh(80, 148, a, 60, 16, m.t)
    for a in (-25, 25): s += canh(80, 150, a, 50, 15, m.c)
    return s + canh(80, 152, 0, 46, 15, m.c)

# ---------- 46 LÔI CẦU ----------
def set_(ds, m, w=4.4): return ''.join(L(d, NET, w + 5) for d in ds) + ''.join(L(d, m.p, w) for d in ds)
def cau(m, r=50): return C(80, 80, r, m.c, 0) + cat(tron(80, 80, r), P(f'M{80+r*.55} {80-r} Q{80+r*.9} {80+r*.5} {80-r*.5} {80+r} H140 V20 Z', m.t, 0)) + C(80, 80, r, 'none')
def loi_a(m):   # tia rẽ nhánh chạy xuyên cầu, thò ra ngoài
    return cau(m) + set_(('M58 6 L70 34 L60 52 L82 74 L74 94 L98 114 L92 130 L110 156', 'M82 74 L104 62 L112 40 L138 24', 'M74 94 L50 100 L40 120 L16 128'), m, 4.6) + set_(('M104 62 L124 72', 'M50 100 L36 88', 'M60 52 L44 54'), m, 2.6)
def loi_b(m):   # tâm sáng, tia tỏa đều chạm vỏ cầu
    t = []
    for k in range(6):
        g = k * 60 + 8
        pt = lambda r, a: f'{80+r*math.sin(math.radians(g+a)):.1f} {80-r*math.cos(math.radians(g+a)):.1f}'
        t.append(f'M{pt(10,0)} L{pt(24,16)} L{pt(32,-10)} L{pt(50,6)}' + (f' L{pt(58,-5)} L{pt(74,3)}' if k % 2 == 0 else ''))
    return cau(m, 52) + set_(t, m, 3.6) + C(80, 80, 13, m.p)
def loi_c(m):   # lôi xoáy: ba tia sét uốn từ lõi ra vỏ cầu
    tia = []
    for a in (0, 120, 240):
        q = [(80 + r*math.sin(math.radians(a+g)), 80 - r*math.cos(math.radians(a+g))) for r, g in ((10, 0), (27, 12), (25, 44), (40, 56), (37, 88), (52, 100), (62, 124))]
        tia += ['M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in q), f'M{q[3][0]:.1f} {q[3][1]:.1f} L{80+52*math.sin(math.radians(a+48)):.1f} {80-52*math.cos(math.radians(a+48)):.1f}']
    return cau(m, 56) + set_(tia, m, 4.4) + C(80, 80, 12, m.p, 3.2)
def loi_d(m):   # cầu quấn hai vòng điện hồ
    vong = lambda a: G(set_(('M14 84 L30 96 L42 90 L58 102 L74 94 L90 104 L106 93 L120 98 L132 86 L148 88',), m, 4.2), f'rotate({a} 80 80)')
    return cau(m, 48) + vong(-32) + vong(148) + set_(('M80 64 L72 78 L88 82 L80 96',), m, 4.2)

# ---------- 47 LINH KHÍ ----------
def khi_a(m):   # vài sợi khí bay lên
    return ''.join(day(d, f, w) for d, f, w in (('M46 150 C20 118 72 96 46 62 C34 46 42 30 54 22', m.t, 5), ('M112 150 C138 120 90 98 116 66 C126 50 118 34 106 28', m.t, 5), ('M80 152 C48 118 112 90 80 54 C66 38 74 18 90 10', m.c, 9)))
def khi_b(m):   # nhị khí: hai luồng sáng tối quấn nhau
    a, b = 'M58 152 C20 118 140 100 102 60 C84 42 58 34 66 8', 'M102 152 C140 118 20 100 58 60 C76 42 102 34 94 8'
    return day(b, m.t, 11) + day(a, m.c, 11) + cat('M40 92 H120 V132 H40 Z', '') + cat('M66 28 H94 V54 H66 Z', day(b, m.t, 11))
def khi_c(m):   # cụm khí cuộn như mây
    return (P('M22 112 C4 104 10 78 32 80 C28 52 62 42 76 60 C88 36 126 46 120 74 C146 72 152 104 130 112 C120 128 96 126 88 116 C76 130 34 130 22 112 Z', m.c)
        + ''.join(P(xoay(x, y, r, g, q, 1.4), 'none', 4.4, c) for x, y, r, g, q, c in ((52, 84, 16, 200, 1, m.t), (100, 78, 18, 200, 1, m.p), (76, 106, 10, 200, 1, m.t))) + L('M30 142 Q46 132 62 142 T94 142 T126 140', m.t, 5))

# ---------- 48 NGỌC GIẢN (dáng logo) ----------
def the(m, trong='', dai=0):   # quai khoét lỗ, vai bậc, đáy nhọn như logo
    return (P('M46 40 V28 Q46 21 53 21 H58 V14 Q58 6 66 6 H94 Q102 6 102 14 V21 H107 Q114 21 114 28 V40 Z M69 15 H91 Q95 15 95 20 Q95 25 91 25 H69 Q65 25 65 20 Q65 15 69 15 Z', m.t).replace('<path', '<path fill-rule="evenodd"')
        + P(f'M38 38 H122 V{116+dai} L80 {144+dai} L38 {116+dai} Z', m.c) + trong)
CHU = 'M-9 -7 H9 M0 -12 V11 M-8 3 L-10 10 M8 3 L10 10'   # nét chữ giả
def gian_a(m):  # logo đơn giản: vòng tròn và lá trúc
    l = ''.join(la(80, 104, a, d, 7, m.p, False) for a, d in ((-34, 40), (0, 46), (34, 40)))
    return the(m, C(80, 82, 31, 'none', 3.6, m.p) + l)
def gian_b(m):  # hàng văn tự dọc chạy trên thẻ
    c = lambda x, y, k: G(L(CHU, NET, 3.2), f'translate({x} {y}) scale({k})')
    return quay(the(m, L('M47 47 H113 V111 L80 133 L47 111 Z', m.p, 3) + c(66, 65, .8) + c(94, 65, .8) + c(66, 90, .8) + c(94, 90, .8) + c(80, 113, .7)), 14)
def gian_c(m):  # hai thẻ xếp lệch
    return G(quay(the(m), -16), 'translate(4 14) scale(.84)') + G(quay(the(m, C(80, 82, 25, m.p, 3.2) + G(L(CHU, NET, 3.4), 'translate(80 82) scale(1.15)')), 12), 'translate(22 12) scale(.86)')
def gian_d(m):  # thẻ thon dài, dây tua xỏ quai
    than = G(the(m, L('M62 54 V112 M80 54 V122 M98 54 V104', m.t, 4.4)), 'translate(24 6) scale(.7 .96)')
    return quay(than + day('M80 24 C96 2 122 10 120 36 V62', m.p, 3) + P('M113 62 H127 L131 88 H109 Z', m.p, 3), 8)

# ---------- 49 SÁCH ----------
def chu_that(s, x, y, co):
    return ''.join(f'<text x="{x}" y="{y+k*co*1.08:.1f}" font-size="{co}" text-anchor="middle" font-weight="700" font-family="Noto Serif CJK SC,Noto Serif CJK JP,Noto Sans CJK SC,serif" fill="{NET}">{c}</text>' for k, c in enumerate(s))
def bia(m, nhan): return G(P('M36 22 H128 V142 H36 Z', '#F4EFE2') + L('M34 139 H124 M125 26 V140', m.t, 2.4) + P('M28 14 H120 V134 H28 Z', m.c) + L('M44 14 V134', NET, 3) + ''.join(L(f'M28 {y} H44', NET, 3) for y in (32, 60, 88, 116)) + nhan, 'rotate(-6 80 80)')
def sach_a(m): return bia(m, R(70, 26, 34, 82, m.p, 2, 3) + chu_that('道經', 87, 60, 29))
def sach_b(m): return bia(m, R(74, 26, 30, 88, m.p, 2, 3) + ''.join(G(L(d, NET, 3.2), f'translate(89 {y})') for y, d in ((44, CHU), (70, 'M-8 -9 H8 V0 H-8 Z M0 -9 V10 M-10 10 H10'), (96, 'M-9 -6 H9 M-4 -11 V-2 M4 -11 V-2 M0 -6 L-9 9 M0 -2 L9 9'))))
def sach_c(m):  # sách dày đặt nghiêng, thấy gáy giấy
    return (P('M22 44 L104 20 L146 118 L62 146 Z', m.t) + P('M22 44 L22 58 L62 158 L62 146 Z', m.t) + P('M62 146 L146 118 V130 L62 158 Z', '#F4EFE2') + L('M66 151 L144 125', NET, 2) + P('M22 44 L104 20 L146 118 L62 146 Z', m.c)
        + L('M36 40 L76 141', NET, 3) + G(R(-17, -38, 34, 76, m.p, 2, 3) + chu_that('仙書', 0, -6, 27), 'matrix(.96 -.28 .39 .92 93 80)'))
def sach_d(m):  # quyển trục nửa mở, có nhãn chữ
    return P('M40 30 H120 V128 H40 Z', '#F4EFE2') + R(62, 42, 36, 74, m.p, 2, 3) + chu_that('天書', 80, 74, 28) + ''.join(R(24, y, 112, 18, m.c, 7) + R(12, y+3, 14, 12, m.p, 3, 3) + R(134, y+3, 14, 12, m.p, 3, 3) for y in (16, 124))

# ---------- 51 XÍCH KHÓA ----------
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
def khoa_a(m):  # vòng nối xỏ qua càng khóa, hai dây xích móc vào vòng
    v = (80, 47, 0, 15, 15); t = [(8, 8, 24), (33, 18, 24), (58, 30, 32)]; ph = [(160-x, y, -a) for x, y, a in t]
    s = xich(m, t + [v]) + xich(m, ph) + cat('M80 20 H112 V46 H80 Z', mat(m, *v)) + cat(tron(97, 33, 7), mat(m, *ph[-1]))
    return G(s + quai(m, 80, 74, .95) + moc(m, 92, 56, v) + o_khoa(m, 80, 98, .98), 'translate(7 9) scale(.91)')
def khoa_b(m):  # xích kéo chéo, mắt cuối xỏ qua càng khóa
    ds = [(140, 14, 145), (117, 32, 140), (95, 53, 132)]
    return xich(m, ds) + quai(m, 72, 74, 1.05) + moc(m, 97, 65, ds[2]) + o_khoa(m, 72, 100, 1)
def khoa_c(m):  # vòng xích khép kín, hai mắt cuối cùng xỏ vào càng khóa
    n = 9; ds = []
    for k in range(n):
        g = math.radians(113 + k * (314 / (n - 1)))
        ds.append((80 + 54*math.cos(g), 54 + 44*math.sin(g), math.degrees(math.atan2(44*math.cos(g), -54*math.sin(g))), 16, 8.5))
    a, b = ds[0], ds[-1]
    return xich(m, ds) + quai(m, 80, 102, .85) + moc(m, 61, a[1] + 9, a) + moc(m, 99, b[1] + 9, b) + o_khoa(m, 80, 120, .66)

CHON = [   # (số, tên, góp ý của user, [(mã, mô tả, hàm)])
 (34, 'Đan dược', 'Bố trí như đặt trên bàn, có xa gần, to nhỏ', [('A', 'Ba viên, viên lớn ở trước', dan_a), ('B', 'Sáu viên rải từ xa đến gần', dan_b), ('C', 'Bình đan phía sau, đan phía trước', dan_c), ('D', 'Đan bày trên đĩa có chân', dan_d)]),
 (35, 'Linh thảo', 'Vẽ lại, đưa option', [('A', 'Lan cỏ, lá rủ, cành bông nhỏ', co_a), ('B', 'Linh chi hai mũ', co_b), ('C', 'Cành lá mọc đối', co_c), ('D', 'Khóm lá cuốn ống (Nghê Thường Thảo)', co_d)]),
 (36, 'Linh hoa', 'Đơn điệu quá', [('A', 'Sen nở nhiều lớp', hoa_a), ('B', 'Mẫu đơn ba lớp cánh', hoa_b), ('C', 'Bách hợp, một bông một nụ', hoa_c), ('D', 'Cành mai', hoa_d)]),
 (38, 'Linh thụ / mộc', 'Chưa giống', [('A', 'Cổ tùng, tán từng tầng', cay_a), ('B', 'Trúc (hợp Kim Lôi Trúc, Thiên Lôi Trúc)', cay_b), ('C', 'Cổ thụ gốc bè, rễ nổi', cay_c), ('D', 'Khúc linh mộc (hợp Dưỡng Hồn Mộc)', cay_d)]),
 (39, 'Linh sâm', 'Chưa giống nhân sâm', [('A', 'Củ hình người, có tán lá và quả', sam_a), ('B', 'Củ dài, nhiều rễ buông', sam_b), ('C', 'Củ uốn khúc (Cửu Khúc Linh Sâm)', sam_c)]),
 (41, 'Khối ngọc / kim', 'Có thể dùng hình con thoi', [('A', 'Một thoi lớn cắt mặt', khoi_a), ('B', 'Ba thoi lớn nhỏ', khoi_b), ('C', 'Thỏi đúc nằm ngang', khoi_c), ('D', 'Quặng thô dáng thoi', khoi_d)]),
 (43, 'Linh dịch', 'Giọt nước, đứng sau là một cái bình', [('A', 'Bình tròn', dich_a), ('B', 'Bình cổ cao, thêm giọt nhỏ', dich_b), ('C', 'Hồ lô', dich_c), ('D', 'Bình nghiêng rót', dich_d)]),
 (45, 'Linh hỏa', 'Đơn giản quá', [('A', 'Nhiều lưỡi, ba lớp', lua_a), ('B', 'Lửa cuộn kiểu tranh cổ', lua_b), ('C', 'Lửa lơ lửng có lõi và tàn lửa', lua_c), ('D', 'Lửa trên đài sen', lua_d)]),
 (46, 'Lôi cầu', 'Ở giữa vẽ cái khác hoặc tia sét đẹp hơn', [('A', 'Sét rẽ nhánh xuyên cầu', loi_a), ('B', 'Tâm sáng, tia tỏa ra vỏ', loi_b), ('C', 'Ba tia sét xoáy quanh lõi', loi_c), ('D', 'Điện hồ quấn quanh cầu', loi_d)]),
 (47, 'Linh khí', 'Có thực sự là pháp bảo không?', [('A', 'Vài sợi khí bay lên', khi_a), ('B', 'Hai luồng khí quấn nhau', khi_b), ('C', 'Cụm khí cuộn', khi_c)]),
 (48, 'Ngọc giản', 'Đã có mẫu từ logo, vẽ cách điệu lại', [('A', 'Thẻ logo, vòng tròn và lá trúc', gian_a), ('B', 'Thẻ logo, văn tự phủ thẻ', gian_b), ('C', 'Hai thẻ xếp lệch', gian_c), ('D', 'Thẻ thon dài, có dây tua', gian_d)]),
 (49, 'Sách', 'Thêm chữ vào ô chữ nhật dài', [('A', 'Chữ Hán 道經 (Đạo Kinh)', sach_a), ('B', 'Nét chữ giả, không mang nghĩa', sach_b), ('C', 'Sách dày đặt nghiêng, chữ 仙書 (Tiên Thư)', sach_c), ('D', 'Quyển trục, chữ 天書 (Thiên Thư)', sach_d)]),
 (51, 'Xích khóa', 'Càng khóa móc vào xích, các mắt xích móc vào nhau', [('A', 'Xích võng hai bên, khóa ở giữa', khoa_a), ('B', 'Khóa treo cuối dây xích', khoa_b), ('C', 'Vòng xích khép kín', khoa_c)]),
]
GHI_CHU = {47: 'Không. Truyện không có pháp bảo nào tên “Linh khí”. Đây là nhóm do Claude tự gom từ các mục Hỗn độn nhị khí, Linh Tuyền Tà Quang, Nguyên Từ Thần Quang, Địa Sát Âm Khí. Đề xuất: bỏ khung này, món nào thật sự cần thì vẽ riêng.'}
CU = {33 + i + 1: f for i, (_, f) in enumerate(x for _, ds in KHUNG_MOI for x in ds)}
if __name__ == '__main__':
    s = ''
    for h, (so, ten, _, ds) in enumerate(CHON):
        cot, hang = (h % 2) * 790, h // 2
        for k, (ma, _, f) in enumerate(ds):
            s += o(10 + cot + k*192, 10 + hang*208, f'{so}{ma} {ten}', f(Mau()))
    xuat('khung-chon', s, 1570, 10 + ((len(CHON)+1)//2)*208)
