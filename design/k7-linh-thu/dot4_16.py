"""Lô 4-16 linh thú đợt 4 (ong, kiến, ngài, trùng). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-16.md."""
from bo4 import *


def nhuyen_trung():
    """911: giống như con sên phóng to ra mấy lần, nhưng toàn thân một màu xanh biếc dị thường, chậm rãi lắc lắc cái râu xúc giác dài nhỏ."""
    rau = ''.join(n_(D_, 11, '#2A2E33') + n_(D_, 4.6, '#7FD0C0') + e(*c, 8, 8, '#BFF0E4') for D_, c in (('M-124,-142 C-132,-186 -160,-204 -166,-248', (-166, -250)), ('M-92,-150 C-86,-194 -62,-206 -60,-258', (-60, -260))))
    dom = ''.join(e(x, y, r, r * .7, '#1F8F88', 0) for x, y, r in ((-20, -66, 8), (18, -58, 10), (54, -52, 8), (88, -38, 7), (0, -44, 6), (116, -26, 5)))
    return BONG_DAT(150, 14) + G.dat(0, 0, 1.06, sen('nt', '#2FAEA6', '#A6E6DA', '#1F7F7A', '#F2D23A', rau, van=dom))


def ho_phong():
    """970-973: "đầu hổ phong (ong bắp cày)", cự phong "toàn thân đều là màu vàng vằn diễm lệ, phía đuôi có một kim châm dài ba tấc", kim châm vàng. Vằn hổ trên trán và má theo tên."""
    van = n_('M0,-242 V-222 M-13,-240 L-9,-224 M13,-240 L9,-224', 5, '#2A2320') + d.doi_(n_('M56,-206 L42,-201 M58,-192 L46,-190 M53,-178 L42,-180', 4.4, '#2A2320'))
    rang_ = d.doi_(p('M12,-162 C28,-160 32,-146 20,-136 C20,-146 14,-150 6,-152Z', '#2A2320', 3))
    return G.dat(0, -52, 1.06, ong_chinh('#F2A92A', '#2A2320', '#FBEFD0', '#D8402A', LONG='#FFE3A0', GAN='#C99A4A', kim='#FFD84A', kim_dai=46, tren=van + rang_))


def huyen_diem_nga():
    """1246-1247: đại phi nga "phát ra hào quang diễm lệ", lớn hơn trượng, "bích lục yêu nhãn", vỗ cánh ra "sương khói thất sắc". Màu cánh tím hồng tự chọn; sương bảy màu là một cung liền ôm mép dưới cánh."""
    van = G.p('M36,-166 C56,-206 94,-236 134,-240 C140,-214 134,-186 112,-166 C84,-154 56,-156 36,-166Z', '#E86AA8', 0) + p('M84,-198 C94,-214 112,-214 122,-200 C112,-186 94,-186 84,-198Z', '#FFF0C8', 2.8) + e(103, -200, 7, 8, '#2FB37A', 2.4) + G.p('M44,-132 C68,-130 98,-118 108,-98 C98,-80 80,-76 66,-82 C52,-96 44,-114 44,-132Z', '#5A9AE0', 0) + e(86, -100, 8, 8, '#FFF0C8', 2.6)
    mau = ('#F0606A', '#F29A4A', '#F2D24A', '#6FCB7A', '#5AC0D8', '#6A86E8', '#B074E0')
    suong = ''.join(e(x, y, 58, 46, m, 0) for m, (x, y) in zip(mau, ((-132, -116), (-100, -66), (-56, -40), (0, -30), (56, -40), (100, -66), (132, -116))))
    return nhoe('hdn', suong, .72, 11) + G.dat(0, -44, 1.12, bo_bong(nga('#8A5AC8', '#F2E2F4', '#4A2E74', '#2FE08A', van=van)))


def khue_trung():
    """1268: "thân thể gồm nhiều mảnh kéo dài giống như con rết, có thể phụt ra một loại khói độc", sống dưới bùn, chui từ trong bùn ra. Rết nâu bùn (tự chọn), đốt giáp dày, khói xám lục, vũng bùn che phần đuôi."""
    s = ret('#7E6A48', '#B8A272', '#4A3C26', '#5A4426', '#C8E04A')
    s = s.replace('stroke="#4A3C26" stroke-width="3.4"', 'stroke="#4A3C26" stroke-width="7"')
    bun = p('M-176,2 C-160,-20 -120,-16 -92,-26 C-52,-38 -10,-20 34,-28 C80,-38 128,-28 152,-14 C176,-4 172,14 130,18 C60,26 -80,26 -140,18 C-170,14 -182,10 -176,2Z', '#6A5636', 3.4) + n_('M-132,2 C-100,-6 -64,-4 -40,2 M24,0 C60,-8 96,-4 124,2', 3, '#8E7850') + e(-112, -14, 8, 6, '#8E7850', 2.4) + e(98, -12, 10, 7, '#8E7850', 2.4)
    return '<clipPath id="kt-bun"><rect x="-220" y="-420" width="440" height="414"/></clipPath><g clip-path="url(#kt-bun)">' + bo_bong(G.dat(0, 14, 1.06, s)) + '</g>' + G.dat(0, -8, 1, bun) + khoi_mieng('kt', 2, -124, '#9AB05A', 1.05, .7)


