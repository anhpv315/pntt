"""Lô 4-20 linh thú đợt 4 (Minh Trùng, Nhân Diện Trùng, Minh Trùng Mẫu, cự trùng). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-20.md."""
import dot_bu
from bo4 import *
from dot4_14 import minh_trung_mat_nguoi


def _doi_mau(s, mau):
    for a, b in mau.items():
        s = s.replace(a, b)
    return s


def minh_cao_cap():
    """2152: Minh Trùng cao cấp hơn mười trượng, xanh biếc, hai chân trước như gọng kìm, miệng đầy răng nhọn, phun cột sáng xanh biếc. Dáng Minh Trùng đã duyệt, đổi lưỡi hái thành gọng kìm."""
    s = _doi_mau(D1.minh_trung(), {'#8B8D94': '#2FA08E', '#C6C8CE': '#9BE6D4', '#54565E': '#1A6258', '#C9CCD4': '#CFF3EA', '#D8352E': '#F2D23A'})
    kim_ = 'M102,-196 C84,-232 90,-272 118,-292 C112,-266 116,-248 126,-236 C132,-256 148,-272 174,-276 C164,-256 166,-222 146,-200 C132,-186 110,-184 102,-196Z'
    s = s.replace('M104-200C96-240 120-276 164-288C146-264 140-246 142-230C146-212 136-196 122-192C112-190 106-194 104-200Z', kim_)
    cot = lambda w, m: G.p(f'M{-w * .4:.0f},-176 L{w * .4:.0f},-176 L{w},4 Q0,{10 + w * .2:.0f} {-w},4Z', m, 0)
    return G.dat(0, 0, 1.12, s + nhoe('mcc1', cot(46, '#4AE8D0') + e(0, 2, 74, 14, '#4AE8D0', 0), .62, 7) + nhoe('mcc2', cot(20, '#EFFFFA'), .9, 4))


def _nhan_dien(giap=None, con='#6E5236', con_dam='#4A3522', toc=None):
    """Nhân Diện Trùng: dáng minh_trung_mat_nguoi đã duyệt; user 2026-12-29: nét đầu mảnh, hai bàn tay nắm ống côn."""
    s = minh_trung_mat_nguoi()
    if toc:
        s = s.replace('#5E9E48', toc)
    s = re.sub(r'<path[^>]*d="M104-200C96-240[^>]*/>', '', s)
    gay = p('M-9,96 C-12,96 -14,90 -13,84 L-19,-112 C-19,-126 19,-126 19,-112 L13,84 C14,90 12,96 9,96Z', con, 3.6) + n_('M-18,-92 Q0,-84 18,-92 M-17,-74 Q0,-66 17,-74 M-13,70 Q0,76 13,70', 3.4, con_dam) + n_('M-8,-104 L-5,40', 3, '#FFFFFF').replace('/>', ' opacity=".28"/>')
    ban = p('M-22,-14 C-22,-26 18,-26 22,-14 C28,4 22,22 4,24 C-16,24 -26,6 -22,-14Z', '#CDB08E', 3.6) + n_('M-20,-6 Q-2,0 14,-6 M-20,6 Q-4,12 12,6 M8,-20 C24,-16 26,-2 16,4', 3)
    s = s + d.doi_(G.dat(124, -214, 1, gay, 14) + G.dat(119, -196, 1, ban, 14))
    return _doi_mau(s, giap) if giap else s


def nhan_dien_trung():
    """2156: Nhân Diện Trùng, mặt đàn ông xấu xí, giáp bóng, mỗi chân trước cầm một côn thô."""
    return _nhan_dien()


def nhan_dien_dau_dan():
    """2156: con đầu đàn to nhất, giáp xác lam nhạt, chân ngăm đen, cặp côn đen tuyền."""
    return G.dat(0, 0, 1.04, _nhan_dien({'#434A5A': '#2A2C36', '#565E70': '#6E9CC0', '#616A7D': '#7FB0D2', '#6C7486': '#8EC0E0', '#78819A': '#A4D0EA', '#AEB7C8': '#DDF1FB'}, con='#25262E', con_dam='#6A7080'))


def trung_mat_nguoi():
    """2159: hai con trùng mặt người đen thui. Hai con so le; user 2026-12-29: bàn tay cầm ống côn."""
    den = {'#434A5A': '#1F2028', '#565E70': '#282A33', '#616A7D': '#2F313C', '#6C7486': '#363946', '#78819A': '#3F4250', '#AEB7C8': '#7E8598'}
    con = lambda: _nhan_dien(den, con='#25262E', con_dam='#6A7080')
    return G.dat(-84, -150, .66, bo_bong(con())) + G.dat(56, 0, .78, con())


