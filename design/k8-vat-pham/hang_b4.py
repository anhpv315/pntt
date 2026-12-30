"""Hạng B trên khung mới, lô 1: 25 món đan, phù, dịch, lệnh, thoi, bút. ch. = số file data/chapters, đã mở chương gốc; DB ch. = từ dữ liệu trích, chưa mở. Chạy: python3 hang_b4.py -> hang-b4.png"""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, hao
from hang_b2 import suong
from hang_a2 import la_phu
from khung_moi import cat, vien

def dan(c, t, x, sang, kieu=3, them=''):
    """Khung 34; kieu 3 = như khung, 1 = một viên lớn, 2 = hai viên."""
    m = Mau(c, t, x)
    s = {3: lambda: KM.dan(m), 1: lambda: vien(m, 80, 84, 42, True), 2: lambda: vien(m, 116, 54, 24) + vien(m, 64, 100, 40, True)}[kieu]()
    return nho(them + hao(s, (sang, 7, 6, .7), ('#FFFFFF', 3, 2.5, .9)), .92)
def kim_tuy():
    """ch.27, 137: không tả hình. Màu vàng kim: suy luận từ tên."""
    return dan('#D9A441', '#A87420', '#FFF0B8', '#F5C95A', 2)
def dinh_nhan():
    """ch.154, 493, 620: một viên giữ dung nhan, không tả hình. Màu hồng phấn: suy luận từ công dụng trú nhan."""
    return dan('#F4B9C6', '#D98A9E', '#FFF1F4', '#F9B4C6', 1)
def dang_long():
    """ch.1464: luyện từ Chi Long Quả, trong quả như có tiểu long; đan không tả hình. Màu cam đỏ: suy luận."""
    return dan('#E9783A', '#B8501F', '#FFE0B0', '#FF9A55')
def thanh_linh():
    """"Tán" là thuốc bột, không phải viên. ch.31, 70, 195: chỉ nói công dụng giải độc. Vẽ gói giấy mở với đống bột; màu xanh nhạt suy luận từ chữ "thanh"."""
    giay = 'M80 60 L146 92 L80 140 L14 92 Z'
    bot = 'M44 94 C54 88 62 66 80 58 C98 66 106 88 116 94 C108 108 52 108 44 94 Z'
    s = P(giay, '#FBF6E8') + cat(giay, P('M80 140 L146 92 L112 76 L84 112 Z', '#E3DAC2', 0)) + P(giay, 'none') + L('M47 76 L80 100 L113 76', '#CFC4A8', 2.4)
    s += P(bot, '#A9DDBB') + cat(bot, P('M84 50 C100 70 104 90 82 110 H124 V60 Z', '#7DBE97', 0)) + P(bot, 'none') + ''.join(C(x, y, r, '#8CCBA5', 1.8) for x, y, r in ((36, 98, 2.6), (56, 114, 2.8), (104, 113, 2.6), (122, 97, 2.4), (80, 120, 2.4)))
    return nho(hao(s, ('#A5E3BE', 7, 6, .75), ('#FFFFFF', 3, 2.5, .9)), .92)
def boi_anh():
    """ch.1032: viên thuốc bằng ngón cái, màu xanh biếc, hương khí sực nức."""
    return dan('#46B77E', '#2B8458', '#D4F7DF', '#6FE0A6', 1)
def diet_tran():
    """ch.1293: đựng trong bình nhỏ màu trắng ngà, chạm nhiều hoa văn cổ, có ba chữ cổ; viên đan không tả. Vẽ bình và một viên; chữ là nét giả, màu đan suy luận."""
    d = 'M62 34 H88 V48 C88 58 112 70 112 100 C112 130 100 144 75 144 C50 144 38 130 38 100 C38 70 62 58 62 48 Z'
    s = P(d, '#FAF5E6') + cat(d, P('M92 50 C110 96 100 126 62 146 H120 V50 Z', '#E2D8BE', 0) + L('M30 78 Q75 86 120 78 M30 128 Q75 136 120 128', '#B9A77A', 2.4)) + P(d, 'none') + R(56, 24, 38, 12, '#E2D8BE', 5) + P('M62 24 Q75 10 88 24 Z', '#FAF5E6')
    s += phu(((0, 75, 92, 1.1), (2, 75, 105, 1.1), (3, 75, 118, 1.1)), '#8A7446', 2.4)
    return nho(hao(s, ('#EBDDB0', 8, 6, .8), ('#FFFFFF', 3, 3, 1)) + hao(vien(Mau('#F0E3BE', '#CDB988', '#9A8248'), 130, 128, 18, True), ('#F5DF9A', 4, 4, .7)), .92)
