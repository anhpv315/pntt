"""Lô 4-13 linh thú đợt 4. Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-13.md."""
from bo4 import *


def bang_bao():
    """1961: Băng Bào thú, ma thú hiếm, tinh hạch lam trong suốt tỏa hàn khí (không tả hình). Suy từ tên: báo băng; thân trắng lam đốm hoa băng, tinh hạch lam giữa trán, hàn khí mờ dưới chân (tự chọn)."""
    s = G.bo(thu_goc(('#E4EEF6', '#A9C0D4', '#FFFFFF'), '#4FA8DC'), 'M-11,-232', 'M-28,-100')
    than_d = G.duong(s, 'M-40,-128')
    hoa = lambda x, y, k: G.dat(x, y, k, n_('M-9,-4 A9,8 0 0 1 2,-9 M8,-4 A9,8 0 0 1 5,8 M-3,9 A9,8 0 0 1 -10,3', 4, '#5E8CB4'))
    dom = ''.join(hoa(x, y, k) for x, y, k in ((66, -140, 1), (94, -156, .9), (124, -146, 1), (84, -118, .9), (112, -118, 1), (140, -122, .8), (144, -92, .8), (-50, -76, .7), (-34, -52, .6), (40, -72, .7), (52, -48, .6), (150, -196, .6), (156, -218, .55)))
    i = s.index(d.DAU01)
    than = s[:i] + f'<clipPath id="bb-t"><path d="{than_d}"/></clipPath><g clip-path="url(#bb-t)">{dom}</g>'
    tran = p('M0,-222 L11,-208 L0,-190 L-11,-208Z', '#5AB8F0', 3) + n_('M-3,-212 L-3,-204', 2.4, '#FFFFFF') + d.doi_(e(34, -206, 4, 3, '#5E8CB4', 0) + e(48, -196, 4, 3, '#5E8CB4', 0) + e(60, -146, 3.4, 2.8, '#5E8CB4', 0) + e(66, -160, 3.4, 2.8, '#5E8CB4', 0))
    j = s.rindex('</g></g>')
    han = ''.join(e(x, 2, 50, 18, '#FFFFFF', 0) for x in (-90, -20, 50, 120))
    return d.T(than + s[i:j] + tran + '</g></g>') + nhoe('bb-h', han, .75, 9)


def luc_thu_thu():
    """2198: Huyết Diễm Lục Thủ Thù, chân linh thượng cổ (chỉ có tên). "Lục Thủ" hiểu là sáu đầu như "Tam Thủ" ở bản dịch này; "Huyết Diễm": thân đỏ máu, ngọn huyết diễm mờ phía sau. Sáu đầu nhện xếp quạt trước bụng."""
    F, DM = '#8E1A22', '#C8404A'
    s = nhen(F, DM, '#FFD23A', '#F6E4D0')
    s = s[:s.index('<path d="M-70,-90')]
    s += '</g>' * (s.count('<g') - s.count('</g>') - 0)
    dau = p('M0,-34 C28,-34 44,-18 42,4 C40,26 22,36 0,36 C-22,36 -40,26 -42,4 C-44,-18 -28,-34 0,-34Z', F) + d.doi_(e(15, 0, 9, 10.5, '#FFD23A', 3) + e(15, 1, 4.4, 5.8, '#1A1012', 0) + e(12.6, -3, 2, 2.4, '#FFFFFF', 0) + e(29, -10, 4.4, 5, '#FFD23A', 2.6) + e(8, -18, 3.8, 4.4, '#FFD23A', 2.6) + p('M4,24 C14,24 18,38 8,48 C8,40 4,36 2,32Z', '#F6E4D0', 2.6))
    vt = ((-96, -150, .72), (96, -150, .72), (-66, -92, .84), (66, -92, .84), (0, -128, .82), (0, -66, 1.06))
    co = ''.join(d.ong(f'M0,-120 L{x * .8:.0f},{y}', 22, F) for x, y, _ in vt[:4])
    hoa = p('M0,-226 C14,-214 14,-200 0,-190 C-14,-200 -14,-214 0,-226Z', '#FF6A4A', 2.8) + d.doi_(n_('M22,-222 C44,-212 58,-196 62,-180', 4, '#FF6A4A'))
    return aura_ngon('ltt', 0, -6, 1.3, .9, '#E0484A', '#FF8A7A') + s + hoa + co + ''.join(G.dat(x, y, k, dau) for x, y, k in vt)


