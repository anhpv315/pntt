"""Lô 4-35: ô giáp thi, cự nhân, khôi lỗi ở Man Hoang, quỷ Lũng gia, cổ thú dị tộc (1174-1332)."""
from dot4 import MA_RONG, dau_rong, thuon, thuon_d
from thu7 import *


def o_giap_thi():
    """1175: "luyện thi ô giáp cao lớn", con cầm trường thương xanh biếc, con khiêng lang nha bổng xám bạc thật lớn, con cầm hai cây giáo ngắn phát hoàng quang; "một đám răng nanh, hai mắt lục quang". Ba con so le, có vết khâu."""
    DA = '#8D9A8A'
    def con(x, y, k, cam, sau=''):
        dau = dau_quy(DA, '#4CF08A', toc=toc_xoa('#24262E'), khau='#4E5A4C', khau_o=(56, 48))
        return G.dat(x, y, k, d.nguoi(DA, '#2C3038', '#2C3038', '#1B1D23', dau, '#434853', '#1B1D23', cam=cam, cam_truoc=True, sau=sau))
    giao = d.gay(84, 16, 84, -140, 6, '#8A6A2E') + p('M76,-138 L84,-178 L92,-138Z', '#F2CE4A', 3)
    return con(8, -120, .7, d.giao_dai('#2E8A62', '#6FE0B0')) + con(-112, -20, .7, giao, G.lat(giao)) + con(98, 0, .74, chuy_gai(sat='#9AA0AA'))


def ban_yeu():
    """1231: chỉ nhắc tên, nửa người nửa yêu sống ở vùng giáp ranh Man Hoang. Tự chọn: mình người, tai, đuôi, vuốt sói, tay chân có lông."""
    DA, LO, DM = '#E2BE96', '#8A7258', '#5E4A36'
    tai = d.doi_(p('M36,-86 C44,-128 66,-152 88,-160 C100,-128 98,-88 84,-54Z', LO, VD) + p('M54,-86 C60,-112 72,-128 82,-134 C88,-112 86,-90 78,-70Z', '#D8A890', 0))
    a, b = toc_xoa(DM)
    m = d.mat_ng('#E0A62A') + G.n_('M-6,34 Q0,39 6,34 M-20,56 Q0,66 20,56', 4.4) + p('M-15,59 L-10,72 L-5,62Z M5,62 L10,72 L15,59Z', '#FFFFFF', 2.4)
    ao = p('M-52,-92 Q0,-80 52,-92 L62,-44 L46,-52 L34,-36 L18,-48 L2,-34 L-14,-48 L-30,-36 L-44,-52 L-62,-44Z', '#6E4A2C', 3.6) + n_('M-26,-160 L30,-96', 12) + n_('M-26,-160 L30,-96', 6, '#6E4A2C')
    duoi = thuon((-20, -56), [(-70, -20, -130, -24, -150, -66), (-164, -100, -150, -126, -160, -148)], 40, LO, 3.6, .2)
    return d.nguoi(LO, LO, LO, DM, d.dau_nguoi(DA, m + b + tai, tai=False, sau=a), ao=DA, vuot='#2E2620', them=ao, sau=duoi, to_tay=1.1)


def thach_cu_nhan():
    """1241: khôi lỗi cự nhân cao sáu bảy trượng ghép từ nhiều loại đất đá, trên mặt ngoài "song mục trắng nhạt" không có thứ gì khác. Đồng sỉn ngả màu đá, khớp neon theo mẫu khôi lỗi."""
    b = dict(sam='#4A443A', dam='#75695A', vua='#8E8272', sang='#ABA08C', vien='#C4AE7C')
    D_ = 'M-84,-34 L-66,-84 L-22,-104 L34,-100 L78,-72 L96,-20 L86,42 L48,86 L-8,98 L-58,80 L-92,34Z'
    m = p(D_, b['sang'], VD) + G.cat(ma('tc'), D_, p('M20,-120 L110,-120 L110,10 L52,-14Z', '#8F8A84', 3) + p('M-110,20 L-40,40 L-30,110 L-110,110Z', b['vua'], 3), VD) + n_('M-48,-74 L-30,-52 L-40,-34 M30,60 L18,76', 3.6, b['sam'])
    m += d.doi_(e(35, 12, 17, 12, '#F2F7F4', 5) + e(35, 12, 8, 6, '#FFFFFF', 0))
    than_ = 'M-44,-164 C-58,-134 -54,-94 -52,-62 C-30,-54 30,-54 52,-62 C54,-94 58,-134 44,-164Z'
    da = G.cat(ma('tc'), than_, p('M-60,-170 L-10,-170 L-22,-128 L-60,-116Z', b['vua'], 3) + p('M14,-104 L60,-116 L60,-50 L6,-50Z', '#8F8A84', 3) + n_('M-22,-128 L14,-104 M-40,-90 L-20,-84 L-26,-66', 3, b['sam']), 3.6)
    s = d.nguoi(b['sang'], b['sang'], b['vua'], b['dam'], G.dat(0, -222, K_ * .92, m), to_tay=1.7, ao=b['sang'], them=da)
    return G.dat(0, 0, 1.06, d.khop_nguoi(s, b))


