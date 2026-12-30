"""Hạng C, lô 2: 36 món trên khung 08-56 (đèn, thuẫn, giáp, thuyền, trận bàn, khoáng, tơ, lệnh, tháp). Nguồn từng món ghi ở cột mô tả của DS: ch. = số file data/chapters đã mở; DB ch. = dữ liệu trích; SL = suy luận. Chạy: python3 hang_c2.py -> hang-c2.png"""
import math, random
import khung_vat as K, khung_moi as KM, mau_han_lap as MH
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b1 import vien, loi
from hang_b2 import suong, giao
from hang_b3 import thuan
from khung_moi import cat, tron, la
TR = ('#FFFFFF', 3, 3, 1)
def sang(s, c, k=.9, n=8): return nho(hao(s, (c, n, 6, .75), TR), k)

def hach(x, y, k, m, g=0):   # tinh hạch nhỏ nhiều mặt
    v = 'M-14 -26 L12 -28 L28 -4 L16 24 L-12 27 L-28 2 Z'
    return G(P(v, m.c, 3.4/k) + P('M12 -28 L28 -4 L16 24 L4 4 Z', m.t, 2.4/k) + P('M-14 -26 L12 -28 L4 4 L-14 0 Z', m.p, 2.4/k) + L('M-14 0 L-28 2 M-14 0 L-12 27 M4 4 L-14 0', NET, 2.4/k) + P(v, 'none', 3.4/k), f'translate({x} {y}) rotate({g}) scale({k})')
def tu_la_thu():
    m = Mau('#8C6FB8', '#5D4488', '#C3AEE2'); return sang(hach(80, 46, 1.05, m) + hach(46, 108, 1.05, m, 24) + hach(114, 108, 1.05, m, -20), '#B08AE8')
def nguyen_minh():   # đĩa đèn đồng cổ một chân, chín bấc lửa quanh vành
    c, t = '#4E7F70', '#2F5449'
    def lua_(x, y, k): return G(P('M0 0 Q13 -13 0 -36 Q-13 -13 0 0 Z', '#7FE0C0', 2.6/k) + P('M0 -3 Q6 -10 0 -20 Q-6 -10 0 -3 Z', '#E6FFF2', 0), f'translate({x:.1f} {y:.1f}) scale({k})')
    sau = ''.join(lua_(80 + 50*math.cos(math.radians(g)), 66 + 13*math.sin(math.radians(g)), .85) for g in (198, 234, 270, 306, 342))
    truoc = ''.join(lua_(80 + 50*math.cos(math.radians(g)), 66 + 13*math.sin(math.radians(g)), 1) for g in (155, 115, 65, 25))
    than = 'M16 66 Q22 100 64 104 H96 Q138 100 144 66 Z'
    s = P('M68 100 H92 L88 124 Q92 134 112 140 V152 H48 V140 Q68 134 72 124 Z', c) + cat('M68 100 H92 L88 124 Q92 134 112 140 V152 H48 V140 Q68 134 72 124 Z', P('M84 96 H120 V156 H90 Z', t, 0)) + P('M68 100 H92 L88 124 Q92 134 112 140 V152 H48 V140 Q68 134 72 124 Z', 'none')
    s += P(than, c) + cat(than, P('M112 60 Q112 98 84 108 H150 V60 Z', t, 0)) + P(than, 'none') + E(80, 66, 64, 19, t) + E(80, 68, 54, 13, '#1F3A33', 0)
    return nho(hao(sau + s + truoc, ('#4FD8B0', 8, 6, .75), TR), .92)