def thien_muc_thu():
    """2198: Thiên Mục Ta Thù, loài tổ huyết thống của Thạch Tâm (chỉ có tên): nhện nghìn mắt. Nhện xám tím, mắt to nhỏ kín bụng, mắt chính vàng."""
    m = lambda x, y, r: e(x, y, r, r * 1.05, '#F2E6B0', 2.6) + e(x, y, r * .52, r * .66, '#8A3AC0', 0) + e(x, y, r * .22, r * .42, '#17141F', 0) + e(x - r * .3, y - r * .35, r * .2, r * .22, '#FFFFFF', 0)
    mat_ = ''.join(m(*q) for q in ((0, -192, 15), (-32, -206, 9.5), (32, -206, 9.5), (-46, -178, 12), (46, -178, 12), (-22, -170, 7.5), (22, -170, 7.5), (0, -220, 7.5), (-62, -154, 7.5), (62, -154, 7.5), (-16, -212, 5), (16, -212, 5), (-60, -196, 6), (60, -196, 6), (0, -164, 6), (-38, -156, 5.5), (38, -156, 5.5)))
    return G.bo(nhen('#6E6684', '#A9A0C0', '#F2C23A', bung=mat_), 'M14,-222', 'M0,-226 C9')


def ngan_cuong_chu():
    """2203: hư ảnh "một con nhện hai đầu màu bạc nhạt" trên Bàn ti phiên. Nhện bạc, hai đầu cạnh nhau, tơ bạc mảnh phía sau."""
    F = '#C9D1DA'
    s = nhen(F, '#8E9AA8', '#4FA8DC')
    i = s.index('<path d="M-70,-90')
    than, dau = s[:i], s[i:]
    dau = dau[:dau.rindex('</g>')]
    to_ = n_('M0,-300 V-10 M-180,-290 L180,-20 M180,-290 L-180,-20 M-196,-150 H196', 2.4, '#D5DCE4') + n_('M0,-262 L84,-226 L128,-150 L84,-74 M0,-262 L-84,-226 L-128,-150 L-84,-74 M0,-214 L48,-194 L74,-150 M0,-214 L-48,-194 L-74,-150', 2.4, '#D5DCE4')
    hai = ''.join(G.dat(q * 50, -14, .82, dau, 0) for q in (-1, 1))
    return to_ + than + d.doi_(n_('M60,-206 C70,-194 74,-180 74,-168', 5, '#FFFFFF')) + hai + '</g>'


def ho_duoi_hat():
    """2203: "vô số quái thú đầu hổ đuôi bọ cạp". Thân và đầu hổ khung 01 vàng cam vằn đen, chữ vương, đuôi bọ cạp nhiều đốt cong qua lưng."""
    F = '#E8983A'
    s = G.bo(thu_goc((F, '#B06A1E', '#FBE8C4'), '#F2E04A'), 'M-11,-232', 'M-28,-100')
    than_d = G.duong(s, 'M-40,-128')
    vach = p('M64,-166 L74,-128 L82,-168Z M92,-172 L100,-134 L110,-172Z M150,-128 L118,-120 L150,-110Z M148,-92 L122,-88 L146,-78Z M-60,-70 L-36,-64 L-58,-56Z M60,-70 L36,-64 L58,-56Z', '#2A2326', 0)
    dot = ((132, -170, 19), (152, -198, 18), (160, -230, 17), (154, -262, 16), (134, -286, 15), (106, -296, 14))
    duoi = p('M104,-306 C82,-310 64,-296 60,-268 C74,-280 90,-284 108,-284Z', '#7A2A1E', 3.4) + ''.join(e(x, y, r, r, '#8E4A26') for x, y, r in reversed(dot))
    van = n_('M-16,-214 L16,-214 M-13,-203 L13,-203 M-16,-192 L16,-192 M0,-214 L0,-192', 5, '#2A2326') + d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z M50,-216 L38,-196 L58,-206Z', '#2A2326', 0))
    i, j = s.index(d.DAU01), s.rindex('</g></g>')
    # đuôi khung được đốt đuôi đầu tiên và lưng che: cắt phần đuôi cũ bằng clip
    than = s[:i]
    k = than.index('<path d="M-40,-128')
    kk = than.index('/>', k) + 2
    cat_ = f'<clipPath id="hdh-c"><path d="M-200,-400 L96,-400 L96,-186 L300,-186 L300,60 L-200,60Z"/></clipPath><g clip-path="url(#hdh-c)">{than[k:kk]}</g>'
    than = than[:k] + duoi + cat_ + e(127, -178, 23, 21, '#8E4A26') + n_('M112,-182 Q127,-170 142,-184', 2.8, '#5E2E18') + than[kk:]
    return G.dat(-8, 0, .98, d.T(than + f'<clipPath id="hdh-t"><path d="{than_d}"/></clipPath><g clip-path="url(#hdh-t)">{vach}</g>' + s[i:j] + van + '</g></g>'))


