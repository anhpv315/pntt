"""Hạng C, lô 3: 52 món dịch, cỏ cây, lửa lôi, giản sách, phù, đan trên khung 34-49. Nguồn từng món ghi ở cột mô tả của DS (quy ước như hang_c2). Chạy: python3 hang_c3.py -> hang-c3.png"""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_a2 import la_phu
from hang_b1 import vien, loi
from hang_b2 import suong
from hang_b4 import dan, suong_net
from hang_b5 import lua2
from hang_c2 import sang, bang, TR
from khung_moi import cat, tron, la, canh, day

def dich(c, t, giot, q): return sang(KM.dich(Mau(c, t, giot)), q)
def lo(c, t, nut, giot, q, them=''):   # lọ nhỏ có nút, một giọt bên cạnh
    d = 'M58 40 H86 V52 C88 64 110 74 110 102 C110 132 98 146 72 146 C46 146 34 132 34 102 C34 74 56 64 58 52 Z'
    s = P(d, c) + cat(d, P('M90 50 C108 96 98 126 58 148 H120 V50 Z', t, 0)) + P(d, 'none') + R(53, 30, 38, 12, t, 5) + P('M60 30 Q58 14 72 13 Q86 14 84 30 Z', nut)
    return sang(s + them + (KM.giot_dich(Mau(p=giot), 130, 122, .62) if giot else ''), q, .92)
def tuyen():
    da = P('M6 118 Q14 92 38 96 Q52 82 74 90 Q98 80 114 94 Q144 90 154 118 Q146 148 80 150 Q14 148 6 118 Z', '#A8A294') + E(80, 118, 54, 20, '#D8ECF4', 3) + L('M50 116 Q62 110 74 116 M84 124 Q96 118 108 124', '#FFFFFF', 3.4)
    suoi = P('M66 112 C70 92 70 78 64 66 Q80 54 96 66 C90 78 90 92 94 112 Q80 120 66 112 Z', '#EDF8FC', 3)
    return nho(suong('tnt', ((80, 44, 34, 24), (46, 66, 24, 18), (114, 64, 24, 18)), '#D3E4EC', .95, 8) + hao(da + suoi, ('#CFE6F0', 7, 6, .8), TR), .94)
def tu_huyet():
    g = lambda x, y, c, q, i: hao(KM.giot_dich(Mau(p=c), x, y, .7), (q, 6, 5, .8), TR)
    nm = ''.join(suong(f'cl{i}', ((x, y, 14, 13),), c, 1, 4) for i, (x, y, c) in enumerate(((110, 122, '#F2C53D'), (128, 118, '#4F9BE8'), (120, 104, '#5DC46F'), (112, 142, '#F0644C'), (130, 140, '#A56BEA'))))
    dg = f'M120 {126-46*.7:.1f} C{120+8*.7:.1f} {126-26*.7:.1f} {120+28*.7:.1f} {126-6*.7:.1f} {120+28*.7:.1f} {126+14*.7:.1f} A{28*.7:.1f} {28*.7:.1f} 0 0 1 {120-28*.7:.1f} {126+14*.7:.1f} C{120-28*.7:.1f} {126-6*.7:.1f} {120-8*.7:.1f} {126-26*.7:.1f} 120 {126-46*.7:.1f} Z'
    return nho(g(40, 50, '#EE6A3C', '#FFA06A', 0) + g(120, 50, '#3FA98C', '#7FE0C0', 1) + g(40, 126, '#F2C23E', '#FFD75A', 2) + hao(P(dg, '#F6EFD8') + cat(dg, nm) + P(dg, 'none'), ('#D8C4F0', 6, 5, .8), TR), .92)