def chan_hon(kieu='B'):
    """DB ch.2332: to cỡ quả trứng gà, vàng rực rỡ, ngoài có ánh sáng bạc, tia sáng màu ngà bay quanh; ch.2423: ánh vàng rực rỡ. User 2026-12-30: tia là tia sáng vàng mảnh, phát quang."""
    if kieu == 'A': d = 'M22 100 C20 60 50 24 96 24 M138 60 C142 104 108 142 62 140 M34 124 C52 146 84 150 106 140 M54 34 C76 16 112 18 130 42'
    elif kieu == 'B': d = ''.join(f'M{80+r0*math.cos(a):.1f} {82+r0*math.sin(a):.1f} L{80+r1*math.cos(a):.1f} {82+r1*math.sin(a):.1f} ' for i in range(16) for a, r0, r1 in ((math.radians(i*22.5), 47, 72 if i % 2 else 60),))
    else: d = 'M12 98 C30 132 128 108 148 62 M14 64 C40 34 126 58 146 104 M80 12 C44 30 46 126 80 152'
    tia = suong_net('chd', d)
    return nho(hao(vien(Mau('#F4C430', '#C08F1A', '#FFF6CF'), 80, 82, 36), ('#C9D3E4', 14, 8, .95), ('#FFFFFF', 6, 5, 1)) + tia, .94)
def suong_net(id_, d):   # tia sáng mảnh phát quang: quầng nhòe dưới, lõi sáng trên
    return f'<filter id="{id_}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="2.6"/></filter><g filter="url(#{id_})">{L(d, "#FFC21F", 6)}</g>' + L(d, '#F7B500', 2.2) + L(d, '#FFF6C8', .9)
def tao_hoa():
    """ch.724, 800: luyện từ Linh Chúc Quả; đan không tả hình. Màu đỏ: suy luận theo quả."""
    return dan('#DB4A35', '#A52C1E', '#FFD9C2', '#FF7A5A', 1)
def hac_viem():
    """ch.1326: ba đoàn đan hoàn đen nhánh to bằng ngón tay cái, bắn ra hóa thành ba con hỏa phượng màu đen. Vẽ ba viên bằng nhau, quầng lửa đen xám; không vẽ phượng."""
    m = Mau('#35323C', '#1C1A21', '#8D879B'); ds = ((80, 48), (44, 106), (116, 106))
    return nho(''.join(suong(f'hv{i}', ((x, y - 10, 30, 32),), '#4A4458', .55, 7) for i, (x, y) in enumerate(ds)) + ''.join(hao(vien(m, x, y, 27, True), ('#FFFFFF', 2.5, 2, .9)) for x, y in ds), .92)
def dinh_linh():
    """ch.602, 618: không tả hình. Màu tím nhạt: suy luận (định tâm, giảm tâm ma)."""
    return dan('#A78BD4', '#7A5DAE', '#F0E6FF', '#BFA2F0', 1)
def tuyet_phach():
    """ch.821, 900: đan hoàn tăng băng hàn lực, đã dùng hơn mười viên; không tả màu. Trắng xanh băng: suy luận từ tên."""
    return dan('#E3F2FB', '#A9CDE6', '#7DB4DA', '#9CD2F5')
def van_dieu():
    """ch.1497, 1498: không tả hình, chỉ biết quý hơn Kim Huyết hoàn. Màu xanh lục ngả vàng: suy luận."""
    return dan('#B9C94A', '#86952A', '#FBFBD0', '#D6E36A', 2)
def truu_tuy():
    """ch.19: màu phấn hồng, có mùi hôi kỳ dị."""
    return dan('#F08FB0', '#C7628A', '#FFE3EC', '#F7A8C2')