def thiet_phong():
    """1286: thiết phong trên mình ngoằn ngoèo hồ quang, to cỡ nắm tay, đen tuyền; là khôi lỗi. User 2026-12-29: mẫu ong đã duyệt ở dạng khôi lỗi (đồng sỉn ngả đen, tấm ghép đinh tán, mắt và khớp neon), hồ quang."""
    dinh = ''.join(e(x, y, 3.4, 3.4, '#B8A878', 1.8) for x, y in ((-28, -128), (28, -128), (-34, -76), (34, -76), (-34, -218), (34, -218)))
    ghep = n_('M-44,-112 L-20,-104 L20,-104 L44,-112 M0,-240 L0,-236 M-52,-186 L-36,-180 M52,-186 L36,-180', 3, '#1C1B18')
    s = ong_mau('#5E5A4C', '#2E2D2A', '#B9BDB4', d.NEON, GAN='#6E6A58', LONG='#8A846E', kim='#B8A878', tren=dinh + ghep + d.cham_neon(0, -126, 7)).replace('#1A1C20', d.NEON_SANG)
    tia = tia_set(((-70, -96, .42, 24), (74, -130, .42, -20), (-96, -250, .34, 60), (96, -256, .34, -50)))
    return G.dat(0, -34, 1.04, s + tia)


def tieu_trung_do():
    """1297: "một cỗ xích hồng sắc quái phong ... được hình thành từ vô số con tiểu trùng xích hồng". Lốc gió đỏ gồm đàn trùng nhỏ, một con lớn phía trước để rõ dáng."""
    s_, t_ = gio_quanh([(0, -330, 150, 30, 150, 420, 34, 8), (0, -262, 128, 27, -30, 250, 32, -8), (0, -84, 92, 22, 140, 420, 28, 6), (0, -30, 58, 14, -20, 240, 22, -4)], '#F6A09A', '#D8453E')
    con = lambda x, y, k, r=0: trung_nho('#E0352E', '#8E1712', '#FBD6D0', '#FFE24A', x, y, k, r)
    xa = ''.join(con(*q) for q in ((-128, -300, .3, -20), (-62, -334, .34, 14), (22, -346, .28, -8), (98, -318, .34, 24), (136, -262, .28, -12), (-150, -216, .32, 18), (148, -178, .32, -20), (-116, -136, .32, -14), (112, -114, .34, 16), (-96, -44, .3, 20), (92, -40, .3, -12), (0, -62, .28, 6)))
    return chop('ttd', 0, -190, 120, 150, '#F2665A', .34, 20) + s_ + xa + t_ + con(0, -178, 1.3)


def huyen_qua():
    """1330-1331: phì trùng dài hai trượng, "da thịt trắng tinh đồng thời lằn liên tiếp, giống như một con nhộng lớn", "cái đầu không lớn", đôi mắt nhỏ sắc lục hồng, con kia "có răng nanh dài", đang gặm rêu xanh. Mắt một lục một hồng, gộp nanh dài vào một con."""
    T_ = 'M150,-40 C176,-92 150,-160 96,-190 C40,-222 -50,-216 -96,-176 C-142,-138 -146,-70 -118,-30 C-90,0 120,4 150,-40Z'
    lan_ = ''.join(n_(f'M{x},{y0} C{x + 34},{y0 + 44} {x + 32},{y1 - 40} {x - 4},{y1}', 4, '#B9AFA6') for x, y0, y1 in ((-30, -216, 0), (12, -216, 0), (54, -208, 0), (92, -192, -4), (124, -168, -16)))
    bong_ = n_('M-20,-198 C24,-206 66,-196 100,-172', 7, '#FFFFFF')
    chan = ''.join(p(f'M{x - 11},-14 C{x - 13},4 {x + 13},4 {x + 11},-14Z', '#E6DCD2', 3.4) for x in (-60, -18, 26, 70, 110))
    dau = p('M0,-46 C32,-46 50,-26 50,2 C50,32 28,46 0,46 C-28,46 -50,32 -50,2 C-50,-26 -32,-46 0,-46Z', '#FBF7F0')
    dau += e(-20, -6, 8, 9, '#2FB36A', 3) + e(-20, -5, 3.4, 5, '#17191F', 0) + e(20, -6, 8, 9, '#E8447A', 3) + e(20, -5, 3.4, 5, '#17191F', 0) + n_('M-32,-20 L-12,-16 M32,-20 L12,-16', 4)
    dau += p('M-26,16 Q0,8 26,16 Q22,32 0,32 Q-22,32 -26,16Z', '#7A3038', 3) + p('M-19,14 L-13,42 L-7,13Z M7,13 L13,42 L19,14Z', '#FFFFFF', 2.4)
    reu = ''.join(p(f'M{x - w},4 C{x - w},{-h} {x - w * .4:.0f},{-h - 6} {x - w * .2:.0f},{-h + 4} C{x},{-h - 12} {x + w * .5:.0f},{-h - 6} {x + w * .5:.0f},{-h + 4} C{x + w},{-h} {x + w},4 {x + w},4Z', '#6FA84A', 3) for x, w, h in ((-160, 26, 14), (-112, 30, 18), (-66, 24, 12)))
    return BONG_DAT(160, 10) + chan + p(T_, '#F6F0E8') + G.cat('hq-than', T_, lan_ + bong_, 3.6) + G.dat(-92, -78, 1.06, dau) + reu


