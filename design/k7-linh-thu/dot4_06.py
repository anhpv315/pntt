"""Lô 4-06 linh thú đợt 4. Số trong docstring là seq chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-06.md."""
from bo4 import *


def nhan_dien_giao():
    """1538-1539: Nhân Diện Giao, một trong bát đại kỳ thú (thú mang huyết mạch có vảy bạc ở mũi, tai). Thân giao vảy bạc, mặt người (khung mặt nhân vật), vảy bạc nhỏ trên mũi, tai vây; sừng ngắn (tự chọn)."""
    s = d.giao_('#7E8A98', MUC='#BAC4D0', MUC2='#8E9AA8', MUC3='#6E7A88', BUNG='#F2F5F8', VAN='#A6B0BC', LUC='#8A5CC0')
    i = s.index('<g transform="translate(0,-254)')
    DA = '#F3E2D6'
    vay = ''.join(G.e(x, y, 4.4, 3.6, '#C9D2DC', 1.8) for x, y in ((-6, 28), (6, 28), (0, 21), (-58, 40), (-66, 32), (58, 40), (66, 32)))
    tai = d.doi_(G.p('M70,2 C86,-14 102,-18 116,-14 C108,-4 110,4 118,12 C107,14 104,22 107,32 C93,33 80,30 70,24Z', '#8E9AA8', 2.6))
    sung = G.p('M-12,-88 C-12,-120 -4,-146 4,-164 C12,-140 14,-116 12,-88 Q0,-82 -12,-88Z', '#E9E2CC', d.VD) + G.n_('M-10,-108 Q0,-103 11,-108 M-7,-126 Q2,-122 10,-126', 3.6, '#B5AA88')
    # user 2026-12-27: đầu lấy từ nhân vật k6 (Bạch Giao), tóc bạc; giữ vảy bạc mũi, tai vây và sừng
    return s[:i] + G.dat(0, -262, 1, tai) + dau_k6('Bạch Giao', 0, -262, 82, manh=True, da=DA, toc='#A9B4C4') + G.dat(0, -262, 1, vay) + G.dat(0, -291, .58, sung)


def tan_nhan_linh_thu():
    """1562: vật bên trong tàn nhận tím giống như giao mà không phải là giao, giống như phượng mà không phải là phượng, "có cái cánh thật lớn, thân hình cực giống giao long nhưng trên đôi cánh lại không có một sợi lông chim nào, mặt ngoài bị lớp vảy màu tím bao trùm", hai đôi cánh một lớn một nhỏ; DB: sừng vàng ở mũi."""
    s = d.giao_('#5A3A8A', MUC='#8A62C0', MUC2='#6E489E', MUC3='#4E3078', BUNG='#EFE4F8', VAN='#B79AD8', LUC='#F2C23A')
    s = re.sub(r'<path d="M0 446L32 410C27 352[^>]*/>', '', s)
    s = re.sub(r'<path d="M-(?:13 356Q0 364 13 356|9 306Q0 313 9 306)[^>]*/>', '', s)
    C = 'M40,-140 C64,-186 96,-222 134,-240 C158,-214 180,-172 186,-128 C170,-138 156,-138 146,-124 C136,-136 120,-134 112,-118 C100,-128 84,-124 74,-108Z'
    vay = n_(''.join(f'M{x - 8},{y} Q{x},{y + 10} {x + 8},{y} ' for i, y in enumerate(range(-232, -110, 11)) for x in range(44 + (8 if i % 2 else 0), 190, 16)), 2.4, '#6E489E')
    c = lambda n: G.cat(f'tn{n}', C, G.p(C, '#A884D8', 0) + vay, 3.6)
    s = giao_canh(s, c(1), .82, (44, -104), (20, -104))
    s = giao_canh(s, c(2), 1.34, (40, -134), (16, -134))
    sung = p('M-8,2 C-9,-12 -3,-30 6,-42 C10,-28 11,-12 8,2 Q0,7 -8,2Z', '#F2C23A', 3.2) + n_('M-7,-8 Q0,-4 8,-8 M-4,-19 Q2,-16 9,-20', 2, '#B8860F')
    return bay(s + G.dat(0, -236, 1, sung), 26, .88)


