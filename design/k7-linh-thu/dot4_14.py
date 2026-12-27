"""Lô 4-14 linh thú đợt 4 (rết, tằm, sâu). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-14.md."""
from bo4 import *


def ret_tu_hau():
    """194: cự ngô công giữ Tử hầu hoa, dài hơn trượng, da đen bóng, xúc tu dài. Rết đen bóng, râu dài, chân nâu đỏ (tự chọn)."""
    s = sang_vien(ret('#2C2D36', '#8A8F9E', '#5A5F6E', '#8E4A32', '#F0A030'), '#6A6F80')
    rau = d.doi_(n_('M22,-240 C40,-300 110,-330 150,-286 C162,-268 158,-250 148,-240', 9, '#6A6F80') + n_('M22,-240 C40,-300 110,-330 150,-286 C162,-268 158,-250 148,-240', 3.6, '#2C2D36'))
    return G.bo(s, 'M22,-240 C30') + G.dat(0, 0, .96, rau)


def phi_thien_ngo_cong():
    """262: "cả thân mang một đường sọc vàng đen thật dữ tợn, trên lưng có một đôi cánh trong suốt màu xanh biếc". Đốt vàng, ngấn đen dày, một đôi cánh xanh biếc mờ; bay."""
    s = ret('#E8B52E', '#FFE79A', '#22232A', '#22232A', '#E0322A', canh=('#8EE0C8',))
    s = s.replace('stroke="#22232A" stroke-width="3.4"', 'stroke="#22232A" stroke-width="10"')
    return bay(s, 36, 1.04)


def bang_tuyet_tam():
    """732: "một đôi nhộng tằm bán trong suốt, tản ra bạch khí nhè nhẹ"; Băng Tuyết tằm, thực là cực phẩm Thanh Vương tằm. Đôi nhộng thon trong mờ ánh lam nhạt nằm chéo, bạch khí mờ."""
    def nhong(ma):
        D_ = 'M0,-112 C34,-112 50,-74 48,-24 C46,28 26,78 0,108 C-26,78 -46,28 -48,-24 C-50,-74 -34,-112 0,-112Z'
        ng = ''.join(n_(f'M{-w},{y} Q0,{y + 14} {w},{y}', 3, '#8FBFD8') for y, w in ((-30, 47), (-4, 46), (22, 42), (46, 35), (68, 26)))
        mat_ = d.doi_(n_('M10,-66 Q19,-58 28,-66', 3.4, '#4A6E88')) + n_('M-7,-50 Q0,-44 7,-50', 3, '#4A6E88')
        return (f'<path d="{D_}" fill="#E6F6FD" fill-opacity=".82" stroke="#6FA6C4" stroke-width="3.8" stroke-linejoin="round"/>' + G.p('M0,-86 C18,-86 26,-60 26,-28 C24,12 12,48 0,74 C-12,48 -24,12 -26,-28 C-26,-60 -18,-86 0,-86Z', '#BFE6D8', 0).replace('/>', ' fill-opacity=".5"/>')
                + n_('M-34,-74 C-38,-56 -40,-40 -38,-22', 5, '#FFFFFF') + ng + mat_)
    khi = ''.join(e(x, y, r, r * .6, '#FFFFFF', 0) for x, y, r in ((-120, -40, 54), (-30, -14, 66), (70, -20, 66), (130, -60, 48), (0, -190, 70)))
    return BONG_DAT(120) + nhoe('btt', khi, .85, 12) + G.dat(-58, -122, 1, nhong(1), -16) + G.dat(62, -108, .96, nhong(2), 18)


