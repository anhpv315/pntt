"""Lô 4-36: Phong Hỏa Thú, Kinh Không Ma, quỷ vật và khôi lỗi ở Minh Hà (1405-1419)."""
from dot4 import aura_ngon, thuon
from thu7 import *


def phong_hoa_thu():
    """1405: cổ thú tinh thông phong hỏa, ngủ ở nơi âm hàn; da "phát ra ánh bạc chói mắt", có "những hoa văn lớn nhỏ". Truyện không tả hình: thú bốn chân tự chọn. Hoa văn cổ trên thân, chân."""
    s = soi('#CBD2DC', '#8D97A6', '#F0F3F7', '#F0802A')
    hv = G.dat(-29, -54, .5, HV.moc_s(), -10) + G.dat(58, -52, .5, HV.moc_s(), 10) + G.dat(86, -112, .66, HV.moc_s(), 80) + G.dat(132, -126, .5, HV.moc_s(), 60)
    s = tren_minh(s, hv)
    a, b = gio_quanh([(14, -66, 186, 32, -30, 215, 22, -8)])
    return aura_ngon(ma('ph'), 20, -4, .92, .86) + a + s + b


def kinh_khong():
    """1412: "ngân sắc đầu lâu", trán có "một vệt dài màu xanh, miệng rất rộng, răng nhỏ nhưng lại cực kỳ sắc bén", mắt "hai hố đen sâu thẳm", chỉ có đầu, "đôi tay mọc ra từ hai lỗ tai", tay đầy lông bạc. Lơ lửng trong hư không."""
    B, DM = '#D3D9E1', '#97A1B0'
    tay = d.ong('M112,-196 C168,-214 188,-170 176,-122 C172,-100 164,-86 158,-74', 32, B)
    long_ = n_('M140,-198 l10,-10 M160,-190 l13,-6 M172,-170 l13,0 M176,-148 l13,4 M172,-126 l12,6 M166,-104 l11,7', 3.4, DM) + n_('M150,-176 l8,8 M160,-150 l6,9 M158,-126 l5,9', 3, DM)
    ban = e(152, -62, 24, 22, B, 3.6) + ''.join(G.dat(152 + x, -48, 1, d.ong('M0,0 L0,20', 11, B) + p('M-5,22 L1,44 L6,22Z', '#5E6776', 2.4), g) for x, g in ((-17, 14), (-1, 2), (14, -10)))
    DA_ = 'M-122,-186 C-126,-270 -66,-316 0,-316 C66,-316 126,-270 122,-186 C122,-140 106,-104 78,-70 C50,-46 -50,-46 -78,-70 C-106,-104 -122,-140 -122,-186Z'
    m = d.doi_(p('M18,-190 C24,-232 88,-236 98,-196 C96,-152 34,-146 18,-190Z', '#14151B', 3.6)) + p('M0,-172 L-11,-148 L11,-148Z', '#14151B', 0)
    m += p('M-7,-306 C-2,-280 -12,-262 -4,-228 L5,-228 C10,-256 3,-280 8,-306Z', '#2FA88E', 3)
    MI = 'M-92,-128 Q0,-104 92,-128 C84,-84 44,-64 0,-64 C-44,-64 -84,-84 -92,-128Z'
    rang_ = ''.join(p(f'M{x - 6},-134 L{x},{-103 + abs(x) * -.08:.0f} L{x + 6},-134Z', '#FFFFFF', 2) for x in range(-84, 85, 12)) + ''.join(p(f'M{x - 6},-58 L{x},{-82 - abs(x) * .06:.0f} L{x + 6},-58Z', '#FFFFFF', 2) for x in range(-72, 73, 12))
    m += p(MI, '#2A1418', 3.8) + G.cat(ma('kk'), MI, rang_, 3.8) + n_('M-108,-226 L-88,-244 M96,-250 L84,-236 L92,-222', 3, DM)
    return d.doi_(tay + long_ + ban) + p(DA_, B, 3.8) + m


