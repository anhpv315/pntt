"""Lô 4-48 linh thú đợt 4 (thú bốn chân). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-48.md."""
from thu5 import *


def yeu_su():
    """739: "một thân lục mao song đầu yêu sư", "miệng phun tinh phong". Sư tử lông lục, hai đầu gắn thẳng vai, gió tanh phả xuống từ hai miệng."""
    s = G.bo(su_tu(('#4FA05A', '#2E6A3A', '#CDE8B8'), '#2F7A44', '#1E5530', '#FFC93A'), 'M-28,-100')
    i = s.index(d.DAU01)
    j = s.rindex('</g></g>')
    h = s[i + len(d.DAU01):j]
    gio_ = lambda k: nhoe(ma('tp'), p('M-10,-106 C-34,-84 -44,-52 -34,-26 C-14,-16 16,-16 34,-26 C44,-52 32,-84 10,-106Z', '#B8D8A0', 0), .75, 6)
    dat = lambda x, y, k, g: G.dat(x, y, 1, G.dat(0, 160 * k, k, h + gio_(0)), g)
    return G.dat(10, 0, .98, d.T(s[:i + len(d.DAU01)] + dat(88, -176, .7, 8) + dat(-66, -160, .84, -6) + '</g></g>'))


def hoang_da():
    """739: cự thú "dị thường hoang dã", "hình thể phảng phất ngọn núi nhỏ", mặc chiến giáp. Truyện không tả loài: thú lông dày nâu xám dáng gấu to, nanh dài, giáp sắt phủ lưng ngực."""
    F, DM, S = '#8A6E58', '#56422F', '#CBB297'
    h = dau_gau(F, S, '#E8A02E') + d.doi_(p('M16,46 C18,66 22,80 31,90 C36,74 35,56 30,42Z', '#F4F1E6', 3))
    s = duoi_cut(thu((F, DM, S), h, 'hd', k_dau=1.06, bo_nguc=True))
    tua = lambda x, y, w: p(f'M{x - w},{y - 24} L{x + w},{y - 24} L{x + w - 2},{y + 4} L{x + w * .5},{y - 6} L{x + 2},{y + 9} L{x - w * .5},{y - 6} L{x - w + 2},{y + 4}Z', DM, 0)
    s = tren_minh(s, tua(-41, -18, 26) + tua(41, -18, 26) + tua(132, -34, 26) + giap('#5A6270', '#A6AEBA'))
    return G.dat(-6, 0, 1.2, s)


def phi_thu():
    """793: "một đạo ngân mao phi thử", bay lộn trong không, hóa thành ngân mang. Chuột bay lông bạc."""
    return soc_bay('#CBD3DD', '#8A95A4', '#F4F7FA', '#A9B5C6', '#3A3E48')


def hoa_anh():
    """832: chỉ nhắc "rao bán ấu trứng của hỏa Anh thú". Vẽ quả trứng đỏ, ngọn lửa mờ ôm quanh (theo tên); không bịa hình thú."""
    return aura_ngon('hat', 0, 0, .86, .68) + trung('#E2502E', '#B02E1E', '#FFC09A', k=.84)


def thiet_de():
    """857: "hai con Thiết Đề Thú cấp thấp có mắt không tròng". Móng sắt to (theo tên), mắt trắng đục không con ngươi; dáng ngựa thảo nguyên tự chọn."""
    F, DM, S = '#8E7A5C', '#5C4C38', '#CDBB98'
    h = dau_ngua(F, S, '#4A3C2C', '#EDEDE6') + d.doi_(e(30, -14, 10, 12, '#EDEDE6', 3.2))
    mong = ''.join(p(f'M{x - w},{y - 30} L{x + w},{y - 30} C{x + w + 6},{y - 16} {x + w + 9},{y - 6} {x + w + 8},{y + 2} L{x - w - 8},{y + 2} C{x - w - 9},{y - 6} {x - w - 6},{y - 16} {x - w},{y - 30}Z', '#98A2AF', 3.4) + n_(f'M{x - w + 2},{y - 22} L{x + w - 2},{y - 22}', 3, '#D5DBE2') for x, y, w in ((-41.5, 0, 20), (41.5, 0, 20), (131.5, -18, 17)))
    return duoi_cut(thu((F, DM, S), h, 'td', y_dau=-176, bo_nguc=True, tren_than=mong))


def thanh_phong_nguu():
    """860: "Một con dã ngưu yêu thú cả người thanh quang", to như trái núi nhỏ, sắp bước vào cấp tám. Trâu rừng xanh biếc, thanh quang mờ, gió quấn (theo tên)."""
    F, DM, S = '#3FA08C', '#226656', '#B4E4D2'
    s = duoi_cut(thu((F, DM, S), dau_trau(F, S, '#F2C23A', '#E6E0CC', k_sung=1.08), 'tpn', guoc='#24443E', bo_nguc=True))
    sau, truoc = gio_quanh([(8, -96, 172, 34, 140, 400, 16, -18), (8, -30, 158, 24, 100, 320, 12, 10)])
    qu = nhoe('tpq', e(4, -140, 170, 150, '#8FE8CE', 0), .5, 18)
    return qu + sau + G.dat(-6, 0, 1.08, s) + truoc


