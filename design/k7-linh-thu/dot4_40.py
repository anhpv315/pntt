"""Lô 4-40: ma thú, Ma tộc công Ỷ Thiên thành, khôi lỗi trong tháp, mộc nhân (1813-1896)."""
from thu7 import *


def ma_tich():
    """1814: Song Đầu Ma Tích, thằn lằn hai đầu "kích thước giống như một con trâu nhỏ", dùng công kích phong hỏa, khi xông trận hai mắt đỏ thẫm. Thân xám tím (màu tự chọn); đầu thứ hai chếch sau đầu thứ nhất, theo mẫu thằn lằn hai đầu lô 4-13."""
    s = G.to(G.doc('14'), {'#3F5732': '#3E3850', '#66864A': '#6E6688', '#DCE3B0': '#CFC6DC', '#F0B83A': '#E8262E'})
    c = ma('mt')
    dau2 = f'<clipPath id="{c}"><rect x="-200" y="-130" width="161" height="124"/></clipPath><g clip-path="url(#{c})">{bo_bong(s)}</g>'
    return G.dat(20, 0, 1.08, d.T(f'<g transform="translate(6,-20) rotate(20 -40 -58)">{dau2}</g>' + s))


def ma_te():
    """1830: siêu cấp ma thú lớn hơn trăm trượng "giống như con hắc sắc tê giác", "độc giác tối đen trên mũi", thân có "một tầng quang mạc màu vàng". Cũng là ma tê (1842) và tê ngưu ma thú mắt đỏ (1896)."""
    s = te('#4A4D57', '#2B2D35', '#7C808C', '#E8303A', '#23242B', '#50535E')
    return nhoe(ma('mte'), p('M-190,4 C-216,-110 -130,-270 10,-280 C140,-280 216,-170 196,-10 C120,18 -120,18 -190,4Z', '#F6D66A', 0), .6, 12) + G.dat(0, 0, 1.1, s)


def kim_kl():
    """1841, 1848: "ba mươi kiện kim sắc khôi lỗi cao chừng trăm trượng" của Ỷ Thiên thành, tay không, khi đánh thì cầm đủ loại binh khí, mặt không biểu cảm. Đồng sỉn ngả vàng, thân lớn, tay không."""
    b = dict(sam='#4A3818', dam='#7E6426', vua='#A98A3A', sang='#B9A05A', vien='#D8BC6A')
    mu = p('M-104,8 C-108,-40 -96,-84 -70,-100 L-44,-86 L-22,-124 L0,-100 L22,-124 L44,-86 L70,-100 C96,-84 108,-40 104,8 L82,-14 Q0,-44 -82,-14Z', b['vua'], VD) + n_('M-80,-42 Q0,-72 80,-42', 4, b['sam']) + G.dat(0, -76, 1.3, d.cham_neon(0, 0, 4))
    return G.dat(0, 0, 1.12, kl_nguoi(b, mu=mu, to_tay=1.6))


def luc_bao_ma():
    """1842: Ma tộc tinh nhuệ cao bốn năm trượng, tay sắc nhọn, mặc lục bào, có mắt xanh trên trán (DB). Da xám tím tự chọn."""
    DA, AO, DM = '#9A90AC', '#3E8A56', '#256038'
    a, b = toc_xoa('#24222E')
    mat3 = p('M-22,-50 Q0,-74 22,-50 Q0,-28 -22,-50Z', '#E8FFF0', 4) + e(0, -50, 10, 12, '#2AC46A', 0) + e(0, -50, 3.6, 8, '#0E2A18', 0)
    m = d.mat_ng('#C8A83A', lom='#1C1620') + n_('M-6,34 Q0,39 6,34 M-24,58 Q0,50 24,58', 4.6) + p('M-16,55 L-11,69 L-6,54Z M6,54 L11,69 L16,55Z', '#FFFFFF', 2.2)
    ao = p('M-52,-84 Q0,-72 52,-84 L76,-4 C44,8 -44,8 -76,-4Z', AO, 3.6) + n_('M-26,-70 L-38,-2 M24,-70 L36,-2 M0,-68 L0,2', 3, DM) + p('M-52,-98 Q0,-86 52,-98 L54,-80 Q0,-68 -54,-80Z', DM, 3.4) + n_('M-26,-162 L2,-118 L30,-162', 5, DM)
    return d.nguoi(DA, AO, AO, '#23302A', d.dau_nguoi(DA, m + b + mat3, sau=a), ao=AO, them=ao, vuot='#20242A', to_tay=1.25)


