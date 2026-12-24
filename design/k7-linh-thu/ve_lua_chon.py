"""3 phương án cho Báo Lân Thú và Mặc Giao theo phong cách lần 3 (dáng tự nhiên) -> lua-chon.svg/png."""
import math
import pathlib
import subprocess

from bo_thu import kin
from net import NET, But, cong, deu, doi

D = pathlib.Path(__file__).parent


def bong(rx, x=0):
    return f'<ellipse cx="{x}" rx="{rx}" ry="13" fill="#808080" opacity=".28"/>'


def dat(x, y, k, s, r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({k})">{s}</g>'


def ong(C, k):
    return [(x + math.sin(a) * r * k, y - math.cos(a) * r * k) for x, y, r, a in C]


def L(Q):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q)


def dai(C, k1, k2):
    return L(ong(C, k1) + ong(C, k2)[::-1]) + 'Z'


# ---------- Báo Lân Thú ----------
VANG, VANG2, KEM, DEN, BAC, BAC2 = '#F2BC38', '#D59A28', '#FBE7B2', '#3A3128', '#DDE3EA', '#AEB8C6'


def dom(b, *ds):
    """Đốm báo: vệt cong hở, gọn."""
    return ''.join(f'<g transform="translate({x},{y}) rotate({g}) scale({k})">' + b.p('M-9 2C-10-8 4-11 9-4C11 2 8 7 3 7C6 1 0-3-9 2Z', DEN, 0) + '</g>' for x, y, g, k in ds)


def dau_bao(b, sung='cong', lim=False):
    """Đầu báo: rộng ngang, má xù, mõm nhỏ, mắt bạc. Tâm (0,0), rộng ~170."""
    s = ''
    if sung == 'cong':
        s += doi(b.p('M22-50C20-78 34-100 64-112C58-94 62-76 56-46Z', BAC) + b.n_('M30-70L52-66M37-86L55-82', 2.6, BAC2))
    elif sung == 'gac':
        s += doi(b.p('M20-50C22-74 26-92 46-112C48-102 47-96 45-89C54-92 64-94 74-104C74-84 58-72 50-46Z', BAC) + b.n_('M30-64L47-60', 2.6, BAC2))
    else:
        s += doi(b.p('M24-50C24-68 30-80 42-88C52-78 54-64 52-46Z', BAC))
    s += doi(b.p('M44-46C58-76 80-84 92-78C100-56 92-32 76-16Z', VANG) + b.p('M58-46C68-62 78-68 85-66C88-52 84-40 74-28Z', KEM, 0))
    s += b.p('M0-60C44-60 78-40 82-4C86 0 94 4 100 14C92 14 88 16 86 18C90 24 92 32 92 38C82 36 76 36 70 38C52 56 26 62 0 62C-26 62-52 56-70 38C-76 36-82 36-92 38C-92 32-90 24-86 18C-88 16-92 14-100 14C-94 4-86 0-82-4C-78-40-44-60 0-60Z', VANG)
    s += b.p('M0 14C20 6 44 18 42 38C38 54 18 58 0 58C-18 58-38 54-42 38C-44 18-20 6 0 14Z', KEM, 0)
    s += b.p('M-6-58L0-28L6-58Z', DEN, 0) + doi(b.p('M16-56L14-36L25-53Z', DEN, 0) + b.p('M78-14L62-10L80-4Z', DEN, 0) + b.p('M80 14L66 14L78 21Z', DEN, 0))
    if lim:
        s += doi(b.p('M16 0C28-8 48-8 60-2C56 14 24 18 16 0Z', BAC, 3) + b.e(38, 3, 5, 8, '#1E2127', 0) + b.e(42, 0, 2.6, 2.6, '#FFF', 0) + b.n_('M12-1Q38-12 64-3', 5))
    else:
        s += doi(b.p('M14 0C20-24 48-28 62-12C58 12 26 20 14 0Z', BAC, 3) + b.e(39, -6, 6, 13, '#1E2127', 0) + b.e(44, -12, 4, 4, '#FFF', 0) + b.n_('M10-6Q32-32 65-15', 5.2))
    s += b.p('M-10 18Q0 13 10 18Q8 28 0 31Q-8 28-10 18Z', '#7A3B36', 3) + b.n_('M0 31V37M-20 39Q-9 48 0 37Q9 48 20 39', 3.2)
    return s + doi(b.p('M11 44l3 11l6-11z', '#FFF', 2.4))