def thiet_giac_te():
    """895: chỉ nhắc "Linh giác của Thiết Giác tê". Tê giác xám, sừng màu sắt."""
    return G.dat(-4, 0, 1.06, te('#9A938C', '#625C58', '#CFC8BE', '#2A2E33', '#5C6674', '#AEB8C4'))


def thach_linh():
    """970: "đem một ít tinh hồn của yêu thú" nhốt vào thạch tượng đặc chế; "thanh thạch (đá xanh)". Tượng đá xanh hình thú, mắt đá trơn sáng nhẹ, vết nứt, ký hiệu pháp trận (DB)."""
    F, DM, S = '#8A9EA2', '#5E7278', '#B4C4C6'
    s = G.to(G.bo(thu_goc((F, DM, S), '#CDEFE8'), 'M-11,-232', 'M-28,-100'), {'#2B2729': '#5E7278'})
    s = s.replace('rx="2.6" ry="13"', 'rx="0" ry="0"')
    s = tren_minh(s, n_('M70,-168 L82,-140 L74,-118 L90,-98 M82,-140 L96,-132 M152,-112 L136,-96 L142,-74 M-50,-60 L-38,-44 L-46,-24 M50,-54 L40,-36 L48,-18', 3.6, '#46585E') + n_('M112,-150 A17,17 0 1 1 111.9,-150 M112,-150 L97,-124 L127,-124Z', 3, '#D2F2EC'))
    s = trong_dau(s, n_('M58,-216 L46,-200 L54,-188 M-74,-150 L-60,-144 L-56,-132', 3.4, '#46585E') + n_('M0,-222 L12,-206 L0,-190 L-12,-206Z', 3, '#D2F2EC'))
    return d.T(s)


def cu_vat():
    """972: "một cự vật phiêu phù ở giữa không trung không nhúc nhích", ngoài thân "dán vô số trương cấm chế phù, xiềng xích quấn quanh dày đặc"; xích "đen thùi", thấm tia máu. Không rõ hình thú nên vẽ khối thân khổng lồ mờ tối, không mặt."""
    th = 'M-176,-150 C-186,-214 -136,-262 -92,-272 C-64,-318 -2,-330 40,-306 C96,-312 150,-270 164,-216 C192,-176 178,-116 138,-92 C112,-52 44,-44 6,-56 C-44,-40 -112,-52 -132,-86 C-160,-100 -174,-124 -176,-150Z'
    def xich(a, b, n):
        o = ''
        for i in range(n):
            t = i / (n - 1)
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t + 26 * math.sin(math.pi * t)
            g = math.degrees(math.atan2(b[1] - a[1] + 26 * math.pi * math.cos(math.pi * t), b[0] - a[0]))
            o += G.dat(x, y, 1, (f'<rect x="-13" y="-7" width="26" height="14" rx="7" fill="none" stroke="#4A4E5C" stroke-width="7.6"/><rect x="-13" y="-7" width="26" height="14" rx="7" fill="none" stroke="#1B1C22" stroke-width="4.4"/>' if i % 2 == 0 else n_('M-11,0 H11', 7.6, '#4A4E5C') + n_('M-11,0 H11', 4.4, '#1B1C22')), g)
        return o
    mau_ = ''.join(p(f'M{x},{y} C{x + 5},{y + 9} {x + 5},{y + 17} {x},{y + 19} C{x - 5},{y + 17} {x - 5},{y + 9} {x},{y}Z', '#B01E2A', 0) for x, y in ((-96, -178), (30, -118), (98, -222), (-30, -236), (-70, -98), (110, -128)))
    phu = lambda x, y, g: G.dat(x, y, 1, p('M-14,-26 H14 V26 H-14Z', '#F0D26A', 2.8) + n_('M-7,-17 H7 M0,-17 V-4 M-7,-4 C-2,4 6,2 5,10 C3,16 -5,14 -6,19', 2.8, '#B8281E'), g)
    x_ = xich((-190, -218), (176, -96), 18) + xich((-150, -78), (150, -270), 17) + xich((-116, -276), (184, -190), 15) + xich((-184, -140), (60, -46), 13)
    lop = p(th, '#3E3A4A', 0) + p('M-170,-130 C-120,-90 -20,-80 60,-96 C120,-108 160,-140 180,-180 L190,-30 L-190,-30Z', '#2C2936', 0) + n_('M-110,-240 C-84,-256 -60,-262 -36,-262 M-20,-292 C6,-304 28,-302 46,-292 M84,-276 C108,-268 126,-252 136,-232', 5, '#56516A')
    return nhoe('cvq', p(th, '#6A5A80', 0), .55, 16) + p(th, '#3E3A4A') + G.cat(ma('cv'), th, lop + x_ + mau_, 4) + phu(-104, -222, -14) + phu(-8, -266, 6) + phu(84, -252, 14) + phu(-126, -140, 8) + phu(-22, -160, -8) + phu(62, -176, 10) + phu(132, -166, -10) + phu(18, -92, 5) + phu(-66, -80, -6)