def lang_canh_dien():
    """1847: "hai con cự lang có ngân sắc điện hồ bao quanh. Mỗi con đều có một đôi cánh điện màu bạc dài ba bốn trượng sau lưng". Cánh là tia điện bạc xòe từ lưng, không lông vũ. Vẽ một con."""
    BC, VI = '#F4F8FF', '#7C94C4'
    # cánh điện: ba nhánh nhọn gấp khúc liền một khối, gốc ở lưng
    c = lien_khoi(['M-8,10 L30,-46 L24,-52 L74,-104 L66,-112 L128,-166 L96,-104 L104,-98 L58,-46 L64,-40 L14,14Z',
                   'M4,12 L62,-34 L58,-42 L122,-72 L116,-80 L168,-92 L128,-52 L132,-44 L74,-14 L76,-6 L12,20Z',
                   'M4,8 L58,0 L56,-8 L112,-14 L108,-22 L152,-18 L116,8 L116,16 L62,20 L62,26 L8,24Z'], BC, 3.2, VI)
    q = nhoe(ma('ld'), G.dat(84, -112, 1, p('M-10,20 L104,-144 L136,-84 L124,-10 L20,30Z', '#BFD4FF', 0)) + G.dat(-54, -94, 1, G.lat(p('M-10,20 L104,-144 L136,-84 L124,-10 L20,30Z', '#BFD4FF', 0))), .55, 10)
    s = soi('#7E8AA0', '#525C72', '#D5DCE8', '#EAF2FF')
    sau, truoc = canh_vai(c, .8, 10, x=58, y=-106, goc_canh=(0, 16))
    s = G.truoc(G.bo(s, 'M-28,-100'), '<path d="M-40,-128', sau).replace(d.DAU01, truoc + d.DAU01, 1)
    return q + bay(G.dat(24, 0, 1, bo_bong(s)), 8)


def ngan_kl():
    """1849: "một con khôi lỗi màu bạc", "Thân nó cao hai trượng, cả người được phủ một tầng phù văn màu đen", canh các tầng tháp. Đồng sỉn ngả bạc, phù văn đen."""
    b = BAC
    pv = lambda x, y, k: G.dat(x, y, k, n_('M-6,-9 L6,-9 L0,-2 L7,6 M-7,1 L-1,9 M0,-14 L0,-9', 3, '#1B1C20'))
    mu = p('M-96,-14 C-94,-80 -50,-114 0,-114 C50,-114 94,-80 96,-14 Q0,-46 -96,-14Z', b['vua'], VD) + pv(-50, -66, 1.5) + pv(0, -76, 1.5) + pv(50, -66, 1.5)
    them = ''.join(pv(*q) for q in ((-32, -146, 1), (32, -146, 1), (-34, -112, 1), (34, -112, 1), (-24, -78, 1), (4, -86, .9), (30, -78, 1)))
    s = kl_nguoi(b, mu=mu, giap=False, them=them, to_tay=1.15, vuot=None)
    return s.replace('<g transform="translate(0,-222)', ''.join(pv(*q) for q in ((78, -122, .8), (-78, -122, .8))) + '<g transform="translate(0,-222)', 1)


def kim_kl_thap():
    """1849-1850: khôi lỗi kim sắc canh tầng bốn đến sáu, Luyện Hư kỳ (DB), không tả hình. Đồng sỉn ngả vàng, mũ sừng, cầm đao dài (tự chọn) để phân biệt với kim khôi lỗi tay không của Ỷ Thiên thành."""
    b = dict(sam='#4A3818', dam='#806426', vua='#A6883C', sang='#BBA25E', vien='#D8BC6A')
    mu = d.doi_(p('M60,-66 C96,-78 116,-104 114,-142 C142,-110 134,-60 84,-36Z', b['vien'], VD)) + p('M-98,0 C-104,-78 -56,-116 0,-116 C56,-116 104,-78 98,0 L74,-22 L28,-30 L0,-4 L-28,-30 L-74,-22Z', b['vua'], VD) + n_('M0,-114 L0,-10', 4, b['sam'])
    return kl_nguoi(b, mu=mu, cam=d.dao_dai('#C9C6B4', b['dam']), nam=16, to_tay=1.15)


