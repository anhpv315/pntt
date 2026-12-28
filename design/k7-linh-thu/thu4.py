"""Bộ hàm thú cho đợt 4 từ lô 4-22: dơi, sư tử, đầu ngựa, đầu gấu, dáng vượn thay đầu. from thu4 import *"""
import math
from chim4 import *


def doi_bay(F, MANG, XUONG, mat, *, TAI=None, nanh=1.0, bung=None, them='', dau_them=''):
    """Dơi xòe cánh nhìn thẳng, treo giữa không, tâm thân (0,-130): cánh màng có xương (d.mot_canh), tai lớn, mũi hếch, nanh. nanh: hệ số dài."""
    canh = d.doi_(G.dat(-8, 6, 1.04, d.mot_canh(XUONG, MANG)))
    chan = d.doi_(n_('M14,-74 L18,-52', 9, '#2A2E33') + n_('M14,-74 L18,-52', 3.6, XUONG) + ''.join(p(f'M{x - 3},-54 C{x - 5},-44 {x - 3},-38 {x},-34 C{x + 3},-40 {x + 4},-46 {x + 3},-54Z', XUONG, 2.4) for x in (11, 18, 25)))
    than = p('M0,-176 C34,-176 46,-150 42,-118 C38,-88 18,-66 0,-62 C-18,-66 -38,-88 -42,-118 C-46,-150 -34,-176 0,-176Z', F) + p('M0,-160 C20,-160 26,-140 24,-118 C20,-98 10,-88 0,-84 C-10,-88 -20,-98 -24,-118 C-26,-140 -20,-160 0,-160Z', bung or MANG, 0) + n_('M-12,-128 Q-6,-120 0,-128 Q6,-120 12,-128 M-6,-108 Q0,-101 6,-108', 3, F)
    tai = d.doi_(p('M12,-232 C16,-268 34,-296 60,-308 C66,-280 62,-248 48,-222Z', F) + p('M24,-236 C28,-262 38,-280 53,-292 C56,-272 52,-250 42,-230Z', TAI or MANG, 0))
    dau = p('M0,-250 C36,-250 58,-228 58,-198 C58,-168 34,-150 0,-150 C-34,-150 -58,-168 -58,-198 C-58,-228 -36,-250 0,-250Z', F)
    dau += d.doi_(e(27, -206, 12, 13, mat, 3.2) + e(26, -205, 5, 8, '#1A1C20', 0) + e(23, -210, 3, 3.4, '#FFFFFF', 0) + n_('M12,-222 L42,-230', 5))
    dau += p('M-11,-184 C-10,-196 -4,-198 0,-192 C4,-198 10,-196 11,-184 Q0,-176 -11,-184Z', TAI or MANG, 3) + d.doi_(e(4.6, -185, 1.8, 2.4, '#1A1C20', 0))
    h = 15 * nanh
    dau += p('M-24,-172 Q0,-164 24,-172 Q18,-157 0,-157 Q-18,-157 -24,-172Z', '#3A1018', 3) + d.doi_(p(f'M9,-170 L13,{-170 + h:.0f} L18,-171Z', '#FFFFFF', 2.2))
    return canh + chan + than + them + tai + dau + dau_them


def bom_su_tu(F, NET, TAI, tam=(0, -158), N=16):
    """Bờm sư tử và tai tròn, chèn vào khung 01 bằng d.chen_dau (theo tuyet_hong đã duyệt)."""
    q = ''
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        am = (a0 + a1) / 2
        q += (f'M{104 * math.sin(a0):.0f},{tam[1] - 98 * math.cos(a0):.0f}' if not i else '') + f' Q{132 * math.sin(am):.0f},{tam[1] - 122 * math.cos(am):.0f} {104 * math.sin(a1):.0f},{tam[1] - 98 * math.cos(a1):.0f}'
    s = p(q + 'Z', F) + n_(''.join(f'M{96 * math.sin(a):.0f},{tam[1] - 90 * math.cos(a):.0f} L{112 * math.sin(a):.0f},{tam[1] - 108 * math.cos(a):.0f} ' for a in (2 * math.pi * (i + .5) / N for i in range(N))), 2.6, NET)
    return s + d.doi_(e(62, -226, 17, 15, TAI) + e(62, -224, 8, 7, NET, 0))