NGOC, NGOC_D, VANG_ = '#F8F6F1', '#D5CFC4', '#F0B82E'


def _van_vang(ds):
    """Ký hiệu vàng trên thân mẫu trùng: móc xoáy nhỏ có quầng."""
    return ''.join(chop(f'vv{abs(x)}{abs(y)}', x, y, 16, 14, '#FFDC6A', .7, 5) + n_(f'M{x - 9},{y + 7} C{x - 12},{y - 8} {x + 8},{y - 12} {x + 9},{y} C{x + 9},{y + 8} {x - 2},{y + 8} {x - 1},{y + 1}', 3.6, '#D8921A') for x, y in ds)


def xac_mau():
    """2160: cái xác Minh Trùng Mẫu, trắng noãn như ngọc, cực mập như con tằm lớn, đầu thụt vào thân không thấy, ký hiệu vàng sáng lập lòe. Nằm ngang, đốt mập, đầu trước chỉ còn nếp thụt."""
    ds = ((166, -46, 44), (120, -62, 60), (62, -76, 74), (-4, -82, 80), (-70, -78, 76), (-128, -66, 64))
    s = ''.join(e(x, y, r * .92, r, NGOC, 3.8) + n_(f'M{x + r * .1:.0f},{y - r * .82:.0f} C{x + r * .5:.0f},{y - r * .7:.0f} {x + r * .66:.0f},{y - r * .4:.0f} {x + r * .7:.0f},{y - r * .1:.0f}', 5, NGOC_D) for x, y, r in ds)
    thut = e(-156, -62, 24, 30, '#DDD6CA', 3.4) + e(-160, -62, 13, 18, '#B9B0A2', 2.8) + n_('M-160,-104 L-157,-94 M-184,-88 L-176,-80 M-186,-40 L-177,-46 M-160,-20 L-157,-30', 3.4, '#8E867A')
    chan = ''.join(p(f'M{x - 9},-10 C{x - 11},6 {x + 11},6 {x + 9},-10Z', NGOC_D, 3.2) for x in (-120, -70, -16, 40, 96, 140))
    return BONG_DAT(176) + chan + s + thut + _van_vang(((-92, -112), (-34, -60), (-20, -128), (34, -98), (74, -54), (98, -102), (136, -60)))


def phu_thon():
    """2165: Phó Thốn Điệu, chỉ nhắc tới xác, không tả hình. Dùng hình bóng không xác định đã duyệt."""
    return dot_bu.bong_khong_ro()


def hai_cot_mau():
    """2165, 2168: hài cốt Minh Trùng Mẫu, sâu ba đầu, "hai lớn một nhỏ": đầu giữa là mặt cô gái che mạng bạc, hai đầu kia dữ tợn, vô số mắt lớn nhỏ nhắm lại, vảy nhọn năm màu; thân bóng như thủy tinh trắng; bốn đôi cánh trắng ngà như cánh ve có ký hiệu năm màu."""
    NAM = ('#E8544A', '#F2C23A', '#4FB56A', '#3F9ADA', '#A86AD8')
    dom = ''.join(e(x, y, 5, 5, m, 2) for (x, y), m in zip(((52, -28), (76, -12), (98, -26), (74, -38), (112, -10)), NAM))
    c = G.p('M0,0 C26,-34 90,-58 134,-40 C144,-20 110,8 60,14 C30,18 8,12 0,0Z', '#FBF7EA', 3.2) + n_('M8,-3 C44,-24 82,-36 122,-34 M22,3 C54,-4 86,-10 116,-20', 2.3, '#C9C0A8') + dom
    canh = d.doi_(''.join(G.dat(26, y, k, c, g) for y, k, g in ((-150, 1.3, -50), (-140, 1.38, -24), (-122, 1.3, 2), (-104, 1.12, 26))))
    T_ = 'M0,-206 C52,-206 78,-168 76,-120 C74,-66 50,-16 0,2 C-50,-16 -74,-66 -76,-120 C-78,-168 -52,-206 0,-206Z'
    than = p(T_, '#F4F8FB') + G.cat('hcm', T_, ''.join(n_(f'M-90,{y - 14} Q0,{y + 18} 90,{y - 14}', 4, '#A9BCCB') for y in (-124, -92, -60, -30)) + G.p('M-62,-130 C-60,-90 -48,-52 -26,-24 L-14,-30 C-34,-58 -46,-94 -46,-130Z', '#FFFFFF', 0), 3.8)
    def quai(goc):
        gai = ''.join(G.dat(0, 0, 1, p('M-11,-46 L0,-78 L11,-46Z', NAM[i % 5], 3), g) for i, g in enumerate(range(-100, 101, 25)))
        mat_ = ''.join(p(f'M{x - w},{y} Q{x},{y - w} {x + w},{y} Q{x},{y + w * .8:.0f} {x - w},{y}Z', '#C9D6E0', 2.4) + n_(f'M{x - w},{y} Q{x},{y + w * .8:.0f} {x + w},{y}', 3.4) for x, y, w in ((-20, -8, 14), (20, -8, 14), (0, -28, 10), (-30, -30, 7), (30, -30, 7), (-38, 8, 6), (38, 8, 6), (0, -2, 5)))
        mieng = p('M-28,18 Q0,8 28,18 Q24,42 0,42 Q-24,42 -28,18Z', '#4A2A3A', 3) + ''.join(p(f'M{x - 5},15 L{x},29 L{x + 5},15Z', '#FFFFFF', 2) for x in (-17, -6, 6, 17))
        return gai + e(0, 0, 56, 52, '#EEF4F8') + mat_ + mieng
    co_gai = dau_k6('Bạch Mộng Hinh', 0, -226, 44)
    mang = G.p('M-40,-218 Q0,-206 40,-218 C40,-196 26,-172 0,-162 C-26,-172 -40,-196 -40,-218Z', '#D9E0EA', 3) + n_('M-22,-208 C-20,-194 -14,-182 -6,-174 M22,-208 C20,-194 14,-182 6,-174 M0,-206 V-178', 2.2, '#9AA8BA')
    return BONG_DAT(90) + canh + than + G.dat(-86, -238, 1, quai(0), -14) + G.dat(86, -238, 1, quai(0), 14) + G.dat(0, 6, 1, co_gai + mang)


