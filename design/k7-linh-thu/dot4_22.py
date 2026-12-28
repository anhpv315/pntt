"""Lô 4-22 linh thú đợt 4 (chim, dơi, thú). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-22.md."""
from thu4 import *


def hinh_nha():
    """581: Hinh Nha Thú, hải thú dài ba bốn trượng, "lân giáp màu xanh, răng nanh thật nhỏ, một đôi mắt cực đại", "dưới tai sinh ra một đôi gấp khúc tiêm giác cốt thú". Thú bốn chân vảy xanh, tai vây (hải thú, tự chọn), sừng xương gãy khúc mọc dưới tai."""
    s = d.vay_than('hnt-v', G.bo(thu_goc(('#3E86A8', '#27607E', '#BFE0E8'), '#F2D23A'), *d.TAI01, 'M-11,-232', 'M9,-117'), '#27607E')
    vay_ = d.doi_(p('M52,-216 C70,-250 96,-262 122,-262 C116,-250 118,-242 124,-234 C112,-230 110,-222 112,-212 C98,-208 82,-200 74,-190Z', '#5FA9C4') + n_('M66,-208 L108,-250 M72,-200 L108,-224', 2.6, '#27607E'))
    sung = d.doi_('<g transform="translate(9,14)">' + p('M72,-178 C78,-186 86,-184 92,-182 L120,-190 L126,-158 L158,-176 L130,-128 L110,-138 L104,-162 L84,-158 C72,-158 66,-168 72,-178Z', '#EFE6CF') + n_('M80,-180 Q86,-170 82,-160', 2.6, '#A89A78') + '</g>')
    s = d.chen_dau(s, vay_)
    i = s.rindex('</g></g>')
    mat_ = d.doi_(e(35, -166, 24, 25, '#F2D23A', 3.6) + e(34, -164, 10, 15, '#17191F', 0) + e(28, -174, 6, 7, '#FFFFFF', 0)) + d.doi_(p('M9,-118 L13,-107 L17,-119Z', '#FFFFFF', 2.2)) + sung
    return d.T(s[:i] + mat_ + s[i:])


def thanh_quang_dieu():
    """610: dị chủng thanh quang điêu của Lạc Vân Tông, quái điểu cực lớn chở đông tu sĩ, năm cấp yêu thú. Điêu thanh lam xòe cánh, thanh quang nhạt quanh mình."""
    s = chim('06', '#4FA39A', '#2B6A66', '#CFEDE6', '#F2C22E', '#E8B83A', ung=True, vuot='#3A3D47', canh2='#8CCFC4')
    return nhoe('tqd', e(0, -170, 190, 130, '#8CF0DC', 0), .6, 20) + G.dat(0, -20, 1.1, s)


def bach_dieu_hvc():
    """645: "linh cầm trắng noãn" Hạm Vân Chi cưỡi, hóa bạch hồng dài ba bốn trượng. Chim trắng cổ dài kiểu thiên nga (tự chọn để khác các chim trắng khác), không vẽ người."""
    than, _ = d.tach_dau('06', {'#A9BBCD': '#FFFFFF', '#6F849B': '#C9D4E0', '#EDF2F7': '#FFFFFF', '#E2A448': '#E8A05A'})
    co = d.ong('M0,-150 C-26,-196 24,-222 2,-262', 27, '#FFFFFF')
    dau = p('M0,-306 C24,-306 38,-290 37,-270 C36,-250 20,-240 0,-240 C-20,-240 -36,-250 -37,-270 C-38,-290 -24,-306 0,-306Z', '#FFFFFF') + d.doi_(e(16, -276, 6, 7.4, '#2A2E33', 0) + e(14.4, -279, 2, 2.4, '#FFFFFF', 0)) + p('M-12,-262 C-6,-267 6,-267 12,-262 C11,-248 6,-238 0,-234 C-6,-238 -11,-248 -12,-262Z', '#E8A05A', 3.2)
    return nhoe('bdh', e(0, -170, 180, 130, '#FFFFFF', 0), .75, 18) + G.dat(0, -18, 1, d.T(than + co + dau))