def chom_duoi(F, NET):
    """Chùm lông chóp đuôi sư tử, chèn trước đầu khung 01."""
    return p('M133,-238 C122,-252 128,-272 142,-284 C156,-272 162,-252 151,-238 C146,-233 138,-233 133,-238Z', F) + n_('M142,-276 L142,-246 M134,-258 L138,-244 M150,-258 L146,-244', 2.4, NET)


def su_tu(mau, bom, net, mat):
    """Sư tử khung 01 chưa qua d.T: mau = (thân, chân xa, yếm)."""
    s = G.bo(thu_goc(mau, mat), *d.TAI01, 'M-11,-232')
    s = d.chen_dau(s, bom_su_tu(bom, net, mau[0]))
    return s.replace(d.DAU01, chom_duoi(bom, net) + d.DAU01, 1)


def dau_ngua(F, MOM, BOM, mat, sung=''):
    """Đầu ngựa nhìn thẳng, tâm (0,0), mặt dài hẹp, mõm (0,58), bờm trên trán."""
    s = sung + d.doi_(p('M18,-62 C16,-90 28,-108 42,-116 C52,-96 52,-74 42,-54Z', F) + p('M27,-68 C28,-84 34,-94 40,-100 C44,-86 43,-74 38,-62Z', MOM, 0))
    s += p('M0,-72 C34,-72 52,-52 50,-20 C48,10 38,28 38,52 C38,78 22,90 0,90 C-22,90 -38,78 -38,52 C-38,28 -48,10 -50,-20 C-52,-52 -34,-72 0,-72Z', F)
    s += p('M0,38 C22,36 38,44 38,58 C38,80 22,90 0,90 C-22,90 -38,80 -38,58 C-38,44 -22,36 0,38Z', MOM, 3.4)
    s += d.doi_(e(30, -14, 10, 12, mat, 3.2) + e(30, -13, 4.6, 7, '#1A1C20', 0) + e(27, -18, 2.6, 3.2, '#FFFFFF', 0) + n_('M16,-32 L44,-36', 5) + e(15, 56, 4.4, 6, '#2A2326', 0))
    s += n_('M-20,74 Q0,82 20,74', 3) + p('M-20,-66 C-26,-90 -10,-104 4,-108 C2,-98 12,-98 22,-100 C16,-88 24,-78 20,-62 C14,-52 8,-40 2,-30 C-2,-44 -14,-52 -20,-66Z', BOM, 3.4)
    return s


def dau_gau(F, MOM, mat, TAI=None):
    """Đầu gấu nhìn thẳng, tâm (0,0), rộng ±78: tai tròn nhỏ, mặt bè, mõm ngắn nhô."""
    s = d.doi_(e(56, -58, 23, 22, F) + e(56, -56, 11, 11, TAI or MOM, 0))
    s += p('M0,-76 C44,-76 78,-46 80,-4 C82,30 64,46 48,60 C34,74 18,80 0,80 C-18,80 -34,74 -48,60 C-64,46 -82,30 -80,-4 C-78,-46 -44,-76 0,-76Z', F)
    s += e(0, 36, 34, 28, MOM, 3.2) + p('M-14,18 Q0,10 14,18 Q10,32 0,34 Q-10,32 -14,18Z', '#2A2326', 2) + n_('M0,34 V44 M-16,46 Q-8,54 0,44 Q8,54 16,46', 3)
    return s + d.doi_(e(34, -10, 10, 11, mat, 3.2) + e(33, -9, 4.8, 6.4, '#1A1C20', 0) + e(30, -13, 2.6, 3, '#FFFFFF', 0) + n_('M18,-26 L50,-32', 5.4))


DAU04 = '<g transform="translate(0,-66) scale(.86)"'