def song_dien():
    """1247: Song Diện Cự Nhân ở Man Hoang, chỉ nhắc tên (hai mặt), cùng loài cự nhân độc nhãn đã vẽ. Hai mặt dính liền trên một đầu, quấn da thú; tự chọn mỗi mặt đủ hai mắt."""
    da = '#B98E6E'
    mat_ = lambda tr, x: d.mat_ng(tr) + p('M-16,36 C-16,24 16,24 16,36 C16,44 -16,44 -16,36Z', '#A2785A', 4) + x
    k = K_ * .84
    khung = lambda f, v: ''.join(G.dat(x, -224, k, G.p(d.MAT_NGUOI, f, 0).replace('/>', f' stroke="#2A2E33" stroke-width="{v}"/>') if v else G.p(d.MAT_NGUOI, f, 0), g) for x, g in ((-42, -6), (42, 6)))
    dau = khung(da, VD * 2.2) + khung(da, 0) + p('M-24,-290 L24,-290 L24,-176 L-24,-176Z', da, 0) + p('M-34,-186 L34,-186 L26,-160 L-26,-160Z', da, 0)
    dau += G.dat(-46, -224, k, mat_('#C8442A', d.rang(52, 40, 26)), -6) + G.dat(46, -224, k, mat_('#3E8AC0', n_('M-22,62 Q0,50 22,62', 5.5)), 6)
    toc = p('M-104,-232 C-110,-292 -60,-316 -28,-312 L-14,-330 L0,-310 L16,-330 L30,-312 C62,-316 110,-292 104,-232 C92,-262 74,-278 52,-284 L38,-268 L22,-286 L0,-262 L-22,-286 L-38,-268 L-52,-284 C-74,-278 -92,-262 -104,-232Z', '#3A2C24', 3.6)
    da_thu = p('M-54,-86 Q0,-74 54,-86 L64,-44 L48,-50 L38,-34 L22,-46 L6,-30 L-10,-46 L-26,-34 L-40,-50 L-62,-42Z', '#6A5A4A', 3.6)
    return d.nguoi(da, da, da, da, G.dat(0, 12, 1, dau + toc), to_tay=1.42, them=da_thu + n_('M-26,-134 Q-13,-124 -2,-132 M26,-134 Q13,-124 2,-132', 3, '#8A6248'))


def thuy_truc_thu():
    """1268: cổ thú "hình thể tròn, vô phương nhìn thấy miệng mũi, trên lưng sinh ra hơn mười cái cái nhục tu cổ quái", đầu khổng lồ đầy "hắc sắc lân phiến", nhục tu xanh lục giả làm Thúy trúc; mắt bích lục như lồng đèn (1269). Hoa văn cổ ở chân."""
    F, DM, X, XD = '#3C414C', '#282C35', '#5DB04A', '#3C8A34'
    def tu(x, y, h, lech, day, f):
        dd = thuon_d((x, y), [(x + lech * .2, y - h * .4, x + lech * 1.1, y - h * .6, x + lech, y - h)], day, .42)
        dot = ''.join(n_(f'M{x - 40 + lech * q:.0f},{y - h * q:.0f} Q{x + lech * q:.0f},{y - h * q + 7:.0f} {x + 40 + lech * q:.0f},{y - h * q:.0f}', 3, '#2E6E2A') for q in (.2, .4, .6, .8))
        return p(dd, f, 3.4) + G.cat(ma('tt'), dd, dot, 3.4)
    sau_ = ''.join(tu(x, -170, h, l, 20, XD) for x, h, l in ((-88, 118, -34), (-52, 156, -20), (-14, 184, -8), (24, 176, 10), (62, 150, 22), (94, 112, 36)))
    TH = 'M-150,-30 C-172,-130 -104,-204 0,-204 C104,-204 172,-130 150,-30 C120,-2 -120,-2 -150,-30Z'
    vay_ = ''.join(n_(f'M{x - 13},{y} Q{x},{y + 14} {x + 13},{y}', 2.8, '#5E6574') for i, y in enumerate(range(-190, -10, 20)) for x in range(-156 + (13 if i % 2 else 0), 170, 26))
    than_ = p(TH, F, 3.8) + G.cat(ma('tt'), TH, vay_, 3.8)
    truoc_ = ''.join(tu(x, y, h, l, 24, X) + e(x, y, 14, 6.5, X, 3.2) for x, y, h, l in ((-106, -128, 112, -46), (-66, -154, 140, -22), (68, -154, 130, 24), (108, -126, 104, 48), (0, -166, 150, 6)))
    chan = d.doi_(p('M62,-46 C100,-60 140,-46 142,-14 C142,2 70,2 62,-6Z', DM, 3.6) + p('M84,0 l5,-13 l6,13Z M104,1 l5,-13 l6,13Z M123,0 l5,-13 l6,13Z', '#C9CED6', 2.2) + G.dat(104, -24, .5, HV.moc_s(), 70))
    DA_ = 'M-82,-62 C-86,-112 -46,-136 0,-136 C46,-136 86,-112 82,-62 C76,-18 40,-4 0,-4 C-40,-4 -76,-18 -82,-62Z'
    dau = p(DA_, F, 3.8) + G.cat(ma('tt'), DA_, vay_, 3.8) + d.doi_(e(37, -72, 20, 21, '#46E0A0', 3.6) + e(37, -72, 6, 13, '#10241C', 0) + e(43, -80, 4, 5, '#E8FFF4', 0))
    return d.bong(150) + sau_ + than_ + truoc_ + chan + dau


