"""Lô 4-08 linh thú đợt 4. Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-08.md."""
from bo4 import *


def ma_cam_trang():
    """2010: "một đầu ma cầm toàn thân trắng như tuyết, rất giống như một đầu cự ưng, nhưng trên trán lại có một khỏa yêu mục xanh biếc". Khung 06 + đầu ưng chuẩn, vuốt liềm; bay."""
    than, dau = d.tach_dau('06', {'#A9BBCD': '#F6F8FB', '#6F849B': '#C3CEDA', '#EDF2F7': '#FFFFFF'}, {'#A9BBCD': '#F6F8FB', '#6F849B': '#C3CEDA', '#EDF2F7': '#FFFFFF', '#E0A63A': '#E8A22E'})
    dau = d.dau_ung(dau)
    return bay(d.T(than + G.dat(0, -210, 1, dau + mat_thu_ba(0, -30, .82, '#1FB07A'))), 22, 1.06)


def bach_giao():
    """2147: "bốn con bạch giao đang liên tục phun mây nhả khói" kéo thú xa trắng như ngọc. Một con đại diện, trắng ngọc, mây khói quanh mình, lơ lửng."""
    s = bo_bong(d.giao_('#AEBECE', MUC='#F7F9FB', MUC2='#DCE5EE', MUC3='#BCCAD8', BUNG='#EAF4F8', VAN='#B9CEDC', LUC='#4A9AD0')).replace('#666D7E', '#D9C48E').replace('#A6ABBE', '#A88E4E')
    return G.dat(0, -28, .9, s) + khoi_mieng('bg-k', 0, -196, '#FFFFFF', 1.1, .9) + may(-112, -16, 1.05) + may(108, -14, 1.1) + may(0, -4, 1.0)


def su_tu_lua():
    """2187: đàn "cổ thú giống như sư tử", "sư tử lửa", con đầu đàn cuốn "cỗ khí nóng hừng hực". Thân khung 01 đỏ cam, bờm và chỏm đuôi bằng lửa, aura một ngọn lửa; hoa văn cổ thú ở hai chân trước."""
    import hoa_van_co as HV
    s = G.bo(thu_goc(('#D8642A', '#A03E16', '#F6C27A'), '#FFE04A'), *d.TAI01, 'M-11,-232', 'M-28,-100')
    b1 = ''.join(G.dat(0, -160, 1, p('M-26,-84 C-34,-110 -20,-118 -14,-140 C-6,-126 2,-128 6,-146 C22,-128 30,-108 24,-84Z', '#F0862A', 3.6), g) for g in range(-176, 180, 26))
    b2 = ''.join(G.dat(0, -160, 1, p('M-16,-80 C-20,-98 -10,-106 -4,-120 C2,-108 16,-100 14,-80Z', '#FFD04A', 0), g) for g in range(-170, 180, 26))
    tai = d.doi_(e(60, -224, 17, 15, '#D8642A') + e(60, -222, 8, 7, '#7A2A12', 0))
    s = d.chen_dau(s, b1 + b2 + tai)
    chop = p('M130,-236 C112,-256 122,-276 134,-288 C136,-276 142,-274 148,-296 C164,-276 172,-254 154,-236 C148,-228 138,-228 130,-236Z', '#F0862A', 3.4) + p('M136,-240 C130,-254 138,-262 144,-270 C152,-258 156,-248 150,-240Z', '#FFD04A', 0)
    hv = HV.moc(-42, -34, -10, .6, 27, -5, 10.5) + HV.moc(42, -34, -10, .6, 27, -5, 10.5)
    s = s.replace(d.DAU01, G.dat(0, 0, 1, chop + hv) + d.DAU01, 1)
    return G.dat(0, 0, .94, aura_ngon('stl', -6, 0, 1.36, .98) + d.T(s))


