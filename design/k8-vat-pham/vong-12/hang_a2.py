"""Hạng A trên khung mới 34-55: 23 món đan, dược, khoáng, dịch, phù, lửa, lôi, sách, lệnh, túi. ch. = số file data/chapters, đã mở chương gốc; DB ch. = từ dữ liệu trích, chưa mở. Chạy: python3 hang_a2.py -> hang-a2.png"""
import math, random
import khung_vat as K, khung_moi as KM, mau_han_lap as MHL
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
def linh_dich(kieu='A'):
    """Khung 43. ch.487, 550: đựng trong bình nhỏ màu xanh, dùng từng giọt; DB ch.487: chất lỏng trong suốt. User 2026-12-30: bình xanh trắng ngả lục."""
    b, t = {'A': ('#CFEBDC', '#9CCDB6'), 'B': ('#E4F4EA', '#B9DDCA'), 'C': ('#B4DFC8', '#80BC9E')}[kieu]
    return dich((b, t), '#EFFAF8', '#A9DEC6')
def luc_dich(kieu='A'):
    """ch.14: giọt chất lỏng xanh biếc to bằng hạt đậu trong Chưởng Thiên Bình. User 2026-12-30: dùng nguyên Chưởng Thiên Bình đã duyệt; giọt trắng pha hoặc phớt xanh lá."""
    m = Mau(p={'A': '#CDEFBE', 'B': '#EAF9E2', 'C': '#DDF4D2'}[kieu]); g = lambda *v: hao(KM.giot_dich(m, *v), ('#8FDD78', 6, 5, .8), ('#FFFFFF', 2, 2, 1))
    if kieu == 'C': return G(MHL.chuong_thien_binh(), 'translate(38 4) scale(.8)') + g(26, 118, .56) + g(20, 72, .3) + g(48, 48, .2)
    return G(MHL.chuong_thien_binh(False), 'translate(98 56) rotate(-68) scale(-.86 .86) translate(-80 -84)') + g(38, 124, .62) + g(14, 92, .27) + g(36, 78, .2)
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
def nguyet_quang(kieu='A'):
    """Khung 41, giữ nguyên khối (user 2026-12-30). ch.194: to bằng quả trứng gà, ánh sáng trắng hòa nhã."""
    m = {'A': Mau('#F6F8FA', '#CBD5E0', '#FFFFFF'), 'B': Mau('#FBF8EC', '#DAD5C2', '#FFFFFF'), 'C': Mau('#E6EEF8', '#B3C4DA', '#FAFDFF')}[kieu]
    return nho(hao(KM.khoi(m), ('#FFF6DC' if kieu == 'B' else '#C3D8F2', 14, 8, .9), ('#FFFFFF', 7, 5, 1)), .8)
def canh_tinh(kieu='A'):
    """Khung 41, giữ nguyên khối (user 2026-12-30). ch.664: quáng thạch nhỏ bằng hạt hạch đào màu vàng, hào quang chớp động; ch.750: luyện xong bán trong suốt."""
    m = {'A': Mau('#EFBE3C', '#B98620', '#FBE08A'), 'B': Mau('#F6D264', '#D0A032', '#FFF0B4'), 'C': Mau('#D9A02C', '#96681A', '#F3C95C')}[kieu]
    return nho(hao(KM.khoi(m), ('#FFC21F', 11, 7, .8), ('#FFF6CF', 4, 3, 1)), .84)
def na_di():
    """Khung 50. ch.267: lệnh bài màu xanh lam lấp lánh, ánh sáng trong suốt nhàn nhạt, hoa văn cổ mộc mạc và chữ cổ ở mặt trên. Chữ là nét giả, thay hình thoi và tua của khung."""
    m = Mau('#4A8FD0', '#2F67A4', '#A9D6F8'); s = KM.lenh(m); s = s[:s.index(P('M80 60 L94 78 L80 96 L66 78 Z', m.p, 3))]
    return nho(hao(s + C(80, 34, 5, m.p, 3) + phu(((0, 80, 66, 1.9), (2, 80, 89, 1.9), (3, 62, 77, 1.2), (3, 98, 77, 1.2)), '#EAF6FF', 2.2), ('#6FB9F5', 9, 6, .75), ('#FFFFFF', 3, 3, 1)), .9)
