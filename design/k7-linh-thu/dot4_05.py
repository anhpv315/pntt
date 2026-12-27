"""Lô 4-05 linh thú đợt 4. Số trong docstring là seq chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-05.md."""
from bo4 import *


def cu_vuon_trang():
    """1339: "cự vượn lông trắng cao tới hai trượng ... tay cầm mộc côn, thạc bổng". Khung 04 lông trắng, vác bổng gỗ to."""
    return vuon('#EEF0F2', '#C9A898', '#E2CABC', '#E8A02E', '#FFFFFF', '#D3D8DE', G.dat(88, -50, 1, chuy(1.05), 24))


def tam_thu_mang():
    """1340: "Tam thủ thanh hoa cự mãng, ba cái đầu một to hai nhỏ, dữ tợn khác thường". Đầu giữa to, hai đầu bên nhỏ; hoa văn xanh trên thân (thanh hoa)."""
    F, B, NG = '#9CC4A8', '#EFF7EC', '#4E8A68'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#2E7A5E', mat='#E0492E', vien='#1F2A28')), '#2E7A5E', lambda x, y: e(x, y, 13, 9, '#3E9A78', 0) + e(x, y, 6, 4, F, 0) + n_(f'M{x + 13},{y} L{x + 25},{y}', 3, '#3E9A78'))
    hoa = e(0, -40, 8, 10, '#3E9A78', 0) + d.doi_(n_('M50,-44 C64,-34 72,-20 74,-4', 5, '#3E9A78'))
    dau = dau_tam_giac(F, NG, '#E0492E', '#1F2A28', 'ttm') + hoa
    nanh = p('M-19,53 L-14,68 L-8,56Z M8,56 L14,68 L19,53Z', '#FFFFFF', 2.4)
    b = lambda q, diem, k: co_dau(F, B, NG, diem, dau + nanh, k, '#1F2A28', f'ttm{q}')
    return nhieu_dau(s, [b(0, [(-14, -78, 25), (-52, -114, 24), (-92, -138, 21), (-114, -168, 18)], .5), b(1, [(30, -78, 25), (66, -114, 24), (106, -138, 21), (126, -168, 18)], .5), b(2, [(8, -80, 37), (18, -130, 36), (8, -184, 33), (4, -232, 29)], .92)])


def hao_mang():
    """1361: "một con thú nhỏ có cánh, toàn thân trắng tinh, cả người đầy gai nhọn dài mấy tấc, giống như là một con nhím biết bay". Nhím tròn trắng, gai tỏa hai lớp quanh lưng, đôi cánh lông trắng, bay."""
    import math
    gai = lambda r0, r1, n, a0, a1, m, w: ''.join((lambda c, s_: p(f'M{r0 * c - w * s_:.1f},{-120 + r0 * s_ + w * c:.1f} L{r1 * c:.1f},{-120 + r1 * s_:.1f} L{r0 * c + w * s_:.1f},{-120 + r0 * s_ - w * c:.1f}Z', m, 2.8))(math.cos(math.radians(a0 + (a1 - a0) * i / (n - 1))), math.sin(math.radians(a0 + (a1 - a0) * i / (n - 1)))) for i in range(n))
    cv = canh_vu(['#FFFFFF', '#F4F7FA', '#E8EDF3', '#DCE4EC'], '#C3CEDA')
    s = canh_o(cv, 56, -108, 1.0, goc=10) + canh_o(cv, -56, -108, 1.0, True, 10)
    s += gai(60, 142, 13, -168, -12, '#E3E9F0', 8) + gai(56, 118, 14, -196, 16, '#FFFFFF', 9)
    s += d.doi_(e(30, -34, 17, 11, '#DCE3EA'))
    s += p('M0,-196 C44,-196 78,-164 78,-116 C78,-66 44,-38 0,-38 C-44,-38 -78,-66 -78,-116 C-78,-164 -44,-196 0,-196Z', '#FBFCFE') + e(0, -78, 40, 32, '#F1F4F8', 0)
    s += d.doi_(e(30, -122, 11, 13, '#E0453A', 3.2) + e(30, -121, 5, 7, '#1A1C20', 0) + e(27, -126, 2.8, 3.4, '#FFFFFF', 0) + n_('M18,-142 L44,-138', 5) + p('M12,-190 L22,-222 L30,-186Z', '#FFFFFF', 2.8))
    s += p('M-17,-104 C-9,-114 9,-114 17,-104 C13,-90 -13,-90 -17,-104Z', '#E9EDF2', 2.8) + e(0, -106, 7, 5, '#3A3F48', 0) + n_('M0,-100 V-92 M-12,-90 Q-6,-84 0,-92 Q6,-84 12,-90', 2.8)
    return G.dat(0, -36, .92, s)


