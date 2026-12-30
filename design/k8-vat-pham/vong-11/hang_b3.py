"""Hạng B, lô 2c: 13 món thuẫn, áo, xa, chu, trận, sa trên khung K8. ch. = số file data/chapters, đã mở chương gốc. Chạy: python3 hang_b3.py -> hang-b3.png"""
import math, random, re
import khung_vat as K
from khung_vat import P, L, C, E, R, G, Mau, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b1 import loi
from hang_b2 import doi, bo, suong, cong, day
from khung_moi import cat

THUAN = 'M80 10 Q110 28 140 28 Q144 110 80 152 Q16 110 20 28 Q50 28 80 10 Z'
def thuan(m, tron=False):     # khung 30 chia hai mảng sáng tối; tron: bỏ núm và đinh của khung
    s = K.thuan(m); s = s.replace(P(THUAN, m.c), P(THUAN, m.c) + cat(THUAN, P('M80 0 H160 V160 H80 Z', m.t, 0)) + P(THUAN, 'none'))
    return bo(s, C(80, 74, 20, m.p), *(C(x, y, 4, m.p, 2.4) for x, y in ((46, 52), (114, 52), (80, 116)))) if tron else s
def nguyen_cuong():
    """Khung 30. ch.990, 996: tiểu thuẫn ngân quang lóng lánh, phóng lớn tỏa tầng bạch quang bao trùm; mặt thuẫn bạc."""
    return nho(hao(thuan(Mau('#D3DAE3', '#A9B4C2', '#F1F4F8')), ('#AEBFD6', 11, 7, .75), ('#FFFFFF', 5, 3, 1)), .84)
def bach_lan():
    """Khung 30. ch.303: tiểu thuẫn bề mặt trơn nhẵn, tỏa bạch quang chói mắt. Vì truyện tả trơn nhẵn nên bỏ núm và đinh, không vẽ vảy dù tên có chữ Lân."""
    return nho(hao(thuan(Mau('#FCFBF6', '#E4E1D6', '#fff'), True), ('#E6D9A8', 11, 7, .7), ('#FFFFFF', 5, 3, 1)), .84)
def lam_quang():
    """Khung 30. ch.739: tiểu thuẫn màu lam hóa thuẫn lớn; ch.840, 864: hóa tầng hào quang màu lam. Vẽ quang ảnh thuẫn lớn phía sau."""
    s = thuan(Mau('#4C8FE0', '#2F69B4', '#BFE0FF')); lon = lambda k, d: f'<g opacity="{d}">' + G(P(THUAN, '#7DB8FF', 2.4, '#3E7FD0'), f'translate({80*(1-k):.1f} {80*(1-k):.1f}) scale({k})') + '</g>'
    return hao(lon(.98, .32) + lon(.82, .42), ('#6FB2FF', 3, 4, .5)) + G(hao(s, ('#4C9BFF', 5, 5, .7)), 'translate(29 29) scale(.64)')
def phi_phong():
    """Áo choàng, không phải áo bào có tay. ch.486, 670: áo choàng đỏ máu, khoác lên thì hóa hào quang đỏ như sao chổi. Dáng bay về một phía: suy luận từ công dụng."""
    c, t = '#C4242E', '#8A1420'
    than = 'M58 26 Q80 36 102 26 Q116 60 126 92 Q136 122 152 140 Q138 142 128 134 Q120 150 104 142 Q94 154 80 143 Q66 154 56 142 Q40 150 32 134 Q22 142 8 140 Q24 122 34 92 Q44 60 58 26 Z'
    s = P(than, c) + cat(than, doi(P('M62 28 Q56 90 32 134 Q44 144 50 136 Q66 90 70 32 Z', t, 0)) + P('M76 34 Q74 100 80 143 Q88 140 90 132 Q82 90 84 34 Z', t, 0)) + P(than, 'none')
    co = P('M54 14 Q80 30 106 14 L110 30 Q80 48 50 30 Z', t) + C(80, 35, 6, '#E9C46A', 3) + L('M77 41 L72 54 M83 41 L88 54', '#E9C46A', 3.4)
    return nho(suong('pp', ((80, 146, 74, 12),), '#F0384A', .5, 8) + hao(s + co, ('#EE2B3A', 10, 7, .7), ('#FFA6A0', 3, 3, .9)), .88)
