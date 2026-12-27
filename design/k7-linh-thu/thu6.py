"""Hàm chung đợt E (lô 4-44, 4-45): cá, cá mập, bạch tuộc, cây thành yêu, nửa người. `from thu6 import *` có cả thu5, thu4, chim4, bo4."""
import math

import ve_lua_chon as t
from dot4 import thuon_d, thuon_pts
from thu5 import *

M_ = lambda mat, k, x, y, doc=True, vien='#22262C': K.mat(K.But(ma('m6'), vien, K.NET), mat, k, x, y, doc)


def _diem(goc, doan, n=14):
    """Điểm giữa của dải thuôn và tỉ lệ dọc theo dải."""
    x0, y0 = goc
    ra = []
    for a, b, c, f, x, y in doan:
        for i in range(n):
            u = i / n; w = 1 - u
            ra.append((w ** 3 * x0 + 3 * w * w * u * a + 3 * w * u * u * c + u ** 3 * x, w ** 3 * y0 + 3 * w * w * u * b + 3 * w * u * u * f + u ** 3 * y))
        x0, y0 = x, y
    return ra


def giac_mut(goc, doan, day, mau, ben=1, tu=.3, den=.86, so=6):
    """Hàng giác mút chạy dọc một mép xúc tu; ben = +1/-1 chọn mép."""
    P = _diem(goc, doan); n = len(P) - 1; s = ''
    for j in range(so):
        i = max(1, min(n - 1, round(n * (tu + (den - tu) * j / (so - 1)))))
        dx, dy = P[i + 1][0] - P[i - 1][0], P[i + 1][1] - P[i - 1][1]
        L = math.hypot(dx, dy) or 1; r = day / 2 * (1 - .88 * i / n)
        s += e(P[i][0] + ben * dy / L * r * .42, P[i][1] - ben * dx / L * r * .42, r * .36, r * .36, mau, 0)
    return s


XT_SAU = [((-52, -124), [(-120, -110, -166, -140, -176, -196), (-180, -226, -202, -232, -204, -214)], 38, 1), ((52, -124), [(120, -110, 166, -140, 176, -196), (180, -226, 202, -232, 204, -214)], 38, -1),
          ((-34, -90), [(-56, -50, -70, -20, -98, -2), (-114, 8, -128, 0, -122, -12)], 36, -1), ((34, -90), [(56, -50, 70, -20, 98, -2), (114, 8, 128, 0, 122, -12)], 36, 1)]
XT_TRUOC = [((-54, -112), [(-110, -84, -150, -70, -180, -60), (-202, -52, -210, -70, -196, -80)], 40, 1), ((54, -112), [(110, -84, 150, -70, 180, -60), (202, -52, 210, -70, 196, -80)], 40, -1),
            ((-20, -96), [(-24, -56, -14, -26, -34, -2), (-44, 10, -60, 6, -56, -8)], 38, -1), ((22, -96), [(26, -56, 44, -30, 36, -4), (32, 10, 14, 10, 16, -4)], 38, -1)]
DAU_MUC = 'M-70,-104 C-100,-140 -112,-180 -106,-224 C-98,-282 -56,-314 0,-314 C56,-314 98,-282 106,-224 C112,-180 100,-140 70,-104 C40,-88 -40,-88 -70,-104Z'


def bach_tuoc(F, DM, S, mat, *, dau=None, mut=None, mat_k=1.15, tren='', truoc=XT_TRUOC, sau=XT_SAU, vien='#2A2E33', bong=True, giua='', mieng=None):
    """giua: lớp nằm giữa xúc tu sau và đầu (thân người mọc lên từ thân mực). Bạch tuộc nhìn thẳng: đầu bầu liền khối với bốn xúc tu trước, bốn xúc tu sau sẫm hơn. dau: d khác cho đầu; mut: màu giác mút; tren: chi tiết vẽ trên đầu trước mắt; mat=None thì không vẽ mặt."""
    D = dau or DAU_MUC; mut = mut or S
    s = (bong_dat(130) if bong else '') + lien_khoi([thuon_d(a, b, c) for a, b, c, _ in sau], DM, 3.4) + ''.join(giac_mut(a, b, c, mut, k) for a, b, c, k in sau) + giua
    s += lien_khoi([D] + [thuon_d(a, b, c) for a, b, c, _ in truoc], F, 3.6, vien) + ''.join(giac_mut(a, b, c, mut, k) for a, b, c, k in truoc) + tren
    if mat:
        s += M_(mat, mat_k, 0, -166) + (mieng or n_('M-18,-122 Q0,-132 18,-122', 4))
    return s


