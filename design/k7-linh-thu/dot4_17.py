"""Lô 4-17 linh thú đợt 4 (trùng, ong, bướm, bọ ngựa). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-17.md."""
from bo4 import *


def thanh_trung():
    """1455: "quái trùng giống như con rết nhưng trên lưng lại có một đôi cánh, phần đuôi có một cái móc câu ... lớn độ ba bốn thước, vô cùng dữ tợn", do Thánh Sào của Phù Du Tộc sinh ra. Màu ngà tím (tự chọn)."""
    s = ret('#B79AC4', '#EADDF0', '#6E4C80', '#6E4C80', '#F2C22A', canh=('#F1EAF6',))
    # móc câu mọc từ đốt đuôi, uốn ngược về trước
    moc = thuon((110, -70), [(136, -84, 172, -112, 166, -150), (160, -184, 122, -186, 108, -160)], 22, '#6E4C80', ngon=.04) + n_('M128,-82 C146,-96 158,-118 157,-142', 3, '#B79AC4')
    return bay(G.dat(-6, 0, 1.04, s + moc), 34)


def ngan_quang_sa():
    """1488, 1491: Ngân Quang Sa, linh thú của Ngân Sa cư sĩ, "trời sinh đã có một loại thần thông truy tung thần bí", dẫn đường tìm hải thú. Truyện không tả hình; hiểu "sa" là cá mập (sống ở biển, đánh hơi tìm mồi). Cá mập bạc nhìn chếch, khe mang, răng nhọn, ánh bạc."""
    F, B, DM = '#AEBBCA', '#F2F6FA', '#7C8CA0'
    T_ = 'M-186,-150 C-150,-206 -76,-236 0,-228 C70,-220 122,-196 168,-158 C124,-130 70,-104 6,-96 C-60,-90 -110,-100 -142,-120 C-160,-126 -176,-136 -186,-150Z'
    duoi = p('M150,-162 C166,-196 182,-230 208,-262 C212,-222 204,-192 190,-164 C200,-150 206,-136 206,-112 C184,-122 164,-138 150,-162Z', DM)
    vay = p('M-6,-222 C6,-262 34,-296 74,-312 C70,-278 74,-246 88,-212Z', DM) + p('M60,-108 C72,-88 92,-72 116,-66 C114,-88 108,-106 98,-124Z', DM)
    vay_xa = p('M-70,-104 C-88,-84 -96,-62 -94,-36 C-68,-48 -48,-68 -36,-98Z', DM)
    vay_gan = p('M-34,-122 C-8,-122 8,-108 12,-88 C18,-58 34,-36 60,-20 C16,-14 -22,-40 -40,-84 C-48,-104 -46,-120 -34,-122Z', DM) + n_('M-18,-104 C-8,-76 8,-54 30,-38', 2.8, F)
    bung = G.p('M-190,-146 C-140,-140 -60,-128 20,-138 C80,-146 130,-156 172,-160 L172,-60 L-190,-60Z', B, 0)
    mang = n_('M-62,-176 Q-52,-156 -62,-136 M-46,-178 Q-36,-156 -46,-134 M-30,-178 Q-20,-156 -30,-134', 3.6, DM)
    s = vay_xa + duoi + vay + p(T_, F) + G.cat('nqs', T_, bung + mang + n_('M-120,-206 C-70,-224 -20,-222 30,-214', 6, '#FFFFFF'), 3.6)
    s += p('M-160,-132 C-140,-128 -114,-128 -92,-140 C-96,-120 -124,-110 -142,-120Z', '#5A2A34', 3) + p('M-152,-131 L-147,-121 L-140,-130Z M-134,-129 L-128,-118 L-121,-130Z M-115,-132 L-109,-121 L-103,-136Z', '#FFFFFF', 1.8)
    s += e(-118, -172, 13, 14, '#4A8AD8', 3.2) + e(-120, -171, 6, 8, '#17191F', 0) + e(-123, -177, 3, 3.6, '#FFFFFF', 0) + n_('M-138,-186 L-102,-194', 5.4) + e(-164, -156, 3, 2.4, '#4A5666', 0)
    sao = ''.join(d.sao4(x, y, r) for x, y, r in ((-40, -198, 7), (30, -190, 7), (84, -176, 6), (54, -246, 6), (182, -214, 6)))
    return G.dat(-10, -26, .94, s + sao)