def chan_bao(b, x, y0, f, r=17):
    """Chân thẳng, bàn chân tròn, hai nét ngón ngắn."""
    return b.p(f'M{x - r} {y0}L{x - r} -20C{x - r - 9} -14 {x - r - 9} 6 {x - 4} 6L{x + 4} 6C{x + r + 8} 6 {x + r + 8} -14 {x + r} -20L{x + r} {y0}', f) + b.n_(f'M{x - 7}-3V5M{x + 6}-3V5', 2.8)


def duoi_bao(b, P, ngon):
    C = cong(P)
    return b.p(dai(C, 1, -1), VANG) + ngon


def bao_ngoi():
    b = But('a', '#2A2E33', NET)
    s = duoi_bao(b, [(40, -26, 13), (110, -18, 14), (160, -48, 13), (164, -98, 12), (140, -134, 11), (146, -172, 9)],
                 b.p('M136-160C112-180 124-208 154-228C150-210 176-204 172-178C170-162 154-154 136-160Z', DEN))
    T = kin(-190, [(40, -190, 54, -160, 62, -120), (72, -92, 98, -70, 98, -36), (98, -8, 78, -2, 0, -2)])
    s += b.p(T, VANG) + doi(dom(b, (72, -82, 20, 1.1), (76, -48, 60, 1.2)))
    s += doi(b.p('M44-6C44-24 60-28 76-26C94-24 102-14 100-4C98 6 90 6 74 6C56 6 44 6 44-6Z', VANG) + b.n_('M66-2V5M80-2V5', 2.8))
    s += chan_bao(b, -22, -100, VANG) + chan_bao(b, 22, -100, VANG)
    s += ''.join(b.p(q, DEN, 0) for q in ('M-39-62l14 5l-14 5z', 'M-39-42l11 4l-11 5z', 'M39-62l-14 5l14 5z', 'M39-42l-11 4l11 5z'))
    s += b.p('M-54-160C-56-126-48-104-38-90L-28-102L-16-78L0-94L16-78L28-102L38-90C48-104 56-126 54-160Z', KEM)
    return bong(118) + dat(-12, 0, 1, s + dat(0, -212, 1.04, dau_bao(b, 'cong')))


def bao_dung():
    b = But('b', '#2A2E33', NET)
    s = duoi_bao(b, [(120, -140, 14), (168, -146, 13), (182, -190, 12), (156, -228, 11), (168, -270, 8)],
                 b.p('M156-262C132-282 146-312 172-330C170-312 196-304 190-278C186-262 172-254 156-262Z', KEM))
    s += chan_bao(b, -14, -90, VANG2, 16) + chan_bao(b, 82, -90, VANG2, 16)
    s += b.p('M-96-170C-50-194 20-170 74-180C124-188 154-158 150-116C148-92 146-80 142-60L142-20C150-14 150 6 126 6L118 6C98 6 96-14 104-20L98-66C60-60 10-58-28-70L-30-20C-22-14-22 6-46 6L-54 6C-76 6-76-14-68-20L-76-80C-104-104-112-146-96-170Z', VANG)
    s += b.n_('M98-66C88-84 92-104 104-116', NET) + b.n_('M-58-3V5M-45-3V5M115-3V5M128-3V5', 2.8)
    s += dom(b, (22, -148, 10, 1.3), (62, -152, 30, 1.2), (36, -106, 0, 1.2), (76, -108, 60, 1.1), (118, -146, 40, 1.3), (124, -100, 80, 1.1), (122, -60, 90, .9), (-50, -56, 90, .9))
    # vảy lân ở vai: dấu hiệu "lân"
    s += ''.join(b.p(f'M{x - 11} {y}Q{x} {y + 18} {x + 11} {y}', 'none', 3, VANG2) for x, y in ((-46, -96), (-26, -96), (-6, -96), (-36, -84), (-16, -84)))
    bom = b.p('M0-104C-14-92-30-90-44-92C-70-86-86-70-94-46C-116-40-124-26-128-8C-116-10-112-8-108-4C-122 14-118 32-108 50C-102 42-96 42-90 44C-88 66-70 82-46 90C-46 80-42 76-36 74C-26 90-12 98 0 104C12 98 26 90 36 74C42 76 46 80 46 90C70 82 88 66 90 44C96 42 102 42 108 50C118 32 122 14 108-4C112-8 116-10 128-8C124-26 116-40 94-46C86-70 70-86 44-92C30-90 14-92 0-104Z', KEM)
    return bong(140, 24) + s + dat(-72, -218, .98, bom + dau_bao(b, 'gac'))


