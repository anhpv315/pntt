"""Hạng B trên khung mới, lô 2: 25 món quả, cỏ, khoáng, lửa, khí, nhà và món chưa rõ dáng. ch. = số file data/chapters, đã mở chương gốc; DB ch. = từ dữ liệu trích, chưa mở. Chạy: python3 hang_b5.py -> hang-b5.png"""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b1 import loi
from hang_b2 import suong, giao, doi
from khung_moi import cat, la
TR = ('#FFFFFF', 3, 3, 1)

def o_long():
    """ch.258, 262, 265: một đôi, pháp khí luyện bằng máu giao long, hiện thành đoàn màu đen. Không tả dáng; "đoạt" là binh khí có móc khóa: dáng cán ngắn, lưỡi móc hai đầu là suy luận."""
    mot = (P('M74 48 C46 44 34 26 40 8 C48 24 62 30 80 30 C98 30 112 24 120 8 C126 26 114 44 86 48 Z', '#3A3744') + P('M86 48 C114 44 126 26 120 8 C114 34 98 40 80 40 V48 Z', '#201E27', 0) + P('M74 48 C46 44 34 26 40 8 C48 24 62 30 80 30 C98 30 112 24 120 8 C126 26 114 44 86 48 Z', 'none')
           + R(74, 44, 12, 84, '#3A3744', 3) + R(72, 74, 16, 34, '#7C2430', 4) + L('M73 82 H87 M73 91 H87 M73 100 H87', '#45101A', 2.4) + P('M66 126 H94 L80 152 Z', '#3A3744') + P('M66 60 L52 68 L66 72 Z M94 60 L108 68 L94 72 Z', '#57535F', 2.8))
    return nho(hao(G(mot, 'translate(-14 2) rotate(-32 80 80) scale(.96)'), ('#6E6880', 7, 6, .7), TR) + hao(G(mot, 'translate(20 2) rotate(32 80 80) scale(.96)'), ('#6E6880', 7, 6, .7), TR), .76)
def tu_van(kieu='A'):
    """User vòng 14: thêm vài chiếc lông chim dưới các hạt tròn. Khung 28 lưới (user 2026-12-30). ch.686: tầng tầng lớp lớp ti võng nhẹ như tơ tằm, ánh vẻ trong suốt, màu tím."""
    m = {'A': Mau('#D9C2F7', '#7E48C4', '#F0E4FF'), 'B': Mau('#C39CF0', '#6A35AE', '#EBD9FF'), 'C': Mau('#EEE3FC', '#A174DA', '#C9A8F0')}[kieu]
    s = K.vong(m).replace('luoi', f'luoi{kieu}')
    long_ = lambda x, y, g: G(P('M0 0 C-9 8 -9 24 0 36 C9 24 9 8 0 0 Z', m.p, 2.8) + L('M0 0 V28 M-6 17 L0 21 M6 13 L0 17', m.t, 2), f'translate({x} {y}) rotate({g})')
    s = G(''.join(long_(*v) for v in ((20, 150, 14), (46, 154, 6), (80, 158, 0), (114, 154, -6), (140, 150, -14))) + s, 'translate(12 -4) scale(.85)')
    return nho(hao(s, ('#A56BEA', 9, 7, .75), TR), .88)
def ngu_long():
    """ch.1424: trát đao màu trắng bạc, mặt ngoài sáng bóng như gương, không có vẻ kỳ diệu nào khác; DB ch.1428, 1437: thi triển hóa năm giao long năm sắc. Vẽ lưỡi trơn, năm sắc chỉ là quầng sau."""
    d = 'M10 70 L20 58 H118 V104 H26 Q12 92 10 70 Z'
    s = P(d, '#E9EEF4') + P('M14 82 Q18 96 26 104 H118 V92 H24 Z', '#B3BFCE', 0) + P(d, 'none') + L('M30 70 H84', '#FFFFFF', 4) + R(116, 52, 10, 58, '#8D99AB', 3) + R(126, 72, 30, 17, '#4E566A', 6) + C(26, 72, 4.5, '#8D99AB', 2.6)
    q = ''.join(suong(f'nlt{i}', ((26 + i*26, 80 + (-22 if i % 2 else 22), 27, 20),), c, .62, 9) for i, c in enumerate(('#F0C23A', '#5CC46E', '#4F9BE8', '#F0644C', '#A56BEA')))
    return nho(G(q + hao(s, ('#FFFFFF', 4, 3, 1)), 'rotate(-32 80 80)'), .94)
