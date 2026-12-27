"""Lô 4-23 linh thú đợt 4 (chim, thú). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-23.md."""
from thu4 import *


def bang_thu():
    """1070: tượng quái thú trong sân Hư Linh điện, "cả vật thể trong suốt như tuyết, dường như là huyền băng khắc thành"; "hai mắt của chúng hóa đỏ rực sống lại, đều giương nanh múa vuốt, miệng phun hàn khí". Thú khung 01 bằng băng: mặt cắt, gai băng dọc lưng, mắt đỏ, hàn khí."""
    s = G.bo(thu_goc(('#DCEEF8', '#A9CBE0', '#F6FCFF'), '#F0382E'), 'M-11,-232', 'M-28,-100', 'cy="-128"', 'cy="-124"')
    than = G.duong(s, 'M-40,-128')
    cat_ = G.p('M40,-190 L96,-130 L150,-190Z M96,-130 L150,-100 L170,-170Z M-70,-60 L-44,-110 L-20,-60Z', '#FFFFFF', 0).replace('/>', ' opacity=".7"/>') + n_('M40,-190 L96,-130 L170,-176 M96,-130 L84,-60 M96,-130 L160,-84 M-44,-120 L-28,-40 M-10,-84 L30,-50', 2.6, '#8FBAD4')
    gai = ''.join(G.dat(x, y, k, p('M-12,8 L-4,-34 L4,-34 L12,8Z', '#EAF6FC', 3.2) + n_('M-1,-30 L-2,2', 2.2, '#A9CBE0'), g) for x, y, k, g in ((58, -146, .9, 4), (84, -146, 1.1, 8), (110, -150, .9, 14)))
    s = G.truoc(s, '<path d="M-40,-128', gai)
    s = s.replace(d.DAU01, G.cat('bt4', than, cat_, 3.6) + d.DAU01, 1)
    i = s.rindex('</g></g>')
    mieng = p('M-26,-122 Q0,-128 26,-122 Q22,-98 0,-97 Q-22,-98 -26,-122Z', '#2E5E7E', 3) + ''.join(p(f'M{x - 5},{-124 + abs(x) * .08:.0f} L{x},-109 L{x + 5},{-124 + abs(x) * .08:.0f}Z', '#FFFFFF', 2) for x in (-16, -5, 6, 17)) + n_('M-60,-196 L-34,-222 L0,-214 L34,-222 L60,-196 M0,-214 L0,-196', 2.6, '#8FBAD4')
    s = s[:i] + mieng + s[i:]
    han = nhoe('bt4-h', G.p('M-42,-108 L-18,-108 C0,-70 30,-30 34,4 Q-30,20 -96,4 C-88,-30 -60,-70 -42,-108Z', '#F2FBFF', 0), .8, 8)
    return d.T(s) + han


def ma_mat_hai_sung():
    """1070: yêu thú không biết tên "có hai sừng, mặt dài như mặt ngựa, hai chân đứng thẳng, một tay còn cầm một cây cương xoa màu xanh nhạt, trên lưng còn có một bờm lông dài đen nhánh"."""
    sung = d.doi_(p('M22,-58 C24,-84 40,-104 70,-112 C64,-92 60,-72 46,-50Z', '#D9CDB4') + n_('M34,-72 L46,-64 M44,-88 L54,-80', 2.6, '#8E8066'))
    bom = p('M-30,-250 C-74,-232 -92,-180 -84,-128 L-70,-150 L-72,-104 L-52,-130 L52,-130 L72,-104 L70,-150 L84,-128 C92,-180 74,-232 30,-250Z', '#1F2026')
    dau = dau_ngua('#7A6450', '#A89078', '#1F2026', '#F0382E', sung)
    return dung('#7A6450', '#A08870', dau, da='#5A4838', y_dau=-214, k_dau=.94, cam=xoa('#A9DCD4', goc=9, dai=1.12), sau=bom)


def dieu_hoa_thao():
    """1129: quái điểu thân hơn một trượng bay trong luồng hồng quang, kêu "oa oa", bị bắt thì "hóa thành một đóa tử sắc linh thảo". Chim tím, mào và đuôi hình lá linh thảo (gợi nguyên hình), hồng quang quanh mình."""
    la = lambda x, y, k, g: G.dat(x, y, k, p('M0,0 C-20,-18 -18,-52 0,-76 C18,-52 20,-18 0,0Z', '#8E5AC8', 3.4) + n_('M0,-6 V-60 M0,-24 L-8,-34 M0,-24 L8,-34 M0,-40 L-6,-48 M0,-40 L6,-48', 2.4, '#D9BCF4'), g)
    s = chim('06', '#8A54C0', '#4E2A7A', '#D6BCEE', '#FFE27A', '#F0A0B4', mao=False, sau=la(0, -56, .84, 180) + la(-8, -58, .8, 206) + la(8, -58, .8, 154), sau_dau=la(-12, -248, .72, -30) + la(12, -248, .72, 30) + la(0, -250, .92, 0))
    s = G.bo(s, 'cy="30" rx="11"')
    return nhoe('dht', e(0, -170, 190, 160, '#F2565A', 0), .5, 20) + G.dat(0, -26, 1, s)