def dung(long_, bung, dau, *, da=None, y_dau=-200, k_dau=.92, cam='', sau='', them=''):
    """Thú đứng hai chân: thân khung 04 (tay buông, bàn tay (±88,-50)), thay đầu bằng dau (tâm (0,0)). cam: vật cầm tay phải, chèn sau bàn tay, tâm (88,-50)."""
    s = G.to(G.doc('04'), {'#53565F': long_, '#B3A299': da or long_, '#757983': bung})
    s = s[:s.index(DAU04)]
    if cam:
        s = G.truoc(s, '<path d="M76,-68', cam)
    return d.T(sau + s + them + G.dat(0, y_dau, k_dau, dau))


def xoa(mau, can='#6A5238', goc=10, dai=1.0):
    """Cương xoa (đinh ba) cầm tay phải khung 04, tâm bàn tay (88,-50)."""
    s = p(f'M-6,76 L-6,{-150 * dai:.0f} L6,{-150 * dai:.0f} L6,76Z', can, 3.2)
    y = -150 * dai
    s += G.dat(0, y, 1, p('M-6,6 L-6,-12 C-30,-12 -36,-30 -34,-66 C-26,-54 -24,-40 -22,-30 C-16,-26 -10,-26 -6,-28 L-6,-62 L0,-84 L6,-62 L6,-28 C10,-26 16,-26 22,-30 C24,-40 26,-54 34,-66 C36,-30 30,-12 6,-12 L6,6Z', mau, 3.2))
    return G.dat(88, -50, 1, s, goc)


def phao(ma, mau, k=1):
    """Hào quang mềm ôm quanh con vật đang bay."""
    return nhoe(ma, e(0, -160, 170 * k, 150 * k, mau, 0), .5, 20)


def dau_de(F, MOM, mat, SUNG='#D9CDB4', nanh=True):
    """Đầu sơn dương nhìn thẳng, tâm (0,0): sừng dài cong về sau, tai ngang, râu cằm."""
    s = d.doi_(p('M14,-54 C22,-92 56,-118 92,-108 C112,-100 116,-78 104,-64 C98,-82 84,-90 68,-84 C52,-78 44,-62 42,-44Z', SUNG) + n_('M34,-86 L46,-72 M54,-102 L60,-84 M78,-108 L78,-88 M98,-98 L92,-82', 2.8, '#6E6048') + p('M48,-22 C68,-36 92,-34 104,-22 C92,-8 70,-4 50,-8Z', F))
    s += p('M-14,74 C-14,96 -6,108 0,116 C6,108 14,96 14,74Z', MOM, 3.2) + p('M0,-62 C34,-62 54,-42 52,-10 C50,20 36,36 32,56 C28,76 16,84 0,84 C-16,84 -28,76 -32,56 C-36,36 -50,20 -52,-10 C-54,-42 -34,-62 0,-62Z', F)
    s += d.doi_(G.p('M14,-14 C24,-28 42,-28 48,-20 C42,-6 26,-2 14,-14Z', mat, 3) + e(31, -15, 7, 3.4, '#1A1C20', 0) + n_('M12,-28 L46,-36', 5)) + p('M-13,38 Q0,30 13,38 Q8,50 0,52 Q-8,50 -13,38Z', '#2A2326', 2)
    if nanh:
        s += p('M-22,58 Q0,64 22,58 Q18,76 0,76 Q-18,76 -22,58Z', '#4A1218', 3) + d.doi_(p('M8,60 L12,74 L17,59Z', '#FFFFFF', 2))
    else:
        s += n_('M-14,62 Q0,70 14,62', 3)
    return s


