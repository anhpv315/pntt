"""Hạng D, lô 1: binh khí, châu, hoàn, kính, đỉnh, chung, bình, sơn, kỳ, lưới, thuẫn, áo, thuyền, trận bàn. Mỗi dòng DS: (id, khung, tên, nguồn, hàm vẽ); ch. = số file data/chapters đã mở, DB ch. = dữ liệu trích, SL = suy luận. Chạy: python3 hang_d1.py -> hang-d1.png"""
import math, random
import khung_vat as K, khung_moi as KM, mau_han_lap as MH, hang_a as A, hang_b5 as B5, hang_c1 as C1, hang_c2 as C2
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b1 import vien, loi
from hang_b2 import suong, giao
from hang_b3 import thuan
from hang_c2 import sang, giap_, ban, hach, TR
from khung_moi import cat, tron, la
def ve(f, c, t, p, q, k=.9, n=8): return sang(f(Mau(c, t, p)), q, k, n)
def chau(c, t, q, them='', n=10, r=48): return sang(vien(80, 80, r, c, t) + them, q, .9, n)
def set4(hat, q, v, n=4):   # vài tia sét ngắn quanh vật
    return loi(((40, 44, 14, 22, 3), (120, 44, 148, 24, 3), (40, 116, 14, 138, 3), (120, 116, 148, 138, 3))[:n], hat, q, v)
def ma_ha():
    khi = suong('mhk', ((118, 40, 24, 24), (80, 80, 26, 26), (44, 118, 26, 24)), '#E0202C', .55, 10)
    return nho(khi + hao(K.kiem(Mau('#C8202C', '#8A101C', '#5A0E16')), ('#FF4A4A', 8, 6, .7), TR), .9)
def bay_kiem():
    m = Mau('#4A4955', '#26262E', '#6E6A80'); s = ''.join(G(K.kiem(m), f'translate({x} {y}) scale(.42) rotate(-45 80 80)') for x, y in ((47, 0), (8, 22), (86, 22), (-2, 82), (31, 92), (64, 92), (97, 82)))
    return nho(suong('bkd', ((80, 60, 56, 34), (80, 120, 60, 26)), '#6E6A80', .5, 11) + hao(s, TR), .94)
def lam_ti():
    tia = ''.join(L(f'M{80+30*math.cos(a):.1f} {80+30*math.sin(a):.1f} L{80+76*math.cos(a):.1f} {80+76*math.sin(a):.1f}', '#6FB2F5', 2) for a in (math.radians(i*20+10) for i in range(18)))
    return nho(tia + hao(K.kiem(Mau('#5AA0EC', '#2F6CB8', '#D4E6FA')), ('#6FB2FF', 9, 6, .8), TR), .92)
def quai_chuy():
    dl = lambda x, y: G(P('M-7 0 C-9 -12 9 -12 7 0 L4 3 V8 H-4 V3 Z', '#F2EFE2', 2.4) + C(-2.8, -2, 1.7, NET, 0) + C(2.8, -2, 1.7, NET, 0), f'translate({x} {y})')
    s = quay(R(75, 70, 10, 82, '#5A5560') + C(80, 44, 36, '#6A6474') + P('M100 14 A36 36 0 0 1 80 80 Q102 50 100 14 Z', '#47424F', 0) + C(80, 44, 36, 'none') + ''.join(G(dl(0, 0), f'translate({80+dx} {44+dy}) rotate(-35) scale(1.15)') for dx, dy in ((0, -23), (20, -12), (-20, -12), (0, 0), (22, 11), (-22, 11), (9, 24), (-10, 24))) + C(80, 150, 6, '#8A8496'), 35)
    return nho(suong('qc', ((108, 40, 50, 46),), '#7FE06A', .7, 11) + hao(s, TR), .9)
def loi_trui():
    d = 'M80 4 L98 104 Q100 122 80 128 Q60 122 62 104 Z'; s = P(d, '#F6E9E4') + cat(d, P('M80 0 H110 V130 H80 Z', '#E0503E', 0)) + P(d, 'none') + P('M66 122 H94 L88 146 Q80 152 72 146 Z', '#8A2A20')
    return nho(hao(quay(s, 45), ('#FF8A6A', 9, 6, .8), TR) + set4(31, '#FF9A7A', '#B8402A', 2), .9)
def ngan_cham():
    s = ''.join(G(P('M80 12 L82.6 60 L81.4 136 H78.6 L77.4 60 Z', '#E4EAF1', 2) + E(80, 141, 3.6, 5.4, 'none', 2.2), f'translate({(i-3)*13} {abs(i-3)*3})') for i in range(7))
    return sang(G(s, 'rotate(18 80 80)'), '#B9CBE6')
