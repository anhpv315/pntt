"""Lô 4-38: kim sư, phi mã khôi lỗi, đám ma thú Ma Kim Sơn Mạch (1526-1582)."""
from thu7 import *


def kim_su():
    """1526: "hai kim sắc cự sư" kéo thú xa của Thiên Cơ Tử, "kim sắc cự sư mọc bốn cánh", bay cách mặt đất vài thước. Vẽ một con."""
    cv = lambda: canh_vu(('#FFF3C8', '#F6D878', '#E2B23E', '#B9822A'), '#FFFFFF')
    canh = canh_o(cv(), -56, -168, .88, True, -24) + canh_o(cv(), -58, -112, .72, True, 22) + canh_o(cv(), 56, -168, .88, goc=-24) + canh_o(cv(), 58, -112, .72, goc=22)
    s = su_tu(('#F0BC3E', '#B07C1E', '#FFEDB0'), '#C8801E', '#8A5410', '#3E8AC0')
    s = G.truoc(s, '<path d="M-40,-128', canh)
    return bay(G.dat(22, 0, .96, bo_bong(d.T(s))), 14)


def kim_si():
    """1531: "đám kim sí cự nhân", chỉ nhắc tên. Người khổng lồ, hai cánh vàng; quấn da thú, tóc búi tự chọn."""
    DA = '#D2A074'
    cv = lambda: canh_vu(('#FFE9A0', '#F2CC52', '#D9A22E', '#A87418'), '#FFF8DC')
    canh = canh_o(cv(), -34, -146, 1.12, True, -4) + canh_o(cv(), 34, -146, 1.12, goc=-4)
    toc = p('M-94,20 C-108,-60 -64,-112 0,-112 C64,-112 108,-60 94,20 L80,-20 L60,-40 L30,-54 L0,-60 L-30,-54 L-60,-40 L-80,-20Z', '#7A4A1E', VD) + e(0, -122, 28, 23, '#7A4A1E', VD) + p('M-26,-108 L26,-108 L24,-96 L-24,-96Z', '#E2B23E', 4)
    m = d.mat_ng('#C8861E') + d.rang(56, 40, 22, '#FFFFFF') + p('M-18,40 C-18,28 18,28 18,40 C18,48 -18,48 -18,40Z', '#BC8A60', 4)
    da_thu = p('M-54,-86 Q0,-74 54,-86 L64,-44 L48,-50 L38,-34 L22,-46 L6,-30 L-10,-46 L-26,-34 L-40,-50 L-62,-42Z', '#8A5A2E', 3.6) + p('M-54,-92 Q0,-80 54,-92 L54,-80 Q0,-68 -54,-80Z', '#E2B23E', 3.4)
    return d.nguoi(DA, DA, DA, DA, d.dau_nguoi(DA, m + toc), to_tay=1.42, sau=canh, them=da_thu + n_('M-26,-134 Q-13,-124 -2,-132 M26,-134 Q13,-124 2,-132', 3, '#A87A50'))


def phi_ma_kl():
    """1542: "bốn con phi mã đen nhánh, đầu có một sừng", lưng có hai cánh màu đen, phần lớn thân "bao trùm một tầng chiến giáp màu đen", lơ lửng; cùng kỵ sĩ đều là khôi lỗi, kéo Địa U chiến xa. Vẽ một con: đồng sỉn ngả đen, mắt và khớp neon."""
    b = dict(sam='#17181C', dam='#2E3036', vua='#44464C', sang='#595A5C', vien='#9A8450')
    s = G.to(G.doc('01'), {'#F0B72F': b['sang'], '#B9822A': b['dam'], '#FFE08A': b['vien']})
    s = G.bo(s, 'M-28,-100')
    s = kl_than(b, s, canh=True)
    cv = lambda: canh_vu((b['vua'], b['dam'], b['sam']), b['vien'], CANH_VAI)
    sau, truoc = canh_vai(cv(), goc=4, x=62, y=-108)
    s = G.truoc(s, '<path d="M-40,-128', sau)
    than = s[:s.index(d.DAU01)] + guoc_(b['sam']) + truoc
    sung = p('M-9,-58 C-8,-96 -3,-126 0,-146 C3,-126 8,-96 9,-58 C6,-50 -6,-50 -9,-58Z', b['vien'], 3.6) + n_('M-8,-76 L8,-84 M-6,-98 L6,-106', 2.8, b['sam'])
    dau = dau_ngua(b['sang'], b['vua'], b['sam'], d.NEON) + d.doi_(e(30, -14, 10, 11, d.NEON, 3.2) + e(30, -14, 4.4, 5, d.NEON_SANG, 0)) + p('M-26,-42 L26,-42 L18,30 L-18,30Z', b['vua'], 3.4) + n_('M0,-40 L0,28', 2.8, b['vien']) + sung
    return bay(G.dat(22, 0, .96, bo_bong(d.T(than + G.dat(0, -174, 1, dau) + '</g>'))), 16)


