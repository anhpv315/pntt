"""Hạng A trên khung mới 34-55: 23 món đan, dược, khoáng, dịch, phù, lửa, lôi, sách, lệnh, túi. ch. = số file data/chapters, đã mở chương gốc; DB ch. = từ dữ liệu trích, chưa mở. Chạy: python3 hang_a2.py -> hang-a2.png"""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b1 import loi
from hang_b2 import doi, bo, suong, cong, day, giao
from khung_moi import cat, tron, vien, la

def tran_ma():
    """Không phải ổ khóa. ch.1839: "hộp gỗ trắng, bên ngoài khắc khảm đủ loại ký hiệu màu vàng màu bạc"; bên trong là không gian giam giữ. Ký hiệu là nét giả."""
    tr, ph, nap = 'M14 62 L80 86 V150 L14 122 Z', 'M80 86 L146 62 V122 L80 150 Z', 'M14 62 L80 40 L146 62 L80 86 Z'
    s = P(tr, '#F3EDDD') + P(ph, '#D8CEB6') + P(nap, '#FBF7EB') + L('M14 78 L80 102 L146 78', NET, 3)
    n = lambda i, x, y, k, c, sk: G(L(__import__('mau_han_lap').PHU[i], c, 2.3), f'translate({x} {y}) skewY({sk}) scale({k})')
    kh = ''.join(n(*v) for v in ((0, 32, 101, 1.5, '#D39A1E', 21), (2, 50, 108, 1.5, '#7F8EA6', 21), (3, 67, 115, 1.5, '#D39A1E', 21), (1, 94, 115, 1.5, '#6F7E98', -21), (0, 111, 108, 1.5, '#C08A14', -21), (2, 129, 101, 1.5, '#6F7E98', -21), (3, 56, 63, 1.3, '#7F8EA6', 0), (1, 80, 62, 1.5, '#D39A1E', 0), (2, 104, 63, 1.3, '#7F8EA6', 0)))
    return nho(hao(s + kh, ('#E9C870', 8, 6, .75), ('#FFFFFF', 3, 3, 1)), .9)
def dich(binh, giot, sang, sang2='#FFFFFF'):
    m = Mau(binh[0], binh[1], giot); return nho(hao(KM.dich(m), (sang, 8, 6, .75), (sang2, 3, 3, 1)), .9)
def than_nhu():
    """Khung 43. DB ch.1433: chứa trong thủy trì xanh biếc, linh khí dào dạt, ẩn một tầng huyết mang. Màu trắng sữa lấy từ chữ "nhũ", bình là của khung: suy luận."""
    return dich(('#7FB9B0', '#54918A'), '#FFF8EE', '#E77A78')
def linh_dich():
    """Khung 43. ch.487, 550: đựng trong bình nhỏ màu xanh, dùng từng giọt; DB ch.487: chất lỏng trong suốt."""
    return dich(('#5FA8D8', '#3D7FB2'), '#E3F4FD', '#8CCBF0')
def luc_dich():
    """Khung 43. ch.14: giọt chất lỏng xanh biếc to bằng hạt đậu trong Chưởng Thiên Bình, chiếu thành bình thành một mảng xanh. Bình cùng tông Chưởng Thiên Bình đã duyệt."""
    return dich(('#5DB455', '#357F3C'), '#2FD07A', '#58D66B', '#E9FFD9')
def hoang_long():
    """Khung 34. Truyện không tả hình đan (ch.27, 137, 290 chỉ nói công dụng và bình xanh). Màu vàng: suy luận từ tên."""
    return nho(hao(KM.dan(Mau('#EDBF45', '#C08F26', '#8A5F14')), ('#FFD25A', 6, 5, .6)), .92)
def bo_thien():
    """Khung 34, một viên lớn. ch.473, 486: hào quang ngũ sắc, cùng màu với viên châu ngũ sắc; DB ch.504: ngũ sắc ẩn hiện bên trong."""
    ma = ('#F2C53D', '#5DC46F', '#4F9BE8', '#F0644C', '#F4F1E8'); b = tron(80, 80, 46)
    trong = suong('bt', ((56, 60, 28, 26),), ma[0], 1, 7) + suong('bt2', ((104, 58, 28, 26),), ma[1], 1, 7) + suong('bt3', ((108, 100, 28, 28),), ma[2], 1, 7) + suong('bt4', ((64, 108, 30, 26),), ma[3], 1, 7)
    quang = ''.join(suong(f'bq{i}', ((80 + 34*math.cos(math.radians(a)), 80 + 34*math.sin(math.radians(a)), 26, 26),), c, .5, 9) for i, (a, c) in enumerate(((-140, ma[0]), (-55, ma[1]), (25, ma[2]), (105, ma[3]))))
    return nho(quang + C(80, 80, 46, '#FFF8E6', 0) + cat(b, trong) + P(KM.xoay(75, 78, 20, 200, 1, 1.4), 'none', 4.4, '#FFFFFF') + C(80, 80, 46, 'none'), .92)