def ngo_cong_ngan_chan():
    """958: "một con ngô công (rết) ngàn chân lớn hơn mười trượng, miệng phun lục khí"; hào quang vàng, độn thổ, chở người. Rết vàng đất, chân dày gấp đôi, lục khí mờ."""
    s = ret('#C89A4A', '#F2DDA0', '#8A6426', '#8E5A2A', '#5AD04A')
    # chân phụ: lặp lại hàng chân, xoay lệch nhẹ quanh từng đốt để thành dày đặc
    ps = [(-10.6, -130.9, 142.4), (-37.5, -112.5, 133.5), (-57.4, -87.8, 120), (-57.8, -56.7, 64.7), (-35.8, -33.8, 23.9), (-4.4, -27.4, 4.9), (28.3, -24.9, 5.4), (59.6, -23.7, -4.3), (89.2, -35.9, -42.5), (109.9, -60.4, -54.1)]
    ch = ''
    for x, y, g in ps:
        for dg in (-15, 15):
            for q in (1, -1):
                ch += G.dat(x, y, 1, f'<g transform="scale(1,{q})">' + n_('M0,16 C5,28 1,34 7,41', 8, '#2A2E33') + n_('M0,16 C5,28 1,34 7,41', 3.4, '#8E5A2A') + '</g>', g + dg)
    i = s.index('<path d="M-21.7,-178')
    return s[:i] + ch + s[i:] + khoi_mieng('ncn', 0, -138, '#7ED25A', .95, .62)


def ngan_tam():
    """1007: Cẩm Mạt Ngân Tằm của Lâm Ngân Bình "phun ra ngân ti". Tằm trắng bạc, cổ và lưng khoác dải hoa văn gấm (cẩm) hồng lam (tự chọn), tơ bạc phun từ miệng."""
    gam = ''.join(n_(f'M{x - 26},{y - 14} Q{x},{y - 34} {x + 26},{y - 14}', 6, m) for x, y, m in ((-46, -66, '#D87A9E'), (-4, -34, '#6FA0D8'), (48, -26, '#D87A9E'), (98, -24, '#6FA0D8'), (140, -28, '#D87A9E')))
    to_ = ''.join(n_(q, 4.4, '#8E9AAA') + n_(q, 2.2, '#F4F7FA') for q in ('M-62,-148 C-90,-120 -120,-130 -146,-96 C-160,-76 -186,-82 -196,-60', 'M-62,-148 C-84,-104 -122,-96 -130,-60 C-134,-34 -164,-36 -176,-14', 'M-62,-148 C-72,-100 -96,-70 -92,-34 C-90,-14 -112,-4 -128,4'))
    return tam('#E3E8EE', '#F6F8FB', '#A9B4C0', '#B04A8A', van=gam, them=to_)


def cu_tam_trong():
    """1310: "một con cự trùng thân thể trong suốt ... trông như một con cự tàm, thân thể to mọng, phía sau lưng lại sinh ra đôi cánh ve", bắn quang ti; của Mộc Tộc. Tằm trong mờ xanh nhạt, đôi cánh ve mọc từ lưng, bay."""
    s = tam('#D2EEE2', '#E6F8EE', '#9CCFBC', '#3E9A7A', chan=False)
    ve_ = lambda q, x, y, k, r: G.dat(x, y, k, G.p('M0,0 C26,-34 90,-58 128,-40 C138,-20 108,6 60,14 C30,18 8,12 0,0Z', '#EEFBFF', 3) + n_('M8,-3 C44,-24 82,-36 118,-34 M22,3 C54,-4 86,-10 112,-20 M58,-22 L66,8 M88,-32 L92,0', 2.2, '#8FBFC8'), r)
    canh = f'<g opacity=".85">{ve_(1, -8, -78, 1.05, -58)}{ve_(1, 8, -76, 1.12, -22)}</g>'
    i = s.index('<ellipse')
    j = s.index('/>', i) + 2
    s = s[:j] + '<g opacity=".84">' + s[j:] + '</g>'
    k = s.rindex('<g transform="translate(-62,-186)')
    return bay(s[:k] + canh + s[k:], 40)