def xich_ngo():
    """1160: Xích Ngỗ Đại Linh điểu "toàn thân trắng như tuyết", "đôi mắt màu xanh ngọc, chiếc mỏ nhọn màu đỏ, một đôi trảo đen bóng"."""
    s = chim('06', '#FCFDFF', '#C6CEDA', '#FFFFFF', '#2FB59A', '#D8322A', chan='#2E3038', vuot='#23252C', them=G.dat(0, -201, 1, mo_nhon('#D8322A', .8, '#7E1812')))
    return G.dat(0, -14, 1.06, s)


def hoa_sat():
    """1190: hỏa sát linh trong Hỏa Ngục, hồng quang tụ thành quang đoàn, "hoá thành một con quỷ than thể đỏ đậm, miệng phun lửa đỏ". Quang đoàn đỏ nhòe, giữa là mặt hỏa quỷ, đuôi lửa, không có thân đặc."""
    ngoai = aura_ngon('hsl', 0, -20, 1.16, 1.0, '#F2503A', '#FF9A5A')
    than = nhoe('hsl2', G.p('M0,-262 C62,-262 96,-216 92,-164 C88,-116 60,-84 40,-60 C30,-44 20,-30 24,-8 C2,-22 -10,-40 -14,-58 C-24,-50 -32,-40 -34,-26 C-52,-44 -90,-116 -92,-164 C-96,-216 -62,-262 0,-262Z', '#C81E1E', 0), .9, 5)
    sung = d.doi_(p('M34,-236 C40,-262 58,-280 84,-286 C78,-264 76,-244 62,-222Z', '#8E1010', 3.4))
    mat_ = d.doi_(G.p('M18,-176 C34,-200 58,-200 72,-190 C64,-168 36,-160 18,-176Z', '#FFE27A', 3.2) + e(46, -182, 6, 8, '#5A0A0A', 0) + n_('M14,-196 L74,-214', 7, '#5A0A0A'))
    mieng = p('M-46,-136 Q0,-150 46,-136 Q38,-98 0,-94 Q-38,-98 -46,-136Z', '#4A0808', 3.4) + ''.join(p(f'M{x - 7},{-141 + abs(x) * .1:.0f} L{x},-122 L{x + 7},{-141 + abs(x) * .1:.0f}Z', '#FFF0C8', 2) for x in (-28, -10, 10, 28))
    return ngoai + than + sung + mat_ + mieng + luong_lua('hsl3', -112, 96, 40)


def hac_ung():
    """1208: "Hắc Sắc quái điểu đầu ưng, cỡ chừng bốn năm thước, dưới bụng có đôi lợi trảo toả sáng, hắc sắc nhục sí mở ra dữ tợn dị thường". Đầu ưng, mình đen, cánh thịt (màng, không lông)."""
    than, _ = d.tach_dau('06', {'#A9BBCD': '#3A3C47', '#6F849B': '#23252D', '#EDF2F7': '#5A5D6C', '#E2A448': '#6A6E7E'})
    a, b = than.index('<path d="M30,-140 C50,-200'), than.index('<ellipse cx="0" cy="-108"')
    canh = d.doi_(canh_thit('#3A3C47', '#7A7F90'))
    s = than[:a] + canh + than[b:]
    dau = dau_chim('06', '#3A3C47', '#23252D', '#F0B42A', '#E8B83A', ung=True, mao=False)
    return G.dat(0, -14, 1.04, d.T(s + d.vuot_liem('#D9E2EC') + G.dat(0, -201, 1, dau)))


def xich_linh():
    """1212: Xích Linh tước do thám cho xa đội Thiên Đông Thương Hào; DB: chim nhỏ màu hồng. Sẻ nhỏ hồng xòe cánh, má sẫm (tự chọn)."""
    s = chim('06', '#F08A9A', '#B84A62', '#FFE4E4', '#3A2420', '#F2B43A', mao=False, yem='#FFD0D0')
    return G.dat(0, -60, .74, s)


