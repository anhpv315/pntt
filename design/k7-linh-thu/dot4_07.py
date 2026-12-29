"""Lô 4-07 linh thú đợt 4. Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-07.md."""
from bo4 import *


def giao_mang_cu_thu():
    """1748: "trong hắc sương vụ ẩn một cự thú to thân như một ngọn núi nhỏ, hình dáng giống như một con Giao Mãng". Giao ba khoanh đen lục, sương đen mờ che chân thân; mắt vàng (tự chọn)."""
    s = D1.nhuom(d.cuon_ba, MUC='#3E4A46', MUC2='#2E3834', MUC3='#1F2724', BUNG='#A9B5A0', VAN='#6E7C6C', LUC='#F2C23A').replace('#6A768E', '#26302C')
    suong = ''.join(e(x, y, r, r * .55, '#1E1E26', 0) for x, y, r in ((-150, -30, 60), (-80, -8, 66), (0, -2, 70), (84, -8, 66), (150, -30, 58)))
    return nhoe('gmc-1', suong, .7, 12) + G.dat(-4, -6, .84, bo_bong(s)) + nhoe('gmc-2', ''.join(e(x, y, r, r * .5, '#1E1E26', 0) for x, y, r in ((-120, -4, 58), (-40, 6, 56), (48, 6, 58), (126, -4, 56))), .62, 10)


def van_linh():
    """1763: "một con quái thú có tám đầu ... thân sư đầu giao, thân hình vô cùng mờ nhạt như một hư ảnh", mười sáu mắt. Thân sư tử, tám cổ giao xòe quạt; cả con bán trong, quầng trắng."""
    import math
    m = ('#D8B878', '#A88648', '#E8923A')
    dau = []
    for i, (x, y) in enumerate(((-34, -330), (44, -330), (-104, -286), (112, -286), (-150, -218), (158, -218), (-54, -232), (58, -232))):
        g0 = x * .22
        dau.append(co_giao(f'vl{i}', *m, [(g0, -110, 24), (g0 + x * .2, -140, 23), (x * .62, -130 + (y + 130) * .55, 19), (x * .94, y + 38, 15)], .4, '#FBF0D6'))
    s = G.to(G.doc('01'), {'#F0B72F': '#D8B878', '#B9822A': '#A88648', '#FFE08A': '#F6E8C6'})
    than = s[:s.index(d.DAU01)]
    bom = p('M-52,-128 C-66,-112 -64,-96 -70,-84 C-58,-86 -52,-84 -48,-78 C-48,-66 -46,-58 -38,-48 C-32,-58 -26,-62 -18,-62 C-14,-50 -8,-42 2,-34 C10,-42 16,-50 20,-62 C28,-62 34,-58 40,-48 C48,-58 50,-66 50,-78 C54,-84 60,-86 72,-84 C66,-96 68,-112 54,-128 C30,-114 -28,-114 -52,-128Z', '#B07A3A', 3.6) + n_('M-34,-104 C-34,-90 -32,-80 -28,-72 M0,-102 V-62 M34,-104 C34,-90 32,-80 28,-72', 3, '#7E5222')
    s = d.T(than + ''.join(c for c, _ in dau) + bom + ''.join(h for _, h in dau) + '</g>')
    s = re.sub(BONG, '', s)
    return G.dat(6, -14, .92, nhoe('vl-q', e(0, -170, 170, 160, '#FFFFFF', 0), .55, 18) + f'<g opacity=".78">{s}</g>')


def dia_giao_trung():
    """1797: linh trùng màu lục, "có cái đầu như một con Giao long mỹ lệ được thu nhỏ không biết bao nhiêu lần". Thân sâu khung 24 xanh lục, đầu giao nhỏ một sừng."""
    s = K.tam(K.M('#5FB85A', '#D8F0C0', '#2F7A3A', v='#D8F2A0', mat='#F2C23A'))
    i = s.rindex('<g transform="translate(-62,-186)')
    return s[:i] + G.dat(-62, -196, .84, dau_giao('#6CC468', '#3F9A4C', '#F2B83A', 'dgt', '#F2E6B0'))


