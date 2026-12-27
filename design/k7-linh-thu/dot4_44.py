"""Lô 4-44: cá, bạch tuộc, cây và hoa thành yêu."""
import hoa_van_co as HV

from thu6 import *


def bich_lan():
    """388: quái ngư "vảy cá) màu xám", "đầu dài giống rắn", bụng "một đôi lợi trảo thật lớn" (bỏ lỗ máu trên lưng: lúc đó đã chết). Mắt vàng tự chọn."""
    F, B, DM = '#8E979E', '#DDE2E2', '#5E686F'
    T_ = 'M-204,-196 C-196,-222 -160,-234 -126,-222 C-92,-212 -62,-214 -24,-220 C50,-232 112,-212 164,-172 C120,-120 58,-92 -8,-92 C-62,-94 -92,-126 -112,-158 C-138,-166 -170,-164 -192,-174 C-202,-180 -206,-188 -204,-196Z'
    duoi = p('M148,-174 C166,-208 184,-236 208,-256 C210,-222 202,-196 190,-172 C200,-154 206,-136 204,-114 C182,-126 162,-146 148,-174Z', DM)
    lung = p('M-30,-216 C-10,-256 30,-276 78,-272 C70,-250 78,-228 100,-206Z', DM) + n_('M-4,-226 C10,-246 28,-256 46,-260 M34,-226 C44,-240 54,-248 66,-252', 3, F)
    vay = ''.join(f'M{x - 11},{y} Q{x},{y + 12} {x + 11},{y} ' for i, y in enumerate(range(-206, -110, 14)) for x in range(-90 + (11 if i % 2 else 0), 150, 22))
    trao = lambda x, k: G.dat(x, -104, k, thuon((0, 0), [(4, 26, -14, 42, -26, 54)], 34, F, 3.4, .6) + ''.join(p(f'M{-34 + q * 13},{48 + abs(q) * 2} C{-44 + q * 16},{66} {-46 + q * 18},{82} {-58 + q * 20},{94} C{-36 + q * 18},{90} {-22 + q * 14},{72} {-20 + q * 13},{52}Z', '#EDE6D2', 3) for q in (-1, 0, 1)) + e(-26, 50, 20, 13, F, 3.4))
    s = trao(38, .86) + duoi + lung + p(T_, F) + G.cat('bl4', T_, n_(vay, 2.4, DM) + G.p('M-206,-178 C-160,-160 -120,-168 -96,-142 C-60,-108 60,-104 176,-160 L176,-70 L-206,-70Z', B, 0), 3.6)
    s += n_('M-200,-188 C-180,-180 -158,-180 -140,-188', 3.6) + e(-150, -206, 10, 11, '#F2C23A', 3.2) + e(-151, -205, 3.4, 8, '#17191F', 0) + n_('M-168,-214 L-138,-222', 5) + e(-194, -200, 2.6, 2.2, '#3A424A', 0) + trao(-26, 1)
    return G.dat(0, -6, .98, s)


def ma_nao():
    """502: truyện chỉ cho thấy cặp sừng dài hơn thước, "trong suốt, mũi nhọn hình xoắn ốc", phát lam quang. Thân dê núi xám lam tự chọn; vẽ hai sừng."""
    F, DM, S = '#8C97A8', '#5E6878', '#E6EBF2'
    sung = ''.join(G.dat(x, -40, 1, G.cat(ma('mn'), 'M-13,2 C-12,-40 -6,-80 0,-112 C6,-80 12,-40 13,2Z', p('M-13,2 C-12,-40 -6,-80 0,-112 C6,-80 12,-40 13,2Z', '#BFE6FA', 0) + n_('M-16,-2 L16,-20 M-16,-22 L14,-40 M-14,-44 L12,-60 M-10,-64 L10,-78 M-8,-82 L8,-94', 4, '#5FB2E6') + n_('M-5,-6 C-4,-40 -2,-64 0,-90', 3, '#FFFFFF'), 3.4), g) for x, g in ((-24, -14), (24, 14)))
    dau = G.bo(dau_de(F, S, '#3E8AD8', nanh=False), 'M14,-54 C22', 'M34,-86')
    return thu((F, DM, S), dau + G.dat(0, -10, 1, sung), 'mn4', y_dau=-176, guoc='#3A3E48')