def cu_tam_sa_mac():
    """1775: "một con cổ thú Cự tằm dài hơn trăm trượng" vọt khỏi cát vàng, máu xanh lục. Tằm vàng cát ngấn dày, hoa văn cổ ở má (cổ thú), nhô lên từ cồn cát."""
    import hoa_van_co as HV
    ng = ''.join(n_(f'M{x},{y - r + 4} Q{x + 13},{y} {x},{y + r - 6}', 3.4, '#A07A3A') for x, y, r in ((140, -38, 30), (98, -34, 36), (48, -38, 40), (-4, -46, 43)))
    hv = G.dat(-62, -186, 1, HV.doi(G.dat(58, 36, .42, HV.moc_s(), 34)))
    s = tam('#D8B468', '#EBD29A', '#A07A3A', '#3E8A3A', van=ng, them=hv, rau=False, chan=False)
    cat = p('M-206,6 C-180,-14 -140,-8 -110,-20 C-70,-34 -30,-10 10,-18 C56,-30 100,-12 134,-26 C166,-36 190,-14 208,4 C130,18 -130,18 -206,6Z', '#E6CF98', 3.6) + n_('M-150,-2 C-110,-10 -70,-6 -40,0 M30,-4 C70,-12 110,-8 150,-4', 3, '#B79A5E') + ''.join(e(x, y, r, r * .8, '#E6CF98', 2.4) for x, y, r in ((-150, -50, 5), (-166, -84, 4), (188, -70, 5), (176, -112, 4)))
    return bo_bong(s) + cat


def sat_tam():
    """1797: "Loại khác có ngũ sắc hào quang bao phủ chính là Sát Tàm, am hiểu cắn nuốt sát khí", gần như bất tử. Tằm xám tím, miệng răng nhọn, quầng năm màu mờ quanh thân."""
    q = e(-90, -200, 80, 74, '#F2707A', 0) + e(-10, -130, 80, 66, '#F2C85A', 0) + e(60, -70, 80, 60, '#6FD08A', 0) + e(130, -60, 76, 58, '#6FB0F0', 0) + e(-90, -90, 74, 70, '#B48AF0', 0)
    ham = G.dat(-62, -152, 1, p('M-24,0 C-12,-8 12,-8 24,0 C22,14 10,18 0,18 C-10,18 -22,14 -24,0Z', '#3A2030', 3) + p('M-17,-2 L-12,8 L-7,-4Z M7,-4 L12,8 L17,-2Z', '#FFFFFF', 2))
    s = tam('#7E7694', '#A49CBC', '#524A68', '#F2D03A', dom='#C8C0E0')
    s = re.sub(r'<path d="M-13 30[^>]*/>', '', s)
    return nhoe('stq', q, .6, 16) + s + ham


