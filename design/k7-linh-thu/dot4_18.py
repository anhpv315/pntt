"""Lô 4-18 linh thú đợt 4 (Phệ Kim Trùng biến dị, trùng của Hư Linh, ma trùng, hỏa phong). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-18.md."""
from bo4 import *
from chim4 import luong_lua


def phu_tam_ti():
    """1738: Phụ Tâm Ti, Hải Đại Thiếu gọi "Hắc Ti Trùng"; ấu trùng cỡ chiếc đũa, "sau khi tế luyện thì thân thể từ từ trong suốt dần" (con này chưa luyện thành). Trùng sợi đen mảnh, nửa sau trong mờ dần, bị giữ trong thanh quang của Hàn Lập."""
    b = K.But('ptt', '#6A7080', 3)
    c = K.cong([(-132, -150, .6), (-118, -96, 5), (-64, -74, 7), (-14, -112, 7.5), (-34, -176, 7.5), (-92, -216, 7.5), (-70, -276, 8), (0, -286, 8.5), (56, -250, 8.5), (62, -196, 8.5), (100, -158, 9), (126, -176, 13), (132, -204, 11), (130, -226, 1.5)])
    than = t.dai(c, 1, -1)
    mo_ = '<linearGradient id="ptt-g" gradientUnits="userSpaceOnUse" x1="-130" y1="0" x2="70" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="ptt-m"><rect x="-220" y="-400" width="440" height="420" fill="url(#ptt-g)"/></mask>'
    dau = e(121, -190, 4.4, 5.4, '#F2483A', 2.2) + e(138, -190, 4.4, 5.4, '#F2483A', 2.2) + n_('M124,-216 L118,-230 M136,-216 L142,-230', 3, '#6A7080')
    q = lambda r, o: f'<ellipse cx="0" cy="-180" rx="{r}" ry="{r * .94:.0f}" fill="#8EE6C0" opacity="{o}"/>'
    return nhoe('ptt-q', q(168, .5) + q(128, .5), .75, 12) + n_('M-150,-250 C-126,-306 -70,-336 -10,-340 M154,-120 C132,-72 84,-40 24,-28', 4, '#E4FFF2') + mo_ + f'<g mask="url(#ptt-m)">{b.p(than, "#24252D")}{n_("M-60,-82 C-24,-90 -16,-130 -34,-166 M-70,-268 C-30,-288 30,-282 52,-250", 2.4, "#7A8092")}</g>' + dau


def phe_kim_bien_di():
    """1774: Phệ Kim Trùng thành thục tiến giai nhờ Thất Thải Đan, to bằng nắm tay, chói lòa kim quang, "bộ dáng giống hệt thể trưởng thành của Phệ Kim Trùng nhưng bên thân phân bố những hoa văn diễm lệ đủ mọi màu sắc", vằn cánh ngũ sắc sáng lên. Dáng Phệ Kim Trùng (dot1.bo_canh), vằn năm màu."""
    mau = ('#E8443A', '#2F9ADA', '#3FB56A', '#A85AD0', '#FFFFFF')
    def hoa(b, v):
        D_ = ('M58 -292Q104 -262 132 -214', 'M34 -270Q88 -236 142 -178', 'M24 -226Q78 -194 134 -146', 'M20 -182Q66 -156 112 -118', 'M20 -140Q50 -122 84 -98')
        return ''.join(b.n_(q, 17) + b.n_(q, 11, m) for q, m in zip(D_, mau))
    s = D1.bo_canh('pkb', '#2E2030', '#FFF3C4', '#FBE08A', '#F5C73C', '#8A4BB5', '#A8651E', '#FFDD6B', '#EDB02F', '#D8262A', hoa, lambda b: b.p('M-16-158Q0-128 16-158Z', '#E8443A', 0))
    return chop('pkb-q', 0, -170, 150, 130, '#FFE27A', .7, 18) + G.dat(0, 0, .96, s)