def tu_si_phi_xa():
    """1389: "tứ sí phi xà" (chỉ có tên). Rắn xanh xám, bốn cánh màng mọc hai bên cổ (đôi trên lớn, đôi dưới nhỏ), bay; màu tự chọn."""
    s = ran_mau('#5F7F9A', '#E6EDF2', '#3C5870', '#F2C83A', v='#466480')
    c = canh_thit('#C9B8DA', '#8E78A8')
    return bay(chen_sau_duoi(s, gan_canh(c, .72, (44, -112), (24, -112)) + gan_canh(c, 1.12, (38, -140), (14, -140))), 26, .92)


def kim_tieu_xa():
    """1391: Bạch Bích bắn ra "mười mấy kim sắc tiểu xà", chui xuống đất. Hai con nhỏ vàng kim đại diện, so le."""
    mot = lambda: ran_mau('#EDBE3A', '#FFF4C8', '#B8860F', '#2E8AD0', v='#C9961E')
    return G.dat(-58, -92, .62, mot()) + G.dat(46, 0, .72, mot())      # user 2026-12-27: bỏ con đang chui đất


def bach_anh():
    """1418: "một đạo bạch ảnh nhàn nhạt từ hư không", bị kiếm chém không thương tổn, "khẽ cười rồi bắt đầu biến ảo, từ một hóa hai"; DB: cười như nữ. Bóng nữ trắng mờ không chân, hai bóng phân thân nhạt phía sau; lơ lửng."""
    than = 'M0,-318 C46,-318 66,-286 62,-246 C60,-222 70,-200 82,-176 C96,-150 104,-116 92,-92 C86,-104 78,-112 70,-116 C80,-76 66,-36 28,-8 C30,-28 24,-38 14,-42 C10,-20 -8,-6 -30,0 C-20,-18 -22,-34 -30,-44 C-42,-30 -58,-26 -74,-30 C-58,-46 -58,-80 -66,-112 C-76,-106 -84,-98 -90,-86 C-104,-112 -96,-150 -82,-176 C-70,-200 -60,-222 -62,-246 C-66,-286 -46,-318 0,-318Z'
    xa = lambda x, k: G.dat(x, -30, k, nhoe(f'ba-{k}'.replace('.', ''), G.p(than, '#FFFFFF', 0), .55, 6))
    mat_ = p('M0,-300 C28,-300 42,-280 40,-254 C38,-232 20,-218 0,-218 C-20,-218 -38,-232 -40,-254 C-42,-280 -28,-300 0,-300Z', '#FFFFFF', 0)
    net = d.doi_(n_('M10,-256 Q19,-248 28,-257', 3.4, '#7E8CA6')) + n_('M-9,-236 Q0,-228 9,-236', 3, '#C98A98')
    toc = n_('M-40,-262 C-34,-290 -14,-300 0,-302 C14,-300 34,-290 40,-262 M-52,-240 C-56,-210 -66,-190 -72,-160 M52,-240 C56,-210 66,-190 72,-160 M-20,-206 C-28,-160 -28,-110 -20,-64 M20,-206 C28,-160 28,-110 20,-60', 2.8, '#C3CEE0')
    return G.dat(0, -10, 1, xa(-92, .8) + xa(92, .8) + nhoe('ba-n', G.p(than, '#FFFFFF', 0), .9, 9) + f'<path d="{than}" fill="#F7F9FD" stroke="#AEBBD0" stroke-width="3" stroke-linejoin="round"/>' + mat_ + toc + net)


def giao_su_tu():
    """1419: "quái thú đầu giao thân sư tử" kéo chiến xa, "trên người chúng cũng có chiến giáp, tứ chi to ngắn, lợi trảo". Thân thú khung 01 màu sư tử, bờm quanh cổ, đầu giao xanh đen, giáp sắt phủ lưng có đinh."""
    dau = dau_giao('#4E7A72', '#365850', '#F2C23A', 'gst')
    bom = ''.join(G.dat(0, -160, 1, p('M-20,-66 C-26,-92 -10,-108 0,-118 C10,-108 26,-92 20,-66Z', '#A8662E'), g) for g in range(-170, 190, 24))
    s0 = G.to(G.doc('01'), {'#F0B72F': '#D6A45A'})
    than = G.duong(s0, 'M-40,-128')
    giap = G.p('M8,-240 L64,-240 L92,-166 L170,-162 L170,-96 C140,-82 100,-84 70,-92 C40,-98 20,-110 8,-120Z', '#5C6472', 0) + n_('M8,-120 C20,-110 40,-98 70,-92 C100,-84 140,-82 170,-96', 6, '#C0A15C') + n_('M62,-180 C66,-150 66,-120 62,-94 M104,-190 C110,-150 110,-120 106,-88', 3.2, '#3A404C') + ''.join(e(x, y, 4, 4, '#C0A15C', 2) for x, y in ((40, -120), (82, -112), (126, -108), (84, -146), (128, -142)))
    return thu(('#D6A45A', '#A8783A', '#F0D6A2'), dau, 'gst', k_dau=.98, y_dau=-172, tren_than=G.cat('gst-giap', than, giap) + bom)


