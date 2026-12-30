"""Hạng D, lô 3: hoa cỏ, quả, cây, lệnh, lửa, ngọc bội, giản sách, phù, túi hộp, nội đan, đan. Quy ước như hang_d1. Chạy: python3 hang_d3.py -> hang-d3.png"""
import csv, math, random, sys
import khung_vat as K, khung_moi as KM, hang_c1 as C1, hang_c2 as C2, hang_c3 as C3
from khung_vat import P, L, C, E, R, G, Mau, quay, NET, D
from hang_a import phu, nho, hao
from hang_a2 import la_phu
from hang_b1 import vien, loi
from hang_b2 import suong, giao
from hang_b4 import dan
from hang_b5 import lua2
from hang_c2 import sang, gach, TR
from hang_c3 import lo, gian, sach, CHU_GIAN
from hang_d1 import ve, chau, set4, bang, KT, KM_binh
from hang_d2 import hop, cua
from khung_moi import cat, tron, la, day
def hoa(so, d, w, a, b_, n, q, la_=True, k=.9):   # một bông nhìn thẳng, hai lớp cánh
    c = lambda g, d_, f: G(P(f'M0 0 C{-w} {-d_*.3:.0f} {-w*1.15:.0f} {-d_*.85:.0f} 0 {-d_} C{w*1.15:.0f} {-d_*.85:.0f} {w} {-d_*.3:.0f} 0 0 Z', f, 3), f'translate(80 72) rotate({g})')
    than = day('M80 80 Q86 120 78 156', '#5FA553', 3.6) + la(81, 146, 62, 46, 11, '#5FA553') + la(80, 150, -60, 40, 10, '#7CBF62') if la_ else ''
    return sang(than + ''.join(c(i*360/so + 180/so, d, b_) for i in range(so)) + ''.join(c(i*360/so, d*.86, a) for i in range(so)) + C(80, 72, 10, n, 3), q, k)
def chuong_tim():
    d = 'M80 34 C104 34 112 66 118 104 Q124 118 134 124 Q118 134 106 124 Q94 138 80 126 Q66 138 54 124 Q42 134 26 124 Q36 118 42 104 C48 66 56 34 80 34 Z'
    return sang(day('M80 36 Q82 16 104 8', '#5FA553', 3.6) + la(92, 14, 96, 42, 10, '#7CBF62') + L('M80 122 V142', NET, 5) + C(80, 144, 6, '#F2CF6A', 2.8) + P(d, '#A468D8') + cat(d, P('M92 30 C108 70 104 106 96 140 H140 V30 Z', '#7440A6', 0)) + P(d, 'none'), '#C79AF2', .92)
def gio():
    d = 'M22 78 H138 L122 142 Q80 154 38 142 Z'
    dan_ = ''.join(L(f'M16 {y} H144', '#8A6A34', 2.8) for y in (94, 110, 126)) + ''.join(L(f'M{x} 76 L{80+(x-80)*.72:.0f} 150', '#8A6A34', 2.8) for x in range(32, 136, 16))
    q = 'M34 78 C34 6 126 6 126 78'
    return sang(L(q, NET, 12) + L(q, '#C9A65C', 5.4) + P(d, '#DDBE78') + cat(d, dan_) + P(d, 'none') + R(16, 70, 128, 14, '#C9A65C', 6), '#F4F1E4', .9, 13)
def huyet_hanh():
    s = KM.qua(Mau('#D8262E', '#981620', '#6FAE5E')); v = L('M40 70 Q60 86 46 112 M60 56 Q78 82 66 128 M96 54 Q88 90 102 136 M118 66 Q106 92 120 116 M34 92 Q60 98 84 92 T130 90 M44 118 Q70 108 92 118 T124 112', '#F0D4DA', 2.2)
    return sang(s + v, '#FF6A6A')
def huyen_thien_qua():
    s = KM.qua(Mau('#F2C23E', '#BD8A1C', '#6FAE5E')); return sang(s + L('M46 74 Q64 62 74 80 T108 78 M40 102 Q58 90 76 106 T118 104 M58 128 Q76 118 96 130', '#3F9A50', 3.4), '#FFD75A', .9, 12)
def chi(c, t, p, q):   # nấm linh chi
    d = 'M12 74 C12 36 48 22 80 24 C116 24 148 40 148 74 C140 92 112 84 80 86 C48 84 20 92 12 74 Z'
    return sang(P('M72 82 C74 110 60 128 66 150 H94 C90 128 92 108 92 82 Z', p) + P(d, c) + cat(d, P('M118 20 C128 50 120 80 100 92 H156 V20 Z', t, 0)) + P(d, 'none') + L('M28 66 Q44 42 80 42 Q114 42 130 64 M48 70 Q60 58 80 58 Q98 58 110 70', t, 3.4), q, .92)