def phi_nghi_pha_le():
    """1514: khôi lỗi thú của Giác Xi Tộc "giống phi nghĩ ... toàn thân trắng noãn không tỳ vết, phảng phất như chỉ dùng tinh thạch luyện chế thành"; phun lục vụ (DB). Tinh thạch trắng cắt mặt, cánh tinh thạch; mắt và khớp neon (quy tắc khôi lỗi), không phủ đồng vì truyện tả trắng không tỳ vết."""
    s = d.kien({'#C65D33': '#E9F0F3', '#7D321B': '#B4C4CC', '#F3CB97': '#FFFFFF', '#F0A92B': d.NEON}, '#F7FCFF', '#CFE2EC')
    mat_cat = n_('M0,-238 L-13,-222 L0,-206 L13,-222 L0,-238 M0,-206 L0,-190 M-34,-190 L-20,-178 M34,-190 L20,-178', 2.4, '#A8BCC8') + n_('M-30,-96 L-12,-72 L-26,-40 M30,-96 L12,-72 L26,-40 M-12,-72 L12,-72', 2.4, '#A8BCC8')
    vu = khoi_mieng('pnp', 0, -166, '#7ED27A', 1.0, .72)
    s = s[:s.rindex('</g>')] + mat_cat + d.cham_neon(0, -128, 5.5) + d.cham_neon(0, -98, 4) + '</g>'
    return G.dat(0, 0, 1.12, s + vu)


def trung_viet_tong():
    """1554: "quái trùng mập mạp, trên thân có vô số ngân điểm. Thân thể nó cực giống con tằm nhưng đỉnh đầu lại sinh ra một bộ mặt quỷ dị, liên tục chớp động". Tằm mập nâu tím, chấm bạc, mặt quỷ nhỏ lồi trên đỉnh đầu."""
    import random
    r_ = random.Random(7)
    diem = ''
    for x, y, r in ((168, -62, 22), (140, -38, 30), (98, -34, 36), (48, -38, 40), (-4, -46, 43), (-46, -78, 45)):
        for g in (200, 245, 290, 335, 20):
            import math
            rr = r * r_.uniform(.45, .72); a = math.radians(g + r_.uniform(-12, 12))
            diem += e(round(x + rr * math.cos(a), 1), round(y + rr * math.sin(a), 1), 3.4, 3.4, '#EEF3F8', 0)
    quy = p('M0,-40 C28,-40 44,-22 42,2 C40,22 26,28 18,40 C10,48 -10,48 -18,40 C-26,28 -40,22 -42,2 C-44,-22 -28,-40 0,-40Z', '#D9E6D2', 3.6)
    quy += d.doi_(p('M8,-8 C14,-20 30,-20 34,-10 C30,4 14,6 8,-8Z', '#1D2A24', 2.6) + e(20, -8, 4, 4.6, '#7CF07A', 0) + n_('M10,-24 L32,-28', 3.4, '#5A6E5A')) + p('M-20,16 Q0,8 20,16 Q14,34 0,34 Q-14,34 -20,16Z', '#1D2A24', 2.8) + p('M-13,14 L-9,23 L-5,13Z M5,13 L9,23 L13,14Z', '#FFFFFF', 1.4) + e(-3, 4, 1.8, 3, '#5A6E5A', 0) + e(3, 4, 1.8, 3, '#5A6E5A', 0)
    s = tam('#7E6A86', '#A28EAA', '#54445C', '#F2C83A', van=diem, rau=False)
    i = s.rindex('<g transform="translate(-62,-186)')
    s = s[:i] + G.dat(-62, -280, 1, quy) + s[i:]
    return nhoe('tvt', e(-62, -288, 62, 58, '#8CF08A', 0), .5, 12) + s