def linh_chuc(kieu='A'):
    """Khung 37 tô đỏ, lá xanh (user 2026-12-30: là quả, không phải cây). ch.798: "loại quả này toàn thân màu hỏa hồng, trên nhỏ dưới to, trên đỉnh lóe ra hồng quang yếu ớt giống như phần bốc cháy trên cây nến đỏ": chỗ lóe sáng là đỉnh QUẢ."""
    m = Mau('#E8432E', '#B32A20', '#4FAE5C'); lua_ = lambda x, y, k: G(suong('lcq', ((0, -4, 15, 17),), '#FF7A4A', .8, 6) + P('M0 8 C-9 0 -7 -9 0 -20 C7 -9 9 0 0 8 Z', '#FFC24A', 2.4, '#D8431F') + P('M0 6 C-4 1 -3 -4 0 -10 C3 -4 4 1 0 6 Z', '#FFF3C4', 0), f'translate({x} {y}) scale({k})')
    if kieu == 'A': s = KM.qua(m).replace(L('M80 54 Q78 34 88 14', NET, 6), '') + lua_(80, 40, 1.25)
    else:
        d = 'M80 30 C90 50 134 66 134 102 C132 132 104 146 80 142 C56 146 28 132 26 102 C26 66 70 50 80 30 Z' if kieu == 'B' else 'M80 26 C94 40 116 72 118 108 C116 132 100 144 80 142 C60 144 44 132 42 108 C44 72 66 40 80 26 Z'
        s = L('M80 140 V156', NET, 6) + P(d, m.c, 0) + cat(d, P('M80 26 C112 60 118 118 74 148 H140 V26 Z', m.t, 0)) + P(d, 'none') + la(82, 146, 74, 46, 11, m.p) + la(78, 146, -74, 46, 11, m.p) + lua_(80, 26, 1.15)
    return nho(hao(s, ('#FF6A4A', 7, 6, .65), ('#FFFFFF', 2, 2, .9)), .88)
def tinh_lien():
    """ch.2096: linh liên cao hơn một xích, thân trong suốt như thủy tinh, bên trong chằng chịt tơ máu nối tới hoa; ch.2097: hoa nở màu thịt hồng lớn tầm cái đĩa."""
    H, D = '#F7B9A8', '#EC9484'
    than = L('M80 86 C76 112 86 130 78 156', '#7FA8B8', 13) + L('M80 86 C76 112 86 130 78 156', '#E9F6FA', 8.5) + L('M79 88 C74 108 88 124 77 154 M81 90 C86 108 76 130 82 152', '#D2414A', 1.6)
    canh = lambda a, d, w, f: G(P(f'M0 0 C{-w} {-d*.3:.0f} {-w} {-d*.75:.0f} 0 {-d} C{w} {-d*.75:.0f} {w} {-d*.3:.0f} 0 0 Z', f, 3.2), f'translate(80 88) rotate({a})')
    hoa = ''.join(canh(a, d, w, f) for a, d, w, f in ((-34, 66, 17, D), (34, 66, 17, D), (0, 72, 18, D), (-62, 62, 16, H), (62, 62, 16, H), (-20, 58, 17, H), (20, 58, 17, H), (-88, 54, 13, D), (88, 54, 13, D), (0, 46, 16, '#FCD6C8')))
    return nho(hao(than + hoa + P('M58 88 Q80 100 102 88 Q92 78 80 80 Q68 78 58 88 Z', D, 3), ('#FFB3A6', 8, 6, .7), ('#FFFFFF', 3, 3, 1)), .92)
def duong_hon(kieu='A'):
    """ch.486: đoạn rễ to bằng lóng tay; DB ch.509: khắc thành hạt châu đen thui; ch.484: ký gửi hồn phách, bảo vệ thần trí. Vẽ đoạn rễ gỗ tối màu; dáng rễ và quầng lam nhạt: suy luận."""
    c, t, n, s_ = {'A': ('#5A3F2E', '#3A271C', '#B08A5E', '#7E5C44'), 'B': ('#6E4E36', '#4A3222', '#C09A6A', '#94704F'), 'C': ('#46322A', '#2B1D18', '#94704F', '#69503F')}[kieu]   # gỗ tối (user 2026-12-30)
    re_ = ''.join(L(d, NET, w + 6) + L(d, c, w) for d, w in (('M52 104 C36 106 26 118 14 118', 5), ('M66 112 C60 128 46 134 42 150', 5), ('M98 66 C112 78 124 76 138 88', 5), ('M88 96 C98 112 114 114 120 130', 4)))
    than = 'M28 96 C46 84 60 74 72 56 C82 42 98 30 116 22 L138 48 C122 56 112 68 104 82 C92 102 70 116 48 122 C34 118 28 108 28 96 Z'
    s = re_ + P(than, c) + cat(than, P('M138 48 C122 56 112 68 104 82 C92 102 70 116 48 122 L52 112 C76 100 88 86 98 68 C106 56 118 46 130 38 Z', t, 0) + L('M44 98 C64 88 78 72 88 56 M58 104 C74 94 88 78 98 62', s_, 2.6)) + P(than, 'none') + G(E(0, 0, 17, 10, n) + E(0, 0, 9, 5, 'none', 2, '#5C4C3C'), 'translate(127 35) rotate(50)')
    return nho(hao(s, ('#8FB4E0', 9, 7, .75), ('#E8F2FF', 3, 3, .9)), .92)