def hoa_long():
    """Khung ấn. ch.980: "lục sắc ngọc tỳ" trên Côn Ngô điện; ch.998: biến hóa ra Chân Long chi ảnh. Núm theo khung; long ảnh không vẽ."""
    return nho(hao(K.an(Mau('#4DB07A', '#2C7E53', '#A9E2BC')), ('#6FE0A0', 8, 6, .75), TR), .9)
def quy_xac():
    """ch.304: thuẫn bài là cái mai rùa rất lớn, toàn bộ màu đen, không phát ra ánh sáng gì; ch.322: che trước người. Không vẽ aura màu vì truyện nói rõ không phát sáng."""
    d = 'M80 10 C120 12 142 44 142 82 C142 122 114 150 80 150 C46 150 18 122 18 82 C18 44 40 12 80 10 Z'
    v = 'M80 30 L98 42 V62 L80 74 L62 62 V42 Z M80 74 L98 86 V108 L80 120 L62 108 V86 Z'
    s = P(d, '#4A4C55') + cat(d, P('M112 0 C140 60 130 124 72 154 H150 V0 Z', '#2D2E36', 0)) + P(d, 'none') + P(v, '#5E606B', 3) + L('M80 30 V11 M80 120 V149 M62 42 L38 26 M98 42 L122 26 M62 62 L44 74 L62 86 M98 62 L116 74 L98 86 M44 74 H19 M116 74 H141 M62 108 L38 130 M98 108 L122 130', NET, 3)
    return nho(hao(s, ('#C9C4B8', 5, 5, .8)), .92)
def thien_co():
    """ch.906, 907: cất trong hộp ngọc, thả ra thành phủ có thể vào; DB ch.907: động phủ nhỏ tinh tế, mặt ngoài quầng sáng màu trắng; ghi chú DB: ngọc thạch."""
    return nho(hao(KM.nha(Mau('#FBFCF8', '#C6D6CF', '#A6CDBD')), ('#CFE3EE', 11, 8, .9), ('#FFFFFF', 5, 4, 1)), .88)
def tay_linh():
    """ch.2097: mặt nước bàng bạc; đám mây năm màu ngưng tụ trên mặt hồ. Bờ đá là suy luận."""
    may = ''.join(suong(f'tl{i}', ((38 + i*21, 46 + (i % 2)*8, 19, 16),), c, .8, 7) for i, c in enumerate(('#F0C23A', '#5CC46E', '#4F9BE8', '#F0644C', '#A56BEA')))
    s = E(80, 108, 70, 36, '#A8A294') + E(80, 103, 57, 26, '#D6DEE8', 3) + L('M44 100 Q56 94 68 100 M84 112 Q98 106 112 112 M78 94 Q88 89 98 94', '#FFFFFF', 3.4) + L('M50 111 Q60 106 70 111', '#9FB0C4', 2.8)
    da = ''.join(L(f'M{80+58*math.cos(a):.0f} {106+27*math.sin(a):.0f} L{80+69*math.cos(a):.0f} {108+35*math.sin(a):.0f}', NET, 2.8) for a in (math.radians(x) for x in range(10, 370, 36)))
    return nho(may + hao(s + da, ('#C7D6E8', 7, 6, .8), TR), .94)