def dau_hoan(F, SOC, mat, nanh=True):
    """Đầu hoan (lửng) nhìn thẳng, tâm (0,0): mặt trắng hai sọc sẫm qua mắt, mõm nhọn, tai tròn nhỏ."""
    s = d.doi_(e(50, -52, 16, 15, SOC) + e(50, -50, 7, 7, '#FFFFFF', 0))
    V_ = 'M0,-70 C40,-70 72,-44 70,-4 C68,24 44,34 30,54 C22,68 12,74 0,74 C-12,74 -22,68 -30,54 C-44,34 -68,24 -70,-4 C-72,-44 -40,-70 0,-70Z'
    s += p(V_, F) + G.cat(f'hoan{SOC[1:]}', V_, d.doi_(G.p('M16,-80 C44,-70 56,-30 50,4 C44,28 30,36 20,46 C16,20 12,-30 16,-80Z', SOC, 0)), 3.6)
    s += d.doi_(e(33, -8, 10, 11, mat, 3) + e(32, -7, 4.6, 6.4, '#1A1C20', 0) + e(29, -11, 2.6, 3, '#FFFFFF', 0) + n_('M18,-24 L48,-30', 5)) + p('M-13,42 Q0,34 13,42 Q9,56 0,58 Q-9,56 -13,42Z', '#2A2326', 2) + n_('M0,58 V64 M-14,64 Q-7,72 0,64 Q7,72 14,64', 3)
    return s + (d.doi_(p('M7,67 L10,78 L14,66Z', '#FFFFFF', 2)) if nanh else '')


def nen(D_, day, mau, vien='#2A2E33', them=7):
    """Nét xương: kẻ viền mọi đoạn trước, tô ruột sau, liền khối."""
    return n_(D_, day + them, vien) + n_(D_, day, mau)


def chim_xuong(F, S, dau, *, canh=None, chan='#D9D4C4'):
    """Bộ xương chim xòe cánh. F xương thân, S nét khớp; canh: danh sách màu xương lông (từ ngoài vào); dau: chuỗi đầu và cổ đã đặt chỗ."""
    C = canh or [F] * 6
    long_ = (('M144,-240 L176,-164', 0), ('M126,-224 L154,-138', 1), ('M106,-206 L128,-118', 2), ('M86,-190 L102,-108', 3), ('M66,-172 L78,-104', 4), ('M50,-156 L56,-108', 5))
    w = d.doi_(''.join(nen(q, 8, C[i % len(C)]) for q, i in long_) + nen('M30,-140 L86,-190 L146,-242', 11, F) + e(86, -190, 8, 8, F, 3) + e(146, -242, 7, 7, F, 3))
    duoi = ''.join(G.dat(0, -66, 1, nen('M0,0 L0,46', 8, C[i % len(C)]), g) for i, g in enumerate((-26, 26, 0)))
    ch = d.doi_(nen('M14,-70 L24,-40 L22,-8', 8, F) + ''.join(p(f'M{x - 4},-10 C{x - 6},2 {x - 2},10 {x + (x - 22) * .4:.0f},16 C{x + 4},8 {x + 6},0 {x + 4},-10Z', chan, 2.6) for x in (12, 22, 33)))
    suon = nen('M0,-164 V-66', 13, F) + ''.join(d.doi_(nen(f'M4,{y} C{26 * k:.0f},{y - 8} {44 * k:.0f},{y + 4} {40 * k:.0f},{y + 24} C{34 * k:.0f},{y + 32} {22 * k:.0f},{y + 34} {14 * k:.0f},{y + 32}', 6.5, F, them=6)) for y, k in ((-152, 1), (-128, 1.02), (-106, .86))) + p('M-22,-78 C-12,-88 12,-88 22,-78 C20,-62 8,-58 0,-60 C-8,-58 -20,-62 -22,-78Z', F)
    return d.T(duoi + w + ch + suon + dau)


def so_chim(F, HOC, lua, mo='#D9C48C', mao=''):
    """Đầu lâu chim tâm (0,0), rộng ±50: hốc mắt tối có đốm lửa."""
    s = mao + p('M0,-52 C34,-52 52,-32 50,-4 C48,18 32,26 20,32 C10,36 -10,36 -20,32 C-32,26 -48,18 -50,-4 C-52,-32 -34,-52 0,-52Z', F)
    s += d.doi_(p('M12,-12 C18,-26 38,-26 42,-12 C42,4 28,10 18,6 C12,2 10,-4 12,-12Z', HOC, 3) + e(28, -9, 6.6, 7.4, lua, 0) + e(27, -11, 2.8, 3.2, '#FFFFFF', 0))
    return s + p('M-15,14 C-6,8 6,8 15,14 C13,36 5,52 0,62 C-5,52 -13,36 -15,14Z', mo) + n_('M-5,20 L-6,26 M5,20 L6,26', 2.6)


