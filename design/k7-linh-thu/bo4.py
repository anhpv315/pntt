"""Bộ phận dùng chung cho các lô đợt 4 từ 4-03."""
import re

import dot1 as D1
import dot2 as d
import ghep as G
import khung as K
import ve_lua_chon as t
from dot4 import (DAU_RAN, aura_ngon, canh_thit, chen_sau_duoi, e, gan_canh, lien_khoi, n_, p, ran_mau, tach_ran, thuon)

BONG = r'<ellipse[^>]*fill="#(?:808080|D8D1BF)"[^>]*/>'
BONG_DAT = lambda rx, x=0: f'<ellipse cx="{x}" cy="2" rx="{rx}" ry="13" fill="#808080" opacity=".28"/>'
VAY_CUNG = lambda mau: (lambda x, y: n_(f'M{x - 20},{y - 6} Q{x - 11},{y + 5} {x - 2},{y - 6} M{x + 2},{y + 5} Q{x + 11},{y + 16} {x + 20},{y + 5}', 3, mau))


def bo_bong(s):
    return re.sub(BONG, '', s)


def bay(s, cao=30, k=1):
    """Con đang bay: bỏ bóng đất, nâng lên."""
    return G.dat(0, -cao, k, bo_bong(s))


def nhoe(ma, x, mo, do=5):
    """Lớp mờ, mép nhòe (khói, hơi, sương)."""
    return f'<filter id="{ma}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{do}"/></filter><g filter="url(#{ma})" opacity="{mo}">{x}</g>'


def khoi_mieng(ma, x, y, mau, k=1, mo=.62):
    """Khói, hơi độc phả thẳng xuống từ miệng (x, y): mờ, mép nhòe, đối xứng."""
    return G.dat(x, y, k, nhoe(ma, G.p('M-8,0 C-20,24 -34,44 -30,70 C-14,86 18,84 30,68 C32,42 18,22 8,0Z', mau, 0), mo, 5))


def dau_tam_giac(F, V, mat, vien='#14161B', ten='dtg', mieng=None):
    """Đầu rắn độc tam giác: hàm bạnh rộng, thuôn về mõm; tâm (0,0), rộng ±92."""
    b = K.But(ten, vien, K.NET)
    s = b.p('M0,-58 C36,-62 74,-52 92,-22 C98,-8 84,8 66,22 C46,42 26,68 0,70 C-26,68 -46,42 -66,22 C-84,8 -98,-8 -92,-22 C-74,-52 -36,-62 0,-58Z', F)
    return s + K.mat(b, mat, .96, 0, -4) + K.doi(b.e(7, 34, 2.6, 3.2, '#0B0C10', 0)) + b.n_('M-24 50Q0 62 24 50', 3.2, V)


def co_dau(F, BU, NG, diem, dau, k, vien='#14161B', ten='cd', dy=-26):
    """Một cổ rắn đi qua các điểm (x, y, bán kính) và đầu (chuỗi, tâm (0,0)) cỡ k đặt ở chót cổ."""
    b = K.But(ten, vien, K.NET)
    c = K.cong(diem)
    ng = ''.join(b.n_(f'M{x - r * .56:.0f} {y:.0f}Q{x:.0f} {y + 8:.0f} {x + r * .56:.0f} {y:.0f}', 2.8, NG) for x, y, r, _ in K.deu(c, .5)[2:])
    return b.p(t.dai(c, 1, -1), F) + b.p(t.dai(c, .58, -.58), BU, 0) + ng, G.dat(diem[-1][0], diem[-1][1] + dy * k / .76, k, dau)


def nhieu_dau(s, cac):
    """Rắn nhiều đầu: bỏ cổ, đầu của khung rắn s; cac = [(cổ, đầu)...] theo thứ tự xa -> gần, cổ nằm sau khoanh."""
    than, _ = tach_ran(s)
    i, j = than.index('<path', than.index('<path') + 1), than.index('<path d="M-84-122')
    return than[:i] + ''.join(c + h for c, h in cac) + than[j:]


def may(x, y, k=1, mau='#FFFFFF', dam='#C9D6E2'):
    """Cụm mây cuộn, có viền."""
    s = p('M-70,18 C-96,18 -98,-12 -72,-14 C-74,-38 -40,-46 -28,-28 C-18,-50 22,-50 28,-26 C48,-40 76,-26 68,-6 C94,-6 94,18 70,18Z', mau, 3.4)
    return G.dat(x, y, k, s + n_('M-50,2 C-46,-12 -26,-12 -24,0 C-23,8 -34,8 -34,1 M8,-4 C14,-18 36,-16 36,-2 C36,6 25,6 26,-1', 2.6, dam))


def gio(x, y, k=1, mau='#FFFFFF', vien='#8FB4B8'):
    """Luồng gió thon hai đầu, cuộn ở ngọn."""
    return G.dat(x, y, k, p('M-70,8 C-30,-10 20,-14 44,-10 C66,-6 70,-30 52,-32 C40,-32 38,-18 48,-18 C34,-12 32,-42 54,-42 C84,-40 82,4 46,2 C14,-2 -30,2 -70,8Z', mau, 2.6).replace('#2A2E33', vien))


def co_giao(ten, a, b_, luc, diem, k, bung='#F6F1E2', sung=None):
    """Một cổ và đầu giao (sừng giữa) cho giao nhiều đầu, dùng với nhieu_dau: a thân, b_ đậm, luc mắt."""
    dau = D1.nhuom(lambda: t.dau_giao(t.But('g' + ten, '#17191F', t.NET), sung_giua=True), MUC=a, MUC2=b_, MUC3=b_, LUC=luc)
    if sung:
        dau = dau.replace('#666D7E', sung)
    c = K.cong(diem)
    bt = K.But('c' + ten, '#17191F', K.NET)
    x, y = diem[-1][:2]
    return bt.p(t.dai(c, 1, -1), a) + bt.p(t.dai(c, .5, -.5), bung, 0) + ''.join(bt.n_(f'M{q - w * .5:.0f} {z:.0f}Q{q:.0f} {z + 6:.0f} {q + w * .5:.0f} {z:.0f}', 2.2, b_) for q, z, w, _ in K.deu(c, .55)[1:]), G.dat(x, y - 26 * k, k, dau)