def giao_tien():   # tiễn đao = kéo: hai lưỡi giao nhau
    l = lambda: P('M72 88 L64 10 Q80 18 86 84 Z', '#2F7F92', 3.2) + L('M73 74 Q69 50 69 26', '#DCE8F0', 2.6) + P('M72 88 L86 84 L98 112 L88 116 Z', '#1F5C6C', 3) + C(98, 130, 15, 'none', 10) + C(98, 130, 15, 'none', 4, '#5FB4C4')
    s = l() + G(l(), 'matrix(-1 0 0 1 160 0)') + C(80, 92, 5, '#DCE8F0', 2.8)
    return nho(hao(G(s, 'rotate(24 80 80)'), ('#6FD0E0', 8, 6, .8), TR), .9)
def dan_loi(): return nho(hao(vien(80, 80, 42, '#EAF5FA', '#C2DAE6'), ('#A9D8F5', 9, 6, .8), TR) + set4(12, '#8FB8FF', '#3E6FC4'), .92)
def loi_van():
    s = ''.join(vien(x, y, 27, '#F7CB3C', '#C8930F') + L(f'M{x-13} {y-6} l8 -6 l3 9 l9 -5 l-2 11 l8 2', '#8A5E0C', 2.6) for x, y in ((80, 48), (45, 108), (115, 108))); return sang(s, '#FFD23A', .92, 11)
def son_hai():
    s = cat(tron(80, 80, 48), P('M24 100 L56 58 L72 78 L88 50 L136 104 V140 H24 Z', '#4E86B4', 2.6) + P('M24 100 Q40 92 56 100 T88 100 T120 100 T140 100 V140 H24 Z', '#A9DAF2', 2.6)) + C(80, 80, 48, 'none')
    q = ''.join(suong(f'sh{i}', ((80 + 46*math.cos(i*1.257), 80 + 46*math.sin(i*1.257), 26, 26),), c, .55, 9) for i, c in enumerate(('#F2C53D', '#5DC46F', '#4F9BE8', '#A56BEA', '#F0644C')))
    return nho(q + hao(vien(80, 80, 48, '#CDE8F8', '#9CC8E4') + s, TR), .92)
def bat_mon():
    g = lambda x, y, k: G(K.kinh(Mau('#FFF3C0', '#C9A24E', '#F0C24B')), f'translate({x-80*k:.1f} {y-80*k:.1f}) scale({k})')
    return sang(''.join(g(80 + 54*math.cos(math.radians(a)), 80 + 54*math.sin(math.radians(a)), .23) for a in range(0, 360, 45)) + g(80, 80, .4), '#FFD24A', .94, 9)
def thoi_tinh():
    s = P('M8 74 L40 36 H152 L120 74 Z', '#EDF7FB') + P('M120 74 L152 36 V88 L120 128 Z', '#BCD9E6') + P('M8 74 H120 V128 H8 Z', '#D9EDF5') + P('M40 100 C36 84 58 82 64 90 C78 82 94 92 88 106 C82 120 48 120 40 100 Z', '#5CB8D8', 3)
    return sang(s, '#A9DCF2', .88)
def tinh_cuong(): return sang(C(80, 80, 52, 'none', 22) + C(80, 80, 52, 'none', 14.5, '#C3CCD8') + L('M42 60 A43 43 0 0 1 66 38', '#FFFFFF', 4), '#C4CFDE')
def hoang_lat():
    lo = P('M32 40 H66 V52 C78 60 86 74 86 98 C86 126 74 138 49 138 C24 138 12 126 12 98 C12 74 20 60 32 52 Z', '#B9855A') + R(27, 28, 44, 14, '#8A5C38', 5)
    return sang(lo + ''.join(vien(x, y, r, '#E8B04A', '#B27E24') for x, y, r in ((106, 122, 16), (136, 126, 14), (122, 98, 14))), '#F5D08A', .92)
def tinh_trao():
    d = 'M18 132 C18 50 48 18 80 18 C112 18 142 50 142 132 Z'
    return sang(P(d, '#EEF8FC') + cat(d, P('M104 10 C124 50 128 100 120 140 H160 V10 Z', '#C8E2EE', 0) + L('M18 98 H142 M26 64 H134 M80 18 V132 M50 26 Q40 80 44 132 M110 26 Q120 80 116 132', '#A6CBDC', 2.4)) + P(d, 'none') + E(80, 134, 66, 12, '#D9EDF5'), '#A9DCF2', .9, 10)
def binh(c, t, p, q, nhan=''): return sang(KM_binh(c, t, p) + nhan, q)
def KM_binh(c, t, p):   # bình ngọc cổ thon, khác hồ lô của khung 22
    d = 'M66 26 H94 V44 C94 58 120 70 120 102 C120 134 106 148 80 148 C54 148 40 134 40 102 C40 70 66 58 66 44 Z'
    return P(d, c) + cat(d, P('M98 44 C120 94 108 128 62 150 H134 V44 Z', t, 0)) + P(d, 'none') + R(60, 14, 40, 13, p, 5)