def thanh_phong():
    """1579: ma phong "thanh phong dài vài thước, trên người ẩn hiện có lôi quang chớp động", đi cùng ma ưng, biết nói. Ong bắp cày xanh nhìn nghiêng, tia sét bám thân (dáng tia đã chốt)."""
    s = ong_ben('thp', '#3FA58A', '#17463E', '#D9F2E6', '#F2D23A', GAN='#7FB8A4', kim='#17463E', kim_dai=36, LONG='#BFE8D2')
    return G.dat(-6, -170, 1.18, s + tia_set(((-24, 6, .4, 24), (74, -34, .42, -20), (110, 58, .38, 60))))


def viem_diep():
    """1601: Man hoang viêm điệp, "con bướm lửa" sống ở "chỗ sâu nham thạch trong lòng đất". Bướm đỏ cam, viền cánh sẫm như than, gân dung nham, aura một ngọn lửa lớn."""
    van = G.p('M34,-164 C54,-206 94,-234 132,-238 C138,-212 132,-186 110,-168 C84,-156 56,-154 34,-164Z', '#F2752A', 0) + G.p('M46,-170 C66,-198 92,-216 118,-220 C120,-202 114,-188 100,-178 C80,-168 62,-166 46,-170Z', '#FFC84A', 0) + G.p('M38,-138 C62,-138 96,-126 108,-104 C102,-84 84,-78 68,-84 C50,-96 40,-116 38,-138Z', '#F2752A', 0) + G.p('M52,-128 C70,-126 88,-116 94,-104 C88,-94 78,-92 70,-96 C60,-104 54,-116 52,-128Z', '#FFC84A', 0)
    return chop('vd2', 0, -14, 84, 26, '#FFD0A0', .7, 9) + aura_ngon('vd', 0, -10, 1.12, .98) + G.dat(0, -44, 1.12, bo_bong(nga('#5A1E18', '#F29A3A', '#3A1210', '#FFF0B0', van=van)))


def hoa_huyet_diep():
    """1628 (cùng đàn 1627): lục điệp cỡ nắm tay, dữ tợn, đàn bay thành lục vân, vỗ cánh ra độc phong; "sau khi cắn nuốt ngân trùng thì ngoài thân hiện lên một vài chấm đỏ". Bướm lục chấm đỏ máu, răng nanh, mây lục mờ; hai con nhỏ phía sau."""
    van = G.p('M36,-166 C56,-206 94,-236 134,-240 C140,-214 134,-186 112,-166 C84,-154 56,-156 36,-166Z', '#6FD05A', 0) + ''.join(e(x, y, r, r, '#D8202A', 0) for x, y, r in ((74, -186, 6), (100, -204, 9), (110, -178, 5), (62, -112, 6), (88, -100, 9), (102, -124, 5)))
    nanh = p('M-9,-160 L-6,-147 L-2,-160Z M2,-160 L6,-147 L9,-160Z', '#FFFFFF', 2)
    con = lambda: bo_bong(nga('#2E8E3E', '#BFE89A', '#154A22', '#E8242A', van=van, them=nanh))
    s = con()
    s = G.bo(s, 'cx="100" cy="-196"', 'cx="92" cy="-98"')
    may_ = ''.join(e(x, y, a, b, '#6FC85A', 0) for x, y, a, b in ((-110, -90, 70, 50), (0, -50, 100, 50), (110, -90, 70, 50), (-100, -250, 70, 46), (100, -250, 70, 46), (0, -290, 80, 40)))
    return nhoe('hhd', may_, .46, 18) + G.dat(-128, -238, .4, s, -14) + G.dat(130, -250, .36, s, 14) + G.dat(0, -36, 1, s)