def tran_xanh():
    """2190: dưới chân lão tổ Hoa Thạch "đang đứng lên một con trăn màu xanh rất lớn", lơ lửng trên trời. Trăn xanh lục ba khoanh, đốm hoa trăn; bay."""
    F, DM = '#4C9A4A', '#2A6A32'
    dom = lambda x, y: e(x, y, 15, 9.5, '#8CC868', 0) + e(x, y, 15, 9.5, 'none', 3).replace('#2A2E33', DM)
    s = d.thoi(ran_mau(F, '#E9F2C8', DM, '#F2B83A', v='#3A8440'), '#3A8440', dom)
    kh = K.But('trx', '#22262C', K.NET).p('M-146-52C-74-28 74-28 146-52C192-50 196 24 152 36C74 52 -74 52 -152 36C-196 24 -192-50 -146-52Z', F) + ''.join(dom(x, 4) for x in range(-126, 140, 42))
    return G.dat(0, -56, .82, G.dat(0, -34, 1, bo_bong(s)) + kh)


def khi_trang():
    """2196: "vài con khỉ lông trắng ... cao chỉ cỡ nửa thước, trắng muốt như tuyết, hai mắt đỏ đậm" dâng trà. Khung 04; hai tay gập trước bụng bưng khay ấm chén (user 2026-12-27: cầm ở tay, không đội đầu)."""
    khay = p('M-66,-6 L66,-6 L57,7 L-57,7Z', '#8A4A2E', 3.4) + n_('M-60,-1 L60,-1', 2, '#C0844E')
    am = p('M-22,-8 C-34,-22 -28,-42 -8,-44 L10,-44 C30,-42 34,-22 24,-8Z', '#F2EFE4', 3.2) + p('M24,-32 C36,-34 38,-44 46,-46 C46,-34 40,-20 27,-16Z', '#F2EFE4', 3) + n_('M-25,-34 C-44,-40 -44,-14 -24,-16', 5) + n_('M-25,-34 C-44,-40 -44,-14 -24,-16', 1.6, '#F2EFE4') + p('M-10,-44 Q1,-54 12,-44Z', '#F2EFE4', 3) + e(1, -53, 4, 4, '#5E9A78', 2.4) + n_('M-14,-26 C-6,-34 4,-18 16,-28', 2.6, '#5E9A78')
    chen = lambda x: p(f'M{x - 11},-22 L{x + 11},-22 C{x + 10},-10 {x + 6},-7 {x},-7 C{x - 6},-7 {x - 10},-10 {x - 11},-22Z', '#F2EFE4', 2.8)
    W, DA = '#F8F9FB', '#E3B4A6'
    s = G.to(G.doc('04'), {'#53565F': W, '#B3A299': DA, '#CDBDB3': '#F0CFC4', '#7FD26A': '#D8242A', '#757983': '#FFFFFF', '#6B6F79': '#DDE3EA'})
    s = G.bo(s, 'M58,-150 C92', 'M76,-68', 'M82,-36')
    i = s.index('<g transform="translate(0,-66) scale(.86)"')
    tay = d.doi_(d.ong('M54,-150 C92,-138 102,-100 70,-80', 23, W))
    ban = d.doi_(p('M44,-84 C46,-96 66,-98 74,-88 C80,-78 74,-66 62,-66 C50,-66 43,-74 44,-84Z', DA, 3.6) + n_('M50,-72 L48,-80 M58,-68 L57,-77', 2.4))
    bung = tay + G.dat(0, -88, .92, khay + G.dat(-10, 0, .86, am) + chen(42)) + ban
    return d.T(s[:i] + bung + s[i:])


def ran_den_hai_dau():
    """2208: "một con rắn đen hai đầu" đánh nhau với rùa trong hồ, tranh rong màu hoàng kim. Rắn đen trơn bóng, hai đầu tròn, mắt lục (tự chọn), khoanh dưới ngập trong nước."""
    F, B, NG = '#34363F', '#8A8E99', '#1C1D23'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#50535F', mat='#7ED05A', vien='#121317')), '#50535F', lambda x, y: n_(f'M{x - 13},{y - 4} Q{x},{y + 5} {x + 13},{y - 4}', 3, '#5E626F'))
    dau = dau_ran(F, B, NG, '#7ED05A', '#50535F')
    c = lambda q: co_dau(F, B, NG, [(10 + q * 14, -80, 33), (10 + q * 38, -126, 32), (8 + q * 66, -172, 29), (6 + q * 86, -204 - 14 * (q > 0), 26)], dau, .74, '#121317', f'rdh{q + 1}', -30)
    return bo_bong(nhieu_dau(s, [c(-1), c(1)])) + nuoc(-34)


