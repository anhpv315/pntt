"""Lô 4-45: hải thú, bạch tuộc, cây thành yêu, Không Ngư."""
from thu6 import *


def lang_canh():
    """1607: "một cự lang có cánh, trên lưng là một giáp sĩ" bay ra nghênh đón. Lông xanh xám, cánh xám (màu tự chọn)."""
    F, DM, S = '#7E8E9A', '#4E5C68', '#E4EAEE'
    cv = canh_vu(('#5E6E7C', '#8496A4', '#AEBCC8', '#D8E0E6'), duong=CANH_VAI)
    sau, truoc = canh_vai(cv)
    s = soi(F, DM, S, '#F2C23A', sau=sau, tren=truoc)
    return bay(G.bo(s, 'M-28,-100'), 26, .92)


def muc_dau_nguoi():
    """1610: hải thú đen to như núi, đầu là nam tử hung ác, hai tay cầm binh khí như trường thương, nhiều xúc tu. Đầu lấy từ nhân vật đã vẽ."""
    DA, F, DM, S = '#6E6670', '#4A4652', '#2E2B36', '#8E889C'
    than = bach_tuoc(F, DM, S, None, vien='#1E1C24', dau='M-66,-92 C-92,-130 -84,-186 -46,-206 C-20,-216 20,-216 46,-206 C84,-186 92,-130 66,-92 C40,-78 -40,-78 -66,-92Z')
    thuong = G.dat(96, -170, 1, n_('M0,136 L0,-120', 13) + n_('M0,136 L0,-120', 7, '#8A6A48') + p('M0,-176 C12,-158 14,-142 8,-118 L-8,-118 C-14,-142 -12,-158 0,-176Z', '#C8D2DC', 3.4) + n_('M0,-164 L0,-124', 2.4, '#7E8A98') + p('M-10,-122 L10,-122 L10,-110 L-10,-110Z', '#7A2A2A', 3), 10)
    tay = d.ong('M-52,-176 C-88,-170 -104,-150 -98,-126', 22, F) + e(-98, -122, 14, 14, DA, 3.6) + n_('M-104,-118 L-104,-110 M-96,-116 L-96,-109', 2.6)
    tay += thuong + d.ong('M52,-176 C76,-176 92,-172 96,-160', 22, F) + G.dat(97, -158, 1, e(0, 0, 14, 14, DA, 3.6) + n_('M-12,-5 L0,-5 M-13,1 L0,1 M-12,7 L0,7', 2.6), 10)
    return than + tay + dau_k6('Hắc Kiêu Vương', 0, -262, 66, da=DA, toc='#1E1C24')


def kinh_sau_mat():
    """1615: trên trán "có sáu con mắt màu vàng" (đoạn sau ghi chín; giữ theo câu tả đầu). Kình xám xanh, nổi trên mặt hồ. User 2026-12-29: dùng mẫu cá voi đã sửa."""
    import to_cu_kinh as C
    mt = lambda x, y, r: C.tai(x, y, e(0, 0, r, r * 1.05, '#F2CC3A', 3) + e(0, 1, r * .36, r * .66, '#17191F', 0) + e(-r * .3, -r * .4, r * .24, r * .28, '#FFFFFF', 0))
    m = ''.join(mt(290 + k * a, y, r) for k in (-1, 1) for a, y, r in ((108, 448, 15), (78, 368, 11.5), (44, 306, 9)))
    return C.kinh('#5C7482', '#D6DFE2', '#354854', '', vay=False, mat_rieng=m) + nuoc(-46)