def soc_bay(F, DM, S, MANG, mat):
    """Sóc có cánh dơi, bay: thân bầu, đuôi xù cong lên, răng nanh."""
    canh = d.doi_(G.dat(-14, 16, .98, d.mot_canh(DM, MANG)))
    duoi = p('M30,-66 C80,-46 122,-70 122,-116 C122,-150 96,-168 74,-156 C92,-150 98,-128 88,-114 C74,-96 48,-100 26,-92Z', F) + n_('M58,-74 C86,-74 104,-92 106,-118', 3, DM)
    than = e(0, -106, 48, 52, F) + e(0, -98, 33, 38, S, 0) + d.doi_(e(22, -54, 17, 10, S, 3.4) + d.ong('M36,-134 C32,-120 26,-114 20,-112', 11, F) + e(18, -111, 7, 6, S, 3))
    tai = d.doi_(p('M22,-248 C22,-272 32,-290 46,-298 C56,-280 58,-260 54,-240Z', F) + p('M31,-252 C32,-268 38,-278 45,-284 C49,-272 50,-260 47,-248Z', S, 0))
    dau = p('M0,-262 C42,-262 72,-238 72,-204 C72,-172 42,-154 0,-154 C-42,-154 -72,-172 -72,-204 C-72,-238 -42,-262 0,-262Z', F) + d.doi_(e(34, -210, 12, 13, mat, 3.2) + e(33, -209, 5, 8, '#1A1C20', 0) + e(30, -214, 3, 3.4, '#FFFFFF', 0) + n_('M18,-226 L50,-234', 5) + G.p('M0,-190 C24,-198 48,-190 56,-178 C40,-160 18,-155 0,-154Z', S, 0))
    dau += p('M-8,-192 Q0,-197 8,-192 Q5,-184 0,-183 Q-5,-184 -8,-192Z', DM, 2.6) + p('M-24,-178 Q0,-172 24,-178 Q18,-160 0,-160 Q-18,-160 -24,-178Z', '#3A1018', 3) + ''.join(p(f'M{x - 4},-176 L{x},{-162 - abs(x) * .2:.0f} L{x + 4},-176Z', '#FFFFFF', 1.8) for x in (-15, -5, 5, 15))
    return duoi + canh + than + tai + dau


def dau_chon(F, S, mat, mui='#2A2326'):
    """Đầu chồn (điêu) nhìn thẳng, tâm (0,0): mặt dẹt thon về mõm, tai tròn, má sáng."""
    s = d.doi_(e(44, -46, 19, 19, F) + e(43, -44, 9, 9, S, 0))
    V_ = 'M0,-60 C40,-60 70,-36 70,-4 C70,20 46,30 28,44 C16,54 -16,54 -28,44 C-46,30 -70,20 -70,-4 C-70,-36 -40,-60 0,-60Z'
    s += p(V_, F) + G.cat(f'chon{F[1:]}{S[1:]}', V_, G.p('M0,4 C14,-10 44,0 74,-2 L60,60 H-60 L-74,-2 C-44,0 -14,-10 0,4Z', S, 0), 3.6)
    s += d.doi_(e(30, -10, 11, 12, mat, 3) + e(29, -9, 5, 7.4, '#1A1C20', 0) + e(26, -14, 2.8, 3.2, '#FFFFFF', 0) + n_('M16,-28 L42,-33', 4.6))
    return s + p('M-10,14 Q0,8 10,14 Q6,26 0,27 Q-6,26 -10,14Z', mui, 2) + n_('M0,27 V33 M-12,33 Q-6,41 0,33 Q6,41 12,33', 3)


