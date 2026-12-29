"""Lô 4-30 linh thú đợt 4 (vượn, khỉ, gấu). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-30.md."""
from thu4 import *


def hoa_vuon():
    """1190: "hoả vượn dài cả trượng" trong Hỏa Ngục, đầu đồng tay sắt. Lông đỏ lửa, mặt màu đồng, cẳng tay sắt, một ngọn lửa mờ phía sau."""
    dau = G.dat(0, 0, .86, dau_vuon('#D8482A', '#B98A4A', '#D8AE6A', '#FFE14A', '#F08A3A', nanh=14) + n_('M-20,-42 Q0,-34 20,-42 M0,-38 V-22', 3, '#7E5A24'))
    return aura_ngon('hvu', 0, 6, 1.12, .96) + vuon_dau('#D8482A', '#7C8794', '#F0903E', dau, tay_sat=('#7C8794', '#C7D1DC'))


def hung_mot_sung():
    """1235: "quái thú cự hùng mà trên đầu có một cái sừng, thân cao đến hai trượng". Gấu nâu đứng (màu tự chọn), một sừng giữa trán."""
    F, S = '#6E4A34', '#C9A27E'
    sung = p('M-13,-52 C-12,-84 -4,-112 6,-130 C13,-108 16,-80 14,-52 Q0,-42 -13,-52Z', '#E8DCBE') + n_('M-11,-68 Q1,-61 14,-69 M-7,-88 Q3,-82 13,-89', 2.8, '#A8926A')
    return G.dat(0, 0, 1.06, dung(F, '#A97E5C', dau_gau(F, S, '#F2B42A', '#4A3022') + sung, da='#4A3022', k_dau=.96))


def hau_ba_dau():
    """1235: "một con yêu hầu toàn thân lông màu hồng có ba cái đầu một lớn và hai nhỏ", Kết Đan kỳ."""
    F = '#E88AA4'
    h = lambda: dau_vuon(F, '#F8DCD2', '#FFF0E8', '#8A2E6A', '#F6B4C4', nanh=12)
    dau = G.dat(-80, 20, .52, h(), -14) + G.dat(80, 20, .52, h(), 14) + G.dat(0, 0, .86, h())
    return vuon_dau(F, '#F8DCD2', '#F9C6D2', dau, duoi=duoi_khi(F))


def vien_hau():
    """1235: hơn hai mươi viên hầu màu xanh, "thân hình thật là vạm vỡ lông lá trên người thật là thô ngạnh", "hai cái răng nanh rất là sắc bén dài khoảng hai tấc"."""
    F, D_ = '#4F8A5C', '#2F5E3C'
    long_ = n_(' '.join(f'M{x},{y} L{x + (4 if x > 0 else -4)},{y + 13}' for x, y in ((-50, -140), (-56, -112), (-50, -86), (50, -140), (56, -112), (50, -86), (-40, -156), (40, -156))), 4, D_)
    dau = G.dat(0, 0, .86, dau_vuon(F, '#C9C6A0', '#E0DEBE', '#F2C23A', '#79B080', nanh=30))
    return vuon_dau(F, '#C9C6A0', '#8FBE93', dau, them=long_)


def luc_anh():
    """1286, 1288: Lục Ảnh, "cao giai ảnh tộc vô cùng khó gặp", hiện ra là "một cái lục ảnh kêu ô ô" giữa sương xám. Bóng người lục mờ, tay chi như móng, hai mắt sáng, chân tan vào sương."""
    B = 'M0,-296 C34,-296 50,-270 46,-240 C44,-224 38,-214 30,-206 C62,-200 80,-180 92,-150 C104,-122 118,-104 132,-92 C116,-92 104,-96 96,-102 C98,-90 96,-78 90,-66 C78,-92 66,-112 54,-126 C52,-84 60,-40 40,-6 C20,-24 -20,-24 -40,-6 C-60,-40 -52,-84 -54,-126 C-66,-112 -78,-92 -90,-66 C-96,-78 -98,-90 -96,-102 C-104,-96 -116,-92 -132,-92 C-118,-104 -104,-122 -92,-150 C-80,-180 -62,-200 -30,-206 C-38,-214 -44,-224 -46,-240 C-50,-270 -34,-296 0,-296Z'
    s = nhoe('la1', ''.join(e(x, y, r, r * .8, '#A9B8AE', 0) for x, y, r in ((0, -160, 130), (-70, -50, 76), (70, -50, 76))), .5, 18)
    s += nhoe('la2', G.p(B, '#2FA05A', 0), .92, 4) + nhoe('la3', G.p('M0,-270 C18,-268 24,-244 18,-214 C40,-190 34,-130 26,-70 C10,-50 -10,-50 -26,-70 C-34,-130 -40,-190 -18,-214 C-24,-244 -18,-268 0,-270Z', '#1F7A44', 0), .7, 7)
    s += nhoe('la4', d.doi_(p('M8,-250 C16,-262 30,-262 36,-254 C30,-242 16,-240 8,-250Z', '#E6FFD0', 0)), .98, 1.4)
    return s + nhoe('la5', ''.join(e(x, -2, 58, 18, '#C4CFC6', 0) for x in (-74, -20, 34, 80)), .85, 9)