def di_ma():
    """ch.2058: khối khoáng thạch lớn bằng đầu người màu trắng đen, hào quang chớp động; DB ch.1959, 2063: bề mặt xù xì, loang lổ hai màu."""
    d = 'M30 62 L52 30 L88 20 L122 36 L140 70 L130 112 L98 140 L56 134 L24 104 Z'
    s = P(d, '#F1F1EE') + cat(d, P('M88 14 L122 30 L146 70 L112 78 L84 52 Z M20 104 L44 88 L76 100 L98 146 L50 142 Z M46 60 L62 48 L74 62 L62 76 Z', '#33333B', 2.4) + P('M112 78 L146 70 L130 118 L98 146 L92 108 Z', '#BFBFC4', 2.4) + P('M104 92 L118 86 L122 102 L110 108 Z', '#33333B', 2) + L('M30 62 L46 60 M74 62 L84 52 M76 100 L92 108 M62 76 L44 88', NET, 2.4)) + P(d, 'none')
    return nho(hao(s, ('#A9A9BC', 10, 7, .8), ('#FFFFFF', 4, 3, 1)), .88)
def hon_thach():
    """Khung 41. ch.663: tỏa màn âm khí dày đặc màu xanh lục; ch.804: màu xanh biếc; DB ch.660: cỡ quả trứng gà."""
    return nho(hao(KM.khoi(Mau('#3FAE86', '#1F7358', '#A4E8CB')), ('#1E8A5E', 16, 10, .7), ('#C9F5DF', 5, 4, .9)), .8)
def con_bang(kieu='A'):
    """ch.1358: đựng trong bình nhỏ, mở nắp quầng sáng xanh hóa thành chim đại bàng màu xanh to mấy tấc. User 2026-12-30: giọt máu màu đỏ, bên trong có hình đại bàng."""
    than = 'M80 74 C86 74 89 79 88 85 L93 88 L87 90 C90 102 88 112 84 118 L92 132 L80 127 L68 132 L76 118 C70 110 70 96 73 86 C73 78 76 74 80 74 Z'
    canh = 'M74 94 C62 74 46 66 28 66 C32 72 36 74 40 76 C36 77 34 77 32 77 C38 84 44 86 48 87 C45 89 43 89 41 89 C50 100 62 106 74 108 Z'
    mau_ = {'A': '#FFE3B0', 'B': '#8FE0F2', 'C': '#7A0F16'}[kieu]; chim = P(canh, mau_, 0) + G(P(canh, mau_, 0), 'matrix(-1 0 0 1 160 0)') + P(than, mau_, 0)
    return nho(hao(KM.giot_dich(Mau(p='#C9262E' if kieu != 'C' else '#E2474A'), 80, 92, 1.5) + G(chim, 'translate(32.8 40) scale(.59)'), ('#4FD0EE' if kieu == 'B' else '#FF6A5A', 9, 7, .8), TR), .9)
def huyen_ngoc():
    """Khung 41. ch.1069: khỏa Vạn Niên Huyền Ngọc lớn lộ trên khối đại thạch, chớp bạch quang nhàn nhạt; dùng cho thần thông băng hàn."""
    da = P('M18 150 L30 122 L56 112 L70 124 L96 110 L128 118 L144 150 Z', '#8C93A0') + P('M96 110 L128 118 L144 150 H104 Z', '#69707E', 0) + P('M18 150 L30 122 L56 112 L70 124 L96 110 L128 118 L144 150 Z', 'none')
    ngoc = G(KM.khoi(Mau('#EAF6FC', '#B4D3E6', '#FFFFFF')), 'translate(16 -2) scale(.8)')
    return nho(hao(ngoc, ('#A9D8F5', 9, 7, .85), ('#FFFFFF', 4, 3, 1)) + da, .9)