def minh_trung_mat_nguoi():
    """2155: xác Minh Trùng "khá giống với những con Minh Trùng bình thường khác, ngoài cơ thể cũng được bao trùm bởi một tầng giáp bóng loáng ... phía trên cái cổ nhỏ dài của nó lại là một cái đầu có vẻ mặt của một gã đàn ông cực kỳ xấu xí ... một mớ tóc bù xù có màu xanh, nhìn như một đám cỏ dại".
    "ở phần bụng có mười mấy cái chân ..., một số cái khá bén nhọn. Cả chân mọc đầy lông cứng màu đen ... phần còn lại của mấy cái chân này lại có da thịt trắng noãn ..., chia thành ba ngón, trong đó một ngón to, hai ngón còn lại nhỏ hơn". 2156: con sống cùng loại cũng mặt đàn ông xấu xí trên cổ nhỏ dài.
    Thân theo dáng minh_trung() đã duyệt (thân thon có đốt, cánh, hai càng lưỡi hái, chân nhọn), thêm lông cứng đen; đầu người lấy từ bộ nhân vật k6 (tóc xù, da lốm đốm), gắn thẳng vào thân.
    User 2026-12-27: bỏ các chân da thịt ba ngón, không vẽ cổ dài dù truyện có tả."""
    import math
    GIAP, DAM, SANG = '#6C7486', '#434A5A', '#AEB7C8'
    b = K.But('mtn', '#1C1D22', K.NET)
    # cánh như Minh Trùng thường
    canh = lambda g, L_, h: f'<g transform="translate(38,-172) rotate({g})">' + b.p(f'M0 0C{L_ * .3:.0f} {-h} {L_ * .8:.0f} {-h} {L_} {-h * .1:.0f}C{L_ * .8:.0f} {h * .45:.0f} {L_ * .35:.0f} {h * .5:.0f} 0 0Z', '#D2D7E0') + b.n_(f'M{L_ * .25:.0f} -3L{L_ * .84:.0f} {-h * .2:.0f}M{L_ * .4:.0f} -6L{L_ * .74:.0f} {-h * .52:.0f}', 2.6, '#9AA2B2') + '</g>'
    s = d.doi_(canh(-44, 150, 30) + canh(-16, 132, 28))

    def chan_nhon(P, w):
        """Chân nhọn hai đốt, lông cứng đen chĩa ra dọc mép ngoài."""
        long_ = ''
        for (x0, y0), (x1, y1), so in ((P[0], P[1], 4), (P[1], P[2], 7)):
            L_ = math.hypot(x1 - x0, y1 - y0); nx, ny = (y1 - y0) / L_, -(x1 - x0) / L_
            for i in range(so):
                u = (i + .8) / (so + .8); r = w * (1 - .72 * u if (x0, y0) == P[1] else 1) * .5
                x, y = x0 + (x1 - x0) * u + nx * r, y0 + (y1 - y0) * u + ny * r
                long_ += f'M{x:.1f},{y:.1f} l{nx * 13 + (x1 - x0) / L_ * 7:.1f},{ny * 13 + (y1 - y0) / L_ * 7:.1f} '
        return b.n_(long_, 3, '#1C1D22') + b.p(D1.gap(*P, w), DAM)
    s += d.doi_(chan_nhon(((38, -128), (132, -150), (174, 2)), 13) + chan_nhon(((36, -102), (104, -114), (128, 6)), 12) + chan_nhon(((28, -76), (70, -84), (82, 8)), 11))

    # hai càng lưỡi hái như Minh Trùng thường
    s += d.doi_(d.ong('M46,-164 C86,-158 112,-176 118,-204', 17, GIAP) + b.p('M104-200C96-240 120-276 164-288C146-264 140-246 142-230C146-212 136-196 122-192C112-190 106-194 104-200Z', DAM))
    # thân: đốt giáp chồng nhau, bóng
    T = 'M0,-216 C38,-216 60,-190 60,-156 C60,-108 40,-60 0,-36 C-40,-60 -60,-108 -60,-156 C-60,-190 -38,-216 0,-216Z'
    dot = ''.join(b.p(f'M-80,{y - 90} L80,{y - 90} L80,{y} Q0,{y + 34} -80,{y}Z', m, 3.2) for y, m in ((-58, '#565E70'), (-90, '#616A7D'), (-124, GIAP), (-160, '#78819A')))
    bong_ = G.n_('M-44,-176 C-38,-190 -28,-198 -14,-202', 7, '#DDE4F0') + ''.join(G.n_(f'M{-x},{y} Q{-x * .8:.0f},{y + 7} {-x * .45:.0f},{y + 12}', 4.4, SANG) for x, y in ((49, -140), (43, -106), (32, -74)))
    s += G.cat('mtn-than', T, dot + bong_, 3.8)
    # đầu người của bộ nhân vật k6, gắn thẳng vào thân, không cổ
    return G.dat(0, 0, 1, BONG_DAT(150) + s + dau_k6('Ô Sửu', 0, -226, 74, toc='#5E9E48', da='#CDB08E', mieng='meo', phu=dau_k6_phu('Chung Ngô') + ['nep_mat']))