def ngan_trung():
    """1627-1628: "ngân sắc phi trùng", đàn thành ngân triều, thân cứng, "răng của chúng có thể dễ dàng xé rách bảo vật". Trùng bạc giáp trơn, miệng răng cưa, cánh trong; đàn phía sau lượn thành dòng."""
    dan = ''.join(trung_nho('#C9D2DE', '#7E8CA0', '#F4F8FC', '#E03A3A', x, y, k, r) for x, y, k, r in ((-172, -300, .3, -20), (-124, -326, .34, -8), (-70, -340, .36, 6), (-14, -338, .34, -6), (42, -326, .36, 12), (98, -304, .34, 20), (146, -270, .32, 28), (174, -224, .28, 36), (-150, -254, .28, -28)))
    F, DM = '#CCD5E0', '#7E8CA0'
    canh = d.hai_canh(24, -140, 1.2, -34, '#F6FAFE', '#C8D8E8', .88) + d.hai_canh(26, -124, 1.0, 0, '#F6FAFE', '#C8D8E8', .88)
    chan = d.doi_(''.join(n_(D_, 12, '#2A2E33') + n_(D_, 5, DM) for D_ in ('M34,-96 L76,-104 L100,-70', 'M34,-74 L74,-70 L90,-32', 'M28,-54 L58,-38 L64,-4')))
    bung = 'M0,-150 C40,-150 52,-112 44,-72 C36,-36 14,-14 0,-4 C-14,-14 -36,-36 -44,-72 C-52,-112 -40,-150 0,-150Z'
    than = p(bung, F) + G.cat('nst', bung, n_('M-60,-104 Q0,-88 60,-104 M-60,-76 Q0,-58 60,-76 M-60,-48 Q0,-30 60,-48', 4, DM) + n_('M-28,-134 C-38,-112 -36,-84 -28,-62', 7, '#FFFFFF'), 3.6)
    dau = p('M0,-54 C38,-54 64,-34 62,-2 C60,30 34,46 0,46 C-34,46 -60,30 -62,-2 C-64,-34 -38,-54 0,-54Z', F) + n_('M-40,-34 C-28,-44 -14,-47 0,-47', 5, '#FFFFFF')
    dau += d.doi_(e(29, -12, 13, 14, '#E03A3A', 3.4) + e(28, -11, 5, 8, '#17191F', 0) + e(24, -17, 3, 3.6, '#FFFFFF', 0) + n_('M12,-32 L46,-36', 5.6) + n_('M18,-52 C22,-74 38,-84 56,-82', 9, '#2A2E33') + n_('M18,-52 C22,-74 38,-84 56,-82', 3.2, DM))
    dau += p('M-40,12 Q0,4 40,12 C38,38 18,44 0,44 C-18,44 -38,38 -40,12Z', '#3A2A34', 3.2) + p('M-37,12 L-29,27 L-20,10 L-10,27 L0,9 L10,27 L20,10 L29,27 L37,12 Q0,4 -37,12Z', '#FFFFFF', 2) + p('M-26,36 L-18,25 L-10,40 L0,26 L10,40 L18,25 L26,36 Q0,48 -26,36Z', '#FFFFFF', 2)
    return dan + G.dat(0, -10, .96, canh + chan + than + G.dat(0, -176, 1, dau))


def duong_lang_xe():
    """1679: "sáu con quái thú Đường Lang to lớn để kéo xe", phi xa màu bạc hình chữ nhật hoa văn tinh xảo của Thiên Vân tộc. Bọ ngựa xanh có cánh, đai kéo bạc quàng ngực, cương vắt ra sau; một con phía sau so le."""
    canh = canh_ve(16, -140, 1.05, -28, '#E4F2D6', '#8FB070') + canh_ve(16, -128, .92, 4, '#E4F2D6', '#8FB070')
    dai = p('M-23,-140 C-10,-128 10,-128 23,-140 L25,-127 C12,-114 -12,-114 -25,-127Z', '#D5DCE6', 3) + e(0, -122, 6, 6, '#F2D26A', 2.6) + n_('M-16,-132 Q0,-121 16,-132', 1.8, '#8E9AAE')
    con = lambda: ngua('#7FA84A', '#4A6E2C', '#DCE8AE', '#F0A92B', canh=canh, them=dai)
    return G.dat(-150, -214, .42, bo_bong(con())) + G.dat(34, 0, 1.08, con())