def bao_nam():
    b = But('c', '#2A2E33', NET)
    s = duoi_bao(b, [(120, -30, 14), (176, -34, 14), (194, -84, 13), (162, -122, 12), (152, -166, 10)],
                 b.p('M140-160C120-184 136-212 162-228C160-210 184-202 178-176C174-160 158-150 140-160Z', DEN))
    s += b.p('M-104-2C-124-70-84-130-10-134C70-150 152-120 158-50C160-16 146-2 116-2Z', VANG)
    s += dom(b, (74, -112, 10, 1.3), (108, -104, 30, 1.3), (138, -74, 60, 1.1))
    s += b.p('M50-4C40-44 66-78 104-76C140-74 156-40 146-10Q142-2 132-2L60-2Z', VANG) + dom(b, (88, -52, 10, 1.1), (116, -46, 50, 1.1))
    s += b.p('M36-8C36-22 48-26 66-26L108-26C124-24 124 6 106 6L52 6C40 6 36 2 36-8Z', VANG) + b.n_('M50-3V5M63-3V5', 2.8)
    for x in (-94, -16):
        s += b.p(f'M{x - 24}-14C{x - 24}-44 {x - 14}-56 {x}-56C{x + 14}-56 {x + 24}-44 {x + 24}-14C{x + 26} 2 {x + 14} 6 {x} 6C{x - 14} 6 {x - 26} 2 {x - 24}-14Z', VANG) + b.n_(f'M{x - 8}-6V5M{x + 8}-6V5', 2.8)
    s += b.p('M-104-66C-100-44-88-34-80-26L-70-38L-56-18L-42-38L-30-26C-20-36-8-48-4-66Z', KEM)
    return bong(150, 18) + dat(-8, 0, 1, s + dat(-55, -122, 1.06, dau_bao(b, 'nho', True)))


# ---------- Mặc Giao ----------
SUNG = '#EFE3C2'
MUC, MUC2, MUC3, BUNG, VAN, BOM, BOM2, LUC, TRAN = '#434E62', '#343D4F', '#2B3342', '#C6D3CD', '#8FA5A0', '#5C4A86', '#8E78BE', '#4FD08A', '#D9AE62'