def giot(c, q, them=''): return sang(KM.giot_dich(Mau(p=c), 80, 92, 1.5) + them, q, .9, 10)
def huyen_bang():
    bang_ = P('M12 150 L24 112 L52 100 L80 112 L112 98 L140 114 L150 150 Z', '#BFE2F4') + P('M80 112 L112 98 L140 114 L150 150 H96 Z', '#8CC0DE', 2.8) + L('M24 112 L48 126 L80 112 M48 126 L42 150', NET, 2.6)
    hoa_ = ''.join(G(P('M0 0 C-14 -8 -14 -28 0 -36 C14 -28 14 -8 0 0 Z', '#EAF4FA', 3), f'translate(76 56) rotate({a})') for a in range(0, 360, 60)) + C(76, 56, 9, '#F5E6A0', 3)
    return nho(suong('hbh', ((76, 58, 56, 48),), '#BFE4F7', .7, 10) + hao(L('M76 60 Q80 88 74 110', NET, 7) + L('M76 60 Q80 88 74 110', '#6FA88C', 3) + bang_ + hoa_, TR), .92)
def chuong_hoa():
    th = 'M40 152 C48 110 56 60 96 26 C112 16 132 22 138 36'
    ch = lambda x, y, k: G(L('M0 -16 V0', NET, 4) + P('M-15 26 C-12 20 -14 4 -8 -1 Q0 -7 8 -1 C14 4 12 20 15 26 Q8 22 5 29 Q0 23 -5 29 Q-8 22 -15 26 Z', '#F6C833', 3.2/k) + P('M4 -3 C10 0 9 18 11 25 Q15 24 15 26 C12 20 14 4 8 -1 Z', '#C8930F', 0) + C(0, 29, 3, '#B07A12', 2/k), f'translate({x} {y}) scale({k})')
    return sang(day(th, '#5FA553', 3.4) + la(44, 138, -58, 50, 11, '#5FA553') + la(48, 126, 66, 54, 12, '#7CBF62') + ch(66, 84, 1) + ch(88, 58, 1.05) + ch(114, 40, 1.05) + ch(138, 54, .9), '#FFD75A', .92)
def tu_hau():
    # cánh hoa uốn quăn cùng một hướng như khỉ treo mình
    qu = lambda x, y, k, g: G(L('M0 0 C4 16 -2 30 -14 34 C-28 38 -32 22 -22 18 C-14 16 -12 24 -18 26', NET, 13/k) + L('M0 0 C4 16 -2 30 -14 34 C-28 38 -32 22 -22 18 C-14 16 -12 24 -18 26', '#A34FD0', 7/k) + C(0, 0, 7, '#D9A6F2', 3/k), f'translate({x} {y}) rotate({g}) scale({k})')
    return sang(day('M96 154 C92 110 100 66 78 24', '#5FA553', 3.4) + la(94, 142, -62, 54, 13, '#5FA553') + la(96, 130, 60, 48, 12, '#7CBF62') + day('M96 84 Q118 72 128 58', '#5FA553', 3) + day('M92 64 Q70 60 52 62', '#5FA553', 3) + qu(78, 24, 1.05, 0) + qu(128, 56, 1.05, 0) + qu(50, 62, 1.05, 0), '#C78AF0', .92)
def huyet_moc():
    d = 'M68 12 L82 6 L94 14 L90 44 L96 62 L92 96 L98 120 L90 152 L76 156 L64 148 L68 118 L62 92 L68 66 L62 42 Z'
    s = P(d, '#5E2530') + cat(d, P('M84 0 L80 60 L86 110 L78 160 H110 V0 Z', '#3C151E', 0) + L('M72 24 L70 52 M74 74 L70 104 M76 122 L73 142', '#92404C', 3)) + P(d, 'none') + P('M94 60 L114 46 L118 54 L95 76 Z', '#5E2530', 3) + P('M64 92 L46 84 L44 92 L66 108 Z', '#5E2530', 3)
    return nho(suong('hmc', ((62, 60, 34, 42), (102, 108, 34, 40)), '#D2505A', .5, 11) + hao(G(s, 'rotate(24 80 80)'), TR), .92)
def nut_qua():
    n = L('M50 62 L62 78 L54 94 L66 112 M62 78 L78 84 M104 58 L94 74 L106 90 L98 110 L108 124 M94 74 L82 70 M78 100 L88 116 L82 134 M36 88 L46 100 L40 114 M120 80 L128 92', '#77717F', 2.6)
    return sang(KM.qua(Mau('#3A3842', '#232128', '#46604C')) + n, '#6C6880')