def luu_ly_kl():
    """1849-1850: "hai khôi lỗi lưu ly", hai tay phát "hào quang bảy màu". Khôi lỗi bằng lưu ly: mảng bảy màu nhạt trong thân, nẹp khớp đồng sỉn, mắt neon. Vẽ một con."""
    b = dict(sam='#5E6E7C', dam='#8FAFC0', vua='#B4D2DC', sang='#D3E8EC', vien='#C0A15C')
    MAU = ('#F0A0A8', '#F4C48A', '#F4E69A', '#A2E0AC', '#92D4E8', '#9CB4F0', '#CCA8EC')
    o = lambda ds: ''.join(p(q, MAU[i % 7], 2.2).replace('#2A2E33', '#FFFFFF').replace('/>', ' fill-opacity=".8"/>') for i, q in enumerate(ds))
    than_ = 'M-44,-164 C-58,-134 -54,-94 -52,-62 C-30,-54 30,-54 52,-62 C54,-94 58,-134 44,-164Z'
    them = G.cat(ma('lk'), than_, o(('M-60,-170 L-10,-170 L-22,-128 L-60,-120Z', 'M-10,-170 L60,-170 L60,-140 L16,-124 L-22,-128Z', 'M60,-140 L60,-96 L26,-92 L16,-124Z', 'M-60,-120 L-22,-128 L-14,-92 L-60,-84Z', 'M-22,-128 L16,-124 L26,-92 L-14,-92Z', 'M-60,-84 L-14,-92 L0,-50 L-60,-50Z', 'M-14,-92 L60,-96 L60,-50 L0,-50Z')), 3.6)
    M_ = 'M-93,0 C-93,-70 -50,-104 0,-104 C50,-104 93,-70 93,0 Q0,-34 -93,0Z'
    mu = p(M_, b['vua'], VD) + G.cat(ma('lk'), M_, o(('M-100,10 L-100,-60 L-52,-50 L-56,0Z', 'M-100,-60 L-40,-120 L-20,-60 L-52,-50Z', 'M-40,-120 L40,-120 L22,-62 L-20,-60Z', 'M40,-120 L100,-60 L52,-48 L22,-62Z', 'M100,-60 L100,10 L56,0 L52,-48Z', 'M-56,0 L-52,-50 L-20,-60 L0,-10Z', 'M0,-10 L22,-62 L52,-48 L56,0Z')), VD)
    s = kl_nguoi(b, mu=mu, giap=False, them=them, to_tay=1.15)
    hq = ''.join(nhoe(ma('lk'), e(x, -72, r, r * 1.15, m, 0), .5, 7) for x in (-86, 86) for r, m in ((52, '#C8B0F4'), (38, '#9CE0F0'), (24, '#FBEFA0')))
    return hq + s


def pha_le_kl():
    """1850: "một con khôi lỗi trong suốt như pha lê hiện thân", tay cầm "cự kiếm trong suốt dài mấy trượng", chuyên ẩn nấp ám toán, có "một vùng lam quang". Thân trong mờ, nẹp khớp mảnh, mắt neon."""
    b = dict(sam='#5C8CA8', dam='#A4CCDE', vua='#C2E2EE', sang='#E2F4FA', vien='#B8D8E4')
    kiem = d.gay(84, -34, 84, -84, 9, b['dam']) + p('M60,-88 L108,-88 L104,-78 L64,-78Z', b['vien'], 3) + p('M72,-90 L72,-272 L84,-310 L96,-272 L96,-90Z', '#E6F6FC', 3.2).replace('/>', ' fill-opacity=".7"/>') + n_('M84,-98 L84,-284', 2.6, '#8FC4DA')
    mu = p('M-94,-10 L-70,-82 L-24,-116 L24,-116 L70,-82 L94,-10 L40,-34 L0,-22 L-40,-34Z', b['vua'], VD) + n_('M-24,-114 L-40,-36 M24,-114 L40,-36 M-70,-80 L-40,-36 M70,-80 L40,-36', 3, b['sam'])
    s = kl_nguoi(b, mu=mu, cam=kiem, nam=0)
    sang = n_('M-36,-140 L-20,-156 M-34,-126 L-12,-148', 4, '#FFFFFF')
    return nhoe(ma('pl'), p('M-110,-10 C-170,-120 -120,-290 0,-330 C120,-300 170,-120 110,-10 C60,10 -60,10 -110,-10Z', '#8FD0F4', 0), .55, 14) + f'<g opacity=".86">{s}{sang}</g>'


def huyet_ma():
    """1852: "một đám quân đội Ma tộc thân mình lờ mờ huyết sắc", miệng phun huyết sắc quang trụ, vung vũ khí, bị đánh nát vẫn hồi phục. Hai tên so le, thân đỏ mờ trong huyết vụ."""
    DA = '#C8484E'
    def con(x, y, k, cam):
        a, b = toc_ru('#5A1218')
        dau = dau_quy(DA, '#FFD0A0', toc=(a, b), sung=hai_sung('#8A2A2E', '#5A1218', .62))
        return G.dat(x, y, k, d.nguoi(DA, '#8E2228', '#8E2228', '#5A1218', dau, '#A8343A', '#6A161C', cam=cam, cam_truoc=True))
    vu = nhoe(ma('hm'), p('M-190,-6 C-214,-120 -150,-300 -40,-346 C80,-350 200,-220 200,-90 C200,-30 170,2 90,8 C0,14 -120,14 -190,-6Z', '#E0565C', 0), .42, 15)
    return vu + f'<g opacity=".86">{con(-78, -88, .8, d.giao_dai("#5A1218", "#E88A8A"))}</g>' + f'<g opacity=".92">{con(54, 0, .94, d.dao_dai("#E88A8A", "#5A1218"))}</g>'