def chan_giua(x, mau, *, y=0, goc=0, vuot=''):
    """Thêm một chân chim giống chân khung 06, gốc bụng (x,-56)."""
    D_ = 'M0,0 L0,48 M-13,58 L0,48 L13,58 M0,48 L0,60'
    return G.dat(x, -56 + y, 1, n_(D_, 11, '#2A2E33') + n_(D_, 4.4, mau) + vuot, goc)


def thu_canh(mau, dau, canh, vien, ma, *, k_canh=.88, vai=None, **kw):
    """Thú khung 01 thay đầu, hai cánh lông vũ bằng nhau mọc từ hai vai (canh_vai). canh: 4 màu canh_vu, hoặc chuỗi cánh vẽ sẵn (phải, gốc (0,0))."""
    if isinstance(canh, str):
        t_, f_ = f'<g transform="scale(-1,1)">{G.dat(60, -140, k_canh, canh)}</g>', G.dat(60, -140, k_canh, canh)
    else:
        t_, f_ = canh_vai(canh_vu(canh, vien, CANH_VAI), k_canh, **(vai or {}))
    return G.dat(24, 0, 1, thu(mau, dau, ma, sau_than=t_, tren_than=f_, **{'bo_nguc': True, **kw}))


# Cánh khung 06 thuôn về gốc ngắn: vết nối là đoạn thẳng (36,-120)-(56,-98)
CANH_VAI = CANH06.replace('M30,-140 C50,-200', 'M36,-120 C52,-188').replace('C86,-60 54,-62 34,-84Z', 'C86,-64 66,-76 56,-98 Q47,-110 36,-120Z')


def canh_mang(xuong, mang):
    """Cánh màng d.mot_canh thuôn về gốc ngắn, cho canh_vai()."""
    return d.mot_canh(xuong, mang).replace('M40,-140 C64,-186', 'M50,-134 C70,-184').replace('84,-124 74,-108Z', '84,-124 74,-110 Q63,-121 50,-134Z').replace('88,-150 74,-108"', '88,-150 76,-114"')


def canh_vai(canh, k=1.0, goc=8, *, x=66, y=-103, goc_canh=(71, -121), nap=16):
    """Đôi cánh mọc từ hai vai thú khung 01 (user chỉnh 2026-12-29): trả (sau_than, tren_than) cho thu(). Hai cánh là HAI NỬA GƯƠNG qua trục thân (x = 0), cùng cỡ, cùng góc, xoay nhẹ lên. Gốc cánh ngắn, sát cổ, vết nối gần thẳng vát chéo ra lưng: cánh trái dịch vào trong nap đơn vị để vai trái che một phần gốc cánh (user 2026-12-29), cánh phải trên thân. canh: canh_vu(..., duong=CANH_VAI) hoặc canh_mang(); goc_canh: tâm vết nối trong toạ độ cánh; (x, y): chỗ đặt vết nối trên vai phải."""
    w = G.dat(x, y, 1, G.dat(0, 0, k, G.dat(-goc_canh[0], -goc_canh[1], 1, canh)), goc)
    return G.dat(nap, 0, 1, G.lat(w)), w


NGU_SAC = ['#D8483E', '#F0A23A', '#F2D85A', '#4FAE6E', '#3F8FCC']


def chim_ngu(F, D, B, mat, mo, canh2, *, mau=NGU_SAC, dau=None, them='', sau='', vuot=None, k_dau=1, sau_dau='', **kw):
    """Chim khung 06 có cánh ngoài năm màu chia theo nan quạt, canh2 cánh trong."""
    than, _ = d.tach_dau('06', {'#A9BBCD': F, '#6F849B': D, '#EDF2F7': B, '#E2A448': mo})
    than = re.sub(r'(<path d="M30,-140 C50,-184[^>]*fill=")[^"]*', rf'\g<1>{canh2}', than)
    a, b = than.index('<path d="M30,-140 C50,-200'), than.index('<path d="M30,-140 C50,-184')
    cv = G.dat(-25, 12, 1, canh_vu(mau, '#FFFFFF'))
    b2 = than.index('<path d="M30,-140 C50,-200', b)
    c2 = than.index('<path d="M30,-140 C50,-184', b2)
    than = than[:a] + cv + than[b:b2] + cv + than[c2:]
    h = dau if dau is not None else G.dat(0, -201, k_dau, dau_chim('06', F, D, mat, mo, **kw))
    return d.T(sau + than + (d.vuot_liem(vuot) if vuot else '') + sau_dau + h + them)