def huyen_thu(): return sang(KM.cay(Mau('#4FBF8B', '#2E8F63', '#7FD9B4')), '#7FE8BC', .92, 9)
def nhan_thu():
    re_ = ''.join(L(d, NET, 8) + L(d, '#4C9C7C', 3.6) for d in ('M60 122 C44 126 34 134 12 134', 'M66 126 C56 138 44 146 28 154', 'M80 126 C78 138 84 146 78 158', 'M94 126 C104 138 116 146 132 154', 'M100 122 C116 126 126 134 148 134'))
    d = 'M52 126 C60 96 56 68 62 38 L72 12 L84 6 L96 20 C102 54 100 92 108 126 Q80 136 52 126 Z'
    return sang(re_ + P(d, '#84C7A8') + cat(d, P('M88 0 C92 50 88 100 92 136 H120 V0 Z', '#5FA889', 0)) + P(d, 'none') + L('M68 46 Q80 52 92 44 M64 74 Q74 80 86 76 M62 102 Q78 110 98 100', '#4C9C7C', 3), '#F2D25A', .92, 13)
def than_loi():
    ds = [(80, 80)] + [(80 + 50*math.cos(math.radians(a)), 80 + 50*math.sin(math.radians(a))) for a in range(-90, 270, 60)]
    s = ''.join(hao(vien(round(x, 1), round(y, 1), 18, '#F7CB3C', '#C8930F'), ('#FFD23A', 6, 5, .8)) for x, y in ds)
    return nho(s + ''.join(loi(((x-10, y+6, x+11, y-7, 2.6),), 40+i, '#FFF0A8', '#8F6414') for i, (x, y) in enumerate(ds)), .94)
def hoa_loi():
    v = lambda x, y, r: vien(x, y, r, '#4FB862', '#2C8440') + suong(f'hl{x}', ((x, y, r*.45, r*.45),), '#D8FFB8', .9, 4) + C(x, y, r, 'none', 3.2)
    return sang(v(56, 58, 28) + v(112, 72, 24) + v(74, 114, 28), '#7FE86A', .92, 10)
def van_thu():
    v = phu(tuple((i % 4, x, 34 + j*15, 1) for j in range(7) for i, x in ((j, 50), (j+1, 65), (j+2, 80), (j+3, 95), (j, 110))), '#A8222A', 2.2)
    d = 'M34 14 Q58 22 80 14 T126 14 V142 Q104 150 80 142 T34 142 Z'
    return sang(G(P(d, '#F6E7CE') + v, 'rotate(-5 80 80)'), '#E8707A', .92)
def xuong():
    d = 'M44 28 C28 26 24 46 40 52 L62 74 L98 110 C104 116 108 120 108 126 C112 142 134 138 130 122 C146 118 142 98 126 98 C118 98 112 92 106 86 L68 48 C62 42 62 38 60 30 C56 16 40 18 44 28 Z'
    return sang(P(d, '#FBFAF4') + cat(d, P('M66 86 L108 128 L112 144 H150 V100 L120 104 Z M30 50 L62 80 L56 90 L20 60 Z', '#DAD8CE', 0)) + P(d, 'none') + phu(((0, 66, 62, 1.1), (2, 79, 75, 1.1), (3, 92, 88, 1.1)), '#5B5470', 2.4), '#9A92B8')