def linh_sam(kieu='A'):
    """Khung 39. ch.437, 1194: bản thể là củ sâm trốn trong hốc đá, hóa thân là thỏ trắng mắt đỏ lửa. Truyện không tả hình củ sâm; thân trắng theo ý user 2026-12-30."""
    m = {'A': Mau('#FFFFFF', '#4FA35E', '#D2564A'), 'B': Mau('#FAF7EE', '#4FA35E', '#D2564A'), 'C': Mau('#F3F6FA', '#5FA98C', '#D2564A')}[kieu]; s = KM.sam(m)
    v = L('M62 58 Q78 64 96 58 M62 72 Q74 77 86 73 M72 88 Q84 92 96 87', m.p, 3.2); assert v in s
    s = s.replace(v, L('M62 58 Q78 64 96 58 M62 72 Q74 77 86 73 M72 88 Q84 92 96 87', {'A': '#C9CDD4', 'B': '#D8CDB4', 'C': '#B4C2D2'}[kieu], 3.2))
    return nho(hao(s, ({'A': '#F2CF7A', 'B': '#F2CF7A', 'C': '#BFD6F0'}[kieu], 8, 6, .85), ('#FFFFFF', 3, 3, 1)), .92)
def nghe_thuong(kieu='A'):
    """Khung 35 tô lại màu (user 2026-12-30). ch.389: toàn thân tản ánh sáng trắng mờ rực rỡ, quang hoa đổi theo màu nơi mọc; lá cuốn hình trụ không vẽ vì giữ khung."""
    m = {'A': Mau('#F3FAF5', '#C4DED2', '#F6C9D6'), 'B': Mau('#E3F4EA', '#A5D2BC', '#FCE3A6'), 'C': Mau('#F1ECFB', '#C9BDE8', '#BFE3F5')}[kieu]
    q = ('#F7B8CC', '#A9D3FA') if kieu == 'A' else ('#FBE08A', '#9BE3C4') if kieu == 'B' else ('#C9A8F5', '#A8DDF7')
    s = KM.co(m); nen = suong('ntt1', ((52, 80, 44, 56),), q[0], .6, 13) + suong('ntt2', ((108, 84, 44, 56),), q[1], .6, 13)
    return nho(nen + hao(s, ('#FFFFFF', 5, 4, 1)), .9)
def kim_loi_truc(kieu='A'):
    """ch.404: vạn năm, cao khoảng một thước, cả thân xanh biếc, một tầng hào quang nhàn nhạt; ch.406: phóng lôi điện màu vàng nhạt.
    User 2026-12-30: thân mảnh, dài, hai thân chụm gốc nghiêng rất nhẹ sang hai bên, lá thon dài."""
    X, T, N = '#4DAE77', '#2C7D53', '#BFE8B8'; w, g = {'A': (5.5, 6), 'B': (4.6, 8), 'C': (6.4, 5)}[kieu]
    def than(cao, n):
        s = ''; h = cao / n
        for i in range(n):
            a = -h*(i + 1); s += R(-w, a, 2*w, h, X, 1.5, 2.8) + R(w*.2, a + 1.5, w*.8 - 1, h - 3, T, 0, 0)
        return s + ''.join(R(-w - 1.4, -h*i - 1.8, 2*w + 2.8, 3.6, N, 1.8, 2) for i in range(1, n)) + P(f'M{-w} {-cao} Q0 {-cao-9} {w} {-cao} Z', X, 2.6)
    ch = lambda x, y, gs, d: ''.join(la(x, y, a, d*k, 4.6, '#5FBE7F', False) for a, k in gs)
    trai = G(ch(-w, -112, ((-62, 1), (-98, .8)), 38) + ch(-w, -66, ((-70, .9), (-104, .7)), 38) + ch(w, -134, ((30, .7),), 34) + than(140, 7), f'translate(75 154) rotate({-g})')
    phai = G(ch(w, -96, ((60, 1), (96, .8)), 38) + ch(w, -50, ((66, .85), (100, .7)), 36) + ch(-w, -112, ((-28, .7),), 30) + than(118, 6), f'translate(87 154) rotate({g})')
    return nho(hao(trai + phai, ('#9BE3B4', 6, 6, .7), ('#FFFDE0', 3, 3, 1)) + loi(((38, 112, 18, 138, 2.6), (120, 128, 142, 146, 2.6), (104, 24, 126, 8, 2.4)), 41, '#FFD02E', '#B98200'), .92)
def kien_lam(kieu='A'):
    """Khung 45. ch.481: lửa màu lam tỏa hàn khí. User 2026-12-30: bỏ bớt lớp nhân; ngoài xanh hơi đậm, trong xanh da trời nhạt."""
    a, c = {'A': ('#3F8FDC', '#BFE3FA'), 'B': ('#2F78C8', '#A6D6F7'), 'C': ('#57A3E6', '#D8EFFC')}[kieu]
    s = KM.lua(Mau(a, c, '#ABCDEF')); i = s.index('<path', s.index('<path', s.index('<path') + 1) + 1); s = s[:i]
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