def kim_chuc():
    """1413: kim chúc khôi lỗi của huyết bào nhân "hóa thành thiết khôi lỗi thân cao hơn mười trượng, trong tay cầm quang nhận". Đồng sỉn ngả màu sắt, lưỡi quang nhận sáng."""
    b = dict(sam='#33332F', dam='#58574F', vua='#74726A', sang='#94917F', vien='#B79C5E')
    dao = d.gay(84, -34, 84, -84, 9, b['dam']) + p('M66,-86 L102,-86 L98,-78 L70,-78Z', b['vien'], 3) + nhoe(ma('kc'), p('M66,-88 L62,-250 L88,-300 L108,-240 L102,-88Z', '#BFF4F8', 0), .6, 6) + p('M75,-88 L74,-244 L86,-284 L96,-240 L94,-88Z', '#E9FEFF', 3, ) + n_('M85,-98 L85,-256', 3, '#7ADDE6')
    mu = p('M-100,0 C-108,-78 -58,-118 0,-118 C58,-118 108,-78 100,0 L76,-6 L70,-30 L-70,-30 L-76,-6Z', b['vua'], VD) + p('M-13,-122 L13,-122 L9,-28 L-9,-28Z', b['vien'], 4) + d.doi_(e(56, -62, 6, 6, b['vien'], 3))
    return kl_nguoi(b, mu=mu, cam=dao, nam=0, to_tay=1.2)


def kho_lau():
    """1416: "vô số bộ khô lâu hình thù quái dị", kích cỡ lớn nhỏ không đều, "trong mắt hồng quang lập lòe", dựng dậy từ bạch cốt. Hai bộ so le: một có sừng, một thường."""
    a = bo_xuong('#E9E4D4', '#FF3A3A', them_dau=hai_sung('#CFC6AE', '#8E8468', .8))
    b_ = bo_xuong('#EFEBDD', '#FF3A3A', cam=G.dat(84, -66, 1, d.ong('M0,34 L0,-84', 13, '#DCD4BE') + e(-7, -88, 11, 10, '#DCD4BE', 3.4) + e(8, -88, 11, 10, '#DCD4BE', 3.4), 12))
    return G.dat(-74, -84, .8, a) + G.dat(56, 0, 1, b_)


def cu_nhan_ba_dau():
    """1416: "cự nhân ba đầu toàn thân đầy những khối thịt thối rữa chân đạp trên mặt hồ, hai tay huy động một khúc thú cốt cực lớn"."""
    DA, TH, DM = '#8E9A78', '#A8606A', '#5E3A40'
    khoi = lambda x, y, r: e(x, y, r, r * .8, TH, 3) + e(x - r * .25, y - r * .2, r * .32, r * .24, '#D08E90', 0)
    def dau(x, y, k, g, tr):
        m = d.mat_ng(tr, lom='#1C1620') + d.rang(46, 44, 30, '#E9E0BE') + khoi(-52, -52, 17) + khoi(-30, -74, 12) + khoi(66, 50, 13) + n_('M-6,34 Q0,39 6,34', 4)
        return G.dat(x, y, K_ * k, d.doi_(e(93, 16, 13, 17, DA, VD)) + p(d.MAT_NGUOI, DA, VD) + m, g)
    khuc = G.dat(84, -66, 1, d.ong('M0,40 L0,-150', 24, '#E6DFC8') + ''.join(e(x, y, 19, 17, '#E6DFC8', 3.6) for x, y in ((-13, -160), (14, -160), (-12, 44), (12, 44))) + p('M-10,30 L10,30 L10,-148 L-10,-148Z', '#E6DFC8', 0) + n_('M-3,20 L-4,-40 M4,-60 L3,-120', 3, '#A89E80'), 14)
    than_ = khoi(-28, -120, 15) + khoi(-6, -98, 10) + khoi(26, -112, 12) + khoi(-30, -80, 9)
    kho = p('M-54,-80 Q0,-68 54,-80 L60,-42 L40,-50 L24,-34 L2,-48 L-20,-34 L-38,-50 L-60,-42Z', '#4A4038', 3.6)
    s = d.nguoi(DA, DA, DA, DA, dau(-72, -216, .72, -10, '#F0C23A') + dau(72, -216, .72, 10, '#F0C23A') + dau(0, -220, .9, 0, '#F0C23A'), to_tay=1.5, them=than_ + kho, cam=khuc, nam=14)
    return s