CHU_GIAN = ('M-9 -8 H9 M-6 -1 H6 M-9 6 H9 M0 -8 V11', 'M-8 -10 V9 M-8 -4 H8 V9 M0 -12 V3 M-3 9 H4', 'M0 -12 L-9 -2 M0 -12 L9 -2 M-6 1 H6 M0 -5 V10 M-8 10 H8', 'M-8 -9 H8 L-7 9 M-2 0 L9 10', 'M-9 -9 H9 V9 H-9 Z M-9 0 H9', 'M-7 -11 V10 M7 -11 V10 M-7 -4 H7 M-7 4 H7', 'M-9 -5 H9 M-3 -11 L-8 10 M3 -5 V7 Q4 11 9 8', 'M0 -12 V-6 M-9 -6 H9 M-6 0 L6 10 M6 0 L-6 10')
def gian(c, t, x, q, kieu=0):   # khung 48, mỗi ngọc giản một bộ chữ giả và cách xếp khác nhau (user vòng 15)
    bo_ = (((66, 65, .8), (94, 65, .8), (66, 90, .8), (94, 90, .8), (80, 113, .7)), tuple((a, b, .55) for b in (59, 76, 93) for a in (62, 80, 98)) + ((80, 111, .55),), ((80, 62, 1), (80, 88, 1), (80, 112, .8)))[kieu % 3]
    ch = ''.join(G(L(CHU_GIAN[(i*(1 + kieu % 2*2) + kieu*3) % 8], NET, 2.7/k), f'translate({a} {b}) scale({k})') for i, (a, b, k) in enumerate(bo_))
    m = Mau(c, t, x); return sang(quay(KM.the(m, L('M47 47 H113 V111 L80 133 L47 111 Z', m.p, 3) + ch), 14), q)
def sach(c, t, x, q): return sang(KM.sach(Mau(c, t, x)), q)
def loi_bai():
    d = 'M50 18 Q80 6 110 18 V132 Q80 146 50 132 Z'
    s = P(d, '#E6F1F7') + cat(d, P('M98 0 H120 V160 H98 Z', '#B9D2E0', 0)) + P(d, 'none') + phu(tuple((i % 4, x, 40 + j*21, 1.25) for j in range(5) for i, x in ((j, 68), (j+2, 90))), '#C08A1A', 2.6)
    return nho(hao(s, ('#8FC0FF', 9, 6, .8), TR) + loi(((44, 40, 16, 20, 3), (116, 52, 146, 30, 3), (44, 104, 14, 126, 3), (116, 110, 146, 136, 3)), 17, '#8FB8FF', '#3E6FC4'), .92)
def luc_dinh():
    ma = ('#F2C53D', '#5DC46F', '#4F9BE8', '#A56BEA', '#F0644C', '#5CCFD0')
    v = ''.join(f'<ellipse cx="80" cy="80" rx="{40+i*7}" ry="{52+i*5}" fill="none" stroke="{c}" stroke-width="3.6" opacity=".85"/>' for i, c in enumerate(ma))
    d = 'M58 38 H102 V122 H58 Z'
    return nho(hao(v, ('#FFFFFF', 3, 3, 1)) + hao(f'<g opacity=".92">{P(d, "#F2FAFB")}</g>' + phu(tuple((i % 4, 80, 52 + i*19, 1.5) for i in range(4)), '#6E86B8', 2.6), TR), .96)
def bot(c, t, q, giay='#FBF6E8'):
    g, b = 'M80 60 L146 92 L80 140 L14 92 Z', 'M44 94 C54 88 62 66 80 58 C98 66 106 88 116 94 C108 108 52 108 44 94 Z'
    return sang(P(g, giay) + cat(g, P('M80 140 L146 92 L112 76 L84 112 Z', '#E3DAC2', 0)) + P(g, 'none') + P(b, c) + cat(b, P('M84 50 C100 70 104 90 82 110 H124 V60 Z', t, 0)) + P(b, 'none') + ''.join(C(x, y, 2.6, t, 1.8) for x, y in ((36, 98), (56, 114), (104, 113), (122, 97), (80, 120))), q)
def hu_linh():
    v = lambda x, y: ''.join(P(KM.xoay(x + a, y + b, r, g, 1, 1.2), 'none', 2.6, '#9A6A08') for a, b, r, g in ((-16, -12, 13, 200), (14, -16, 11, 20), (-10, 18, 11, 100), (17, 13, 13, 300)))
    return sang(vien(80, 80, 46, '#F8CD3C', '#D09A18') + v(80, 80), '#FFC21F', .9, 13)
def that_thai():
    ma = ('#F0644C', '#F59A3E', '#F6D548', '#5DC46F', '#5CC7E0', '#4F7FE8', '#A56BEA')
    s = cat(tron(80, 80, 48), ''.join(suong(f'tt{i}', ((80 + 32*math.cos(i*.898), 80 + 32*math.sin(i*.898), 22, 22),), c, 1, 5) for i, c in enumerate(ma)))
    return sang(C(80, 80, 48, '#FFF6DC') + s + C(80, 80, 48, 'none'), '#F0D8F4', .9, 11)