def tieu_tien(kieu='A'):
    """ch.1160: mũi tiễn thúy lục sắc mang theo kim hồ ngoằn ngoèo; DB ch.1011: thân tiễn ánh chớp."""
    s = R(76, 34, 8, 104, '#4DAE77', 2) + ''.join(R(73.5, y, 13, 4.4, '#BFE8B8', 2.2, 2.2) for y in (58, 82, 106)) + P('M80 4 L95 38 L80 31 L65 38 Z', '#2C7D53') + P('M76 116 L60 128 V154 L76 142 Z M84 116 L100 128 V154 L84 142 Z', '#A5DDB2', 3)
    ds = {'A': ((72, 72, 34, 34, 4.6), (92, 88, 134, 118, 4.6), (56, 92, 14, 78, 4), (106, 62, 148, 78, 4)),
          'B': ((30, 100, 98, 26, 4.4), (62, 136, 142, 64, 4.4)),
          'C': ((112, 38, 74, 12, 4.4), (124, 52, 150, 92, 4.4), (96, 58, 54, 46, 4), (104, 68, 112, 112, 4))}[kieu]
    return nho(quay(hao(s, ('#8FE3A8', 7, 6, .75), TR), 45) + loi(ds, {'A': 5, 'B': 14, 'C': 8}[kieu], '#FFD02E', '#B98200'), .92)
def qua(c, t, x, sang, them=''):
    return nho(hao(KM.qua(Mau(c, t, x)) + them, (sang, 7, 6, .7), TR), .9)
def long_lan():
    """Khung 37. ch.170, 1196-1205: chỉ tả công dụng, không tả hình quả. Màu vàng hổ phách: suy luận."""
    return qua('#EDB13E', '#BD7F1E', '#5FA553', '#FFCB5A')
def chi_long():
    """Khung 37. DB ch.1301: quả chín mọng màu tím, cỡ nắm tay; ch.1464: bên trong như ẩn chứa một con tiểu long sống động. Rồng vẽ bóng nhạt, giản nét."""
    g = f'<g opacity=".8">{giao([(66, 126), (92, 118), (98, 98), (74, 88), (64, 74), (84, 64)], 4.6, (0, .85), (), "#5B2A8C", "#D9BDF5")}</g>'
    return qua('#9A5CC8', '#6B3696', '#5FA553', '#BE86EC', g)
def thanh_la():
    """Khung 37. ch.1365: quả màu xanh biếc; ch.1459: hột màu đỏ đậm to bằng ngón tay cái. Vẽ quả và một hột bên cạnh."""
    hot = G(P('M0 -17 C10 -10 13 2 0 15 C-13 2 -10 -10 0 -17 Z', '#A8262A') + L('M0 -10 V8', '#5E1216', 2.2), 'translate(134 134) rotate(24)')
    return qua('#4FB98A', '#2D8761', '#7CC25E', '#7BE0B2') + hot
def hong_la():
    """DB ch.1643: cây thấp chừng nửa thước, lá màu vàng nhạt; quả to chừng ngón tay cái, nhọn ở đuôi, giống quả ớt đỏ, tỏa hồng quang như đèn lồng nhỏ."""
    q = lambda x, y, a, k: G(hao(P('M-13 0 C-17 26 -10 52 8 74 C14 52 18 24 13 0 Q0 -8 -13 0 Z', '#E23B2E') + P('M13 0 C18 24 14 52 8 74 C6 50 8 24 4 -4 Z', '#A9241D', 0) + P('M-13 0 C-17 26 -10 52 8 74 C14 52 18 24 13 0 Q0 -8 -13 0 Z', 'none') + P('M-15 3 Q-12 -10 0 -11 Q12 -10 15 3 Q7 -1 0 5 Q-7 -1 -15 3 Z', '#8FB255', 2.8), ('#FF6A4A', 6, 5, .75)), f'translate({x} {y}) rotate({a}) scale({k})')
    lv = lambda x, y, a, d: la(x, y, a, d, 10, '#F0E3A0')
    return nho(L('M80 14 C80 28 78 36 76 44 M80 26 Q58 30 48 48 M80 26 Q104 30 114 46', NET, 6) + lv(80, 28, -78, 46) + lv(82, 28, 76, 46) + lv(80, 20, -20, 24) + q(46, 56, 14, .92) + q(116, 56, -8, .92) + q(78, 58, 2, 1.12), .94)