def thieu_chu():
    """1552: "Phần dưới thi thể này giống như một con cự mãng màu xanh biếc, nửa phía trên lại giống như thằn lằn, hai cánh tay một lớn một nhỏ", ngón tay xanh biếc sắc bén. Đầu đã bị chém trong truyện: vẽ đầu thằn lằn theo nửa trên, tự chọn."""
    X, DM, BU, T_ = '#2E9C94', '#1C6A68', '#CFE8D2', '#6E8A4A'
    TD = '#4C6632'
    ran_ = ran_mau(X, BU, DM, '#F2C23A')
    than_ = 'M-44,-60 C-52,-100 -66,-150 -46,-196 C-20,-210 20,-210 46,-196 C66,-150 52,-100 44,-60Z'
    vay_ = ''.join(n_(f'M{x - 8},{y} Q{x},{y + 9} {x + 8},{y}', 2.6, TD) for i, y in enumerate(range(-196, -60, 15)) for x in range(-60 + (8 if i % 2 else 0), 64, 16))
    bung = p('M-22,-200 C-30,-150 -26,-100 -22,-56 L22,-56 C26,-100 30,-150 22,-200Z', '#DDE3B4', 3) + n_('M-27,-160 L27,-160 M-27,-136 L27,-136 M-26,-112 L26,-112 M-24,-88 L24,-88', 2.8, '#A8AE78')
    vuot_ = lambda x, y, k, r: G.dat(x, y, k, ''.join(G.dat(0, 0, 1, p('M-7,-10 L0,-46 L7,-10Z', '#3FD0B8', 2.8), g) for g in (-34, 0, 34)), r)
    tay_to = d.ong('M46,-166 C84,-138 124,-134 134,-168', 38, T_) + vuot_(136, -186, 1.15, 10) + e(136, -186, 27, 25, T_, 3.6) + n_('M125,-190 L123,-202 M136,-192 L136,-205 M147,-190 L150,-202', 3)
    tay_nho = d.ong('M-46,-168 C-66,-148 -86,-146 -92,-164', 17, T_) + vuot_(-93, -172, .6, -10) + e(-93, -172, 12, 11, T_, 3.4)
    gai = ''.join(p(f'M{x - 9},{y + 8} L{x},{y - 20} L{x + 9},{y + 8}Z', TD, 3.2) for x, y in ((-26, -62), (0, -70), (26, -62)))
    dau = gai + p('M0,-64 C38,-64 58,-46 64,-20 C84,-8 92,16 78,32 C58,52 28,58 0,58 C-28,58 -58,52 -78,32 C-92,16 -84,-8 -64,-20 C-58,-46 -38,-64 0,-64Z', T_)
    dau += d.doi_(e(42, -24, 15, 16, '#F2C23A', 3.6) + e(42, -24, 4.4, 12, '#17191F', 0) + n_('M22,-40 L58,-44', 5.5) + e(12, 6, 3.6, 4.4, '#23301A', 0)) + n_('M-72,24 Q-36,36 0,30 Q36,36 72,24', 4) + p('M-50,30 L-44,44 L-37,33Z M-24,33 L-18,46 L-12,32Z M12,32 L18,46 L24,33Z M37,33 L44,44 L50,30Z', '#FFFFFF', 2.2)
    tren = tay_nho + p(than_, T_, 3.6) + G.cat(ma('tc'), than_, vay_ + bung, 3.6) + tay_to
    return nhieu_dau(ran_, [(tren, G.dat(0, -240, .92, dau))])