def hoang_lan():
    """Nội giáp, không tay. ch.455: nội giáp màu đen có một ít lân phiến màu trắng, nặng trịch; DB: mặc vào ngân quang lập lòe."""
    than = 'M46 14 L62 10 Q80 40 98 10 L114 14 Q112 44 130 58 L124 144 Q80 158 36 144 L30 58 Q48 44 46 14 Z'
    vay = lambda x, y, f: P(f'M{x-8} {y-6} H{x+8} V{y} Q{x+8} {y+9} {x} {y+12} Q{x-8} {y+9} {x-8} {y} Z', f, 1.8)
    tr = {(2, 1), (2, 2), (3, 3), (4, 2), (5, 4), (6, 1), (3, 5), (5, 6), (1, 5), (6, 5)}
    v = ''.join(vay(16 + i*16 + (j % 2)*8, 44 + j*14, '#F2F4F6' if (i, j) in tr else '#3A3D48' if (i + j) % 2 else '#2C2E37') for j in range(7, -1, -1) for i in range(0, 9))
    s = P(than, '#2C2E37') + cat(than, v) + P(than, 'none') + L('M46 14 L62 10 Q80 40 98 10 L114 14', '#8A90A0', 5) + R(33, 104, 94, 10, '#8A90A0', 4, 3)
    return nho(hao(s, ('#A9B6CC', 8, 6, .75), ('#FFFFFF', 3, 3, .9)), .9)
def loi_bao():
    """Khung 31. ch.1279: trường bào hai màu kim ngân, mặt ngoài cô đọng hơn mười loại lôi điện phù văn; ch.1469: điện hồ xanh trắng chớp động. Nửa vàng nửa bạc: suy luận cách phối."""
    m = Mau('#EDC14B', '#B98A26', '#8A6418'); s = K.giap(m); than = 'M58 8 L36 18 L6 94 L34 106 L48 70 L36 154 Q80 162 124 154 L112 70 L126 106 L154 94 L124 18 L102 8 L80 30 Z'
    s = s.replace(P(than, m.c), P(than, m.c) + cat(than, P('M80 0 H170 V170 H80 Z', '#D5DBE3', 0)) + P(than, 'none')); s = bo(s, P('M72 94 L68 136 L78 128 L80 94 Z', m.p, 3))
    ph = phu(((0, 58, 64, 1.2), (2, 56, 112, 1.5), (3, 62, 136, 1.4), (1, 30, 80, 1.2)), '#8A5A10', 2.2) + phu(((1, 102, 64, 1.2), (3, 103, 112, 1.5), (0, 98, 136, 1.4), (2, 130, 80, 1.2)), '#4F6382', 2.2)
    return nho(hao(s + ph, ('#8FC4FF', 8, 6, .75), ('#FFFFFF', 3, 3, 1)) + loi(((26, 116, 8, 140, 2.6), (134, 116, 152, 142, 2.6), (128, 14, 148, 34, 2.4), (32, 14, 12, 36, 2.4)), 23, '#5FA8FF', '#2E63B8'), .88)
