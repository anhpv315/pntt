"""Lô 4-31 linh thú đợt 4 (vượn, gấu, hổ ba đầu). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-31.md."""
from thu4 import *


def ma_vien():
    """1599: Thánh giai ma viên ở Ma Kim sơn mạch, chỉ nhắc ma hạch đen "ma khí âm lãnh". Vượn đen tím mắt đỏ, ma khí tím sẫm mờ quanh thân."""
    mk = nhoe('mvk', ''.join(e(x, y, r, r * .9, '#5A4A78', 0) for x, y, r in ((0, -200, 110), (-90, -120, 66), (90, -120, 66), (0, -60, 110))), .45, 16)
    dau = G.dat(0, 0, .86, dau_vuon('#3E3A4C', '#8A7C94', '#A99CB2', '#F0302A', '#5E5674', nanh=22))
    return mk + G.dat(0, 0, 1.04, sang_vien(vuon_dau('#3E3A4C', '#8A7C94', '#5A536C', dau), '#22202C'))


def tran_hai():
    """1613: "quái vật toàn thân phủ lông hình dáng có chút mơ hồ giống cự viên nhưng trên đầu lại mọc ra một cái sừng", trồi lên từ biển, đấm ngực rống. Lông xanh biển sẫm (tự chọn), nửa chân dưới nước."""
    F = '#3F6E7E'
    sung = p('M-13,-58 C-13,-92 -5,-122 6,-142 C13,-118 17,-90 14,-58 Q0,-48 -13,-58Z', '#E8DCBE') + n_('M-12,-76 Q1,-69 15,-77 M-8,-98 Q3,-92 13,-99', 2.8, '#A8926A')
    h = G.bo(dau_vuon(F, '#A9B8A8', '#C8D4C2', '#F2C23A', '#6A9AA6', nanh=20), 'M-10,-236')
    s = G.bo(vuon_dau(F, '#A9B8A8', '#7FA8B0', G.dat(0, 0, .86, h + sung)), 'cx="0" cy="0" rx="96"')
    return G.dat(0, 0, 1.04, long_xu(s)) + nuoc(-22)


def ho_ba_dau():
    """2087: "một con hổ màu vàng có ba đầu", "móng vuốt màu vàng nhọn hoắt". Ba đầu gắn thẳng vào vai, vằn nâu sẫm."""
    N = '#5A3A1A'
    s = G.bo(thu_goc(('#F0B030', '#B9822A', '#FFF0C8'), '#7FC23A'), 'M-11,-232', 'M-28,-100')
    i = s.index(d.DAU01)
    j = s.rindex('</g></g>')
    van = n_('M-16,-212 L16,-212 M-13,-201 L13,-201 M-16,-190 L16,-190 M0,-212 L0,-190', 5, N) + d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z', N, 0) + p('M50,-216 L38,-196 L58,-206Z', N, 0))
    h = s[i + len(d.DAU01):j] + van
    dat = lambda x, y, k, g: G.dat(x, y, 1, G.dat(0, 160 * k, k, h), g)
    than_d = G.duong(s, 'M-40,-128')
    tv = p('M64,-166 L74,-128 L82,-168Z M96,-172 L104,-130 L114,-172Z M150,-128 L118,-120 L150,-110Z M148,-92 L122,-88 L146,-78Z M-60,-70 L-36,-64 L-58,-56Z M60,-70 L36,-64 L58,-56Z M156,-196 L140,-202 L156,-210Z M154,-222 L138,-226 L150,-234Z', N, 0)
    vuot = ''.join(p(f'M{x - 4},-6 L{x - 5},7 L{x + 4},-5Z', '#FFD23A', 2.2) for x in (-51, -40, -29, 32, 43, 54)) + ''.join(p(f'M{x - 4},-24 L{x - 5},-11 L{x + 4},-23Z', '#FFD23A', 2.2) for x in (124, 134, 144))
    than = s[:i] + f'<clipPath id="hbd"><path d="{than_d}"/></clipPath><g clip-path="url(#hbd)">{tv}</g>' + vuot
    return d.T(than + dat(-80, -150, .7, -12) + dat(80, -150, .7, 12) + dat(0, -166, .94, 0) + '</g>')