def cu_thu():
    """1553: ma thú Cự thủ, "Hấp hồn thuật"; đầu to chiếm gần hết thân, xám trắng, cao vài tầng lầu, phun hoàng hà nuốt người (DB). Tay chân nhỏ dưới đầu."""
    F, DM = '#C9CBCC', '#8E9296'
    chan = d.doi_(p('M22,-40 L26,-8 L62,-8 L66,-40Z', DM, 3.6) + p('M22,-12 L62,-12 C74,-8 78,0 74,3 L24,3Z', DM, 3.6) + d.ong('M112,-104 C140,-96 152,-74 152,-54', 19, DM) + e(152, -46, 15, 14, DM, 3.4) + n_('M147,-42 L147,-34 M157,-42 L157,-34', 2.8))
    D_ = 'M0,-318 C76,-318 136,-270 138,-186 C142,-150 146,-110 122,-74 C96,-36 48,-28 0,-28 C-48,-28 -96,-36 -122,-74 C-146,-110 -142,-150 -138,-186 C-136,-270 -76,-318 0,-318Z'
    MI = 'M-104,-128 C-60,-140 60,-140 104,-128 C108,-84 56,-52 0,-52 C-56,-52 -108,-84 -104,-128Z'
    rang_ = ''.join(p(f'M{x - 11},-142 L{x},-106 L{x + 11},-142Z', '#F2EBD8', 2.4) for x in range(-88, 89, 22)) + ''.join(p(f'M{x - 11},-44 L{x},-76 L{x + 11},-44Z', '#F2EBD8', 2.4) for x in range(-66, 67, 22))
    m = d.doi_(e(56, -196, 32, 33, '#F2C93A', 4) + e(56, -194, 13, 20, '#17191F', 0) + e(66, -208, 7, 8, '#FFFFFF', 0) + p('M14,-216 L92,-250 L98,-236 L22,-202Z', DM, 3.6) + e(13, -158, 6, 7, '#3A3D42', 0))
    nhan = n_('M-40,-286 Q0,-300 40,-286 M-54,-268 Q0,-284 54,-268 M-114,-150 Q-118,-120 -104,-98 M114,-150 Q118,-120 104,-98', 3.6, DM)
    return d.bong(110) + chan + p(D_, F, 3.8) + nhan + m + p(MI, '#3A1418', 3.8) + G.cat(ma('ct'), MI, rang_, 3.8)


def ma_bao():
    """1558: "năm con ma thú trông giống như con báo", kích ma khí xám trắng. Báo xám đen (màu tự chọn), khí xám."""
    F, DM, S = '#5C5A6A', '#3A3846', '#9C98AC'
    s = G.bo(thu_goc((F, DM, S), '#F0503A'), 'M-11,-232')
    dom = ''.join(e(x, y, 8, 6.5, '#2A2834', 0) for x, y in ((82, -148), (106, -154), (130, -150), (94, -122), (120, -126), (146, -122), (80, -96), (108, -98), (134, -94), (150, -72), (128, -66), (-48, -72), (50, -70), (-36, -50), (40, -48)))
    s = trong_dau(tren_minh(s, dom), d.doi_(''.join(e(x, y, 4.4, 3.6, '#2A2834', 0) for x, y in ((62, -196), (48, -212), (30, -219), (74, -178), (76, -158)))))
    khi = nhoe(ma('mb'), p('M-170,0 C-196,-110 -120,-270 0,-290 C120,-290 206,-190 190,-60 C186,-10 150,8 60,8 C-20,14 -130,14 -170,0Z', '#A9A8B2', 0), .5, 14)
    return khi + d.T(s)