def thon_hai():
    """503: cá cỡ ngón tay, không vảy, "gai xương nhỏ màu bạc" khắp mình; sống thành đàn. Vẽ ba con so le."""
    def con(x, y, k):
        T_ = 'M-84,0 C-66,-34 -24,-46 20,-34 C46,-26 62,-12 74,-4 C62,10 44,24 18,32 C-26,42 -66,32 -84,0Z'
        gai = ''.join(p(f'M{x0 - 6},{y0} L{x0 + dx},{y0 + dy} L{x0 + 6},{y0 + s_}Z', '#E4EAF0', 2.4) for x0, y0, dx, dy, s_ in ((-46, -30, 4, -24, -3), (-22, -36, 6, -26, 0), (4, -35, 8, -26, 2), (30, -28, 12, -22, 4), (-44, 28, 4, 20, 3), (-18, 35, 6, 22, 0), (10, 32, 8, 22, -2), (36, 22, 12, 18, -4)))
        nho = ''.join(p(f'M{a - 5},{b + 4} L{a + 9},{b - 5} L{a + 4},{b + 7}Z', '#F6F9FC', 2) for a, b in ((-30, -14), (-6, -18), (18, -12), (-16, 6), (8, 6), (32, 4)))
        duoi = p('M66,-4 C82,-22 96,-32 112,-36 C106,-18 106,8 112,28 C96,24 80,14 66,-4Z', '#8FA6B8', 3.2)
        return G.dat(x, y, k, gai + duoi + p(T_, '#A9BECD') + G.cat(ma('th'), T_, G.p('M-90,8 C-50,20 20,22 80,4 L80,50 L-90,50Z', '#E8F0F4', 0), 3.4) + nho + e(-56, -6, 9, 10, '#F4F1E6', 3) + e(-57, -5, 4.4, 6, '#17191F', 0) + n_('M-78,8 Q-70,14 -60,12', 3), -6)
    return con(66, -300, .92) + con(-66, -200, 1.06) + con(52, -92, 1.2)


def o_long():
    """509: chỉ có tên và cấp sáu bảy. "Ô Long" vẽ giao đen theo dáng giao chung (tự chọn), viền sáng cho các khoanh tách nhau."""
    return G.dat(0, 0, .95, sang_vien(d.giao_('#4A4F5C', MUC='#3A3E4A', MUC2='#2C303A', MUC3='#20232B', BUNG='#8A90A0', VAN='#5E6474', LUC='#E8B83A'), '#7A8194'))


def ngoa_ho_sa():
    """522: chỉ có tên, yêu thú cấp sáu. Tên là "ngọa hổ sa": cá mập vằn hổ, mắt vàng (tự chọn)."""
    van = ''.join(p(f'M{x - 8},-240 C{x - 2},-210 {x + 8},-190 {x + 2},-{150 - k} C{x + 16},-184 {x + 14},-214 {x + 12},-240Z', '#4A3A2C', 0) for x, k in ((-84, 0), (-10, 4), (24, 6), (56, 10), (88, 4), (118, -8)))
    return G.dat(-10, -30, .96, ca_map('#C99A5A', '#F6EBD2', '#8A5E34', '#F2D23A', van))