def doc_phong():
    """1781: Độc Phong ở Lan Độc đầm lầy, lẫn trong "một loại hoa lan mang theo kịch độc". User 2026-12-29: mẫu ong đã duyệt, tô đen xanh neon (màu hệ độc), đốm độc, giọt nọc; dưới là cành lan độc tím."""
    dom = ''.join(e(x, y, 5, 5, '#8EF04A', 0) for x, y in ((-20, -116), (22, -100), (-12, -52), (18, -40)))
    con = sang_vien(ong_mau('#3E5A40', '#16201A', '#D8F0C0', '#E8FA4A', GAN='#7AA05A', LONG='#8AB04A', kim='#7EF03A', tren=dom), '#4E5A4A')
    def lan_(x, y, k, r):
        c = ''.join(G.dat(0, 0, 1, p('M0,0 C-14,-10 -18,-34 0,-46 C18,-34 14,-10 0,0Z', m, 3), g) for g, m in ((180, '#7A3AA8'), (108, '#A060D0'), (-108, '#A060D0'), (54, '#8E4AC0'), (-54, '#8E4AC0')))
        return G.dat(x, y, k, c + p('M-10,-4 C-14,12 14,12 10,-4 C6,-12 -6,-12 -10,-4Z', '#D8F23A', 2.6) + e(0, 0, 3, 4, '#5A2A1E', 0), r)
    canh = p('M-150,10 C-120,-10 -60,-26 0,-30 C60,-34 120,-48 150,-78 L156,-70 C130,-38 64,-20 2,-18 C-56,-14 -108,-2 -136,16Z', '#4E7A3E', 3.4)
    return chop('dpq', 0, -80, 170, 70, '#A8E07A', .5, 18) + canh + lan_(-116, -28, 1.0, -14) + lan_(118, -50, .9, 14) + lan_(0, -20, .8, 0) + G.dat(0, -62, .92, con)


def bo_hu_linh():
    """1793: bọ cánh cứng "cả người đen tuyền", dài hơn trăm trượng, Hư Linh lão giả đứng trên đầu; "tơ trắng từ trong miệng bọ cánh cứng phun ra"; sau hóa khói đen. Khung 18 đen, sừng (tự chọn), tơ trắng, mép khói đen."""
    s = G.to(G.doc('18'), {'#E3B23C': '#34363F', '#F3D06A': '#4C4F5C', '#B9822A': '#22242B', '#D8392F': '#F2C23A', '#F4F6FA': '#34363F', '#5A1F1C': '#4A1A20'})
    s = G.bo(s, 'rx="3.4" ry="3.4"')
    s = sang_vien(s, '#7A8092').replace('fill="none" stroke="#22242B"', 'fill="none" stroke="#3A3D48"')
    sung = p('M-13,-106 C-12,-140 -8,-168 -24,-196 C-8,-190 0,-180 0,-172 C0,-180 8,-190 24,-196 C8,-168 12,-140 13,-106 Q0,-98 -13,-106Z', '#4C4F5C', 3.6).replace('#2A2E33', '#7A8092')
    to_ = ''.join(n_(q, 5.4, '#8E98A8') + n_(q, 3, '#FFFFFF') for q in ('M-8,-50 C-34,6 -70,-6 -96,16 C-124,34 -150,10 -186,24', 'M0,-48 C-4,14 -40,26 -64,34', 'M8,-50 C34,8 72,-4 100,18 C128,34 156,12 188,26'))
    khoi = ''.join(e(x, y, r, r * .8, '#23242C', 0) for x, y, r in ((-120, -120, 52), (120, -120, 52), (-80, -220, 52), (80, -220, 52), (0, -260, 60)))
    return nhoe('bhl', khoi, .42, 16) + G.dat(0, -14, 1.28, d.T(s + sung)) + to_