def can_khon():
    s = C(80, 80, 70, '#F6F8F4') + C(80, 80, 56, '#E3EBE6', 3) + ''.join(G(phu(((i % 4, 80, 17, 1.1),), '#8FA39A', 2.2), f'rotate({i*45} 80 80)') for i in range(8))
    tc = C(80, 80, 40, '#FFFFFF', 3) + P('M80 40 A20 20 0 0 1 80 80 A20 20 0 0 0 80 120 A40 40 0 0 1 80 40 Z', '#2E3038', 0) + C(80, 60, 6, '#FFFFFF', 0) + C(80, 100, 6, '#2E3038', 0) + C(80, 80, 40, 'none', 3)
    return sang(s + tc, '#C6D8E6', .9, 10)
def thien_co_oc(): return sang(KM.nha(Mau('#C9C5BA', '#98938A', '#8C8F96')), '#D6CFBC', .9, 6)
def to(c, t, x, q): return sang(KM.soi_to(Mau(c, t, x)), q)
def noan_duong(): return sang(KM.khoi(Mau('#F7B287', '#DB7F55', '#FFE1C4')), '#FFA868', .84, 10)
def sat_linh():
    d = 'M18 118 C14 92 34 88 44 66 C54 42 84 34 104 48 C122 62 116 80 132 92 C152 106 146 132 118 134 C84 138 22 142 18 118 Z'
    return sang(P(d, '#F7F8F3') + cat(d, P('M104 40 C112 90 100 122 30 134 V150 H160 V40 Z', '#CFDDD5', 0)) + P(d, 'none') + L('M52 82 Q64 60 84 58', '#FFFFFF', 5) + L('M58 108 Q80 116 98 102', '#A9BAB3', 3), '#BFE0D0')
def cuong_ngan():
    m = Mau('#E6ECF4', '#A3B0C4', '#FFFFFF'); r = random.Random(3)
    return sang(hach(62, 70, 1.35, m) + hach(118, 104, .8, m, 30) + hach(46, 126, .55, m, -20) + hach(122, 48, .5, m, 50) + hach(84, 134, .4, m, 10) + ''.join(C(x, y, 3.6, '#E6ECF4', 2.2) for x, y in ((104, 136), (142, 74), (100, 28), (24, 96), (138, 134))), '#B6C8E6')
def liet_sat():
    r = random.Random(8); h = ''
    for i in range(150):
        t = i/149; g = t*4.3*math.pi; d = 6 + 62*t; h += C(round(80 + d*math.cos(g) + r.uniform(-5, 5), 1), round(82 + d*.8*math.sin(g) + r.uniform(-5, 5), 1), round(r.uniform(2.2, 4.8), 1), r.choice(('#F6E08C', '#EBC95A', '#FFF3BE')), 1.5, '#8A6A1C')
    return nho(suong('lsk', ((80, 82, 62, 50),), '#FFE58A', .8, 9) + h, .96)
def giap_(c, t, x, q):
    than = 'M50 20 L64 14 Q80 34 96 14 L110 20 Q110 48 124 62 L118 150 Q80 160 42 150 L36 62 Q50 48 50 20 Z'
    vay = ''.join(L(f'M28 {y} Q80 {y+12} 132 {y}', NET, 2.6) for y in (110, 128)) + ''.join(L(f'M{x_} {y0} V{y0+17}', NET, 2.4) for y0, ds in ((115, (58, 80, 102)), (133, (48, 69, 91, 112))) for x_ in ds)
    vai = ''.join(P(f'M{80+k*28} 18 Q{80+k*62} 14 {80+k*70} 52 Q{80+k*56} 62 {80+k*42} 56 Q{80+k*40} 34 {80+k*28} 18 Z', t) + L(f'M{80+k*37} 32 Q{80+k*54} 30 {80+k*66} 40', NET, 2.6) for k in (-1, 1))
    return sang(P(than, c) + cat(than, P('M80 0 H160 V160 H80 Z', t, 0) + vay) + P('M54 46 Q80 58 106 46 L100 88 Q80 98 60 88 Z', x, 3) + P(than, 'none') + R(36, 96, 88, 11, x, 4, 3) + vai, q)
