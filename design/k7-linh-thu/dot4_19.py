"""Lô 4-19 linh thú đợt 4 (trùng Ma giới, Huyễn Khiếu sa mạc, Hấp Ma Nghĩ, Minh Trùng). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-19.md."""
import dot_bu
from bo4 import *
from thu4 import bong_dat


def _bo18(F, SANG, DM, mat, mom='#4A1A20'):
    """Bọ cánh cứng khung 18 khép mai, đổi màu, bỏ đốm khung."""
    s = G.to(G.doc('18'), {'#E3B23C': F, '#F3D06A': SANG, '#B9822A': DM, '#D8392F': mat, '#F4F6FA': F, '#5A1F1C': mom})
    return G.bo(s, 'rx="3.4" ry="3.4"')


def hac_cot():
    """1967: Hắc Cốt Ma Trùng cỡ ngón cái, "đen như mực", hoa văn trắng hơn nửa lưng tạo hình khô lâu. Bọ đen, đầu lâu trắng trên mai."""
    lau = p('M0,-210 C32,-210 50,-190 48,-164 C47,-150 36,-146 32,-136 L30,-118 L-30,-118 L-32,-136 C-36,-146 -47,-150 -48,-164 C-50,-190 -32,-210 0,-210Z', '#F2F0EA', 3) + d.doi_(G.p('M8,-168 C18,-180 36,-176 36,-162 C34,-150 14,-148 8,-168Z', '#1D1E25', 0)) + G.p('M0,-152 L-6,-140 L6,-140Z', '#1D1E25', 0) + n_('M-16,-134 V-122 M0,-134 V-122 M16,-134 V-122', 3, '#1D1E25')
    s = G.truoc(G.bo(_bo18('#2A2C35', '#454856', '#1D1E25', '#E8443A'), 'M-88,-104 C-86'), '<path d="M-84,-66', f'<g transform="translate(0,-60) scale(.9,.74)">{lau}</g>')
    return G.dat(0, -4, 1.28, d.T(sang_vien(s, '#7A8092')))


def _nghi(ma, F='#7A48B8', S='#B48AE0', DM='#43246E', mat='#F6D83A'):
    """Kiến que nhìn nghiêng quay trái, thân mảnh dài như chiếc đũa, tâm (0,0), rộng ±185, chân chạm y=64."""
    chan = lambda q: n_(q, 9, '#2A2E33') + n_(q, 3.6, DM)
    s = chan('M-70,4 L-44,-30 L-24,62 M-30,4 L10,-26 L34,62 M-92,4 L-112,-26 L-134,62')
    B_ = 'M-20,-6 C30,-16 130,-14 184,2 C130,18 30,18 -20,8Z'
    s += p(B_, F) + G.cat('ng-' + ma, B_, n_('M10,-16 V20 M44,-16 V20 M78,-16 V20 M112,-16 V20 M144,-14 V16', 5, DM) + n_('M-10,-4 C40,-10 110,-10 160,-2', 3, S), 3.4)
    s += p('M-104,-6 C-80,-15 -40,-14 -14,-4 C-14,6 -40,14 -104,8Z', F, 3.4) + n_('M-92,-3 C-70,-8 -50,-8 -30,-4', 3, S)
    s += chan('M-60,8 L-74,-34 L-92,64 M-84,8 L-70,-20 L-54,64')
    s += n_('M-128,-14 C-128,-44 -146,-56 -166,-54 M-116,-16 C-112,-46 -124,-64 -142,-70', 4.4)
    s += p('M-150,12 C-172,10 -182,22 -176,36 C-168,26 -158,24 -146,24Z M-136,16 C-150,22 -152,36 -142,46 C-140,32 -134,28 -124,22Z', DM, 3)
    s += e(-128, 2, 30, 23, F, 3.6) + e(-136, -4, 9, 10, mat, 2.8) + e(-138, -3, 4, 6, '#17191F', 0) + e(-140, -7, 2, 2.6, '#FFFFFF', 0) + n_('M-150,-17 L-126,-15', 4)
    return s


def hap_ma_nghi():
    """1970: Hấp Ma Nghĩ, ma trùng màu tím hình dáng như chiếc đũa, thành đàn. User 2026-12-29: khung kiến, ống hút thay càng và miệng, bụng thuôn dài, cánh dài kiểu chuồn chuồn."""
    def con():
        voi = p('M-7,-178 L7,-178 L3,-124 L0,-112 L-3,-124Z', '#43246E', 3) + n_('M0,-172 L0,-128', 2, '#C6A0EC')
        return _trung_hut('#7A48B8', '#43246E', '#C6A0EC', '#F6D83A', '#8E5CCB', voi)
    return bong_dat(130) + G.dat(-112, -140, .5, con(), -10) + G.dat(112, -140, .5, con(), 10) + G.dat(0, -52, .92, con())