def hai_xich_mang():
    """1803: "hai con cự mãng màu đỏ sẫm một lớn một nhỏ ... há miệng phun ra hồng vụ có vẻ vô cùng kỳ độc"; "lưỡi rắn màu tím đỏ". Con lớn sau, con nhỏ trước, hồng vụ mờ."""
    def mot(n):
        s = G.bo(ran_mau('#8E241F', '#E8B49A', '#5A1210', '#F2C23A', v='#651714'), 'M-46 44Q0', 'M0 56V82')
        return s + G.dat(0, -252, 1, mieng_ha(36, '#3E0C10', '#B03A8E', .8)) + khoi_mieng(f'xm-{n}', 0, -186, '#E8506A', 1.2, .5)
    return G.dat(-42, -26, .86, mot(1)) + G.dat(112, 0, .46, mot(2))


def ma_mang(F='#2C2C36'):
    return d.thoi(K.ran(K.M(F, '#54545F', '#15151B', v='#44444F', mat='#F0A03A', vien='#0E0E13')), '#44444F', VAY_CUNG('#4C4C58'))


def tam_nhan_ma_mang():
    """1810: "toàn thân đen thùi ... trên trán Cự Mãng có một con mắt màu đỏ tươi, đúng là một đám tam nhãn ma mãng". Mãng đen, mắt dọc đỏ giữa trán."""
    s = re.sub(r'<path d="M0-62L9-46[^>]*/>', '', ma_mang())
    return s + mat_thu_ba(0, -294, 1.05)


def bon_mang_than_mang():
    """1810: ma mãng lớn nhất (hơn ba trăm trượng), trán "mọc ra hai cái sừng đỏ như máu cực kỳ cổ quái", lưng "mọc ra một đôi cánh màu xanh". Cùng loài tam nhãn, sừng cong đỏ, cánh màng xanh, ma khí đen quanh thân."""
    s = re.sub(r'<path d="M0-62L9-46[^>]*/>', '', ma_mang('#26262F'))
    s = chen_sau_duoi(s, gan_canh(d.mot_canh('#1F6E5C', '#4FB89A'), 1.2, (42, -134), (16, -134)))
    sung = p('M-9,2 C-14,-18 -6,-36 10,-46 C18,-52 20,-62 16,-74 C30,-62 32,-42 20,-30 C12,-20 12,-10 9,2 Q0,8 -9,2Z', '#D8242A', 3.4) + n_('M-9,-10 Q0,-5 10,-10 M-6,-24 Q3,-18 14,-24', 2.4, '#8E1218')
    s += G.dat(-34, -302, 1, G.lat(sung)) + G.dat(34, -302, 1, sung) + mat_thu_ba(0, -294, 1.1)
    khi = ''.join(e(x, y, r, r * .5, '#1A1822', 0) for x, y, r in ((-130, -6, 60), (-40, 4, 60), (56, 4, 62), (136, -8, 58)))
    return G.dat(0, -4, .88, s) + nhoe('btm', khi, .5, 10)


def ran_than_ngua():
    """1811: "một đám ma vật đầu rắn thân ngựa". Thân ngựa nâu đen móng guốc, cổ và đầu rắn xanh rêu, bờm thưa (màu tự chọn)."""
    F, NG = '#6B7A4A', '#434F2C'
    co = p('M-44,-92 C-56,-128 -52,-166 -42,-190 L42,-190 C52,-166 56,-128 44,-92 Q0,-78 -44,-92Z', F, 3.6) + n_(''.join(f'M{x - 11},{y} Q{x},{y + 11} {x + 11},{y} ' for i, y in enumerate((-134, -120, -106)) for x in range(-33 + (11 if i % 2 else 0), 40, 22)), 2.8, NG)
    s = thu(('#5A4438', '#3C2C24', '#5A4438'), dau_ran(F, '#E0E0B0', NG, '#E0452E'), 'rn', k_dau=.86, y_dau=-192, guoc='#1E1A18', bo_nguc=True, tren_than=co, duoi=d.duoi_bong('#2A2320', '#120E0C'))
    return s


