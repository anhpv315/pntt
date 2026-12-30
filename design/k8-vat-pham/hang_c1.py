"""Hạng C, lô 1: 23 món binh khí, châu, hoàn, kính, ấn, đỉnh, sơn trên khung 01-33. ch. = số file data/chapters, đã mở chương gốc; DB ch. = từ dữ liệu trích, chưa mở. Chạy: python3 hang_c1.py -> hang-c1.png"""
import math
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b1 import chau, vien
from hang_b2 import suong
from khung_moi import cat, tron
TR = ('#FFFFFF', 3, 3, 1); NGU = ('#F2C53D', '#5DC46F', '#4F9BE8', '#F0644C', '#F4F1E8')
def ve(khung, mau, sang, k=.9): return nho(hao(khung(Mau(*mau)), (sang, 8, 6, .75), TR), k)

def ngan_kiem():
    """Khung 01. ch.198, 319: cự kiếm màu bạc; DB ch.204: luyện bằng ngân tinh."""
    return ve(K.kiem, ('#E4EAF1', '#A9B5C5', '#C3CCDA'), '#B9CBE6')
def tu_tuong():
    """Khung 08. ch.980: thước ngọc màu trắng ngà; ch.983: phỏng chế thông thiên linh bảo. Không tả hoa văn."""
    return ve(K.thuoc, ('#FBF6E6', '#DDD3B8', '#EFE4C4'), '#F0E2B4')
def huyet_toan():
    """Khung 10, một mũi. DB ch.326: vật hình tiêm trùy màu đỏ dài một tấc; ch.338: phóng ra như ám khí."""
    d = 'M80 4 L98 104 Q100 122 80 128 Q60 122 62 104 Z'
    s = P(d, '#D2303A') + cat(d, P('M80 4 L98 104 Q100 122 80 128 Q92 80 80 4 Z', '#96182A', 0)) + P(d, 'none') + P('M66 122 H94 L88 146 Q80 152 72 146 Z', '#7A1420')
    return nho(hao(quay(s, 40), ('#FF5A52', 9, 6, .75), TR), .9)
def hong_tuyen():
    """Khung 10. ch.356: mười ba đạo phi châm; DB ch.351: màu đỏ, hóa tơ đỏ như lưới. Vẽ đủ 13 cây."""
    mot = P('M80 14 L83.4 46 L81.4 118 H78.6 L76.6 46 Z', '#E03A36', 2.2) + C(80, 121, 3.4, '#FFC9B8', 2.2)
    return nho(hao(''.join(G(mot, f'rotate({(i-6)*7:.1f} 80 172)') for i in range(13)), ('#FF6A5A', 6, 5, .75), TR), .74)
def ba_la():
    """ch.455: vòng đeo tay trong suốt, bốn hạt châu lớn nhỏ khác nhau, tỏa thanh quang nhàn nhạt; DB: hạt như gỗ mà không phải gỗ, như vàng mà không phải vàng."""
    s = C(80, 80, 50, 'none', 9) + C(80, 80, 50, 'none', 4, '#D9F1EC') + ''.join(vien(x, y, r, '#C99A4C', '#94692A') for x, y, r in ((80, 30, 14), (128, 92, 17), (74, 130, 21), (31, 76, 12)))
    return nho(hao(s, ('#8FE0CB', 9, 7, .8), TR), .9)
def han_bang():
    """Khung 12. ch.446: lóe bạch quang, hàn ý lạnh buốt."""
    return ve(chau, ('#F2F9FD', '#BCD8EA', '#9CC4DD'), '#A9D8F5')
def ngu_sac_chau():
    """Khung 12, bỏ đế. ch.508: sáu viên, trong bụng phát ánh sáng mờ nhạt; DB ch.504: luyện từ bộ xương hóa ngũ sắc. Vẽ ba viên."""
    def v(i, x, y, r):
        q = ''.join(suong(f'nsc{i}{j}', ((x + r*.6*math.cos(math.radians(a)), y + r*.6*math.sin(math.radians(a)), r*.6, r*.55),), c, 1, r*.16) for j, (a, c) in enumerate(zip((-130, -50, 20, 100, 180), NGU)))
        return hao(C(x, y, r, '#FFF8E6'), ('#F4E6B4', 7, 6, .8), TR) + cat(tron(x, y, r), q) + C(x, y, r, 'none', 3.4)
    return nho(v(0, 80, 46, 27) + v(1, 45, 104, 27) + v(2, 115, 104, 27), .94)
def tu_u():
    """Khung 12. DB ch.944: viên châu màu tím to bằng nắm tay, vầng sáng nhè nhẹ; ch.948: trôi nổi trên đầu."""
    return ve(chau, ('#8E5CD0', '#5E349A', '#CDB2EE'), '#B58AF0')