def giap_nguyen(kieu='A'):
    """ch.1560: phù triện màu bạc, ném ra hóa hai đạo đạm kim sắc; ch.1438: thành hai giáp sĩ hoàng kim chiến giáp. User 2026-12-30: chỉ phù văn, không vẽ giáp."""
    g = {'A': None, 'B': phu(tuple((i % 4, 80, 38 + i*22, 1.6) for i in range(5)), '#B07A12', 2.6), 'C': phu(tuple((i % 4, x, 36 + j*18, 1.15) for j in range(6) for i, x in ((j, 70), (j + 2, 90))), '#B07A12', 2.4)}[kieu]
    return la_phu('#DDE3EC', '#98A4B8', '#B07A12', '#F2CB62', '#FFFFFF', g)
def hoa_linh():
    """DB ch.929: phù như vật sống không ngừng vặn vẹo trong tay, thanh quang; ch.1283: linh phù thúy lục sắc. Vẽ lá phù uốn lượn."""
    d = 'M44 14 Q74 2 104 14 C122 50 92 82 112 116 Q118 132 114 148 Q84 160 54 148 C42 116 66 84 50 52 Q42 32 44 14 Z'
    s = P(d, '#4FB87B') + cat(d, P('M92 6 C110 50 80 84 100 118 Q106 136 100 156 H124 V4 Z', '#2F8A57', 0)) + P(d, 'none') + phu(((0, 73, 32, 1.7), (2, 80, 58, 1.6), (3, 78, 84, 1.7), (1, 81, 110, 1.6), (2, 84, 132, 1.3)), '#E6FFE6', 2.4)
    return nho(hao(s, ('#6FE39A', 9, 6, .8), ('#E8FFE9', 3, 3, 1)), .88)
def pha_gioi():
    """ch.1020: phá giới phù màu vàng nhạt; ch.1076: phù văn phiêu động, linh quang chớp lóe."""
    return la_phu('#F9E9A6', '#D8B44C', '#B9851F', '#F7D860', '#FFFBE0') + phu(((1, 18, 52, 1.5), (3, 22, 112, 1.3), (0, 143, 52, 1.4), (2, 140, 108, 1.5)), '#C99A2E', 2.4)
def thien_qua():
    """ch.1706: ngân sắc phù lục, loại ngân khoa văn phù triện, có đặc tính công kích, huyễn hóa Thiên Qua Nhận. Ngân khoa văn là nét giả."""
    v = phu(tuple((i % 4, x, y, 1.15) for i, (x, y) in enumerate((x, y) for y in (34, 52, 70, 88, 106, 124) for x in (70, 90))), '#4C6C9C', 2.4)
    return la_phu('#E9EDF4', '#8FA2C0', '', '#A9BDE0', '#FFFFFF', v)
def dinh_than():
    """ch.56: miếng giấy vàng; ch.137: vẽ bằng đan sa nên nét đỏ; ch.74: bản của Mặc đại phu màu bạc (DB). Vẽ bản giấy vàng."""
    return la_phu('#F2C94F', '#F2C94F', '#C5372A', '#F7DC8A')
def cuu_cung(kieu='A'):
    """ch.1838: khi thi triển hiện cụm đền đài lầu các mờ ảo, phóng hào quang; lá phù không tả, màu suy luận. User 2026-12-30: chỉ là lá phù, không vẽ phức tạp."""
    g = None if kieu == 'A' else phu(tuple((i % 4, 80 + (j - 1)*13, 46 + i*22, 1.2) for i in range(3) for j in range(3)), '#A8741A', 2.4) + phu(((0, 80, 118, 1.7),), '#A8741A', 2.6) if kieu == 'B' else phu(tuple((i % 4, 80, 38 + i*22, 1.6) for i in range(5)), '#8E3B2A', 2.6)
    return la_phu('#FBF1D0', '#D9A93C', '#A8741A', '#F7D26A', '#FFFFFF', g)
def minh_thanh(kieu='A'):
    """ch.625: đựng trong bình nhỏ, giọt to bằng nắm tay. Màu nước xanh trong: suy luận. User 2026-12-30: bỏ chi tiết rườm rà."""
    m = Mau('#DCE8EE', '#AFC4CF', '#8ED3EE'); a = (('#5FC0F0', 8, 6, .8), ('#FFFFFF', 3, 3, 1))
    if kieu == 'A': return nho(hao(KM.dich(m), *a), .9)
    if kieu == 'B': return nho(hao(KM.giot_dich(m, 80, 92, 1.45), *a), .9)
    s = KM.dich(m); return nho(hao(s[:s.index(KM.giot_dich(m, 42, 125, .7))] + KM.giot_dich(m, 38, 112, .95), *a), .9)