def huyet_nha():
    """ch.2078: quả đỏ tươi như máu, dài khoảng một thước, một đầu sắc nhọn; DB ch.1987, 2103: hạt gạo một đầu to như cánh tay hài nhi, một đầu nhọn."""
    d = 'M80 6 C94 34 112 76 108 116 C106 142 94 154 80 154 C66 154 54 142 52 116 C48 76 66 34 80 6 Z'
    s = P(d, '#D8323A') + cat(d, P('M84 0 C100 60 104 120 74 158 H120 V0 Z', '#9E1C26', 0) + L('M70 60 C64 90 64 116 70 138', '#F08A86', 3.4)) + P(d, 'none')
    return nho(hao(G(s, 'rotate(32 80 80)'), ('#FF7A72', 9, 6, .75), TR), .9)
def thuc_doc():
    """ch.1643: cao nửa thước, cành lá giao nhau hỗn loạn, ngoài thân ngũ sắc sặc sỡ, trên mỗi lá có quả mọng màu tím đen gồ ghề, điểm nốt đen, xấu xí dị thường."""
    cay_ = KM.day('M80 150 C84 120 70 104 78 78 C84 58 76 44 80 30 M78 122 C60 112 48 104 36 86 M78 112 C98 104 112 96 124 78 M78 82 C64 72 54 62 50 44 M80 78 C96 68 104 58 110 40', '#7C6A3C', 3.4)
    ds = ((36, 88, -58, '#E8A33A'), (124, 80, 56, '#4F9BE8'), (50, 46, -34, '#5CB85C'), (110, 42, 34, '#E0605A'), (80, 32, 0, '#A56BEA'), (62, 116, -104, '#E0605A'), (98, 106, 108, '#5CB85C'))
    def bo_(x, y): return G(P(f'M{x-9} {y-2} Q{x-9} {y-10} {x-2} {y-9} Q{x+5} {y-13} {x+9} {y-4} Q{x+13} {y+3} {x+6} {y+8} Q{x} {y+13} {x-6} {y+8} Q{x-13} {y+5} {x-9} {y-2} Z', '#5A2F6B', 2.8) + C(x-3, y-1, 1.7, '#1F1026', 0) + C(x+4, y+2, 1.7, '#1F1026', 0) + C(x+2, y-5, 1.4, '#1F1026', 0), f'translate({x*.3:.1f} {y*.3:.1f}) scale(.7)')
    s = cay_ + ''.join(la(x, y, a, 42, 13, c) for x, y, a, c in ds) + ''.join(bo_(round(x + 6*math.sin(math.radians(a))), round(y - 6*math.cos(math.radians(a)))) for x, y, a, _ in ds)
    return nho(hao(s, ('#A77BC4', 7, 6, .65), TR), .92)