def song_dau_phi_xa():
    """1811: "song đầu phi xà thì há mồm, từng đoàn nọc độc dị thường bắn ra khắp nơi". Hai đầu, đôi cánh màng, thân tím xanh (tự chọn), giọt nọc lục dưới miệng; bay."""
    F, B, NG = '#7A6A9E', '#E9E2F2', '#4C3F6E'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#5E4F84', mat='#C8F04A', vien='#22202C')), '#5E4F84', VAY_CUNG(NG))
    dau = dau_tam_giac(F, NG, '#C8F04A', '#22202C', 'sdp')
    c = lambda q: co_dau(F, B, NG, [(10 + q * 12, -80, 32), (10 + q * 30, -126, 31), (8 + q * 60, -174, 28), (6 + q * 78, -212, 25)], dau, .72, '#22202C', f'sdp{q + 1}')
    s = nhieu_dau(s, [c(-1), c(1)])
    s = chen_sau_duoi(s, gan_canh(canh_thit('#B8D07A', '#7E9A44'), 1.2, (56, -118), (0, -118)))
    noc = ''.join(p(f'M{x},{y} C{x + 9},{y + 14} {x + 8},{y + 24} {x},{y + 25} C{x - 8},{y + 24} {x - 9},{y + 14} {x},{y}Z', '#A6E03A', 2.6) for x, y in ((-72, -178), (84, -178), (-66, -146), (90, -144)))
    return bay(s + noc, 24, .92)


def oa_nguu():
    """1813: hai con "Oa Ngưu bạch sắc" (ốc sên trắng) siêu đại như núi, phun cột sáng trắng. Ốc sên trắng, vỏ xoắn trắng ngà, hai cuống mắt."""
    than = 'M-150,-4 C-168,-10 -166,-30 -150,-40 C-138,-60 -142,-92 -132,-116 C-120,-150 -70,-152 -56,-120 C-46,-94 -52,-70 -30,-56 C40,-44 110,-60 180,-16 C196,-4 188,4 172,4 L-140,4Z'
    s = BONG_DAT(168, 14)
    cuong = d.ong('M-112,-130 C-122,-170 -130,-190 -146,-210', 12, '#EEF0F2') + d.ong('M-78,-134 C-74,-172 -66,-194 -54,-212', 12, '#EEF0F2')
    cm = ''.join(e(x, y, 15, 16, '#FFFFFF') + e(x, y + 1, 7, 9, '#4A5A78', 0) + e(x - 3, y - 4, 2.8, 3.2, '#FFFFFF', 0) for x, y in ((-148, -216), (-52, -218)))
    s += p('M-20,-40 C-44,-90 -34,-190 46,-206 C130,-218 170,-150 156,-90 C150,-60 136,-40 120,-32 C70,-22 20,-24 -20,-40Z', '#E3DCCB', 3.8)
    s += n_('M60,-112 C52,-122 66,-134 78,-124 C94,-110 78,-84 54,-88 C24,-94 18,-138 48,-156 C88,-176 128,-138 116,-94 C108,-66 78,-46 40,-48', 5, '#A99E86') + n_('M-14,-60 C0,-76 6,-90 6,-108 M16,-186 C28,-176 36,-168 42,-158 M124,-176 C116,-164 112,-156 108,-146 M154,-100 C142,-100 130,-98 118,-94', 3, '#C4B9A2')
    s += cuong + p(than, '#F6F7F8', 3.8) + n_('M-138,-12 C-60,-4 60,-6 160,-6', 3, '#C9CED4') + n_('M40,-28 C70,-32 100,-32 130,-24 M-20,-34 C0,-28 14,-26 24,-26', 3, '#D6DADF')
    return s + cm + n_('M-116,-84 Q-98,-72 -80,-84', 3.6) + d.doi_('') + p('M-128,-104 q6,-6 12,0 M-82,-104 q6,-6 12,0', 'none', 2.6)