def quy_thu():
    """1615: đại thụ hơn mười trượng, thân hiện "một khuôn mặt ác quỷ dữ tợn", phun lục dịch, "mười mấy nhánh rễ cây" từ dưới đất vũ động. Bỏ lửa đang đốt nó."""
    G_, DM = '#6A5A56', '#3E3230'
    mat = ''.join(p(f'M{k * 10},-138 C{k * 16},-158 {k * 38},-164 {k * 42},-156 C{k * 38},-138 {k * 24},-130 {k * 10},-138Z', '#17100F', 3) + e(k * 27, -147, 5, 6, '#8CF05A', 0) for k in (-1, 1)) + p('M-6,-126 L0,-136 L6,-126 L0,-122Z', '#17100F', 0)
    m = 'M-38,-112 C-22,-104 22,-104 38,-112 C42,-84 24,-58 0,-58 C-24,-58 -42,-84 -38,-112Z'
    rang = ''.join(p(f'M{x - 6},-114 L{x},{-88 + abs(x) * .2:.0f} L{x + 6},-114Z', '#EDE4CC', 2) for x in range(-28, 29, 14)) + ''.join(p(f'M{x - 6},-54 L{x},{-78 - abs(x) * .1:.0f} L{x + 6},-54Z', '#EDE4CC', 2) for x in (-15, 0, 15))
    mat += G.cat(ma('qt'), m, p(m, '#1E1210', 0) + rang, 3.6) + p('M-14,-62 C-18,-34 -26,-12 -34,12 C-10,20 14,20 36,12 C26,-12 16,-34 14,-62 C6,-56 -6,-56 -14,-62Z', '#7EDC4A', 0).replace('/>', ' fill-opacity=".85"/>') + n_('M-2,-50 C-4,-28 -8,-10 -10,8 M8,-48 C10,-28 14,-12 18,6', 3, '#C8F59A')
    re_ = [((-60, -10), [(-100, 6, -140, -10, -150, -50), (-156, -76, -176, -84, -184, -66)], 24), ((60, -10), [(100, 6, 140, -10, 150, -50), (156, -80, 178, -86, 184, -64)], 24),
           ((-50, -20), [(-90, -20, -108, -50, -104, -84), (-102, -108, -122, -118, -130, -104)], 20), ((50, -20), [(90, -20, 110, -48, 106, -80), (104, -106, 124, -114, 132, -100)], 20)]
    canh = [((-24, -196), [(-50, -224, -80, -230, -112, -300)], 32), ((24, -196), [(50, -224, 84, -230, 118, -290)], 32), ((0, -210), [(-6, -250, 14, -290, -4, -350)], 36), ((-72, -240), [(-110, -246, -140, -250, -168, -284)], 17), ((78, -240), [(110, -240, 144, -240, 176, -268)], 17), ((4, -280), [(24, -300, 36, -320, 52, -346)], 14), ((-94, -266), [(-92, -300, -76, -320, -68, -346)], 12)]
    return cay(G_, DM, '', '', mat=mat, canh=canh, re_dai=re_)


def ngua_ca():
    """1627: "hình thể giống như ngựa nhưng không phải là ngựa, giống cá mà không phải là cá", to như núi nhỏ, từng cột nước phun ra từ mình, nổi trên mặt hồ. User 2026-12-29: mình dùng mẫu cá voi đã sửa, đầu ngựa to hơn."""
    import to_cu_kinh as C
    F, B, DM = '#5E90A6', '#DDEBEE', '#3C667A'
    cot = nhoe(ma('cn'), G.p('M38,-186 C34,-240 28,-280 0,-310 C0,-320 34,-310 48,-292 C60,-314 80,-322 98,-310 C72,-286 66,-242 62,-186Z', '#BFE4F4', 0), .95, 2.5) + n_('M46,-190 C44,-242 40,-276 22,-298 M54,-190 C56,-242 62,-276 82,-300', 3.4, '#FFFFFF')
    return cot + C.kinh(F, B, DM, '', mat_rieng='', mieng='') + G.dat(-96, -160, 1.22, dau_ngua(F, B, DM, '#F2C23A')) + nuoc(-46)


def sen_truy_tung():
    """1659: quái trùng như ốc sên, vỏ "sáng long lanh", hai xúc tu co duỗi. Thục Thử dùng truy tung."""
    rau = thuon((-116, -140), [(-122, -172, -146, -190, -150, -214)], 13, '#D9A878', 3.2, .5) + thuon((-88, -142), [(-84, -176, -66, -190, -60, -216)], 13, '#D9A878', 3.2, .5) + e(-150, -216, 8, 8, '#E8635A', 3) + e(-60, -218, 8, 8, '#E8635A', 3)
    s = sen(ma('st'), '#E6C09A', '#F8E8D2', '#B48A60', '#3A2A1E', rau, vo=('#F0D8E8', '#B884B8'))
    return bong_dat(150) + G.dat(0, 0, 1.08, s + ''.join(d.sao4(x, y, r) for x, y, r in ((10, -140, 9), (92, -150, 8), (112, -92, 7), (-14, -86, 6))))