def tien_dang(kieu='A'):
    """ch.1194: giống dây leo bình thường, cực kỳ xanh tốt, sâu bên trong ánh màu kim chúc, vân lá huyền ảo; DB ch.1264: quả tròn phát bạch quang mờ. Quả treo cuống vào nhánh, quầng sáng nằm dưới mọi nét (user 2026-12-30)."""
    d = 'M40 154 C70 140 40 118 62 100 C86 82 116 98 112 76 C108 54 62 74 58 50 C56 30 84 30 96 12'
    qx, qy, qr = {'A': (128, 122, 17), 'B': (92, 128, 18), 'C': (130, 116, 15)}[kieu]
    nh = {'A': 'M104 90 C118 90 128 94 128 108', 'B': 'M80 93 C90 96 92 102 92 112', 'C': 'M104 90 C120 88 130 92 130 103'}[kieu]
    ds = [(52, 122, -78, .8), (64, 100, -30, .8), (112, 82, 62, .85), (84, 66, 168, .7), (58, 54, -70, .85), (80, 34, 10, .7)]
    def lv(x, y, a, k): return G(P('M0 0 C-6 -8 -20 -8 -20 -22 C-20 -34 -8 -36 0 -46 C8 -36 20 -34 20 -22 C20 -8 6 -8 0 0 Z', '#58B05A', 3.2/k) + L('M0 -4 V-36 M0 -14 Q-8 -16 -12 -24 M0 -14 Q8 -16 12 -24 M0 -26 Q-4 -28 -6 -32 M0 -26 Q4 -28 6 -32', '#F2D873', 2/k), f'translate({x} {y}) rotate({a}) scale({k})')
    tua = L(f'M{qx-6} {qy-qr+1} Q{qx} {qy-qr+6} {qx+6} {qy-qr+1}', '#3B7A3A', 3)
    s = L(nh, NET, 8) + L(d, NET, 11) + L(nh, '#4E9A4A', 3.4) + L(d, '#4E9A4A', 5.4) + ''.join(lv(*v) for v in ds) + C(qx, qy, qr, '#FBF8E6') + tua
    if kieu == 'C': s += L('M56 64 C44 74 40 80 40 86', NET, 7) + L('M56 64 C44 74 40 80 40 86', '#4E9A4A', 3) + C(40, 96, 11, '#FBF8E6') + L('M36 87 Q40 91 44 87', '#3B7A3A', 3)
    sang = suong('tdq', ((qx, qy, qr + 16, qr + 16),) + (((40, 96, 24, 24),) if kieu == 'C' else ()), '#F5DF86', .95, 7)
    return nho(sang + hao(s, ('#9BDF8A', 6, 6, .6), TR), .94)
def thien_loi(kieu='A'):
    """ch.404: đoạn trúc khô ngắn, dài hai tấc, cỡ ngón tay, còn mang chút rễ khô héo; DB ch.404: lôi điện dưới hai ngàn năm màu trắng. Rễ mọc quanh khấc đốt như trúc thật (user 2026-12-30)."""
    V, T, N = '#C9B77A', '#9A8650', '#E6D9A4'
    def dot(x0, x1, y):   # khấc đốt và vòng rễ ngắn tỏa quanh khấc
        n, w = 7, x1 - x0; sau, truoc = [], []
        for i in range(n):
            t = i/(n-1); x = x0 + 2 + (w-4)*t; lech = (t - .5)*2; dai = {'A': 20, 'B': 13, 'C': 27}[kieu]*(1 - .25*(1-abs(lech)))
            truoc.append(f'M{x:.1f} {y+5} q{lech*dai*.6:.1f} {2 if abs(lech) > .6 else dai*.35:.1f} {lech*dai:.1f} {dai*(1.05 - .45*abs(lech)):.1f}')
        r = ' '.join(truoc); return L(r, NET, 6) + L(r, '#A98C55', 2.6)
    s = R(64, 20, 34, 46, V, 3) + R(64, 70, 34, 44, V, 3) + R(66, 118, 30, 26, V, 3) + R(86, 22, 11, 42, T, 0, 0) + R(86, 72, 11, 40, T, 0, 0) + R(86, 120, 9, 22, T, 0, 0) + E(81, 21, 17, 6.5, '#EFE6BC', 3) + E(81, 21, 8, 3, '#8A7646', 0) + L('M72 36 V56 M74 80 V104', T, 2.4)
    s += (dot(62, 100, 66) if kieu == 'C' else '') + dot(62, 100, 114) + R(60, 64, 42, 8, N, 4, 3) + R(60, 112, 42, 8, N, 4, 3)
    return nho(hao(G(s, 'rotate(12 80 80)'), ('#D8CC9A', 7, 6, .75), TR) + loi(((50, 56, 20, 40, 3), (114, 72, 144, 54, 3), (44, 90, 16, 104, 2.8), (112, 40, 134, 20, 2.8)), 9, '#B9CDF2', '#6C86BA'), .92)
