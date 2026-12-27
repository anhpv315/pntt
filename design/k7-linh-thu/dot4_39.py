"""Lô 4-39: ma thú, Vân thú, khôi lỗi Vân thành, thú trong ma kiếp (1582-1812)."""
from thu7 import *

VAN_THAN = 'M66,-172 L78,-132 L88,-172Z M98,-174 L110,-128 L120,-174Z M130,-172 L140,-134 L150,-172Z M172,-140 L140,-130 L170,-122Z M172,-108 L142,-100 L170,-92Z M-70,-74 L-40,-68 L-68,-58Z M74,-74 L46,-68 L72,-58Z M176,-70 L146,-64 L172,-54Z M124,-214 L150,-206 L124,-198Z M126,-238 L152,-230 L128,-222Z'


def ma_ho():
    """1582: ma thú giống hổ trong nhóm năm con tìm Ngũ Khấp (DB). Hổ tím đen (màu tự chọn), vằn đen."""
    s = thu_goc(('#6A5A86', '#443A5A', '#B9A8D0'), '#F2C23A')
    s = trong_dau(tren_minh(G.bo(s, 'M-11,-232'), p(VAN_THAN, '#241E30', 0)), n_(VAN_HO, 6, '#241E30') + d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z', '#241E30', 0)))
    return d.T(s)


def van_thu():
    """1600: "Bản mạng Vân thú" của Vân tộc, "vừa là linh thú vừa là hóa thân", ngưng tụ từ nguyên khí; hình không tả. Thú bằng mây trắng: các cụm mây liền khối, bay."""
    tron = lambda x, y, r: f'M{x - r},{y} a{r},{r} 0 1,0 {2 * r},0 a{r},{r} 0 1,0 {-2 * r},0Z'
    F, DM = '#FBFDFF', '#C9DAE8'
    than = lien_khoi([tron(*q) for q in ((60, -100, 52), (112, -112, 46), (150, -92, 34), (10, -92, 46), (-34, -60, 27), (24, -50, 28), (92, -56, 29), (142, -54, 26), (176, -128, 20), (194, -152, 14), (-40, -34, 20), (22, -26, 21), (96, -30, 21), (146, -30, 19))], F, 3.6)
    bong_ = ''.join(n_(q, 4, DM) for q in ('M66,-72 A34,34 0 0 0 112,-78', 'M116,-84 A26,26 0 0 0 150,-92', 'M-46,-26 A16,16 0 0 0 -28,-24', 'M14,-16 A16,16 0 0 0 34,-18', 'M88,-20 A16,16 0 0 0 108,-22', 'M100,-140 A26,26 0 0 1 134,-140'))
    dau = lien_khoi([tron(*q) for q in ((-30, -168, 62), (-84, -160, 34), (24, -160, 34), (-66, -206, 32), (6, -206, 32), (-30, -222, 34), (-78, -236, 17), (18, -236, 17), (-56, -122, 34), (-4, -122, 34))], F, 3.6)
    dau += G.dat(-30, 0, 1, d.doi_(e(27, -170, 11, 14, '#5AA6DC', 3.4) + e(27, -168, 5, 9, '#17304A', 0) + e(31, -175, 3.4, 4, '#FFFFFF', 0) + n_('M14,-190 L42,-194', 4.6, '#7E9CB4')) + p('M-9,-148 L9,-148 L0,-138Z', '#5C7C94', 0) + n_('M0,-138 L0,-132 M-16,-128 Q-8,-120 0,-130 Q8,-120 16,-128', 3.6, '#5C7C94') + d.doi_(n_('M58,-132 A22,22 0 0 1 40,-108 M34,-226 A20,20 0 0 0 14,-240', 4, DM)))
    khi = nhoe(ma('vt'), p('M-170,0 C-210,-50 -150,-110 -80,-90 C0,-130 120,-120 190,-70 C220,-20 170,14 100,10 C10,18 -100,18 -170,0Z', '#DCEBF6', 0), .9, 12)
    return G.dat(0, -28, 1, khi + than + bong_ + dau)


def thu_su():
    """1615: "mấy con quái thú hình dáng giống như sư tử" đuổi theo ba dị tộc Thiên Vân. Lông nâu xám, bờm sẫm (tự chọn)."""
    return d.T(su_tu(('#A8967A', '#74644C', '#DCD0B4'), '#5E4632', '#36281C', '#D8442E'))


def nguu_thu():
    """1629: quái thú "hình dáng như trâu mặc thanh sắc giáp y", "hai con mắt cực lớn, bên trong đỏ đậm như máu", lỗ mũi "phun ra một làn khói nhẹ" nóng rực; kéo chiến xa Hắc Nho Tộc."""
    T_ = ('#6A5A50', '#43382F', '#B8A590')
    s = G.bo(G.to(G.doc('01'), {'#F0B72F': T_[0], '#B9822A': T_[1], '#FFE08A': T_[2]}), 'M-28,-100')
    s = tren_minh(s, giap('#3E9A8E', '#1E5E58'))
    dau = dau_trau(T_[0], T_[2], '#D8202A', '#E4DAC2')
    dau += d.doi_(e(36, -8, 16, 17, '#D8202A', 3.4) + e(36, -7, 6.4, 9, '#2A0A0C', 0) + e(31, -14, 4, 4.6, '#FFFFFF', 0)) + p('M-28,-60 L28,-60 L18,-26 L0,-12 L-18,-26Z', '#3E9A8E', 3.6) + n_('M0,-58 L0,-16', 3, '#1E5E58')
    khoi = ''.join(nhoe(ma('nk'), p(f'M{x * 8},{-114} C{x * 26},-98 {x * 60},-104 {x * 86},-78 C{x * 104},-56 {x * 84},-36 {x * 62},-44 C{x * 34},-50 {x * 22},-80 {x * 8},-114Z', '#EDEDEB', 0), .85, 6) for x in (-1, 1))
    return d.T(s[:s.index(d.DAU01)] + guoc_('#26201C') + G.dat(0, -166, 1, dau) + khoi + '</g>')


def giap_si():
    """1652: "chín gã ngân sắc giáp sĩ, tay cầm ngân thương", đội mũ giáp kín, chỉ lộ đôi mắt, trông như pho tượng. Khôi lỗi: đồng sỉn ngả bạc, mắt neon theo mẫu. Vẽ hai con so le."""
    b = BAC
    def con(x, y, k):
        mu = p('M-104,30 C-112,-76 -60,-122 0,-122 C60,-122 112,-76 104,30 L84,74 L34,96 L20,44 L-20,44 L-34,96 L-84,74Z', b['vua'], VD) + p('M-66,2 L66,2 L62,34 L22,38 L-22,38 L-62,34Z', '#1B1D22', 3.6) + d.doi_(e(36, 19, 13, 10, d.NEON, 0) + e(36, 19, 6, 5, d.NEON_SANG, 0)) + p('M-10,-116 C-20,-146 -8,-170 0,-182 C8,-170 20,-146 10,-116Z', b['vien'], 4) + n_('M0,-114 L0,0 M-60,-88 C-68,-60 -68,-30 -66,0 M60,-88 C68,-60 68,-30 66,0', 3.6, b['sam'])
        return G.dat(x, y, k, kl_nguoi(b, mu=mu, cam=d.giao_dai('#8A8472', '#C6C4B4'), nam=0))
    return con(-78, -84, .82) + con(48, 0, .96)


def van_thanh_ve():
    """1678: "một đầu siêu cấp khôi lỗi tầm vạn trượng như một ngọn núi", nguyên bản "toàn thân trắng toát"; một trong thập nhị Vân thành chi vệ, bốn phía Vân thành. Đồng sỉn ngả trắng, thân to như núi, hai nắm đấm lớn."""
    b = dict(sam='#55513F', dam='#8E8872', vua='#B4AE98', sang='#D6D1BE', vien='#C0A15C')
    mu = p('M-100,-4 L-88,-74 L-46,-110 L46,-110 L88,-74 L100,-4 L72,-22 L-72,-22Z', b['vua'], VD) + p('M-22,-108 L-16,-140 L16,-140 L22,-108Z', b['vien'], 4) + n_('M-46,-108 L-38,-24 M46,-108 L38,-24', 4, b['sam'])
    s = kl_nguoi(b, mu=mu, to_tay=1.75)
    may_ = ''.join(may(x, y, k) for x, y, k in ((-134, -8, .8), (134, -4, .8)))
    return G.dat(0, 0, 1.1, s) + may_


def cu_lang_kl():
    """1687: "hai đầu Cự Lang khôi lỗi thú trên lưng đều mọc ra cặp cánh", kéo phi xa của Hàn Lập. Vẽ một con: sói đồng sỉn ngả xanh rêu, cánh kim loại, bay."""
    b = d.XANH_DONG if hasattr(d, 'XANH_DONG') else d.DONG
    cv = lambda: canh_vu((b['vien'], b['sang'], b['vua'], b['dam']), b['vien'])
    canh = canh_o(cv(), -56, -140, 1.0, True, -8) + canh_o(cv(), 56, -140, 1.0, goc=-8)
    return bay(G.dat(22, 0, .96, bo_bong(kl_soi(b, sau=canh))), 16)


def trau_ho():
    """1717: "một quái thú đầu trâu thân hổ", vật cưỡi của giáp sĩ hộ tống Thánh Hoàng, phi hành. Thân vằn hổ, đầu trâu nâu đen."""
    T_ = ('#E0A23C', '#A8701E', '#F8DFA6')
    s = G.bo(G.to(G.doc('01'), {'#F0B72F': T_[0], '#B9822A': T_[1], '#FFE08A': T_[2]}), 'M-28,-100')
    s = tren_minh(s, p(VAN_THAN, '#2B2729', 0))
    return d.T(s[:s.index(d.DAU01)] + G.dat(0, -166, 1, dau_trau('#5A4638', '#A48A72', '#F2C23A', '#E4DAC2')) + '</g>')


def song_dau():
    """1803: man hoang cổ thú "cự nhân song đầu thân cao trăm trượng, tướng mạo dữ tợn hung ác, một đầu tóc vàng rối tinh rối mù, một tay mang theo một cây đại bổng đen tuyền". Hoa văn cổ ở tay, chân."""
    DA, TO = '#B8885E', '#E8B838'
    def dau(x, g, mat_):
        a, b = toc_ru(TO)
        m = d.mat_ng(mat_) + d.rang(46, 52, 32, '#F2EBD8') + p('M-18,38 C-18,26 18,26 18,38 C18,46 -18,46 -18,38Z', '#A2744C', 4)
        return G.dat(x, -210, K_ * .84, a + d.doi_(e(93, 16, 13, 17, DA, VD)) + p(d.MAT_NGUOI, DA, VD) + m + b, g)
    kho = p('M-54,-86 Q0,-74 54,-86 L64,-44 L48,-50 L38,-34 L22,-46 L6,-30 L-10,-46 L-26,-34 L-40,-50 L-62,-42Z', '#5E4630', 3.6)
    hv = d.doi_(G.dat(28, -30, .42, HV.moc_s(), 8)) + d.doi_(G.dat(76, -112, .46, HV.moc_s(), -14))
    s = d.nguoi(DA, DA, DA, DA, dau(-54, -7, '#D8442A') + dau(54, 7, '#D8442A') + hv, to_tay=1.5, them=kho + n_('M-26,-134 Q-13,-124 -2,-132 M26,-134 Q13,-124 2,-132', 3, '#8A6038'), cam=gay_lon('#33353D', '#17181C'), nam=16)
    return s


def thach_ma():
    """1811: ma vật "da thịt xám trắng khô nứt, toàn thân không có một cọng lông tóc nào, giống như quái vật do các khối nham thạch tạo thành", "trên đầu vai có mọc bốn cánh tay thô to"."""
    F, DM, S = '#BDBCB6', '#8A8983', '#DAD9D2'
    tay = lambda q, x, y: d.ong(q, 34, F) + p(f'M{x - 24},{y - 14} L{x - 8},{y - 26} L{x + 16},{y - 22} L{x + 26},{y - 2} L{x + 18},{y + 20} L{x - 10},{y + 24} L{x - 26},{y + 8}Z', S, 3.6) + n_(f'M{x - 8},{y + 6} L{x - 8},{y + 20} M{x + 5},{y + 6} L{x + 5},{y + 20}', 3)
    tren = d.doi_(tay('M46,-158 C92,-172 124,-196 130,-230', 132, -244) + n_('M96,-178 L104,-164 L98,-156', 3, DM))
    duoi = d.doi_(tay('M50,-138 C96,-134 116,-110 118,-82', 118, -66) + n_('M96,-128 L104,-114 L112,-116', 3, DM))
    chan = d.doi_(p('M8,-70 L6,0 L58,0 L54,-34 L58,-72Z', F, 3.6) + n_('M30,-56 L38,-40 L30,-26', 3, DM))
    than_ = 'M-58,-168 L-20,-176 L24,-174 L58,-166 L68,-118 L60,-58 L18,-48 L-26,-50 L-62,-60 L-68,-120Z'
    than = p(than_, F, 3.8) + G.cat(ma('tm'), than_, p('M-70,-180 L-14,-180 L-22,-138 L-70,-122Z', S, 3) + p('M14,-112 L70,-128 L70,-40 L8,-40Z', DM, 3).replace(DM, '#ACABA4') + n_('M-22,-138 L14,-112 M-44,-96 L-22,-88 L-28,-66 M30,-160 L22,-142', 3, DM), 3.8)
    D_ = 'M-62,-226 L-48,-268 L-14,-284 L28,-280 L58,-256 L66,-216 L54,-178 L22,-162 L-26,-162 L-56,-184Z'
    dau = p(D_, F, 3.8) + G.cat(ma('tm'), D_, p('M8,-290 L70,-290 L70,-214 L34,-238Z', S, 3) + n_('M-40,-262 L-26,-246 L-34,-232 M-44,-190 L-30,-182', 3, DM), 3.8) + d.doi_(p('M12,-222 L46,-234 L44,-210 L18,-206Z', '#26272B', 3) + e(30, -217, 5, 4.6, '#E8E0A8', 0)) + p('M-26,-190 L-10,-196 L10,-196 L26,-190 L14,-176 L-14,-176Z', '#26272B', 3.2)
    return d.bong(104) + tren + chan + than + duoi + dau


def quy_anh():
    """1811: "các đàn quỷ ảnh mơ hồ bị hắc khí bao phủ", "lướt nhẹ như gió thoảng, giống như là vô hình chi thể". Hai bóng so le trong hắc khí."""
    khi = lambda x, y, k: G.dat(x, y, k, nhoe(ma('qa'), p('M-70,-30 C-130,-110 -100,-270 0,-300 C100,-270 130,-110 80,-40 C50,10 10,20 40,30 C-10,30 -50,10 -70,-30Z', '#23222C', 0), .62, 14))
    a = hon_ma('qa', '#5A5C6C', '#2C2D38', '#D8E4F0', tay=False)
    mo = lambda s: f'<g opacity=".82">{s}</g>'
    return khi(-86, -92, .74) + G.dat(-86, -96, .74, mo(a)) + khi(74, -16, .94) + G.dat(74, -22, .94, mo(hon_ma('qa', '#5A5C6C', '#2C2D38', '#D8E4F0', lat_=-1, tay=False)))


def ma_su_lam():
    """1811: "ma sư màu lam nhạt", "đỉnh đầu có một chiếc sừng ngắn cỡ hơn tấc đen thùi", miệng phun hỏa cầu nhũ băng."""
    s = su_tu(('#A9CDE8', '#6E9ABE', '#E6F3FB'), '#6FA4CE', '#3E6E98', '#2E5AC0')
    sung = p('M-12,-222 C-11,-242 -4,-256 3,-264 C9,-252 13,-240 12,-222 C8,-214 -8,-214 -12,-222Z', '#1E1F26', 3.4)
    return d.T(trong_dau(s, sung))


def hai_thu():
    """1812: "con thú màu xanh thể hình lớn tới cả vạn trượng từ đáy biển nổi lên", "toàn thân gồ ghề, được phủ kín bởi rong biển màu xanh cùng đá vụn", "hai con mắt đục ngầu", miệng như vực sâu. Nửa thân ngâm nước, bóng cự thú dưới biển."""
    F, DM, R1, R2, DA = '#3E7E78', '#28584F', '#5AA04A', '#3E7A34', '#8E9490'
    T_ = 'M-190,-10 C-196,-70 -176,-120 -140,-150 C-132,-186 -96,-200 -70,-196 C-44,-226 10,-232 40,-206 C76,-216 118,-196 130,-164 C172,-140 196,-80 190,-10 C120,20 -120,20 -190,-10Z'
    da = ''.join(p(f'M{x - r},{y + r * .5:.0f} L{x - r * .6:.0f},{y - r * .7:.0f} L{x + r * .3:.0f},{y - r:.0f} L{x + r},{y - r * .1:.0f} L{x + r * .7:.0f},{y + r * .7:.0f}Z', DA, 3) for x, y, r in ((-118, -156, 17), (-22, -204, 19), (92, -176, 18), (-150, -96, 14), (152, -108, 16), (30, -186, 12), (-70, -180, 11), (126, -146, 10)))
    def rong(x, y, h, l, f):
        return p(f'M{x - 8},{y} C{x - 16},{y + h * .3:.0f} {x + 6},{y + h * .5:.0f} {x + l - 4},{y + h} C{x + l + 10},{y + h * .6:.0f} {x + 14},{y + h * .3:.0f} {x + 9},{y}Z', f, 2.8)
    r_ = ''.join(rong(*q) for q in ((-96, -184, 62, -10, R2), (-46, -206, 54, 8, R1), (8, -214, 48, -8, R2), (62, -198, 58, 10, R1), (112, -168, 70, 12, R2), (-136, -140, 74, -8, R1), (142, -132, 70, 6, R1)))
    MI = 'M-116,-62 C-70,-90 70,-90 116,-62 C110,-22 60,0 0,0 C-60,0 -110,-22 -116,-62Z'
    mat_ = d.doi_(e(76, -112, 24, 22, '#D9DCC0', 3.8) + e(76, -110, 10, 11, '#8E947E', 0) + p('M46,-128 C62,-146 96,-146 108,-124 L104,-116 C90,-130 66,-132 50,-118Z', DM, 3.2))
    rang_ = ''.join(p(f'M{x - 10},-92 L{x},-54 L{x + 10},-92Z', '#D8D6BE', 2.4) for x in range(-100, 101, 25))
    return p(T_, F, 3.8) + r_ + da + mat_ + p(MI, '#0E2428', 3.8) + G.cat(ma('ht'), MI, rang_, 3.8) + nuoc(-26)


DS = [('ma thú hổ', ma_ho), ('Vân thú', van_thu), ('quái thú giống sư tử', thu_su), ('ngưu thú (quái thú hình trâu) của Hắc Nho Tộc', nguu_thu), ('chín giáp sĩ khôi lỗi', giap_si), ('thập nhị Vân thành chi vệ khôi lỗi', van_thanh_ve),
      ('Cự Lang khôi lỗi thú', cu_lang_kl), ('quái thú đầu trâu thân hổ', trau_ho), ('song đầu cự nhân', song_dau), ('Thạch Ma', thach_ma), ('quỷ ảnh', quy_anh), ('Ma sư lam', ma_su_lam), ('Thú khổng lồ xanh dưới đáy biển', hai_thu)]