def ngu_yeu_ho():
    """1791: "vô số ngư yêu thân hình cực lớn" bơi trong hồ xanh biếc. Cá vảy lam lục có râu (màu, vảy tự chọn). User 2026-12-29: dùng mẫu cá voi đã sửa."""
    import to_cu_kinh as C
    F, DM = '#2F9A94', '#1C6A6C'
    rau = ''.join(C.tai(290 + k * 60, 512, dai_thon(bez((0, 0), (k * 22, 8, k * 34, 24, k * 28, 50)), 8, '#7FD0C4', '#22262C', 2.6)) for k in (-1, 1))
    return bay(C.kinh(F, '#E2F2E4', DM, '#F2D24A', tren=rau), 24)


def loi_nguu():
    """1809: cự ngưu màu xanh, thân có "ngân sắc hoa văn quái dị", mắt đỏ. Không vẽ tia sét vì truyện không tả lúc này."""
    F, DM, S = '#3E8A8E', '#265C62', '#BFE0DC'
    s = thu((F, DM, S), dau_trau(F, S, '#F0402E', sung='#C9D2DC'), 'ln5', k_dau=1.02, y_dau=-176, guoc='#2E3640')
    bac = n_('M66,-206 C74,-186 60,-176 72,-158 C80,-146 68,-134 76,-120 M96,-200 C88,-184 104,-172 96,-156 C90,-142 104,-132 98,-116 M122,-190 C116,-174 130,-160 122,-144 M30,-60 C38,-48 28,-38 36,-24 M-22,-56 C-30,-44 -20,-34 -28,-22 M112,-84 C120,-70 110,-58 118,-44', 6, '#DCE6F0')
    return G.dat(0, 0, 1.08, tren_minh(s, bac))


def ma_ca_map():
    """1945: đội Ma tộc "cưỡi ma thú có cánh giống như cá mập", bay lững lờ mà cực nhanh. Cánh màng, thân tím xám (màu tự chọn). User 2026-12-29: cánh lùi lên gần đầu."""
    F, B, DM = '#5E566E', '#CFC8D6', '#3E374C'
    cv = canh_thit('#8A6E9C', '#3E374C')
    s = G.bo(ca_map(F, B, DM, '#F2503A', sau=canh_o(cv, -62, -196, .8, goc=-26)), 'M-6,-222') + canh_o(cv, -40, -186, .96, goc=-6)
    return G.dat(-10, -4, .94, s)


def lam_mang():
    """1973: cá lam cỡ ngón cái, không vảy, "phần đầu lại dài vô cùng, bén nhọn như đao", lao đi thành lam mang, đông hàng vạn. Vẽ bốn con so le."""
    def con(x, y, k):
        vet = nhoe(ma('lm'), G.p('M40,-14 C80,-12 110,-6 136,2 C110,8 80,14 40,16Z', '#7FC8F8', 0), .7, 3)
        dao = p('M-150,8 C-110,-10 -70,-22 -34,-24 L-34,20 C-72,20 -112,16 -150,8Z', '#CFE6F6') + n_('M-134,7 C-104,2 -72,0 -40,0', 2.6, '#7FA8C8')
        than = p('M-40,-25 C0,-34 40,-20 66,-2 C40,20 2,30 -40,22 C-30,8 -30,-10 -40,-25Z', '#2F7ED0') + G.p('M-32,14 C4,22 36,12 56,2 C36,18 4,26 -34,19Z', '#BFE2F8', 0)
        duoi = p('M58,-2 C72,-18 86,-26 100,-28 C94,-12 94,6 100,22 C84,18 70,10 58,-2Z', '#1E5CA0', 3)
        return G.dat(x, y, k, vet + duoi + p('M-10,-28 C4,-46 22,-50 38,-48 C30,-38 30,-30 34,-20Z', '#1E5CA0', 3) + dao + than + e(-20, -6, 7.5, 8, '#F4F6F2', 2.8) + e(-21, -5, 3.6, 4.6, '#17191F', 0), 12)
    return con(56, -316, .92) + con(-28, -236, 1.02) + con(34, -150, 1.08) + con(-30, -64, 1.0)


def keo_thuyen():
    """2012: hải thú "bộ dáng như cá voi" kéo hắc lục cự thuyền. Kình lam đen có dây kéo quàng thân (thuyền không vẽ). User 2026-12-29: dùng mẫu cá voi đã sửa."""
    import to_cu_kinh as C
    V = lambda q, w, m: f'<path d="{q}" fill="none" stroke="{m}" stroke-width="{w}" stroke-linecap="round"/>'
    q = 'M600,300 C560,380 552,470 590,640'
    day = V(q, 40, C.NET) + V(q, 23, '#A07C48') + V('M594,330 L574,350 M578,378 L556,394 M568,430 L548,444 M566,484 L550,496', 7, '#4E3A1E')
    k = 'M598,316 C720,330 840,420 960,640'
    return C.kinh('#3A5A78', '#DCE6EC', '#263E58', '#E8D8A0', hoa=day, sau=V(k, 32, C.NET) + V(k, 17, '#A07C48')) + nuoc(-46)