def phi_ho():
    """2212, 2214: "một đầu Phi Hổ trắng như tuyết", linh thú Hợp Thể kỳ của Mạc Giản Ly, sau gọi Bạch Hổ. Khung 01 trắng, vằn hổ xám đen, chữ vương, đôi cánh lông vũ mọc giữa lưng (theo tên "phi")."""
    s = G.bo(thu_goc(('#F6F8FA', '#C9D1DA', '#FFFFFF'), '#5AB0E0'), 'M-28,-100', 'M-11,-232')
    van = n_('M-16,-212 L16,-212 M-13,-201 L13,-201 M-16,-190 L16,-190 M0,-212 L0,-190', 5, '#3A3F4A') + d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z', '#3A3F4A', 0) + p('M50,-216 L38,-196 L58,-206Z', '#3A3F4A', 0))
    than_v = p('M64,-166 L74,-128 L82,-168Z M96,-172 L104,-130 L114,-172Z M150,-128 L118,-120 L150,-110Z M148,-92 L122,-88 L146,-78Z M-60,-70 L-36,-64 L-58,-56Z M60,-70 L36,-64 L58,-56Z M156,-196 L140,-202 L156,-210Z M154,-222 L138,-226 L150,-234Z', '#3A3F4A', 0)
    cv = canh_vu(['#FFFFFF', '#F1F4F8', '#E3E9F0', '#D3DCE6'], '#AEBBCB')
    than_d = G.duong(s, 'M-40,-128')
    i = s.index(d.DAU01)
    than = G.truoc(s[:i], '<path d="M-40,-128', canh_o(cv, -74, -140, .88, True, 4))      # user 2026-12-27: hai cánh bằng nhau, đối xứng qua đầu
    than += f'<clipPath id="ph-t"><path d="{than_d}"/></clipPath><g clip-path="url(#ph-t)">{than_v}</g>' + canh_o(cv, 74, -140, .88, goc=4)
    j = s.rindex('</g></g>')
    return G.dat(24, 0, 1, d.T(than + s[i:j] + van + '</g></g>'))


def chan_linh_huyen_vu():
    """2234: Hàn Lập biến thân Huyền Vũ: "một con rùa lớn toàn thân ngăm đen ... trên từng cục giáp xác đen xì ở trên thân mơ hồ có vô số Tinh văn lưu chuyển không ngừng phát ra một tầng màn sáng bao phủ". Khung 12 đen, tinh văn sáng trên mai, màn sáng nhạt bao quanh."""
    s = G.to(G.doc('12'), {'#8DAF8C': '#474C58', '#587A5E': '#23262F', '#7C9A78': '#343945', '#D9E6C6': '#6A7080', '#E3B23C': '#8FD8F2'})
    sao = ''.join(d.sao4(x, y, r, '#CDEBFA') for x, y, r in ((-62, -168, 9), (0, -204, 10), (62, -168, 9), (-104, -122, 7), (104, -122, 7), (-30, -184, 5), (32, -186, 5), (0, -160, 7), (-84, -146, 5), (84, -148, 5)))
    net = n_('M-104,-122 L-62,-168 L-30,-184 L0,-204 L32,-186 L62,-168 L104,-122 M-62,-168 L0,-160 L62,-168', 1.8, '#7FC4E4')
    man = f'<path d="M-196,4 C-206,-120 -140,-262 0,-262 C140,-262 206,-120 196,4Z" fill="#BFE6F6" fill-opacity=".28" stroke="#9AD4EC" stroke-width="2.6"/>'
    return man + d.T(G.truoc(s, d.VIEN_MAI, net + sao) if d.VIEN_MAI in s else s)