def han_mi():
    """1052: "yêu thú có thân thể trong suốt như sữa", "đôi mắt đỏ mọc ở hai bên đầu". Thân trơn trắng sữa hơi trong, đầu tròn dẹt, mắt đỏ lồi ở hai mép đầu; sương lạnh mờ dưới chân."""
    F, DM, S = '#EEF4F8', '#CBDCE8', '#FFFFFF'
    h = p('M0,-60 C46,-60 84,-34 84,0 C84,36 44,56 0,56 C-44,56 -84,36 -84,0 C-84,-34 -46,-60 0,-60Z', F) + G.p('M-52,-34 C-30,-50 10,-50 30,-42 C6,-40 -26,-34 -46,-18Z', '#FFFFFF', 0)
    h += d.doi_(e(79, -8, 16, 19, '#D8262E', 3.4) + e(82, -7, 6.4, 10, '#3A0A10', 0) + e(75, -16, 4, 5, '#FFFFFF', 0) + e(8, 18, 3, 4, '#7E94A8', 0)) + n_('M-26,34 Q0,46 26,34', 3.2, '#5A7086')
    s = duoi_cut(thu((F, DM, S), h, 'hm', y_dau=-166, bo_nguc=True))
    s = sang_vien(tren_minh(s, p('M40,-160 C80,-172 120,-172 146,-150 C120,-152 80,-148 50,-134Z', '#FFFFFF', 0)), '#6E8AA2')
    return nhoe('hms', e(10, -10, 170, 26, '#DDF0FA', 0), .9, 10) + f'<g opacity=".86">{s}</g>'


def thuong_boi():
    """1057: chỉ có tên và việc hóa lão ông. Thương bối thanh lang: sói xanh, lưng xám bạc (thương)."""
    F, DM, S = '#4E93A0', '#2C5C68', '#D8ECEA'
    s = soi(F, DM, S, '#E8C83A')
    return G.dat(0, 0, 1.06, tren_minh(s, p('M20,-190 L180,-190 L180,-132 L168,-120 L160,-134 L148,-114 L138,-130 L124,-110 L112,-128 L98,-110 L86,-128 L72,-112 L60,-130 L46,-116 L20,-130Z', '#B9C4CC', 0) + n_('M70,-160 L82,-146 M96,-164 L108,-150 M122,-164 L134,-150 M146,-152 L156,-140', 3, '#8796A0')))


def tam_muc():
    """1136: Tam Mục Yêu Thú bị Hàn Lập đánh chết trước đây, yêu mục mang huyết mạch Thử Liệt; mắt thứ ba chưa sinh thành hoàn toàn (DB), vẽ hé một nửa. Loài và màu tự chọn."""
    F, DM, S = '#7F9A78', '#4C6348', '#DDE6CF'
    s = G.bo(thu_goc((F, DM, S), '#F2C23A'), 'M-11,-232')
    m3 = p('M-22,-204 C-12,-218 12,-218 22,-204 C12,-194 -12,-194 -22,-204Z', '#F6E9DC', 3.2) + e(0, -203, 7, 8, '#B8202A', 0) + e(0, -203, 2.4, 6.4, '#17191F', 0) + p('M-23,-204 C-12,-220 12,-220 23,-204 C12,-207 -12,-207 -23,-204Z', DM, 2.6)
    van = p('M64,-172 L76,-138 L84,-172Z M96,-174 L106,-136 L114,-174Z M152,-134 L122,-124 L152,-114Z M150,-96 L126,-90 L148,-80Z M-60,-70 L-36,-62 L-58,-54Z M62,-70 L38,-62 L60,-54Z', DM, 0)
    return d.T(trong_dau(tren_minh(s, van), m3))


def tam_dai():
    """739: ba linh thú cầm đầu của Ngự Linh Tông: long mã thú "thân phi giáp lân", song đầu yêu sư lục mao, bọ cạp "Toàn thân đỏ đậm" nọc đen. Gộp ba hình đã vẽ."""
    from dot4 import long_ma_thu
    from dot4_11 import hat_do
    return G.dat(-98, -118, .56, long_ma_thu()) + G.dat(92, -96, .56, yeu_su()) + G.dat(-10, 0, .56, hat_do())


DS = [('song đầu yêu sư', yeu_su), ('hoang dã cự thú', hoang_da), ('phi thử của Tử Linh', phi_thu), ('Hỏa Anh thú', hoa_anh), ('Thiết Đề Thú', thiet_de), ('Thanh Phong Ngưu', thanh_phong_nguu),
      ('Thiết Giác tê', thiet_giac_te), ('thạch linh', thach_linh), ('cự vật', cu_vat), ('Hàn mị', han_mi), ('Thương bối thanh lang', thuong_boi), ('Tam Mục Yêu Thú', tam_muc), ('trấn tông tam thú', tam_dai)]