def giao_canh(s, canh, k=1.02, phai=(42, -132), trai=(18, -132)):
    """Gắn đôi cánh vào cổ giao (d.giao_): chèn ngay trước mảng cổ nên gốc cánh khuất sau cổ."""
    co = t.dai(t.cong([(34, -70, 40), (40, -120, 40), (16, -168, 37), (0, -214, 34)]), 1, -1)
    i = s.index(f'<path d="{co}"')
    return s[:i] + gan_canh(canh, k, phai, trai) + s[i:]


CANH06 = 'M30,-140 C50,-200 110,-196 146,-256 C156,-232 150,-208 136,-194 C146,-194 154,-198 160,-204 C162,-178 150,-160 130,-152 C140,-149 148,-151 155,-156 C151,-130 134,-114 112,-112 C120,-107 128,-107 135,-110 C124,-88 104,-80 84,-84 C90,-78 97,-76 104,-77 C86,-60 54,-62 34,-84Z'
_canh = [0]


def canh_vu(mau, vien_nhat='#FFFFFF', duong=None):
    """Cánh lông vũ theo đúng dáng cánh khung 06 user vẽ, gốc quanh (57,-124) như d.mot_canh; mau = màu lông từ trên xuống (nhiều màu thì chia theo nan quạt từ gốc)."""
    import math
    _canh[0] += 1
    duong = duong or CANH06
    n, quat = len(mau), ''
    for i in range(n):
        g0, g1 = math.radians(-54 + 80 * i / n - (30 if i == 0 else 0)), math.radians(-54 + 80 * (i + 1) / n + (30 if i == n - 1 else 1))
        quat += G.p(f'M10,-112 L{10 + 260 * math.cos(g0):.1f},{-112 + 260 * math.sin(g0):.1f} L{10 + 260 * math.cos(g1):.1f},{-112 + 260 * math.sin(g1):.1f}Z', mau[i], 0)
    s = G.p(duong, mau[-1], 0) + G.cat(f'cvu{_canh[0]}', duong, quat, 3.6)
    s += n_('M124,-206 C130,-214 137,-224 141,-234 M116,-166 C130,-170 142,-178 150,-187 M104,-126 C120,-128 134,-134 143,-143 M52,-150 C72,-176 96,-184 112,-196 M54,-128 C74,-140 92,-146 106,-156 M56,-104 C70,-106 84,-108 96,-112', 2.8, vien_nhat)
    return G.dat(25, -12, 1, s)


def dau_ran(F, BU, NG, mat, v=None, luoi='#C8414B'):
    """Đầu rắn khung 09, tâm (0,0), rộng ±86."""
    return G.dat(0, 252, 1, tach_ran(ran_mau(F, BU, NG, mat, v=v))[1]).replace('#C8414B', luoi)


def dau_giao(a, b_, luc, ten='dg', sung=None):
    """Đầu giao một sừng, tâm (0,0), rộng ±78."""
    s = D1.nhuom(lambda: t.dau_giao(t.But(ten, '#17191F', t.NET), sung_giua=True), MUC=a, MUC2=b_, MUC3=b_, LUC=luc)
    if luc == d.NEON:      # khôi lỗi: mắt neon không con ngươi
        s = re.sub(r'(<ellipse[^>]*rx="11.0" ry="30.0" fill=)"#17191F"', rf'\1"{d.NEON_SANG}"', s)
    return s.replace('#666D7E', sung) if sung else s


def dau_heo(F, S, mat, nanh='#F4F1E6', nanh_dai=1.0, tai=None):
    """Đầu heo rừng nhìn thẳng, tâm (0,0), rộng ±88: tai tam giác, mõm tròn hai lỗ, hai nanh cong lên."""
    T_ = tai or F
    s = d.doi_(p('M40,-54 C52,-84 78,-96 100,-92 C104,-66 92,-42 72,-30Z', T_) + p('M58,-56 C66,-72 78,-78 88,-78 C88,-64 82,-52 72,-44Z', S, 0))
    s += p('M0,-72 C46,-72 86,-44 88,2 C90,44 50,70 0,70 C-50,70 -90,44 -88,2 C-86,-44 -46,-72 0,-72Z', F)
    s += d.doi_(e(38, -10, 11, 12, mat, 3.2) + e(38, -9, 4.6, 6.6, '#1A1C20', 0) + e(35, -14, 2.8, 3.2, '#FFFFFF', 0) + n_('M22,-28 L54,-36', 6))
    s += d.doi_(p(f'M34,42 C{44 * nanh_dai:.0f},46 {60 * nanh_dai:.0f},34 {58 * nanh_dai:.0f},{8 - 18 * (nanh_dai - 1):.0f} C{74 * nanh_dai:.0f},34 {62 * nanh_dai:.0f},60 38,60Z', nanh, 3.2))
    return s + n_('M-44,50 Q0,66 44,50', 3.4) + e(0, 28, 31, 23, S, 3.4) + d.doi_(e(11, 28, 5, 7.5, '#3A2A2A', 0))


def dau_chuot(F, S, mat, tai='#F0C2BC'):
    """Đầu chuột nhìn thẳng, tâm (0,0): hai tai tròn to, mặt thuôn xuống mõm nhỏ, răng cửa, ria."""
    s = d.doi_(e(60, -58, 32, 34, F) + e(60, -56, 20, 22, tai, 0))
    s += p('M0,-66 C44,-66 80,-38 78,-2 C76,30 40,48 22,66 C12,76 -12,76 -22,66 C-40,48 -76,30 -78,-2 C-80,-38 -44,-66 0,-66Z', F)
    s += d.doi_(e(36, -6, 12, 14, mat, 3.2) + e(36, -5, 6, 8, '#1A1C20', 0) + e(32, -11, 3.2, 4, '#FFFFFF', 0) + n_('M26,46 L70,38 M27,54 L68,56', 2.2))
    return s + p('M-8,62 L-8,80 L0,80 L0,63 L0,80 L8,80 L8,62Z', '#FFFFFF', 2.4) + p('M-25,54 C-14,38 14,38 25,54 C22,68 -22,68 -25,54Z', S, 0) + e(0, 43, 8, 6, '#D8707A', 2.6) + n_('M0,49 V56 M-13,59 Q-6,65 0,57 Q6,65 13,59', 2.8)


