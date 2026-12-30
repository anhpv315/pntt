"""Hạng B, lô 2b: 14 món đỉnh, chung, bát, hồ lô, sơn, phiên, đồ trên khung K8. ch. = số file data/chapters, đã mở chương gốc. Chạy: python3 hang_b2.py -> hang-b2.png"""
import math, random
import khung_vat as K
from khung_vat import P, L, C, E, R, G, Mau, o, xuat, NET
from hang_a import phu, nho, hao
from khung_moi import cat

def doi(x): return x + G(x, 'matrix(-1 0 0 1 160 0)')
def bo(s, *ds):               # bỏ chi tiết của khung mà truyện không tả
    for d in ds: assert d in s, d; s = s.replace(d, '')
    return s
def suong(id_, ds, mau, dam=.7, nhoe=6):
    return f'<filter id="{id_}" filterUnits="userSpaceOnUse" x="-30" y="-30" width="220" height="220"><feGaussianBlur stdDeviation="{nhoe}"/></filter><g filter="url(#{id_})" opacity="{dam}">' + ''.join(E(x, y, a, b, mau, 0) for x, y, a, b in ds) + '</g>'

def tu_ngon():
    """Khung 19. ch.1842, 1848: tiểu đỉnh màu tím, trên đỉnh có tử văn; ch.2032: ký hiệu vàng bạc bay ra, tầng ánh sáng tím. Nét chữ trên thân là nét giả."""
    m = Mau('#8D5CC4', '#64399B', '#C9A5EC')
    s = bo(K.dinh(m), P('M58 96 Q80 80 102 96 Q80 116 58 96 Z', m.p)) + phu(((0, 54, 96, 1.7), (2, 80, 101, 1.8), (3, 106, 96, 1.7)), '#EBD8FF', 1.9)
    return nho(hao(s, ('#9A4DFF', 10, 7, .7), ('#E6CCFF', 4, 3, 1)), .88)
def dan_hon():
    """Khung 20. ch.62: chuông nhỏ bằng đồng cầm vừa bàn tay, chế tác tinh xảo, họa tiết hài hòa, thành chuông ẩn hiện vết máu nhạt; ch.333: phát ánh sáng trắng nhàn nhạt."""
    m = Mau('#C08A4A', '#8F6230', '#E2B877')
    than = 'M80 24 Q114 26 116 60 Q118 94 140 110 Q80 126 20 110 Q42 94 44 60 Q46 26 80 24 Z'
    mau_ = cat(than, ''.join(P(d, '#A8322C', 0) for d in ('M52 62 Q62 58 66 68 Q64 80 58 84 Q50 76 52 62 Z', 'M60 82 Q64 92 60 100 Q55 92 60 82 Z', 'M94 70 Q104 66 106 78 Q100 88 94 84 Q90 76 94 70 Z', 'M78 88 Q84 92 80 99 Q74 95 78 88 Z')))
    s = K.chung(m) + f'<g opacity=".5">{mau_}</g>'
    return nho(hao(s, ('#CFCBBE', 8, 6, .8), ('#FFFFFF', 4, 3, 1)), .84)
def ngan_chung():
    """Khung 20. ch.718: tiểu chung màu bạc, phóng lớn thành cự chung, thả sóng âm màu bạc; ch.560: quanh thân phát ngân quang chói mắt. Bỏ tua vì là cự chung treo."""
    m = Mau('#DDE3EA', '#A9B3C0', '#F4F7FA')
    s = K.chung(m); s = s[:s.index(P('M76 126 Q74 142 66 154 L73 153 L76 158 L80 154 L84 158 L87 153 L94 154 Q86 142 84 126 Z', m.p, 3))] + P('M70 117 Q80 134 90 117 Z', m.t, 3)
    song = ''.join(doi(L(f'M{80-r*.9:.0f} {70-r*.42:.0f} Q{80-r*1.12:.0f} 72 {80-r*.9:.0f} {74+r*.42:.0f}', c, w)) for r, c, w in ((62, '#8E9DB2', 4), (73, '#A9B6C8', 3.4), (84, '#C6D0DD', 2.8)))
    return nho(song + G(hao(s, ('#A9BAD2', 9, 6, .75), ('#FFFFFF', 4, 3, 1)), 'translate(16 14) scale(.8)'), .94)