def ong_mat_van():
    """2191: ong Mật Vân, loài ong nhỏ rất độc sinh từ màn sương độc lục nhạt. User 2026-12-29: mẫu ong đã duyệt, sọc lục đen (màu hệ độc, tự chọn), đốm độc; đàn nhỏ trong sương lục."""
    dom = ''.join(e(x, y, 4.4, 4.4, '#5A8A20', 0) for x, y in ((-18, -112), (20, -108), (0, -40)))
    con = lambda k, x, y, r=0, mo=dom: G.dat(x, y, k, ong_mau('#A8D04A', '#26331C', '#EEF8DC', '#F2E24A', GAN='#8AB06A', LONG='#F0FAD0', kim='#4A7A1E', tren=mo), r)
    suong = ''.join(e(x, y, r, r * .72, '#A6DC8A', 0) for x, y, r in ((-110, -90, 80), (0, -60, 100), (112, -100, 80), (-90, -230, 80), (80, -250, 84), (0, -170, 100)))
    nho = ''.join(con(*q) for q in ((.24, -142, -236, -14), (.22, -46, -290, 8), (.22, 62, -286, -8), (.24, 146, -228, 14), (.24, -130, -66, -12), (.24, 132, -62, 12)))
    return nhoe('omv', suong, .66, 18) + nho + con(.82, 0, -38)


def bo_tot_ong():
    """2203: quái vật dài mấy trăm trượng vừa giống trùng vừa giống thú, cánh ve và sừng, da lông và móng vuốt, "dung hợp từ bò tót và ong mật". Mình thú có sọc ong, đầu bò tót, cánh ve sau lưng (màu nâu vàng tự chọn)."""
    soc = ''.join(n_(f'M{x},-190 C{x + 14},-140 {x + 10},-90 {x - 8},-52', 15, '#3A2A1C') for x in (62, 96, 130))
    canh = '<g opacity=".9">' + ''.join(G.dat(x, y, k, G.p('M0,0 C26,-34 90,-58 134,-40 C144,-20 110,8 60,14 C30,18 8,12 0,0Z', '#EEF6E8', 3.2) + n_('M8,-3 C44,-24 82,-36 122,-34 M22,3 C54,-4 86,-10 116,-20 M58,-22 L66,8 M90,-32 L94,0', 2.3, '#A8A878'), g) for x, y, k, g in ((34, -150, 1.2, -56), (48, -144, 1.15, -28))) + '</g>'
    s = thu(('#D99A2E', '#8E5E1C', '#F2D28A'), dau_trau('#6E4A26', '#C9A070', '#E8402E', sung='#3A3230'), 'bto', k_dau=.98, y_dau=-176, sau_than=canh)
    m = re.search(r'<path[^>]*d="(M-40,-128[^"]*)"[^>]*/>', s)
    return G.dat(0, 0, 1.06, s[:m.end()] + G.cat('bto-soc', m.group(1), soc, 3.8) + s[m.end():])