def chu_may():
    may = lambda x, y, k: G(P('M-34 10 C-46 10 -46 -8 -32 -8 C-30 -24 -8 -26 -2 -14 C8 -24 26 -16 24 -4 C40 -6 42 10 30 10 Z', '#FFFFFF', 3/k), f'translate({x} {y}) scale({k})')
    s = K.chu(Mau('#F2F5F8', '#C5D0DC', '#A9C4DC')).replace(L('M30 138 h50 M96 144 h40', '#A9C4DC', 5), '')
    return sang(s + may(44, 134, .95) + may(114, 138, 1), '#BCD6EE', .88, 9)
def thien_nguyet():
    s = K.chu(Mau('#E3E8EF', '#B4BECC', '#F0C24B')).replace(L('M30 138 h50 M96 144 h40', '#F0C24B', 5), '')
    s = s.replace(P('M44 62 Q62 58 70 40 H96 Q104 58 124 62 Z', '#B4BECC'), P('M44 62 Q62 58 70 40 H96 Q104 58 124 62 Z', '#E0AE36'))
    rong = giao([(36, 104), (54, 118), (72, 104), (92, 118), (112, 104), (132, 108)], 4.6, (0, .85), (), '#E0AE36', '#8F6414')
    return sang(s + rong, '#DDE6F2', .9, 13)
def ban(m, giua, q):   # trận bàn không cờ
    vach = ''.join(G(L('M71 16 H89 M71 23 H77 M83 23 H89', NET, 3.4), f'rotate({a} 80 80)') for a in range(0, 360, 45))
    return sang(K.bat_giac(74, 94, .62, m.t) + K.bat_giac(74, 80, .62, m.c) + G(vach + giua, 'translate(0 30.4) scale(1 .62)'), q, .94, 11)
def di_linh(): return ban(Mau('#A9CBE0', '#6E94AE', '#F3FAFF'), C(80, 80, 30, '#F3FAFF', 3) + P('M80 54 L88 80 L80 106 L72 80 Z', '#D2503A', 2.6), '#9BD0F2')
def cau_sang():
    r = random.Random(5); s = ''.join(C(round(80 + d*math.cos(g), 1), round(80 + d*math.sin(g), 1), a, '#8FA6C4', 0) for d, g, a in ((r.uniform(5, 40), r.uniform(0, 6.28), r.uniform(1.4, 3)) for _ in range(22)))
    return sang(vien(80, 80, 52, '#FDFEFF', '#D5E0EC') + s, '#C4DAF4', .88, 15)
def tinh_ban():
    ds = ((48, 58), (66, 44), (92, 52), (112, 74), (98, 104), (64, 112), (46, 88)); d = 'M' + ' L'.join(f'{a} {b}' for a, b in ds)
    return sang(C(80, 80, 68, '#8D99B4') + C(80, 80, 54, '#26345C', 3) + L(d, '#8FB0EA', 2) + ''.join(C(a, b, 4.2, '#FFF1B8', 0) for a, b in ds) + ''.join(C(a, b, 1.7, '#FFFFFF', 0) for a, b in ((80, 78), (72, 92), (118, 96), (84, 122), (40, 72), (100, 36), (82, 64))), '#7FA2E8')
def mon():
    tr = 'M34 150 V48 Q34 12 80 12 Q126 12 126 48 V150 Z'; g = 'M48 150 V54 Q48 28 80 28 Q112 28 112 54 V150 Z'
    s = P(tr, '#CDE6DA') + P(g, '#EFF8F2') + cat(g, P('M80 0 H130 V160 H80 Z', '#D6EBDF', 0)) + P(g, 'none') + L('M80 28 V150', NET, 3) + C(71, 94, 4.6, '#6FA88C', 2.6) + C(89, 94, 4.6, '#6FA88C', 2.6) + R(24, 144, 112, 11, '#9CC7B1', 3)
    return sang(s, '#BDE8D4', .9, 11)