def cu_nghi():
    """1972: Cự Nghĩ biến dị gần một trượng, "xanh ngắt", đôi cánh trong suốt, răng nanh, phun dịch cầu màu tím."""
    s = d.kien({'#C65D33': '#3FA66A', '#7D321B': '#1F6440', '#F3CB97': '#A6E0B4', '#F0A92B': '#F2D23A'}, '#EAF8F4', '#9CCFC4')
    cau = chop('cn-q', 0, -128, 42, 40, '#C48AF0', .8, 8) + e(0, -128, 25, 25, '#8E4AD0') + G.p('M-14,-138 C-10,-148 2,-150 8,-146 C0,-142 -8,-138 -10,-130Z', '#E6CCFF', 0)
    nanh = d.doi_(p('M9,-182 L16,-158 L23,-184Z', '#FFFFFF', 2.6))
    return G.dat(0, 0, 1.2, s + nanh + cau)


def muoi_mau():
    """1974: muỗi hút máu lớn gấp trăm lần muỗi thường. User 2026-12-29: tạo hình như Hấp Ma Nghĩ (khung kiến, ống hút, bụng dài, cánh dài), bụng căng máu đỏ, ống hút dài hơn."""
    voi = p('M-7,-178 L7,-178 L2.6,-96 L0,-82 L-2.6,-96Z', '#4A3E3C', 3) + p('M0,-64 C6,-72 6,-78 0,-88 C-6,-78 -6,-72 0,-64Z', '#C8202A', 2.4)
    return bong_dat(100) + G.dat(0, -56, 1.04, _trung_hut('#7A6A66', '#4A3E3C', '#B8A8A4', '#E8342A', '#C8202A', voi))


def lac_hon():
    """1987: Lạc Hồn Phong, chỉ nhắc tên trong Tam Thiên Ma Hại. User 2026-12-29: mẫu ong đã duyệt, xám tím, mắt trắng đục, xoáy trên trán và bụng, khói hồn quanh thân (theo tên "lạc hồn")."""
    xoay = n_('M2,-88 C-12,-92 -16,-74 -2,-72 C10,-72 12,-86 2,-88 C-20,-96 -30,-66 -6,-60', 3.2, '#E4DCFA')
    s = ong_mau('#8E84B4', '#3E3660', '#E4E0F4', '#E8F6FF', GAN='#A89CD0', LONG='#C8BCEC', kim='#3E3660', tren=xoay)
    khoi = ''.join(e(x, y, r, r * .7, '#B8A8E8', 0) for x, y, r in ((-110, -90, 70), (100, -90, 80), (0, -60, 90), (-60, -250, 60), (110, -230, 60)))
    hon = ''.join(nhoe(f'lh{i}', p('M0,-16 C14,-16 18,0 12,10 C8,18 14,28 24,32 C6,34 -6,26 -8,16 C-18,8 -16,-16 0,-16Z', '#F4F0FF', 0), .85, 1.5) .join((f'<g transform="translate({x},{y})">', '</g>')) for i, (x, y) in enumerate(((-134, -130), (136, -196), (126, -60))))
    return nhoe('lhk', khoi, .5, 18) + hon + G.dat(0, -40, 1.0, s)


def huyet_la():
    """1989: Huyết La Phong, cự phong "đỏ như máu", bằng bàn tay, thành bầy ở sa mạc. Con chính nhìn thẳng, hai con nhỏ phía sau."""
    con = lambda: bo_bong(ong_chinh('#D0202C', '#5A0A12', '#FBDCD8', '#F6D83A', LONG='#F08A80', GAN='#D88A88', kim='#2A0A0E', kim_dai=16))
    return G.dat(-140, -262, .36, con(), -14) + G.dat(140, -276, .34, con(), 14) + G.dat(0, -36, 1.06, con())


def kien_chua():
    """1998: kiến chúa của kiến triều Hấp Ma Nghĩ, kịch độc. Cùng màu tím Hấp Ma Nghĩ, bụng chúa to có khoang, hai kiến que theo hầu (dáng bụng tự chọn theo kiến chúa thật)."""
    s = d.kien({'#C65D33': '#7A48B8', '#7D321B': '#43246E', '#F3CB97': '#C6A0EC', '#F0A92B': '#F6D83A'}, '#E6DAF6', '#A98AD0')
    B_ = 'M0,-150 C70,-150 112,-104 104,-54 C98,-14 54,0 0,0 C-54,0 -98,-14 -104,-54 C-112,-104 -70,-150 0,-150Z'
    bung = p(B_, '#8E5CCB') + G.cat('kc-b', B_, ''.join(n_(f'M-120,{y - 16} Q0,{y + 22} 120,{y - 16}', 9, '#5A348E') for y in (-116, -84, -52, -20)), 3.8)
    i = s.index('/>') + 2
    s = s[:i] + bung + s[i:]
    return G.dat(-128, -14, .4, _nghi('k1')) + G.dat(134, -14, .4, G.dat(0, 0, 1, _nghi('k2')).replace('scale(1)', 'scale(-1,1)')) + G.dat(0, -8, 1.2, s)