def ma_xa_ba_dau():
    """1813: "một con Ma Xà tử sắc có ba đầu", siêu đại, còn gọi Tam Thủ Tử Mãng. Tím, ba đầu tam giác ngang nhau, mắt vàng (tự chọn)."""
    F, B, NG = '#7E4AA8', '#E6D4F0', '#4E2A70'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#5E3684', mat='#F2D23A', vien='#1E1428')), '#5E3684', lambda x, y: n_(f'M{x - 14},{y - 8} L{x},{y + 6} L{x + 14},{y - 8}', 3.4, NG))
    dau = dau_tam_giac(F, NG, '#F2D23A', '#1E1428', 'mx3') + p('M-19,53 L-14,70 L-8,56Z M8,56 L14,70 L19,53Z', '#FFFFFF', 2.4)
    b = lambda q, P, k: co_dau(F, B, NG, P, dau, k, '#1E1428', f'mx{q}')
    return nhieu_dau(s, [b(0, [(-12, -78, 31), (-46, -120, 30), (-94, -156, 27), (-118, -198, 23)], .68), b(1, [(30, -78, 31), (66, -120, 30), (112, -156, 27), (132, -198, 23)], .68), b(2, [(8, -80, 34), (18, -140, 33), (8, -206, 29), (6, -268, 25)], .72)])


def nhan_dien_tu_giao():
    """1842: "thân giao mặt người. Một cái đầu rối bời có gương mặt tựa một nam tử hoang dã dữ dằn, nhưng từ cổ trở xuống lại là một cái thân giao tím đậm khổng lồ trải rộng vảy phiến"."""
    s = d.giao_('#3A2258', MUC='#5C3A8A', MUC2='#472B6E', MUC3='#2E1A4C', BUNG='#CDB8E0', VAN='#8E70B4', LUC='#E8502E')
    s = s[:s.index('<g transform="translate(0,-254)')]
    DA = '#C99A78'
    # user 2026-12-27: đầu lấy từ nhân vật k6 (Hùng Đại Lực: tóc râu rối), tóc tím đen
    # user 2026-12-29: đầu mặt theo mẫu hình nhân vật, mặt rõ, nét mảnh
    return s + dau_k6('Hắc Kiêu Vương', 0, -262, 84, manh=True, da=DA, toc='#3A2A44')


def cu_mang_hai_dau():
    """1842: nữ tôn giả chân trần "đạp trên một con cự mãng hai đầu" (không tả màu). Mãng xanh xám vằn vàng đất, hai đầu tròn khung 09 (tự chọn)."""
    F, B, NG = '#4F7A7E', '#E4E9D6', '#2E4F54'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#D0B45A', mat='#F2A83A', vien='#1B2628')), '#D0B45A', lambda x, y: p(f'M{x - 15} {y}L{x} {y - 10}L{x + 15} {y}L{x} {y + 10}Z', '#D0B45A', 2.6))
    dau = dau_ran(F, B, NG, '#F2A83A', '#D0B45A')
    c = lambda q: co_dau(F, B, NG, [(10 + q * 14, -80, 34), (10 + q * 36, -128, 33), (8 + q * 68, -176, 30), (6 + q * 84, -214, 27)], dau, .76, '#1B2628', f'chd{q + 1}', -30)
    return nhieu_dau(s, [c(-1), c(1)])


def lam_phi_xa():
    """1897: "hai con lam sắc phi xà toàn thân trong suốt, đầu tam giác, đầu có mào gà màu đen, vừa nhìn thì biết là độc vật". Thân lam trong suốt thấy ngấn trong thân, mào gà đen dựng dọc; bay (truyện không tả cánh nên không vẽ)."""
    F, B, NG = '#6EC2F0', '#E2F6FF', '#3A8CC0'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#A9DEF8', mat='#F2D23A', vien='#1F4A6A')), '#A9DEF8', lambda x, y: n_(f'M{x - 6},{y - 14} Q{x + 6},{y} {x - 6},{y + 14}', 3, '#C9ECFC'))
    dau = dau_tam_giac(F, NG, '#F2D23A', '#1F4A6A', 'lpx') + n_('M0,56 V84 M0,83 L-8,95 M0,83 L8,95', 4.4, '#C8414B')
    s = nhieu_dau(s, [co_dau(F, B, NG, [(34, -70, 38), (40, -120, 38), (16, -168, 34), (0, -214, 29)], '', 1, '#1F4A6A', 'lpc')])
    s += n_('M-108,-52 C-80,-42 -40,-36 0,-35 M-72,-104 C-48,-98 -24,-95 0,-94', 4, '#FFFFFF') + G.dat(0, -246, .96, dau)
    return bay(f'<g opacity=".78">{bo_bong(s)}</g>' + G.dat(0, -286, 1.12, mao_ga('#3E4250', '#A4ABBE').replace('fill="#A4ABBE"', 'fill="#3E4250"')), 28, .92)      # mào gà đen, cùng dáng mào Kê quan giao đã duyệt, gân sáng cho dễ nhận