def ca_map(F, B, DM, mat, van='', them='', sau=''):
    """Cá mập nhìn chếch, đầu bên trái (dáng Ngân Quang Sa, lô 4-17). van: hoa văn cắt trong thân; them: vẽ sau cùng; sau: lớp sau thân."""
    T_ = 'M-186,-150 C-150,-206 -76,-236 0,-228 C70,-220 122,-196 168,-158 C124,-130 70,-104 6,-96 C-60,-90 -110,-100 -142,-120 C-160,-126 -176,-136 -186,-150Z'
    duoi = p('M150,-162 C166,-196 182,-230 208,-262 C212,-222 204,-192 190,-164 C200,-150 206,-136 206,-112 C184,-122 164,-138 150,-162Z', DM)
    vay = p('M-6,-222 C6,-262 34,-296 74,-312 C70,-278 74,-246 88,-212Z', DM) + p('M60,-108 C72,-88 92,-72 116,-66 C114,-88 108,-106 98,-124Z', DM)
    vay_xa = p('M-70,-104 C-88,-84 -96,-62 -94,-36 C-68,-48 -48,-68 -36,-98Z', DM)
    vay_gan = p('M-34,-122 C-8,-122 8,-108 12,-88 C18,-58 34,-36 60,-20 C16,-14 -22,-40 -40,-84 C-48,-104 -46,-120 -34,-122Z', DM) + n_('M-18,-104 C-8,-76 8,-54 30,-38', 2.8, F)
    bung = G.p('M-190,-146 C-140,-140 -60,-128 20,-138 C80,-146 130,-156 172,-160 L172,-60 L-190,-60Z', B, 0)
    mang = n_('M-62,-176 Q-52,-156 -62,-136 M-46,-178 Q-36,-156 -46,-134 M-30,-178 Q-20,-156 -30,-134', 3.6, DM)
    s = sau + vay_xa + duoi + vay + p(T_, F) + G.cat(ma('cm'), T_, bung + van + mang, 3.6) + vay_gan
    s += p('M-160,-132 C-140,-128 -114,-128 -92,-140 C-96,-120 -124,-110 -142,-120Z', '#5A2A34', 3) + p('M-152,-131 L-147,-121 L-140,-130Z M-134,-129 L-128,-118 L-121,-130Z M-115,-132 L-109,-121 L-103,-136Z', '#FFFFFF', 1.8)
    return s + e(-118, -172, 13, 14, mat, 3.2) + e(-120, -171, 6, 8, '#17191F', 0) + e(-123, -177, 3, 3.6, '#FFFFFF', 0) + n_('M-138,-186 L-102,-194', 5.4) + them


def ca25(F, B, DM, mat, *, vay_lung_=True):
    """Cá khung 25 đổi màu, bỏ bóng đất (đang bơi)."""
    return bo_bong(K.ca(K.M(F, B, DM, mat=mat)))


def nua_nguoi(da, dau, tay, *, dam='#00000022', y=0, them=''):
    """Nửa thân trên để trần (vai -196, eo -96) nối vào thân dưới của thú. tay: [(d tay, tâm bàn tay)], vẽ trước thân; vật cầm do nơi gọi chèn."""
    T = 'M-46,-196 C-64,-170 -56,-130 -46,-92 C-20,-80 20,-80 46,-92 C56,-130 64,-170 46,-196Z'
    s = p(T, da) + n_('M-28,-152 Q-14,-142 -2,-150 M28,-152 Q14,-142 2,-150 M0,-140 L0,-110', 3, dam) + them
    for d_, (x, y_) in tay:
        s += d.ong(d_, 21, da) + e(x, y_, 13, 13, da, 3.6)
    return G.dat(0, y, 1, s + dau)


def cay(TH, DM, LA, LA2, *, tan=None, mat='', re_dai=(), canh=None, bong=True, vo=True):
    """Đại thụ: gốc, rễ và cành liền một khối; tán lá là một khối liền, mảng sáng nằm trong. mat: nét mặt trên thân (thân rộng ±46, y -150..-40); re_dai: rễ thêm (gốc, đoạn, dày); tan: các (x, y, r); None là không lá."""
    than = 'M-46,-226 C-40,-160 -48,-90 -62,-46 C-72,-18 -104,-2 -140,8 C-100,14 -70,8 -46,-6 C-34,4 -20,14 -8,16 C2,14 14,4 24,-6 C48,10 88,14 134,6 C100,-4 74,-20 62,-46 C48,-90 40,-160 46,-226Z'
    canh = canh if canh is not None else [((-24, -196), [(-50, -224, -90, -230, -122, -262)], 34), ((24, -196), [(50, -224, 92, -226, 124, -258)], 34), ((0, -210), [(0, -240, 8, -270, 4, -306)], 40)]
    s = (bong_dat(130) if bong else '')
    if tan:
        s += ''
    s += lien_khoi([than] + [thuon_d(*q) for q in canh] + [thuon_d(*q) for q in re_dai], TH, 3.6, '#2A2E33')
    if vo:
        s += G.cat(ma('cay'), than, n_('M-30,-214 C-26,-190 -34,-180 -30,-164 M30,-210 C24,-190 34,-178 30,-160 M-40,-58 C-44,-36 -62,-20 -84,-6 M40,-56 C46,-34 62,-18 86,-4 M-4,-30 C-6,-14 -10,-4 -8,8 M8,-206 C4,-192 10,-182 6,-170', 3.4, DM), 0)
    if tan:
        tr = [f'M{x - r},{y} A{r},{r * .86:.0f} 0 1 1 {x + r},{y} A{r},{r * .86:.0f} 0 1 1 {x - r},{y}Z' for x, y, r in tan]
        s += lien_khoi(tr, LA, 3.6, '#2A2E33') + ''.join(n_(f'M{x - r * .62:.0f},{y - r * .2:.0f} Q{x - r * .3:.0f},{y - r * .66:.0f} {x + r * .2:.0f},{y - r * .62:.0f}', 5, LA2) for x, y, r in tan)
    return s + mat


TAN = ((-118, -262, 58), (118, -258, 58), (-64, -308, 60), (62, -310, 60), (0, -334, 54), (0, -266, 70))


def hoa_den(F, F2, NG, GAN, S):
    """Linh hoa đổi màu, đổi id clip để dùng nhiều lần."""
    s = d.linh_hoa()
    for a, b in (('#C9CBD3', F), ('#B7BAC6', F2), ('#8D90A0', NG), ('#A06474', GAN), ('#ECEDF2', S)):
        s = s.replace(a, b)
    k = ma('hd')
    return s.replace('"lh', f'"{k}').replace('#lh', f'#{k}')