def dau_trau(F, S, mat, sung='#EFE6CF', tai=None, k_sung=1.0):
    """Đầu trâu nhìn thẳng, tâm (0,0): sừng cong từ hai bên trán, tai ngang, mõm rộng."""
    s = d.doi_(p(f'M36,-50 C62,-62 92,-66 104,-88 C110,-104 104,-118 92,-126 C{124 * k_sung:.0f},-122 {132 * k_sung:.0f},-88 118,-62 C102,-38 70,-28 48,-26Z', sung) + p('M62,-20 C82,-32 104,-28 114,-14 C102,0 80,4 64,-2Z', tai or F))
    s += p('M0,-66 C38,-66 68,-48 70,-10 C72,20 56,34 54,52 C50,76 26,84 0,84 C-26,84 -50,76 -54,52 C-56,34 -72,20 -70,-10 C-68,-48 -38,-66 0,-66Z', F)
    s += p('M0,30 C34,28 56,40 54,56 C50,76 26,84 0,84 C-26,84 -50,76 -54,56 C-56,40 -34,28 0,30Z', S, 3.4)
    s += d.doi_(e(36, -8, 11, 12, mat, 3.2) + e(36, -7, 5, 7, '#1A1C20', 0) + e(33, -12, 2.8, 3.4, '#FFFFFF', 0) + n_('M20,-28 L52,-32', 5.5) + e(18, 48, 5, 6.5, '#2A2326', 0))
    return s + n_('M-22,68 Q0,75 22,68', 3)


def thu(mau, dau, ma, *, k_dau=1, y_dau=-170, vay=None, guoc=None, sau_than='', tren_than='', duoi=None, bo_nguc=False):
    """Thú bốn chân khung 01 với đầu khác. mau = (thân, chân xa, yếm); dau tâm (0,0) (None: giữ đầu khung). sau_than / tren_than: lớp chèn sau / trước thân, toạ độ nhóm thân."""
    s = G.to(G.doc('01'), {'#F0B72F': mau[0], '#B9822A': mau[1], '#FFE08A': mau[2]})
    if bo_nguc:
        s = G.bo(s, 'M-28,-100')
    i = s.index(d.DAU01)
    than = s[:i]
    if vay:
        than = d.vay_than(f'vay-{ma}', than, vay)
    if sau_than:
        than = G.truoc(than, '<path d="M-40,-128', sau_than)
    than += (duoi or '') + (guoc_(guoc) if guoc else '') + tren_than
    return d.T(than + G.dat(0, y_dau, k_dau, dau) + '</g>')


def guoc_(f='#3A3E48'):
    from dot4 import mong_guoc
    return mong_guoc(f)


def thu_goc(mau, mat_, **kw):
    """Khung 01 đổi màu, giữ đầu khung (mèo, hổ)."""
    return G.to(G.doc('01'), {'#F0B72F': mau[0], '#B9822A': mau[1], '#FFE08A': mau[2], '#D3DBE6': mat_})


def vuon(long_, da, mom, mat, bung, toc=None, cam=''):
    """Vượn đứng khung 04; cam: vật cầm tay phải, tâm bàn tay (88,-50), chèn sau bàn tay."""
    s = G.to(G.doc('04'), {'#53565F': long_, '#B3A299': da, '#CDBDB3': mom, '#7FD26A': mat, '#757983': bung, '#6B6F79': toc or bung})
    return d.T(G.truoc(s, '<path d="M76,-68', cam) if cam else s)


def chuy(k=1, go='#8A6238', dam='#5E4022'):
    """Bổng gỗ to dần về ngọn, gốc cầm ở (0,0), dựng lên."""
    s = p('M-7,22 L-8,-30 C-12,-80 -20,-120 -18,-146 C-14,-162 14,-162 18,-146 C20,-120 12,-80 8,-30 L7,22 Q0,28 -7,22Z', go, 3.6)
    return G.dat(0, 0, k, s + n_('M-8,-120 L-6,-96 M6,-138 L5,-108 M2,-84 L1,-60', 2.6, dam) + n_('M-7,8 L7,4 M-7,-4 L7,-8 M-7,-16 L7,-20', 2.8, dam))


def ran_chan(ma, F, B, DM, mat, vay_mau, chan_x=(-52, 66), chan_xa=(-20, 100), xa='', gan='', dau=None, k=.8, vay=True):
    """Rắn, rắn mối mập thân nằm ngang có chân (dáng quái xà bốn chân 4-03). xa / gan: cánh sau / trước thân; dau tâm (0,0)."""
    b = K.But(ma, '#22262C', K.NET)
    c = K.cong([(-66, -168, 32), (-62, -120, 40), (-26, -80, 50), (46, -72, 50), (112, -66, 38), (164, -60, 24), (196, -88, 13), (190, -130, 1)])
    than = t.dai(c, 1, -1)
    vc = lambda x: f'M{x - 17},-58 C{x - 22},-34 {x - 20},-22 {x - 24},-12 C{x - 32},-4 {x - 26},4 {x - 14},4 L{x + 16},4 C{x + 24},4 {x + 24},-8 {x + 18},-14 C{x + 17},-28 {x + 20},-40 {x + 19},-58'
    chan = lambda x, f: b.p(vc(x) + f' Q{x},-76 {x - 17},-58Z', f, 0) + b.n_(vc(x)) + b.n_(f'M{x - 14},4 V-4 M{x - 2},4 V-4', 2.6)
    v = ''.join(b.n_(f'M{x - 13},{y - 6} Q{x - 12},{y + 11} {x},{y + 13} Q{x + 12},{y + 11} {x + 13},{y - 6}', 3, vay_mau) for i, y in enumerate(range(-150, -50, 20)) for x in range(-110 + (13 if i % 2 else 0), 180, 26)) if vay else ''
    bung = 'M-120,-64 C-84,-40 -20,-44 40,-42 C90,-40 140,-44 196,-74 L196,0 L-120,0Z'
    s = b.p(than, F) + G.cat(ma + '-than', than, v + G.p(bung, B, 0), 3.6)
    return BONG_DAT(150, 20) + ''.join(chan(x, DM) for x in chan_xa) + xa + s + ''.join(chan(x, F) for x in chan_x) + gan + G.dat(-66, -200, k, dau or dau_ran(F, B, DM, mat))