def moc_nhan():
    """1896: "hơn trăm cự đại mộc nhân cao hơn mười trượng" của Mộc tộc, "hai tay thoáng một cái trực tiếp hóa thành từng đạo cự đại thiết chùy chớp động bạch quang"."""
    TH, DM, SA, LA, LA2 = '#9A6E42', '#5E4024', '#C49A66', '#6CA84A', '#3F7A34'
    chan = d.doi_(p('M8,-70 C8,-40 6,-18 0,2 L18,-4 L30,4 L42,-4 L64,4 C54,-14 50,-40 52,-70Z', TH, 3.6) + n_('M24,-60 L22,-20 M38,-56 L38,-22', 3, DM))
    chuy_ = lambda: nhoe(ma('mc'), e(132, -84, 50, 42, '#F2F8FF', 0), .85, 7) + p('M100,-116 L164,-116 L170,-108 L170,-62 L164,-54 L100,-54 L94,-62 L94,-108Z', '#A9B0BA', 3.8) + n_('M108,-114 L108,-56 M156,-114 L156,-56', 3.4, '#6E7682') + p('M116,-110 L148,-110 L144,-100 L120,-100Z', '#E4E9EF', 0)
    tay = d.doi_(d.ong('M46,-150 C92,-162 126,-150 132,-114', 30, TH) + n_('M70,-154 C96,-158 112,-150 120,-134', 3, DM) + chuy_())
    than_ = 'M-54,-168 C-66,-130 -58,-90 -62,-56 C-30,-46 30,-46 62,-56 C58,-90 66,-130 54,-168Z'
    than = p(than_, TH, 3.8) + G.cat(ma('mn'), than_, n_('M-36,-170 C-44,-130 -34,-90 -40,-50 M-12,-170 C-18,-130 -8,-90 -14,-50 M14,-170 C8,-130 20,-90 12,-50 M38,-170 C44,-130 34,-90 40,-50', 3.2, DM) + e(24, -112, 13, 17, SA, 3) + e(24, -112, 6, 9, DM, 0), 3.8)
    D_ = 'M-58,-262 C-64,-222 -60,-190 -44,-168 C-20,-156 20,-156 44,-168 C60,-190 64,-222 58,-262 C30,-276 -30,-276 -58,-262Z'
    dau = p(D_, TH, 3.8) + G.cat(ma('mn'), D_, n_('M-44,-276 C-50,-240 -46,-200 -40,-160 M44,-276 C50,-240 46,-200 40,-160 M0,-276 L0,-238', 3.2, DM), 3.8) + d.doi_(p('M10,-222 C18,-240 42,-242 48,-228 C44,-210 20,-206 10,-222Z', '#2A1C12', 3) + e(30, -225, 6, 6, '#B8F27A', 0)) + p('M-24,-190 L-10,-196 L0,-190 L10,-196 L24,-190 L12,-178 L-12,-178Z', '#2A1C12', 3)
    canh = d.doi_(d.ong('M26,-262 C34,-284 50,-296 66,-306', 9, TH) + d.ong('M44,-284 C44,-298 40,-308 34,-318', 6, TH))
    la = ''.join(G.dat(x, y, k, p('M0,0 C-16,-10 -16,-32 0,-44 C16,-32 16,-10 0,0Z', f, 2.8) + n_('M0,-4 L0,-32', 2, LA2), g) for x, y, k, g, f in ((66, -304, .9, 60, LA), (64, -306, .9, 10, LA2), (34, -316, .8, -14, LA), (-66, -304, .9, -60, LA), (-64, -306, .9, -10, LA2), (-34, -316, .8, 14, LA), (0, -266, .9, -20, LA), (0, -266, .9, 24, LA2)))
    return d.bong(96) + canh + la + chan + tay + than + dau


DS = [('Song Đầu Ma Tích', ma_tich), ('ma thú tê giác', ma_te), ('kim sắc khôi lỗi', kim_kl), ('Ma tộc mắt xanh lục bào', luc_bao_ma), ('cự lang cánh điện', lang_canh_dien), ('khôi lỗi ngân sắc', ngan_kl), ('khôi lỗi kim sắc', kim_kl_thap),
      ('khôi lỗi lưu ly', luu_ly_kl), ('khôi lỗi trong suốt Hợp Thể', pha_le_kl), ('Ma tộc huyết sắc bất tử', huyet_ma), ('mộc nhân khổng lồ', moc_nhan)]