def nhen_gai_xanh():
    """2203: "Bốn con nhện to bằng đầu người, toàn thân là gai nhọn xanh biếc". Nhện xanh sẫm, gai xanh biếc tua quanh bụng và trên chân."""
    import math
    gai = ''.join((lambda c, s_: p(f'M{74 * c - 7 * s_:.1f},{-160 + 70 * s_ + 7 * c:.1f} L{(112 if i % 2 else 100) * c:.1f},{-160 + (108 if i % 2 else 96) * s_:.1f} L{74 * c + 7 * s_:.1f},{-160 + 70 * s_ - 7 * c:.1f}Z', '#4FE0B0', 2.8))(math.cos(math.radians(-200 + i * 14.6)), math.sin(math.radians(-200 + i * 14.6))) for i in range(16))
    tren = ''.join(p(f'M{x - 6},{y + 4} L{x},{y - 16} L{x + 6},{y + 4}Z', '#4FE0B0', 2.4) for x, y in ((-40, -186), (0, -196), (40, -186), (-22, -164), (22, -164), (-54, -160), (54, -160)))
    s = G.bo(nhen('#2E6E66', '#1F4E4A', '#F2C23A', bung=tren), 'M14,-222', 'M0,-226 C9')
    i = s.index('<ellipse cx="0" cy="-160"')
    chan = d.doi_(''.join(p(f'M{x - 5},{y + 3} L{x + a},{y - 14} L{x + 5},{y + 3}Z', '#4FE0B0', 2.2) for x, y, a in ((74, -164, -6), (92, -190, -4), (122, -170, 12), (80, -118, -4), (118, -120, 14), (128, -80, 14))))
    return s[:i] + chan + gai + s[i:]


def nhen_ngoc():
    """2226: "một con Nhện nhỏ trắng như ngọc dài hơn một thước ... toàn thân óng ánh như ngọc bích, hai bên mắt có ngọn lửa màu tím quỷ dị chớp động". Nhện ngọc trắng ánh lục nhạt, lửa tím mờ hai bên mắt."""
    s = nhen('#EDF7F0', '#A9D8BE', '#8A4AE0', bung=n_('M-50,-186 C-44,-202 -32,-212 -18,-216', 6, '#FFFFFF') + d.doi_(n_('M26,-140 C44,-148 56,-160 60,-174', 3, '#A9D8BE')))
    lua_ = nhoe('nn-l', d.doi_(G.p('M50,-78 C40,-104 50,-128 66,-150 C68,-136 74,-132 80,-128 C82,-140 86,-148 92,-154 C100,-128 92,-92 72,-76Z', '#A45AF0', 0) + G.p('M58,-84 C54,-102 60,-114 70,-126 C74,-112 80,-100 72,-86Z', '#E0BCFF', 0)), .85, 3)
    return G.dat(0, 0, .86, s + d.T(lua_))


def quai_lang():
    """2229: "mấy cỗ tàn thi của quái thú giống lang mà không phải lang" bên hồ dung nham, thám tử của tộc Tu La Thù. Dáng lang chuẩn, xám nâu tro; khác sói ở bốn mắt đỏ và gai cứng dọc lưng (tự chọn, gợi liên hệ tộc nhện)."""
    F, DM, Y = '#7E7068', '#564A44', '#CFC0B2'
    s = d.mat_tron(d.dau_soi(G.to(G.doc('01'), {'#F0B72F': F, '#B9822A': DM, '#FFE08A': Y, '#D3DBE6': '#E8322E'}), Y), '#E8322E', .7)
    s = d.lang(s, F, Y)
    gai = ''.join(p(f'M{x - 9},{y + 8} L{x + 5},{y - 26} L{x + 11},{y + 5}Z', '#3A302C', 3) for x, y in ((58, -142), (76, -152), (95, -160), (113, -166)))
    s = G.truoc(s, '<path d="M-40,-128', gai)
    j = s.rindex('</g></g>')
    return d.T(s[:j] + d.doi_(e(21, -196, 6, 6.6, '#E8322E', 2.8) + e(21, -196, 2.4, 3.6, '#1A1012', 0)) + s[j:])