def dau_giao(b, bom=False, sung_giua=False, sung_nhanh=False):
    """Đầu tròn theo hình user đã chỉnh (bo_thu.mac_giao), tâm (0,0), rộng ~155."""
    b2 = But(b.ten + 'h', b.vien, round(NET / .42, 2))
    s = ''
    if bom:
        s += b2.p('M-60 312C-150 300-226 352-236 430C-272 440-290 470-296 510C-272 500-256 502-246 512C-270 548-262 594-236 630C-226 610-212 604-196 606C-188 656-150 694-100 706C-104 684-96 674-84 668C-60 696-30 712 0 724C30 712 60 696 84 668C96 674 104 684 100 706C150 694 188 656 196 606C212 604 226 610 236 630C262 594 270 548 246 512C256 502 272 500 296 510C290 470 272 440 236 430C226 352 150 300 60 312Z', BOM)
    else:
        s += doi(b2.p('M134 378C160 346 186 346 212 334C231 330 233 352 224 374C212 406 192 426 164 428Z', MUC) + b2.n_('M211 357C190 370 176 384 171 406', 7)
                 + b2.p('M170 466C196 450 214 446 227 443C239 442 237 453 229 463C218 477 214 490 221 495C227 499 233 502 238 506C225 512 214 523 208 534C205 543 211 549 216 557C200 560 186 567 164 576Z', MUC) + b2.n_('M222 506Q208 502 195 509', 6, MUC3))
    if sung_giua:
        pass          # sừng vẽ sau đầu (mọc từ giữa trán)
    elif sung_nhanh:      # sừng rồng chia nhánh: thân sừng và 2 nhánh, vẽ kép (viền rồi lõi)
        d = 'M112 336C122 272 150 222 196 168M126 296C152 290 176 296 200 282M142 254C132 234 130 214 136 192'
        s += doi(b2.n_(d, 34) + b2.n_(d, 19, SUNG))
    else:
        s += doi(b2.p('M92 335L142 362C152 330 186 290 188 230C188 205 172 196 164 208C156 230 156 262 140 280C134 268 136 254 124 252C108 252 114 280 112 292Z', '#666D7E'))
    s += b2.p(kin(304, [(104, 304, 180, 362, 184, 462), (188, 580, 120, 657, 0, 657)]), MUC)
    if sung_giua:   # sừng dài một chiếc mọc từ giữa trán (vị trí hình thoi của rắn và rồng)
        s += b2.p('M0 446L32 410C27 352 15 288 7 226C3 206 1 194 0 186C-1 194 -3 206 -7 226C-15 288 -27 352 -32 410Z', '#666D7E') + b2.n_('M-13 356Q0 364 13 356M-9 306Q0 313 9 306', 5, '#A6ABBE')
    if not sung_giua:
        s += b2.p('M0 255C18 275 28 300 28 315C28 335 12 362 0 375C-12 362-28 335-28 315C-28 300-18 275 0 255Z', TRAN)
    s += doi(b2.p('M42 508C54 456 116 446 146 482C136 534 74 548 42 508Z', LUC, 7)) + ''.join(b2.e(x, 494, 11, 30, '#17191F', 0) + b2.e(x + 10, 480, 9, 9, '#FFF', 0) for x in (-94, 94))
    s += doi(b2.n_('M34 492C54 444 116 430 154 470', 12) + b2.n_('M24 562C27 552 40 552 43 561', 7.5) + b2.p('M19 605L27 630L38 600Z', '#FFF', 5) + b2.n_('M80 584C120 572 146 594 164 610C190 630 224 622 216 600C212 592 202 594 202 602', 8))
    return dat(0, -205, .42, s + b2.n_('M-46 594Q0 626 46 594', 8))


def dau_rong(b):
    """Đầu mõm dài, bờm xoã hai bên, sừng vút ra sau. Tâm (0,0)."""
    s = b.p('M-20 62C-16 80-8 90 0 108C8 90 16 80 20 62Z', BOM)
    s += doi(b.p('M30-46C62-66 88-60 118-84C112-58 100-44 88-36C106-36 122-28 142-34C128-10 110 0 92 0C104 10 114 20 130 24C104 40 70 40 38 26Z', BOM) + b.n_('M62-40L92-54M72-14L108-20M66 10L94 18', 3.2, BOM2))
    s += doi(b.p('M12-50C14-78 32-104 74-130C66-108 68-88 60-70C56-58 50-46 40-38Z', '#666D7E') + b.n_('M25-72L46-62M38-92L58-80', 2.8, '#A6ABBE'))
    s += b.p(kin(-60, [(40, -60, 70, -44, 72, -12), (73, 8, 58, 18, 50, 28), (52, 54, 34, 74, 0, 74)]), MUC)
    s += b.p(kin(-44, [(10, -30, 12, -4, 18, 14), (36, 20, 42, 38, 30, 48), (14, 55, 6, 55, 0, 55)]), '#5A6780', 0)
    s += doi(b.p('M14-4C18-28 50-34 65-17C60 8 28 13 14-4Z', LUC, 3) + b.e(40, -11, 5, 12, '#17191F', 0) + b.e(45, -17, 4, 4, '#FFF', 0) + b.n_('M9-10C20-34 50-40 71-21', 5.6))
    s += doi(b.e(13, 36, 4.6, 3.2, b.vien, 0) + b.p('M18 60l5 15l8-18z', '#FFF', 2.6) + b.n_('M40 44C72 36 78 70 112 56', 3.8, BOM))
    return s + b.n_('M-36 54C-16 64 16 64 36 54', NET)