def truy_anh():
    """2005: Truy Ảnh Trùng bằng hạt đậu, xanh biếc, thân khi sáng khi mờ. Bọ nhỏ tròn xanh biếc, hai bóng mờ dần kéo sau."""
    con = lambda: bo_bong(d.T(_bo18('#2FAE9A', '#8EE6D2', '#1A6E62', '#F2D23A', '#123E38')))
    mo_ = lambda o, x: f'<g opacity="{o}">{x}</g>'
    return chop('ta', -20, -120, 130, 110, '#8EF0DA', .55, 18) + mo_(.2, G.dat(128, -196, .62, con())) + mo_(.42, G.dat(66, -120, .8, con())) + G.dat(-34, -24, 1.02, con())


def huyet_co():
    """2137: Huyết Cổ Trùng "đỏ như máu", giống ốc sên, trên đầu có bảy tám cái vòi dài ngắn không đều. Bảy vòi mọc từ đỉnh đầu."""
    voi_ = ''
    for x0, x1, x2, y2, w in ((-134, -160, -172, -206, 12), (-124, -146, -156, -258, 13), (-112, -124, -134, -222, 12), (-102, -104, -98, -288, 14), (-92, -84, -70, -228, 12), (-82, -58, -40, -262, 13), (-72, -40, -16, -212, 12)):
        voi_ += thuon((x0, -130), [(x0 + (x0 - x2) * .25, -170, x2 + (x2 - x0) * .35, y2 + 74, x2 - (14 if x2 < -100 else -14), y2)], w + 2, '#E8606A', ngon=.32)
    return BONG_DAT(150, 14) + G.dat(6, 0, 1.04, sen('hc', '#C81E2C', '#F09A96', '#7A0E18', '#F6E04A', voi_, vo=('#8E1420', '#F0606A')))


def hai_dau_minh():
    """2142: quái trùng gần một trượng, thuộc Minh Trùng xám, hai đầu, hai cánh. Theo dáng Minh Trùng đã duyệt, bỏ đôi cánh dưới, hai đầu gắn thẳng vào thân; user 2026-12-29: bốn tai giống hệt nhau và đều lộ."""
    s = D1.minh_trung()
    s = re.sub(r'<g transform="translate\(40,-170\) rotate\(-22\)">.*?</g>', '', s)
    i = [m.start() for m in re.finditer(r'<g transform="translate\(0(?:\.0)?,-214', s)][-1]
    dau = re.sub(r'^<g transform="[^"]*">', '<g>', s[i:])
    dau = re.sub(r'<path d="M34-44C38-66[^>]*/>', '', dau)
    tai = p('M-13,6 C-14,-18 -6,-38 6,-50 C12,-32 16,-12 13,6Z', '#54565E', 3.6)
    cac = ''.join(G.dat(x + k * 26, -250, 1, tai, k * 30) for x in (-54, 54) for k in (-1, 1))
    return s[:i] + cac + ''.join(G.dat(x, -224, .68, dau, g) for x, g in ((54, 8), (-54, -8)))


def _trung_hut(F, DM, S, mat, bung, voi, rau=''):
    """Khung kiến (19) biến thành trùng hút: bỏ càng ngàm và miệng, ống hút mọc từ chỗ miệng, bụng thuôn dài, bốn cánh dài kiểu chuồn chuồn (user 2026-12-29)."""
    s = G.to(G.doc('19'), {'#C65D33': F, '#7D321B': DM, '#F3CB97': S, '#F0A92B': mat})
    s = G.bo(bo_bong(s), 'M8,26 C34,20', 'M-9,12 Q0,19.2')
    s = G.bo(s, 'M0,-120 C30,-120', 'M0,-108 C18,-108', 'M-26,-78', 'M-26,-54')
    B_ = 'M0,-124 C30,-122 42,-96 36,-62 C30,-26 14,10 0,44 C-14,10 -30,-26 -36,-62 C-42,-96 -30,-122 0,-124Z'
    than = p(B_, bung) + G.cat('th-' + bung[1:], B_, ''.join(n_(f'M-50,{y} Q0,{y + 14} 50,{y}', 6, DM) for y in (-92, -68, -44, -20, 2)), 3.8)
    canh = canh_ve(16, -138, 1.34, -20, '#F2F0FA', '#9A90B8') + canh_ve(16, -120, 1.2, 14, '#F2F0FA', '#9A90B8')
    i = s.index('<ellipse cx="0" cy="-128"')
    s = s[:i] + canh + than + s[i:]
    return d.T(s) + rau + voi


DS = [('Hắc Cốt Ma Trùng', hac_cot), ('Hấp Ma Nghĩ', hap_ma_nghi), ('Cự Nghĩ biến dị', cu_nghi), ('muỗi hút máu', muoi_mau), ('Lạc Hồn Phong', lac_hon), ('Huyết La Phong', huyet_la),
      ('kiến chúa', kien_chua), ('Truy Ảnh Trùng', truy_anh), ('Hậu Tuyển Trùng Vương', dot_bu.trung_vuong), ('Huyết Cổ Trùng', huyet_co), ('quái trùng hai đầu', hai_dau_minh)]