def hoa_lam(kieu='A'):
    """ch.472, 560: tế ra hóa bạch quang, bạch khí bao phủ địch, xoay tròn phun hà quang trắng; DB ch.472: hình một đóa hoa. User 2026-12-30: vẽ một bông hoa, có sắc. Màu hoa là suy luận (chữ "lam")."""
    a, b, n = {'A': ('#6FA8EC', '#3F78C6', '#F6CF5A'), 'B': ('#8E9BEF', '#5C66C8', '#FFE08A'), 'C': ('#7CC4F2', '#3F93CF', '#FFF0B0')}[kieu]
    if kieu == 'C': s = KM.hoa(Mau(a, '#4E9A5A', n))
    else:
        canh = lambda g, d, w, f: G(P(f'M0 0 C{-w} {-d*.3:.0f} {-w*1.15:.0f} {-d*.85:.0f} 0 {-d} C{w*1.15:.0f} {-d*.85:.0f} {w} {-d*.3:.0f} 0 0 Z', f, 3.2) + L(f'M0 -16 V{-d*.7:.0f}', '#FFFFFF', 2), f'translate(80 80) rotate({g})')
        so = 6 if kieu == 'A' else 8
        s = ''.join(canh(i*360/so + 180/so, 68, 22 if so == 6 else 17, b) for i in range(so)) + ''.join(canh(i*360/so, 60, 22 if so == 6 else 17, a) for i in range(so)) + C(80, 80, 13, n) + ''.join(C(round(80 + 6.5*math.cos(i*1.257), 1), round(80 + 6.5*math.sin(i*1.257), 1), 1.8, '#B07A12', 0) for i in range(5))
    return nho(hao(s, ('#DCE8F6', 11, 8, .95), ('#FFFFFF', 5, 4, 1)), .88)
def nhi_khi():
    """ch.1857-1860: Hỗn Độn Nhị khí rút từ Trấn Ma Tỏa, là khí âm dương; truyện không tả hình. Hai luồng trắng đen cuộn nhau: suy luận."""
    a = 'M80 80 C98 80 104 58 88 48 C66 34 34 52 30 84 C26 122 60 146 92 142 C62 136 46 114 50 92 C54 70 70 62 78 68 C84 72 84 80 80 80 Z'
    s = P(a, '#3A3843') + G(P(a, '#FBFBF8'), 'rotate(180 80 80)')
    return nho(suong('nk1', ((58, 92, 40, 46),), '#5E5A6C', .6, 11) + suong('nk2', ((104, 68, 40, 46),), '#FFFFFF', 1, 10) + hao(s, ('#B9B4C8', 7, 6, .7), ('#FFFFFF', 3, 3, .9)), .92)
def lua2(ngoai, trong, sang, sang2='#FFFFFF', them=''):   # khung 45 hai lớp, theo mẫu Kiền Lam đã duyệt
    s = KM.lua(Mau(ngoai, trong, '#ABCDEF')); i = s.index('<path', s.index('<path', s.index('<path') + 1) + 1)
    return nho(hao(s[:i] + them, (sang, 9, 7, .75), (sang2, 3, 3, 1)), .88)
def tu_la():
    """Khung 45. ch.710: ngọn lửa màu tím to cỡ quả trứng gà, phiêu phù chớp động; thuộc cực hàn diễm (ch.1077)."""
    return lua2('#8A4FD0', '#DCC4F8', '#B07BF0')
def ngu_sac():
    """Khung 45. ch.1564, 1842: ngũ sắc hàn diễm cuồn cuộn, lượn lờ quanh bàn tay. Năm dải màu loang trong một ngọn lửa."""
    d = 'M80 154 C36 154 14 126 22 94 C26 78 36 72 34 52 C46 58 52 68 52 78 C62 62 54 36 74 6 C76 30 98 38 100 62 C106 56 108 46 106 34 C124 48 122 66 130 78 C136 72 138 66 137 58 C150 80 148 104 140 120 C130 144 108 154 80 154 Z'
    ma = ('#F2C53D', '#5DC46F', '#4F9BE8', '#A56BEA', '#F0644C')
    trong = ''.join(suong(f'ns{i}', ((x, y, 28, 40),), c, 1, 8) for i, (x, y, c) in enumerate(((34, 92, ma[0]), (74, 40, ma[1]), (122, 88, ma[2]), (106, 136, ma[3]), (50, 138, ma[4]))))
    s = P(d, '#EAF6FF', 0) + cat(d, trong) + P(d, 'none') + P('M80 148 C58 148 46 132 52 114 C58 100 74 94 78 72 C90 88 106 104 106 122 C106 138 96 148 80 148 Z', '#F7FBFF', 3)
    return nho(hao(s, ('#A9D8F5', 9, 7, .85), TR), .88)