def co_thu_thit():
    """799: "phảng phất trông như một đống thịt đen thui", nhiều lỗ lớn nhỏ, giữa có đầu to hơi ngẩng, chỉ "một con mắt màu đen"; hắc bạch nhị khí quanh mình. Cổ thú: hoa văn cổ hai bên chân khối thịt."""
    F, DM, S = '#454048', '#2A262E', '#6A636E'
    T_ = 'M-176,-8 C-206,-44 -184,-96 -148,-108 C-146,-150 -106,-170 -76,-160 C-70,-226 -36,-252 0,-252 C36,-252 70,-226 76,-160 C108,-168 146,-150 148,-108 C186,-94 206,-44 176,-8 C120,10 -120,10 -176,-8Z'
    lo = ''.join(e(x, y, r, r * .8, '#17141A', 0) + n_(f'M{x - r},{y - 1} A{r},{r * .8:.1f} 0 0 1 {x + r},{y - 1}', 3, S) for x, y, r in ((-128, -86, 14), (-150, -44, 10), (-98, -122, 9), (-92, -56, 12), (128, -82, 13), (150, -42, 11), (98, -124, 10), (94, -50, 13), (-46, -34, 9), (44, -30, 8), (0, -56, 7)))
    mat_ = e(0, -186, 36, 32, '#E8E2DA', 4) + e(0, -186, 21, 23, '#0E0C10', 0) + e(-8, -195, 6, 7, '#FFFFFF', 0) + n_('M-46,-206 Q0,-236 46,-206', 6, '#17141A')
    mom = n_('M-26,-130 Q0,-118 26,-130', 4.4, '#17141A') + n_('M-66,-150 C-60,-116 -30,-98 0,-98 C30,-98 60,-116 66,-150', 3.6, DM)
    hv = HV.doi(G.dat(118, -18, .5, HV.moc_s(), 64))
    trang = nhoe(ma('hb'), G.p('M-196,-20 C-226,-130 -150,-270 -30,-300 C-90,-240 -150,-170 -150,-20Z', '#FFFFFF', 0), .9, 9)
    den = nhoe(ma('hb'), G.p('M196,-20 C226,-130 150,-270 30,-300 C90,-240 150,-170 150,-20Z', '#1E1A22', 0), .62, 9)
    return bong_dat(150) + trang + den + p(T_, F) + G.cat(ma('ct'), T_, G.p('M-190,20 C-120,-20 120,-20 190,20Z', DM, 0) + lo, 3.6) + mom + mat_ + hv


def yeu_thu_cay():
    """971: đại thụ "lồi ra hai con mắt xanh biếc thật to", quanh thân lục quang. Không vẽ miệng (truyện không tả)."""
    mt = ''.join(e(x, -128, 19, 20, '#3FD0B0', 3.6) + e(x + 1, -127, 7, 12, '#17302A', 0) + e(x - 6, -135, 5, 5, '#FFFFFF', 0) + n_(f'M{x - 20},-146 Q{x},-158 {x + 20},-146', 5, '#4A3420') for x in (-25, 25))
    c = cay('#8A6644', '#5E4228', '#4E8E4A', '#8CC86E', tan=TAN, mat=mt)
    return G.dat(0, 0, .93, d.quang(c, '#5CD87A') + c)


def moc_khoi():
    """980: "bộ dáng có chút giống con người", đủ đầu và tay chân, mặt và thân đều phủ vỏ cây như cây biết đi; mắt lục, thân to lớn."""
    V, DM, S = '#8A6A48', '#5A4028', '#B08C62'
    D_ = 'M-62,-196 C-78,-236 -70,-288 -40,-306 C-20,-318 20,-318 40,-306 C70,-288 78,-236 62,-196 C40,-174 -40,-174 -62,-196Z'
    dau = p(D_, V, 3.8) + G.cat(ma('mk'), D_, n_('M-44,-312 C-38,-288 -50,-276 -44,-262 M-14,-316 C-10,-296 -18,-284 -12,-272 M20,-316 C16,-298 26,-286 20,-270 M50,-306 C42,-286 54,-272 46,-258 M-56,-222 C-46,-212 -50,-200 -40,-190 M54,-222 C46,-210 50,-200 40,-188 M0,-240 C-4,-228 4,-222 0,-212', 3.6, DM), 3.8)
    dau += ''.join(p(f'M{k * 12},-240 C{k * 18},-256 {k * 40},-260 {k * 50},-250 C{k * 44},-234 {k * 24},-228 {k * 12},-240Z', '#6CF07A', 3.2) + e(k * 30, -245, 5, 6, '#17301A', 0) for k in (-1, 1)) + n_('M-22,-204 L-8,-200 L4,-205 L22,-201', 4.4, '#2A1C10')
    vo_ = n_('M-34,-158 C-28,-136 -38,-122 -32,-100 M-8,-150 C-2,-130 -12,-112 -6,-92 M22,-158 C16,-138 28,-120 22,-98 M38,-140 C34,-124 42,-112 38,-96', 3.4, DM)
    s = d.nguoi(V, V, V, V, G.dat(0, 32, 1, dau), to_tay=1.35, ao=V, them=vo_)
    return G.dat(0, 0, 1.1, s)