def huyet_hon(): return sang(''.join(G(KM_binh('#B8303A', '#7A1822', '#3E1218') + phu(((i, 80, 104, 2.2),), '#F6B0A8', 2.6), f'translate({x} {y}) scale(.68)') for i, (x, y) in enumerate(((-8, 20), (60, 36)))), '#F0505A')
def ho_nguyet(): return sang(G(K.nhan(Mau('#DCE4EE', '#A5B1C3', '#8FA6C4')), 'translate(-14 30) scale(.78)') + G(K.nhan(Mau('#DCE4EE', '#A5B1C3', '#8FA6C4')), 'translate(46 2) scale(.78)'), '#B9CBE6')
def thai_quang():
    ma = ('#F0644C', '#F59A3E', '#F2CF45', '#5DC46F', '#5CC7E0', '#4F7FE8', '#A56BEA'); s = P('M80 -2 L84 14 H76 Z', '#F2CF45', 3)
    for i, c in enumerate(ma):
        w, y = 13 + i*5.4, 14 + i*19; s += R(80 - w + 4, y + 7, 2*w - 8, 13, '#FBF8EE', 2, 2.8) + P(f'M{80-w-8:.1f} {y+8} Q{80-w+4:.1f} {y+8} {80-w+7:.1f} {y} H{80+w-7:.1f} Q{80+w-4:.1f} {y+8} {80+w+8:.1f} {y+8} Z', c, 2.8)
    return sang(s + R(32, 147, 96, 10, '#8C93A0', 3), '#E8D8F0', .92, 9)
def hai_son(): return sang(G(K.son(Mau('#7C8CA8', '#54627C', '#E8F2FA')), 'translate(-12 14) scale(.68)') + G(K.son(Mau('#D7E6F0', '#9FBCD0', '#FFFFFF')), 'translate(58 42) scale(.68)'), '#A9D3F0')
def tru_da(c='#A9A498', t='#7C776C'):
    d = 'M56 26 H104 L108 138 H52 Z'
    return sang(P(d, c) + cat(d, P('M88 20 H112 V140 H92 Z', t, 0)) + P(d, 'none') + R(46, 12, 68, 16, c, 3) + R(40, 136, 80, 16, t, 3) + phu(((0, 76, 48, 1.6), (2, 76, 74, 1.6), (3, 76, 98, 1.6), (1, 76, 120, 1.4)), '#3F6E7A', 2.8), '#A9D8DC')
def binh_phong():
    s = ''.join(P(f'M{x} {y0} L{x+44} {y1} V{y1+112} L{x} {y0+112} Z', c) for x, y0, y1, c in ((14, 18, 28, '#5FA79A'), (58, 28, 18, '#7CC4B4'), (102, 18, 28, '#5FA79A')))
    s += P('M66 134 V62 Q80 42 94 60 V126 Z', '#2E3038', 3) + phu(((0, 80, 74, 1),), '#F2CF6A', 2.4) + phu(((2, 80, 92, 1),), '#E4EAF1', 2.4) + phu(((3, 80, 110, 1),), '#F2CF6A', 2.4) + ''.join(L(f'M{x} {y} v12', NET, 5) for x, y in ((16, 131), (58, 141), (102, 131), (144, 141)))
    return sang(s, '#8FE6D4', .92)