def hon_nguyen_bat():
    """Khung 21. ch.390, 414: hoàng mang, phi mang hình lưỡi liềm màu vàng, phóng lớn thành vòng tròn mấy trượng. Truyện không tả hoa văn. Vệt lưỡi liềm vẽ sau bát."""
    liem = P('M10 118 C-6 60 36 6 98 8 C52 20 24 62 36 128 Z', '#F6CF55', 0) + P('M150 118 C162 82 150 46 122 26 C138 58 138 88 126 124 Z', '#F9DE8C', 0)
    s = K.bat(Mau('#EBC04A', '#C28F27', '#FBE7A6'))
    return nho(f'<g opacity=".75">{liem}</g>' + G(hao(s, ('#FFC933', 9, 6, .75), ('#FFF2BE', 4, 3, 1)), 'translate(14 18) scale(.82)'), .95)
def tu_hon_bat():
    """Khung 21. ch.326: bát đen nhánh như mực, chuyên chứa hồn phách; ch.334: tiếng quỷ khóc, hắc vụ quỷ dị vờn quanh."""
    vu = lambda i, d: suong(i, d, '#3A3D4C', .75)
    khoi = ''.join(L(d, c, w) for d, c, w in (('M56 60 C40 42 70 36 56 14', '#5B6075', 7), ('M82 58 C96 40 68 30 84 6', '#474B5E', 8), ('M106 60 C122 46 98 34 112 18', '#5B6075', 6)))
    return nho(vu('th1', ((80, 40, 46, 26),)) + khoi + hao(K.bat(Mau('#363944', '#1F2129', '#666C80')), ('#2B2E3C', 8, 6, .7)) + suong('th2', ((34, 132, 26, 13), (126, 132, 26, 13), (80, 146, 50, 9)), '#3A3D4C', .5, 8), .9)
def ho_lo_sa():
    """Khung 22. ch.2245, 2304, 2411: hồ lô vàng nhạt cao cỡ một tấc, hoa văn trong suốt bên ngoài, đảo ngược thì hạt cát óng ánh chui ra; ch.2251: cát hóa đám mây vàng nhạt. DB: nắp dính chặt thân."""
    m = Mau('#F0DDA0', '#D3B768', '#C79A3E')
    s = bo(K.binh(m), L('M96 90 Q114 100 108 120', m.p, 5)) + phu(((1, 56, 122, 1.7), (3, 80, 128, 1.7), (0, 102, 118, 1.6), (2, 80, 64, 1.3)), '#FFF9E2', 2)
    r = random.Random(5); cat_ = ''
    for i in range(46):       # cát xoáy quanh bụng bình
        g = i / 46 * 2.05 * math.pi - .4; a, b = 64 + r.uniform(-7, 7), 26 + r.uniform(-5, 5)
        cat_ += C(round(80 + a*math.cos(g), 1), round(112 + b*math.sin(g) - 10*math.cos(g), 1), round(r.uniform(1.3, 2.7), 1), r.choice(('#E9C34E', '#C9962B', '#F7DF8E')), .9, '#8A6418')
    return nho(suong('hl', ((80, 114, 70, 24),), '#F3D98A', .7, 5) + hao(s, ('#F2CF6B', 7, 6, .75), ('#FFF8DC', 3, 2.5, 1)) + cat_, .9)
def nui(m): return K.son(m)
def cuc_son():
    """Khung 24, hai tòa. ch.2086: hai tòa Cực Sơn; ch.2124: Nguyên Từ Cực Sơn đen nhánh, dải sáng màu tro. Hai tòa cùng màu đen: suy luận, truyện chỉ tả rõ một."""
    m = Mau('#4B4F59', '#2F323A', '#24262D'); t = lambda x, y, k: G(hao(K.son(m), ('#A3A9B4', 9, 6, .8), ('#E3E6EB', 3, 3, .9)), f'translate({x} {y}) scale({k})')
    return t(56, 14, .6) + t(2, 44, .68)