def bach_lo():
    """1090, 1094: chỉ có tên và nội đan giải độc. Tên là "bạch lộ" (sương trắng): cá trắng, vây xanh nhạt (tự chọn)."""
    return G.dat(0, -24, .96, ca25('#F2F6F8', '#FFFFFF', '#A9CBD8', '#6CB4E8'))


def hoa_lang_thu():
    """1215: lang thú sống thành bầy trên thảo nguyên, tên "hỏa lang". Lông đỏ sẫm, chóp đuôi và yếm vàng lửa; truyện không tả lửa nên không vẽ lửa."""
    return soi('#A8341E', '#6E1E14', '#F2B45A', '#FFE07A')


def moc_la():
    """1314: cây của Mộc Tộc đặt ở mép Hắc Diệp Sâm Lâm để giám thị; truyện không tả hình. Cây thân thẳng, lá đen như rừng Hắc Diệp (suy đoán), không vẽ mặt."""
    tan = ((-70, -196, 44), (72, -190, 44), (-50, -252, 48), (52, -248, 48), (0, -300, 50), (0, -224, 54), (0, -348, 32))
    return cay('#7A6A5C', '#4E4238', '#3A4640', '#66786C', tan=tan, canh=[((0, -200), [(0, -230, 0, -260, 0, -290)], 40)])


def man_ngu():
    """1327: man ngư sống trong hồ nước lớn, ngang hóa thần kỳ, thủy hệ thần thông mạnh (DB). Cá khung 25 rêu nâu, nổi trong nước (màu tự chọn)."""
    return G.dat(0, 22, 1, ca25('#6E7A52', '#DDD8B0', '#46502F', '#F2B83A')) + nuoc(-46)


def nguoi_muc():
    """1338: nửa trên "hình dạng nam tử da ngăm đen, song chưởng cầm một kiện cốt xoa, khuôn mặt dữ tợn"; nửa dưới là mực cực lớn, xúc tu thô to."""
    DA, F, DM, S = '#8A6248', '#5A4A66', '#3C3048', '#A894B4'
    xoa = n_('M-128,-108 L128,-190', 15) + n_('M-128,-108 L128,-190', 8.5, '#EDE4CC') + G.dat(128, -190, 1, lien_khoi(['M-8,10 L-8,-14 L8,-14 L8,10Z', 'M-30,-16 L30,-16 L30,-4 L-30,-4Z', 'M-32,-6 C-36,-30 -32,-46 -26,-62 C-22,-46 -20,-30 -20,-6Z', 'M-6,-6 C-8,-40 -4,-60 0,-78 C4,-60 8,-40 6,-6Z', 'M32,-6 C36,-30 32,-46 26,-62 C22,-46 20,-30 20,-6Z'], '#EDE4CC', 3.2), 72)
    dau = dau_k6('Hùng Đại Lực', 0, -262, 62, da=DA, toc='#22202A', rau='#22202A')
    ban = lambda x, y: e(x, y, 13, 13, DA, 3.6) + n_(f'M{x - 7},{y - 5} L{x - 5},{y + 6} M{x + 1},{y - 7} L{x + 3},{y + 5}', 2.6)
    T1 = 'M-46,-214 C-66,-186 -58,-146 -48,-90 L48,-90 C58,-146 66,-186 46,-214Z'
    nguoi_ = p(T1, DA) + n_('M-28,-170 Q-14,-160 -2,-168 M28,-170 Q14,-160 2,-168 M0,-158 L0,-132', 3, '#5E3E2C')
    than = bach_tuoc(F, DM, S, None, giua=nguoi_, dau='M-62,-78 C-84,-96 -78,-122 -54,-128 C-30,-120 30,-120 54,-128 C78,-122 84,-96 62,-78 C40,-66 -40,-66 -62,-78Z')
    tay = d.ong('M-46,-196 C-84,-190 -94,-164 -66,-147', 21, DA) + d.ong('M46,-196 C84,-192 92,-178 56,-186', 21, DA)
    return than + tay + G.dat(0, -18, 1, xoa) + ban(-62, -147) + ban(54, -184) + dau