def thanh_thu():
    """2074: chỉ được nhắc: cây thông linh thánh thụ Mộc tộc cung phụng nhiều vạn năm. Cổ thụ tán ngọc bích, thân sáng, quầng sáng nhạt (tự chọn), không vẽ mặt."""
    c = cay('#B89A6E', '#7E6440', '#4CB48A', '#B4F0CC', tan=((-124, -230, 48), (124, -226, 48), (-92, -286, 54), (92, -288, 54), (-34, -326, 52), (36, -328, 52), (0, -262, 62)))
    return G.dat(0, 0, .95, d.quang(c, '#F2E08A') + c)


def khong_ngu():
    """2204: "nửa trên là người, nửa dưới người dưới là cá", bốn cánh tay, nam đeo vòng vàng trên cánh tay, cầm giáo ngắn đỏ; ở hồ dung nham. Nửa dưới ngâm trong dung nham, đuôi nhô lên."""
    DA, F, DM = '#E0A882', '#D8502E', '#8E2A1A'
    duoi = lien_khoi([thuon_d((0, -96), [(4, -30, 70, 10, 118, -34), (136, -52, 146, -76, 148, -104)], 84, .3)], F, 3.6, '#2A2E33')
    vay = n_(''.join(f'M{x - 9},{y} Q{x},{y + 10} {x + 9},{y} ' for x, y in ((-20, -72), (2, -72), (24, -72), (-8, -58), (14, -58), (36, -56), (6, -44), (28, -42), (50, -40))), 2.4, DM)
    vd = p('M146,-94 C118,-116 104,-146 106,-172 C126,-162 140,-150 150,-132 C160,-152 176,-166 198,-172 C196,-142 180,-112 154,-94Z', DM)
    vong = lambda x, y, g: G.dat(x, y, 1, p('M-13,-5 L13,-5 L13,5 L-13,5Z', '#F2C23A', 2.8), g)
    ban = lambda x, y: e(x, y, 12, 12, DA, 3.4)
    T1 = 'M-44,-196 C-60,-168 -52,-124 -42,-88 L42,-88 C52,-124 60,-168 44,-196Z'
    tay_duoi = d.ong('M-44,-150 C-74,-142 -92,-124 -98,-104', 18, DA) + vong(-78, -134, -46) + ban(-100, -100) + d.ong('M44,-150 C70,-142 84,-130 82,-112', 18, DA) + vong(74, -138, 44) + ban(82, -106)
    giao = G.dat(-104, -206, 1, n_('M0,74 L0,-70', 12) + n_('M0,74 L0,-70', 6.4, '#D8322A') + p('M0,-112 C11,-98 12,-84 7,-68 L-7,-68 C-12,-84 -11,-98 0,-112Z', '#F0614A', 3.2), -10)
    tay_tren = d.ong('M-44,-182 C-72,-182 -92,-190 -102,-206', 19, DA) + vong(-72, -186, 14) + giao + ban(-104, -208) + n_('M-112,-212 L-102,-212 M-113,-206 L-102,-206', 2.4) + d.ong('M44,-182 C76,-182 98,-196 106,-220', 19, DA) + vong(76, -186, -20) + ban(107, -226)
    s = vd + duoi + vay + tay_duoi + p(T1, DA) + n_('M-26,-156 Q-13,-147 -2,-154 M26,-156 Q13,-147 2,-154 M0,-142 L0,-112', 3, '#A86E4C') + p('M-44,-98 C-20,-86 20,-86 44,-98 L48,-82 C20,-66 -20,-66 -48,-82Z', F, 3.4) + tay_tren + dau_k6('Thiết La', 0, -250, 60, da=DA, toc='#6E1E16')
    return G.dat(-8, 0, .98, s) + nuoc(-22, mau='#F07A2A', vien='#A8301A', mo=.92, sang='#FFD36A')