def ngoc_cot():
    """1283: "cự đại cốt trảo", "trắng nõn như ngọc tản mát ra linh áp kinh người", chỉ lộ hai trảo ở quang môn. Suy từ tên Ngọc Cốt Nhân Ma: bộ xương người bằng ngọc trắng, trảo lớn; mắt tím tự chọn."""
    x = '#F3F8F1'
    s = bo_xuong(x, '#B45CF0', vuot='#DCEBDD', toi='#241A30', lo='#F0DCFF', them_dau=hai_sung('#DCEBDD', '#9DB8A2', .8))
    return nhoe(ma('nc'), p('M-120,-20 C-170,-130 -130,-290 0,-330 C130,-290 170,-130 120,-20 C60,6 -60,6 -120,-20Z', '#CFF0DC', 0), .5, 14) + s


def anh_kl():
    """1286-1287: khôi lỗi màu xám của Lục Ảnh, bị đánh tan thành "đoàn đoàn hôi sắc vụ khí". Đồng sỉn ngả xám, hai ống chân tan vào sương xám."""
    b = dict(sam='#33343A', dam='#54565E', vua='#6E7078', sang='#8C8E94', vien='#A89C7C')
    mu = p('M-98,10 C-108,-76 -56,-118 0,-118 C56,-118 108,-76 98,10 L78,-18 Q0,-42 -78,-18Z', b['dam'], VD) + n_('M0,-116 L0,-34', 4, b['sam'])
    s = bo_bong(kl_nguoi(b, mu=mu))
    khoi = nhoe(ma('ak'), p('M-120,10 C-150,-20 -110,-56 -70,-46 C-40,-70 40,-70 70,-46 C110,-56 150,-20 120,10 C60,24 -60,24 -120,10Z', '#9A9DA6', 0), .75, 9)
    return nhoe(ma('ak'), p('M-104,-20 C-160,-130 -120,-290 0,-330 C120,-290 160,-130 104,-20Z', '#8E919A', 0), .4, 14) + G.dat(0, -10, 1, s) + khoi


def kl_dau_rong():
    """1300: "một kiện khôi lỗi màu bạc mình người đầu rồng". Đồng sỉn ngả bạc, mắt neon."""
    b = BAC
    dau = dau_rong(MA_RONG(b['sang'], b['dam'], b['vien'], b['vua'], b['vien'], d.NEON, d.NEON), b['sam'])
    return kl_nguoi(b, dau=G.dat(0, -222, 1, G.dat(0, 8, .9, dau)))