def truc_co():
    """Khung 34. ch.168: hai khối Trúc Cơ Đan màu lam; ch.212: hơn hai chục viên màu lam lấp lánh. Vẽ hai viên."""
    m = Mau('#4C93DC', '#2F68AC', '#D6EBFF')
    return nho(hao(vien(m, 116, 54, 24) + vien(m, 64, 100, 40, True), ('#6DB4FF', 7, 6, .7), ('#FFFFFF', 3, 2.5, .9)), .92)
def nguyet_quang():
    """ch.194: viên đá to bằng quả trứng gà, ánh sáng trắng hòa nhã; DB ch.604: có khối mài hình lăng. Vẽ viên trứng để trơn."""
    d = 'M80 26 C108 26 126 66 126 94 C126 120 106 136 80 136 C54 136 34 120 34 94 C34 66 52 26 80 26 Z'
    return nho(hao(P(d, '#FDFDF8') + cat(d, P('M108 30 Q124 96 62 136 H134 V30 Z', '#E2E8EE', 0)) + P(d, 'none'), ('#C3D8F2', 17, 9, .85), ('#FFFDF0', 9, 6, 1)), .82)
def canh_tinh():
    """ch.664: quáng thạch nhỏ bằng hạt hạch đào màu vàng, hào quang chớp động; ch.750: luyện xong bán trong suốt. Vẽ cục quặng thô."""
    v = 'M40 54 L70 26 L108 32 L134 64 L128 104 L96 136 L54 128 L26 92 Z'
    s = P(v, '#F0C243') + P('M70 26 L108 32 L134 64 L92 66 Z', '#FBE08A', 2.8) + P('M134 64 L128 104 L96 136 L92 66 Z', '#B98620', 2.8) + P('M92 66 L96 136 L54 128 L58 84 Z', '#D9A52E', 2.8) + P('M40 54 L70 26 L92 66 L58 84 Z', '#F6D163', 2.8) + P(v, 'none')
    return nho(hao(s, ('#FFC21F', 12, 7, .8), ('#FFF6CF', 4, 3, 1)), .86)
def na_di():
    """Khung 50. ch.267: lệnh bài màu xanh lam lấp lánh, ánh sáng trong suốt nhàn nhạt, hoa văn cổ mộc mạc và chữ cổ ở mặt trên. Chữ là nét giả, thay hình thoi và tua của khung."""
    m = Mau('#4A8FD0', '#2F67A4', '#A9D6F8'); s = KM.lenh(m); s = s[:s.index(P('M80 60 L94 78 L80 96 L66 78 Z', m.p, 3))]
    return nho(hao(s + C(80, 34, 5, m.p, 3) + phu(((0, 80, 66, 1.9), (2, 80, 89, 1.9), (3, 62, 77, 1.2), (3, 98, 77, 1.2)), '#EAF6FF', 2.2), ('#6FB9F5', 9, 6, .75), ('#FFFFFF', 3, 3, 1)), .9)
def linh_chuc():
    """ch.798: gốc linh thảo xanh mướt, lá bầu dục cỡ ngón tay cái; trên cao nhất bốn quả hỏa hồng, trên nhỏ dưới to, đỉnh lóe hồng quang như ngọn nến đỏ."""
    la_ = lambda x, y, a, d=26: G(P(f'M0 0 C-10 -5 -10 {-d+4} 0 {-d} C10 {-d+4} 10 -5 0 0 Z', '#4FAE5C', 3), f'translate({x} {y}) rotate({a})')
    q = lambda x, y, k: G(hao(P('M0 -26 C5 -12 15 -4 15 8 A15 14 0 0 1 -15 8 C-15 -4 -5 -12 0 -26 Z', '#E8452F') + cat('M0 -26 C5 -12 15 -4 15 8 A15 14 0 0 1 -15 8 C-15 -4 -5 -12 0 -26 Z', P('M7 -20 Q12 10 -6 24 H20 V-20 Z', '#B52A20', 0)), ('#FF6A4A', 3, 3, .8)) + P('M0 -20 C-6 -27 -4 -33 0 -40 C4 -33 6 -27 0 -20 Z', '#FFD36A', 2.2, '#C8401F'), f'translate({x} {y}) scale({k})')
    than = KM.day('M80 150 C82 116 78 96 80 70 M80 96 C68 88 56 82 48 70 M80 92 C94 84 106 80 112 68 M80 80 V52', '#3B8A48', 3)
    return nho(than + ''.join(la_(*v) for v in ((80, 132, -66), (80, 128, 64), (80, 116, -74), (80, 112, 72), (66, 86, -100), (96, 84, 100), (78, 146, -88, 24), (82, 146, 88, 24))) + q(42, 62, .82) + q(118, 60, .82) + q(66, 42, .82) + q(95, 40, .82), .96)