def thien_trong():
    """Khung 24. ch.674: ngọn núi nhỏ màu đen nằm gọn lòng tay, dưới đáy khắc ba chữ vàng kim nhạt; ch.739: hắc quang. Nghiêng để thấy đáy; ba chữ là nét giả."""
    than = K.son(Mau('#444751', '#292B33', '#5C606C'))
    day = E(80, 136, 70, 15, '#33363F', 3.6) + phu(((0, 48, 137, 1.35), (2, 80, 139, 1.45), (3, 112, 137, 1.35)), '#F0D27A', 2.4)
    return nho(hao(G(than, 'translate(0 -2)') + day, ('#3C404E', 9, 6, .75)), .88)
def am_la():
    """Khung 25. ch.989: phiên kỳ xanh nhạt (đạm lục sắc); ch.986: ác quỷ và mảng quỷ vụ bay ra từ phiên. Cả bộ 18 cây, vẽ một."""
    quy = lambda x, y, k, d: f'<g opacity="{d}">' + G(P('M0 -14 C12 -14 14 -2 11 6 C9 14 15 18 20 26 C8 26 6 20 0 28 C-6 20 -10 26 -20 24 C-12 16 -9 14 -11 6 C-14 -2 -12 -14 0 -14 Z', '#5E8A78', 1.6, '#2F5548') + P('M-7 -4 L-2 -1 L-7 2 Z M7 -4 L2 -1 L7 2 Z M-4 7 Q0 4 4 7 Q0 14 -4 7 Z', '#17352B', 0), f'translate({x} {y}) scale({k})') + '</g>'
    return nho(suong('al', ((26, 74, 24, 38), (134, 80, 24, 38), (80, 138, 48, 14)), '#4E7F6C', .6) + quy(18, 58, .85, .9) + quy(144, 86, .85, .9) + quy(28, 122, .6, .75)
        + hao(K.phien(Mau('#A9D9B4', '#5E8F6E', '#4F8A66')), ('#6FCB92', 6, 5, .7), ('#EAFFF0', 3, 2.5, 1)), .92)
def van_yeu():
    """Khung 25. ch.1053: phiên kỳ u tối, u quang bao phủ, trong mặt phiên yêu ảnh tràn ngập như vô số yêu xà, quỷ quái. Sắc tím lam của yêu ảnh: suy luận."""
    m = Mau('#33364A', '#22242F', '#6C7196'); vai = 'M42 36 H118 L114 92 L80 128 L46 92 Z'
    ran = lambda d, w, c: L(d, c, w)
    anh = cat(vai, ''.join(ran(d, w, c) for d, w, c in (('M50 60 C64 48 68 72 82 60 C92 50 102 58 108 52', 7.5, '#7F86BE'), ('M54 84 C62 72 74 94 86 80 C96 70 100 86 110 76', 7.5, '#666CA0'), ('M64 104 C72 94 80 110 94 98', 6.5, '#7F86BE')))
        + ''.join(E(x, y, 7, 5.5, c, 0) + C(x + 1.5, y - 1, 1.7, '#FFD86B', 0) for x, y, c in ((103, 53, '#7F86BE'), (103, 77, '#666CA0'), (94, 98, '#7F86BE'))))
    s = bo(K.phien(m), L('M53 50 H107 L104 88 L80 113 L56 88 Z', m.p, 4)) + anh + P(vai, 'none') + R(36, 31, 88, 11, m.p, 5) + C(80, 16, 5, m.p, 2.4)
    return nho(hao(s, ('#3E4270', 11, 7, .75), ('#A7ACDA', 3, 3, .7)), .88)