def van_khon_trung():
    """1794: chỉ nhắc "trứng của Vạn khôn trùng" dùng đổi Minh Hà linh nhũ, không tả. Vẽ ổ trứng, một quả nứt, ấu trùng thò đầu ra; "khôn" là đất nên màu vàng đất, vân quẻ khôn (ba vạch đứt) trên trứng (tự chọn)."""
    def trung(x, y, k, r, nut_=False):
        T_ = 'M0,-84 C40,-84 62,-34 58,4 C54,38 28,52 0,52 C-28,52 -54,38 -58,4 C-62,-34 -40,-84 0,-84Z'
        que = ''.join(n_(f'M-26,{q} H-6 M6,{q} H26', 6, '#9A6E2E') for q in (-26, -10, 6))
        return G.dat(x, y, k, p(T_, '#EBD9A6') + G.cat(f'vk{abs(x)}', T_, G.p('M10,-90 C60,-60 70,20 20,60 L80,60 L80,-90Z', '#D8BE7E', 0) + ('' if nut_ else que), 3.6) + n_('M-34,-46 C-28,-60 -20,-68 -10,-72', 5, '#FFFBEA'), r)
    au = p('M-40,24 C-50,-20 -36,-58 0,-58 C36,-58 50,-20 40,24Z', '#B8863A') + n_('M-40,4 Q0,18 40,4', 3, '#7E5820') + d.doi_(n_('M12,-54 C14,-74 26,-84 38,-86', 9, '#2A2E33') + n_('M12,-54 C14,-74 26,-84 38,-86', 3.4, '#7E5820') + e(17, -24, 10, 12, '#5AB86A', 3) + e(17, -23, 4.6, 6.6, '#17191F', 0) + e(14, -28, 2.6, 3, '#FFFFFF', 0)) + n_('M-8,-4 Q0,3 8,-4', 3)
    vo = p('M-58,4 L-44,-10 L-32,6 L-16,-12 L0,6 L16,-12 L32,6 L44,-10 L58,4 C54,38 28,52 0,52 C-28,52 -54,38 -58,4Z', '#EBD9A6') + G.p('M22,-2 L32,6 L44,-10 L58,4 C54,38 28,52 6,52 C24,40 28,18 22,-2Z', '#D8BE7E', 0) + n_('M-24,10 L-18,24 M36,14 L30,28', 2.8, '#9A6E2E')
    o_ = p('M-168,4 C-150,-24 -100,-30 0,-30 C100,-30 150,-24 168,4 C120,22 -120,22 -168,4Z', '#8E6A3A', 3.4) + n_('M-130,0 L-90,-10 M-60,6 L-20,-4 M30,4 L76,-8 M100,4 L136,-4', 3, '#5E4420')
    return BONG_DAT(170, 6) + trung(-88, -62, .98, -12) + trung(92, -60, .92, 12) + o_ + G.dat(0, -74, 1.3, au + vo)


def tu_dien_trung():
    """1797: "hai con linh trùng một tím một lục ... một con ngoài thân ẩn ẩn lôi điện tử sắc lập lòe"; mấy vạn năm, sánh Hợp Thể sơ kỳ. Bọ cánh cứng khép mai màu tím sẫm, vân tia chớp trên mai, tia điện tím bám mép."""
    s = G.to(G.doc('18'), {'#E3B23C': '#5A3A9A', '#F3D06A': '#8E6AD0', '#B9822A': '#3A2468', '#D8392F': '#F2E24A', '#F4F6FA': '#5A3A9A', '#5A1F1C': '#2A1646'})
    s = G.bo(s, 'rx="3.4" ry="3.4"', 'M-88,-104 C-86')
    van = d.ve_tia([d.dai_tia(q, 9) for q in ([(26, -204), (50, -176), (38, -166), (70, -132), (58, -124), (84, -92)], [(-26, -204), (-50, -176), (-38, -166), (-70, -132), (-58, -124), (-84, -92)])], '#E6D0FF', '#2E1A5A', 3.4)
    s = G.truoc(s, '<path d="M-84,-66', van)
    tia = tia_set(((-92, -118, .4, 24), (94, -112, .4, -28), (22, -186, .34, 30), (-22, -150, .3, 70)), '#F2E6FF', '#8A3AE0')
    return chop('tdt', 0, -130, 150, 120, '#B48AF0', .5, 18) + G.dat(0, -8, 1.24, d.T(s) + tia)


