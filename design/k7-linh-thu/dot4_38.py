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
    def ban_tay(x, y, k, lat, rx, ry, day):
        # ba móng cong mọc từ ba đốt ngón trên mép nắm tay: gốc móng nằm dưới đốt ngón, mũi quặp cùng một phía
        mong = p('M-8,2 C-10,-14 -4,-28 14,-32 C7,-22 6,-10 8,2Z', '#3FD0B8', 2.8)
        ngon = ((-18, -17, -20), (0, -23, 0), (18, -17, 20))
        o = e(0, 0, rx / k, ry / k, T_, day / k)
        o += ''.join(G.dat(px, py - 5, 1, mong, g) for px, py, g in ngon)
        o += ''.join(e(px, py, 10.5, 10.5, T_, 3 / k) for px, py, _ in ngon)
        return G.dat(x, y, k, f'<g transform="scale({lat},1)">{o}</g>')
    tay_to = d.ong('M0,-168 C60,-200 124,-140 134,-168', 38, T_) + ban_tay(136, -184, 1, -1, 27, 25, 3.6)
    tay_nho = d.ong('M-46,-168 C-66,-148 -86,-146 -92,-164', 17, T_) + ban_tay(-93, -172, .5, 1, 12, 11, 3.4)
    gai = ''.join(p(f'M{x - 9},{y + 8} L{x},{y - 20} L{x + 9},{y + 8}Z', TD, 3.2) for x, y in ((-26, -62), (0, -70), (26, -62)))
    dau = gai + p('M0,-64 C38,-64 58,-46 64,-20 C84,-8 92,16 78,32 C58,52 28,58 0,58 C-28,58 -58,52 -78,32 C-92,16 -84,-8 -64,-20 C-58,-46 -38,-64 0,-64Z', T_)
    dau += d.doi_(e(42, -24, 15, 16, '#F2C23A', 3.6) + e(42, -24, 4.4, 12, '#17191F', 0) + n_('M22,-40 L58,-44', 5.5) + e(12, 6, 3.6, 4.4, '#23301A', 0)) + n_('M-72,24 Q-36,36 0,30 Q36,36 72,24', 4) + p('M-50,30 L-44,44 L-37,33Z M-24,33 L-18,46 L-12,32Z M12,32 L18,46 L24,33Z M37,33 L44,44 L50,30Z', '#FFFFFF', 2.2)
    tren = tay_to + tay_nho + p(than_, T_, 3.6) + G.cat(ma('tc'), than_, vay_ + bung, 3.6)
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
    """1578: ma thú "hình dáng giống như một con chuồn chuồn màu đỏ đậm", to lớn, một tay cầm "một cái pháp bàn". User 2026-12-29: theo dáng các côn trùng đã vẽ (kiến khung 19), thêm bốn cánh dài và đuôi đốt."""
    F, DM, SA = '#A8242C', '#6A1218', '#E0705A'
    s = G.to(G.doc('19'), {'#C65D33': F, '#7D321B': DM, '#F3CB97': '#F0A88A', '#F0A92B': '#F0A83A'})
    canh = canh_ve(16, -138, 1.3, -18, '#F6DCD6', '#B06058') + canh_ve(16, -118, 1.18, 14, '#F6DCD6', '#B06058')
    duoi = ''.join(e(x, y, r, 14, F if i % 2 else SA, 3.4) for i, (x, y, r) in reversed(list(enumerate(((12, -62, 18), (30, -46, 16), (50, -34, 15), (71, -26, 14), (92, -22, 12), (112, -22, 11))))))
    i = s.index('<ellipse cx="0" cy="-128"')
    s = bo_bong(s[:i] + canh + s[i:])
    ban = d.phap_ban(-80, -84, 26)
    return G.dat(0, -34, 1.02, duoi + d.T(s) + ban)


def lon_rung():
    """1580: ma thú "ngoại hình cực giống lợn rừng nhưng song nhĩ rất dài", vẻ khù khờ. Lông nâu đen, gai lưng tự chọn theo lợn rừng."""
    T_ = ('#5E4C44', '#3C2F2A', '#A08A7A')
    tai = d.doi_(p('M44,-56 C84,-92 126,-84 142,-42 C152,-4 144,38 126,58 C112,40 106,4 90,-14 C78,-26 60,-32 48,-34Z', T_[0]) + p('M72,-52 C100,-66 122,-54 130,-26 C136,2 132,22 124,36 C116,14 108,-10 94,-28Z', '#B98A7A', 0))
    gai = p('M44,-150 L52,-190 L66,-164 L78,-198 L90,-170 L104,-200 L114,-172 L130,-196 L136,-166 L150,-184 L152,-150Z', '#2E2420', 3.4)
    # user 2026-12-29: chỉ hai tai dài (bỏ tai heo sẵn của đầu)
    s = thu(T_, tai + G.bo(dau_heo(T_[0], '#A88474', '#E0A83A', nanh_dai=1.15), 'M40,-54', 'M58,-56'), 'lr38', sau_than=gai, guoc='#2A2220', bo_nguc=True, y_dau=-164)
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
    """1582: ma thú "trông giống như con vịt nhưng trên đầu có một cái sừng". User 2026-12-29: dùng mẫu chim có sẵn (khung 07), chỉ thay mỏ vịt và thêm sừng. Lông trắng xám, mỏ cam tự chọn."""
    MO = '#F09A3A'
    mo = p('M-30,16 C-22,4 -8,2 0,2 C8,2 22,4 30,16 C38,32 22,42 10,42 C4,38 -4,38 -10,42 C-22,42 -38,32 -30,16Z', MO, 3.6) + n_('M-24,26 Q0,36 24,26', 3.2, '#A85E16') + e(-8, 12, 2.4, 2, '#7A420E', 0) + e(8, 12, 2.4, 2, '#7A420E', 0)
    sung = p('M-13,-50 C-12,-80 -4,-102 6,-116 C12,-96 15,-74 13,-50 C8,-44 -8,-44 -13,-50Z', '#8A7E6A', 3.6) + n_('M-11,-66 L13,-72 M-7,-86 L11,-92', 3, '#4E4638')
    from chim4 import chim, dau_chim
    dau = dau_chim('07', '#E9ECEE', '#9AA6B0', '#E0422E', MO, them=G.dat(0, 9, 1, mo) + sung)
    return chim('07', '#E9ECEE', '#9AA6B0', '#FFFFFF', '#E0422E', mo=MO, dau=dau)


DS = [('kim sắc cự sư', kim_su), ('kim sí cự nhân', kim_si), ('phi mã khôi lỗi', phi_ma_kl), ('Thiếu chủ (ma thú)', thieu_chu), ('Cự thủ (ma thú)', cu_thu), ('ma thú dạng báo', ma_bao), ('ma thú chuồn chuồn', chuon_chuon),
      ('ma thú lợn rừng', lon_rung), ('lưu ly tiểu thú', luu_ly), ('ma thú vịt một sừng', vit_sung)]