def tinh_lien():
    """ch.2096: linh liên cao hơn một xích, thân trong suốt như thủy tinh, bên trong chằng chịt tơ máu nối tới hoa; ch.2097: hoa nở màu thịt hồng lớn tầm cái đĩa."""
    H, D = '#F7B9A8', '#EC9484'
    than = L('M80 86 C76 112 86 130 78 156', '#7FA8B8', 13) + L('M80 86 C76 112 86 130 78 156', '#E9F6FA', 8.5) + L('M79 88 C74 108 88 124 77 154 M81 90 C86 108 76 130 82 152', '#D2414A', 1.6)
    canh = lambda a, d, w, f: G(P(f'M0 0 C{-w} {-d*.3:.0f} {-w} {-d*.75:.0f} 0 {-d} C{w} {-d*.75:.0f} {w} {-d*.3:.0f} 0 0 Z', f, 3.2), f'translate(80 88) rotate({a})')
    hoa = ''.join(canh(a, d, w, f) for a, d, w, f in ((-34, 66, 17, D), (34, 66, 17, D), (0, 72, 18, D), (-62, 62, 16, H), (62, 62, 16, H), (-20, 58, 17, H), (20, 58, 17, H), (-88, 54, 13, D), (88, 54, 13, D), (0, 46, 16, '#FCD6C8')))
    return nho(hao(than + hoa + P('M58 88 Q80 100 102 88 Q92 78 80 80 Q68 78 58 88 Z', D, 3), ('#FFB3A6', 8, 6, .7), ('#FFFFFF', 3, 3, 1)), .92)
def duong_hon():
    """ch.486: đoạn rễ to bằng lóng tay; DB ch.509: khắc thành hạt châu đen thui; ch.484: ký gửi hồn phách, bảo vệ thần trí. Vẽ đoạn rễ gỗ đen; dáng rễ và quầng lam nhạt: suy luận."""
    c, t, n = '#3E3A44', '#26232B', '#8C7A66'
    re_ = ''.join(L(d, NET, w + 6) + L(d, c, w) for d, w in (('M52 104 C36 106 26 118 14 118', 5), ('M66 112 C60 128 46 134 42 150', 5), ('M98 66 C112 78 124 76 138 88', 5), ('M88 96 C98 112 114 114 120 130', 4)))
    than = 'M28 96 C46 84 60 74 72 56 C82 42 98 30 116 22 L138 48 C122 56 112 68 104 82 C92 102 70 116 48 122 C34 118 28 108 28 96 Z'
    s = re_ + P(than, c) + cat(than, P('M138 48 C122 56 112 68 104 82 C92 102 70 116 48 122 L52 112 C76 100 88 86 98 68 C106 56 118 46 130 38 Z', t, 0) + L('M44 98 C64 88 78 72 88 56 M58 104 C74 94 88 78 98 62', '#66606E', 2.6)) + P(than, 'none') + G(E(0, 0, 17, 10, n) + E(0, 0, 9, 5, 'none', 2, '#5C4C3C'), 'translate(127 35) rotate(50)')
    return nho(hao(s, ('#8FB4E0', 9, 7, .75), ('#E8F2FF', 3, 3, .9)), .92)
def linh_sam():
    """Khung 39. ch.437, 1194: bản thể là củ sâm trốn trong hốc đá, hóa thân là thỏ trắng mắt đỏ lửa. Truyện không tả hình củ sâm nên giữ dáng và màu của khung: suy luận."""
    m = Mau('#F3DDB0', '#4FA35E', '#D2564A'); s = KM.sam(m)
    return nho(hao(s, ('#F2CF7A', 7, 6, .75), ('#FFFDF0', 3, 3, 1)), .92)