def gach(x, y, c, t, n): return G(P('M8 84 L36 56 H120 L92 84 Z', n) + P('M92 84 L120 56 V82 L92 112 Z', t) + P('M8 84 H92 V112 H8 Z', c), f'translate({x} {y})')
def cuc_nguyen():
    a = lambda s, q: hao(s, (q, 6, 5, .8), TR)
    g = lambda s, x, y: G(s, f'translate({x} {y}) scale(.8)'); z = lambda *c: gach(0, -56, *c)
    return nho(a(g(z('#D9A02C', '#A47314', '#F2C75C'), -2, 112), '#FFCF5A') + a(g(z('#A9D6F0', '#77ACCB', '#D8EFFB'), 50, 58), '#9BD8FA') + a(g(z('#E8492F', '#A92A18', '#FF8A5E'), -2, 4), '#FF7A52'), .94)
def khong_van(): return sang(KM.tinh_the(Mau('#DCEBF7', '#A4BFD8', '#C2C8D2')), '#B4D6F4')
def linh_nhan_ngoc():
    ngoc = 'M24 84 C20 44 52 16 90 20 C128 24 146 60 138 96 C130 132 96 146 62 138 C38 132 26 112 24 84 Z'
    nguu = P('M48 78 Q60 66 84 70 Q100 70 104 62 Q100 54 106 50 Q110 56 116 57 Q124 54 126 48 Q130 58 122 63 Q126 74 118 80 Q110 82 106 92 L106 112 H98 L96 98 Q82 102 68 98 L66 112 H58 L56 96 Q48 90 48 78 Z', '#4E93B8', 2.6, '#24506B') + L('M49 78 Q40 84 42 98', '#24506B', 3) + C(115, 68, 1.9, '#24506B', 0)
    return sang(P(ngoc, '#EAF5EC') + cat(ngoc, P('M124 10 C140 70 120 124 40 134 V150 H160 V10 Z', '#C2DECB', 0)) + P(ngoc, 'none') + nguu, '#BDE8CC')
def luyen_tinh(): return sang(vien(80, 80, 48, '#3B3D47', '#1F2027'), '#6C7086', .9, 9)
def ngu_hanh():
    ma = ('#F2CF5E', '#7CCB86', '#74AEEA', '#F0877A', '#F6F4EC')
    s = cat(tron(80, 80, 56), ''.join(suong(f'nh{i}', ((80 + 36*math.cos(math.radians(a)), 80 + 36*math.sin(math.radians(a)), 32, 32),), c, 1, 7) for i, (a, c) in enumerate(zip((-90, -18, 54, 126, 198), ma))))
    return nho(hao(C(80, 80, 56, '#F6EFD8') + s + C(80, 80, 56, 'none'), ('#E4DCC4', 6, 6, .8), TR), .92)
def phi_cham(): return sang(quay(P('M80 2 L87 60 L83 156 H77 L73 60 Z', '#F2564A') + P('M80 2 L87 60 L83 156 H80 Z', '#B82A2A', 0) + P('M80 2 L87 60 L83 156 H77 L73 60 Z', 'none') + L('M78 34 V120', '#FFC4B8', 2.4)), '#FF6A5A', .9, 10)
def tho_hoang(): return sang(quay(P('M70 34 H90 L80 154 Z', '#E8B93A') + P('M80 34 H90 L80 154 Z', '#B5861C', 0) + P('M70 34 H90 L80 154 Z', 'none') + P('M56 14 L80 4 L104 14 L98 34 H62 Z', '#F6D670')), '#FFD24A', .9, 10)
def phuong_linh():
    d = 'M80 4 C112 28 116 84 92 128 L80 138 L68 128 C44 84 48 28 80 4 Z'; ma = ('#F2B93D', '#4FB866', '#4F9BE8', '#F0644C', '#A56BEA')
    s = P(d, '#F3F8FB') + L('M80 26 V158', NET, 6) + L('M80 26 V156', '#C7D6E0', 2.2) + L('M108 46 L98 52 M52 60 L62 66 M112 84 L100 88 M54 100 L65 103', NET, 3) + ''.join(phu(((i % 4, x, y, 1.2),), c, 2.6) for i, (x, y, c) in enumerate(((68, 40, ma[0]), (93, 60, ma[1]), (66, 80, ma[2]), (93, 98, ma[3]), (70, 116, ma[4]))))
    return sang(quay(s, 32), '#CBE4F2', .9, 9)