def kim_cuong_trung():
    """1797: "Loại mang đốm vàng này chính là Kim cương trùng, cả người cứng rắn vô cùng, cho dù linh bảo tấn công cũng không mảy may tổn thương". Bọ giáp đá xám cắt mặt như kim cương, đốm vàng."""
    s = G.to(G.doc('18'), {'#B9822A': '#5E6A7A', '#F3D06A': '#B4C2D0', '#D8392F': '#3A8AD8', '#E3B23C': '#8E9CAC', '#5A1F1C': '#33404E'})
    s = G.bo(s, 'rx="3.4" ry="3.4"', 'M-88,-104 C-86', 'M-104,-46 C-122', 'M0,-216 L0,-120')
    MAI = 'M-106,-44 L-118,-104 L-84,-172 L-34,-212 L34,-212 L84,-172 L118,-104 L106,-44 C74,-14 -74,-14 -106,-44Z'
    mat_ = G.p('M-34,-212 L34,-212 L46,-164 L0,-140 L-46,-164Z', '#C6D2DE', 0) + G.p('M-84,-172 L-34,-212 L-46,-164 L-84,-120 L-118,-104Z', '#A9B8C8', 0) + G.p('M84,-172 L34,-212 L46,-164 L84,-120 L118,-104Z', '#7E8EA0', 0)
    net_ = n_('M-34,-212 L-46,-164 L0,-140 L46,-164 L34,-212 M-46,-164 L-84,-120 L-118,-104 M46,-164 L84,-120 L118,-104 M-84,-120 L-106,-44 M84,-120 L106,-44 M0,-140 V-100', 3, '#4E5A6A')
    dom = ''.join(p(f'M{x},{y - r} L{x + r},{y} L{x},{y + r} L{x - r},{y}Z', '#F2C23A', 2.4) for x, y, r in ((0, -180, 11), (-66, -160, 10), (66, -160, 10), (-96, -84, 9), (96, -84, 9), (-28, -154, 6), (28, -154, 6), (-92, -128, 6), (92, -128, 6)))
    s = G.truoc(s, '<path d="M-84,-66', p(MAI, '#8E9CAC') + G.cat('kct', MAI, mat_ + net_ + dom, 3.8))
    return G.dat(0, 0, 1.28, d.T(s)) + d.sao4(-60, -236, 11) + d.sao4(112, -186, 8)


def huyet_duong_lang():
    """1797: Huyết Đường Lang, "thường gọi là Quỷ lang", sống thành đàn, "một trong những loại linh trùng hung tàn nhất". Bọ ngựa đỏ máu, đao trước đỏ sẫm, vệt trắng như mặt quỷ trên đầu (theo biệt danh), hai con nhỏ phía sau."""
    quy = G.dat(0, -228, 1, d.doi_(G.p('M10,-28 C28,-34 48,-32 58,-22 C44,-24 28,-22 14,-14Z', '#F6E2DC', 0)) + n_('M0,-30 V-12 M-10,38 L-6,28 M0,40 V28 M10,38 L6,28', 3, '#F6E2DC'))
    con = lambda: ngua('#B8242A', '#5E0E16', '#F0A79A', '#F6E04A', luoi='#7E1018', them=quy)
    return G.dat(-158, -190, .38, bo_bong(con())) + G.dat(158, -190, .38, bo_bong(con())) + G.dat(0, 0, 1.12, con())


def ngua_tim():
    """1810: thú cưỡi của Hồn Châu, dài hơn hai trượng, "từ đầu đến đuôi đều được bao phủ bởi những chiếc gai tua màu tím, trong miệng lộ ra răng nanh, chân trước như lưỡi dao thật lớn, bộ dáng giống như một con bọ ngựa thật lớn"; đàn con có "đôi cánh tím ngắn"."""
    def gai(x, y, g, h=24, w=6):
        return G.dat(x, y, 1, p(f'M{-w},3 L0,{-h} L{w},3 Q0,8 {-w},3Z', '#A468E0', 2.8), g)
    canh = canh_ve(14, -138, .84, -30, '#D9BCF4', '#8A5AC0')
    sau_ = d.doi_(''.join(gai(x, y, g, h) for x, y, g, h in ((50, -112, 62, 24), (54, -86, 82, 26), (54, -58, 98, 24), (50, -34, 118, 20))))
    dau_gai = d.doi_(''.join(gai(x, y, g, h, 5) for x, y, g, h in ((16, -262, 8, 26), (36, -264, 22, 24), (58, -258, 48, 22), (64, -238, 84, 20), (50, -212, 118, 18))))
    nanh = p('M-15,-206 L-10,-188 L-4,-205Z M4,-205 L10,-188 L15,-206Z', '#FFFFFF', 2.4)
    s = ngua('#5A3A82', '#38215A', '#C6A6E4', '#F2D23A', luoi='#C9C2DA', canh=canh + sau_ + dau_gai, them=nanh)
    bung_gai = ''.join(G.dat(x, y, 1, G.p('M-5,-3 L0,13 L5,-3Z', '#A468E0', 2.2)) for x, y in ((-12, -98), (12, -98), (0, -84), (-13, -68), (13, -68), (0, -46)))
    return G.dat(0, 0, 1.16, s[:s.rindex('</g>')] + bung_gai + '</g>')