def nghe_thuong():
    """ch.389: lá cuốn thành hình trụ, mỗi trăm năm giăng một lá, toàn thân tản ánh sáng trắng mờ rực rỡ; quang hoa đổi theo màu nơi mọc; trồng trên san hô. Vẽ mấy lá đã giăng, ánh nhiều màu nhạt."""
    V = '#7FA0A8'
    la_ = lambda d, f: P(d, f, 3.2)
    tru = la_('M66 134 C60 96 62 56 70 20 Q80 10 90 20 C98 56 100 96 94 134 Z', '#F4FBF7') + L('M80 16 C74 56 74 96 78 132 M88 24 C84 60 90 100 86 132', V, 2.6) + E(80, 19, 9, 5, '#CFE8E0', 2.6)
    gi = la_('M68 134 C50 104 34 92 10 88 C26 68 56 80 74 122 Z', '#F9D3DC') + la_('M92 134 C110 104 126 92 150 88 C134 68 104 80 86 122 Z', '#CFE0FA') + la_('M70 112 C54 84 46 66 26 48 C52 44 70 70 76 102 Z', '#FCEBC2') + la_('M90 112 C106 84 114 66 134 48 C108 44 90 70 84 102 Z', '#D5F1D3')
    sh = P('M34 150 C36 138 44 140 46 128 C52 128 54 138 60 138 C64 128 72 130 78 138 C86 128 94 130 98 138 C104 138 108 126 114 128 C116 140 124 138 128 150 Z', '#E9877A')
    return nho(hao(gi + tru + sh, ('#D9C6F5', 10, 7, .7), ('#FFFFFF', 5, 4, 1)), .9)
def kim_loi_truc():
    """ch.404: vạn năm, cao khoảng một thước, cả thân xanh biếc, một tầng hào quang nhàn nhạt; ch.406: phóng lôi điện màu vàng nhạt. Khung 38 là cây tán tròn nên dựng dáng trúc."""
    X, T, N = '#4DAE77', '#2C7D53', '#BFE8B8'
    def than(x, w, dot):
        s = ''
        for a, b in zip(dot, dot[1:]): s += P(f'M{x-w} {a} Q{x-w+2.4} {(a+b)/2} {x-w} {b} H{x+w} Q{x+w-2.4} {(a+b)/2} {x+w} {a} Z', X, 3.2) + P(f'M{x+w*.25:.1f} {a} H{x+w} Q{x+w-2.4} {(a+b)/2} {x+w} {b} H{x+w*.25:.1f} Z', T, 0) + R(x-w-2, a-2.5, 2*w+4, 5, N, 2.5, 2.4)
        return s
    ch = lambda x, y, g, k=1: ''.join(la(x, y, g + a, 30*k, 6*k, '#5FBE7F', False) for a in (-28, 4, 34))
    s = ch(66, 60, -72) + ch(66, 34, -40, .9) + than(66, 10, (12, 38, 66, 96, 126, 152)) + than(100, 7.5, (52, 74, 98, 124, 152)) + ch(110, 74, 62, .95) + ch(100, 50, 26, .9) + ch(76, 96, 74, .8)
    return nho(hao(s, ('#9BE3B4', 6, 6, .7), ('#FFFDE0', 3, 3, 1)) + loi(((48, 74, 26, 104, 2.8), (52, 118, 34, 146, 2.6), (116, 98, 138, 122, 2.8), (84, 24, 106, 10, 2.6)), 41, '#FFD02E', '#B98200'), .92)
def kien_lam():
    """Khung 45. ch.467 (DB), 481: lửa màu lam tỏa hàn khí; DB ch.481: ngưng thành đoàn lam quang có băng châu lam lơ lửng bên trong."""
    s = KM.lua(Mau('#2F7FE0', '#7CC4FA', '#E3F6FF')) + hao(C(80, 126, 12, '#5FB4F5', 3), ('#FFFFFF', 3, 2.5, 1)) + P('M74 121 L80 117 L86 121 L83 128 H77 Z', '#CFEBFF', 0)
    return nho(hao(s, ('#59AEFF', 9, 7, .75), ('#E6F6FF', 3, 3, 1)), .88)