def nhieu_dau_chim(cac, co, dau, k, goc=(0, -150), day=9, vien_co=None):
    """Nhiều đầu chim trên một thân: cac = [[(x, y, góc)...] hàng sau, [...] hàng trước]; cổ liền từ gốc ngực; dau: chuỗi đầu tâm (0,0)."""
    s = ''
    for hang in cac:
        for x, y, _ in hang:
            D_ = f'M{goc[0] + x * .16:.0f},{goc[1]} Q{x * .7:.0f},{(y + goc[1]) / 2 + 8:.0f} {x},{y}'
            s += n_(D_, day * 2 + 7, '#2A2E33') + n_(D_, day * 2, co)
        s += ''.join(G.dat(x, y, k, dau, g) for x, y, g in hang)
    return s


def dau_cu(F, DIA, D, mat, mo, tai=True):
    """Đầu cú mèo tâm (0,0): hai đĩa mặt, mắt tròn to, mỏ quặp nhỏ, hai chùm lông tai."""
    V_ = 'M0,-52 C38,-54 64,-34 64,2 C64,36 38,54 0,54 C-38,54 -64,36 -64,2 C-64,-34 -38,-54 0,-52Z'
    s = d.doi_(p('M14,-46 C26,-52 42,-66 56,-78 C62,-56 60,-38 52,-24Z', F)) if tai else ''
    s += p(V_, F) + G.cat(f'cu{F[1:]}{DIA[1:]}', V_, d.doi_(G.e(27, 6, 31, 34, DIA, 0)) + n_('M-10,-46 L-4,-34 M10,-46 L4,-34 M0,-48 V-36', 3, D), 3.6)
    s += d.doi_(e(27, 2, 16, 17, mat, 3.2) + e(26, 3, 7.5, 9.5, '#1A1C20', 0) + e(22, -4, 4, 4.6, '#FFFFFF', 0) + n_('M8,-14 L48,-26', 5.4))
    return s + p('M-10,14 C-4,8 4,8 10,14 C9,26 4,34 0,40 C-4,34 -9,26 -10,14Z', mo, 3.2)


def dau_huou(F, MOM, mat, GAC='#CDB489'):
    """Đầu hươu nhìn thẳng tâm (0,0): mặt dài, tai lá ngang, gạc hai nhánh liền khối."""
    g_ = 'M18,-52 C26,-78 46,-92 44,-130 M30,-76 C46,-80 62,-86 66,-106 M42,-98 C34,-108 30,-116 30,-128'
    s = d.doi_(nen(g_, 8.6, GAC)) + d.doi_(p('M40,-36 C62,-52 84,-50 98,-40 C88,-20 64,-14 44,-20Z', F) + p('M52,-34 C66,-42 78,-42 88,-38 C78,-26 64,-22 54,-25Z', MOM, 0))
    s += p('M0,-60 C34,-60 54,-42 52,-12 C50,14 34,28 28,48 C22,66 12,70 0,70 C-12,70 -22,66 -28,48 C-34,28 -50,14 -52,-12 C-54,-42 -34,-60 0,-60Z', F)
    s += p('M0,26 C18,26 28,36 25,50 C21,64 12,70 0,70 C-12,70 -21,64 -25,50 C-28,36 -18,26 0,26Z', MOM, 0)
    return s + d.doi_(e(29, -10, 11, 12, mat, 3) + e(28, -9, 5, 7.4, '#1A1C20', 0) + e(25, -14, 2.8, 3.2, '#FFFFFF', 0) + n_('M14,-26 L42,-32', 4.8)) + p('M-12,38 Q0,31 12,38 Q8,50 0,51 Q-8,50 -12,38Z', '#2A2326', 2) + n_('M0,51 V56 M-10,57 Q0,63 10,57', 3)