def gai(b, C, k0, cao, buoc=1.1):
    """Vây gai liền một dải dọc lưng, đầu tròn."""
    P = deu(C, buoc)
    q = lambda c, k: '{:.1f} {:.1f}'.format(*ong([c], k)[0])
    d = 'M' + q(P[0], k0)
    for u, v in zip(P, P[1:]):
        m = ((u[0] * .35 + v[0] * .65), (u[1] * .35 + v[1] * .65), (u[2] + v[2]) / 2, v[3])
        d += f'Q{q(m, k0 + math.copysign(cao * 1.35, k0))} {q(v, k0)}'
    return b.p(d + 'L' + q(P[-1], 0) + 'L' + 'L'.join('{:.1f} {:.1f}'.format(*p) for p in ong(C, 0)[::-1]) + 'Z', MUC2)


def than_giao(b, C, bung=-1, tu=0):
    """Thân ống một dải: bụng sáng ở mép `bung`, vạch bụng cách đều."""
    B = C[tu:]
    mo = [1 - .7 * min(1, n / 22) if tu else .3 for n in range(len(B))]
    s = b.p(dai(C, 1, -1), MUC, 0) + b.p(L([ong([c], m * bung)[0] for c, m in zip(B, mo)] + ong(B, bung)[::-1]) + 'Z', BUNG, 0)
    s += ''.join(b.n_(L([ong([c], .38 * bung)[0], ong([c], .92 * bung)[0]]), 3, VAN) for c in deu(B[24 if tu else 0:], .62)[1:] if c[2] > 9)
    return s + b.p(dai(C, 1, -1), 'none')


def tay_giao(b, f=MUC, vuot=True):
    """Tay ngắn thõng, bàn tròn, ba vuốt nhỏ."""
    v = ''.join(b.p(q, '#F3EFE4', 2.4) for q in ('M22 50L16 66L32 58Z', 'M34 54L36 70L46 57Z', 'M46 50L56 63L56 46Z')) if vuot else ''
    return v + b.p('M-16-14C6-26 26-10 28 12C44 12 60 24 58 40C56 56 24 62 14 46C8 36 10 28 6 22C-6 20-18 8-16-14Z', f)


def giao_cuon():
    b = But('d', '#17191F', NET)
    duoi = cong([(60, -28, 27), (124, -26, 24), (172, -52, 18), (184, -102, 10), (166, -144, 1)])
    s = gai(b, duoi[:-12], 1, .5) + than_giao(b, duoi)
    co = cong([(34, -70, 40), (40, -120, 40), (16, -168, 37), (0, -214, 34)])
    s += gai(b, co, 1, .45, .9) + gai(b, co, -1, .45, .9)
    s += b.p(dai(co, 1, -1), MUC, 0) + b.p(dai(co, .6, -.6), BUNG, 0) + ''.join(b.n_(f'M{x - r * .56:.0f} {y:.0f}Q{x:.0f} {y + 9:.0f} {x + r * .56:.0f} {y:.0f}', 3, VAN) for x, y, r, a in deu(co, .5)[2:]) + b.n_(L(ong(co, 1))) + b.n_(L(ong(co, -1)))
    vay = lambda y, X: ''.join(b.n_(f'M{x - 8} {y}Q{x} {y + 9} {x + 8} {y}', 2.8, '#6A768E') for x in X)
    s += b.p('M-84-122C-40-104 50-104 92-122C124-122 130-72 100-62C50-44-50-44-98-62C-124-74-116-122-84-122Z', MUC) + vay(-94, (-84, -50, -16, 18, 52, 86)) + vay(-78, (-67, -33, 1, 35, 69))
    s += b.p('M-120-74C-60-52 60-52 120-74C158-72 162-16 124-6C60 8-60 8-124-6C-162-16-158-72-120-74Z', MUC) + vay(-42, (-122, -88, -54, -20, 14, 48, 82, 116)) + vay(-24, (-105, -71, -37, -3, 31, 65, 99))
    return bong(150) + s + dat(0, -254, 1.06, dau_giao(b, sung_giua=True))