CANH06 = 'M30,-140 C50,-200 110,-196 146,-256 C156,-232 150,-208 136,-194 C146,-194 154,-198 160,-204 C162,-178 150,-160 130,-152 C140,-149 148,-151 155,-156 C151,-130 134,-114 112,-112 C120,-107 128,-107 135,-110 C124,-88 104,-80 84,-84 C90,-78 97,-76 104,-77 C86,-60 54,-62 34,-84Z'   # cánh lông vũ khung thú 06 (K7)
def ngu_phong_xa(kieu='A'):
    """User 2026-12-30: thân thuyền, hai cánh cỡ vừa kiểu cánh thú. ch.670: thân trắng tinh nhẵn nhụi, không thú kéo, không bánh, hai bên vươn cánh gỗ đỏ đậm có phù văn ngũ sắc (truyện gọi là xe tứ phương); ch.735: bạch quang."""
    m = Mau('#FAF8F1', '#D9D4C6', '#E9E4D6'); mau_ = ('#F2C53D', '#6FDC86', '#7DB9FF')
    def canh(k, goc, x, y, lat=False):
        c = P(CANH06, '#9A2F27', 3.4/k) + L('M124,-206 C130,-214 137,-224 141,-234 M104,-126 C120,-128 134,-134 143,-143 M54,-128 C74,-140 92,-146 106,-156', '#5E1812', 2.6/k)
        c += ''.join(G(L(d, f, 2.4/k/5), f'translate({a} {b}) scale(5)') for d, f, a, b in (('M-4 -3 Q0 -6 4 -3 M0 -4 V5', mau_[0], 122, -182), ('M-4 4 Q-5 -4 0 -5 Q5 -4 3 1', mau_[1], 118, -138), ('M0 -5 Q5 -2 0 0 Q-5 2 0 5', mau_[2], 82, -108)))
        return G(G(c, 'translate(-32 112)'), f'translate({x} {y}) scale({-k if lat else k} {k}) rotate({goc})')
    bong = L('M30 138 h50 M96 144 h40', m.p, 5)
    if kieu == 'C':       # nhìn chính diện: mũi thuyền ở giữa, hai cánh xoè hai bên
        v = P('M42 74 Q80 92 118 74 Q114 122 80 146 Q46 122 42 74 Z', m.c) + cat('M42 74 Q80 92 118 74 Q114 122 80 146 Q46 122 42 74 Z', P('M80 60 H130 V150 H80 Z', m.t, 0)) + P('M42 74 Q80 92 118 74 Q114 122 80 146 Q46 122 42 74 Z', 'none') + L('M80 83 V145', NET, 3)
        khoang = P('M56 78 V58 H104 V78 Q80 88 56 78 Z', m.p, 3) + P('M46 60 Q62 54 68 38 H92 Q98 54 114 60 Z', m.t)
        return nho(hao(canh(.43, 6, 108, 88) + canh(.43, 6, 52, 88, True) + khoang + v, ('#C9D9F0', 8, 6, .9), ('#FFFFFF', 3, 2.5, 1)), .9)
    than = bo(K.chu(m), bong)
    if kieu == 'B': than = bo(than, R(54, 62, 58, 28, m.p, 3), P('M44 62 Q62 58 70 40 H96 Q104 58 124 62 Z', m.t), *(R(x, 70, 11, 14, m.t, 3, 2.4) for x in (62, 78, 94)))
    sau, truoc = canh(.4, 0, 92, 80), canh(.46, 24, 74, 108, True)
    return nho(L('M40 146 h36 M90 151 h40', '#B9CBE2', 4.4) + hao(sau + than + truoc, ('#C9D9F0', 8, 6, .9), ('#FFFFFF', 3, 2.5, 1)), .88)
def kim_dinh():
    """Khung 32. ch.1284: thuyền phát ra kim sắc rực rỡ, bay ra từ quang trận bạch quang; linh khí phi hành chở cả đội (ch.1270). Dáng thuyền theo khung."""
    s = bo(K.chu(Mau('#EDBE3E', '#B9861F', '#FBE9B0')), L('M30 138 h50 M96 144 h40', '#FBE9B0', 5))
    return nho(L('M22 142 h54 M92 148 h40', '#F0CB66', 5) + hao(s, ('#FFC21F', 11, 7, .8), ('#FFF3C4', 4, 3, 1)), .88)