def vuon_soi():
    """2087: "một quái vật đỏ lòm nửa giống như vượn nửa giống như sói", tỏa huyết khí cuồn cuộn. Thân vượn đứng, đầu sói, đuôi sói, huyết khí mờ."""
    F, S = '#B8241E', '#F0A090'
    h = G.dat(0, 161, 1, d.dau_lang(F, '#7A120E', S, '#FFE14A'))
    kh = nhoe('vsk', ''.join(e(x, y, r, r * .9, '#D8403A', 0) for x, y, r in ((0, -190, 110), (-90, -110, 62), (90, -110, 62), (0, -50, 100))), .36, 16)
    vuot = d.doi_(''.join(p(f'M{x - 4},-40 C{x - 4},-28 {x - 1},-20 {x + 1},-15 C{x + 5},-22 {x + 5},-30 {x + 4},-40Z', '#3A2024', 2.4) for x in (78, 88, 98)))
    duoi = p('M40,-66 C78,-44 122,-60 134,-104 C140,-84 138,-60 126,-42 C104,-18 64,-24 36,-44Z', F) + p('M134,-104 C140,-84 138,-60 126,-42 C122,-54 122,-62 116,-66 C126,-76 131,-90 134,-104Z', S, 3)
    s = dung(F, '#D8564A', h, da='#7A120E', y_dau=-206, k_dau=.86, sau=duoi)
    return kh + s + vuot


def bang_giac_hung():
    """2180: Băng Giác Hùng "hao hao giống với một con gấu trắng", trên trán "có một cái sừng màu lam ngăn ngắn, hai tai nhô dài", sừng bắn tia điện lam. Thú nhỏ khung 01."""
    F = '#F7F9FB'
    dau = dau_gau(F, '#E4ECF2', '#3A6EA8')
    dau = dau[dau.index('<path'):]      # bỏ tai tròn, thay hai tai dài
    tai = d.doi_(p('M28,-44 C26,-84 40,-120 62,-134 C76,-110 74,-70 56,-34Z', F) + p('M40,-52 C40,-80 48,-104 60,-116 C66,-98 64,-70 52,-46Z', '#CFE2F0', 0))
    sung = p('M-10,-48 C-10,-68 -4,-84 3,-94 C10,-82 13,-66 11,-48 Q0,-40 -10,-48Z', '#4FA8E8') + n_('M-3,-54 L1,-78', 3, '#D8F2FF')
    dau = tai + dau + sung + tia_set(((22, -84, .3, 40),))
    return G.dat(-8, 0, .82, thu((F, '#C9D6E0', '#FFFFFF'), dau, 'bgh', y_dau=-166))


def nguoi_gau():
    """2204: quái thú "vừa giống người vừa giống gấu", "phủ lên một bộ lông trắng như tuyết", chết già trong hang. Dáng đứng hai chân, lông trắng dài rủ, mặt già, lông mày dài."""
    F = '#F2F3F0'
    may = d.doi_(p('M12,-30 C28,-42 50,-38 60,-14 C54,-10 50,-6 48,2 C44,-16 30,-24 12,-22Z', '#FFFFFF', 3)) + d.doi_(n_('M20,14 Q28,19 38,14', 2.6, '#9A9488'))
    return long_xu(dung(F, '#E2E3DC', dau_gau(F, '#D9CFC0', '#7A8A94', '#D9DAD4') + may, da='#C9BFB0', k_dau=.96))


def vien_hai_dau():
    """2283: "một cự viên hai đầu cao trăm trượng" bị vây trong Thiên Đỉnh cung. Vượn nâu sẫm (tự chọn), hai đầu gắn thẳng vào vai."""
    F = '#6A5040'
    h = lambda: dau_vuon(F, '#C2A084', '#DCC2A8', '#E8502E', '#8A6C58', nanh=18)
    dau = G.dat(-50, 4, .74, h(), -7) + G.dat(50, 0, .74, h(), 7)
    return G.dat(0, 0, 1.1, vuon_dau(F, '#C2A084', '#927560', dau))


DS = [('Thánh giai ma viên', ma_vien), ('Trấn Hải Viên', tran_hai), ('hổ vàng ba đầu', ho_ba_dau), ('quái vật vượn sói', vuon_soi), ('Băng Giác Hùng', bang_giac_hung), ('quái thú người gấu', nguoi_gau), ('cự viên hai đầu', vien_hai_dau)]