def thien_loi_ky():
    k = lambda x, y, g: G(R(-2, 0, 4, 62, '#6E5A8C', 1, 2.4) + P('M2 2 L36 12 L2 28 Z', '#CDB6EE', 2.8) + L('M8 12 l6 -3 l1 6 l7 -2', '#6A35AE', 2), f'translate({x} {y}) rotate({g})')
    return sang(''.join(k(14 + (i % 4)*36, 14 + (i // 4)*70, 0) for i in range(8)), '#B58AF0', .94)
def lac_tinh():
    m = Mau('#2F3F72', '#8D99B4', '#C9D6EE'); s = K.phien(m) + ''.join(C(x, y, r, '#FFF1B8', 0) for x, y, r in ((64, 58, 3), (76, 66, 2.2), (92, 60, 3.2), (98, 76, 2.2), (84, 84, 3), (70, 88, 2.4), (80, 102, 2.6))) + L('M64 58 L76 66 L92 60 L98 76 L84 84 L70 88', '#8FB0EA', 1.6)
    return sang(s, '#9DB8F0')
def lan_phien():
    d = 'M80 14 C112 22 136 40 138 66 C138 106 112 134 80 150 C48 134 22 106 22 66 C24 40 48 22 80 14 Z'
    return sang(P(d, '#DCE4EE') + cat(d, P('M100 10 C116 60 108 110 70 152 H150 V10 Z', '#AAB8CC', 0)) + P(d, 'none') + L('M80 34 V126 M52 48 Q56 88 72 118 M108 48 Q104 88 88 118', '#8697B0', 3), '#C4D4EE', .88, 12)
def hao_duong():
    d = 'M12 36 Q34 20 56 34 T100 32 T148 30 V126 Q128 140 106 126 T60 130 T12 128 Z'
    return sang(P(d, '#F0685A') + cat(d, P('M56 30 Q46 80 60 132 H80 Q68 80 78 26 Z M112 24 Q104 80 116 134 H134 Q122 80 134 24 Z', '#C43E34', 0)) + P(d, 'none'), '#FF7A5A', .92, 11)
def luoi(c, t, p, q, ten, n=8):
    return sang(K.vong(Mau(c, t, p)).replace('luoi', 'luoi' + ten), q, .9, n)
def tu_la_tam():
    d = 'M34 58 L56 26 L92 22 L128 42 L140 80 L124 120 L88 142 L48 130 L24 96 Z'
    return sang(P(d, '#C62F34') + cat(d, P('M100 16 L118 70 L92 146 H150 V16 Z', '#8A181E', 0)) + P(d, 'none') + ''.join(E(x, y, a, b_, '#4E0D12', 2.6) for x, y, a, b_ in ((62, 58, 11, 8), (98, 54, 7, 6), (78, 92, 12, 10), (112, 92, 8, 9), (52, 98, 7, 6), (94, 122, 7, 5))), '#FF3A44', .88, 13)
def cong(c, t, q):   # chiếc la (cồng) treo dây, dùi bên cạnh
    s = L('M44 40 L80 8 L116 40', NET, 6) + L('M44 40 L80 8 L116 40', '#B4543A', 2.6) + C(76, 88, 54, c) + C(76, 88, 40, 'none', 3) + C(76, 88, 17, t, 3) + G(R(-3, 0, 6, 50, '#8A5C38', 2, 2.6) + E(0, 0, 11, 9, '#B4543A', 3), 'translate(136 78) rotate(20)')
    return sang(s, q)
def tan_o():
    d = 'M10 78 C16 34 50 16 80 16 C110 16 144 34 150 78 Q134 68 122 80 Q108 68 94 80 Q80 68 66 80 Q52 68 38 80 Q26 68 10 78 Z'
    s = L('M80 70 V138 Q80 150 92 148 Q100 146 98 136', NET, 9) + L('M80 70 V138 Q80 150 92 148 Q100 146 98 136', '#8E9DB4', 4) + P(d, '#DCE4EE') + cat(d, P('M100 10 Q124 40 122 86 H160 V10 Z', '#AAB8CC', 0)) + P(d, 'none') + L('M80 16 Q62 40 66 80 M80 16 Q98 40 94 80 M80 16 Q36 40 38 80 M80 16 Q124 40 122 80', NET, 2.6) + L('M80 16 V6', NET, 6)
    return nho(hao(G(s, 'rotate(14 80 80)'), ('#C4D4EE', 8, 6, .8), TR) + loi(((22, 104, 10, 132, 3), (132, 108, 142, 136, 3)), 8, '#8FB8FF', '#3E6FC4'), .9)
def bao(c, t, p, q): return ve(K.giap, c, t, p, q)
def sat_giap():
    return nho(suong('sg', ((30, 100, 26, 34), (130, 96, 26, 36), (80, 146, 50, 16)), '#3A3744', .5, 10) + giap_('#4A4954', '#2C2B33', '#6A6878', '#7E7A90'), 1)
def chu(c, t, p, q, them='', bong=True):
    s = K.chu(Mau(c, t, p)); s = s if bong else s.replace(L('M30 138 h50 M96 144 h40', p, 5), ''); return sang(s + them, q, .9, 9)
def quy_xa():
    s = P('M22 104 C22 60 50 36 82 36 C114 36 136 62 138 104 Z', '#6FA07A') + P('M58 58 L82 46 L106 58 V82 L82 94 L58 82 Z', '#9CC79C', 3) + L('M58 58 L38 66 M106 58 L126 68 M58 82 L40 104 M106 82 L124 104 M82 94 V104', NET, 3) + P('M136 92 Q156 74 158 92 Q158 108 138 112 Z', '#8FB88C', 3) + C(150, 91, 2.2, NET, 0) + R(16, 102, 126, 12, '#C9A24E', 5) + ''.join(C(x, 126, 15, '#8A5C38') + C(x, 126, 5, '#C9A24E', 2.6) for x in (44, 114))
    return sang(s, '#A6E0B4', .9)
def ban_ve():
    s = R(26, 34, 108, 92, '#F3E6C6', 2) + ''.join(R(x+4, y, 10, 14, '#8A5C38', 3) for x in (12, 130) for y in (11, 135)) + R(12, 22, 18, 116, '#5C7FA8', 8) + R(130, 22, 18, 116, '#5C7FA8', 8) + G(K.chu(Mau('none', 'none', 'none')), 'translate(40 42) scale(.5)')
    return sang(s, '#E8D8A8')
def ma_thuyen():
    s = P('M4 78 L30 92 H128 L156 62 Q154 116 118 134 H46 Q14 122 4 78 Z', '#4A4653') + P('M14 104 H146 Q136 126 118 134 H46 Q24 126 14 104 Z', '#2C2A33', 0) + P('M4 78 L30 92 H128 L156 62 Q154 116 118 134 H46 Q14 122 4 78 Z', 'none') + P('M44 92 V54 L60 40 L76 54 V92 Z M84 92 V42 L102 24 L120 42 V92 Z', '#5F5A6C') + ''.join(R(x, 106, 14, 18, '#C0394A', 2, 2.6) for x in (44, 72, 100)) + R(54, 62, 12, 14, '#C0394A', 2, 2.4) + R(96, 54, 12, 16, '#C0394A', 2, 2.4)
    return sang(s, '#7E7690', .92)
def phi_xa():
    lang = lambda x, y: G(P('M0 16 L6 4 L10 10 Q20 8 28 12 L34 8 L34 24 L30 34 H26 L25 26 H12 L11 34 H7 L6 22 Z', '#7C8794', 2.4) + P('M14 12 Q10 -4 22 -10 Q26 2 24 12 Z', '#B9C6D2', 2.2) + C(5, 12, 1.4, '#F0D060', 0), f'translate({x} {y})')
    s = L('M52 92 L30 78 M52 104 L36 116', NET, 3.4) + P('M52 92 H136 Q152 92 150 74 L156 96 Q154 116 134 118 H66 Q52 116 52 92 Z', '#4FA8A0') + P('M58 106 H152 Q146 118 134 118 H66 Q58 116 58 106 Z', '#2F7A74', 0) + P('M64 52 Q100 36 142 50 L136 62 H70 Z', '#7CCCC2') + L('M74 62 V92 M132 62 V92', NET, 5) + phu(((0, 80, 104, 1.2), (2, 102, 104, 1.2), (3, 124, 104, 1.2)), '#D6FFF4', 2.2)
    return sang(s + lang(2, 58) + lang(6, 96), '#8FE6DA', .94)
def tieu_thuyen(c, t, q, k=.9):
    d = 'M4 74 Q34 98 80 98 Q126 98 156 74 Q146 126 80 128 Q14 126 4 74 Z'
    return sang(P(d, c) + cat(d, P('M0 110 H160 V140 H0 Z', t, 0)) + P(d, 'none') + E(80, 92, 48, 9, t, 3) + L('M22 142 h46 M90 146 h42', q, 4.6), q, k, 9)
def la_ban(c, t, p, q, kim='#D2503A'):
    s = C(80, 80, 70, c) + C(80, 80, 52, 'none', 3) + C(80, 80, 33, p, 3) + ''.join(G(phu(((i % 4, 80, 20, 1),), t, 2.4), f'rotate({i*45} 80 80)') for i in range(8)) + ''.join(G(L('M80 36 V45', NET, 3), f'rotate({i*30} 80 80)') for i in range(12))
    return sang(s + G(P('M80 52 L87 80 H73 Z', kim, 2.6) + P('M80 108 L87 80 H73 Z', '#F4F1E8', 2.6), 'rotate(28 80 80)') + C(80, 80, 4, NET, 0), q)
def tu_tuong():
    co = lambda x, y, c: R(x, y, 5, 52, '#8A5C38', 2, 2.4) + P(f'M{x+5} {y+2} L{x+32} {y+12} L{x+5} {y+26} Z', c, 3)
    s = K.bat_giac(74, 118, .5, '#8D93A3') + K.bat_giac(74, 108, .5, '#C9CED8') + E(80, 108, 30, 14, '#F4F1E8', 3)
    return sang(co(62, 30, '#4F9BE8') + co(112, 46, '#F4F1E8') + s + co(20, 56, '#D2404A') + co(84, 66, '#4B4E5C'), '#C4CFDE', .92)
def truyen_tong():
    s = K.bat_giac(76, 104, .55, '#7E8AA4') + K.bat_giac(76, 92, .55, '#C2CCE0'); q = suong('ttt', ((80, 50, 34, 48),), '#8FD0FF', .8, 9)
    vong_ = E(80, 92, 48, 26, '#DDEBFA', 3) + E(80, 92, 30, 16, 'none', 2.6, '#4F86D0') + ''.join(phu(((i % 4, round(80 + 40*math.cos(i*.785), 1), round(92 + 21*math.sin(i*.785), 1), .8),), '#3E6FB8', 2) for i in range(8))
    return nho(hao(s + vong_, ('#9BC8F8', 7, 6, .8), TR) + q + ''.join(L(f'M{x} {y} V{y-34}', '#FFFFFF', 3) for x, y in ((62, 78), (80, 70), (98, 78))), .94)

_k, _c, _n, _b, _v, _x, _t = ('01 Phi kiếm', K.kiem), ('12 Châu', K.chau), ('22 Bình', K.binh), ('24 Sơn', K.son), ('28 Võng', K.vong), ('32 Chu / xa', K.chu), ('33 Trận bàn', K.tran)
KT = 'không tả hình. SL: '
DS = [('i00493', *_k, 'Huyết Tinh Ma Ha Kiếm', 'cự kiếm đỏ do cột máu ngưng tụ (DB ch.1316)', ma_ha),
 ('i00372', *_k, 'Lam Ti Kiếm', 'cự kiếm lam (DB ch.313), bắn vô số tia sáng lam (ch.313)', lam_ti),
 ('i00347', *_k, 'Liệt Dương Kiếm', KT + 'vàng cam theo tên', lambda: ve(K.kiem, '#F8B04A', '#D27A22', '#C0442A', '#FFA23A')),
 ('i00479', *_k, 'Lục Sắc Tiểu Kiếm', 'cây kiếm nhỏ màu lục (DB ch.1246)', lambda: ve(K.kiem, '#5FC878', '#33934C', '#D8F2C8', '#7FE89A', .8)),
 ('i00601', *_k, 'Bảy thanh kiếm nhỏ màu đen', 'bảy kiếm đen tỏa sương mù (ch.1833)', bay_kiem),
 ('i00360', *_k, 'Cự kiếm màu bạc', 'nghi là Ngân Kiếm (ch.198), dùng chung hình', C1.ngan_kiem),
 ('i00348', '02 Đao', K.dao, 'Lãnh Nguyệt Đao', KT + 'bạc lam theo tên', lambda: ve(K.dao, '#DCE9F5', '#9DBAD6', '#5C7FA8', '#A9D0F5')),
 ('i00541', '03 Nhận', K.nhan, 'Tàn nhận', 'là Huyền Thiên tàn nhận, dùng chung hình đã duyệt', A.tan_nhan),
 ('i00461', '04 Thương', K.thuong, 'Kim Thương', 'thương vàng, điện quang bạc (ch.1109)', lambda: nho(hao(K.thuong(Mau('#F6CF52', '#C08F1E', '#E4EAF1')), ('#FFD24A', 8, 6, .8), TR) + loi(((60, 60, 26, 38, 3), (104, 84, 138, 104, 3)), 21, '#A9C4F5', '#5C78B0'), .92)),
 ('i00383', '06 Kích', K.kich, 'Kiền Thiên Qua', 'giáo đồng xanh, có một đôi (DB)', lambda: sang(G(K.kich(Mau('#6FA58E', '#47765F', '#B8C98A')), 'translate(-8 24) scale(.82)') + G(K.kich(Mau('#6FA58E', '#47765F', '#B8C98A')), 'translate(38 8) scale(.82)'), '#9BD8BC')),
 ('i00516', '07 Chùy', K.chuy, 'Quái chùy', 'khảm tám đầu khô lâu, phun lục diễm (ch.1438)', quai_chuy),
 ('i00416', '10 Châm', K.cham, 'Lôi Hỏa Trùy', 'hồng bạch quang mang (ch.677)', loi_trui),
 ('i00361', '10 Châm', K.cham, 'Vô Ưu Châm', 'bộ ngân châm (DB)', ngan_cham),
 ('i00508', '11 Kéo', K.cung, 'Lôi Giao Tiễn', 'tiễn đao xanh thẫm, hoa văn bạc (DB ch.1374); tiễn đao là cây kéo', giao_tien),
 ('i00504', *_c, 'Dẫn Lôi Châu', 'hạt châu trong suốt, nổ tiếng sấm (ch.1364)', dan_loi),
 ('i00500', *_c, 'Hỏa Long Châu', 'châu có ánh sáng đỏ, hóa cự mãng đỏ đậm (DB ch.1348)', lambda: chau('#E8472F', '#A9271A', '#FF7A3A', '', 13)),
 ('i00489', *_c, 'Lôi Văn Châu', 'ba viên ánh vàng rực rỡ (ch.1282)', loi_van),
 ('i00492', *_c, 'Ngân Châu', 'viên ngân châu (ch.913)', lambda: chau('#E3E8EF', '#A9B4C2', '#B9CBE6', '', 8, 38)),
 ('i00424', *_c, 'Phá Cấm Châu', KT + 'màu vàng nhạt, một vòng nứt', lambda: chau('#F2DFA0', '#C4A558', '#F7E08A', L('M52 62 L74 78 L66 96 L92 104 M74 78 L98 60', '#7A5C1C', 3))),
 ('i00642', *_c, 'Sơn Hải Châu', 'tinh châu lam nhạt (ch.2293), chứa núi và biển (DB), ánh năm màu (DB ch.2234)', son_hai),
 ('i00341', '34 Đan dược', KM.dan, 'Hoàng Lật Hoàn', 'thức ăn cho chim, viên đựng hũ nhỏ (ch.119); không phải nhẫn', hoang_lat),
 ('i00355', '13 Hoàn', K.hoan, 'Tinh Cương Hoàn', 'vòng thép luyện bóng nhoáng (DB ch.166)', tinh_cuong),
 ('i00407', '16 Kính', K.kinh, 'Bát Môn Kim Quang Kính', 'cổ kính vàng (ch.560), tám mặt (DB)', bat_mon),
 ('i00515', '18 Chuyên', K.chuyen, 'Thối Tinh Chuyên', 'khối chữ nhật như thủy tinh, giữa có đoàn chất lỏng (DB ch.1442)', thoi_tinh),
 ('i00573', '19 Đỉnh', K.dinh, 'Hư Linh Đỉnh', KT + 'màu ngọc lam', lambda: ve(K.dinh, '#7FC4CC', '#4A8E9A', '#E4F6F2', '#9BE4EC', .88)),
 ('i00350', '19 Đỉnh', K.dinh, 'Ngân Ti Đỉnh', 'đỉnh lô màu bạc (DB ch.155)', lambda: ve(K.dinh, '#DCE2EA', '#A5B0C0', '#F4F7FB', '#C4D0E2', .88)),
 ('i00367', '20 Chung', K.chung, 'Già Thiên Chung', 'chuông đồng tinh màu vàng (ch.265, DB ch.304)', lambda: ve(K.chung, '#EBC04A', '#B58A22', '#F7E3A0', '#FFD45A', .88)),
 ('i00376', '20 Chung', K.chung, 'Kinh Long Chung', KT + 'đồng xanh cổ', lambda: ve(K.chung, '#7F9F88', '#56745F', '#C9B77A', '#B4D0BA', .88)),
 ('i00484', '20 Chung', K.chung, 'Thiên Hồn Linh', 'chuông nhỏ quấn hắc khí, chạm chú ngữ (DB ch.1258)', lambda: nho(suong('thl', ((36, 70, 26, 34), (126, 60, 24, 34), (80, 130, 52, 16)), '#3A3744', .5, 10) + hao(K.chung(Mau('#8C8468', '#5E5844', '#A8323A')) + phu(((0, 62, 78, 1.4), (2, 82, 80, 1.4), (3, 102, 78, 1.4)), '#F0E2B0', 2.4), TR), .84)),
 ('i00595', '21 Tráo', K.bat, 'Tinh tráo', 'lồng chắn trong suốt như thủy tinh (DB ch.1824)', tinh_trao),
 ('i00571', *_n, 'Huyết Hồn Bình', 'một đôi (DB). SL: màu huyết hồng', huyet_hon),
 ('i00294', *_n, 'Kim Hồ Lô', 'hồ lô vàng cỡ ngón cái (DB ch.1762)', lambda: ve(K.binh, '#F4C840', '#C08F1E', '#B4543A', '#FFD24A')),
 ('i00470', *_n, 'Lục Sắc Ngọc Bình', 'bình ngọc màu lục (ch.1160)', lambda: binh('#5FBF82', '#358A56', '#CDEBC8', '#8FE8AE')),
 ('i00389', '03 Nhận', K.nhan, 'Phi đao của Hồ Nguyệt', 'hai phi đao (DB). SL: màu bạc', ho_nguyet),
 ('i00650', *_n, 'Bình nhỏ phỏng chế', 'bình nhỏ màu xanh, phỏng Chưởng Thiên Bình (DB ch.2363)', lambda: ve(lambda m: P(KM.THAN_BINH, m.c) + cat(KM.THAN_BINH, P('M98 30 C104 76 120 110 74 154 H130 V30 Z', m.t, 0)) + P(KM.THAN_BINH, 'none') + R(64, 13, 32, 10, m.p, 4.5), '#6FBF9A', '#43896A', '#A6DCC0', '#9BE8C4')),
 ('i03896', *_n, 'Hồ lô vàng (Tẩy Linh Trì)', 'hồ lô vàng óng, ngồi lên bay được (ch.2178)', lambda: sang(K.binh(Mau('#F0B93A', '#B5821C', '#F9E6A8')) + L('M20 154 H70 M92 156 H140', '#F5D478', 4.6), '#FFC93A')),
 ('i00602', '23 Tháp', K.thap, 'Thải Quang Tháp', 'bảo tháp bảy màu (DB ch.1857)', thai_quang),
 ('i00549', *_b, 'Bắc Cực Nguyên Sơn', KT + 'trắng bạc theo nguyên quang', lambda: ve(K.son, '#E9EFF6', '#B3C1D4', '#FFFFFF', '#C4D6F0', .88, 11)),
 ('i00628', *_b, 'Hai tòa Cực Sơn', 'hai ngọn núi bị đóng băng (DB). SL: màu', hai_son),
 ('i00390', 'Trụ', K.thuoc, 'Phong Linh Trụ', 'cột đá lớn có phù văn (ch.414)', tru_da),
 ('i00563', 'Bình phong', K.do, 'Bình phong (Thiên Hà Tứ Bảo)', 'thanh quang, cửa đen, ký hiệu vàng bạc (DB ch.1647)', binh_phong),
 ('i00495', '25 Kỳ', K.phien, 'Huyền Thanh Thiên Lôi Kỳ', 'tám lá cờ, ký hiệu tím và hoa văn lôi điện (DB ch.1330)', thien_loi_ky),
 ('i00632', '25 Phiên', K.phien, 'Lạc Tinh Phiên', 'cờ có hình tinh tú (ch.2216). SL: nền xanh đêm', lac_tinh),
 ('i00651', 'Vảy', K.thuan, 'Lân phiến màu bạc', 'vảy bạc lập lòe (ch.2184)', lan_phien),
 ('i00433', *_v, 'Hạo Dương Sa', 'tấm sa hóa quang mạc hồng (DB)', hao_duong),
 ('i00499', *_v, 'Khốn Ma Võng', 'lưới lam, mắt lưới lóe ngân quang (DB ch.1347)', lambda: luoi('#A9D0F5', '#3E7FD0', '#E4EAF1', '#6FB2FF', 'KM')),
 ('i00605', *_v, 'Ngân Tiêu Lôi Võng', 'chặn thiên lôi (DB). SL: lưới bạc, sét', lambda: nho(luoi('#EDF1F6', '#8E9DB4', '#C9D6EE', '#C4D4EE', 'NT') + set4(9, '#8FB8FF', '#3E6FC4'), 1)),
 ('i00610', *_v, 'Nhiếp Linh Thiên Võng', 'lưới bạc (DB)', lambda: luoi('#D3DBE6', '#6F7F98', '#F0C24B', '#B9CBE6', 'NL')),
 ('i00639', 'Khối đá', KM.khoi, 'Tu La Tâm', 'hòn đá đỏ au thô kệch, nhiều lỗ (ch.2260)', tu_la_tam),
 ('i00583', 'La', K.chung, 'Tề Thiên La', 'chiếc la (cồng) màu đen (DB ch.1750)', lambda: cong('#4A4954', '#6E6A7C', '#8C88A0')),
 ('i00532', 'Dù', K.phienquat, 'Ích Lôi Tán', 'cây dù nhỏ màu bạc nhạt (ch.1550), không phải thuốc bột', tan_o),
 ('i00644', '29 Đăng', K.dang, 'Nguyên Hồn Đăng', KT + 'sen tím, lửa trắng xanh', lambda: ve(K.dang, '#B9A3DC', '#7A5DAE', '#CFE6F5', '#CDB8F4')),
 ('i00352', '30 Thuẫn', K.thuan, 'Huyền Thiết Phi Thiên Thuẫn', 'cùng vật với Phi Thiên Thuẫn (ch.166), dùng chung hình', lambda: sang(thuan(Mau('#50535F', '#30323B', '#8D93A3')), '#777C92')),
 ('i00540', '30 Thuẫn', K.thuan, 'Thủy Tinh Tiểu Thuẫn', 'thuẫn pha lê nhỏ (ch.1574)', lambda: sang(thuan(Mau('#EDF7FB', '#CBE3EE', '#BFE0F0')), '#A9DCF2', .84)),
 ('i00430', '31 Áo bào', K.giap, 'Thanh Tàm Bào', 'dệt từ tơ tằm cổ (DB ch.786). SL: màu xanh theo tên', lambda: bao('#7FBFA6', '#4F8E76', '#E4DDB8', '#A6E0C8')),
 ('i00510', '31 Giáp', K.giap, 'Sát Giáp', 'giáp sắt đen, hắc khí quay cuồng (DB ch.1393)', sat_giap),
 ('i00450', *_x, 'Linh Quy Phi Xa', KT + 'xe lưng rùa theo tên', quy_xa),
 ('i00643', *_x, 'Mặc Linh Thánh Chu', 'là Mặc Linh Thánh Thuyền, dùng chung hình đã duyệt', A.mac_linh),
 ('i00580', '27 Đồ', K.do, 'Bản vẽ Kình Thiên chiến thuyền', 'bản vẽ (ch.1737). SL: quyển trục', ban_ve),
 ('i00600', *_x, 'Chiến thuyền Ma tộc', 'thuyền rất dài, có mấy cánh cửa lớn (DB ch.1842). SL: đen đỏ', ma_thuyen),
 ('i00322', *_x, 'Phi xa màu xanh', 'phủ phù văn, hai cự lang khôi lỗi có cánh kéo (DB ch.1687)', phi_xa),
 ('i00631', *_x, 'Thuyền ngọc xanh', 'thuyền ngọc bích xanh biếc (DB ch.2102)', lambda: tieu_thuyen('#6FCFA6', '#3F9C78', '#9BECC8')),
 ('i00635', *_t, 'Phượng Linh Bàn', KT + 'đỏ cam theo tên', lambda: ban(Mau('#F0A07A', '#B8603E', '#FFF0D8'), C(80, 80, 30, '#FFF0D8', 3) + P('M80 54 C98 62 100 84 80 106 C60 84 62 62 80 54 Z', '#E0503E', 2.6), '#FFB08A')),
 ('i00526', *_t, 'Thiên Huyền La Bàn', KT + 'la bàn tím đen, kim chỉ', lambda: la_ban('#4F4A72', '#C9BDF0', '#EDE8FA', '#A394E0')),
 ('i00374', *_t, 'Tứ Tượng Trận', 'trận pháp, vẽ thành trận bàn bốn cờ. SL: bốn màu', tu_tuong),
 ('i00531', *_t, 'Siêu cấp truyền tống trận', KT + 'đài trận bát giác', truyen_tong),
 ('i00629', *_t, 'Trận bàn xanh biếc', 'trận bàn nằm gọn trong lòng bàn tay (DB ch.2093)', lambda: ban(Mau('#6FCFA6', '#3F9C78', '#E4FBEF'), C(80, 80, 30, '#E4FBEF', 3) + phu(((2, 80, 80, 3),), '#2C7E5C', 3), '#9BECC8'))]
bang = lambda ten, ds: C2.bang(ten, [v[1:] for v in ds])
if __name__ == '__main__': bang('hang-d1', DS)