def canh_o(canh, x, y, k, trai=False, goc=0):
    """Đặt một cánh (gốc (57,-124) kiểu mot_canh) với gốc ở (x, y)."""
    s = G.dat(0, 0, k, G.dat(-57, 124, 1, canh))
    s = G.dat(0, 0, 1, s, goc)
    return G.dat(x, y, 1, G.lat(s) if trai else s)


def ca_voi(F, B, DM, ma='cv', mat=None):
    """Cá voi nhìn chếch: đầu tròn bên trái, đuôi nằm ngang liền thân. Tâm mặt (-66,-150). mat: chuỗi mắt, mặt đặt lên trên."""
    c = K.cong([(-66, -140, 96), (-4, -140, 90), (66, -146, 62), (120, -176, 32), (152, -220, 14)], 20)
    A, C = t.ong(c, 1), t.ong(c, -1)[::-1]
    T = t.L(A) + t.L(C).replace('M', 'L', 1) + f'C-130,-44 -166,-90 -166,-140 C-166,-196 -126,-236 {A[0][0]:.1f},{A[0][1]:.1f}Z'
    duoi = p('M152,-216 C140,-240 128,-268 130,-294 C152,-284 170,-266 180,-248 C198,-242 220,-236 238,-224 C216,-208 186,-204 162,-208Z', F, 3.6)
    vay_xa = p('M-128,-74 C-158,-66 -176,-46 -184,-18 C-160,-18 -128,-28 -104,-52Z', DM)
    s = vay_xa + duoi + p(T, F) + G.cat(ma + '-b', T, G.p('M-180,-92 C-120,-66 -40,-64 24,-72 C70,-80 104,-104 130,-140 L130,-20 L-180,-20Z', B, 0) + n_('M-120,-62 C-60,-46 0,-48 50,-62 M-100,-50 C-50,-38 0,-40 34,-50', 2.6, DM), 3.6)
    s += e(154, -222, 10, 10, F, 0)
    return s + p('M10,-104 C44,-108 72,-82 78,-44 C46,-38 18,-52 2,-78 C-4,-90 0,-102 10,-104Z', DM) + (mat or '')


def mat_thu_ba(x, y, k, mau='#E0322A', long_=False):
    """Mắt dọc giữa trán."""
    return G.dat(x, y, k, p('M0,-20 C13,-9 13,9 0,20 C-13,9 -13,-9 0,-20Z', '#F6E9DC' if long_ else mau, 3) + (e(0, 0, 6.5, 8, mau, 0) if long_ else '') + e(0, 0, 2.8, 9, '#17191F', 0) + e(-3.4, -6, 2, 2.6, '#FFFFFF', 0))


def mao_ga(F='#D8322A', DM='#9C1E18'):
    """Mào gà dựng dọc giữa đỉnh đầu (mẫu Kê quan giao, user 2026-12-26); gốc (0,0)."""
    return p('M-11,4 C-15,-10 -15,-22 -12,-32 C-21,-38 -20,-52 -10,-54 C-13,-64 -4,-74 4,-66 C11,-74 22,-66 18,-54 C27,-50 26,-36 16,-31 C19,-18 16,-4 11,4Z', F, 3.2) + n_('M-4,-6 C-6,-22 -4,-36 -2,-50 M6,-8 C7,-20 8,-30 12,-40', 2.2, DM) + e(0, 4, 13, 5, DM, 3)


def mieng_ha(rong=40, long_='#4A0F12', luoi='#E0606A', nanh=1.0):
    """Miệng rắn há (đặt ở tâm đầu khung 09), hai nanh, lưỡi chẻ."""
    w = rong
    return (p(f'M{-w},32 C{-w * .45:.0f},26 {w * .45:.0f},26 {w},32 C{w - 2},58 {w * .5:.0f},70 0,70 C{-w * .5:.0f},70 {-w + 2},58 {-w},32Z', long_, 3.4)
            + p(f'M{-w * .78:.0f},31 L{-w * .58:.0f},{31 + 27 * nanh:.0f} L{-w * .35:.0f},29Z M{w * .35:.0f},29 L{w * .58:.0f},{31 + 27 * nanh:.0f} L{w * .78:.0f},31Z', '#FFFFFF', 2.4)
            + n_('M0,54 V84 M0,83 L-8,95 M0,83 L8,95', 4.2, luoi))


def sung_ran(mau, dam, k=1):
    """Sừng thẳng thuôn, chân tròn, gốc (0,0) đặt trên trán."""
    return G.dat(0, 0, k, p('M-10,2 C-11,-18 -5,-40 3,-58 C8,-40 13,-18 10,2 Q0,9 -10,2Z', mau, 3.4) + n_('M-9,-10 Q0,-5 10,-11 M-7,-25 Q1,-20 9,-26', 2.4, dam))


def dau_nguoi_doi(da, m, k=1, tai=True):
    """Đầu người (khung mặt nhân vật) tâm (0,0) cỡ k."""
    return G.dat(0, 0, k, d.dau_nguoi(da, m, tai=tai, y=0))




def rua(da, da_dam, mai, vanh, mat, tren='', sau='', dau=None, y_dau=-88, k_dau=.8, them_dau='', tron=False):
    """Rùa khung 12. tren: lớp trên mặt mai (dưới vành mai); sau: lớp sau mai; dau: đầu khác tâm (0,0); them_dau: chi tiết trên đầu (tâm đầu (0,0), rộng ±50, trước khi phóng 1,36). tron: mai trơn không ô."""
    s = d.rua_({'#8DAF8C': da, '#7C9A78': da_dam, '#587A5E': mai, '#D9E6C6': vanh, '#E3B23C': mat})
    if tron:
        s = G.bo(s, 'M-30,-180', 'M48,-146')
    s = G.truoc(G.truoc(s, '<path d="' + d.MAI, sau), d.VIEN_MAI, tren)
    i = s.index(d.DAU_RUA)
    if dau:
        s = s[:i] + G.dat(0, y_dau, k_dau, dau)
    elif them_dau:
        j = s.rindex('</g>')
        s = s[:j] + them_dau + s[j:]
    return d.T(s)