def moc_sinh():
    """Khung 12. ch.1155, 1157: chỉ tả công dụng, luyện từ linh mộc. Màu lục và nâu gỗ: suy luận."""
    return ve(chau, ('#7DBB5C', '#4C8A3E', '#A87E4E'), '#A6E07C')
def ly_thuy():
    """Khung 12. ch.1594: viên châu màu lam, lam quang chói mắt; DB ch.1690: cỡ ngón cái."""
    return nho(hao(chau(Mau('#3E8FE0', '#2562AC', '#A9D3F7')), ('#4FA6FF', 13, 7, .85), ('#E0F0FF', 5, 4, 1)), .84)
def chu_tuoc():
    """Khung 13. DB ch.202: vòng tròn màu hồng; ch.202, 697: biến lớn chụp xuống, hỏa quang rực lên. Quầng lửa nhòe, không vẽ ngọn lửa đặc."""
    lua = suong('ctl', ((80, 40, 62, 34), (40, 60, 26, 40), (120, 56, 26, 44), (80, 14, 18, 24)), '#FF8A3A', .75, 9)
    return nho(lua + hao(K.hoan(Mau('#F07A8C', '#C04A60', '#FFD9A8')), ('#FF6A3A', 8, 6, .75), TR), .86)
def cam_ma():
    """ch.1014: năm chiếc thúy hoàn, phát lục quang, vây khốn cự lang."""
    v = lambda x, y: C(x, y, 24, 'none', 12) + C(x, y, 24, 'none', 6, '#3FAE6E') + L(f'M{x-20} {y-13} A24 24 0 0 1 {x+4} {y-23.6}', '#B5F0C8', 2.6)
    return nho(hao(''.join(v(*q) for q in ((52, 42), (108, 42), (30, 92), (130, 92), (80, 120))), ('#6FE09A', 7, 6, .8), TR), .9)
def di_thien():
    """Khung 14. ch.969: chiếc xuyến luyện chế bằng bạch cốt; ch.976: bóng trắng khổng lồ. Màu xương; các đốt tròn theo khung."""
    return ve(K.vong_tay, ('#F4EEDC', '#D3C8A8', '#DCCFAE'), '#E6DDC0')
def phong_linh():
    """Khung 16. ch.538, 543: chỉ tả phát tác trong cơ thể Hàn Lập, không tả hình. Màu lam lục (gió): suy luận."""
    return ve(K.kinh, ('#D4F0EC', '#7FBFB6', '#8CC9BE'), '#A5E6DA')
def ngung_quang():
    """Khung 16. ch.808: bắn ngũ sắc quang trụ từ trên trời xuống. Màu thân gương không tả; năm màu vẽ thành quầng."""
    q = ''.join(suong(f'nq{i}', ((80 + 62*math.cos(math.radians(a)), 80 + 62*math.sin(math.radians(a)), 32, 32),), c, .8, 9) for i, (a, c) in enumerate(zip((-90, -18, 54, 126, 198), ('#F2C53D', '#5DC46F', '#4F9BE8', '#A56BEA', '#F0644C'))))
    return nho(q + hao(K.kinh(Mau('#F4F8FC', '#AFC0D2', '#D9E0EA')), TR), .84)
def dieu_am():
    """Khung 16. ch.917, 919, 1011: nhìn thấu dịch dung, không tả hình. Màu vàng đồng: suy luận."""
    return ve(K.kinh, ('#FFF6D8', '#C9A24E', '#E0B95A'), '#F7D98A')
def quang_am():
    """DB ch.1984: cổ kính hình lăng trụ, đen như mực, hóa luồng hắc quang; ch.2048: quầng sáng xám. Khung 16 tám cạnh, tô đen."""
    s = K.kinh(Mau('#4B4E5C', '#24252E', '#33343F')); s = s.replace(L('M54 72 Q60 54 78 48', '#fff', 6), L('M54 72 Q60 54 78 48', '#A3A7B8', 5)).replace(L('M70 15 H90 M70 22 H77 M83 22 H90', NET, 3), L('M70 15 H90 M70 22 H77 M83 22 H90', '#A3A7B8', 2.6))
    return nho(hao(s, ('#7E8192', 10, 7, .8), TR), .88)
def an_(mau, sang, them=''): return nho(hao(K.an(Mau(*mau)) + them, (sang, 8, 6, .75), TR), .9)
def binh_son():
    """Khung 17. DB ch.1017: tiểu ấn ôn nhuận như ngọc, mặt ngoài tầng tầng ký hiệu vàng bạc lúc sáng lúc tối; ch.1017: vạn đạo ánh sáng mờ. Ký hiệu là nét giả trên đế ấn."""
    k = phu(((0, 40, 142, 1.05), (3, 80, 142, 1.05), (2, 120, 142, 1.05)), '#C98F1A', 2.3) + phu(((2, 60, 142, 1.05), (1, 100, 142, 1.05)), '#7E8CA6', 2.3)
    return an_(('#DCEBDD', '#A9C6AE', '#F3F8EC'), '#F0DC9A', k)