def nghich_tinh(kieu='A'):
    """ch.1020: vòng tròn nhỏ hoàn toàn đen nhánh, phóng to thì hiện nhiều điểm sáng từ bên trong; ch.2203: hình cái đĩa; DB ch.1023, 1030: tinh quang vàng trào ra từ trung tâm, kim quang bao bọc. Điểm sáng là chấm tròn, không vẽ ngôi sao (user 2026-12-30)."""
    r = random.Random(12); sao = ''
    for i in range({'A': 34, 'B': 18, 'C': 60}[kieu]):
        g, d = r.uniform(0, 2*math.pi), r.uniform(26, 55); sao += C(round(80 + d*math.cos(g), 1), round(80 + d*math.sin(g), 1), round(r.uniform(*{'A': (.9, 2.6), 'B': (1.6, 3.4), 'C': (.7, 1.7)}[kieu]), 1), r.choice(('#FFE9A0', '#FFFFFF', '#FFD25A')), 0)
    s = C(80, 80, 66, '#17181F') + C(80, 80, 58, '#23252F', 2, '#4A4E60') + sao
    tam = '<radialGradient id="ntb"><stop offset="0" stop-color="#FFFBE6"/><stop offset=".45" stop-color="#FFD54A"/><stop offset="1" stop-color="#FFB800" stop-opacity="0"/></radialGradient>' + C(80, 80, 30, 'url(#ntb)', 0)
    return nho(hao(s, ('#FFC933', 8, 6, .8), ('#FFF0B8', 3, 3, 1)) + tam, .9)
def truyen_tong():
    """Khung 33, bỏ cờ. ch.483: pháp trận trên đất khắc phù văn; ch.991, 1284: trận màu trắng, bạch quang đại phóng, người biến mất trong bạch quang. Đài tám cạnh theo khung."""
    dai = K.bat_giac(78, 122, .42, '#8D96A6') + K.bat_giac(78, 112, .42, '#C9D0DB')
    vong = E(80, 112, 54, 22.5, 'none', 3, '#5E9BD8') + E(80, 112, 34, 14, 'none', 2.6, '#5E9BD8')
    ph = ''.join(G(phu(((i % 4, 0, 0, 1.15),), '#3F7DBE', 2.2), f'translate({80+44*math.cos(math.radians(a)):.1f} {112+18.4*math.sin(math.radians(a)):.1f}) scale(1 .7)') for i, a in enumerate(range(0, 360, 45)))
    cot = ('<linearGradient id="ttc" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#CFE6FF" stop-opacity=".75"/><stop offset="1" stop-color="#A9D0FF" stop-opacity="0"/></linearGradient>'
           + P('M46 112 L40 8 H120 L114 112 A34 14 0 0 1 46 112 Z', 'url(#ttc)', 0) + ''.join(L(f'M{x} {a} V{b}', '#FFFFFF', 2.6) for x, a, b in ((60, 78, 52), (74, 60, 28), (90, 84, 50), (102, 66, 40))))
    return nho(hao(dai + vong + ph, ('#9CC7F5', 7, 6, .8), ('#FFFFFF', 3, 3, 1)) + hao(cot, ('#A9D0FF', 1, 5, .5)), .92)
def dien_dao():
    """Khung 33. ch.271: một bộ trận kỳ cùng trận bàn, linh khí bức người, hoa văn phức tạp. Năm cờ năm màu ngũ hành: suy luận từ tên."""
    m = Mau('#D8C48E', '#A08648', '#fff'); s = K.tran(m); s = s[:s.index(R(14, 52, 5, 58, m.t, 2, 2.4))]
    co = lambda x, y, c: R(x, y, 5, 52, '#6B4A2A', 2, 2.4) + P(f'M{x+5} {y+2} L{x+31} {y+12} L{x+5} {y+25} Z', c, 3) + phu(((2, x + 13, y + 12.5, .85),), '#fff', 2)
    return nho(hao(s + co(40, 28, '#3E9B57') + co(100, 28, '#DE4A38') + co(6, 58, '#3F7FDA') + co(126, 58, '#A9743B') + co(74, 66, '#F0BE34'), ('#F0D58A', 8, 6, .75), ('#FFFFFF', 3, 3, 1)), .88)