def hat_den_toa_ky():
    """2287: "Lão giả có tấm bia đá cổ ngồi trên đầu bọ cạp đen", một trong Vu Linh tam thánh. Bọ cạp đen khổng lồ, phù văn vu tím sẫm, tấm đệm ngồi trên đầu (yên tọa kỵ, trung tính)."""
    van = n_('M-46,-92 C-40,-104 -34,-108 -26,-108 M46,-92 C40,-104 34,-108 26,-108', 3.2, '#9A6AC8')
    dem = p('M-34,-122 C-36,-140 36,-140 34,-122 C20,-114 -20,-114 -34,-122Z', '#8A2A34', 3.2) + n_('M-28,-124 C-14,-119 14,-119 28,-124', 2.4, '#E0B45A') + d.doi_(n_('M32,-120 L36,-110', 3, '#E0B45A'))
    return G.dat(0, 0, 1.06, sang_vien(bo_cap('#2B2D35', '#17181D', '#B9BCC6', '#E8902E', noc='#5A2E7A', lung=van)) + d.T(dem))


def chon_bac():
    """2307, 2311: tiểu thú hóa "một con Chồn lớn màu bạc có hai cánh thịt mọc sau lưng", "hồ quang màu bạc lượn lờ xung quanh". Dáng ngồi thu_ngoi lông bạc, má trắng, đuôi xù; hai cánh màng, tia bạc theo dáng tia đã chốt."""
    m = K.M('#D3DAE2', '#FFFFFF', '#9AA6B4', mat='#3A4A6A', vien='#2A2E33')
    s = K.thu_ngoi(m)
    c = canh_thit('#B9A9B4', '#8A7886')
    canh = canh_o(c, 40, -118, 1.02, goc=-4) + canh_o(c, -40, -118, 1.02, True, -4)
    i = s.index('/>') + 2
    tia = tia_set(((-150, -72, .7, 6), (150, -66, .7, -8), (-128, -226, .62, 14), (134, -236, .62, -10)), '#FFFFFF', '#6E86B4')
    return G.dat(0, 0, .92, s[:i] + canh + s[i:] + tia)


def than_lan_hai_dau():
    """2311-2312: thằn lằn khổng lồ hai đầu đỏ sẫm, trong miệng lửa đỏ và hắc khí. Thân khung 14 đỏ sẫm; đầu thứ hai là chính đầu khung, chếch lên sau đầu thứ nhất; một miệng lửa, một miệng khói đen."""
    s = G.to(G.doc('14'), {'#3F5732': '#5E1614', '#66864A': '#9A2A22', '#DCE3B0': '#EBC49A', '#F0B83A': '#F2D23A'})
    # user 2026-12-27: đầu thứ hai chỉ chếch nhẹ lên trên, gần đè lên đầu thứ nhất; gốc nằm trong vai, không cổ riêng
    dau2 = f'<clipPath id="tlh-c"><rect x="-200" y="-130" width="161" height="124"/></clipPath><g clip-path="url(#tlh-c)">{bo_bong(s)}</g>'
    xoay = lambda x: f'<g transform="translate(6,-20) rotate(20 -40 -58)">{x}</g>'
    khoi_ = nhoe('tlh-k', G.p('M-148,-32 C-174,-46 -190,-32 -212,-38 C-204,-24 -212,-14 -216,-4 C-190,0 -166,-6 -148,-18Z', '#1E1A20', 0), .75, 4)
    lua_ = nhoe('tlh-l', G.p('M-150,-32 C-176,-44 -190,-30 -214,-34 C-204,-22 -210,-14 -218,-6 C-190,-2 -166,-6 -150,-18Z', '#FF6A2A', 0) + G.p('M-150,-29 C-168,-36 -178,-26 -194,-26 C-184,-14 -166,-12 -150,-20Z', '#FFD05A', 0), .95, 3)
    return G.dat(20, 0, 1.08, d.T(xoay(khoi_ + dau2) + s + lua_))


DS = [('Băng Bào thú', bang_bao), ('Huyết Diễm Lục Thủ Thù', luc_thu_thu), ('Thiên Mục Ta Thù', thien_muc_thu), ('Ngân Cương chu', ngan_cuong_chu), ('đầu hổ đuôi bọ cạp', ho_duoi_hat),
      ('nhện gai xanh', nhen_gai_xanh), ('nhện nhỏ của Tộc mẫu', nhen_ngoc), ('quái thú giống lang', quai_lang), ('bọ cạp đen (tọa kỵ)', hat_den_toa_ky), ('con chồn', chon_bac),
      ('thằn lằn hai đầu', than_lan_hai_dau)]