def ngu_yeu_tu_chi():
    """1341: dài nửa trượng, vảy vàng, bụng mọc tứ chi, đầu cá mang khuôn mặt nam tử Nhân tộc. Đầu lấy từ nhân vật đã vẽ, da ngả vàng, vây thay tóc hai bên."""
    F, B, DM = '#E2B23A', '#F8EBC0', '#A87A1E'
    s = ca25(F, B, DM, '#17191F')
    T = re.search(r'd="(M[^"]*C-128-56-166-96-166-148[^"]*)"', s)[1]
    s = G.bo(s, 'M20-78C24-46', 'M-146-110C-176', 'M8-134C42-140', 'M24-120C38-114')
    vay = ''.join(f'M{x - 11},{y} Q{x},{y + 12} {x + 11},{y} ' for i, y in enumerate(range(-230, -130, 14)) for x in range(-20 + (11 if i % 2 else 0), 150, 22))
    s = G.sau(s, f'<path d="{T}" fill="none"', G.cat(ma('nt'), T, n_(vay, 2.4, DM)))
    chan = lambda x, k, m: G.dat(x, -84, k, G.p('M-17,-6 C-18,20 -20,40 -20,62 L16,62 C16,40 18,20 19,-6Z', m, 0) + n_('M-17,-4 C-18,20 -20,40 -20,62 M16,62 C16,40 18,20 19,-4', 3.6) + p('M-22,60 C-34,64 -40,74 -36,80 L18,80 C22,72 20,64 16,60Z', m) + n_('M-24,79 L-22,71 M-10,79 L-9,71', 2.6))
    return bong_dat(120) + chan(-58, .92, DM) + chan(84, .92, DM) + s + chan(-104, 1, F) + chan(40, 1, F) + dau_k6('Bạch Giao', -84, -160, 72, da='#F0CE86', toc=DM, phu=[])


def hac_hoa():
    """1377: hắc cự linh hoa "đen sì" to như tòa núi, giữa tâm hoa có ghế bạc. Không vẽ người ngồi (chủ nhân hoa)."""
    s = hoa_den('#4A4654', '#3A3644', '#26232E', '#7A6A8A', '#7E788C')
    ghe = p('M-34,-160 C-40,-220 -34,-254 -22,-262 C-12,-250 -8,-252 0,-272 C8,-252 12,-250 22,-262 C34,-254 40,-220 34,-160Z', '#C2CAD6') + p('M-21,-176 C-24,-214 -18,-238 0,-240 C18,-238 24,-214 21,-176Z', '#EEF2F6', 2.6)
    ghe += p('M-36,-184 L36,-184 L46,-164 L-46,-164Z', '#F4F7FA') + p('M-46,-164 L46,-164 L42,-130 L-42,-130Z', '#AEB8C6') + d.doi_(p('M34,-206 C46,-212 58,-206 56,-194 L52,-132 L38,-132 L38,-190Z', '#DCE2EA', 3.2))
    return G.truoc(s, '<path d="M12,-78 C-6', G.dat(0, 36, 1, ghe))


def chuong_ngu():
    """1392: bạch tuộc nâu, "Đầu của yêu vật này cực lớn và dài, lông rậm rạp màu lam", cặp mắt xanh biếc; xúc tu giơ cao."""
    D_ = 'M-62,-100 C-88,-130 -96,-190 -92,-250 C-88,-320 -50,-352 0,-352 C50,-352 88,-320 92,-250 C96,-190 88,-130 62,-100 C36,-84 -36,-84 -62,-100Z'
    # một mảng lông liền: mép ngoài tua vượt khỏi viền đầu, lọn dài rủ hai bên mặt, ngắn dần ở giữa trán
    nua = [(-6, -374), (-20, -352), (-42, -364), (-50, -340), (-76, -342), (-76, -318), (-102, -312), (-94, -290), (-116, -274), (-100, -258), (-120, -232), (-102, -222), (-118, -190), (-100, -186), (-104, -150), (-84, -176), (-80, -206), (-66, -196), (-58, -222), (-42, -208), (-32, -232), (-16, -216), (-4, -236)]
    P = nua + [(-x + (4 if i % 2 else -3), y + (5 if i % 3 else -4)) for i, (x, y) in enumerate(nua[::-1])]
    long_ = p('M' + ' L'.join(f'{x},{y}' for x, y in P) + 'Z', '#4A8CD0', 3.4)
    long_ += n_('M-84,-296 C-92,-272 -94,-250 -92,-226 M-60,-316 C-72,-286 -74,-262 -70,-236 M-30,-332 C-42,-300 -44,-276 -40,-250 M2,-338 C-4,-308 -4,-286 0,-262 M34,-332 C44,-300 44,-278 40,-250 M62,-314 C74,-286 74,-262 70,-236 M86,-294 C94,-270 96,-250 92,-224', 3.4, '#2A5C9A')
    return G.dat(0, 0, .97, bach_tuoc('#96643E', '#6A4226', '#A8DCF4', '#2FC8B4', dau=D_, tren=long_))