def hong_la():
    """ch.1693, 1726: rượu chế từ Hồng La quả; không tả màu và đồ đựng. Vẽ vò rượu và chén; màu đỏ hồng suy luận từ tên."""
    d = 'M46 46 H92 C96 60 122 68 122 100 C122 132 104 146 69 146 C34 146 16 132 16 100 C16 68 42 60 46 46 Z'
    v = P(d, '#B9573F') + cat(d, P('M94 40 C122 96 100 134 50 148 H130 V40 Z', '#8C3A29', 0)) + P(d, 'none') + P('M40 46 Q42 22 69 20 Q96 22 98 46 Q69 54 40 46 Z', '#E8453A') + L('M43 45 Q69 53 95 45', '#F5C95A', 5)
    nhan = P('M69 74 L93 98 L69 122 L45 98 Z', '#FBEBC8', 3) + phu(((0, 69, 98, 1.6),), '#A8322A', 2.8)
    chen = P('M100 118 H152 Q150 146 126 146 Q102 146 100 118 Z', '#FBF6EA') + E(126, 118, 26, 8, '#F0566A', 3.2)
    return nho(hao(v + nhan + chen, ('#FF9A8A', 7, 6, .7), ('#FFFFFF', 3, 3, 1)), .92)
def han_tuy():
    """ch.937: giọt chất lỏng màu bạc trông như hạt châu từ bình bắn ra, quay tròn; ch.914 (DB): ngân châu. Bình theo khung, màu bình suy luận."""
    m = Mau('#C9DCEA', '#93B4CC', '#EEF2F6'); s = KM.dich(m); i = s.index(KM.giot_dich(m, 42, 125, .7)); s = s[:i]
    chau = C(40, 116, 25, '#E3E8EE') + P('M52 95 A25 25 0 0 1 34 140 Q58 128 52 95 Z', '#A9B4C2', 0) + C(40, 116, 25, 'none') + L('M24 112 A17 17 0 0 1 34 100', '#FFFFFF', 4)
    return nho(hao(s, ('#BBD8EE', 7, 6, .75), ('#FFFFFF', 3, 3, 1)) + hao(chau, ('#8FC4F0', 9, 6, .85), ('#FFFFFF', 3, 3, 1)) + L('M8 104 A36 36 0 0 1 22 84 M72 128 A36 36 0 0 1 58 148', '#9DB9D2', 3.2), .92)
def nghiem_han():
    """ch.1524: lệnh bài cổ xưa dài nửa thước, một mặt kim quang, một mặt ngân mang, vô số hoa văn như cổ văn, một góc đã bị vỡ. Hai mặt vẽ thành hai tấm chồng nhau; cổ văn là nét giả."""
    v = 'M50 14 H110 L122 28 V126 L104 146 H56 L38 132 V28 Z'; vo = 'M50 14 H110 L122 28 V126 L104 146 H66 L62 134 L52 130 L48 118 L38 114 V28 Z'
    def tam(d, c, t, x, n): return P(d, c) + cat(d, P('M108 10 H126 V150 H96 L108 120 Z', t, 0)) + P(d, 'none') + L('M51 104 V34 L56 27 H104 L109 34 V120 L98 133 H78', x, 3) + phu(tuple((i % 4, a, b, 1.15) for i, (a, b) in enumerate((a, b) for b in (44, 64, 84, 104) for a in (68, 92))), n, 2.3)
    s1, s2 = tam(v, '#DCE2EA', '#A9B4C4', '#7F8DA3', '#5F6D85'), tam(vo, '#F0C24B', '#BC8A24', '#8F6414', '#7A5210')
    return nho(hao(G(s1, 'translate(52 2) rotate(14 80 80) scale(.8)'), ('#BFD0E8', 8, 6, .85), ('#FFFFFF', 3, 3, 1)) + hao(G(s2, 'translate(-10 22) rotate(-7 80 80) scale(.84)'), ('#FFCF52', 8, 6, .75), ('#FFFFFF', 3, 3, 1)), .9)