def ho_do():
    """1212: quái thú thân hổ trong lồng bạc của Hà phu nhân, "trừ bỏ da lông đỏ tươi như máu thì cũng không khác gì lão hổ bình thường", mắt hung quang. Hổ đỏ, vằn đen trên thân, trán và má."""
    s = G.bo(thu_goc(('#C8202A', '#7E1218', '#F6C8B8'), '#F6D83A'), 'M-11,-232')
    than = G.duong(s, 'M-40,-128')
    van = ''.join(p(f'M{x},-196 C{x + 12},-170 {x + 8},-146 {x - 4},-{t_} C{x - 8},-150 {x - 10},-172 {x - 8},-196Z', '#2A1216', 0) for x, t_ in ((64, 128), (90, 118), (116, 124), (142, 120))) + n_('M-66,-74 L-46,-70 M-66,-52 L-48,-50 M66,-74 L46,-70 M66,-52 L48,-50 M168,-84 L148,-80 M168,-62 L150,-60 M130,-218 L156,-212 M132,-238 L158,-236', 6, '#2A1216')
    s = s.replace(d.DAU01, G.cat('hd-v', than, van, 3.6) + d.DAU01, 1)
    i = s.rindex('</g></g>')
    tran = n_('M0,-228 V-198 M-14,-226 L-10,-206 M14,-226 L10,-206', 6, '#2A1216') + d.doi_(n_('M82,-172 L64,-168 M82,-154 L64,-154 M74,-134 L60,-138', 5.4, '#2A1216'))
    return d.T(s[:i] + tran + s[i:])


def ngan_lang():
    """1221: Ngân Lang thú, "loài khó đối phó nhất trong nhóm Lang thú", một con bằng mười con Thanh Lang. Theo form lang đã chốt, lông bạc sáng, mắt lam, đuôi xù."""
    s = thu_goc(('#C9D0DA', '#8E98A6', '#F8FAFC'), '#5AB0E8')
    s = d.mat_tron(d.dau_soi(s, '#F8FAFC'), '#5AB0E8', .8)
    s = G.sau(s, 'M116,-114', d.duoi_bong('#C9D0DA', '#8E98A6'))
    return G.dat(0, 0, 1.06, d.T(d.lang(s, '#C9D0DA', '#F8FAFC')) + d.sao4(92, -140, 8, '#FFFFFF') + d.sao4(62, -126, 6, '#FFFFFF'))


def hai_yeu_cam():
    """1224: hai yêu cầm "một lớn một nhỏ", "hình thể to lớn kinh người", con nhỏ "có lam quang lóng lánh", há miệng phun sấm sét lam; con lớn hai cánh bắn "vô số gai nhọn màu vàng". Con lớn nâu vàng cánh có gai, con nhỏ lam."""
    gai = d.doi_(''.join(G.dat(x, y, 1, p('M-6,4 L0,-26 L6,4Z', '#F6D04A', 2.8), g) for x, y, g in ((150, -250, 24), (162, -206, 58), (156, -166, 78), (142, -132, 100), (118, -100, 124))))
    lon = chim('06', '#8E6A3A', '#54391A', '#EBD3A0', '#F0582A', '#E8B83A', ung=True, vuot='#3A3D47', sau=gai)
    nho = chim('06', '#3A7AC8', '#1E4682', '#BFE0F8', '#F6E04A', '#3A3D47', chan='#2E3A50')
    set_ = tia_set(((8, -112, .5, 96), (-14, -86, .36, 70)), '#E4F4FF', '#2E7AD0')
    return G.dat(-50, -120, .84, lon) + G.dat(92, 4, .66, nhoe('hyc', e(0, -150, 170, 130, '#7ACBFF', 0), .6, 18) + nho + set_)


def lao_nha():
    """1232: lão nha thú, tu sĩ khoe chém đứt hai móng trước của nó khi nó nhào tới đầu mình. Thú (có móng trước) đầu quạ (nha): lông đen xám điểm bạc cho con già (tự chọn), mỏ quạ to."""
    s = thu_goc(('#454752', '#2A2C34', '#7E8290'), '#F2C23A')
    s = G.bo(s[:s.index(d.DAU01)], 'M-28,-100')
    than = G.duong(s, 'M-40,-128')
    long_ = n_('M52,-164 l10,12 l10,-12 M84,-160 l10,12 l10,-12 M116,-164 l10,12 l10,-12 M66,-134 l10,12 l10,-12 M98,-132 l10,12 l10,-12 M130,-134 l10,12 l10,-12', 3.4, '#9A9EAE')
    dau = dau_chim('06', '#454752', '#2A2C34', '#F2C23A', '#23252C', mao='#8E92A2') + mo_nhon('#5A5D6A', 1.0)
    vuot = ''.join(d.doi_(''.join(p(f'M{x - 3},-6 C{x - 5},4 {x - 2},10 {x},14 C{x + 3},8 {x + 4},2 {x + 3},-6Z', '#D9DCE4', 2.4) for x in (28, 40, 52))))
    return sang_vien(d.T(s + G.cat('ln-l', than, long_, 3.6) + G.dat(0, -164, 1.16, dau) + '</g>'), '#1A1B20')