def huyet_sac_doc_phong():
    """1715: Huyết Sắc Độc Phong, ba bốn trăm con thả từ túi da đỏ máu, tụ thành đoàn huyết vân. Ong đỏ máu nhìn nghiêng (khác đàn ong đỏ 2095 nhìn thẳng), huyết vân mờ, ba con nhỏ."""
    con = lambda ma: ong_ben(ma, '#C4202A', '#4A0A10', '#F6D4D2', '#F2E04A', GAN='#D89A9A', kim='#7ED23A', kim_dai=36)
    van = ''.join(e(x, y, a, b, '#C8323A', 0) for x, y, a, b in ((-110, -130, 80, 60), (0, -90, 110, 56), (110, -130, 80, 60), (-80, -270, 80, 54), (80, -270, 84, 54), (0, -200, 120, 90)))
    return nhoe('hsp', van, .42, 20) + G.dat(-166, -322, .28, con('h1'), 6) + G.dat(40, -34, .26, con('h2'), -10) + G.dat(-134, -66, .24, con('h3')) + G.dat(-4, -182, 1.0, con('h4'))


def hoa_trung():
    """1734: "một loại Hỏa trùng sống ở trong dung nham", cả đời chỉ nhả ra một sợi Tinh Viêm Ti. Sâu đỏ than có ngấn đốt sáng như dung nham, nhả một sợi tơ lửa, bò trên vũng dung nham."""
    ng = ''.join(n_(f'M{x},{y - r + 4} Q{x + 13},{y} {x},{y + r - 6}', 6, '#FFB43A') for x, y, r in ((140, -38, 30), (98, -34, 36), (48, -38, 40), (-4, -46, 43)))
    q = 'M-62,-150 C-92,-130 -120,-146 -136,-116 C-152,-88 -190,-104 -188,-70 C-186,-44 -150,-58 -152,-34'
    to_ = n_(q, 7.5, '#D8481E') + n_(q, 3.6, '#FFE27A')
    s = bo_bong(tam('#8E2A1E', '#D8502A', '#4A1410', '#FFE04A', van=ng, them=to_))
    dung = p('M-196,4 C-176,-16 -128,-10 -96,-18 C-50,-28 0,-12 50,-20 C100,-28 160,-20 196,-2 C206,14 150,24 90,22 C20,28 -80,28 -140,20 C-180,18 -204,14 -196,4Z', '#F2702A', 3.4) + n_('M-150,4 C-110,-6 -70,2 -30,0 M20,6 C60,-2 110,6 150,0', 5, '#FFD25A') + n_('M-90,14 C-60,8 -30,16 0,12', 4, '#FFD25A')
    return nhoe('hot', e(0, -20, 200, 60, '#FF9A4A', 0), .5, 18) + G.dat(0, -4, 1, s) + dung


DS = [('Thánh trùng', thanh_trung), ('Ngân quang sa', ngan_quang_sa), ('khôi lỗi phi nghĩ pha lê', phi_nghi_pha_le), ('quái trùng của Việt Tông', trung_viet_tong), ('thanh phong', thanh_phong), ('Man hoang viêm điệp', viem_diep),
      ('Hoá Huyết Điệp', hoa_huyet_diep), ('ngân sắc phi trùng', ngan_trung), ('Đường Lang', duong_lang_xe), ('Huyết Sắc Độc Phong', huyet_sac_doc_phong), ('Hỏa trùng', hoa_trung)]