def chuon_chuon():
    """1578: ma thú "hình dáng giống như một con chuồn chuồn màu đỏ đậm", to lớn, một tay cầm "một cái pháp bàn"."""
    F, DM, SA = '#A8242C', '#6A1218', '#E0705A'
    canh = canh_ve(20, -186, 1.34, -16, '#F6DCD6', '#B06058') + canh_ve(20, -160, 1.24, 14, '#F6DCD6', '#B06058')
    duoi = ''.join(e(x, y, r, 15, F if i % 2 else SA, 3.4) for i, (x, y, r) in reversed(list(enumerate(((0, -118, 19), (4, -98, 17), (10, -78, 16), (18, -59, 15), (28, -41, 14), (41, -25, 13), (56, -12, 12))))))
    chan = d.doi_(d.ong('M22,-150 C44,-138 50,-124 48,-108', 7, DM) + d.ong('M18,-138 C34,-122 36,-108 32,-94', 7, DM))
    tay = d.ong('M-26,-166 C-54,-146 -74,-126 -84,-104', 9, DM)
    nguc = p('M0,-206 C30,-206 42,-184 38,-160 C34,-136 18,-122 0,-122 C-18,-122 -34,-136 -38,-160 C-42,-184 -30,-206 0,-206Z', F, 3.8) + n_('M-24,-190 Q0,-178 24,-190 M-32,-164 Q0,-150 32,-164', 3.2, DM)
    dau = d.doi_(p('M10,-262 C34,-282 74,-272 76,-240 C76,-216 46,-206 20,-214 C6,-226 4,-250 10,-262Z', '#F0A83A', 3.8) + e(48, -248, 7, 10, '#FFF0C0', 0) + n_('M10,-268 C14,-284 22,-294 32,-298', 4.4, DM)) + p('M-20,-232 C-14,-244 14,-244 20,-232 C26,-208 12,-196 0,-196 C-12,-196 -26,-208 -20,-232Z', SA, 3.6) + n_('M-9,-208 Q0,-202 9,-208', 3.6)
    ban = d.phap_ban(-92, -92, 26) + ''.join(d.ong(q, 6, DM) for q in ('M-80,-108 L-74,-92', 'M-86,-114 L-92,-104'))
    return G.dat(0, -10, 1.06, canh + duoi + chan + nguc + tay + ban + dau)


def lon_rung():
    """1580: ma thú "ngoại hình cực giống lợn rừng nhưng song nhĩ rất dài", vẻ khù khờ. Lông nâu đen, gai lưng tự chọn theo lợn rừng."""
    T_ = ('#5E4C44', '#3C2F2A', '#A08A7A')
    tai = d.doi_(p('M44,-56 C84,-92 126,-84 142,-42 C152,-4 144,38 126,58 C112,40 106,4 90,-14 C78,-26 60,-32 48,-34Z', T_[0]) + p('M72,-52 C100,-66 122,-54 130,-26 C136,2 132,22 124,36 C116,14 108,-10 94,-28Z', '#B98A7A', 0))
    gai = p('M44,-150 L52,-190 L66,-164 L78,-198 L90,-170 L104,-200 L114,-172 L130,-196 L136,-166 L150,-184 L152,-150Z', '#2E2420', 3.4)
    s = thu(T_, tai + dau_heo(T_[0], '#A88474', '#E0A83A', nanh_dai=1.15), 'lr38', sau_than=gai, guoc='#2A2220', bo_nguc=True, y_dau=-164)
    return s


def luu_ly():
    """1580: "Một con tiểu th cổ quái, thân thể trong suốt phảng phất như do ngũ sắc lưu ly hợp thành". Thú nhỏ khung 01, mảng năm màu trong thân; nhỏ hơn các con khác."""
    s = G.to(G.bo(thu_goc(('#D6F0F2', '#A9D2DC', '#F6FFFF'), '#5A6AE0'), 'M-11,-232', 'cy="-128"', 'cy="-124"'), {})
    MAU = ('#F2A0B0', '#F8DC8A', '#9AE0B0', '#8AC4F4', '#C4A8F0')
    o = lambda ds: ''.join(p(q, MAU[i % 5], 2.2).replace('/>', ' fill-opacity=".72"/>').replace('#2A2E33', '#FFFFFF') for i, q in enumerate(ds))
    than = o(('M-80,-140 L-20,-130 L-40,-60 L-90,-50Z', 'M-20,-130 L50,-140 L30,-70 L-40,-60Z', 'M50,-190 L110,-200 L96,-120 L40,-120Z', 'M110,-200 L190,-190 L160,-120 L96,-120Z', 'M96,-120 L160,-120 L190,-60 L110,-60Z', 'M40,-120 L96,-120 L110,-60 L30,-70Z', 'M-90,-50 L-40,-60 L-40,10 L-90,10Z', 'M-10,-70 L70,-70 L70,10 L10,10Z', 'M90,-60 L190,-60 L180,10 L90,10Z', 'M100,-200 L170,-290 L190,-190Z'))
    s = tren_minh(s, than)
    mat_ = G.duong(s, 'M0,-232 C46')
    s = G.sau(s, 'M0,-232 C46', G.cat(ma('ll'), mat_, o(('M-110,-240 L-30,-240 L-46,-190 L-110,-170Z', 'M-30,-240 L36,-240 L0,-196 L-46,-190Z', 'M36,-240 L110,-240 L110,-172 L48,-190 L0,-196Z', 'M-110,-170 L-62,-180 L-54,-110 L-90,-90Z', 'M110,-172 L62,-184 L54,-110 L90,-90Z')), VD))
    s += ''.join(d.sao4(x, y, r, '#FFFFFF') for x, y, r in ((-62, -196, 9), (96, -150, 10), (36, -40, 7)))
    return nhoe(ma('ll'), e(8, -110, 160, 120, '#E8F6FF', 0), .8, 16) + G.dat(0, 0, .84, d.T(s))