def tieu_bao():
    """1237: tiểu thú "chỉ như một con báo gấm nhỏ", "đôi nhãn châu xanh biếc", "bốn móng vuốt lại càng sắc bén đến mức khó tin", nhanh tới mức hóa ra nhiều hư ảnh. Báo gấm nhỏ, đốm hoa, hai hư ảnh mờ phía sau."""
    def bao():
        s = G.bo(thu_goc(('#E8B24A', '#B07C22', '#FFF0CC'), '#2FB59A'), 'M-11,-232', 'M-28,-100')
        than = G.duong(s, 'M-40,-128')
        hoa = lambda x, y, k: G.dat(x, y, k, n_('M-9,-4 A9,8 0 0 1 2,-9 M8,-4 A9,8 0 0 1 5,8 M-3,9 A9,8 0 0 1 -10,3', 4.4, '#5A3414'))
        dom = ''.join(hoa(*q) for q in ((66, -140, 1), (94, -156, .9), (124, -146, 1), (84, -114, .9), (112, -118, 1), (140, -118, .8), (144, -88, .8), (-50, -76, .7), (-34, -52, .6), (40, -72, .7), (52, -48, .6), (142, -204, .6), (142, -226, .55)))
        s = s.replace(d.DAU01, G.cat('tb-d', than, dom, 3.6) + d.DAU01, 1)
        i = s.rindex('</g></g>')
        tran = ''.join(e(x, y, 4, 3.2, '#5A3414', 0) for x, y in ((0, -216), (-14, -208), (14, -208), (-34, -208), (34, -208), (-52, -196), (52, -196), (-62, -146), (62, -146), (-68, -160), (68, -160)))
        return d.T(s[:i] + tran + s[i:])
    v = bao()
    bong = bo_bong(v)
    return f'<g opacity=".18">{G.dat(104, -84, .56, bong)}</g><g opacity=".36">{G.dat(56, -44, .66, bong)}</g>' + G.dat(-26, 0, .8, v)


def moc_dieu():
    """1241: khôi lỗi của Linh tộc, "một đám lục sắc mộc điểu", "ngoài việc toàn thân xanh biếc, còn lại vô cùng sống động"; bắn lông như mộc tiễn. Khôi lỗi gỗ lục: vân gỗ, khớp nẹp đồng, mắt và chấm neon."""
    F, DM, S = '#5E8E52', '#365A30', '#A9C98A'
    s = chim('06', F, DM, S, d.NEON, d.DONG['sang'], chan=d.DONG['dam'], canh2='#86B070', long_canh=DM)
    s = s.replace('rx="6.0" ry="7.700000000000001" fill="#2A2E33"', f'rx="5.4" ry="7" fill="{d.NEON_SANG}"')
    s = re.sub(r'<ellipse [^>]*rx="3" ry="3.8" fill="#fff"[^>]*/>', '', s)
    van = n_('M-30,-150 C-34,-120 -30,-90 -20,-66 M30,-150 C34,-120 30,-90 20,-66 M-2,-76 V-54', 2.6, DM) + d.doi_(e(38, -146, 11, 11, d.DONG['vien'], 3.2) + d.cham_neon(38, -146, 4.6)) + n_('M-40,-236 C-20,-244 20,-244 40,-236', 2.6, DM)
    tien = d.doi_(''.join(G.dat(x, y, 1, p('M0,20 C-11,8 -11,-14 0,-34 C11,-14 11,8 0,20Z', '#86B070', 2.8) + n_('M0,28 V-22', 2.6, '#365A30'), g) for x, y, g in ((116, -44, 124), (150, -70, 116))))
    return G.dat(0, -24, 1.02, d.T(s + van)) + tien


DS = [('băng thú', bang_thu), ('yêu thú hai sừng mặt ngựa', ma_mat_hai_sung), ('quái điểu hóa linh thảo', dieu_hoa_thao), ('Xích Ngỗ Đại Linh điểu', xich_ngo), ('hỏa sát linh', hoa_sat), ('Hắc Sắc quái điểu đầu ưng', hac_ung),
      ('Xích Linh tước', xich_linh), ('hổ thú đỏ', ho_do), ('Ngân Lang thú', ngan_lang), ('hai yêu cầm lớn nhỏ', hai_yeu_cam), ('lão nha thú', lao_nha), ('tiểu thú', tieu_bao), ('mộc điểu khôi lỗi', moc_dieu)]