def ba_cu_trung():
    """2283: ba cự trùng trong đầm lầy: con rết lớn quanh thân lượn lờ quang điện màu lam, bọ cạp lớn cuồn cuộn hắc khí, cự mãng đầu dẹp hiếm thấy. Gộp ba con so le; màu thân tự chọn."""
    ret_ = bo_bong(ret('#8E5A3A', '#D8A878', '#5E3420', '#6E3E22', '#F2D23A')) + tia_set(((-74, -78, .42, 30), (62, -44, .42, -30), (-20, -36, .36, 80)), '#E4F4FF', '#2E7AD0')
    cap = sang_vien(bo_cap('#3A3A46', '#24242C', '#6E7080', '#F0483A'), '#7A8092')
    khi = ''.join(e(x, y, r, r * .8, '#1E1E26', 0) for x, y, r in ((-90, -70, 60), (90, -70, 60), (0, -160, 70), (-60, -190, 50), (70, -190, 50)))
    man = ran_mau('#6E8A4A', '#D8DCA8', '#46602C', '#F2B42A')
    return G.dat(-104, -212, .56, chop('bct-r', 0, -120, 150, 130, '#8AC4F6', .5, 16) + ret_) + G.dat(96, -178, .54, bo_bong(man)) + G.dat(-6, 0, .72, nhoe('bct-k', khi, .55, 14) + cap)


def thon_cot():
    """2287: Thôn Cốt Điệp cỡ ngón cái, ngoài thân xương trắng như ngọc, lửa xanh chớp động. Bướm trắng ngọc, gân cánh như xương, lửa xanh một ngọn phía sau."""
    van = n_('M34,-160 C56,-190 84,-218 122,-230 M34,-156 C64,-164 90,-164 116,-168 M38,-132 C52,-112 62,-96 68,-82 M40,-136 C66,-132 88,-124 106,-112', 7, '#C9C4B6') + n_('M34,-160 C56,-190 84,-218 122,-230 M34,-156 C64,-164 90,-164 116,-168 M38,-132 C52,-112 62,-96 68,-82 M40,-136 C66,-132 88,-124 106,-112', 3, '#FFFFFF')
    lua = aura_ngon('tcd', 0, -10, 1.14, 1.0)
    for a in set(re.findall(r'#[0-9A-Fa-f]{6}', lua)):
        lua = lua.replace(a, '#6AC8F2')
    return chop('tcd2', 0, -14, 84, 26, '#6AC8F2', .7, 9) + lua + G.dat(0, -44, 1.04, bo_bong(nga('#ECE8DC', '#FBF9F2', '#A8A292', '#2FA8E8', van=van)))


def vo_tran():
    """2296: Vô Trần Cổ, phi trùng gần như trong suốt dài nửa tấc. Trùng bay thân trong mờ, chỉ rõ đường viền và mắt."""
    s = trung_nho('#E6F2F6', '#9FB8C4', '#F6FCFF', '#5A8AA8', 0, 0, 2.5)
    s = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1)) * .5:.1f}"', s.replace('stroke="#2A2E33"', 'stroke="#6A8896"'))
    return f'<g opacity=".62">{G.dat(0, -190, 1, s)}</g>' + n_('M-26,-196 C-32,-170 -30,-140 -20,-118', 6, '#FFFFFF') + d.sao4(-118, -236, 9, '#FFFFFF') + d.sao4(122, -160, 8, '#FFFFFF') + d.sao4(60, -300, 7, '#FFFFFF')