def kim_mao_moc():
    """1312: "một kim sắc mộc viên bộ lông như vàng ròng đang khiêng một cây ô hắc cự phủ quanh thân ngũ sắc hà quang lưu chuyển"."""
    F = '#EDB432'
    quang = nhoe('kmq', ''.join(e(0, -160, r, r * .94, c, 0) for c, r in zip(NGU_SAC + ['#F7F3E6'], (196, 174, 152, 130, 108, 84))), .42, 9)
    riu = G.dat(88, -50, 1, n_('M0,36 V-214', 17, '#2A2E33') + n_('M0,36 V-214', 10, '#6E4C2E') + p('M-4,-206 C24,-216 54,-206 72,-180 C76,-150 70,-122 54,-104 C46,-128 26,-140 -4,-142Z', '#33353E', 3.8) + n_('M62,-178 C66,-154 62,-134 54,-120', 4, '#9AA2B2') + p('M-10,-212 H10 V-136 H-10Z', '#4A4D58', 3.4), 10)
    dau = G.dat(0, 0, .86, dau_vuon(F, '#E9CFA4', '#F8E8CC', '#E8502E', '#F8D676', nanh=14))
    return quang + vuon_dau(F, '#E9CFA4', '#F8DE98', dau, cam=riu)


def bang_vien():
    """1387: "một đám băng viên cao lớn, trong tay cầm côn bổng làm từ mộc thạch. Mỗi con đều nhe răng trợn mắt, khí thế hung hãn". Lông trắng lam, gai băng ở vai."""
    F = '#BFDDEE'
    gai = d.doi_(''.join(G.dat(x, y, 1, p('M-8,4 L-1,-34 L9,3Z', '#EAF8FF', 3) + n_('M1,-24 L3,-4', 2.2, '#8FC4E0'), g) for x, y, g in ((54, -160, 28), (70, -148, 48))))
    dau = G.dat(0, 0, .86, dau_vuon(F, '#7FA6BE', '#A9C8DA', '#E8F6FF', '#E3F2FA', nanh=18))
    return G.dat(0, 0, 1.04, vuon_dau(F, '#7FA6BE', '#E3F2FA', dau, cam=G.dat(88, -50, 1, chuy(1.05, '#8C8478', '#5E584E'), 22), them=gai))


def yeu_vien_hoa():
    """1395: "mấy viên hầu thấp bé, dưới thân là hắc sắc cự linh hoa, bộ dáng như cắm thẳng vào đất". Nửa trên khỉ lông nâu rêu (tự chọn), nửa dưới đóa hoa đen cắm đất."""
    F = '#7A7450'
    dau = G.dat(0, -196, .8, dau_vuon(F, '#D8CBA0', '#EFE6C6', '#E8502E', '#9C9670'))
    minh = p('M-40,-160 C-58,-140 -52,-96 -40,-70 L40,-70 C52,-96 58,-140 40,-160Z', F) + e(0, -108, 24, 30, '#B5AE84', 0)
    tay = d.doi_(d.ong('M44,-146 C76,-138 84,-112 72,-92', 18, F) + e(70, -88, 13, 13, '#D8CBA0', 3.4))
    canh = lambda g, k, m, t='#6A6F82': G.dat(0, -40, k, p('M0,6 C-34,-10 -38,-58 0,-92 C38,-58 34,-10 0,6Z', m) + n_('M0,-6 V-62 M-10,-22 C-16,-34 -16,-46 -11,-56 M10,-22 C16,-34 16,-46 11,-56', 2.6, t), g)
    sau_ = ''.join(canh(g, 1.02, '#2C2E39') for g in (-88, 88, -58, 58, -28, 28))
    truoc = ''.join(canh(g, .86, '#3D404E') for g in (-104, 104, -70, 70))
    dai_ = p('M-52,-52 C-46,-22 -24,-8 0,-8 C24,-8 46,-22 52,-52 C30,-36 -30,-36 -52,-52Z', '#4A4E5E')
    canh_truoc = ''.join(G.dat(x, -36, .52, p('M0,6 C-34,-10 -38,-58 0,-92 C38,-58 34,-10 0,6Z', '#4A4E5E', 5) + n_('M0,-6 V-62', 4, '#7A8094'), g) for x, g in ((-34, -26), (34, 26), (0, 0)))
    goc = n_('M0,-10 V0', 24, '#2A2E33') + n_('M0,-10 V0', 16, '#4F6A3E') + p('M-26,12 C-18,2 -8,6 0,2 C8,6 18,2 26,12Z', '#8A6E4C', 3)
    return d.T(bong_dat(84) + goc + sau_ + minh + tay + truoc + dai_ + canh_truoc + dau)