def hao_thu():
    """1457: thanh niên Hạo Thú Tộc "trên đầu lại có một cặp ngưu giác màu trắng, vẻ mặt xanh lét", quanh người khói đen (tu quỷ đạo). Dáng người, da xanh nhợt, sừng trâu trắng, áo đen."""
    toc = G.p('M-94,44 C-112,-24 -94,-110 0,-114 C94,-110 112,-24 94,44 C88,16 84,-6 72,-26 C44,-24 20,-44 6,-70 C-10,-44 -44,-26 -74,-22 C-84,-2 -90,18 -94,44Z', '#23252E', d.VD)
    sung = d.doi_(G.p('M34,-92 C56,-104 84,-104 98,-128 C106,-144 100,-160 90,-168 C122,-160 134,-124 116,-94 C102,-72 72,-64 50,-68Z', '#F6F2E6', d.VD) + G.n_('M66,-96 L74,-76 M90,-108 L104,-92', 4, '#C9BFA6'))
    m = d.mat_ng('#E0453A') + G.n_('M-18,56 L18,56', 5) + toc + sung
    khi = ''.join(e(x, y, r, r * .8, '#23232B', 0) for x, y, r in ((-76, -16, 60), (76, -16, 60), (-70, -96, 60), (72, -100, 62), (0, -60, 100), (0, -190, 90)))
    return nhoe('hat-k', khi, .45, 12) + d.nguoi('#A9CBB0', '#33363F', '#23252D', '#17181E', d.dau_nguoi('#A9CBB0', m), ao='#33363F', them=G.p('M-56,-86 Q0,-76 56,-86 L56,-72 Q0,-62 -56,-72Z', '#7A2A30', 3.2) + G.n_('M-20,-164 L0,-120 L20,-164', 3.4, '#9AA0AE'))


def tru_yeu():
    """1340: "dã trư cực lớn thân hình khoảng sáu, bảy trượng, một hàm răng nanh cực lớn phát ra ngân quang, giống như là được làm bằng bạc"; 1462: đại trư yêu. Heo rừng nâu đen, nanh bạc lớn, bờm gáy, móng guốc."""
    bom = p('M-34,-236 C-30,-256 -18,-258 -12,-250 C-8,-268 8,-268 12,-250 C18,-258 32,-254 34,-236Z', '#3A2A24')
    dau = G.dat(0, 164, 1, bom) + dau_heo('#7A5A48', '#C98E86', '#E0453A', '#E6ECF2', 1.28)
    return thu(('#7A5A48', '#553C30', '#A88470'), dau, 'try', k_dau=1.06, y_dau=-166, guoc='#2E2622', bo_nguc=True)


def anh_vu_trang():
    """1474: "linh điểu toàn thân trắng như tuyết ... lớn cỡ nắm tay, giống như anh vũ, nhưng hai mắt lại màu hồng, giống như là hai ngọn lửa". Khung 07, mỏ vẹt quặp to, mào dựng, mắt hồng lửa."""
    s = G.to(G.doc('07'), {'#A9BBCD': '#FBFCFE', '#6F849B': '#D6DEE8', '#EDF2F7': '#FFFFFF', '#E0A63A': '#F2607A'})
    s = G.bo(s, 'M-13,-186 C-6', 'M-10,-180 C-4', 'M15,-211')
    mo = p('M-19,-186 C-16,-204 16,-204 19,-186 C20,-166 8,-154 0,-140 C-8,-154 -20,-166 -19,-186Z', '#5A606C') + n_('M-15,-174 Q0,-166 15,-174', 2.6) + d.doi_(e(7, -188, 2.4, 2.8, '#1E2128', 0))
    return d.T(s + mo)


def song_viem_giao():
    """1476: Song Đầu Viêm Giao, giao thú hai đầu thuộc hỏa (chỉ nhắc tên). Hai đầu giao đỏ cam, thân đỏ lửa, một ngọn lửa mờ phía sau."""
    s = d.thoi(K.ran(K.M('#D8512A', '#FFE0A8', '#A83218', v='#A83219', mat='#FFE04A', vien='#17191F')), '#A83219', VAY_CUNG('#A83218'))
    m = ('#D8512A', '#F08A2E', '#FFE04A')
    g = lambda q: co_giao(f'svg{q + 1}', *m, [(10 + q * 14, -78, 33), (10 + q * 40, -124, 32), (8 + q * 70, -172, 28), (6 + q * 84, -214, 24)], .82, '#FFE0A8', '#7A2416')
    return G.dat(0, 0, .94, aura_ngon('svg-l', 4, -10, 1.5, .98) + nhieu_dau(s, [g(-1), g(1)]))