def dai_sen():   # user vòng 15: đài gắn vào thân, rễ mọc trên thân
    day_ = lambda d, w: L(d, NET, w + 5.4) + L(d, '#C3CDDB', w)
    re_ = ''.join(L(f'M80 {y} q{k*.5:.0f} {4 + abs(k)*.1:.0f} {k} {abs(k)*.55 + 6:.0f}', NET, 5) + L(f'M80 {y} q{k*.5:.0f} {4 + abs(k)*.1:.0f} {k} {abs(k)*.55 + 6:.0f}', '#D3DBE6', 1.9) for y, ds in ((106, (-24, 24)), (120, (-32, 32)), (134, (-34, -15, 15, 34))) for k in ds)
    d = 'M32 40 Q34 78 70 92 H90 Q126 78 128 40 Z'
    s = P(d, '#D5DCE7') + cat(d, P('M104 34 Q106 78 82 94 H140 V34 Z', '#A0AEC2', 0)) + P(d, 'none') + E(80, 40, 48, 19, '#EFF3F8') + ''.join(E(x, y, 5.4, 3.6, '#8E9DB4', 2.6) for x, y in ((80, 40), (56, 38), (104, 38), (66, 31), (94, 31), (66, 48), (94, 48)))
    return sang(re_ + day_('M80 90 V152', 7) + s, '#B9CBE6', .92, 9)
def hoa_long_tru():
    d = 'M54 18 V142 Q80 154 106 142 V18 Z'
    s = P(d, '#F0705C') + cat(d, P('M90 0 H110 V160 H90 Z', '#C03E30', 0)) + P(d, 'none') + E(80, 18, 26, 9, '#FFB7A4') + giao([(94, 134), (66, 122), (94, 102), (66, 82), (92, 62), (74, 42)], 7, (0, .85), (), '#B3261E', '#5E0F10')
    return sang(s, '#FF6A48', .9, 11)
def thanh_hoa():
    return nho(suong('thc1', ((40, 58, 40, 28), (30, 110, 34, 24), (66, 134, 36, 18)), '#5CB9A8', .7, 9) + suong('thc2', ((122, 50, 38, 28), (130, 104, 32, 26), (100, 136, 36, 18)), '#EE5A4A', .7, 9) + hao(vien(50, 84, 31, '#3FA594', '#23705F') + vien(112, 80, 31, '#DB4338', '#9A231E'), TR), .92)
def can_khon_thap(): return sang(K.thap(Mau('#E9EEF3', '#6C87A8', '#4C7FB8')), '#8FBCEB')
def kim_chuyen(): return sang(K.chuyen(Mau('#F2C23E', '#B98A20', '#FFE58A')), '#FFC93A', .88, 12)
def tru_vat(): return sang(K.vong_tay(Mau('#B8D8CC', '#7FA898', '#EFF7E8')), '#BFE6D6')
def hoa_thiem(): return nho(suong('htd', ((80, 34, 34, 28), (46, 56, 18, 28), (114, 54, 18, 28)), '#FF8A3A', .8, 8) + hao(vien(80, 88, 46, '#E8622E', '#AE3716'), ('#FF7A3A', 9, 6, .8), TR), .9)
def thang_tien(): return sang(KM.lenh(Mau('#C99A5B', '#97693A', '#F2D48A')), '#E8C68A')