def bach_tuoc_lon():
    """2318: hải thú bạch tuộc "to như một ngọn núi", huy động xúc tu điên cuồng. Màu xanh đậm (DB), mắt vàng tự chọn."""
    return bach_tuoc('#1F5A78', '#123A52', '#9CC8D8', '#F2C23A', mat_k=1.2, tren=n_('M-60,-262 C-44,-286 -22,-298 4,-300', 6, '#5A9AB8') + n_('M-24,-214 Q0,-204 24,-214 M-16,-230 Q0,-223 16,-230', 3.4, '#123A52'))


def to_linh():
    """2321-2322: Cổ Thụ Tổ Linh, tổ linh gần Chân Linh, phụ thể vào người Lục Linh Tộc; truyện không tả hình. Cổ thụ xanh già dạng linh thể, mờ nhẹ, ánh lục, mặt cây nhắm mắt (tự chọn)."""
    mat = ''.join(n_(f'M{k * 12},-134 Q{k * 25},-124 {k * 38},-136', 5, '#243A22') + n_(f'M{k * 10},-152 Q{k * 26},-162 {k * 42},-150', 5.4, '#243A22') for k in (-1, 1)) + n_('M-16,-96 Q0,-90 16,-96', 4, '#243A22')
    re_ = [((-50, -20), [(-100, -10, -140, 4, -182, 8)], 26), ((50, -20), [(100, -10, 140, 4, 182, 8)], 26)]
    c = cay('#6E8A5A', '#466038', '#2E6E3E', '#8CDC7A', tan=((-138, -236, 54), (138, -232, 54), (-86, -290, 60), (88, -292, 60), (0, -326, 58), (-46, -240, 56), (48, -240, 56), (0, -272, 50)), mat=mat, re_dai=re_)
    return G.dat(0, 0, .95, d.quang(c, '#9CF08A') + c)


def kim_kinh():
    """2371: kim sắc cự kình dài ngàn trượng trôi nổi, "trên người trải rộng các loại vết thương", hấp hối. User 2026-12-29: dùng mẫu cá voi đã sửa, vẽ lại mặt: mắt lim dim, mày rủ, miệng mếu nhẹ."""
    import to_cu_kinh as C
    V = lambda q, w, m=C.NET: f'<path d="{q}" fill="none" stroke="{m}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    mat1 = lambda x, k: f'<g transform="translate({x},446) scale({k},1)"><path d="M-40,-2 C-20,-8 20,-8 40,-2 C32,18 14,24 0,24 C-14,24 -32,18 -40,-2Z" fill="#FFF6D6" stroke="{C.NET}" stroke-width="5"/><path d="M-13,-5 L13,-5 C13,10 7,17 0,17 C-7,17 -13,10 -13,-5Z" fill="{C.NET}"/>' + V('M-46,2 C-24,-10 20,-10 44,-4', 9) + V('M-40,-26 C-22,-44 8,-50 30,-54', 9) + '</g>'
    vt = lambda x, y, g, k: C.tai(x, y, p('M-30,0 C-14,-8 12,-8 30,0 C12,8 -14,8 -30,0Z', '#B8342A', 2.6), k, g)
    vet = vt(560, 370, 32, .9) + vt(700, 400, -34, .85) + vt(470, 310, -14, .7) + vt(160, 366, -58, .5) + vt(330, 600, 8, .8) + vt(880, 280, 20, .6)
    return bay(C.kinh('#E2B02E', '#FBEFC4', '#A67A18', '', hoa=vet, mat_rieng=mat1(192, 1) + mat1(400, -1), mieng=V('M262,524 Q292,504 322,524', 6)), 24)


DS = [('cự lang có cánh', lang_canh), ('bạch tuộc đen đầu người (hải thú tiểu đảo)', muc_dau_nguoi), ('quái kình sáu mắt', kinh_sau_mat), ('quỷ thụ', quy_thu), ('quái thú ngựa-cá', ngua_ca), ('ốc sên truy tung', sen_truy_tung), ('ngư yêu', ngu_yeu_ho),
      ('Lôi Ngưu', loi_nguu), ('ma thú có cánh giống cá mập', ma_ca_map), ('quái ngư lam mang', lam_mang), ('Hải thú kéo thuyền (cá voi)', keo_thuyen), ('Thông linh thánh thụ', thanh_thu), ('Không Ngư', khong_ngu), ('bạch tuộc khổng lồ', bach_tuoc_lon), ('Cổ Thụ Tổ Linh', to_linh), ('kim sắc cự kình', kim_kinh)]