def linh_phong():
    """1348: "mấy con ong độc màu vàng ... một con đều lớn vài tấc, trên người phát ra một thứ ánh sáng linh quang nhàn nhạt", bay ra từ hồ lô đỏ. Ba con so le, con chính nhìn thẳng có quầng sáng."""
    con = lambda: bo_bong(ong_chinh('#F6CE3C', '#8A5A14', '#FFFBE6', '#3A2A1E', LONG='#FFF6D0', GAN='#D8BE6A', kim='#5A7A1E'))
    xa = G.dat(-126, -238, .4, con(), -16) + G.dat(128, -262, .36, con(), 14)
    return chop('lp', 0, -160, 150, 150, '#FFE88A', .62, 22) + xa + G.dat(0, -30, .98, con())


def hac_uyen_nghi():
    """1379: Hắc Uyên Phi Nghĩ, "hơn mười vạn phi nghĩ (kiến bay)" tầng một Địa Uyên, không tả thêm. Kiến đen (theo tên), cánh xám khói, mắt đỏ; đứng trên đá đen."""
    s = d.kien({'#C65D33': '#30323C', '#7D321B': '#1D1E26', '#F3CB97': '#5A5E70', '#F0A92B': '#F0483A'}, '#B8BECC', '#7C8498')
    da = p('M-150,6 L-124,-22 L-70,-30 L-20,-16 L40,-28 L104,-22 L146,4 L110,18 L-116,18Z', '#4A4D5A', 3.4) + n_('M-70,-30 L-52,0 M40,-28 L30,2 M104,-22 L88,4', 2.6, '#2E303A')
    return da + G.dat(0, -10, 1.06, bo_bong(sang_vien(s, '#747A8C')))


def kim_minh_nga():
    """1384: Kim Minh Nga, "kim nga", "nga phấn quỷ dị" bao vây, có con to lớn hơn hẳn đồng loại. Ngài vàng kim, phấn vàng mờ, hai con nhỏ phía sau."""
    van = G.p('M36,-166 C56,-206 94,-236 134,-240 C140,-214 134,-186 112,-166 C84,-154 56,-156 36,-166Z', '#FFE27A', 0) + e(100, -198, 14, 14, '#B87A12', 3) + e(100, -198, 6, 6, '#FFF6D0', 0)
    con = lambda: bo_bong(nga('#E2A01E', '#FFF0B8', '#8E5A0E', '#D8342A', van=van))
    phan = nhoe('kmn', e(0, -80, 170, 70, '#FFD84A', 0) + e(-70, -250, 90, 50, '#FFE88A', 0) + e(90, -250, 90, 50, '#FFE88A', 0), .5, 20)
    sao = ''.join(d.sao4(x, y, r, '#FFF6C0') for x, y, r in ((-150, -96, 8), (156, -110, 7), (-92, -34, 6), (84, -26, 8), (4, -330, 7), (-26, -8, 5)))
    return phan + G.dat(-130, -238, .38, con(), -16) + G.dat(132, -244, .36, con(), 16) + G.dat(0, -34, 1, con()) + sao


def phi_nghi_bac():
    """1391: Lôi Lan thả từ ngọc hạp trắng "hơn mười phi nghĩ (kiến bay), ngân quang thiểm động" đi lục soát. Ba kiến bay bạc so le."""
    con = lambda: bo_bong(d.kien({'#C65D33': '#C3CCD8', '#7D321B': '#8593A6', '#F3CB97': '#F2F6FA', '#F0A92B': '#4A9AE0'}, '#F6FAFF', '#C6D8EC'))
    sao = ''.join(d.sao4(x, y, r, '#FFFFFF') for x, y, r in ((-60, -60, 8), (74, -120, 8), (-96, -118, 6), (118, -60, 6), (0, -318, 7)))
    return chop('pnb', 0, -150, 150, 140, '#DCEBFA', .8, 20) + G.dat(-122, -216, .5, con(), -14) + G.dat(126, -232, .46, con(), 12) + G.dat(0, -34, .92, con()) + sao


DS = [('Nhuyễn trùng thú', nhuyen_trung), ('hổ phong', ho_phong), ('Huyền Diễm Nga', huyen_diem_nga), ('Khuê Trùng', khue_trung), ('thiết phong', thiet_phong), ('Tiểu trùng xích hồng', tieu_trung_do),
      ('Huyền Qua Thú', huyen_qua), ('linh phong', linh_phong), ('Hắc Uyên Phi Nghĩ', hac_uyen_nghi), ('Kim Minh Nga', kim_minh_nga), ('phi nghĩ', phi_nghi_bac)]