def thanh_giao():
    """Khung 25. ch.166: lá cờ lớn màu xanh lục dài chừng một trượng, ánh sáng xanh mênh mang, thêu giao long xanh hung ác nhe nanh múa vuốt."""
    m = Mau('#7CCB8E', '#3E7F56', '#E9D79A'); V, X, D = '#1C4B36', '#2C8A5E', 'M58 104 C46 92 66 86 78 92 C96 100 104 84 90 78 C76 72 58 76 62 64 C65 55 78 56 86 58'
    giao = (''.join(L(d, V, 3.4) for d in ('M66 88 L58 80 M58 80 l-5 0 M58 80 l-1 -5', 'M94 92 L104 98 M104 98 l5 -2 M104 98 l0 5', 'M64 72 L54 68 M54 68 l-4 2 M54 68 l-1 -5')) + L(D, V, 11) + L(D, X, 7) + L(D, '#A6E3B4', 1.6)
        + P('M82 50 Q92 46 100 52 L110 54 L104 58 L110 63 Q98 68 86 65 Q80 58 82 50 Z', X, 2.4, V) + P('M103 58 l2 3.5 l-4 -.5 Z', '#fff', 0) + C(94, 54, 1.9, '#FFE27A', 1, V) + L('M86 50 Q80 44 73 45 M90 48 Q87 41 81 39', V, 2.6))
    s = bo(K.phien(m), L('M53 50 H107 L104 88 L80 113 L56 88 Z', m.p, 4)) + giao
    return nho(hao(s, ('#37C26B', 11, 7, .75), ('#D5FFE0', 4, 3, 1)), .88)
def pham_thanh():
    """Không phải quạt: ch.532, 679: "đồng phiến" là mảnh đồng, công pháp ghi trên vài mảnh; khắc yêu thần ba đầu sáu tay, mắt trợn tròn, sáu tay giơ lên trời. Dáng mảnh vỡ: suy luận."""
    V, S = '#4E3516', '#E9C98C'
    manh = 'M26 18 L70 12 L92 18 L136 14 L142 62 L136 96 L143 140 L104 148 L82 143 L30 149 L20 104 L26 70 Z'
    nen = P(manh, '#B98B4D') + cat(manh, P('M120 0 H170 V170 H60 Q112 130 120 0 Z', '#976C36', 0)) + P(manh, 'none')
    tay = doi(''.join(L(d, V, 7.5) + L(d, S, 3.4) for d in ('M66 92 Q42 96 38 74 L34 62', 'M68 86 Q50 82 48 60 L46 42', 'M70 82 Q60 70 62 50 L60 34')) + ''.join(C(x, y, 4.4, S, 2.2, V) for x, y in ((34, 60), (46, 40), (60, 32))))
    than = P('M64 80 Q80 74 96 80 L92 108 L104 134 H88 L80 118 L72 134 H56 L68 108 Z', S, 2.6, V)
    dau = lambda x, y, r: C(x, y, r, S, 2.6, V) + ''.join(C(x + d*r*.4, y - r*.1, r*.25, '#fff', 1.6, V) + C(x + d*r*.4, y - r*.1, r*.08, V, 0) for d in (-1, 1)) + L(f'M{x-r*.35:.1f} {y+r*.52:.1f} H{x+r*.35:.1f}', V, 2)
    return nho(hao(nen + tay + than + dau(65, 65, 8.5) + dau(95, 65, 8.5) + dau(80, 60, 11.5), ('#D9A85C', 6, 5, .6)), .94)
def hu_thien_do():
    """Không phải quyển trục: ch.422: khăn gấm cũ kỹ ố vàng, rất giống tàn đồ của Hàn Lập; ch.484: rót linh lực rồi dán lên cửa đá; ch.462: mỗi tấm mở được một phòng. Nét bản đồ trên khăn: suy luận từ tên."""
    vai = 'M22 34 Q50 22 82 30 T138 26 Q132 56 138 82 T136 126 L126 130 L120 124 L110 134 L100 127 L88 136 L76 128 L62 137 L50 129 L36 136 L24 130 Q30 104 23 80 T22 34 Z'
    o_ = cat(vai, ''.join(E(x, y, a, b, c, 0) for x, y, a, b, c in ((34, 40, 26, 16, '#D3B26A'), (126, 112, 28, 22, '#CFAC62'), (62, 120, 20, 12, '#DABB78'), (118, 38, 16, 10, '#DABB78'))) + P('M108 20 Q100 80 112 140 L118 140 Q108 80 116 20 Z', '#C9A65D', 0))
    ban = L('M40 104 L56 76 L66 90 L82 58 L102 100', '#7A5A2C', 3) + L('M36 114 Q60 106 78 114 T122 108', '#7A5A2C', 2.4) + '<path d="M46 56 Q64 40 90 48 T124 70" fill="none" stroke="#7A5A2C" stroke-width="2.4" stroke-dasharray="5 5" stroke-linecap="round"/>' + C(46, 56, 3, '#A8322C', 0)
    return nho(hao(P(vai, '#EAD39A') + o_ + ban + P(vai, 'none'), ('#E9DDB8', 8, 6, .9), ('#FFFFFF', 3, 3, 1)), .92)