def than_lan_cuoi():
    """1480: đội xà nhân Hỏa Dương Tộc "cưỡi thằn lằn" (không tả). Khung 14 cam đất, yên da nẹp đồng ôm lưng (tự chọn, trung tính)."""
    s = G.to(G.doc('14'), {'#3F5732': '#A8502A', '#66864A': '#D8803E', '#DCE3B0': '#FBE6BC', '#F0B83A': '#F2E04A'})
    yen = p('M4,-92 C8,-112 22,-114 30,-104 C44,-100 58,-102 66,-116 C78,-112 78,-98 74,-88 C54,-78 24,-80 4,-92Z', '#6E4326', 3.6) + n_('M10,-94 C28,-84 54,-84 72,-92', 2.6, '#C0A15C') + p('M24,-84 L50,-84 L46,-48 L28,-48Z', '#8A5630', 3.2) + e(37, -56, 5, 5, '#C0A15C', 2.4)
    return G.dat(4, 0, 1.12, d.T(G.truoc(s, '<path d="M-48,-78', yen)))


def kim_giao():
    """1496: "giao long hai cánh", dài hơn mười trượng, "trên lưng có một đôi cánh màu ngũ sắc", "đôi cánh diễm lệ dị thường và toàn thân kim quang chói mắt"; Vũ giao. Giao chung vàng kim, cánh lông vũ năm màu, quầng vàng, bay."""
    s = d.giao_('#B8860F', MUC='#F0C24A', MUC2='#D09A1E', MUC3='#9A6E10', BUNG='#FFF6D0', VAN='#D8B050', LUC='#E0452E')
    s = giao_canh(s, canh_vu(['#E0483E', '#F2A53A', '#58B86A', '#3E8FD0', '#8A5CC0']), 1.3, (44, -128), (16, -128))
    s = bo_bong(s).replace('#666D7E', '#D09A1E').replace('#A6ABBE', '#FFF0B8')
    return G.dat(-4, -24, .86, d.quang(s, '#FFD84A', ((28, .25), (12, .4))).replace('width="600"', 'width="700"').replace('height="482"', 'height="600"') + s)


def khoi_loi_ma_giao():
    """1508: khôi lỗi hình thú "thân ngựa đầu giao, sau lưng có hai cánh, toàn thân thanh quang lập lòe". Khôi lỗi đồng ngả xanh: đường ghép, đinh, mắt và chấm neon, móng guốc, cánh tấm kim loại."""
    b = d.XANH_DONG
    dau = dau_giao(b['sang'], b['vua'], d.NEON, 'klm', b['vien'])
    dau = re.sub(r'(<path[^>]*)#A6ABBE', r'\1' + b['dam'], dau)
    kh = n_('M20,-132 C34,-116 38,-100 36,-84 M88,-150 C96,-130 96,-112 90,-96 M-34,-60 L24,-60 M110,-60 L150,-66', 3, b['sam'])
    canh = canh_vu([b['vien'], b['sang'], b['vua'], b['dam']], b['sam'])
    s = thu((b['sang'], b['dam'], b['vua']), dau, 'klm', k_dau=.98, y_dau=-174, guoc=b['sam'], bo_nguc=True, sau_than=canh_o(canh, -74, -138, .86, True, 4),
            tren_than=kh + d.cham_neon(28, -108, 4) + d.cham_neon(120, -120, 4) + d.cham_neon(-34, -40, 3.4) + d.cham_neon(44, -40, 3.4) + canh_o(canh, 74, -138, .86, goc=4))
    return G.dat(24, 0, 1, d.quang(s, '#8FF0D8', ((30, .16), (14, .3))).replace('width="600"', 'width="700"') + s)


DS = [('cự vượn lông trắng', cu_vuon_trang), ('Tam thủ thanh hoa cự mãng', tam_thu_mang), ('Hào mang thú', hao_mang), ('tứ sí phi xà', tu_si_phi_xa), ('kim sắc tiểu xà', kim_tieu_xa),
      ('bạch ảnh', bach_anh), ('quái thú đầu giao thân sư tử', giao_su_tu), ('Hạo thú', hao_thu), ('đại trư yêu', tru_yeu), ('linh điểu trắng mắt hồng', anh_vu_trang),
      ('Song Đầu Viêm Giao', song_viem_giao), ('thằn lằn cưỡi', than_lan_cuoi), ('Kim Giao', kim_giao), ('khôi lỗi thân ngựa đầu giao', khoi_loi_ma_giao)]