def kim_vien():
    """1461: kim viên lông vàng, một trong tứ yêu trung giai cùng tiểu thú đầu trâu, đầu có dấu nô ngân như ba con kia."""
    F = '#D9A02E'
    dau = G.dat(0, 0, .86, dau_vuon(F, '#CDB48E', '#E6D3B4', '#5FA8D8', '#EDC468') + G.dat(0, -36, .62, e(0, 0, 13, 13, 'none', 3).replace('#2A2E33', '#C8402E') + n_('M-7,0 H7 M0,-7 V7', 3, '#C8402E')))
    return vuon_dau(F, '#CDB48E', '#F0D088', dau, duoi=duoi_khi(F))


def khoi_loi_dau_ho():
    """1514: khôi lỗi thú Giác Xi tộc, "đầu hổ thân vượn, trên đầu có kim sắc lộ giác thật lớn". Đồng sỉn, đầu hổ ghép tấm vằn sẫm, sừng hươu vàng kim lớn, mắt và khớp neon."""
    b = d.DONG
    s = d.khoi_loi_vien()
    for x, y in zip((d.XANH_DONG['vua'], d.XANH_DONG['sang'], d.XANH_DONG['sam'], d.XANH_DONG['vien']), (b['vua'], b['sang'], b['sam'], b['vien'])):
        s = s.replace(x, y)
    s = s[:s.index(DAU04)]
    ho = G.to(G.doc('01'), {'#F0B72F': b['sang'], '#B9822A': b['dam'], '#FFE08A': '#D9C68E', '#D3DBE6': d.NEON})
    ho = d.mat_neon(ho)
    h = G.bo(ho[ho.index(d.DAU01) + len(d.DAU01):ho.rindex('</g></g>')], 'M-11,-232', 'cy="-128"', 'cy="-124"', 'M34,-222', 'M50,-224')
    # user 2026-12-29: hai tai dịch sang hai bên; truyện không nói hai sừng nên một sừng vàng nhỏ giữa trán
    h = d.doi_(G.dat(-16, 10, 1, p('M58,-210 C70,-244 94,-256 112,-254 C118,-232 112,-208 96,-188Z', b['sang']) + p('M72,-214 C80,-232 90,-240 101,-241 C103,-226 100,-214 92,-204Z', b['sam'], 3))) + h
    van = n_('M-16,-212 L16,-212 M-13,-201 L13,-201 M-16,-190 L16,-190 M0,-212 L0,-190', 5, b['sam']) + d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z', b['sam'], 0) + e(60, -196, 4, 4, b['vien'], 2.2))
    gac = p('M-14,-222 C-12,-254 -6,-276 0,-292 C6,-276 12,-254 14,-222Z', '#E8B52E') + n_('M-4,-232 C-4,-250 -2,-262 0,-274', 2.6, '#FBE48A')
    return G.dat(0, 0, .96, s + G.dat(0, -66 - .9 * 6, .86, h + van + gac) + ('</g>' if s.count('<g') > s.count('</g>') else ''))


def gau_cho():
    """1558: "hai gã giống như ma thú gấu chó", "cao mấy trượng mà bốn bàn tay to lớn vung lên", đầu ngón phóng trảo mang. Gấu ngựa đen bốn tay, yếm ngực trắng ngà, vuốt dài."""
    F, S = '#45414A', '#C9B79C'
    # user 2026-12-29: vuốt khớp bàn tay, bốn tay để tự nhiên
    vuot = lambda: ''.join(p(f'M{x - 5},0 C{x - 5},10 {x - 2},18 {x},24 C{x + 3},18 {x + 5},10 {x + 5},0Z', '#F2ECDC', 2.6) for x in (-10, 0, 10))
    tay_tren = d.doi_(d.ong('M46,-150 C82,-146 108,-156 114,-190', 25, F) + G.dat(115, -198, 1, G.dat(0, -9, 1, vuot(), 180) + e(0, 0, 18, 17, '#6A6470')))
    vuot_duoi = d.doi_(G.dat(88, -41, 1, vuot()) + e(88, -50, 17, 17, '#6A6470'))
    nguc = p('M-30,-146 C-22,-122 -8,-114 0,-122 C8,-114 22,-122 30,-146 C20,-132 8,-130 0,-138 C-8,-130 -20,-132 -30,-146Z', '#EADFC4', 3)
    s = dung(F, '#5A5560', dau_gau(F, S, '#E8402E', '#2C2930'), da='#6A6470', k_dau=.94, sau=tay_tren)
    return G.dat(0, 0, 1.0, s + vuot_duoi + G.dat(0, 6, 1, nguc))


DS = [('hoả vượn', hoa_vuon), ('cự hùng một sừng', hung_mot_sung), ('yêu hầu ba đầu', hau_ba_dau), ('Viên hầu', vien_hau), ('Lục Ảnh', luc_anh), ('kim mao mộc viên', kim_mao_moc), ('băng viên', bang_vien),
      ('yêu viên canh cửa', yeu_vien_hoa), ('kim viên', kim_vien), ('khôi lỗi đầu hổ', khoi_loi_dau_ho), ('ma thú gấu chó', gau_cho)]