def gai_mai(ve, sau=((-69, 38), (67, 33), (-41, 42), (38, 46), (2, 44)), truoc=((-83, 58, .88), (81, 63, .86), (-54, 74, .82), (52, 67, .84), (-22, 80, .8), (20, 88, .78))):
    """Gai trên mai theo mẫu Thạch Nguyên Quy: (lớp sau mai, lớp trước mai). ve(h, w) vẽ một gai gốc (0,0) hướng lên."""
    a = ''.join(G.dat(*d.tren_mai(g)[:2], 1, ve(h, 8), d.tren_mai(g)[2]) for g, h in sau)
    b = ''.join(G.dat(*d.mat_mai(g, l)[:2], 1, ve(h, 10), d.mat_mai(g, l)[2]) for g, h, l in truoc)
    return a, b


def gai_nhon(f, sang):
    return lambda h, w: G.p(f'M{-w},4 L0,{-h} L{w},4 Q0,{w * .8:.0f} {-w},4Z', f, 3) + G.p(f'M{w * .15:.1f},2 L0,{-h + 12} L{w * .75:.1f},2Z', sang, 0)


def bo_cap(F, DM, HAM, mat, noc=None, canh='', lung=''):
    """Bọ cạp khung 17. noc: màu ngòi độc; canh: chèn sau thân; lung: hoa văn chèn trên thân, dưới mắt (thân ellipse tâm (0,-78) 61x52)."""
    s = G.to(G.doc('17'), {'#D9B563': F, '#94702F': DM, '#F6E7B8': HAM, '#C9503A': mat})
    if noc:
        s = s.replace(DM, noc, 1)
    moc = '<ellipse cx="0" cy="-78" rx="61"'
    i = s.index(moc)
    j = s.index('/>', i) + 2
    return d.T(s[:i] + canh + s[i:j] + lung + s[j:])


def nhen(F, DM, mat, HAM='#FFF6E4', bung='', dau='', to_=()):
    """Nhện khung 15 (bỏ sợi tơ treo). bung: hoa văn trên bụng (ellipse tâm (0,-160) 80x76); dau: thêm trên cùng (đầu tâm (0,-92))."""
    s = G.bo(G.doc('15'), 'M0,-335')
    s = G.to(s, {'#FAFAF8': F, '#DEE0E3': DM, '#35B377': mat, '#FFF6E4': HAM, **dict(to_)})
    return d.T(G.truoc(s, '<path d="M-70,-90', bung) + dau)


def coc(F, DM, dom, bung, mat, **kw):
    """Cóc khung 13. dom: màu đốm (None: bỏ đốm). kw: them lớp trên cùng."""
    s = G.to(G.doc('13'), {'#D23A28': F, '#A32619': DM, '#F6A53C': dom or '#010101', '#F0805A': bung, '#54C779': mat})
    if not dom:
        s = re.sub(r'<ellipse[^>]*fill="#010101"[^>]*/>', '', s)
    return d.T(s + kw.get('them', ''))


def tia_set(ds, ruot='#D9F0FF', vien='#2E7AD0'):
    """Tia sét dáng đã chốt ở Lôi Bằng: ds = (x, y, cỡ, góc)."""
    return d.ve_tia([d.dai_tia(d.dat_tia(d.TIA_MANH, *q), 5) for q in ds], ruot, vien)


def nuoc(y=-26, mau='#8CC4DE', vien='#3E7A98', mo=.8, sang='#E6F6FC'):
    """Mặt nước nhìn chếch, che chân con vật: vũng hình bầu dục, mép gần tan dần, KHÔNG kẻ viền kín (user 2026-12-27: viền kín đầu vểnh trông như cái thuyền).
    y: mức mép nước chạm thân. Vẽ sau con vật."""
    _canh[0] += 1
    i = f'nuoc{_canh[0]}'
    song = 'M-204,14 C-186,4 -170,2 -152,6 C-134,10 -122,-2 -104,0 C-84,3 -74,10 -54,5 C-34,0 -20,-3 0,2 C20,8 36,9 54,4 C74,-2 88,-1 104,3 C124,8 136,9 152,4 C172,0 188,4 204,14'
    than = song + ' C190,40 110,56 0,56 C-110,56 -190,40 -204,14Z'
    s = f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{mau}" stop-opacity="{mo}"/><stop offset=".55" stop-color="{mau}" stop-opacity="{mo}"/><stop offset="1" stop-color="{mau}" stop-opacity=".25"/></linearGradient>'
    s += f'<path d="{than}" fill="url(#{i})"/>' + n_(song, 3.2, vien)
    s += n_('M-140,18 C-116,12 -96,22 -70,16 M-20,14 C6,20 30,12 58,17 M96,16 C116,11 134,18 156,13', 3.4, sang) + n_('M-104,34 C-80,29 -60,37 -34,32 M26,34 C50,39 74,30 102,34', 3, sang)
    return G.dat(0, y, 1, s)


def sang_vien(s, mau='#6A6F80'):
    """Con đen: đổi nét viền khung sang xám sáng để các bộ phận không dính thành một khối (con ngươi giữ đen)."""
    return s.replace('stroke="#2A2E33"', f'stroke="{mau}"')


def ret(F, sang, NG, chan, mat, canh=None, them=''):
    """Rết khung 23. canh: None bỏ cánh; (màu,) giữ một đôi cánh giữa; F thân, sang vệt sáng và càng, NG ngấn đốt, chan chân."""
    s = G.doc('23')
    if canh is None:
        s = G.bo(s, 'M0,0 C30.5', 'M0,0 C36.5', 'M0,0 C37.5', 'M8,-1 C')
    else:
        s = G.bo(s, 'M0,0 C30.5', 'M0,0 C37.5', 'M8,-1 C48.8', 'M8,-1 C60.0')
    s = G.to(s, {'#FBFDFF': (canh or ('#FBFDFF',))[0], '#E4F5FC': sang, '#9AD3EA': F, '#2F7FC4': mat, '#4C94B8': chan, '#5FAFD0': NG})
    return d.T(s + them)


def tam(F, DAU, CHAN, mat, van='', them='', rau=True, chan=True, dom=None):
    """Tằm khung 24. van: lớp giữa thân và đầu; them: trên cùng; dom: màu chấm trên đốt (None: bỏ)."""
    s = K.tam(K.M(F, DAU, CHAN, v=dom or '#010203', mat=mat))
    if not dom:
        s = re.sub(r'<ellipse[^>]*fill="#010203"[^>]*/>', '', s)
    if not chan:
        s = G.bo(s, 'M132-18V0', 'M96-18V0', 'M52-18V0', 'M8-18V0', 'M-84-92L', 'M-94-126L')
    if not rau:
        s = G.bo(s, 'M22-50C24-66')
    i = s.rindex('<g transform="translate(-62,-186)')
    return s[:i] + van + s[i:] + them