def doc_dich_trung():
    """1814: Độc Dịch Ma Trùng "giống như Cự tàm màu xanh biếc, thân hình mập mạp dị thường", "sau lưng chợt lóe thanh quang, lại mọc ra một đôi cánh trong suốt", phun độc dịch. Tằm xanh biếc mập, đôi cánh trong, nhỏ dịch độc từ miệng."""
    s = tam('#2E9A86', '#5CC2A8', '#1C6658', '#E8F03A', rau=True)
    s = G.bo(s, 'M-13 30Q')
    mieng = G.dat(-62, -154, 1, p('M-22,-2 Q0,-10 22,-2 Q18,20 0,20 Q-18,20 -22,-2Z', '#16382E', 3) + p('M-6,8 C-8,30 -10,44 -6,58 C-2,66 6,64 7,56 C8,42 6,28 6,8Z', '#B8F04A', 2.8) + e(-2, 80, 6, 8, '#B8F04A', 2.6))
    ve_ = lambda x, y, k, r, o: f'<g opacity="{o}">' + G.dat(x, y, k, G.p('M0,0 C26,-34 90,-58 134,-40 C144,-20 110,8 60,14 C30,18 8,12 0,0Z', '#E6FBF4', 3.2) + n_('M8,-3 C44,-24 82,-36 122,-34 M22,3 C54,-4 86,-10 116,-20 M58,-22 L66,8 M90,-32 L94,0', 2.3, '#8CC8B8'), r) + '</g>'
    i = s.rindex('<g transform="translate(-62,-186)')
    j = s.index('/>') + 2
    s = s[:j] + ve_(-6, -96, 1.2, -56, .85) + s[j:i] + ve_(0, -82, 1.25, -22, .88) + s[i:] + mieng
    return G.dat(-8, 0, 1.02, s)


def ngua_cu_hinh():
    """1842: siêu cấp ma thú "giống như bọ ngựa nhưng được thân thể to lớn gấp vạn lần", hơn hai trăm con. Bọ ngựa nâu đen giáp dày, mắt đỏ, đao xám, ma khí quanh thân; dãy núi nhỏ dưới chân cho thấy cỡ khổng lồ."""
    giap = G.p('M-22,-118 Q0,-106 22,-118 L25,-104 Q0,-92 -25,-104Z M-26,-90 Q0,-78 26,-90 L27,-76 Q0,-64 -27,-76Z M-24,-62 Q0,-50 24,-62 L20,-48 Q0,-38 -20,-48Z', '#4E4034', 2.6)
    sung = G.dat(0, -228, 1, d.doi_(p('M22,-34 C30,-52 46,-60 62,-58 C54,-50 50,-42 48,-34Z', '#8E7A60', 3.2)))
    s = sang_vien(ngua('#5E4E40', '#33291F', '#B8A488', '#F0382E', luoi='#A9AEB8', them=giap + sung), '#1E1A18')
    ma_ = ''.join(e(x, y, r, r * .8, '#2A2030', 0) for x, y, r in ((-110, -120, 60), (110, -120, 60), (-70, -260, 60), (70, -260, 60), (0, -60, 90)))
    nui = p('M-208,16 L-168,-30 L-148,-14 L-112,-52 L-80,-8 L-56,-24 L-24,16Z', '#7E8A78', 3.2) + p('M36,16 L66,-20 L86,-6 L124,-46 L150,-12 L172,-28 L208,16Z', '#7E8A78', 3.2) + n_('M-112,-52 L-104,-28 L-116,-16 M124,-46 L118,-24 L130,-14', 2.6, '#566052')
    return nhoe('nch', ma_, .4, 16) + G.dat(0, 6, 1.24, bo_bong(s)) + nui


def ong_lua(ma, F, S, canh, lua1, lua2, phun=False):
    """Ong hệ hỏa: thân cháy, đuôi có lưỡi lửa; phun: luồng lửa từ miệng về bên trái."""
    con = ong_ben(ma, F, S, canh, '#FFF6D0', GAN=lua1, kim=S, kim_dai=26, LONG=lua2)
    if not phun:
        return con
    lu = f'<path d="M-92,26 C-120,20 -150,34 -190,24 C-178,40 -196,52 -212,56 C-184,62 -150,60 -130,56 C-112,52 -98,40 -92,26Z" fill="{lua1}"/>'
    lu2 = f'<path d="M-94,30 C-120,28 -142,38 -168,40 C-150,50 -128,50 -112,46 C-102,42 -96,36 -94,30Z" fill="{lua2}"/>'
    return nhoe(ma + '-l', lu, .9, 4) + nhoe(ma + '-l2', lu2, 1, 2.4) + con