def sa_kim_mang():
    """1986: Sa Kim mãng, "một con cự mãng màu vàng dài năm sáu mươi trượng, há cái miệng rộng như cái chậu máu" lao ra từ hố cát. Mãng vàng cát, miệng đỏ há to, thân nhô khỏi đống cát."""
    s = d.thoi(ran_mau('#E0B04A', '#FBEBC0', '#A87E22', '#8A3A1E', v='#B88C2C'), '#B88C2C', VAY_CUNG('#B88C2C'))
    s = G.bo(bo_bong(s), 'M-46 44Q0', 'M0 56V82') + G.dat(0, -252, 1, mieng_ha(52, '#A81E26', '#F08A8E', 1.1))
    cat = p('M-206,4 C-190,-24 -160,-22 -146,-38 C-124,-28 -110,-48 -84,-40 C-56,-22 -30,-36 0,-28 C34,-20 60,-42 90,-36 C120,-50 140,-26 164,-24 C190,-20 200,-8 208,4 C120,16 -120,16 -206,4Z', '#DCC38E', 3.6)
    cat += n_('M-150,-12 C-120,-20 -96,-18 -76,-10 M-20,-10 C10,-18 40,-16 60,-8 M100,-14 C124,-18 146,-14 160,-6', 3, '#B79A5E') + ''.join(e(x, y, r, r * .8, '#DCC38E', 2.4) for x, y, r in ((-176, -58, 6), (-152, -80, 4.4), (182, -52, 6), (200, -78, 4), (-196, -36, 4)))
    return G.dat(0, -6, .94, s) + cat


def tam_thu_thanh_xa():
    """2010: "một con Tam Thủ Thanh Xà cao hơn một xích" trên vai phụ nhân; khi phóng to "ba khỏa đầu lâu đều tự mọc thêm một cái sừng xanh, vàng, lam". Rắn xanh lục ba đầu, mỗi đầu một sừng khác màu."""
    F, B, NG = '#58B84E', '#EAF7D6', '#2C7A34'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#3E9A42', mat='#F2C23A', vien='#17301C')), '#3E9A42', VAY_CUNG('#3E9A42'))
    b = lambda q, P, k, m, dm: co_dau(F, B, NG, P, dau_ran(F, B, NG, '#F2C23A') .replace('M0-62L9', 'M0-62L9') + G.dat(0, -46, 1.15, sung_ran(m, dm)), k, '#17301C', f'ttx{q}', -30)
    return nhieu_dau(s, [b(0, [(-12, -78, 28), (-46, -118, 27), (-92, -150, 24), (-116, -186, 20)], .56, '#2F8E5E', '#1A5A3A'), b(1, [(30, -78, 28), (66, -118, 27), (110, -150, 24), (130, -186, 20)], .56, '#3E8AD8', '#235A98'), b(2, [(8, -80, 32), (18, -134, 31), (8, -190, 28), (6, -242, 24)], .6, '#F2C23A', '#B08214')])


DS = [('Giao Mãng cự thú', giao_mang_cu_thu), ('Vạn Linh', van_linh), ('Địa giao trùng', dia_giao_trung), ('hai cự mãng đỏ sẫm', hai_xich_mang), ('Tam Nhãn Ma Mãng', tam_nhan_ma_mang),
      ('bổn mạng thần mãng', bon_mang_than_mang), ('ma vật đầu rắn thân ngựa', ran_than_ngua), ('Song đầu phi xà', song_dau_phi_xa), ('Oa Ngưu', oa_nguu), ('Ma Xà ba đầu', ma_xa_ba_dau),
      ('nhân diện tử giao', nhan_dien_tu_giao), ('cự mãng hai đầu', cu_mang_hai_dau), ('lam sắc phi xà', lam_phi_xa), ('Sa Kim mãng', sa_kim_mang), ('Tam Thủ Thanh Xà', tam_thu_thanh_xa)]