def hac_quang_quai():
    """1571: quái vật dài hơn nghìn trượng, "toàn thân đều do hắc quang tạo thành", hơn mười đạo hắc điện như "xúc tu thô to của một con bạch tuộc"; DB: mặt trắng một trượng ở giữa. Khối hắc quang mờ mép, mười một xúc tu điện đen, mặt trắng nhỏ giữa thân; lơ lửng."""
    import math
    D_ = '#1E1C28'
    vt = ''
    for i, (g, L, u) in enumerate(((-172, 150, 26), (-150, 176, -24), (-126, 150, 22), (-104, 182, -20), (-80, 166, 20), (-56, 184, -22), (-32, 152, 24), (-8, 164, -22), (24, 128, 20), (156, 132, -20), (92, 96, 16))):
        c, s_ = math.cos(math.radians(g)), math.sin(math.radians(g))
        P = lambda r, l: (r * c - l * s_, -170 + r * s_ * .92 + l * c)
        a, b_, c2, d2, e2, f2 = P(L * .3, u), P(L * .45, u), P(L * .6, 0), P(L * .72, -u), P(L * .86, -u), P(L, -u * .2)
        vt += thuon(P(20, 0), [(*a, *b_, *c2), (*d2, *e2, *f2)], 44, D_, 0, .1)
        z = [P(L * .34, u * .5 + 5), P(L * .5, u * .3 - 6), P(L * .64, -u * .2 + 6), P(L * .8, -u * .8 - 4), P(L * .95, -u * .3)]
        vt += G.n_('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in z), 2.6, '#B9A6F0')
    than = 'M-78,-176 C-84,-232 -36,-256 4,-250 C52,-252 86,-220 80,-170 C90,-116 70,-60 40,-36 C60,-44 70,-34 66,-18 C44,-22 20,-6 -8,-10 C-46,-18 -74,-70 -78,-176Z'
    mat_ = G.p('M0,-222 C24,-222 40,-204 39,-180 C38,-154 18,-136 0,-132 C-18,-136 -38,-154 -39,-180 C-40,-204 -24,-222 0,-222Z', '#F6F4F0', 3) + d.doi_(G.p('M8,-184 C16,-194 28,-192 32,-182 C24,-176 14,-176 8,-184Z', '#1E1C28', 0)) + n_('M-10,-152 Q0,-157 10,-152', 3)
    set_ = G.n_('M-56,-110 L-34,-98 L-44,-84 L-20,-66 M52,-116 L34,-96 L46,-82 L24,-58 M-6,-112 L6,-96 L-6,-82', 2.8, '#B9A6F0')
    return G.dat(0, -10, 1, nhoe('hq-1', vt + G.p(than, D_, 0), .55, 7) + vt + G.p(than, D_, 0) + set_ + mat_)


def uyen_mang():
    """1580: Uyên mãng, "ma thú thân thể cực giống sói nhưng trên cổ lại có một cái đầu mãng xà". Thân sói xám đen khung 01, đuôi xù, cổ và đầu mãng xanh đen vảy; lưỡi thè."""
    F, NG = '#56704E', '#34472F'
    dau = d.doi_('') + dau_ran(F, '#D6DCB2', NG, '#F2A02E')
    co = p('M-46,-96 C-58,-130 -54,-170 -44,-196 L44,-196 C54,-170 58,-130 46,-96 Q0,-80 -46,-96Z', F, 3.6) + n_(''.join(f'M{x - 11},{y} Q{x},{y + 11} {x + 11},{y} ' for i, y in enumerate((-134, -120, -106)) for x in range(-33 + (11 if i % 2 else 0), 40, 22)), 2.8, NG)
    long_ = p('M-58,-108 L-44,-92 L-36,-78 L-20,-90 L-8,-72 L6,-88 L20,-72 L32,-90 L46,-80 L58,-108 C40,-92 -40,-92 -58,-108Z', '#6A6E7A', 3.4)
    return thu(('#565A66', '#3B3E48', '#565A66'), dau, 'um', k_dau=.92, y_dau=-196, duoi=d.duoi_bong('#565A66', '#3B3E48'), tren_than=co + long_, bo_nguc=True)


def bach_xa_khoi_loi():
    """1594: Thông linh khôi lỗi "Oa oa" hoá thành một con bạch xà màu trắng dài hơn một thước, trôi nổi trước người hắn. Dáng khôi lỗi mãng (đốt ghép, neon) nền bạc trắng sỉn, nhỏ, lơ lửng."""
    b = d.XANH_DONG
    s = d.khoi_loi_mang()
    for k, m in ((b['sang'], '#E9E7E0'), (b['vua'], '#D2D0C8'), (b['dam'], '#B4B2AA'), (b['sam'], '#7E7F80'), (b['vien'], '#C9B98E')):
        s = s.replace(k, m)
    return bay(s, 46, .74)


def thanh_da_mang():
    """1616: Thanh Dạ mãng, cự mãng "lân phiến màu xanh", "cái lưỡi màu tím phun ra thụt vào không ngừng", sống về đêm. Vảy xanh đậm chồng hàng, mắt sáng, lưỡi tím."""
    s = d.thoi(ran_mau('#2F7A5E', '#CFE6D4', '#1B4E3C', '#D8F26A', v='#1B4E3D'), '#1B4E3D', VAY_CUNG('#1B4E3C'))
    return s.replace('#C8414B', '#8A3FC0')


def ngoc_thu():
    """1618: ngọc bội hoá thành "một con ngọc thử trắng noãn chừng dài hơn một trượng", toàn thân nổi "bạch quang nhàn nhạt". Chuột thân khung 01 màu bạch ngọc, vệt sáng của ngọc, quầng trắng."""
    dau = dau_chuot('#F1F5EC', '#FFFFFF', '#6E9A7A', '#D3E2CC')
    vet = n_('M66,-140 C90,-150 112,-146 124,-132 M78,-126 C92,-131 104,-129 112,-121 M-34,-60 L-34,-30', 4, '#FFFFFF') + n_('M34,-104 C46,-96 58,-94 70,-96', 3, '#C3D6BE')
    s = thu(('#E6EEDF', '#BFD0BA', '#FAFCF6'), dau, 'nt', k_dau=1.02, y_dau=-160, tren_than=vet, bo_nguc=True)
    return d.quang(s, '#FFFFFF', ((40, .35), (22, .6))) + s


def cuu_muc_kinh():
    """1626: Cửu Mục Thánh Kình của Hải Vương Tộc (chỉ có tên): kình chín mắt. Cá voi mẫu xanh thẫm (user 2026-12-29), chín mắt nằm gọn trong mặt nhỏ dần lên trên; lơ lửng như đang bơi."""
    import to_cu_kinh as C
    mt = lambda x, y, r: C.tai(x, y, e(0, 0, r, r * 1.08, '#F2D24A', 3) + e(0, 1, r * .42, r * .62, '#17191F', 0) + e(-r * .3, -r * .4, r * .24, r * .28, '#FFFFFF', 0))
    m = ''.join(mt(290 + k * a, y, r) for k in (-1, 1) for a, y, r in ((108, 452, 15), (74, 376, 11), (42, 312, 8))) + mt(290, 446, 10) + mt(290, 390, 9) + mt(290, 340, 7.5)
    return bay(C.kinh('#2F5E86', '#DCE9F0', '#1F4262', '', vay=False, mat_rieng=m), 24)


def ran_moi_sau_chan():
    """1659: "một con quái thú giống như rắn mối toàn thân vàng sẫm ... có sáu chân, trên lưng có hai đôi cánh thịt thật lớn". Thân rắn mối mập, ba chân gần ba chân xa, bốn cánh màng.
    User 2026-12-29: hai đôi cánh sát nhau, gốc nằm trong thân, đôi trước đè đôi sau; cánh phía xa sẫm hơn để không lẫn."""
    F, DM = '#C8962E', '#8E6618'
    c, cx = canh_thit('#D8A07A', '#A8704E'), canh_thit('#B47E5C', '#8A563A')
    xa = canh_o(cx, 46, -112, .74, goc=-8) + canh_o(cx, -14, -108, .84, goc=-20)
    gan = canh_o(c, 42, -92, .72, goc=28) + canh_o(c, -8, -96, .96, goc=2)
    dau = dau_ran(F, '#F4E2A8', DM, '#5AB83A').replace('#C8414B', '#D8606A')
    return ran_chan('rm6', F, '#F4E2A8', DM, '#5AB83A', DM, chan_x=(-56, 18, 92), chan_xa=(-28, 48, 122), xa=xa, gan=gan, dau=dau)


def di_thu_dau_tru():
    """1664: "một con quái thú đầu trư nhưng thân thể lại không giống trư. Ngoại trừ phần đầu trắng như tuyết, thân hình lam mang chói mắt", quá mười trượng. Thân thú khung 01 lam sáng, đầu heo trắng, quầng lam."""
    dau = dau_heo('#FBFCFE', '#F2C9C4', '#2E6EC8', '#F6F1DE', 1.1, '#EDF1F6')
    van = n_('M60,-150 C84,-140 104,-138 126,-146 M56,-126 C84,-114 110,-114 134,-124 M62,-102 C84,-94 104,-94 122,-100', 3.6, '#A9DBFF')
    s = thu(('#3E8EE0', '#2A66B0', '#8FC4F6'), dau, 'dtt', k_dau=1.04, y_dau=-166, tren_than=van, bo_nguc=True)
    return d.quang(s, '#5AB4FF', ((34, .22), (16, .42))) + s


def pha_hu_linh_xa():
    """1673: "một con kim mãng có hai cánh ... trong miệng còn tiếp tục phun ra từng đoàn quang diễm", thân cực rắn, xuyên phá hư không. Mãng vàng kim vảy thoi, cánh màng vàng, quang diễm vàng nhạt mờ dưới miệng; bay."""
    s = G.bo(ran_mau('#E8B62E', '#FFF2C0', '#A87A12', '#3E8FD0', v='#B8860F'), 'M0 56V82')
    s = chen_sau_duoi(s, gan_canh(d.mot_canh('#A87A12', '#FFDF7A'), 1.16, (42, -136), (16, -136)))
    return bay(s + khoi_mieng('phx-q', 0, -196, '#FFF0A0', 1.15, .85), 26, .92)


def khong_tuoc_trang():
    """1717: tám con "Khổng Tước màu trắng như tuyết lớn hơn mười trượng" kéo thú xa của Thánh Hoàng. Một con đại diện, khung 08 trắng tuyết, mắt lông đuôi xanh băng nhạt."""
    return d.T(G.to(G.doc('08'), {'#EBBB45': '#F1F4F8', '#3FA088': '#DDE6EF', '#2E86AB': '#FBFCFE', '#1C5575': '#A9BFD2', '#F0A92B': '#E8B84A'}))


def kim_giao_thanh_hoang():
    """1728: "một con Giao Long ánh vàng rực rỡ, trên đầu có một chiếc sừng màu bạc dài tới hơn mười trượng", thú cưỡi của Thiên Nguyên Thánh Hoàng. Giao vàng kim, sừng bạc dài hơn thường, quầng vàng."""
    s = d.giao_('#C08A14', MUC='#F6CE4E', MUC2='#D8A428', MUC3='#A87A14', BUNG='#FFF8DC', VAN='#E0BC5A', LUC='#D8432E')
    s = s.replace('#666D7E', '#DDE4EC').replace('#A6ABBE', '#8E9AAA')
    s = re.sub(r'(<path d="M0 446L32 410C27 352[^>]*/>)', r'<g transform="translate(0,446) scale(1.1,1.3) translate(0,-446)">\1</g>', s)
    return G.dat(-14, 0, .84, d.quang(s, '#FFD84A', ((28, .25), (12, .4))).replace('y="-480"', 'y="-520"').replace('height="482"', 'height="522"') + s)


DS = [('Nhân Diện Giao', nhan_dien_giao), ('Linh thú trong tàn nhận', tan_nhan_linh_thu), ('quái vật hắc quang', hac_quang_quai), ('Uyên mãng (thân sói)', uyen_mang), ('khôi lỗi bạch xà', bach_xa_khoi_loi),
      ('Thanh Dạ mãng', thanh_da_mang), ('ngọc thử', ngoc_thu), ('Cửu Mục Thánh Kình', cuu_muc_kinh), ('rắn mối sáu chân', ran_moi_sau_chan), ('dị thú đầu trư thân lam', di_thu_dau_tru),
      ('Phá hư linh xà', pha_hu_linh_xa), ('Khổng Tước trắng', khong_tuoc_trang), ('Kim Giao (Thánh Hoàng)', kim_giao_thanh_hoang)]