def cu_thi():
    """1416: "một cự thi độc nhãn toàn thân đầy lông xanh", cầm "Một cây lang nha bổng dài hơn mười trượng". Có vết khâu."""
    X, XD, DA = '#4F9A5E', '#2F6A40', '#A9B79A'
    long_ = lambda ds: n_(ds, 3.2, XD)
    m = p('M-34,-12 Q0,-46 34,-12 Q0,20 -34,-12Z', '#F2EDD8', VD) + e(0, -13, 13, 15, '#D8A22A', 0) + e(0, -13, 5, 10, '#17191F', 0) + n_('M-42,-32 Q0,-62 42,-32', 9) + d.rang(48, 56, 30, '#F2EBD8') + n_('M-6,26 Q0,31 6,26', 4) + d.vet_khau(62, 22, .8, 42, '#5E6A54')
    bo = 'M-100,30 L-124,18 L-106,2 L-128,-20 L-106,-32 L-118,-62 L-92,-66 L-90,-98 L-62,-92 L-48,-124 L-22,-104 L0,-132 L22,-104 L48,-124 L62,-92 L90,-98 L92,-66 L118,-62 L106,-32 L128,-20 L106,2 L124,18 L100,30 L112,56 L84,60 L84,88 L56,84 L42,112 L18,98 L0,118 L-18,98 L-42,112 L-56,84 L-84,88 L-84,60 L-112,56Z'
    dau = G.dat(0, -222, K_, p(bo, X, VD) + p('M-74,8 C-78,-46 -44,-70 0,-70 C44,-70 78,-46 74,8 C72,58 40,86 0,86 C-40,86 -72,58 -74,8Z', DA, VD) + m)
    lt = long_('M-34,-138 l-5,12 M-14,-130 l-4,12 M8,-138 l-2,13 M30,-130 l4,12 M-38,-106 l-4,12 M-18,-98 l-3,12 M6,-106 l0,12 M28,-98 l4,12 M-34,-78 l-3,11 M-10,-74 l-2,10 M16,-76 l2,11 M38,-80 l3,11')
    chan = d.doi_(long_('M18,-52 l-2,12 M34,-50 l2,12 M24,-32 l-1,11 M40,-30 l2,10 M72,-118 l8,9 M78,-98 l7,10'))
    return d.nguoi(X, X, X, XD, dau, to_tay=1.45, them=lt, cam=G.dat(84, -66, 1, G.dat(-84, 66, 1, chuy_gai(sat='#7E838E'))) , nam=14).replace('<g transform="translate(0,-222)', chan + '<g transform="translate(0,-222)', 1)