def vit_sung():
    """1582: ma thú "trông giống như con vịt nhưng trên đầu có một cái sừng", tay có màng. Lông trắng xám, mỏ cam tự chọn."""
    F, DM, S, MO = '#E9ECEE', '#9AA6B0', '#FFFFFF', '#F09A3A'
    chan = d.doi_(d.ong('M26,-40 L28,-10', 10, MO) + p('M28,-16 C46,-14 64,-4 66,4 L50,1 L40,6 L30,1 L16,5 C14,-4 20,-14 28,-16Z', MO, 3.4))
    duoi = p('M70,-80 C100,-86 124,-104 136,-128 C140,-100 132,-66 92,-46Z', DM, 3.6)
    than = 'M0,-176 C52,-176 100,-130 100,-86 C100,-44 52,-26 0,-26 C-52,-26 -100,-44 -100,-86 C-100,-130 -52,-176 0,-176Z'
    canh = d.doi_(p('M78,-140 C116,-132 132,-96 122,-54 C112,-58 108,-50 100,-46 C96,-52 88,-50 82,-46 C66,-74 62,-112 78,-140Z', DM, 3.6) + n_('M88,-120 C98,-100 102,-80 100,-60', 3, '#6E7A86'))
    dau = p('M0,-292 C44,-292 70,-262 70,-226 C70,-188 40,-164 0,-164 C-40,-164 -70,-188 -70,-226 C-70,-262 -44,-292 0,-292Z', F, 3.8)
    dau += p('M-52,-210 C-40,-226 -18,-228 0,-228 C18,-228 40,-226 52,-210 C60,-196 44,-186 24,-186 C8,-180 -8,-180 -24,-186 C-44,-186 -60,-196 -52,-210Z', MO, 3.6) + n_('M-46,-202 Q0,-190 46,-202', 3.4, '#A85E16') + d.doi_(e(9, -217, 3, 2.4, '#7A420E', 0) + e(34, -246, 10, 12, '#E0422E', 3.4) + e(34, -245, 4.6, 7, '#17191F', 0) + e(31, -250, 2.8, 3.2, '#FFFFFF', 0) + n_('M16,-262 L48,-268', 5))
    sung = p('M-14,-282 C-13,-314 -4,-338 6,-352 C12,-330 16,-306 14,-282 C10,-274 -10,-274 -14,-282Z', '#8A7E6A', 3.6) + n_('M-12,-298 L14,-304 M-8,-318 L12,-324', 3, '#4E4638')
    return d.bong(90) + duoi + chan + p(than, F, 3.8) + p('M0,-160 C32,-160 60,-126 60,-88 C60,-52 32,-34 0,-34 C-32,-34 -60,-52 -60,-88 C-60,-126 -32,-160 0,-160Z', S, 0) + canh + dau + sung


DS = [('kim sắc cự sư', kim_su), ('kim sí cự nhân', kim_si), ('phi mã khôi lỗi', phi_ma_kl), ('Thiếu chủ (ma thú)', thieu_chu), ('Cự thủ (ma thú)', cu_thu), ('ma thú dạng báo', ma_bao), ('ma thú chuồn chuồn', chuon_chuon),
      ('ma thú lợn rừng', lon_rung), ('lưu ly tiểu thú', luu_ly), ('ma thú vịt một sừng', vit_sung)]