def vo_tuong():
    """1319: Vô tướng quỷ vương "không có hai mắt", "hai cánh tay dài", chiến giáp cổ có hỏa diễm cuồn cuộn, "một đôi cốt chùy cực lớn" bằng đầu cốt quỷ, một cái quấn gió vàng, một cái khói đen; âm khí đen."""
    DA = '#9AA0A8'
    def chuy_(mau, id_):
        return G.dat(84, -66, 1, d.gay(0, 30, 0, -44, 9, '#D9D2BC') + nhoe(ma(id_), p('M-44,-60 C-60,-110 -30,-150 6,-152 C46,-146 60,-100 42,-58 C20,-34 -24,-36 -44,-60Z', mau, 0), .7, 6) + G.dat(0, -84, .4, so_nguoi('#EDE6D0', '#C8D0D8', y=0, k=1)), 20)
    m = n_('M-50,8 Q-34,14 -18,8 M18,8 Q34,14 50,8', 3.6, '#6E757E') + d.rang(44, 50, 36, '#F2EBD8')
    a, b = toc_ru('#1E2028')
    lua = G.cat(ma('vt'), 'M-46,-164 L46,-164 L56,-118 L52,-98 L-52,-98 L-56,-118Z', p('M-60,-92 L-60,-118 L-44,-138 L-36,-116 L-20,-144 L-8,-116 L4,-146 L16,-116 L30,-142 L40,-116 L54,-134 L60,-92Z', '#D8662A', 0), 0)
    s = d.nguoi(DA, '#3A3230', '#3A3230', '#1E1A1C', d.dau_nguoi(DA, m + b, sau=a), '#5A4A44', '#8A6A3A', cam=chuy_('#E8C04A', 'va'), sau=G.lat(chuy_('#1E1C26', 'vb')), to_tay=1.15, nam=20)
    s = s.replace(G.n_('M0,-154 L0,-96 M-40,-130 Q-20,-114 0,-122 Q20,-114 40,-130', 3, '#8A6A3A'), lua, 1)
    khi = nhoe(ma('vt'), p('M-150,-10 C-210,-130 -150,-320 0,-350 C150,-320 210,-130 150,-10 C80,10 -80,10 -150,-10Z', '#2A2734', 0), .4, 16)
    return khi + s


def ac_quy_do():
    """1320: "bảy đầu ác quỷ đỏ đậm" của Lũng gia, tan thành sương mù màu đỏ. Hai con so le; sừng, khố tự chọn."""
    def con(x, y, k, tr):
        DA = '#A8242A'
        kho = p('M-52,-88 Q0,-76 52,-88 L58,-48 L38,-56 L22,-38 L0,-52 L-22,-38 L-38,-56 L-58,-48Z', '#3A2224', 3.6)
        return G.dat(x, y, k, d.nguoi(DA, DA, DA, '#7A181E', dau_quy(DA, tr, toc=toc_ru('#3A1418'), sung=hai_sung('#E2D2B0', '#9A805A', .8)), ao=DA, vuot='#2A1A1C', to_tay=1.2, them=kho))
    return con(-74, -88, .8, '#FFD24A') + con(62, 0, .94, '#FFD24A')


def co_thu_di_toc():
    """1332: đàn cổ thú dị tộc cưỡi, "Hoặc ba đầu hai cánh, hoặc đầu rồng đuôi quạ". Gộp hai con so le; màu, loài đầu tự chọn; hoa văn cổ ở chân.
    User 2026-12-29: chỉ một đuôi là chùm lông quạ chụm, đặt đúng chỗ lông đuôi cũ."""
    from thu5 import duoi_cut
    T1 = ('#A8744A', '#74492A', '#E2C08E')
    hv = G.dat(-29, -52, .5, HV.moc_s(), -10) + G.dat(58, -50, .5, HV.moc_s(), 10)
    ho_ = G.dat(-58, 14, .66, dau01(T1, '#F0C040'), -12) + G.dat(58, 14, .66, dau01(T1, '#F0C040'), 12) + G.dat(0, 8, .84, dau01(T1, '#F0C040'))
    ba = thu_canh(T1, ho_, ['#C99A66', '#A8744A', '#74492A'], '#F2DDB8', 'ct1', k_canh=.88, duoi=hv)
    T2 = ('#4E7E78', '#345854', '#BFD8C2')
    qua = ''.join(G.dat(134, -138, 1, p('M-11,8 C-20,-36 -13,-78 0,-112 C13,-78 20,-36 11,8Z', f, 3.4) + n_('M0,-4 L0,-92', 2.6, '#5A6070'), g) for g, f in ((14, '#23262E'), (46, '#23262E'), (30, '#363B46')))
    long_ = duoi_cut(thu(T2, dau_rong(MA_RONG(T2[0], T2[1], T2[2], '#D8A23A', '#E8DCC0', '#F2C23A', '#D8F0E0'), '#C8C0AC'), 'ct2', duoi=hv, bo_nguc=True, vay=T2[1]))
    long_ = G.truoc(long_, '<path d="M-40,-128', qua)
    return G.dat(-74, -128, .72, bo_bong(ba)) + G.dat(50, 0, .76, long_)


DS = [('ô giáp thi vương', o_giap_thi), ('Bán Yêu Nhân', ban_yeu), ('thạch cự nhân khôi lỗi', thach_cu_nhan), ('Song Diện Cự Nhân', song_dien), ('cổ thú ngụy trang Thúy trúc', thuy_truc_thu), ('Ngọc Cốt Nhân Ma', ngoc_cot), ('ảnh khôi lỗi', anh_kl), ('khôi lỗi người đầu rồng', kl_dau_rong), ('Vô tướng quỷ vương', vo_tuong), ('ác quỷ đỏ đậm', ac_quy_do), ('cổ thú dị tộc', co_thu_di_toc)]