def dau_vuon(long_, da, mom, mat, toc=None, nanh=0, giua=''):
    """Đầu vượn khung 04 tách riêng, tâm (0,0) (cỡ gốc; đặt k .86 là bằng khung). nanh: dài nanh; giua: lớp chèn trên mặt, toạ độ tâm (0,0)."""
    s = G.to(G.doc('04'), {'#53565F': long_, '#B3A299': da, '#CDBDB3': mom, '#7FD26A': mat, '#6B6F79': toc or long_})
    i = s.index(DAU04) + len(DAU04)
    h = s[i:s.rindex('</g>')]
    if nanh:
        h = G.bo(h, 'M-14,-125') + p('M-24,-130 Q0,-123 24,-130 Q18,-114 0,-114 Q-18,-114 -24,-130Z', '#3A1018', 3) + d.doi_(p(f'M10,-129 L14,{-129 + nanh} L19,-130Z', '#FFFFFF', 2.4))
    return G.dat(0, 170, 1, h) + giua


def vuon_dau(long_, da, bung, dau, *, y_dau=-212, cam='', sau='', them='', tay_sat=None, duoi=''):
    """Thân vượn khung 04 với đầu (chuỗi đã đặt cỡ, tâm (0,0) tại y_dau). tay_sat: (màu, sáng) bọc cẳng tay và bàn tay kim loại."""
    s = G.to(G.doc('04'), {'#53565F': long_, '#B3A299': da, '#757983': bung})
    s = s[:s.index(DAU04)]
    if cam:
        s = G.truoc(s, '<path d="M76,-68', cam)
    if tay_sat:
        m, l = tay_sat
        s += d.doi_(p('M78,-122 C90,-130 104,-126 109,-114 C112,-96 108,-78 101,-62 L75,-64 C80,-84 81,-102 78,-122Z', m) + n_('M80,-108 Q94,-104 109,-108 M79,-78 Q90,-74 104,-78', 3, '#2A2E33') + n_('M97,-118 C102,-104 101,-92 98,-84', 3.4, l)
                    + p('M76,-68 C68,-56 72,-38 80,-34 C86,-30 92,-31 96,-35 C106,-42 108,-60 99,-68Z', m) + n_('M82,-36 L83,-46 M92,-34 L92,-45', 2.4, '#2A2E33'))
    return d.T(sau + duoi + s + them + G.dat(0, y_dau, 1, dau))


def duoi_khi(F, day=13):
    """Đuôi khỉ mảnh, gốc sau hông phải, cong lên cuộn ngọn."""
    return d.ong('M40,-62 C92,-40 128,-60 126,-104 C124,-134 98,-138 98,-118 C98,-106 110,-104 112,-112', day, F)


def bong_dat(rx=96):
    return e(0, 0, rx, 12, '#D8D1BF', 0)


THAN04 = 'M-44,-172 C-76,-158 -72,-104 -62,-76 C-54,-52 -34,-42 0,-42 C34,-42 54,-52 62,-76 C72,-104 76,-158 44,-172Z'
THAN04_XU = ('M-44,-172 C-76,-158 -76,-104 -68,-74 C-68,-60 -65,-48 -59,-38 C-54,-44 -51,-50 -49,-57 C-47,-44 -42,-34 -35,-25 C-29,-33 -26,-41 -25,-49 C-22,-38 -17,-29 -11,-22 C-5,-30 -1,-38 0,-46 '
             'C2,-37 7,-29 13,-23 C19,-31 23,-40 25,-49 C28,-40 32,-32 38,-26 C44,-35 48,-45 49,-57 C52,-49 56,-43 61,-38 C66,-48 69,-60 68,-74 C76,-104 76,-158 44,-172Z')


def long_xu(s):
    """Lông dài rủ: thay viền thân khung 04 bằng viền có chùm lông ở mép dưới (một đường bao liền, không dán mảnh rời)."""
    assert THAN04 in s
    return s.replace(THAN04, THAN04_XU)