def hoa_huyet_xa():
    """2248: con rắn nhỏ "màu hồng thẫm" của Tam Toàn đạo nhân, "quỷ dị tránh thoát", cắn tiêm Huyết Độc. Rắn nhỏ mảnh hồng thẫm trơn, nanh dài, giọt huyết độc."""
    s = G.bo(ran_mau('#B02A52', '#F4C0CC', '#7A1636', '#F2E04A', v='#C84A6E', thoi=False), 'M-46 44Q0', 'M0 56V82', 'M0-62L9')
    s += n_('M-108,-52 C-80,-42 -40,-36 0,-35 M-72,-104 C-48,-98 -24,-95 0,-94', 4, '#DE7A96') + G.dat(0, -252, 1, mieng_ha(32, '#4A0A1E', '#F08AA0', 1.3))
    giot = lambda x, y: p(f'M{x},{y} C{x + 9},{y + 14} {x + 8},{y + 24} {x},{y + 25} C{x - 8},{y + 24} {x - 9},{y + 14} {x},{y}Z', '#8E0F2A', 2.6)
    return G.dat(0, 0, .74, s + giot(-18, -186) + giot(19, -180))


def huyet_mang_xa():
    """2284: quái kiếm "đỏ như máu uốn lượn dị thường" hóa thành huyết xà bảy tấc, "lăn mình, thoáng cái chui vào trong hư không"; một trong thập đại độc trùng. Khung rắn cuộn 09 như các con khác (user 2026-12-27: bản uốn sóng trông lạ), đỏ máu, đầu tam giác nanh dài, Vệt sáng gấp khúc trên thân gợi lưỡi kiếm; nhỏ, bay."""
    F, B, NG = '#C8141E', '#F6A0A0', '#7A0A12'
    s = d.thoi(ran_mau(F, B, NG, '#F6E04A', v='#8E0E18'), '#8E0E18', lambda x, y: n_(f'M{x - 17},{y + 4} L{x - 5},{y - 6} L{x + 5},{y + 4} L{x + 17},{y - 6}', 3.4, '#FF6A6A'))
    than, _ = tach_ran(s)
    dau = dau_tam_giac(F, NG, '#F6E04A', '#22262C', 'hmxd') + p('M-20,52 L-14,78 L-7,56Z M7,56 L14,78 L20,52Z', '#FFFFFF', 2.6) + n_('M0,-52 L0,-24', 4, '#FF6A6A')
    return bay(G.dat(0, 0, .8, d.quang(than, '#FF5A5A', ((20, .2), (10, .3))).replace('height="482"', 'height="600"') + than + G.dat(0, -246, .96, dau)), 34)