def minh_ha_ngu():
    """1413-1415: đàn cá "dài và nhỏ như những chiếc kim châm", lao đi thành tơ bạc. Năm con so le cùng hướng."""
    con = lambda x, y, k: G.dat(x, y, k, p('M-120,0 C-96,-9 -40,-12 20,-9 C60,-7 84,-4 100,0 C84,5 60,8 20,9 C-40,11 -96,7 -120,0Z', '#D6DEE8', 3) + p('M94,0 C108,-14 118,-18 128,-20 C122,-6 122,8 128,20 C116,16 106,10 94,0Z', '#9FB0C2', 2.8) + p('M10,-9 C22,-22 36,-26 48,-26 C44,-18 46,-12 52,-7Z', '#9FB0C2', 2.6) + n_('M-78,4 C-30,8 30,6 80,2', 2.4, '#FFFFFF') + e(-88, -2, 4.6, 4.6, '#17191F', 0) + e(-89.5, -3.4, 1.5, 1.5, '#FFFFFF', 0), 14)
    return con(56, -318, 1) + con(-56, -262, 1.14) + con(44, -196, 1.24) + con(-50, -132, 1.16) + con(58, -70, 1.04)


def quai_ngu_sung():
    """1492: "một con quái ngư một sừng cả người đen thui", mồm đầy răng nanh. Cá khung 25 xám đen, một sừng giữa trán, miệng há đầy răng."""
    s = ca25('#454A55', '#6E7482', '#2C3038', '#F2503A')
    s = G.bo(s, 'M-66-228C-50-282', 'M-24-240C-14-264')
    m = 'M-128,-118 C-112,-130 -48,-130 -32,-118 C-36,-84 -58,-68 -80,-68 C-102,-68 -124,-84 -128,-118Z'
    rang = ''.join(p(f'M{x - 8},-130 L{x},-103 L{x + 8},-130Z', '#F6F1E2', 2.2) for x in range(-116, -40, 15)) + ''.join(p(f'M{x - 7},-64 L{x},-88 L{x + 7},-64Z', '#F6F1E2', 2.2) for x in range(-104, -52, 15))
    sung = G.dat(-80, -226, 1, e(0, 0, 15, 7, '#C9C2B2', 3.2) + p('M-13,-1 C-12,-34 -4,-66 6,-92 C8,-62 14,-30 13,-1Z', '#E4DCCA') + n_('M-10,-20 Q0,-15 12,-20 M-7,-42 Q2,-38 11,-42', 2.6, '#9A9280'))
    return G.dat(0, -20, .96, sang_vien(s, '#7A8194') + G.cat(ma('qn'), m, p(m, '#4A1016', 0) + rang, 3.8) + sung)


DS = [('Bích lân ngư yêu', bich_lan), ('Mã Não thú', ma_nao), ('Thôn Hải Ngư', thon_hai), ('Ô Long', o_long), ('Ngọa Hổ Sa', ngoa_ho_sa), ('cổ thú vô danh ở hồ ốc đảo', co_thu_thit), ('yêu vật hóa đại thụ', yeu_thu_cay), ('Mộc Khôi', moc_khoi), ('Bạch Lộ Ngư Yêu', bach_lo),
      ('Hỏa Lang Thú', hoa_lang_thu), ('Mộc La Thụ', moc_la), ('man ngư cự thú', man_ngu), ('yêu vật nửa người nửa mực', nguoi_muc), ('ngư yêu bụng sinh tứ chi', ngu_yeu_tu_chi), ('hắc cự linh hoa', hac_hoa), ('chương ngư', chuong_ngu), ('Minh Hà quái ngư', minh_ha_ngu), ('quái ngư một sừng', quai_ngu_sung)]