def oanh_huong():
    v = lambda x, y, r: vien(x, y, r, '#E23A30', '#A51F1C')
    d = 'M38 40 H62 V54 C64 64 84 74 84 100 C84 130 72 142 50 142 C28 142 16 130 16 100 C16 74 36 64 38 54 Z'
    return sang(P(d, '#4FBF92') + cat(d, P('M66 50 C84 96 76 124 38 144 H96 V50 Z', '#2F8F69', 0)) + P(d, 'none') + R(33, 30, 34, 12, '#2F8F69', 5) + v(104, 124, 17) + v(136, 128, 14) + v(120, 98, 14), '#FF9A8A', .94)

_t, _h, _q, _y, _d, _l, _p, _g, _v = ('35 Linh thảo', KM.co), ('36 Linh hoa', KM.hoa), ('37 Linh quả', KM.qua), ('38 Linh thụ', KM.cay), ('43 Linh dịch', KM.dich), ('45 Linh hỏa', KM.lua), ('44 Phù lục', KM.phu), ('48 Ngọc giản', KM.ngoc_gian), ('34 Đan dược', KM.dan)
KT = 'không tả hình. SL: '
DS = [(*_d, 'Chân Thiềm Linh Huyết', KT + 'máu đỏ sẫm', lambda: dich('#E9E2EC', '#B9AEC4', '#B3202C', '#F07A80')),
 (*_d, 'Linh Nhãn Chi Tuyền', 'suối nhỏ, linh khí trắng bốc lên (DB ch.637, ch.1084)', tuyen),
 (*_d, 'Hồi Dương Thủy', KT + 'nước màu nắng ấm', lambda: dich('#F6EBD8', '#D2BB94', '#F2A93A', '#FFC870')),
 (*_d, 'Lưu Ly Thiên Hỏa Dịch', 'bình nhỏ trắng ngà (ch.1543). SL: hỏa dịch cam đỏ', lambda: lo('#FBF5E4', '#E0D3B4', '#E8A33A', '#F2622E', '#FF9A5A')),
 (*_d, 'Thuần Dịch', 'đựng bình nhỏ (ch.616). SL: màu lục nhạt', lambda: lo('#E4EFE6', '#B4CDBA', '#8FB89A', '#A8E0B4', '#BDEBC6')),
 (*_d, 'Tinh Nguyệt Dịch', 'đựng lọ (ch.1682). SL: màu bạc lam', lambda: lo('#33406E', '#222B50', '#C9D6EE', '#C6D8F6', '#9DB8F0', ''.join(C(x, y, 2, '#F4F1C8', 0) for x, y in ((52, 96), (66, 84), (78, 112), (58, 122), (88, 94))))),
 (*_d, 'Chân Thiềm Linh Dịch', 'bình nhỏ trắng sữa (ch.1460). SL: dịch màu ngọc', lambda: lo('#FCFAF2', '#DCD6C4', '#CFC4A4', '#6FCFC0', '#A8E8DC')),
 (*_d, 'Chân Linh Chi Huyết', 'bốn loại: Thái Phượng, Đại Bàng xanh, Kim Long, Ngũ Sắc Khổng Tước (ch.1487)', tu_huyet),
 (*_d, 'Thiên Phượng Chân Huyết', 'một giọt (ch.1728). SL: đỏ vàng', lambda: giot('#E8452E', '#FFB63A')),
 (*_t, 'Bạn Yêu Thảo', 'cỏ đen cao một tấc (ch.527)', lambda: sang(KM.co(Mau('#4A4852', '#2C2A32', '#8A8494')), '#8C87A0')),
 (*_t, 'Luyện Ma Thảo', 'linh thảo màu bạc nhạt (DB ch.2029)', lambda: sang(KM.co(Mau('#E4E9F0', '#AAB6C8', '#C7D3E6')), '#B9CBE6')),
 (*_h, 'Huyền Băng Hoa', 'hoa nhỏ viền trắng nhạt mọc trên huyền băng, hàn vụ quanh hoa (ch.1043)', huyen_bang),
 (*_h, 'Mộc Linh Hoa', 'hoa hình chuông vàng cỡ ngón cái (DB ch.1344)', chuong_hoa),
 (*_h, 'Tử Hầu Hoa', 'cánh uốn quăn một hướng như khỉ treo (DB ch.194), màu tím diễm lệ (ch.195)', tu_hau),
 (*_y, 'Khấp Linh Huyết Mộc', 'đoạn quái mộc hắc hồng, huyết vụ nhàn nhạt (ch.1758)', huyet_moc),
 (*_q, 'Minh Diễm Quả', 'quả đen thô ráp, vô số vết nứt (DB ch.1392)', nut_qua),
 (*_q, 'Thọ Nguyên Quả', KT + 'màu đào', lambda: sang(KM.qua(Mau('#F8B09A', '#E07F6C', '#6FAE5E')), '#FFC4AE')),
 (*_q, 'Quảng Linh Đạo Quả', KT + 'màu ngọc lam, vân đạo', lambda: sang(KM.qua(Mau('#8FD8DC', '#56A9B4', '#7CC28A')) + P(KM.xoay(76, 96, 24, 200, 1, 1.4), 'none', 4, '#F2FFFF'), '#A8F0F0', .9, 12)),
 (*_y, 'Huyền Thiên Hoa Thụ', 'đại thụ xanh biếc, cành trong suốt, tán rậm (ch.2107)', huyen_thu),
 (*_y, 'Linh Nhãn Chi Thụ', 'giống cột đá, hào quang vàng (DB ch.613), rễ xanh biếc (ch.617); thân và rễ cùng màu theo user', nhan_thu),
 (*_l, 'Kim Ô Chân Hỏa', 'hỏa diễm trắng sữa (ch.1753)', lambda: lua2('#FFFDF4', '#F3E6BE', '#F2DFA0')),
 (*_l, 'Thái Dương Tinh Hỏa', 'hóa Ngân Sí Tiểu Mã, bắn ngân hoa (ch.1192). SL: lửa bạc', lambda: lua2('#D9E1EC', '#FFFFFF', '#FFC47A')),
 (*_l, 'Tu La Thánh Hỏa', 'hỏa diễm trắng xám (ch.481)', lambda: lua2('#B4B4B8', '#E9E8E6', '#A09CA8')),
 (*_l, 'Tử La Thiên Hỏa', 'hỏa cầu màu tím (ch.820)', lambda: lua2('#A65BE0', '#5E2A9C', '#C88AFF')),
 ('46 Lôi cầu', KM.loi_cau, 'Kim Cương Diệt Ma Thần Lôi', 'bảy quả cầu điện vàng, chớp điện trên mặt (ch.2176)', than_loi),
 ('46 Lôi cầu', KM.loi_cau, 'Thanh Hỏa Lôi', 'viên đạn màu xanh lục (DB ch.451), có mấy viên', hoa_loi),
 (*_g, 'Ngọc giản trắng', 'ngọc giản trắng tinh (ch.2316)', lambda: gian('#FBFBF7', '#CFD3D2', '#B9C4C6', '#DCE6EA')),
 ('49 Sách', KM.sach, 'Huyết Chú Văn Thư', 'tờ giấy chi chít ký hiệu xếp hàng, khí huyết tinh (DB ch.1209)', van_thu),
 (*_g, 'Huyền Âm Kinh', 'khúc xương nhỏ trắng như ngọc (ch.727)', xuong),
 ('49 Sách', KM.sach, 'Vân Tiêu Tâm Đắc', 'quyển sách ngân quang lấp lánh (ch.224, 271)', lambda: sach('#CBD5E2', '#8E9DB4', '#F4F7FB', '#A9C0E6')),
 (*_g, 'Ngọc giản danh sách tài liệu', KT + 'màu lục nhạt', lambda: gian('#C9E3CF', '#8FB89C', '#6F9E80', '#BFE6C8', 1)),
 (*_g, 'Đại Diễn Bảo Kinh', KT + 'màu vàng cổ', lambda: gian('#EBCB7A', '#B08A3A', '#8A5E1C', '#F7D980', 2)),
 (*_p, 'Cửu Cung Thiên Càn Phù', 'phù lục, ngân sắc phù văn ẩn hiện (ch.1431)', lambda: la_phu('#5C6B88', '#A9B9D4', '#EEF3FB', '#B9CBEA')),
 (*_p, 'Lôi Tiêu Phù', 'cùng vật với Tam Thanh Lôi Tiêu Phù (ch.2260, 2295), dùng chung hình', loi_bai),
 (*_p, 'Tam Thanh Lôi Tiêu Phù', 'ngọc bài trong suốt nửa thước, điện hồ quanh, kim văn (ch.2295)', loi_bai),
 (*_p, 'Lục Đinh Thiên Giáp Phù', 'phù mỏng như cánh ve (DB ch.1206), sáu tầng hào quang khác màu (ch.1206)', luc_dinh),
 (*_p, 'Thanh Minh Châm', 'phù bảo màu xanh (DB ch.455)', lambda: la_phu('#9FDCC0', '#4F9E7E', '#1F6B4E', '#8FE8C4')),
 (*_p, 'Thổ Độn Phù', 'hoàng quang khi dùng (ch.633). SL: giấy vàng đất', lambda: la_phu('#D9B26A', '#A87C38', '#6B4416', '#E8C47A')),
 (*_v, 'Giáng Vân Đan', KT + 'đỏ theo linh thảo chủ dược', lambda: dan('#D9604A', '#A33A2C', '#FFE2D0', '#FF9A80', 2)),
 (*_v, 'Hư Linh Đan', 'vàng óng cỡ ngón cái, vô số đan văn (ch.1650, 2098)', hu_linh),
 (*_v, 'Ngọc Thanh Đan', KT + 'màu ngọc xanh', lambda: dan('#A6DCCB', '#6CB09C', '#F4FFFA', '#B4F0DE', 1)),
 (*_v, 'Tự Linh Hoàn', KT + 'màu lục rêu', lambda: dan('#93A95A', '#657838', '#EDF5CE', '#C0D88A')),
 (*_v, 'Dưỡng Tinh Đan', KT + 'nâu thuốc', lambda: dan('#B0764A', '#7E4E2C', '#F2D8BC', '#DCAE86')),
 (*_v, 'Huyền Băng Đan', KT + 'lam băng theo chủ dược', lambda: dan('#A9D8F2', '#6CA9D0', '#FFFFFF', '#9CD8FA', 1)),
 (*_v, 'Hàng Trần Đan', 'viên đều nhau, rực rỡ, trắng tinh (ch.378)', lambda: sang(''.join(vien(x, y, 27, '#FFFFFF', '#DDE0E4') for x, y in ((80, 48), (46, 106), (114, 106))), '#E6D9A8', .92, 11)),
 (*_v, 'Luyện Khí Tán', 'thuốc bột. SL: màu trắng lam', lambda: bot('#DCE8F4', '#AFC4DA', '#C4DCF4')),
 (*_v, 'Oanh Hương Hoàn', 'viên đỏ rực trong bình xanh biếc (ch.112)', oanh_huong),
 (*_v, 'Thiên La Đan', KT + 'xanh biếc theo Thanh La Quả', lambda: dan('#5CC4A0', '#33896C', '#E0FFF2', '#8AEBCB', 2)),
 (*_v, 'Thiên Tâm Đan', KT + 'tím lam', lambda: dan('#8C94E0', '#5C62B0', '#EEF0FF', '#AEB6FF', 1)),
 (*_v, 'Thất Thải Đan', KT + 'bảy màu theo tên', that_thai),
 (*_v, 'Triền Hương Ti', 'độc dược bôi lên binh khí (ch.49). SL: lọ tối, giọt tím', lambda: lo('#5A5560', '#38343E', '#8A2F3A', '#8E5AA8', '#A98AC0')),
 (*_v, 'Tụ Linh Đan', KT + 'vàng nhạt', lambda: dan('#F2DE94', '#C9AE58', '#9A7C2A', '#F7E6A0'))]
if __name__ == '__main__': bang('hang-c3', DS)