def tuyet_tung():
    """2324: "một con tùng thử (sóc) trắng như tuyết cao hơn một thước, hai chân trước đang giữ một mâm đựng đầy linh quả đặt trên đầu", "hai mắt đen nhánh linh động". Sóc ngồi thẳng, đuôi xù lớn cuộn sau lưng, mâm quả trên đầu."""
    W, X, DM = '#FBFCFE', '#E3EAF1', '#B9C6D3'
    duoi = p('M40,-20 C96,-10 150,-50 150,-118 C150,-178 118,-216 84,-212 C54,-208 50,-172 76,-168 C62,-150 58,-128 62,-104 C66,-72 56,-50 30,-44Z', X, 3.8) + n_('M66,-34 C104,-44 126,-78 124,-122 C122,-156 108,-180 90,-186 M56,-48 C84,-60 96,-88 94,-122', 3, DM)
    than = p('M-46,-6 C-66,-40 -62,-100 -34,-128 L34,-128 C62,-100 66,-40 46,-6 C20,6 -20,6 -46,-6Z', W, 3.8) + e(0, -58, 27, 42, X, 0)
    chan = d.doi_(p('M14,-8 C22,-22 52,-22 58,-6 C62,6 50,8 36,8 L18,8 C8,8 8,0 14,-8Z', W, 3.6) + n_('M36,7 V0 M47,7 V0', 2.4))
    dau = d.doi_(p('M30,-206 C32,-232 44,-248 56,-252 C66,-238 68,-216 60,-196Z', W, 3.6) + p('M40,-210 C42,-226 48,-236 54,-240 C58,-230 58,-216 54,-204Z', '#F0C9C9', 0))
    dau += p('M0,-220 C42,-220 70,-196 70,-164 C70,-134 40,-114 0,-114 C-40,-114 -70,-134 -70,-164 C-70,-196 -42,-220 0,-220Z', W, 3.8)
    dau += d.doi_(e(31, -168, 12, 14, '#17191F', 0) + e(27, -174, 4.4, 5, '#FFFFFF', 0) + e(34, -162, 2.2, 2.6, '#FFFFFF', 0) + e(48, -146, 9, 5.5, '#F6CFCF', 0) + n_('M44,-140 L72,-144 M43,-134 L70,-132', 2)) + e(0, -152, 6.5, 4.8, '#C87A7E', 2.4) + n_('M0,-147 V-141 M-11,-139 Q-5,-133 0,-140 Q5,-133 11,-139', 2.6) + p('M-5,-137 V-128 H5 V-137', '#FFFFFF', 2)
    tay = d.doi_(d.ong('M42,-112 C80,-128 88,-190 66,-238', 17, W))
    mam = p('M-86,-252 L86,-252 C78,-236 60,-232 0,-232 C-60,-232 -78,-236 -86,-252Z', '#A8703E', 3.6) + n_('M-74,-245 L74,-245', 2.2, '#D8A468')
    qua = ''.join(e(x, y, r, r, m) + n_(f'M{x},{y - r} q2,-6 6,-8', 2.4, '#3E6A34') + e(x - r * .3, y - r * .35, r * .22, r * .22, '#FFFFFF', 0) for x, y, r, m in ((-46, -266, 15, '#E0483E'), (-14, -268, 16, '#F2A53A'), (20, -267, 15, '#8A5CC0'), (50, -265, 14, '#5AB05A'), (-30, -290, 14, '#5AB05A'), (3, -292, 15, '#E0483E'), (35, -289, 13, '#F2C23A')))
    ban = d.doi_(e(66, -240, 11, 10, W, 3.4))
    return BONG_DAT(100, 16) + G.dat(-14, 0, 1.0, duoi + than + chan + tay + dau + qua + mam + ban)


def hoa_tu_thu():
    """2349: "một con quái giao màu đỏ râu dài ... phun từng đoàn lôi hỏa"; Hỏa Tu Thú, "thánh thú hệ hỏa" từ Tiên giới. Giao đỏ, cặp râu dài lửa cam rủ hai bên, aura một ngọn lửa; lơ lửng trong biển lửa."""
    s = bo_bong(d.giao_('#8E1A14', MUC='#D8342A', MUC2='#B02418', MUC3='#7E160E', BUNG='#FFDFA0', VAN='#E89A5A', LUC='#FFE04A')).replace('#666D7E', '#F2A02E').replace('#A6ABBE', '#A8541A')
    # râu dài thuôn nhọn hai đầu, mọc từ hai bên mép; bỏ râu đen của khung (user 2026-12-27: viên tròn ở gốc râu khó hiểu)
    s = re.sub(r'<path d="M80 584C120[^>]*/>', '', s)
    rau = dai_thon(bez((34, -206), (84, -232, 122, -196, 130, -140), (136, -96, 152, -72, 178, -84), (194, -94, 188, -114, 172, -108)), 13, '#F28A2E', '#2A2E33', 3)
    rau += dai_thon(bez((28, -200), (62, -192, 70, -152, 66, -112), (64, -84, 78, -66, 96, -76)), 9.5, '#FFC24A', '#2A2E33', 2.8)
    return G.dat(0, -14, .88, aura_ngon('htt', 4, 0, 1.55, 1.05) + s + d.doi_(rau))


DS = [('Ma cầm trắng', ma_cam_trang), ('bạch giao', bach_giao), ('sư tử lửa', su_tu_lua), ('trăn xanh của Hoa Thạch', tran_xanh), ('khỉ lông trắng', khi_trang),
      ('rắn đen hai đầu', ran_den_hai_dau), ('Phi Hổ', phi_ho), ('Chân Linh Huyền Vũ', chan_linh_huyen_vu), ('Hóa Huyết Luyện Xà', hoa_huyet_xa), ('Huyết Mang Xà', huyet_mang_xa),
      ('Tuyết Tùng thú', tuyet_tung), ('Hỏa Tu Thú', hoa_tu_thu)]