def ich_ta():
    """Khung 46. ch.419: thần lôi màu vàng nhạt, điện hồ; ch.739 (DB): hội tụ thành quang cầu vàng lớn bằng nắm tay."""
    s = C(80, 80, 40, '#F2B51E', 0) + KM.toa(Mau(p='#FFFBE0'), random.Random(4), 7, 3, 38, day=2.6) + C(80, 80, 40, 'none', 3.4)
    ds = [(80 + 45*math.sin(g), 80 - 45*math.cos(g), 80 + (71 + 6*(i % 2))*math.sin(g + .12), 80 - (71 + 6*(i % 2))*math.cos(g + .12), 3) for i, g in enumerate(math.radians(a) for a in range(0, 360, 45))]
    return nho(hao(s, ('#FFC21F', 9, 7, .8), ('#FFF4C0', 3, 3, 1)) + loi(ds, 37, '#FFD02E', '#B98200'), .94)
def ngoc_thu():
    """Không phải cuốn sách mà là từng trang rời. ch.1594: trang giấy ngọc trắng ngà, ẩn hiện nhiều văn tự màu bạc; ch.1985: ngoại trang lập lòe ngân quang, khắc chi chít ngân sắc phù văn. Văn tự là nét giả."""
    t = 'M36 20 Q80 10 126 18 Q120 78 128 140 Q82 150 34 142 Q42 80 36 20 Z'
    s = P(t, '#FBF6E6') + cat(t, P('M108 10 Q104 80 112 152 H140 V10 Z', '#E6DDC3', 0)) + P(t, 'none')
    r = random.Random(3); v = ''.join(phu(((r.randrange(4), x, y, 1.15),), '#8495AE', 2.3) for x in (56, 73, 90, 107) for y in (40, 60, 80, 100, 120))
    return nho(hao(G(s + v, 'rotate(6 80 80)'), ('#C2CFE2', 9, 6, .85), ('#FFFFFF', 4, 3, 1)), .88)
def la_phu(giay, vien_, net, sang, sang2='#FFFFFF', trong=None):   # khung 44, bộ nét phù giả của khung hoặc hình riêng
    m = Mau(giay, giay, vien_); s = KM.phu(m); n = L('M68 36 Q74 26 80 36 Q86 46 92 36 M80 46 Q62 54 80 62 Q98 70 80 78 Q62 86 80 94 Q98 102 80 110 V130 M66 122 Q66 132 74 130 M94 122 Q94 132 86 130', NET, 4)
    assert n in s; s = s.replace(n, L('M68 36 Q74 26 80 36 Q86 46 92 36 M80 46 Q62 54 80 62 Q98 70 80 78 Q62 86 80 94 Q98 102 80 110 V130 M66 122 Q66 132 74 130 M94 122 Q94 132 86 130', net, 4) if trong is None else trong)
    return nho(hao(s, (sang, 9, 6, .8), (sang2, 3, 3, 1)), .88)
def hang_linh():
    """Khung 44. DB ch.818: huyết phù, trên mặt có huyết giao đỏ di chuyển; DB ch.954: phù đỏ như lửa, hỏa diễm hóa hồng giao lúc ẩn lúc hiện. Giao vẽ giản nét như Thanh Giao Kỳ."""
    g = giao([(70, 124), (90, 114), (90, 98), (70, 88), (66, 70), (84, 56), (80, 42)], 5, (-24, .9), ('M90 106 L99 110', 'M66 80 L58 84'), '#6B0F12', '#FFC24A')
    return la_phu('#D93A2B', '#FFB24A', '', '#FF5A3A', '#FFD9B0', g)
def van_ly():
    """Không phải giấy phù: DB ch.1114, 1314: phù triện chế bằng ngọc, hai nửa cảm ứng nhau; ch.1206: nửa khối bạch huỳnh ngọc phù; ch.1314: hiện ra một hàng văn tự. Vẽ hai nửa tách nhau."""
    r = [(80, 14), (74, 34), (86, 52), (75, 72), (87, 92), (76, 112), (82, 146)]; duong_ = ' L'.join(f'{x} {y}' for x, y in r)
    trai, phai = f'M{duong_} L52 146 Q40 146 40 134 V26 Q40 14 52 14 Z', f'M{duong_} L108 146 Q120 146 120 134 V26 Q120 14 108 14 Z'
    v = lambda x, c: phu(tuple((i, x, y, 1.35) for i, y in ((0, 42), (2, 68), (3, 92), (1, 118))), c, 2.3)
    a, b = G(P(trai, '#F2F7F0') + v(58, '#5FA58C'), 'translate(-13 4) rotate(-5 60 80)'), G(P(phai, '#DDE9DF') + v(103, '#5FA58C'), 'translate(13 -4) rotate(5 100 80)')
    return nho(hao(a, ('#BFE6D2', 8, 6, .85), ('#FFFFFF', 3, 3, 1)) + hao(b, ('#BFE6D2', 8, 6, .85), ('#FFFFFF', 3, 3, 1)), .88)