def ta_quang():
    """ch.1557: kim ngân tế ti, mảnh như sợi tóc; ch.1483: hào quang màu bạc. Vẽ chùm tơ vàng bạc uốn lượn."""
    r = random.Random(12); t = lambda c, n, w: ''.join(L(f'M{12+r.uniform(-4,6):.0f} {r.uniform(96,146):.0f} C{44+r.uniform(-8,8):.0f} {r.uniform(20,60):.0f} {92+r.uniform(-8,8):.0f} {r.uniform(100,146):.0f} {146+r.uniform(-6,4):.0f} {r.uniform(16,62):.0f}', c, w) for _ in range(n))
    st = r.getstate(); nen = t('#FFD25A', 5, 5) + t('#B9C8E0', 5, 5); r.setstate(st); net = t('#D99A14', 5, 2.2) + t('#7D8CA8', 5, 2.2)
    return nho(f'<filter id="tq" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter><g filter="url(#tq)">{nen}</g>' + net, .94)

_q, _k, _l = ('37 Linh quả', KM.qua), ('41 Khối ngọc / kim', KM.khoi), ('45 Linh hỏa', KM.lua)
DS = [('Chưa có khung', K.nhan, 'Ô Long Đoạt', o_long), ('Chưa có khung', KM.soi_to, 'Tử Vân Đấu', tu_van), ('Chưa có khung', K.nhan, 'Ngũ Long Trát', ngu_long), ('Ấn', K.an, 'Hóa Long Tỳ', hoa_long), ('Thuẫn', K.thuan, 'Quy Xác Pháp Khí', quy_xac),
      ('52 Lâu các', KM.nha, 'Thiên Cơ Phủ', thien_co), ('52 Lâu các', KM.nha, 'Tẩy Linh Trì', tay_linh), (*_k, 'Dị Ma Kim', di_ma), (*_k, 'Hồn Thạch', hon_thach), ('43 Linh dịch', KM.dich, 'Côn Bằng Chân Huyết', con_bang), (*_k, 'Vạn Niên Huyền Ngọc', huyen_ngoc), ('Tên', K.cung, 'Kim Lôi Trúc Tiểu Tiễn', tieu_tien),
      (*_q, 'Long Lân Quả', long_lan), (*_q, 'Chi Long Quả', chi_long), (*_q, 'Thanh La Quả', thanh_la), (*_q, 'Hồng La Quả', hong_la), (*_q, 'Huyết Nha Mễ', huyet_nha), ('35 Linh thảo', KM.co, 'Thực Độc Thảo', thuc_doc), ('35 Linh thảo', KM.co, 'Huyền Thiên Tiên Đằng', tien_dang), ('38 Linh thụ / mộc', KM.cay, 'Thiên Lôi Trúc', thien_loi),
      ('36 Linh hoa', KM.hoa, 'Hoa Lam Cổ Bảo', hoa_lam), ('45 Linh hỏa', KM.lua, 'Hỗn Độn Nhị Khí', nhi_khi), (*_l, 'Tử La Cực Hỏa', tu_la), (*_l, 'Ngũ Sắc Hàn Diễm', ngu_sac), ('42 Sợi tơ', KM.soi_to, 'Linh Tuyền Tà Quang', ta_quang)]
if __name__ == '__main__':
    k = 1.2
    xuat('hang-b5', G(''.join(o(10 + i % 7 * 192, 10 + i // 7 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(1362*k), round(842*k))