def phuong_nlh():
    """653: con thú kéo xe thứ hai của Nam Lũng Hầu: "hỏa vũ tung bay, lông có ánh vàng, là một con phượng hoàng to lớn"."""
    s = phuong('#F0842A', '#B8481A', '#F05A24', '#FFD84A', mat='#FFE27A', mo='#F2C23A', canh='#F06A2A', canh2='#FFD45A', nguc='#FFB43A')
    return aura_ngon('pnl', 0, -10, 1.24, 1.02) + G.dat(0, -34, 1.08, s)


def bach_vu_hac():
    """670: "một con bạch vũ linh hạc bị mây trắng bao quanh" của Thai phu nhân. Hạc bay, mây trắng dưới chân."""
    m = nhoe('bvh', ''.join(e(x, y, r, r * .55, '#FFFFFF', 0) for x, y, r in ((-120, -50, 64), (-40, -34, 76), (50, -36, 78), (126, -54, 60))), .95, 7)
    return G.dat(0, -24, 1.02, hac_bay()) + m


def thiet_si():
    """704: Thiết Sí Điêu, yêu thú thất cấp ở Mộ Lan thảo nguyên, chỉ có tên. Điêu nâu, hai cánh lông sắt xám có ánh thép (theo tên)."""
    s = chim('06', '#7A5A3E', '#4A3626', '#E2CFB0', '#F2B42A', '#E8B83A', ung=True, vuot='#4A4E58', canh='#7E8794', canh2='#A9B2BE', long_canh='#4A505C')
    return G.dat(0, -10, 1.06, s) + n_('M-150,-206 L-136,-190 M150,-206 L136,-190', 4, '#EEF2F7')


def chim_do_nho():
    """720: "một chim nhỏ màu đỏ" truyền tin của Phụng Thác, từng bọc trong hồng quang. Chim nhỏ tròn đậu."""
    return G.dat(0, 0, .72, chim('07', '#D8402E', '#8E2018', '#F8C6B0', '#3A2420', '#F2B43A'))


def bien_buc_bac():
    """790: "một đám biên bức (dơi) thật lớn ngân quang lập lòe" của Đông Môn Đồ. Ba dơi bạc so le."""
    con = lambda: doi_bay('#AEB7C4', '#D6DDE6', '#7A8494', '#E8423A', TAI='#E8C8CC')
    sao = ''.join(d.sao4(x, y, r, '#FFFFFF') for x, y, r in ((-70, -186, 8), (92, -168, 9), (-116, -128, 7), (20, -70, 7)))
    return chop('bbb', 0, -170, 170, 140, '#EEF4FB', .8, 20) + G.dat(-118, -240, .42, con(), -10) + G.dat(124, -250, .4, con(), 10) + G.dat(0, 6, .9, con()) + sao


def o_si_dieu():
    """792: ô sí điêu, linh cầm ngũ cấp, chỉ có tên. Điêu cánh đen (ô sí), mình nâu xám (tự chọn)."""
    s = chim('06', '#8A7A6A', '#554A40', '#E0D6C6', '#F2B42A', '#E8B83A', ung=True, vuot='#3A3D47', canh='#33353F', canh2='#555866', long_canh='#7A7F90')
    return G.dat(0, -14, 1.04, s)


def cu_buc():
    """858: cự bức, "con dơi lớn", vật cưỡi của nữ tu Cửu Tiên cung, một cánh quạt ra cuồng phong. Dơi nâu xám lớn, gió nhẹ hai bên."""
    s, t_ = gio_quanh([(0, -84, 176, 26, 140, 420, 20, 6)])
    return s + G.dat(0, -18, 1.04, doi_bay('#6E5E56', '#9A8278', '#4A3E3A', '#F2C23A', nanh=1.1)) + t_


def hap_huyet():
    """970-971: hai con hấp huyết bức (dơi hút máu) của Diệp gia, thả vào trận. Dơi đỏ (DB: huyết bức), nanh dài. Hai con so le."""
    con = lambda: doi_bay('#A8202A', '#D8484A', '#5E1018', '#F6E04A', nanh=1.7, TAI='#F0A09A')
    return G.dat(-100, -204, .52, con(), -8) + G.dat(30, 6, .84, con(), 4)