def thai_nhat():
    """Khung 44. ch.1280: phù màu tím, bề mặt lấp lánh như kim loại, nhiều ngân văn nhỏ; ch.1432: tỏa vô số phù văn bạc."""
    v = phu(tuple((i % 4, 80 + (-13 if i % 2 else 13)*(i not in (0, 7)), 36 + i*12.6, 1.25) for i in range(8)), '#EEF2FA', 2.2)
    ngoai = phu(((0, 16, 44, 1.5), (2, 20, 100, 1.3), (3, 142, 60, 1.5), (1, 140, 116, 1.4)), '#97A3BC', 2.4)
    return la_phu('#7B4FC0', '#C9B4F0', '', '#9A63F0', '#E8DCFF', v) + ngoai
def tui_thu():
    """Khung 53. ch.420, 438: túi thả ra mấy ngàn Phệ Kim Trùng hợp thành mây vàng; ch.467: túi của Cực Âm màu đen; DB ch.1043: túi đen nhạt. Màu túi Hàn Lập không tả, lấy đen nhạt; vài chấm vàng là đàn trùng."""
    r = random.Random(6); tr = ''.join(E(round(80 + r.uniform(-52, 52), 1), round(16 + r.uniform(-12, 13), 1), 3.1, 2.1, '#F2BE36', 1.3, '#7A5210') for _ in range(20))
    return nho(suong('tlt', ((80, 16, 56, 14),), '#FFD25A', .75, 6) + G(hao(KM.tui(Mau('#5A5C6B', '#3E404D', '#C9A24E')), ('#A6AAC2', 7, 6, .7)), 'translate(12 26) scale(.85)') + tr, .94)

DS = [('51 Xích khóa', KM.khoa, 'Trấn Ma Tỏa', tran_ma), ('43 Linh dịch', KM.dich, 'Minh Hà thần nhũ', than_nhu), ('43 Linh dịch', KM.dich, 'Vạn Niên Linh Dịch', linh_dich), ('43 Linh dịch', KM.dich, 'Lục dịch', luc_dich),
      ('34 Đan dược', KM.dan, 'Hoàng Long Đan', hoang_long), ('34 Đan dược', KM.dan, 'Bổ Thiên Đan', bo_thien), ('34 Đan dược', KM.dan, 'Trúc Cơ Đan', truc_co), ('41 Khối ngọc / kim', KM.khoi, 'Nguyệt Quang Thạch', nguyet_quang),
      ('41 Khối ngọc / kim', KM.khoi, 'Canh Tinh', canh_tinh), ('50 Lệnh bài', KM.lenh, 'Đại Na Di Lệnh', na_di), ('37 Linh quả', KM.qua, 'Linh Chúc Quả', linh_chuc), ('36 Linh hoa', KM.hoa, 'Tịnh Linh Liên', tinh_lien),
      ('38 Linh thụ / mộc', KM.cay, 'Dưỡng Hồn Mộc', duong_hon), ('39 Linh sâm', KM.sam, 'Cửu Khúc Linh Sâm', linh_sam), ('35 Linh thảo', KM.co, 'Nghê Thường Thảo', nghe_thuong), ('38 Linh thụ / mộc', KM.cay, 'Kim Lôi Trúc', kim_loi_truc),
      ('45 Linh hỏa', KM.lua, 'Kiền Lam Băng Diễm', kien_lam), ('46 Lôi cầu', KM.loi_cau, 'Ích Tà Thần Lôi', ich_ta), ('49 Sách', KM.sach, 'Kim Khuyết Ngọc Thư', ngoc_thu), ('44 Phù lục', KM.phu, 'Hàng Linh Phù', hang_linh),
      ('44 Phù lục', KM.phu, 'Vạn Lý Phù', van_ly), ('44 Phù lục', KM.phu, 'Thái Nhất Hóa Thanh Phù', thai_nhat), ('53 Túi', KM.tui, 'Túi linh thú', tui_thu)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-a2', G(''.join(o(10 + i % 6 * 192, 10 + i // 6 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(1170*k), round(842*k))