def nga(CANH, THAN, DM, mat, van='', them=''):
    """Bướm, ngài khung 21. van: hoa văn trên cánh PHẢI (tự lật sang trái)."""
    s = G.to(G.doc('21'), {'#D9B563': CANH, '#F6E7B8': THAN, '#94702F': DM, '#C9503A': mat})
    return d.T(G.truoc(s, '<path d="M-16,-150', d.doi_(van)) + them)


CANH21 = 'M12,-150 C30,-220 90,-262 140,-250 C152,-214 142,-170 114,-150 C138,'


def dai_thon(diem, day, mau, vien=None, w=2.4, mo=1, lech=1.0):
    """Dải thuôn nhọn HAI đầu đi qua chuỗi điểm (gió, râu): bề dày theo hình sin; lech > 1 dồn chỗ dày về cuối."""
    import math
    n, L, R = len(diem) - 1, [], []
    for i, (x, y) in enumerate(diem):
        (xa, ya), (xb, yb) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
        dd = math.hypot(xb - xa, yb - ya) or 1
        r = day / 2 * math.sin(math.pi * (i / n) ** lech) + .3
        L.append(f'{x - (yb - ya) / dd * r:.1f},{y + (xb - xa) / dd * r:.1f}')
        R.append(f'{x + (yb - ya) / dd * r:.1f},{y - (xb - xa) / dd * r:.1f}')
    D_ = 'M' + ' L'.join(L + R[::-1]) + 'Z'
    return f'<path d="{D_}" fill="{mau}" fill-opacity="{mo}"' + (f' stroke="{vien}" stroke-width="{w}" stroke-linejoin="round"/>' if vien else '/>')


def bez(*P, n=16):
    """Chuỗi điểm trên các đoạn bezier: bez((x0, y0), (c1x, c1y, c2x, c2y, x, y), ...)."""
    (x0, y0), ra = P[0], [P[0]]
    for a, b_, c, d_, x, y in P[1:]:
        for i in range(1, n + 1):
            u = i / n; v = 1 - u
            ra.append((v ** 3 * x0 + 3 * v * v * u * a + 3 * v * u * u * c + u ** 3 * x, v ** 3 * y0 + 3 * v * v * u * b_ + 3 * v * u * u * d_ + u ** 3 * y))
        x0, y0 = x, y
    return ra


def gio_quanh(vong, mau='#E4F7F3', vien='#86C9C1'):
    """Gió xoáy ôm thân (user 2026-12-27: gió cũ cuộn móc không đẹp): mỗi vòng là một dải lụa gió thon hai đầu lượn quanh con vật, nửa xa sau thân, nửa gần trước thân.
    vong = [(cx, cy, rx, ry, góc đầu, góc cuối, bề dày, nghiêng)]; góc 0 = phải, 90 = trước mặt, 270 = phía sau. Trả (lớp sau, lớp trước)."""
    import math
    sau = truoc = ''
    for cx, cy, rx, ry, a0, a1, w, ng in vong:
        P = []
        for i in range(73):
            g = math.radians(a0 + (a1 - a0) * i / 72)
            P.append((cx + rx * math.cos(g), cy + ry * math.sin(g) + ng * math.cos(g), math.sin(g) >= 0))
        diem = [(x, y) for x, y, _ in P]
        ca = dai_thon(diem, w, mau, vien, 2.2, .9) + dai_thon([(x, y - w * .1) for x, y in diem[14:58]], w * .22, '#FFFFFF')
        k = len(_canh) and _canh.__setitem__(0, _canh[0] + 1) or _canh[0]
        cat_ = lambda ten, tren: f'<clipPath id="{ten}"><path d="M-400,{cy - ng:.1f} L400,{cy + ng:.1f} L400,{-600 if tren else 200} L-400,{-600 if tren else 200}Z"/></clipPath><g clip-path="url(#{ten})">{ca}</g>'
        sau += cat_(f'gq{k}s', True)
        truoc += cat_(f'gq{k}t', False)
    return sau, truoc



def _k6():
    """Bộ nhân vật k6 (đã duyệt): (module ve_nhan_vat, dict tên -> nhân vật)."""
    import pathlib
    import sys
    k = str(pathlib.Path(__file__).resolve().parents[1] / 'k6-nhan-vat')
    if k not in sys.path:
        sys.path.append(k)
    import luot_lon
    import ve_nhan_vat as NV
    return NV, {c.ten: c for _t, ds in luot_lon.BANG.values() for c in ds}


def dau_k6(ten, x, y, r, manh=False, **doi):
    """Đầu người lấy nguyên từ nhân vật k6 đã vẽ (tóc sau + đầu), tâm (x, y), bán kính r; doi: thuộc tính đổi (toc, da, phu...)."""
    import copy
    NV, ds = _k6()
    c = copy.copy(ds[ten])
    for k, v in doi.items():
        setattr(c, k, v)
    o = NV.back_hair(c, y, r, 1) + NV.head(c, y, r)
    if manh:      # user 2026-12-29: nét đầu bị đậm hơn thân (nét k6 không co theo cỡ hình); cho nét co theo đầu
        o = o.replace(' vector-effect="non-scaling-stroke"', '')
    return f'<g transform="translate({x},0)">' + o + '</g>'


def dau_k6_phu(ten):
    """Danh sách chi tiết phụ trên mặt của một nhân vật k6."""
    return list(_k6()[1][ten].phu)


# ---------- côn trùng (lô 4-16 đến 4-20) ----------
def ong_chinh(F, SOC, CANH, mat, LONG='#FFF1C4', GAN='#A9C4D0', kim=None, kim_dai=0, tren='', sau=''):
    """Ong nhìn thẳng khung 20. kim: màu kim; kim_dai: kéo dài thêm xuống dưới; tren: lớp trên đầu (tâm đầu (0,-194), rộng ±59); sau: lớp sau cánh."""
    s = G.to(G.doc('20'), {'#EDB52F': F, '#3D3430': SOC, '#EAF4F8': CANH, '#A9C4D0': GAN, '#C9503A': mat, '#FFF1C4': LONG})
    i = s.index('<path d="M-8,-26')
    j = s.index('/>', i) + 2
    s = s[:i] + p(f'M-8,-26 L0,{-2 + kim_dai} L8,-26Z', kim or SOC) + s[j:]
    return d.T(sau + s + tren)