def van_kiem():
    """Khung 27. ch.1693, 1846: quyển trục, bên trong minh ấn vô số phi kiếm vàng kim giống hệt nhau, kiếm quang vàng chói tuôn ra."""
    m = Mau('#FBF1D2', '#8A5F22', '#C9973B')
    s = bo(K.do(m), L('M42 106 L64 72 L78 90 L98 58 L118 106', NET, 3), C(60, 54, 8, m.p, 3))
    kg = lambda x, y, k: G(P('M0 -16 L3.6 -9 V8 H-3.6 V-9 Z', '#F2BE36', 1.7, '#7A5210') + R(-7, 8, 14, 3.6, '#B57A1C', 1.5, 1.4) + R(-1.8, 11.6, 3.6, 7, '#B57A1C', 1, 1.4), f'translate({x} {y}) scale({k})')
    kiem = ''.join(kg(x, y, .82) for y, xs in ((52, (44, 62, 80, 98, 116)), (80, (53, 71, 89, 107)), (108, (44, 62, 80, 98, 116))) for x in xs)
    tia = suong('vk', (), '#fff') + '<g opacity=".7">' + ''.join(P(f'M{80+20*math.sin(g):.1f} {80-20*math.cos(g):.1f} L{80+r*math.sin(g-.05):.1f} {80-r*math.cos(g-.05):.1f} L{80+(r+7)*math.sin(g):.1f} {80-(r+7)*math.cos(g):.1f} L{80+r*math.sin(g+.05):.1f} {80-r*math.cos(g+.05):.1f} Z', '#F7C945', 0) for g, r in ((math.radians(a), 92 if a % 24 else 100) for a in range(-48, 49, 12))) + '</g>'
    return nho(tia + hao(s + kiem, ('#FFC21F', 9, 6, .75), ('#FFF3C4', 4, 3, 1)), .74)

DS = [('19 Đỉnh / lô', K.dinh, 'Tử Ngôn Đỉnh', tu_ngon), ('20 Chung', K.chung, 'Dẫn Hồn Chung', dan_hon), ('20 Chung', K.chung, 'Ngân Chung', ngan_chung), ('21 Bát / tráo', K.bat, 'Hỗn Nguyên Bát', hon_nguyen_bat),
      ('21 Bát / tráo', K.bat, 'Tụ Hồn Bát', tu_hon_bat), ('22 Bình / hồ lô', K.binh, 'Hồ lô Liệt Sát Kim Cương Sa', ho_lo_sa), ('24 Sơn', K.son, 'Cực Sơn', cuc_son), ('24 Sơn', K.son, 'Thiên Trọng Phong', thien_trong),
      ('25 Phiên / kỳ', K.phien, 'Âm La Phiên', am_la), ('25 Phiên / kỳ', K.phien, 'Vạn Yêu Phiên', van_yeu), ('25 Phiên / kỳ', K.phien, 'Thanh Giao Kỳ', thanh_giao), ('Mảnh đồng', K.phienquat, 'Phạm Thánh Chân Phiến', pham_thanh),
      ('27 Đồ / quyển trục', K.do, 'Hư Thiên tàn đồ', hu_thien_do), ('27 Đồ / quyển trục', K.do, 'Vạn Kiếm Đồ', van_kiem)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-b2', G(''.join(o(10 + i % 5 * 192, 10 + i // 5 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(978*k), round(634*k))