def bach_dau():
    """2325: Chân Linh Bách Đầu Trùng, chỉ nhắc tên. Trùng nhiều đầu theo tên: chín cổ có đốt tỏa từ một thân mập, sau xa nhỏ hơn (màu lam lục vàng tự chọn)."""
    F, BU, NG, DM = '#3F8E9A', '#BCE4DC', '#2A6672', '#22525C'
    dau = d.doi_(n_('M16,-44 C20,-64 34,-74 48,-74', 9) + n_('M16,-44 C20,-64 34,-74 48,-74', 3.6, '#E8B84A')) + e(0, 0, 54, 48, '#58AEB4') + d.doi_(e(22, -8, 13, 15, '#F6D24A', 3) + e(21, -7, 5.6, 8, '#17191F', 0) + e(18, -12, 3, 3.6, '#FFFFFF', 0) + n_('M10,-30 L36,-34', 5)) + p('M-26,18 Q0,10 26,18 Q22,38 0,38 Q-22,38 -26,18Z', '#17363C', 3) + p('M-17,15 L-12,28 L-7,14Z M7,14 L12,28 L17,15Z', '#FFFFFF', 2)
    s = ''
    for i, (x, y, k) in enumerate(((-64, -322, .5), (64, -322, .5), (0, -340, .52), (-128, -262, .58), (128, -262, .58), (-166, -172, .6), (166, -172, .6), (-62, -226, .72), (62, -226, .72))):
        a, b = co_dau(F, BU, NG, [(x * .26, -60, 26), (x * .55, -110, 22), (x * .92, (y - 110) / 2 - 6, 18), (x, y + 26, 17)], dau, k, vien='#22363C', ten=f'bd{i}', dy=0)
        s += a + b
    B_ = 'M0,-128 C64,-128 108,-92 108,-48 C108,-10 60,4 0,4 C-60,4 -108,-10 -108,-48 C-108,-92 -64,-128 0,-128Z'
    than = p(B_, F) + G.cat('bd-b', B_, G.p('M-54,-128 L54,-128 C66,-60 50,0 40,10 L-40,10 C-50,0 -66,-60 -54,-128Z', BU, 0) + ''.join(n_(f'M-120,{y - 12} Q0,{y + 16} 120,{y - 12}', 4, NG) for y in (-94, -64, -34)), 3.8)
    a, b = co_dau(F, BU, NG, [(0, -70, 28), (0, -110, 24), (0, -140, 22)], dau, .92, vien='#22363C', ten='bdg', dy=0)
    return BONG_DAT(130) + s + than + G.dat(0, -4, 1, b)


def cu_trung_ngua():
    """2326: đàn cự trùng giống bọ ngựa đông như thủy triều, huyết quang nhàn nhạt; thủ lĩnh lớn gấp bốn năm lần, mặt người, hoa văn quỷ dị, đôi cánh ve, phun dịch xanh lá. Thủ lĩnh ở giữa, đàn nhỏ hai bên."""
    nho = lambda: bo_bong(ngua('#8E4A3A', '#5A241E', '#E0B09A', '#F2D23A'))
    van = n_('M-14,-96 C-4,-104 10,-98 8,-86 C6,-78 -6,-80 -4,-88 M-12,-62 C0,-70 12,-62 6,-52', 3.4, '#7E1420')
    dau = dau_k6('Ô Sửu', 0, -232, 62, toc='#4A1A1E', da='#C99A84') + n_('M-34,-226 C-44,-218 -44,-206 -34,-200 M34,-226 C44,-218 44,-206 34,-200', 4, '#8E1420')
    dich = nhoe('ctn-d', e(0, -150, 12, 26, '#7EE04A', 0), .7, 4) + p('M-10,-190 C-16,-172 -26,-156 -22,-146 C-17,-138 -10,-144 -8,-152 C-8,-138 -8,-126 0,-122 C8,-126 8,-140 7,-154 C10,-146 17,-140 21,-147 C25,-157 15,-172 10,-190Z', '#8EE04A', 2.6) + e(-4, -104, 5, 7, '#8EE04A', 2.4) + e(12, -116, 4, 5.5, '#8EE04A', 2.2)
    chinh = ngua('#A8443A', '#6A1E1E', '#EBC0A8', '#F2D23A', canh=canh_ve(14, -140, 1.12, -30, '#FBE9E2', '#C08A80') + canh_ve(14, -124, 1.0, 0, '#FBE9E2', '#C08A80'), them=van + dau + dich)
    return chop('ctn', 0, -130, 190, 130, '#E8483E', .4, 22) + ''.join(G.dat(x, y, k, nho()) for x, y, k in ((-172, -170, .28), (172, -170, .28), (-160, -76, .32), (160, -76, .32), (-168, 8, .34), (168, 8, .34))) + G.dat(0, 0, 1.14, chinh)


DS = [('Minh Trùng cao cấp', minh_cao_cap), ('Nhân Diện Trùng', nhan_dien_trung), ('Nhân Diện Trùng đầu đàn', nhan_dien_dau_dan), ('trùng mặt người', trung_mat_nguoi), ('cái xác Minh Trùng Mẫu', xac_mau),
      ('Phó Thốn Điệu', phu_thon), ('hài cốt Minh Trùng Mẫu', hai_cot_mau), ('ong Mật Vân', ong_mat_van), ('quái vật bò tót ong mật', bo_tot_ong), ('ba cự trùng', ba_cu_trung),
      ('Thôn Cốt Điệp', thon_cot), ('Vô Trần Cổ', vo_tran), ('Chân Linh Bách Đầu Trùng', bach_dau), ('cự trùng giống bọ ngựa', cu_trung_ngua)]