def hoa_phong():
    """1843-1845: từ ba hồ lô phun ra Hỏa Phong cỡ ngón tay, hóa ba đoàn Hỏa Vân, "tam sắc hỏa phong". User 2026-12-29: mẫu ong đã duyệt, ba màu (đỏ, vàng, lam tự chọn), mỗi màu một đoàn mây lửa mờ."""
    cho = ((-92, -172), (96, -168), (0, -34))
    may_ = ''.join(chop(f'hp{i}', x, y - 70, 96, 84, BA_LUA[i][4], .55, 18) for i, (x, y) in enumerate(cho))
    lon = ''.join(G.dat(x, y, .5, _hoa(*BA_LUA[i][:4], BA_LUA[i][4])) for i, (x, y) in enumerate(cho))
    nho = ''.join(trung_nho(BA_LUA[i][0], BA_LUA[i][1], BA_LUA[i][2], '#FFF6C0', x, y, k, r) for i, x, y, k, r in ((0, -166, -300, .3, -16), (0, -40, -312, .26, 10), (1, 50, -308, .26, -10), (1, 168, -296, .3, 14), (2, -108, -60, .28, -12), (2, 110, -56, .28, 12)))
    return may_ + nho + lon


def hoa_phong_vuong():
    """1846: "ba con ong rất lớn, chúng phun ra ba loại hoả diễm khác nhau ... ba con Hoả Phong Vương". User 2026-12-29: mẫu ong đã duyệt, ba ong chúa có mào lửa, mỗi con một màu lửa (đỏ, vàng, lam tự chọn) phả xuống."""
    def mot(i, x, y, k):
        c = BA_LUA[i]
        return chop(f'hv{i}', x, y - 110 * k / .6, 92, 90, c[4], .45, 18) + G.dat(x, y, k, _hoa(*c[:4], c[4], True) + luong_lua(f'hvl{i}', -166, 40, 18, c[4], c[2]))
    return mot(1, 74, -176, .5) + mot(2, -84, -124, .54) + mot(0, 44, -16, .62)


def _hoa(F, S, canh, mat, lua, vuong=False):
    """Ong lửa trên mẫu ong đã duyệt; vuong: ong chúa có mào lửa và hơi lửa phả xuống."""
    mao = p('M-22,-236 C-34,-258 -26,-276 -20,-288 C-14,-270 -8,-268 -4,-276 C-4,-292 2,-300 8,-312 C10,-292 24,-280 20,-262 C28,-266 30,-274 32,-282 C40,-262 34,-244 22,-236 C8,-244 -8,-244 -22,-236Z', lua, 3) if vuong else ''
    nguc = p('M-10,-52 C-16,-66 -4,-72 -2,-86 C6,-76 0,-70 8,-66 C10,-72 14,-74 14,-80 C22,-64 14,-48 2,-46 C-4,-46 -8,-48 -10,-52Z', lua, 2.6)
    return ong_mau(F, S, canh, mat, GAN=lua, LONG=canh, kim=S, tren=mao + nguc)


BA_LUA = (('#E8482A', '#6E1810', '#FFE0C8', '#FFF6C0', '#FF8A3A'), ('#F2B42A', '#8A4E0E', '#FFF6D0', '#FFFFFF', '#FF7A2A'), ('#3A8AE0', '#1A3A78', '#DCF0FF', '#FFF6C0', '#8AE0FF'))


DS = [('Phụ Tâm Ti', phu_tam_ti), ('Phệ Kim Trùng biến dị', phe_kim_bien_di), ('Độc Phong', doc_phong), ('bọ cánh cứng của Hư Linh', bo_hu_linh), ('Vạn khôn trùng', van_khon_trung), ('Tử điện trùng', tu_dien_trung),
      ('Kim cương trùng', kim_cuong_trung), ('Huyết Đường Lang', huyet_duong_lang), ('Quái trùng bọ ngựa tím', ngua_tim), ('Độc Dịch Ma Trùng', doc_dich_trung), ('bọ ngựa cự hình', ngua_cu_hinh),
      ('Hỏa Phong', hoa_phong), ('Hoả Phong Vương', hoa_phong_vuong)]