def cay_qua():
    s = KM.cay(Mau('#4A6B52', '#2F4A38', '#3E4A3C')); r = ''.join(vien(x, y, 8.5, '#34323C', '#1F1D24') for x, y in ((32, 72), (58, 40), (78, 70), (100, 38), (126, 66), (52, 70)))
    return nho(hao(s + r, ('#7E9A84', 8, 6, .75), TR), .92)
def day_xich(c, q, them='', lua_=False):
    m = Mau(c, c, c); ds = [(26, 34, 38), (50, 54, 40), (74, 74, 40), (98, 94, 40), (122, 114, 40)]
    n = ('', suong('dcl', ((50, 40, 30, 26), (80, 66, 30, 26), (114, 92, 30, 26)), '#FFF6D8', .95, 8))[lua_]
    return sang(n + KM.xich(m, [(x, y, g, 18, 9.5) for x, y, g in ds]) + them, q, .94, 9)
def ngan_lien():
    d = 'M14 40 C50 6 74 60 46 84 C16 112 60 156 92 122 C116 96 92 62 122 44 Q136 36 148 48'
    return sang(L(d, NET, 14) + L(d, '#DCE4EE', 8) + phu(((0, 34, 28, .8), (2, 58, 62, .8), (3, 36, 98, .8), (1, 62, 134, .8), (0, 100, 110, .8), (2, 104, 70, .8)), '#6F7F98', 2), '#C4D4EE', .92)