def le_quy():
    """1416: "hơn ba mươi lệ quỷ thống lĩnh", ngang Luyện Hư, thả quỷ vụ nồng đậm. Truyện không tả hình: quỷ hồn áo giáp vai, tóc xõa, bay trong quỷ vụ."""
    vu = nhoe(ma('lq'), p('M-180,-10 C-214,-80 -170,-190 -110,-230 C-80,-330 80,-340 116,-232 C180,-190 212,-80 176,-10 C90,14 -90,14 -180,-10Z', '#4E5A66', 0), .55, 15)
    a, b = toc_xoa('#23252E')
    DA = '#A9B8BE'
    than_ = 'M-50,-166 C-66,-120 -70,-80 -58,-46 L-40,-62 L-30,-26 L-8,-52 L8,-10 L24,-50 L42,-24 L48,-62 L64,-44 C70,-84 66,-122 50,-166Z'
    tay = d.ong('M44,-150 C84,-150 100,-130 118,-104', 22, '#4E5866') + ''.join(p(f'M{x - 5},{y} L{x + c},{y + 34} L{x + 5},{y + 3}Z', '#D9DDE6', 2.4) for x, y, c in ((108, -96, -6), (120, -92, 2), (131, -100, 10))) + e(120, -100, 15, 14, DA, 3.6)
    vai = p('M34,-170 C62,-182 90,-164 94,-134 C76,-124 58,-128 44,-140Z', '#5E6876', 3.6)
    dau = dau_quy(DA, '#7CF0D0', toc=(a, b), sung=mot_sung('#C9BFA6', '#8A7E62', 60))
    return vu + G.dat(0, -14, 1, d.doi_(tay) + p(than_, '#3C4452', 3.6) + n_('M-30,-130 L-34,-60 M0,-120 L0,-60 M30,-130 L34,-62', 3, '#23262E') + d.doi_(vai) + dau)


def huyet_kho_lau():
    """1417: "mấy trăm đầu huyết hồng khô lâu", trong miệng "không ngừng phun ra huyết tuyến"."""
    x = '#C2343A'
    tuyen = ''.join(thuon((a, -180), [(a * 2, -150, b_ * .8, -110, b_, y)], 9, '#F2484E', 2.4, .1) for a, b_, y in ((-13, -74, -70), (-5, -30, -34), (5, 30, -34), (13, 74, -70)))
    s = bo_xuong(x, '#FFE08A', vuot='#E8A09A', toi='#2A070A', lo='#FFFFFF')
    return nhoe(ma('hk'), p('M-110,-20 C-160,-130 -120,-290 0,-326 C120,-290 160,-130 110,-20 C60,6 -60,6 -110,-20Z', '#E05A5A', 0), .32, 14) + s + p('M-24,-192 Q0,-182 24,-192 Q18,-172 0,-172 Q-18,-172 -24,-192Z', '#2A070A', 3) + tuyen


def quy_vuong_am_giap():
    """1419-1421: tám âm giáp quỷ vương của mỹ phụ đầu bạc, "hắc giáp cự quỷ cao hơn mười trượng, trên đầu có một cặp sừng cong, mặt mũi hung tợn"; cầm binh khí, phun hắc hà. Cũng là các mục Đại Âm Giáp Quỷ Vương, Âm giáp Quỷ Vương."""
    DA = '#7F868E'
    sung = d.doi_(G.p('M26,-84 C30,-128 64,-152 104,-140 C132,-128 134,-96 116,-78 C120,-100 110,-116 90,-116 C70,-114 60,-92 58,-66Z', '#B9AE94', VD) + n_('M40,-114 L62,-98 M70,-138 L76,-114 M104,-138 L98,-114', 3.6, '#786C52'))
    dau = dau_quy(DA, '#6CF0FF', toc=toc_xoa('#17181E'), sung=sung)
    khi = nhoe(ma('qv'), p('M-150,-10 C-206,-130 -150,-320 0,-350 C150,-320 206,-130 150,-10 C80,8 -80,8 -150,-10Z', '#262A36', 0), .42, 16)
    return khi + G.dat(0, 0, 1.06, d.nguoi(DA, '#23262E', '#23262E', '#15161B', dau, '#3A3F4A', '#15161B', cam=d.dao_dai('#8A93A2', '#3A3230'), nam=16, to_tay=1.25, vuot=None))


DS = [('Phong Hỏa Thú', phong_hoa_thu), ('Kinh Không Ma', kinh_khong), ('kim chúc khôi lỗi', kim_chuc), ('khô lâu bạch cốt', kho_lau), ('cự nhân ba đầu', cu_nhan_ba_dau), ('cự thi độc nhãn', cu_thi), ('lệ quỷ thống lĩnh', le_quy), ('huyết hồng khô lâu', huyet_kho_lau), ('tám quỷ vương âm giáp', quy_vuong_am_giap)]