def thanh_dong_su():
    """976: hai "thanh đồng cự sư (sư tử to lớn làm bằng đồng đen), thân cao gần một trượng", thanh ảnh, thỉnh thoảng phun quang trụ to dày. Khôi lỗi: đồng sỉn ngả xanh, tấm ghép, đinh, mắt neon, bờm lá đồng, quang trụ phả xuống."""
    b = d.XANH_DONG
    s = d.mat_neon(su_tu((b['sang'], b['dam'], b['vien']), b['vua'], b['sam'], d.NEON))
    s = G.bo(s, 'M0,-131', 'M9,-117', 'cy="-128"', 'cy="-124"', 'M-28,-100')
    than = G.duong(s, 'M-40,-128')
    khop = G.cat('tds', than, n_('M40,-112 L170,-112 M92,-190 L92,-40 M-70,-46 L-12,-46 M14,-46 L70,-46 M104,-46 L160,-46', 3, b['sam']) + ''.join(e(x, y, 3.4, 3.4, b['vien'], 1.8) for x, y in ((60, -160), (76, -128), (112, -128), (142, -140), (-40, -60), (42, -60), (132, -60))), 3.6)
    s = s.replace(chom_duoi(b['vua'], b['sam']), khop + chom_duoi(b['vua'], b['sam']), 1)
    i = s.rindex('</g></g>')
    mieng = p('M-24,-124 Q0,-130 24,-124 Q22,-100 0,-98 Q-22,-100 -24,-124Z', '#16363C', 3) + d.cham_neon(0, -212, 5)
    s = s[:i] + mieng + s[i:]
    tru = nhoe('tds1', G.p('M-46,-112 L-14,-112 L10,6 Q-30,16 -72,6Z', '#4ADCE6', 0), .6, 6) + nhoe('tds2', G.p('M-38,-112 L-22,-112 L-12,6 Q-30,10 -50,6Z', '#EFFFFF', 0), .85, 3.4)
    return d.T(s) + tru


def thu_linh():
    """1066: "một con thử linh thú quái dị to bằng nắm tay, nhưng cái bụng đang phát ra từng tiếng nổ vang bạo liệt", lơ lửng giữa hai người. Chuột nhỏ bụng tròn căng, vòng sóng âm quanh bụng."""
    F, DM, S = '#A89A8C', '#6E6258', '#EADFD0'
    duoi = thuon((44, -110), [(110, -76, 150, -120, 128, -172), (118, -196, 92, -188, 98, -170)], 13, '#E0B0A4')
    song = ''.join(n_(f'M{-r},{-128 - r * .5:.0f} C{-r - 14},{-128 - r * .1:.0f} {-r - 12},{-128 + r * .3:.0f} {-r + 6},{-128 + r * .62:.0f} M{r},{-128 - r * .5:.0f} C{r + 14},{-128 - r * .1:.0f} {r + 12},{-128 + r * .3:.0f} {r - 6},{-128 + r * .62:.0f}', 4.4, m) for r, m in ((104, '#C98A3A'), (132, '#DDB06A'), (160, '#EACF9E')))
    than = e(0, -112, 74, 70, F) + e(0, -104, 54, 52, S, 0) + d.doi_(e(28, -40, 20, 11, '#E0B0A4', 3.4) + d.ong('M52,-150 C44,-134 34,-128 26,-126', 12, F) + e(24, -125, 8, 7, '#E0B0A4', 3))
    return song + duoi + than + G.dat(0, -214, .82, dau_chuot(F, S, '#2A2024'))


DS = [('Hinh Nha Thú', hinh_nha), ('Dị chủng thanh quang điêu', thanh_quang_dieu), ('bạch điểu của Hạm Vân Chi', bach_dieu_hvc), ('phượng hoàng của Nam Lũng Hầu', phuong_nlh), ('bạch vũ linh hạc', bach_vu_hac),
      ('Thiết Sí Điêu', thiet_si), ('chim nhỏ màu đỏ', chim_do_nho), ('biên bức bạc', bien_buc_bac), ('ô sí điêu', o_si_dieu), ('cự bức', cu_buc), ('hấp huyết bức', hap_huyet), ('thanh đồng sư', thanh_dong_su), ('thử linh thú', thu_linh)]