def sau_nhieu_mat():
    """2165: quái vật "to lớn như trâu, thân thể trong suốt như được những giọt nước ngưng tụ thành đang lơ lửng ... trải rộng trên toàn thân của nó là những con mắt lớn có bé có"; "hai cái xúc tua của nó rất dài". Sâu nước trong xanh, mắt khắp thân, lơ lửng."""
    m = lambda x, y, r: e(x, y, r, r, '#FFFFFF', 2.6) + e(x, y, r * .6, r * .62, '#3A6EC0', 0) + e(x, y, r * .28, r * .34, '#14202E', 0) + e(x - r * .3, y - r * .34, r * .2, r * .2, '#FFFFFF', 0)
    mat_ = ''.join(m(*q) for q in ((170, -66, 9), (144, -46, 12), (134, -20, 7), (106, -44, 15), (92, -14, 8), (56, -52, 13), (40, -20, 11), (66, -22, 6), (6, -62, 15), (-14, -28, 10), (16, -30, 7), (-36, -92, 14), (-66, -72, 10), (-46, -54, 7), (-78, -104, 8), (-22, -118, 8), (-70, -126, 6)))
    dau = G.dat(-62, -186, 1, m(0, -34, 11) + m(-46, 26, 7) + m(46, 26, 7) + m(-60, -2, 5.4) + m(60, -2, 5.4) + m(-26, -44, 5.4) + m(26, -44, 5.4))
    tua = ''.join(thuon(a, b, 15, '#A9DCF0', 3.4, .2) for a, b in (((-86, -240), [(-96, -300, -150, -320, -176, -276), (-192, -244, -178, -200, -194, -160), (-200, -138, -184, -126, -174, -138)]), ((-38, -240), [(-30, -306, 30, -330, 66, -290), (90, -260, 82, -216, 108, -190), (122, -176, 138, -184, 134, -198)])))
    s = tam('#A9DCF0', '#C6ECF8', '#6FB4D0', '#3A6EC0', van=mat_, them=dau, rau=False, chan=False)
    i = s.index('/>') + 2
    return G.dat(8, -32, .94, bo_bong(tua + '<g opacity=".88">' + s[i:] + '</g>'))


def ret_toa_ky():
    """2287, 2316: "Một lão giả đang ngồi khoanh chân trên con rết khổng lồ", linh trùng tọa kỵ của một trong Vu Linh tam thánh. Rết đỏ sẫm khổng lồ, ngấn đen, phù văn vu tím, đệm ngồi trên đầu."""
    dem = p('M-34,-252 C-36,-272 36,-272 34,-252 C20,-243 -20,-243 -34,-252Z', '#5A2E7A', 3.2) + n_('M-28,-254 C-14,-248 14,-248 28,-254', 2.4, '#E0B45A')
    van = n_('M-20,-226 L-10,-220 L0,-230 L10,-220 L20,-226', 3, '#D8A0F0')
    return G.dat(0, 0, 1.06, ret('#9A3226', '#E8A07A', '#5A1610', '#5A2A1E', '#F2D03A', them=dem + van))


DS = [('rết bảo vệ Tử hầu hoa', ret_tu_hau), ('Phi thiên ngô công', phi_thien_ngo_cong), ('Băng Tuyết tằm', bang_tuyet_tam), ('ngô công ngàn chân', ngo_cong_ngan_chan), ('Cẩm Mạt Ngân Tằm', ngan_tam),
      ('cự tàm trong suốt', cu_tam_trong), ('Cự tằm sa mạc', cu_tam_sa_mac), ('Sát Tàm', sat_tam), ('Minh Trùng mặt người', minh_trung_mat_nguoi), ('sâu trong suốt nhiều mắt', sau_nhieu_mat),
      ('rết khổng lồ (tọa kỵ)', ret_toa_ky)]