def ong_ben(ma, F, SOC, CANH, mat, *, DM=None, GAN='#9FB6C2', kim='#2A2E33', kim_dai=30, LONG=None, soc=4, mo=.88, bung='', them=''):
    """Ong bắp cày nhìn nghiêng, bay về bên trái, tâm (0,0), rộng khoảng ±150: đầu, ngực, eo thắt, bụng giọt nước cong xuống, kim ở chót."""
    DM = DM or SOC
    B_ = 'M24,-2 C44,-40 106,-38 130,4 C144,32 140,62 130,84 C104,78 50,58 24,12Z'
    canh = lambda g, k, mm: f'<g opacity="{mo}">' + G.dat(-2, -30, k, G.p('M0,0 C10,-44 60,-96 128,-104 C150,-92 136,-54 96,-26 C62,-4 24,6 0,0Z', mm, 3.4) + n_('M8,-8 C40,-48 80,-78 124,-92 M12,-4 C50,-22 84,-40 114,-62 M62,-60 L74,-32', 2.4, GAN), g) + '</g>'
    chan = lambda D_: n_(D_, 11, '#2A2E33') + n_(D_, 4.6, DM)
    s = canh(-26, 1.0, CANH) + chan('M10,14 L30,44 L20,70 L30,82') + chan('M-12,18 L-2,52 L-16,76 L-8,90')
    s += p(f'M124,78 L{134 + kim_dai * .16:.0f},{82 + kim_dai} L137,72Z', kim, 3)
    vach = ''.join(G.p(f'M{x},{-60 + i * 8} C{x + 16},{-20 + i * 8} {x + 6},{30 + i * 6} {x - 20},{90 + i * 4} L{x - 3},{100 + i * 4} C{x + 24},{34 + i * 6} {x + 34},{-20 + i * 8} {x + 18},{-60 + i * 8}Z', SOC, 0) for i, x in enumerate((48, 80, 110, 136)[:soc]))
    s += p(B_, F, 3.6) + G.cat(f'ob-{ma}', B_, vach + bung, 3.6) + e(24, 3, 11, 10, DM)
    s += e(-14, -8, 40, 33, DM if LONG is None else F)
    if LONG:
        s += p('M-46,-26 L-38,-40 L-30,-34 L-20,-46 L-10,-37 L2,-44 L8,-32 L22,-30 C26,-10 14,-6 -10,-8 C-30,-8 -48,-10 -46,-26Z', LONG, 3)
    else:
        s += n_('M-36,-26 C-24,-34 -8,-36 6,-32', 4.4, F)
    s += chan('M-34,16 L-32,46 L-52,62 L-48,76')
    s += canh(0, .92, CANH)
    s += n_('M-74,-42 C-78,-66 -96,-82 -122,-80 M-60,-44 C-58,-70 -72,-94 -96,-104', 9, '#2A2E33') + n_('M-74,-42 C-78,-66 -96,-82 -122,-80 M-60,-44 C-58,-70 -72,-94 -96,-104', 3.2, DM)
    s += p('M-88,18 C-104,18 -112,32 -104,44 C-100,34 -92,32 -80,32Z', DM, 3) + p('M-68,-48 C-42,-48 -34,-26 -38,-4 C-42,20 -60,32 -78,30 C-98,26 -104,4 -100,-16 C-96,-38 -84,-48 -68,-48Z', F)
    s += e(-80, -12, 13, 17, mat, 3.2) + e(-83, -10, 6, 9, '#1A1C20', 0) + e(-86, -17, 3, 3.6, '#FFFFFF', 0) + n_('M-98,-34 L-66,-30', 5.4) + n_('M-92,18 Q-84,23 -74,20', 3)
    return s + them


def muoi(ma, F, SOC, CANH, mat, GAN='#9FB6C2', VOI='#2A2E33', bung_no=None):
    """Muỗi nhìn nghiêng quay trái, tâm (0,0): lưng gù, vòi dài, chân mảnh gập cao, bụng thon có khoang; bung_no: màu máu trong bụng."""
    chan = lambda D_: n_(D_, 8, '#2A2E33') + n_(D_, 3, SOC)
    canh = lambda g, k: '<g opacity=".85">' + G.dat(6, -28, k, G.p('M0,0 C22,-32 80,-60 142,-52 C156,-40 130,-14 92,-4 C56,6 20,8 0,0Z', CANH, 3.2) + n_('M8,-5 C46,-28 90,-44 138,-46 M10,0 C50,-12 86,-20 120,-26', 2.2, GAN), g) + '</g>'
    B_ = 'M18,-6 C52,-18 108,10 144,54 C150,66 140,74 128,68 C84,58 34,34 14,14Z'
    s = canh(-34, .98) + chan('M8,14 L44,-34 L84,50 L104,112') + chan('M-6,16 L-2,-30 L38,60 L44,122')
    s += p(B_, F) + G.cat(f'mu-{ma}', B_, (G.p('M44,-20 C80,-10 120,20 150,60 L126,80 C90,64 60,50 34,34Z', bung_no, 0) if bung_no else '') + n_('M40,-14 L28,30 M62,-8 L46,40 M84,2 L68,50 M106,18 L90,60 M126,34 L112,68', 5, SOC), 3.6)
    s += e(-6, -8, 34, 30, F) + n_('M-28,-22 C-16,-36 6,-36 18,-24', 4, SOC) + canh(-8, .96) + chan('M-22,14 L-52,-20 L-62,64 L-82,116') + chan('M-10,18 L-24,-6 L-20,76 L-32,124')
    s += p('M-66,14 L-150,72 L-58,24Z', VOI, 3) + n_('M-62,-10 C-76,-30 -100,-36 -118,-30 M-54,-14 C-62,-40 -84,-54 -104,-52', 3.4)
    s += e(-52, 4, 25, 25, F) + e(-60, 0, 11, 13, mat, 3) + e(-63, 1, 5, 7, '#1A1C20', 0) + e(-65, -5, 2.6, 3, '#FFFFFF', 0) + n_('M-76,-16 L-48,-14', 4.6)
    return s