def thien_cuong():
    """Khung 17. ch.1607: ngân sắc tiểu ấn hình dạng cổ xưa, lớn năm sáu tấc, dưới đáy ba chữ cổ "Thiên Cương Ấn". Chữ ở đáy nên không thấy trong hình."""
    return an_(('#D5DCE6', '#98A4B6', '#EEF2F7'), '#B9CBE6')
def huyet_ty():
    """Khung 17. ch.2399: tiểu ấn màu đỏ máu to gần một tấc."""
    return an_(('#C4262E', '#8A141F', '#F07A6A'), '#FF4A42')
def can_lam():
    """Khung 19. ch.1059: tiểu đỉnh trong đoàn lam quang; ch.1069: trong đỉnh toát ra vô số lam sắc hỏa diễm, cả đỉnh lam quang đại phóng. Lửa vẽ thành quầng nhòe."""
    q = suong('cld', ((80, 28, 40, 26), (54, 40, 18, 28), (108, 38, 18, 30), (82, 6, 13, 18)), '#4FA6FF', .8, 8)
    return nho(q + hao(K.dinh(Mau('#4C90D6', '#2C62A2', '#A9D3F5')), ('#5FB4FF', 8, 6, .8), TR), .86)
def hoa_dinh():
    """Khung 19. ch.1074: hỏa đỉnh nhỏ vài tấc, hồng quang bắn ra, hỏa quang bành trướng. Màu thân đỏ: suy luận theo hồng quang."""
    q = suong('hdd', ((80, 28, 40, 26), (54, 40, 18, 28), (108, 38, 18, 30), (82, 6, 13, 18)), '#FF8A3A', .8, 8)
    return nho(q + hao(K.dinh(Mau('#D2503A', '#96301F', '#F5C060')), ('#FF7A4A', 8, 6, .8), TR), .86)
def thai_at():
    """Khung 24. ch.1634: ngọn núi màu xanh, thanh quang chớp động, thuộc Nguyên Hợp Ngũ Cực Sơn."""
    return ve(K.son, ('#4FAE8C', '#2C7A60', '#BFF0DA'), '#6FE6BE', .88)

DS = [('01 Phi kiếm', K.kiem, 'Ngân Kiếm', ngan_kiem), ('08 Thước', K.thuoc, 'Tứ Tượng Xích', tu_tuong), ('10 Châm', K.cham, 'Huyết Linh Toản', huyet_toan), ('10 Châm', K.cham, 'Hồng Tuyến Độn Quang Châm', hong_tuyen), ('12 Châu', K.chau, 'Bà La Châu', ba_la), ('12 Châu', K.chau, 'Hàn Băng Châu', han_bang),
      ('12 Châu', K.chau, 'Ngũ Sắc Châu', ngu_sac_chau), ('12 Châu', K.chau, 'Tử U Châu', tu_u), ('12 Châu', K.chau, 'Mộc Sinh Châu', moc_sinh), ('12 Châu', K.chau, 'Ly Thủy Châu', ly_thuy), ('13 Hoàn', K.hoan, 'Chu Tước Hoàn', chu_tuoc), ('13 Hoàn', K.hoan, 'Cấm Ma Hoàn', cam_ma),
      ('14 Vòng', K.vong_tay, 'Di Thiên Trạc', di_thien), ('16 Kính', K.kinh, 'Phong Linh Kính', phong_linh), ('16 Kính', K.kinh, 'Ngưng Quang Bảo Kính', ngung_quang), ('16 Kính', K.kinh, 'Diệu Âm Bảo Kính', dieu_am), ('16 Kính', K.kinh, 'Quảng Âm Bảo Kính', quang_am), ('17 Ấn', K.an, 'Bình Sơn Ấn', binh_son),
      ('17 Ấn', K.an, 'Thiên Cương Ấn', thien_cuong), ('17 Ấn', K.an, 'Vạn Linh Huyết Tỷ', huyet_ty), ('19 Đỉnh', K.dinh, 'Càn Lam Đỉnh', can_lam), ('19 Đỉnh', K.dinh, 'Thông Linh Hỏa Đỉnh', hoa_dinh), ('24 Sơn', K.son, 'Thái Ất Thanh Sơn', thai_at)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-c1', G(''.join(o(10 + i % 6 * 192, 10 + i // 6 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(1170*k), round(842*k))