def dai_canh():
    """ch.799: kiếm quang hóa kim ti tấn công mọi hướng; DB ch.800: ba mươi sáu phi kiếm; DB ch.1068: kim ti hợp thành cự đại quang cầu vàng. Vẽ mười hai thanh thay ba mươi sáu; kiếm xanh trúc vì là Thanh Trúc Phong Vân Kiếm."""
    r = random.Random(4); k = K.kiem(Mau('#5FBF7E', '#2F8F63', '#D9B24A'))
    kiem = ''.join(G(G(k, 'translate(-17.6 -17.6) rotate(-45 17.6 17.6) scale(.22)'), f'translate({80+61*math.sin(math.radians(a)):.1f} {80-61*math.cos(math.radians(a)):.1f}) rotate({a+180})') for a in range(0, 360, 30))
    ti = ''.join(L(f'M{80+44*math.cos(g):.1f} {80+44*math.sin(g):.1f} Q{80+r.uniform(-26,26):.1f} {80+r.uniform(-26,26):.1f} {80+44*math.cos(h):.1f} {80+44*math.sin(h):.1f}', c, 1.7) for i in range(15) for g, h, c in ((r.uniform(0, 6.28), r.uniform(0, 6.28), ('#E0A21C', '#F6C93F', '#FFF1B5')[i % 3]),))
    cau = '<radialGradient id="dck"><stop offset="0" stop-color="#FFF9DC"/><stop offset=".7" stop-color="#FFE08A" stop-opacity=".85"/><stop offset="1" stop-color="#FFC933" stop-opacity=".7"/></radialGradient>' + C(80, 80, 42, 'url(#dck)', 0) + cat('M36 80 A44 44 0 0 1 124 80 A44 44 0 0 1 36 80 Z', ti) + C(80, 80, 43, 'none', 2.4, '#D9981A')
    return nho(hao(cau, ('#FFC21F', 5, 6, .75)) + hao(kiem, ('#8FE0A0', 2, 2.5, .8)), .98)
def hac_sa():
    """Khăn sa, không phải lưới. ch.1483, 1484: khăn đen, tế ra hóa vật bán trong suốt cỡ một trượng, chụp xuống thì ẩn hình và chặn thần niệm."""
    sa = 'M20 44 Q48 24 80 34 T142 28 Q136 60 146 88 T138 132 Q124 126 112 138 T84 134 T54 142 T18 130 Q30 104 20 82 T20 44 Z'
    nep = cat(sa, P('M44 30 Q58 80 40 142 L56 142 Q72 84 58 28 Z M100 30 Q92 86 108 140 L122 136 Q106 84 116 28 Z', '#14151C', 0) + P('M72 32 Q84 84 72 140 L82 138 Q94 84 84 32 Z', '#5A5E72', 0))
    sao = ''.join(C(x, y, r, '#8E94AC', 0) for x, y, r in ())
    return nho(f'<g opacity=".62">{hao(P(sa, "#2B2D38", 0) + nep, ("#4A4E66", 8, 6, .7))}</g>' + P(sa, 'none', 3) + L('M30 52 Q54 36 80 44 T132 38', '#7C8199', 2.2) + sao, .9)

DS = [('30 Thuẫn', K.thuan, 'Nguyên Cương Thuẫn', nguyen_cuong), ('30 Thuẫn', K.thuan, 'Bạch Lân Thuẫn', bach_lan), ('30 Thuẫn', K.thuan, 'Lam Quang Thuẫn', lam_quang), ('31 Áo bào', K.giap, 'Huyết Sắc Phi Phong', phi_phong), ('31 Áo bào', K.giap, 'Hoàng Lân Giáp', hoang_lan),
      ('31 Áo bào', K.giap, 'Lôi Bào', loi_bao), ('32 Chu / xa', K.chu, 'Ngự Phong Xa', ngu_phong_xa), ('32 Chu / xa', K.chu, 'Kim Đình Chu', kim_dinh), ('33 Trận kỳ', K.tran, 'Nghịch Tinh Bàn', nghich_tinh), ('33 Trận kỳ', K.tran, 'Truyền Tống Trận', truyen_tong),
      ('33 Trận kỳ', K.tran, 'Điên Đảo Ngũ Hành Trận', dien_dao), ('33 Trận kỳ', K.tran, 'Đại Canh Kiếm Trận', dai_canh), ('28 Võng / sa', K.vong, 'Hắc sa', hac_sa)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-b3', G(''.join(o(10 + i % 5 * 192, 10 + i // 5 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(978*k), round(634*k))