def nhat_nguyet():
    """Khung 54. ch.997: phóng ra kim ngân lưỡng đạo quang hoa rồi hiện nguyên hình linh toa; ch.983: cự toa chở hai người. Nửa vàng nửa bạc."""
    d, n = 'M80 2 C104 40 106 118 80 158 C54 118 56 40 80 2 Z', 'M80 2 C104 40 106 118 80 158 Z'
    s = quay(P(d, '#F0C24B') + P(n, '#D3DBE6', 0) + P('M80 2 C104 40 106 118 80 158 Q96 80 80 2 Z', '#A5B1C3', 0) + P(d, 'none') + L('M80 4 V156', NET, 3) + P('M80 48 C68 64 68 96 80 112 Z', '#FFF0BC', 3) + P('M80 48 C92 64 92 96 80 112 Z', '#F6F9FC', 3))
    return nho(hao(s, ('#FFCF52', 10, 7, .7), ('#EAF1FA', 5, 4, 1)), .88)
def kim_truc():
    """Khung 55. ch.136: bút lông màu vàng tỏa ánh vàng rực, tên kim trúc; ngòi lông Kim Tình Viên, thân kim tinh và ô thiết. Đốt trúc trên thân: suy luận từ tên."""
    s = K.quay(R(73, 4, 14, 94, '#F2C23E', 5) + R(81, 8, 5, 88, '#C08F1E', 2, 0) + R(73, 4, 14, 94, 'none', 5) + ''.join(R(70.5, y, 19, 5.5, '#FFE48A', 2.7, 2.6) for y in (26, 49, 72)) + R(70, 92, 20, 14, '#3D3A44', 4) + P('M70 106 H90 Q98 126 80 156 Q62 126 70 106 Z', '#E9B653') + L('M80 112 V132 M75 112 V124 M85 112 V124', '#8F6414', 2.2), 40)
    return nho(hao(s, ('#FFC93A', 9, 6, .8), ('#FFF6CF', 3, 3, 1)), .9)

DS = [('34 Đan dược', KM.dan, 'Kim Tủy Hoàn', kim_tuy), ('34 Đan dược', KM.dan, 'Định Nhan Đan', dinh_nhan), ('34 Đan dược', KM.dan, 'Đằng Long Đan', dang_long), ('34 Đan dược', KM.dan, 'Thanh Linh Tán', thanh_linh),
      ('34 Đan dược', KM.dan, 'Bồi Anh Đan', boi_anh), ('34 Đan dược', KM.dan, 'Diệt Trần Đan', diet_tran), ('34 Đan dược', KM.dan, 'Chân Hồn Đan', chan_hon), ('34 Đan dược', KM.dan, 'Tạo Hóa Đan', tao_hoa),
      ('34 Đan dược', KM.dan, 'Hắc Viêm Đan', hac_viem), ('34 Đan dược', KM.dan, 'Định Linh Đan', dinh_linh), ('34 Đan dược', KM.dan, 'Tuyết Phách Hoàn', tuyet_phach), ('34 Đan dược', KM.dan, 'Vạn Diệu Đan', van_dieu), ('34 Đan dược', KM.dan, 'Trừu Tủy Hoàn', truu_tuy),
      ('44 Phù lục', KM.phu, 'Giáp Nguyên Phù', giap_nguyen), ('44 Phù lục', KM.phu, 'Hóa Linh Phù', hoa_linh), ('44 Phù lục', KM.phu, 'Phá Giới Phù', pha_gioi), ('44 Phù lục', KM.phu, 'Thiên Qua Phù', thien_qua), ('44 Phù lục', KM.phu, 'Định Thần Phù', dinh_than), ('44 Phù lục', KM.phu, 'Cửu Cung Thiên Kiền Phù', cuu_cung),
      ('43 Linh dịch', KM.dich, 'Minh Thanh Linh Thủy', minh_thanh), ('43 Linh dịch', KM.dich, 'Hồng La Tiên Tửu', hong_la), ('43 Linh dịch', KM.dich, 'Hàn Tủy', han_tuy), ('50 Lệnh bài', KM.lenh, 'Nghiễm Hàn Lệnh', nghiem_han), ('54 Thoi', KM.thoi, 'Nhật Nguyệt Toa', nhat_nguyet), ('55 Bút', KM.but, 'Kim Trúc Bút', kim_truc)]
if __name__ == '__main__':
    k = 1.2
    xuat('hang-b4', G(''.join(o(10 + i % 7 * 192, 10 + i // 7 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(1362*k), round(842*k))