DS = [('08 Thước', K.thuoc, 'Bát Linh Thước', 'nghi là Bát Linh Xích, dùng chung hình đã duyệt; thước gỗ xanh biếc (ch.1029)', MH.bat_linh_xich),
 ('41 Khối ngọc', KM.khoi, 'Tinh hạch Tu La Thù', 'ba viên đựng hộp ngọc (ch.2295). SL: màu tím', tu_la_thu),
 ('29 Đăng', K.dang, 'Nguyên Minh Đăng', 'đèn đồng xanh cổ (DB ch.718), chín đóa lửa xanh (DB ch.743)', nguyen_minh),
 ('33 Trận bàn', K.tran, 'Càn Khôn Bàn', 'ngọc bàn tròn, bạch quang (ch.1862), hắc bạch nhị khí hóa Thái Cực (DB ch.1890)', can_khon),
 ('52 Lâu các', KM.nha, 'Thiên Cơ Ốc', 'nhà đá nhỏ khoảng một tấc (DB ch.871)', thien_co_oc),
 ('42 Sợi tơ', KM.soi_to, 'Hỏa Linh Ti', 'sợi tơ đỏ, hồng quang (ch.1149, 1284)', lambda: to('#F0584A', '#B42A24', '#FFD08A', '#FF6A4A')),
 ('42 Sợi tơ', KM.soi_to, 'Quang Âm Ti', 'sợi tơ thời gian, không tả hình. SL: màu vàng nhạt', lambda: to('#F7EBC0', '#D3B560', '#B9A3DC', '#F5DF94')),
 ('41 Khối ngọc', KM.khoi, 'Noãn Dương Bảo Ngọc', 'không tả hình. SL: màu cam ấm theo tên', noan_duong),
 ('41 Khối ngọc', KM.khoi, 'Sất Linh Nhuyễn Ngọc', 'luyện từ thần nê trắng như mỹ ngọc, tùy ý biến dạng (ch.933, 934)', sat_linh),
 ('25 Phiên', K.phien, 'Xích Hồn Phiên', 'không tả hình. SL: màu đỏ theo tên', lambda: sang(K.phien(Mau('#C4323A', '#5B1A24', '#F0A08A')), '#FF5A5A')),
 ('40 Tinh thể', KM.tinh_the, 'Cương Ngân Sa', 'tinh thể bạc hơi trong, từ hạt đậu đến nắm tay (DB ch.793)', cuong_ngan),
 ('Cát', KM.tinh_the, 'Liệt Sát Kim Cương Sa', 'hạt cát vàng nhạt trong suốt (DB ch.2189), xoay tròn giữa không trung (ch.2411)', liet_sat),
 ('30 Thuẫn', K.thuan, 'Phi Thiên Thuẫn', 'thuẫn huyền thiết (ch.166), hắc quang trên mặt (DB ch.186)', lambda: sang(thuan(Mau('#50535F', '#30323B', '#8D93A3')), '#777C92')),
 ('31 Giáp', K.giap, 'Thanh Minh Giáp', 'chiến giáp của Thanh Minh Vệ, không tả kỹ. SL: màu xanh theo tên', lambda: giap_('#5FA98F', '#3B7A65', '#D9E8D8', '#8FDCC0')),
 ('32 Chu', K.chu, 'Linh Vân Chu', 'bay thành đạo bạch hồng (ch.1296), ẩn thành đám mây (DB). SL: thân trắng', chu_may),
 ('32 Chu', K.chu, 'Thiên Nguyệt Thần Chu', 'thuyền lớn, vàng bạc tả long họa phượng, hào quang trắng (ch.175)', thien_nguyet),
 ('33 Trận bàn', K.tran, 'Dị Linh Bàn', 'pháp bàn phát quang (ch.1285). SL: màu lam, kim chỉ hướng', di_linh),
 ('12 Châu', K.chau, 'Nghịch Tinh Bàn (phỏng chế)', 'viên cầu tỏa bạch quang (ch.1455)', cau_sang),
 ('33 Trận bàn', K.tran, 'Tinh Bàn', 'không tả hình. SL: đĩa xanh đêm, chấm sao', tinh_ban),
 ('Cửa', KM.nha, 'Cửu Huyễn Như Ý Môn', 'cánh cửa ngọc cỡ vài tấc, lập lòe sáng (ch.2299)', mon),
 ('18 Chuyên', K.chuyen, 'Cực Nguyên Tinh', 'ba khối hình gạch: vàng thẫm, lam nhạt, đỏ lửa (DB ch.2239)', cuc_nguyen),
 ('40 Tinh thể', KM.tinh_the, 'Không Vân Tinh', 'khoáng thạch, không tả hình. SL: trắng lam', khong_van),
 ('41 Khối ngọc', KM.khoi, 'Linh Nhãn Chi Ngọc', 'bên trong có tiểu thanh ngưu (DB). SL: ngọc trắng xanh', linh_nhan_ngoc),
 ('12 Châu', K.chau, 'Luyện Tinh', 'hình cầu đen cỡ trứng gà, hắc quang (DB ch.453)', luyen_tinh),
 ('41 Khối ngọc', KM.khoi, 'Ngũ Hành Ngọc', 'ngọc ngũ sắc hình tròn, không phát hào quang (DB ch.921)', ngu_hanh),
 ('10 Châm', K.cham, 'Tinh Hóa Phi Châm', 'châm đỏ trong suốt, sắc bén (DB ch.931)', phi_cham),
 ('10 Đinh', K.cham, 'Thổ Hoàng Đinh', 'đinh màu vàng (ch.2232)', tho_hoang),
 ('Lông vũ', KM.si, 'Thiên Phượng Chi Linh', 'lông dài trong suốt, phù văn năm màu (DB ch.1322)', phuong_linh),
 ('36 Linh hoa', KM.hoa, 'Ngân Sắc Đài Sen', 'đài sen bạc, nhiều sợi rễ nhỏ tủa ra (ch.2092)', dai_sen),
 ('Trụ', K.thuoc, 'Hỏa Long Trụ', 'hình trụ trong suốt, hồng quang, phù điêu xích giao (ch.1189)', hoa_long_tru),
 ('12 Châu', K.chau, 'Thanh Hỏa Chướng', 'hai cầu xanh đỏ luyện từ mắt giao long (DB), phóng sương xanh đỏ (DB ch.226)', thanh_hoa),
 ('23 Tháp', K.thap, 'Càn Khôn Tháp', 'chỉ được nhắc tên. SL: màu lam trắng', can_khon_thap),
 ('18 Chuyên', K.chuyen, 'Kim Quang Chuyên', 'phù bảo hóa gạch vàng, kim quang chói mắt (DB ch.204)', kim_chuyen),
 ('14 Vòng', K.vong_tay, 'Vòng tay trữ vật của Hàn Lập', 'không tả màu. SL: màu ngọc xanh', tru_vat),
 ('12 Châu', K.chau, 'Yêu đan Hỏa Thiềm Thú', 'không tả hình. SL: màu lửa', hoa_thiem),
 ('50 Lệnh bài', KM.lenh, 'Thăng Tiên Lệnh', 'lệnh bài có đồ họa và chữ (DB ch.140). SL: màu đồng', thang_tien)]
def bang(ten, ds, N=8, k=1.2):
    xuat(ten, G(''.join(o(10 + i % N * 192, 10 + i // N * 208, v[2], v[4]()).replace('font-size="14"', 'font-size="12"') for i, v in enumerate(ds)), f'scale({k})'), round((18 + N*192)*k), round((12 + -(-len(ds)//N)*208)*k))
if __name__ == '__main__': bang('hang-c2', DS)