def the_uoc():
    s = R(26, 34, 108, 92, '#7E2A2C', 2) + ''.join(R(x+4, y, 10, 14, '#5A3A22', 3) for x in (12, 130) for y in (11, 135)) + phu(tuple((i, 50 + i*20, 50, 1.5) for i in range(4)), '#F6CB48', 3) + phu(tuple((i % 4, 42 + (i % 6)*15, 72 + (i // 6)*16, .85) for i in range(18)), '#E4EAF1', 2) + R(12, 22, 18, 116, '#D9A02C', 8) + R(130, 22, 18, 116, '#D9A02C', 8)
    return sang(s, '#F0B08A')
def la_truc():
    l = lambda x, y, g, k: G(P('M0 0 C-13 -22 -11 -60 0 -88 C11 -60 13 -22 0 0 Z', '#F6CB48', 3) + P('M0 0 C13 -22 11 -60 0 -88 Z', '#C8930F', 0) + P('M0 0 C-13 -22 -11 -60 0 -88 C11 -60 13 -22 0 0 Z', 'none', 3) + L('M0 -6 V-70', '#8A5E0C', 2), f'translate({x} {y}) rotate({g}) scale({k})')
    return sang(''.join(l(80, 140, g, 1.2) for g in (-52, 52, -26, 26, 0)), '#FFD75A', .92, 12)
def tram():
    return sang(quay(P('M76 40 H84 L82 154 L80 158 L78 154 Z', '#3A3740') + P('M80 2 C98 8 102 26 90 36 Q86 44 80 44 Q74 44 70 36 C58 26 62 8 80 2 Z', '#4C4854') + L('M80 12 Q90 20 80 30 Q72 24 78 18', '#8A8496', 2.6), 40), '#7E7690')
def lan_sen():
    c = lambda g, f: G(P('M0 0 C-22 -16 -20 -50 0 -68 C20 -50 22 -16 0 0 Z', f, 3.2), f'translate(80 104) rotate({g})')
    return sang(E(80, 124, 72, 20, '#EDF3F6') + L('M24 126 Q36 120 48 126 M108 134 Q122 128 134 134', '#BCCBD4', 3) + c(-70, '#F28FA0') + c(70, '#F28FA0') + c(-40, '#F6CF5E') + c(40, '#F6CF5E') + c(0, '#6FB4EC') + E(80, 106, 16, 7, '#5FA553', 3), '#F6D4DC', .94)
def doc_moc():
    d = 'M6 80 Q20 70 34 82 H126 Q142 68 154 80 Q152 116 122 120 H38 Q10 116 6 80 Z'
    return sang(P(d, '#4A434A') + cat(d, P('M0 104 H160 V124 H0 Z', '#2B262C', 0) + L('M20 94 H72 M90 96 H138', '#6A6068', 2.6)) + P(d, 'none') + E(80, 84, 46, 8, '#2B262C', 3) + phu(((0, 52, 107, 1.4), (2, 80, 107, 1.4), (3, 108, 107, 1.4)), '#A89CB4', 2.4) + L('M24 136 h50 M90 140 h44', '#A89CB4', 4.4), '#9A8EA6', .92)
def lenh(c, t, p, q, giua=None, n=8):   # khung 50, thay họa tiết giữa
    m = Mau(c, t, p); s = KM.lenh(m); g = P('M80 60 L94 78 L80 96 L66 78 Z', m.p, 3)
    if giua: assert g in s; s = s.replace(g, giua)
    return sang(s, q, .9, n)
QUY = P('M62 76 C60 56 100 56 98 76 L92 84 V96 H68 V84 Z', '#E4E0D0', 2.8) + C(73, 75, 4, NET, 0) + C(87, 75, 4, NET, 0) + L('M75 88 V95 M80 88 V95 M85 88 V95', NET, 2)
def con_go(): return sang(quay(R(69, 6, 22, 148, '#B4824E', 5) + R(82, 9, 8, 142, '#865A30', 3, 0) + R(69, 6, 22, 148, 'none', 5) + L('M75 26 V58 M76 84 V122', '#7A5028', 2.4), 38), '#DDB886')
def van_thu():
    con = P('M58 88 Q56 74 66 72 L64 62 L73 68 L82 62 L82 73 Q98 74 102 86 L108 78 M102 86 V100 H95 V92 H76 V100 H69 V90 Z', '#7FB89A', 2.6) + C(70, 76, 1.8, NET, 0)
    return sang(R(38, 18, 84, 124, '#E4F2E8', 9) + R(47, 27, 66, 106, 'none', 5, 2.6) + con + phu(((0, 62, 44, 1.3), (2, 80, 44, 1.3), (3, 98, 44, 1.3), (1, 62, 118, 1.3), (3, 80, 118, 1.3), (2, 98, 118, 1.3)), '#4F8A6C', 2.4), '#B4E8CC')
def ngu_diem():
    ma = ('#3A3842', '#F7F7F2', '#4F9BE8', '#F2CF45', '#5DC46F'); s = ''.join(G(KM.lua(Mau(c, c, c)), f'translate({x} {y}) scale(.42)') for c, (x, y) in zip(ma, ((46, -4), (0, 32), (92, 32), (16, 88), (76, 88))))
    return sang(s, '#C4E0F4', .94, 9)
def hoa_cau(): return nho(suong('tdh', ((80, 36, 34, 28), (48, 58, 18, 28), (112, 56, 18, 28)), '#3A3744', .75, 8) + hao(vien(80, 92, 42, '#3E3B48', '#1F1D26'), ('#6E688A', 8, 6, .75), TR), .92)
def am_loi():
    return chau('#C6C4C0', '#93908E', '#D8908E', cat(tron(80, 80, 48), L('M36 62 Q56 70 60 88 T90 104 M60 88 Q48 104 52 122 M124 58 Q104 66 102 82 T118 108 M102 82 Q88 74 84 50 M84 124 Q94 112 110 118', '#B81E28', 2.8)))
def hoa_binh(): return nho(suong('hlb', ((80, 18, 26, 26), (62, 34, 18, 18), (100, 32, 18, 20)), '#FF6A2A', .85, 7) + hao(G(KM_binh('#D9492F', '#9A2A18', '#F2B84A'), 'translate(8 20) scale(.9)'), ('#FF8A4A', 8, 6, .8), TR), .92)
def boi(c, t, day_, q, trong=''):   # ngọc bội tròn khoét lỗ, dây và tua
    v = 'M80 34 a42 42 0 1 0 .1 0 Z M80 62 a14 14 0 1 1 -.1 0 Z'
    return sang(L('M80 34 V8', NET, 6) + L('M80 34 V8', day_, 2.4) + C(80, 8, 5, day_, 2.6) + P(v, c).replace('<path', '<path fill-rule="evenodd"') + L('M104 50 Q118 76 102 100', t, 5) + trong + L('M80 118 V128', NET, 4) + P('M73 127 H87 L91 156 H69 Z', day_, 3), q)
def nho_son(): return ve(K.son, '#F2F8FC', '#BCD8EA', '#FFFFFF', '#B4E0FA', .88, 13)
def ban_do(c, q, trong): return sang(R(26, 34, 108, 92, c, 2) + ''.join(R(x+4, y, 10, 14, '#8A5C38', 3) for x in (12, 130) for y in (11, 135)) + trong + R(12, 22, 18, 116, '#4F86B4', 8) + R(130, 22, 18, 116, '#4F86B4', 8), q)
def hai_vuc(): return ban_do('#CDE8F2', '#A9DCF2', P('M44 62 Q54 48 68 56 Q78 66 66 74 Q50 78 44 62 Z M92 86 Q106 74 118 86 Q122 102 106 106 Q90 102 92 86 Z M88 48 Q96 42 104 48 Q102 56 92 56 Z', '#C9B77A', 2.6) + L('M40 96 Q48 90 56 96 T72 96 M46 112 Q54 106 62 112 T78 112 M96 66 Q104 60 112 66 T126 66', '#4F86B4', 2.6))
def da_thu():
    d = 'M30 20 Q46 30 62 18 Q84 28 104 18 Q120 28 132 22 Q124 44 134 62 Q126 86 134 106 Q126 126 132 142 Q112 134 98 144 Q78 134 60 144 Q44 134 28 140 Q36 118 26 98 Q36 76 26 56 Q36 38 30 20 Z'
    return sang(P(d, '#C99A66') + cat(d, P('M116 10 Q106 80 120 150 H146 V10 Z', '#9A6C3E', 0)) + P(d, 'none') + ''.join(G(L(CHU_GIAN[(i*3) % 8], '#4A2C14', 2.6/.75), f'translate({52 + (i % 3)*26} {44 + (i // 3)*24}) scale(.75)') for i in range(12)), '#E8C49A')
def sach_chu(c, t, x, q, mau='#26262E'):   # sách bìa ba chữ lớn
    s = KM.bia(Mau(c, t, x), 74, 26, 30, 92, 1.05, KM.CH); return sang(s, q)
def di_thu():
    t = lambda x, y, g, n: G(R(-38, -52, 76, 104, '#FBF6E6', 1, 3.2) + ''.join(L(f'M{26-i*13} -40 V{h}', '#4A4854', 2.6) for i, h in enumerate(n)), f'translate({x} {y}) rotate({g})')
    return sang(t(92, 78, 12, (38, 30, 36, 24, 34)) + t(68, 82, -7, (40, 34, 40, 28, 12)), '#E8DDB8')
def thanh_chuyen():
    v = lambda: phu(((0, 26, 98, 1.1), (2, 48, 98, 1.1), (3, 70, 98, 1.1)), '#5B2A8C', 2.4)
    return sang(''.join(G(gach(0, 0, '#D9D4E4', '#9C94B0', '#F0ECF6') + v(), f'translate({x} {y}) scale(.6)') for x, y in ((2, -20), (80, -20), (2, 38), (80, 38))), '#B8A0E0', .96)
def xa_loi(): return sang(vien(80, 80, 44, '#F6E3A0', '#CDA94C') + suong('xl', ((80, 78, 20, 20),), '#FFFFFF', .9, 6) + C(80, 80, 44, 'none'), '#FFE08A', .9, 14)
def ty_ba():
    d = 'M72 48 C70 68 34 84 34 116 C34 142 56 152 80 152 C104 152 126 142 126 116 C126 84 90 68 88 48 Z'
    s = P('M74 8 Q66 -2 78 -4 Q92 -4 88 10 L88 50 H72 Z', '#7A4A24') + P(d, '#D9A02C') + cat(d, P('M96 50 C128 96 118 134 70 154 H134 V50 Z', '#A47314', 0)) + P(d, 'none') + ''.join(L(f'M{x} 4 V126', '#FBF3D8', 1.8) for x in (75.5, 79, 82.5, 86)) + R(62, 124, 38, 8, '#7A4A24', 3, 3) + ''.join(L(f'M72 {y} H89', NET, 2.4) for y in (24, 34, 44)) + ''.join(L(f'M{x} {y} h{w}', NET, 5) for x, y, w in ((60, 6, 12), (60, 16, 12), (90, 6, 12), (90, 16, 12))) + E(56, 108, 4, 8, '#7A4A24', 2.4) + E(104, 108, 4, 8, '#7A4A24', 2.4)
    return sang(G(s, 'rotate(22 80 80)'), '#F7D272', .88)
def phu_thuoc():
    t = lambda x, y, k, g: G(K.thuoc(Mau('#6FC0A0', '#3F8C70', '#D4F0DC')), f'translate({x} {y}) scale({k}) rotate({g} 80 80)')
    return sang(t(38, 38, .52, 0) + ''.join(t(x, y, .3, 0) for x, y in ((4, 12), (54, 2), (100, 14), (0, 62), (112, 64), (12, 108), (60, 112), (104, 108))), '#9BE8C8', .94)
def kiem_phu():
    k = quay(P('M80 34 L87 48 L86 98 L74 98 L73 48 Z M66 98 H94 V104 H66 Z M76 104 H84 V124 H76 Z', '#8C93A0', 3), 0)
    return la_phu('#EDE6D2', '#B4AA8C', '', '#C4C8D0', '#FFFFFF', k)
def quan_tai():   # quan tài kiểu cổ: đầu cao, đuôi thấp, nắp cong chìa ra
    than, nap = 'M14 78 L122 92 V136 L18 128 Z', 'M4 58 Q10 38 34 36 L144 58 Q156 62 154 78 L126 96 L10 80 Z'
    s = P('M122 92 L148 78 V120 L122 136 Z', '#7A141E') + P(than, '#D23C46') + P(nap, '#E8636A') + P('M126 96 L154 78 Q156 62 144 58 Q128 66 126 96 Z', '#A3222C') + phu(((0, 42, 105, 1.5), (2, 70, 109, 1.5), (3, 98, 113, 1.5)), '#FFD0C8', 2.6)
    return sang(s, '#FF6A74', .92)
def lang_tru():
    d = 'M80 12 L112 32 V122 L80 148 L48 122 V32 Z'; return sang(P(d, '#FBFBF8') + P('M80 52 L112 32 V122 L80 148 Z', '#CDD6DE', 2.8) + P('M80 12 L112 32 L80 52 L48 32 Z', '#FFFFFF', 2.8) + P(d, 'none'), '#D8E2EC', .9, 12)
def hong_ngu(): return sang(''.join(vien(x, y, r, '#F28A9A', '#C4566C') for x, y, r in ((52, 60, 21), (100, 50, 19), (78, 100, 23), (124, 94, 18), (34, 108, 16), (112, 134, 15))), '#FFB0BC', .94)
def hop_dan(c, t, p, vc, vt, q): return sang(R(18, 78, 124, 62, c, 8) + P('M18 104 H142 V132 Q142 140 134 140 H26 Q18 140 18 132 Z', t, 0) + R(18, 78, 124, 62, 'none', 8) + E(80, 82, 52, 14, p, 3) + vien(80, 58, 25, vc, vt), q, .92, 11)
def ba_binh(c, t, p, q): return sang(''.join(G(KM_binh(c, t, p), f'translate({x} {y}) scale(.56)') for x, y in ((-10, 20), (80, 20), (35, 56))), q, .94)

_t, _h, _q, _y, _l, _hoa, _g, _s, _p, _v, _n = ('35 Linh thảo', KM.co), ('36 Linh hoa', KM.hoa), ('37 Linh quả', KM.qua), ('38 Linh thụ', KM.cay), ('50 Lệnh bài', KM.lenh), ('45 Linh hỏa', KM.lua), ('48 Ngọc giản', KM.ngoc_gian), ('49 Sách', KM.sach), ('44 Phù lục', KM.phu), ('34 Đan dược', KM.dan), ('Nội đan', K.chau)
DS = [('i00497', *_h, 'Hoa Mộc Linh', 'hoa tím như quả chuông (DB ch.1341)', chuong_tim),
 ('i00393', 'Giỏ', KM.tui, 'Hoa Lam', 'cổ bảo hình giỏ trúc (ch.438), tỏa bạch khí (ch.560). Cùng vật với Hoa Lam Cổ Bảo đang vẽ bông hoa', gio),
 ('i00353', '39 Linh sâm', KM.sam, 'Hoàng Tinh Chi ngàn năm', KT + 'nấm chi vàng theo tên', lambda: chi('#EBC04A', '#B58A22', '#F2DDA0', '#FFD97A')),
 ('i00520', *_q, 'Huyết Hạnh', 'quả đỏ tươi, vỏ trải ngân sắc ti võng (DB ch.1463)', huyet_hanh),
 ('i00570', *_q, 'Huyền Thiên Quả', 'mặt quả màu vàng, hoa văn lục (ch.1471)', huyen_thien_qua),
 ('i00465', *_t, 'Huyễn Linh Thảo', KT + 'lam tím', lambda: ve(KM.co, '#8F9BE0', '#5C68B0', '#E4C8F4', '#B4BCF8')),
 ('i00359', *_h, 'Liệt Dương Hoa', KT + 'cam lửa theo tên', lambda: hoa(8, 62, 14, '#F9A83A', '#E05A2A', '#FFE58A', '#FFB04A')),
 ('i00524', *_q, 'Luyện Tiên Quả', KT + 'tím đậm', lambda: ve(KM.qua, '#8E5CC4', '#5E3490', '#6FAE5E', '#C09AF0')),
 ('i00511', *_y, 'Minh Diễm Thụ', 'cây hắc lục có sáu quả (DB ch.1391, 1392)', cay_qua),
 ('i00427', '51 Xích', KM.khoa, 'Ngân Liên', 'dây bạc linh hoạt như rắn, khắc phù văn nhỏ (DB ch.759)', ngan_lien),
 ('i00502', '27 Đồ', K.do, 'Thiên Bằng Chi Thệ', 'quyển trục nền đỏ, bốn chữ vàng, chữ bạc (ch.1367)', the_uoc),
 ('i00400', '43 Linh dịch', KM.dich, 'Thiên Diệp Lộ', KT + 'giọt sương lục', lambda: sang(la(44, 146, 52, 128, 30, '#7CC46A') + KM.giot_dich(Mau(p='#C8F0E4'), 98, 74, .8), '#B4ECC4')),
 ('i00446', *_y, 'Thiên Tang Thần Thụ', 'cây dâu, lá pha trà (ch.935). SL: tán xanh, quả tím', lambda: sang(KM.cay(Mau('#8CC45E', '#5E9438', '#A87C4C')) + ''.join(C(x, y, 5.5, '#7A3A8C', 2.4) for x, y in ((36, 58), (60, 30), (88, 62), (108, 40), (128, 62), (70, 70))), '#B8E88A', .92)),
 ('i00395', *_h, 'Thiên Thanh Hoa', KT + 'xanh da trời theo tên', lambda: hoa(6, 62, 20, '#8FD0F5', '#5AA4DC', '#FFF0B0', '#A9DCFF')),
 ('i00351', *_q, 'Thiên Linh Quả', KT + 'vàng lục', lambda: ve(KM.qua, '#C9DC6A', '#93A83A', '#5FA553', '#DDEE8A')),
 ('i00607', *_h, 'Thiên Đàm Hoa', KT + 'hoa quỳnh trắng', lambda: hoa(9, 66, 12, '#FFFFFF', '#E4E9F0', '#F5E08A', '#DCE6F4')),
 ('i00391', *_h, 'Thất Hà Liên', 'sen mới có ba màu, nổi trên nước trắng sữa (DB ch.415, ch.416)', lan_sen),
 ('i00414', '39 Linh sâm', KM.sam, 'Xích Tinh Chi', KT + 'nấm chi đỏ theo tên', lambda: chi('#D8403A', '#98221F', '#F0B49A', '#FF8A7A')),
 ('i00506', *_q, 'Hột Thanh La Quả', 'to bằng ngón cái, màu đỏ đậm (ch.1459)', lambda: sang(P('M80 18 C116 44 122 98 80 144 C38 98 44 44 80 18 Z', '#A8262A') + P('M80 18 C116 44 122 98 80 144 Q100 84 80 18 Z', '#741418', 0) + P('M80 18 C116 44 122 98 80 144 C38 98 44 44 80 18 Z', 'none') + L('M80 34 V126 M64 54 Q58 82 68 110', '#5E1216', 3), '#E88A84')),
 ('i00517', *_t, 'Lá Kim Lôi Trúc', 'lá trúc như đúc từ vàng ròng (ch.1454)', la_truc),
 ('i00647', 'Trâm', K.cham, 'Mộc trâm đen', 'trâm gỗ đen cổ xưa (DB ch.2274)', tram),
 ('i00431', *_q, 'Thiên Nguyên Quả', KT + 'vàng cam', lambda: ve(KM.qua, '#F5B04A', '#C47A1E', '#6FAE5E', '#FFCB7A')),
 ('i00454', '51 Xích', KM.khoa, 'Đại Chu Thiên Tinh Thần Liên', 'xiềng xích đen, hỏa diễm trắng ngà (DB ch.977, 993)', lambda: day_xich('#5E5C6A', '#E8DEB4', '', True)),
 ('i00525', '32 Chu', K.chu, 'Độc mộc (thuyền độc mộc)', 'thuyền đen dài, phù ấn đen nhánh (DB ch.1496)', doc_moc),
 ('i00625', *_l, 'Diệt Tiên Lệnh', KT + 'đỏ đen', lambda: lenh('#4A3A42', '#2A1E24', '#C8323C', '#E05A62')),
 ('i00581', *_l, 'Khiên Dẫn Lệnh', 'kỳ trước chỉ là một cây mộc côn (DB ch.1737)', con_go),
 ('i00399', *_l, 'Nghịch Tinh Lệnh', '"quỷ bài", có mặt quỷ (ch.487, DB). SL: màu xám lam', lambda: lenh('#6E7A92', '#465066', '#A9B8D0', '#A4B4D4', QUY)),
 ('i00428', *_l, 'Trụy Ma Lệnh', KT + 'tím đen', lambda: lenh('#6A5488', '#43325C', '#D0B4E8', '#B094DC', phu(((3, 80, 78, 3.4),), '#EBD8FF', 3.4))),
 ('i00633', *_l, 'Vạn Thú Bài', 'bài ngọc khắc muôn linh thú (DB)', van_thu),
 ('i00467', *_hoa, 'Cực Hàn Chi Diễm', 'năm loại: đen, trắng, lam, vàng, lục (DB)', ngu_diem),
 ('i00397', '46 Lôi cầu', KM.loi_cau, 'Thiên La Chân Lôi', 'viên châu tử sắc (DB)', lambda: nho(chau('#9A5CD8', '#64309C', '#C08AFF', '', 9, 36) + set4(14, '#C8A0FF', '#7A3AC0'), 1)),
 ('i00396', *_hoa, 'Thiên Đô Thi Hỏa', 'hỏa cầu nhỏ màu đen (DB ch.463)', hoa_cau),
 ('i00645', '46 Lôi cầu', KM.loi_cau, 'Tử Mẫu Thi Âm Lôi', 'châu xám trắng đầy tơ máu (DB ch.2247)', am_loi),
 ('i00425', '22 Bình', K.binh, 'Hỏa Linh Bình', 'bình phun hỏa diễm đỏ (ch.739)', hoa_binh),
 ('i00394', 'Ngọc bội', K.vong_tay, 'Bạch Tê Bội', 'ngọc bội lóe bạch quang (DB ch.446)', lambda: boi('#FAF7EC', '#D4CDB8', '#C8504A', '#EEE8D0')),
 ('i00556', 'Ngọc bội', K.vong_tay, 'Ngọc bội trong suốt', 'của Liễu Thủy Nhi (ch.1625)', lambda: boi('#E2F4FA', '#A9D3E6', '#5A9CD8', '#B4E4FA')),
 ('i00614', *_g, 'Chấn Nguyên Giản', 'nổ thành quang cầu vàng (ch.2130). SL: giản vàng', lambda: gian('#F4CF5A', '#B98A20', '#8A5E1C', '#FFD75A', 3)),
 ('i00576', '24 Sơn', K.son, 'Hạo Âm Hàn Phách Sơn', 'núi nhỏ trắng như tuyết, trong suốt (DB ch.2373)', nho_son),
 ('i00385', '27 Đồ', K.do, 'Hải Vực Đồ', 'bản đồ vùng biển (ch.503). SL: màu', hai_vuc),
 ('i00366', *_s, 'Khôi Lỗi Chân Kinh', KT + 'sách nâu gỗ', lambda: sach('#B4906A', '#7E5E3E', '#F4E6C8', '#DCC09A')),
 ('i00384', *_s, 'Kỳ Trùng Bảng', KT + 'sách lục, hình trùng', lambda: sang(KM.sach(Mau('#7FA873', '#547A4A', '#F2EED2')) + G(E(0, 4, 13, 17, '#F2EED2', 2.8) + C(0, -16, 6.5, '#F2EED2', 2.8) + L('M0 -10 V20 M-12 -2 L-21 -8 M-13 6 H-23 M-11 14 L-19 22 M12 -2 L21 -8 M13 6 H23 M11 14 L19 22 M-3 -22 L-8 -30 M3 -22 L8 -30', NET, 2.6), 'translate(66 84) rotate(-6)'), '#B4DCA4')),
 ('i00404', *_s, 'Sách da thú', 'sách da thú có chữ (ch.1151)', da_thu),
 ('i00519', 'Xá lợi', K.chau, 'Thiên Bằng Xá Lợi', KT + 'viên vàng nhạt, tinh thần lực bên trong', xa_loi),
 ('i00616', '18 Chuyên', K.chuyen, 'Thánh Chuyên', 'bốn khối chuyên, văn tự tím đen (ch.2036)', thanh_chuyen),
 ('i00339', *_s, 'Trường Sinh Kinh', 'bìa có ba chữ đen to (DB ch.7)', lambda: sach_chu('#C9B48A', '#8E7A52', '#F4EBD0', '#E8D8AC')),
 ('i00342', *_s, 'Di thư của Mặc đại phu', 'mấy trang tín thư (ch.61)', di_thu),
 ('i00440', *_g, 'Ngọc giản vàng', 'ghi Phật môn công pháp, màu vàng (DB)', lambda: gian('#F2D67A', '#BF9A3A', '#A8741A', '#FFE58A', 4)),
 ('i00382', *_s, 'Đan Đạo Bình Giám', KT + 'sách lam', lambda: sach('#8FB0D0', '#5A7EA4', '#F7F3E4', '#B4D0EC')),
 ('i00491', 'Tỳ bà', KM.but, 'Sá Linh Tỳ Bà', 'đàn tỳ bà trong quang cầu vàng (ch.1315). SL: màu thân', ty_ba),
 ('i00371', *_p, 'Hỏa Vân Phù', KT + 'đỏ cam', lambda: la_phu('#F2905A', '#C4502A', '#7E1E10', '#FFA870')),
 ('i00354', *_p, 'Kim Quang Chuyên phù bảo', 'phù bảo hóa Kim Quang Chuyên (ch.181), vẽ lá phù', lambda: la_phu('#F6D257', '#C08F1E', '#7A5210', '#FFD24A')),
 ('i00623', *_p, 'Phân Linh Phù', 'phù bạc (DB)', lambda: la_phu('#DDE3EC', '#98A4B8', '#5A6E94', '#C4D4EE')),
 ('i00445', *_p, 'Trấn Hồn Phù', 'phù màu đỏ (ch.933)', lambda: la_phu('#D23A3A', '#F2A08A', '#FFE4D0', '#FF6A64')),
 ('i00343', *_p, 'Kiếm phù', 'phù vẽ tiểu kiếm, hóa luồng sáng xám (ch.140, DB)', kiem_phu),
 ('i00368', *_p, 'Phù bảo tiểu thước', 'hóa vô số tiểu thước màu xanh (DB ch.325)', phu_thuoc),
 ('i00649', *_p, 'Phù lục màu vàng kim', 'phù dán trên hộp ngọc (ch.2432)', lambda: la_phu('#EFBF3A', '#FFF0B8', '#A8322A', '#FFD75A')),
 ('i00345', *_p, 'Ẩn Thân Phù', KT + 'xám nhạt', lambda: la_phu('#E4E6E8', '#B4BAC2', '#8A929E', '#D4DAE2')),
 ('i00572', 'Quan tài', KM.tui, 'Huyết Tinh Quan', KT + 'quan tài tinh thạch đỏ máu', quan_tai),
 ('i00584', '53 Túi', KM.tui, 'Túi kim sắc', 'túi vàng kim (DB ch.1752)', lambda: ve(KM.tui, '#F2C23E', '#BD8A1C', '#A8322A', '#FFD24A')),
 ('i00503', *_n, 'Tinh hạch', 'lăng trụ trắng cỡ nắm tay (DB ch.1363)', lang_tru),
 ('i00539', *_n, 'Ma hạch thánh giai', 'châu cỡ trứng chim, tỏa chân ma khí (DB ch.1570). SL: đen tím', lambda: nho(suong('mtg', ((40, 96, 28, 28), (122, 66, 28, 30), (84, 128, 40, 20)), '#3E3654', .55, 10) + hao(vien(80, 80, 40, '#4C4462', '#282238'), ('#8A78C0', 8, 6, .8), TR), .94)),
 ('i00356', *_n, 'Nội đan Huyết Tuyến Giao', 'viên cầu sáng màu trắng (DB ch.208)', lambda: chau('#FFFDF8', '#E4DCD4', '#F6C4C0', '', 14, 42)),
 ('i00565', *_n, 'Nội đan Phi Hồng Ngư', 'có mấy vạn viên (DB). SL: màu hồng', hong_ngu),
 ('i00569', *_n, 'Yêu đan Ám Thú Vương', 'viên vàng cỡ ngón cái (DB ch.1677)', lambda: chau('#F0BE3C', '#B8841A', '#6E6480', '', 13, 38)),
 ('i00574', *_v, 'Bổ Nguyên Đan', KT + 'xanh lá', lambda: dan('#8CC47A', '#588E48', '#F0FBE0', '#B4E8A4', 1)),
 ('i00488', *_v, 'Hoán Tâm Đan', 'ba bình ngọc xanh (ch.1273)', lambda: ba_binh('#6FBFA4', '#43896F', '#D4F0E0', '#A4E8CE')),
 ('i00380', *_v, 'Huyết Ngưng Ngũ Hành Đan', KT + 'đỏ huyết', lambda: dan('#B8242E', '#7A101A', '#F6C8A0', '#F0585E', 2)),
 ('i00437', *_v, 'Hạo Nguyên Đan', 'viên nhỏ như hạnh nhân, màu hỏa hồng (ch.854)', lambda: sang(P('M80 28 C112 50 122 98 80 132 C38 98 48 50 80 28 Z', '#EE5A34') + P('M80 28 C112 50 122 98 80 132 Q104 84 80 28 Z', '#B4341A', 0) + P('M80 28 C112 50 122 98 80 132 C38 98 48 50 80 28 Z', 'none'), '#FF8A5A', .86, 11)),
 ('i00344', *_v, 'Hủ Tâm Hoàn', KT + 'độc dược tím đen', lambda: dan('#5E4468', '#38263E', '#C8A4D4', '#9A78A8', 1)),
 ('i00523', *_v, 'Liệt Dương Thần Đan', 'hộp ngọc đỏ sẫm, đan xích mang chói mắt (ch.1479)', lambda: hop_dan('#8A2026', '#5E1218', '#F0D8C4', '#F2502E', '#B02A14', '#FF7A4A')),
 ('i00472', *_v, 'Ma Nguyên Đan', KT + 'đen tím', lambda: dan('#46405A', '#282236', '#A894E0', '#8A78C0', 2)),
 ('i00340', *_v, 'Thi Trùng Hoàn', KT + 'xám lục', lambda: dan('#8E9478', '#5E644C', '#E0E4C8', '#B4BA9A')),
 ('i00615', *_v, 'Tiên Hồn Đan', 'luyện từ chân hỏa, chân hồn (ch.2013). SL: trắng vàng', lambda: dan('#FBF3D8', '#DCC68A', '#D9A02C', '#FFE9A0', 1))]
BO = {'i00409': 'phương pháp', 'i00514': 'bảng xếp hạng, G-154', 'i00552': 'linh khu, G-155', 'i00460': 'thần thông', 'i00365': 'công pháp', 'i00564': 'nhóm đồ vật', 'i00560': 'loại văn tự', 'i00501': 'sinh vật', 'i00417': 'cấm chế', 'i00512': 'nhóm linh dược', 'i00586': 'khí', 'i00626': 'khí', 'i00544': 'lực bản nguyên'}
if __name__ == '__main__':
    import hang_d1, hang_d2
    co = [v[0] for d in (hang_d1.DS, hang_d2.DS, DS) for v in d]; can = {r['id'] for r in csv.DictReader(open(D / 'phan-loai.tsv', encoding='utf-8'), delimiter='\t') if r['hang'] == 'D' and 'Khôi lỗi' not in r['khung']}
    print('vẽ', len(co), 'trùng', len(co) - len(set(co)), 'thiếu', can - set(co) - set(BO), 'lạ', set(co) - can)
    bang('hang-d3', DS)