def giao_bay():
    b = But('e', '#17191F', NET)
    C = cong([(-62, -214, 30), (-86, -150, 35), (-46, -88, 38), (24, -76, 38), (84, -116, 35), (112, -178, 29), (152, -214, 21), (174, -262, 10), (166, -296, 3)])
    may = lambda x, y, k: dat(x, y, k, b.p('M-60 14C-80 12-80-14-58-14C-56-36-24-40-14-24C0-44 34-34 32-14C56-18 66 12 44 14Z', '#D5DAE3', 3.2) + b.n_('M-34 0C-30-14-12-12-14 0M8 2C10-10 26-10 26 0', 3, '#A3ACBC'))
    s = may(118, -18, 1) + dat(-14, -84, .9, tay_giao(b, MUC2), -20) + dat(112, -128, .8, tay_giao(b, MUC2), -10)
    s += gai(b, C, 1, .55) + than_giao(b, C) + dat(-12, 0, 1, b.p('M178-282C156-300 160-330 190-348C188-330 212-322 206-296C200-278 190-274 178-282Z', BOM))
    s += dat(-74, -106, 1, tay_giao(b), 10) + dat(66, -98, .92, tay_giao(b), -6) + may(-118, -10, .95)
    return dat(8, 0, 1, s + dat(-66, -236, 1, dau_giao(b, True)))


def giao_vuon():
    b = But('f', '#17191F', NET)
    C = cong([(168, -150, 4), (184, -98, 12), (150, -46, 22), (76, -32, 31), (-14, -38, 37), (-82, -76, 40), (-92, -146, 39), (-46, -200, 37), (12, -244, 33)])
    s = gai(b, C[64:-14], 1, .5) + dat(-18, -176, .85, tay_giao(b, MUC2), -30) + than_giao(b, C, -1, 44)
    s += b.p('M160-140C136-160 144-190 170-208C170-190 192-182 186-156C182-140 172-134 160-140Z', BOM)
    s += dat(-62, -152, 1.05, tay_giao(b), -24)
    return bong(140, 10) + s + dat(18, -262, .92, dau_rong(b))


HANG = [('Báo Lân Thú', [('A. Ngồi', bao_ngoi), ('B. Đứng bốn chân', bao_dung), ('C. Nằm lười', bao_nam)]),
        ('Mặc Giao', [('A. Cuộn tròn', giao_cuon), ('B. Bay lượn', giao_bay), ('C. Vươn mình', giao_vuon)])]


def main():
    W, H, o = 440, 480, ''
    for j, (ten, ds) in enumerate(HANG):
        for i, (nhan, ve) in enumerate(ds):
            o += f'<rect x="{W * i + 8}" y="{H * j + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * i + W / 2},{H * j + 402})">{ve()}</g><text x="{W * i + W / 2}" y="{H * j + 454}" font-size="22" font-weight="700" fill="#15302A">{ten} {nhan}</text>'
    svg = D / 'lua-chon.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * 3}" height="{H * 2}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1.4', '--timeout=4000', f'--window-size={W * 3},{H * 2}', f'--screenshot={D / "lua-chon.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == "__main__":
    main()