def sen(ma, F, BU, DM, mat, rau, vo=None, van=''):
    """Sên (vo=None) hoặc ốc sên bò sang trái, đứng trên đất y=0. rau: chuỗi râu, vòi mọc từ đỉnh đầu (đầu tâm (-102,-106), rộng ±44), vẽ sau đầu; vo: màu (vỏ, xoáy)."""
    T_ = 'M172,-2 C146,-30 98,-70 32,-78 C-8,-82 -38,-92 -52,-122 C-64,-154 -98,-164 -126,-148 C-154,-130 -154,-96 -138,-70 C-128,-50 -132,-24 -144,-4 Q14,10 172,-2Z'
    s = rau + p(T_, F) + G.cat(f'sen-{ma}', T_, G.p('M-170,20 L-146,-22 C-60,-8 60,-16 190,-10 L190,20Z', BU, 0) + van + n_('M-146,-22 C-60,-8 60,-16 172,-12', 3, DM), 3.6)
    if vo:
        s += p('M-34,-84 C-36,-150 14,-190 66,-178 C116,-166 138,-116 114,-72 C96,-44 40,-34 2,-48 C-20,-56 -34,-68 -34,-84Z', vo[0]) + n_('M4,-50 C76,-44 112,-84 96,-126 C82,-160 30,-162 16,-126 C6,-96 34,-74 58,-86 C78,-98 70,-124 52,-122', 5, vo[1]) + n_('M-18,-124 C-10,-148 8,-164 28,-170', 5, '#FFFFFF').replace('/>', ' opacity=".5"/>')
    b = K.But('sen' + ma, '#22262C', K.NET)
    return s + K.mat(b, mat, .66, -104, -108) + n_('M-116,-80 Q-104,-72 -92,-80', 3.2)


def ngua(than, dam, bung, mat, luoi=None, canh='', them='', tren_canh=''):
    """Bọ ngựa khung 22. luoi: màu lưỡi đao thay hai chi trước (mẫu Kim Bối Yêu Lang); canh: lớp sau thân (cánh); them: trên cùng (đầu tâm (0,-228))."""
    s = G.to(G.doc('22'), {'#466F2A': dam, '#7FAA45': than, '#DAE6A6': bung, '#F0A92B': mat})
    if luoi:
        dd = 'M-12,0 C-12,-17 12,-17 12,0 C14,30 0,60 -14,80 L-14,64 L-23,60 L-14,48 L-22,43 L-13,32 L-20,26 L-12,16Z'
        el = re.search(re.escape(f'<path d="{dd}"') + r'[^>]*/>', s).group(0)
        s = s.replace(el, G.p('M-9,2 C-9,-14 10,-14 11,2 L13,16 C26,42 24,84 2,122 C-2,98 -10,72 -20,58 C-14,44 -10,26 -9,2Z', luoi, 3.6) + G.n_('M3,14 C14,42 14,74 4,102', 2.8, dam))
    i = s.index('/>') + 2
    return d.T(s[:i] + canh + s[i:] + them)


def canh_ve(x, y, k, goc, mau='#EEF6FA', GAN='#8FA9B8', mo=.88):
    """Đôi cánh ve (chuồn, ve sầu) mọc đối xứng từ (±x, y): goc âm = hất lên."""
    c = G.p('M0,0 C26,-34 90,-58 134,-40 C144,-20 110,8 60,14 C30,18 8,12 0,0Z', mau, 3.2) + n_('M8,-3 C44,-24 82,-36 122,-34 M22,3 C54,-4 86,-10 116,-20 M58,-22 L66,8 M90,-32 L94,0', 2.3, GAN)
    return f'<g opacity="{mo}">' + d.doi_(G.dat(x, y, k, c, goc)) + '</g>'


def trung_nho(F, DM, CANH, mat, x=0, y=0, k=1, r=0):
    """Trùng bay nhỏ trong đàn, đơn giản, đọc được khi thu nhỏ: thân bầu, hai cánh, hai mắt; tâm (0,0), rộng ±60."""
    s = d.doi_(G.p('M10,-10 C30,-46 66,-48 66,-22 C66,2 34,8 10,2Z', CANH, 3.4)) + p('M0,-26 C24,-26 28,4 20,24 C14,40 6,48 0,50 C-6,48 -14,40 -20,24 C-28,4 -24,-26 0,-26Z', F, 3.8) + n_('M-22,8 Q0,16 22,8 M-17,26 Q0,33 17,26', 3.4, DM)
    s += n_('M8,-46 Q12,-62 26,-66 M-8,-46 Q-12,-62 -26,-66', 3.6) + e(0, -32, 24, 20, F, 3.8) + d.doi_(e(10, -32, 7, 8, mat, 2.6) + e(9.4, -31, 3, 4, '#17191F', 0))
    return G.dat(x, y, k, s, r)


def chop(ma, x, y, rx, ry, mau, mo=.5, do=12):
    """Quầng sáng, đám mây màu mép nhòe."""
    return nhoe(ma, e(x, y, rx, ry, mau, 0), mo, do)

def ong_mau(F, SOC, CANH, mat, *, GAN='#A9C4D0', LONG='#FFF1C4', kim=None, tren='', sau=''):
    """Ong mẫu đàn ong đỏ (khung 20, đã duyệt đợt 2; user 2026-12-29: mọi loài ong đợt 4 dùng mẫu này, tô lại màu và thêm chi tiết):
    hai đôi cánh, cổ lông, dấu trán, ba đốt chót bụng. Gốc giữa chân y=0, cao ~290."""
    canh2 = d.doi_(p('M24,-108 C56,-122 108,-104 112,-70 C114,-44 82,-34 58,-48 C42,-60 30,-84 24,-108Z', CANH) + n_('M34,-102 C64,-94 86,-78 100,-58', 3, GAN))
    dau = p('M0,-236 L7,-224 L0,-212 L-7,-224Z', kim or SOC, 2.6) + tren
    s = ong_chinh(F, SOC, CANH, mat, LONG=LONG, GAN=GAN, kim=kim, kim_dai=14, sau=sau + canh2, tren=dau)
    return bo_bong(s)

