"""Lô 4-42: ma thú Huyễn Khiếu sa mạc, mạch khoáng Bạch gia, khôi lỗi Ma giới (1982-2182)."""
import inspect

import dot1
from dot4 import aura_ngon
from thu7 import *


def lang_hai_dau():
    """1982: "mười sáu tên kỵ sĩ mặc giáp đen cưỡi cự lang song đầu", người và thú "đều được che phủ bởi một lớp giáp màu đen". Sói xám hai đầu gắn thẳng vai, giáp đen."""
    s = soi_nhieu('#8D8478', '#5E564C', '#D2C8B8', '#F0A03A', [(-66, -172, .74, -7), (60, -166, .82, 7)])
    return tren_minh(s, giap('#2B2D35', '#767D8C'))


def bo_cap_ma():
    """1986: đám bò cạp "toàn thân xanh ngắt lớn chừng một thước", cái đuôi cong phun chất độc xanh. Xanh sẫm, ngòi xanh neon."""
    return bo_cap('#2F8F6A', '#1C5C44', '#8FE0B0', '#E8F24A', noc='#5CF07A')


def ma_lang_sa_mac():
    """1987: Huyễn Khiếu Ma Lang, đi bầy bảy tám con, "tốc độ trong sa mạc như gió cuốn". Sói màu cát, dải gió cát quanh thân."""
    a, b = gio_quanh([(14, -62, 188, 32, -30, 215, 22, -8), (20, -130, 160, 24, 150, 390, 14, 8)], '#F2DDB0', '#C9A25E')
    return a + soi('#D2A968', '#96713C', '#F6E6C4', '#D8442E') + b


def dau_loc():
    """1990-1991: ma thú Ma tôn hậu kỳ dưới hồ dung nham, đầu hươu, mình trâu, chân sư tử, sừng tím (DB), "Trên người ma thú lục diễm cuồng trướng"."""
    T_ = ('#7A5A48', '#4E382C', '#C8A88C')
    h = dau_huou(T_[0], T_[2], '#6CF07A', GAC='#9A5AD0')
    s = thu(T_, h, 'dl42', bo_nguc=True, y_dau=-172, k_dau=1.16)
    return aura_ngon(ma('dl'), 14, -2, 1.12, .96, '#5AD87A', '#B8F5A0') + s


def ma_linh():
    """1992: ma linh "vô hình vô thể", bạch quang mờ mờ, "một cái đầu khác hiện ra mờ nhạt nhìn không rõ, chỉ thấy ánh mắt đỏ màu máu". Khối bạch quang có đầu mờ, không viền đậm, không bóng đất."""
    than = 'M-74,-190 C-80,-266 -44,-310 0,-310 C44,-310 80,-266 74,-190 C92,-150 104,-100 70,-66 C40,-34 24,-34 46,-2 C6,2 -26,-18 -40,-46 C-86,-70 -100,-140 -74,-190Z'
    s = nhoe(ma('ml'), p(than, '#FFFFFF', 34).replace('#2A2E33', '#DCE8F6'), .75, 13) + nhoe(ma('ml'), p(than, '#F6FAFF', 5).replace('#2A2E33', '#A9BCD2'), 1, 2)
    s += nhoe(ma('ml'), n_('M-44,-150 C-30,-120 -40,-90 -20,-60 M40,-150 C30,-116 44,-90 26,-60', 9, '#CFDDEE'), .9, 4)
    mat_ = d.doi_(p('M12,-222 C20,-244 48,-248 56,-232 C52,-212 26,-206 12,-222Z', '#8A1A22', 0) + e(35, -227, 9, 9, '#FF3A3E', 0) + e(35, -227, 3.6, 3.6, '#FFE0D8', 0))
    return G.dat(0, -34, 1, s + nhoe(ma('ml'), mat_, 1, 1.2) + nhoe(ma('ml'), p('M-24,-186 Q0,-196 24,-186 Q18,-162 0,-160 Q-18,-162 -24,-186Z', '#8FA2BA', 0), .85, 3))


def luc_tuc():
    """1994: "một con Lục Túc Ma Tích" đại hán hứa tặng, chỉ nhắc tên. Cùng họ Bát Túc Ma Tích (đã duyệt, 1986): dùng dáng con đó, còn sáu chân, không yên, vảy nâu (tự chọn)."""
    c = inspect.getsource(dot1.bat_tuc)
    for cu, moi in (('(-34, 24, 82, 136)', '(-28, 34, 90)'), ('(-84, -14, 48, 108)', '(-70, -6, 58)'), ('dat(-94, -138, .96, d)', 'dat(-104, -140, .98, d)'), ('dat(20, 14, .92, yen) + ', ''), ("M('#3C4048', '#8B8F98', '#23262C', '#565B66', mat='#E9B93A'", "M('#8A6844', '#DCC49A', '#573E26', '#6A4C2E', mat='#7AE05A'"), ('def bat_tuc', 'def _luc')):
        assert cu in c, cu
        c = c.replace(cu, moi)
    ns = dict(vars(dot1))
    exec(c, ns)
    return ns['_luc']()


def sa_anh():
    """2002: Sa Ảnh thú trong Huyễn Khiếu sa mạc, "xuất quỷ nhập thần", am hiểu ẩn nặc; không tả hình. Thú màu cát thân dưới tan vào cát (tự chọn)."""
    s = G.bo(thu_goc(('#D8B67C', '#A8844E', '#F2E0BA'), '#8A3AD0'), 'M-11,-232')
    s = tren_minh(s, ''.join(n_(f'M-90,{y} Q-40,{y - 14} 10,{y} T110,{y} T210,{y}', 4.5, '#B8935A') for y in range(-190, -20, 22)))
    cat_ = p('M-196,8 C-180,-34 -130,-30 -104,-46 C-70,-62 -30,-40 6,-50 C50,-66 90,-40 124,-50 C160,-52 190,-24 204,8 C120,22 -120,22 -196,8Z', '#E6CB94', 3.6) + n_('M-150,-8 Q-110,-24 -70,-10 M-30,-20 Q10,-34 50,-18 M90,-14 Q130,-30 164,-8 M-60,6 Q-20,-6 30,4', 3.4, '#B8935A')
    bui = nhoe(ma('sa'), p('M-190,-10 C-216,-110 -120,-230 0,-250 C130,-250 216,-140 200,-20 C120,6 -120,10 -190,-10Z', '#EBD6A6', 0), .7, 14)
    return bui + f'<g opacity=".88">{bo_bong(d.T(s))}</g>' + cat_


def lang_kl():
    """2014: ma tinh khôi lỗi đê giai hình sói do Hàn Lập phỏng chế, trên thân có "ban văn (sọc vằn)", toàn thân xanh biếc (DB). Đồng sỉn ngả xanh rêu, sọc vằn khắc. Cũng là khôi lỗi Thanh Lang (2032), khôi lỗi sói kéo phi xa (2272)."""
    b = dict(sam='#22403C', dam='#3E6A62', vua='#54857A', sang='#6F9E90', vien='#B8A468')
    s = kl_soi(b)
    van = ''.join(p(f'M{x},{-178} q10,24 -4,48 q-2,-26 -10,-46Z', b['vien'], 2) for x in (84, 106, 128, 150)) + p('M-62,-70 q14,6 28,0 q-14,14 -28,0Z M36,-70 q14,6 28,0 q-14,14 -28,0Z', b['vien'], 2)
    return tren_minh(s, van)


def nguy_tien():
    """2019: Ngụy Tiên Khôi Lỗi của Nguyên Yểm, "vẫn là một biểu tình đờ đẫn", trong chứa vật trắng "đậm đặc giống như chất lỏng" là Ma Hồn lực; Chỉ Thủy (thanh niên Linh tộc) là một cỗ. Dáng thanh niên áo bào, da đồng sỉn sáng, khớp neon, ngực có khoang sáng trắng."""
    b = dict(sam='#4A4434', dam='#857A5C', vua='#A79B78', sang='#CFC4A4', vien='#C0A15C')
    AO, AD = '#5C7488', '#3A4C5C'
    a, c = toc_xoa('#3E4048')
    m = d.mat_neon_nguoi(False) + n_('M-5,38 Q0,42 5,38 M-16,60 L16,60', 4.4, b['sam']) + n_('M-22,64 L-26,88 M22,64 L26,88', 4, b['sam'])
    ao = p('M-52,-84 Q0,-72 52,-84 L74,-4 C44,8 -44,8 -74,-4Z', AO, 3.6) + n_('M-28,-70 L-38,-2 M26,-70 L36,-2', 3, AD) + p('M-52,-98 Q0,-86 52,-98 L54,-80 Q0,-68 -54,-80Z', AD, 3.4)
    nguc = nhoe(ma('nt'), e(0, -126, 28, 24, '#FFFFFF', 0), .9, 5) + e(0, -126, 17, 17, b['vien'], 3.4) + e(0, -126, 11, 11, '#FBFEFF', 2)
    s = d.nguoi(b['sang'], AO, AO, '#2C3640', d.dau_nguoi(b['sang'], m + c, sau=a.replace('190', '120')), ao=AO, them=ao)
    k = d.doi_(p('M72,-96 L96,-90 L94,-80 L70,-86Z', b['vien'], 2.8) + d.cham_neon(82, -88, 3)) + nguc
    i = s.index('<g transform="translate(0,-222)')
    return s[:i] + s[i:] + k


def tinh_tuong():
    """2075-2076: Tinh Tượng Thú của Nguyên Sát, "Ma vật trong suốt", thần thông băng lạnh, phân thân hàng trăm. Truyện không tả hình gốc (phân thân mang mặt chủ); suy từ tên (tinh tượng: voi pha lê): voi băng trong suốt."""
    F, DM, S, VI = '#CFE9F6', '#9CCBE2', '#F2FBFF', '#5E93B4'
    tai = d.doi_(p('M44,-64 C78,-100 132,-92 140,-44 C144,0 118,40 84,44 C62,30 52,-10 44,-64Z', F) + p('M62,-52 C84,-76 116,-70 122,-38 C122,-8 106,18 86,24 C74,6 66,-20 62,-52Z', DM, 0))
    voi_ = p('M-24,18 C-24,54 -30,84 -16,108 C-4,126 28,126 34,104 C36,94 24,88 18,96 C12,104 2,100 4,86 C8,62 22,46 24,18Z', F) + n_('M-22,44 L18,44 M-24,62 L10,62 M-22,80 L4,80', 3, VI)
    nga_ = d.doi_(p('M28,28 C30,54 42,72 62,78 C56,62 50,44 48,24Z', '#FFFFFF', 3.2))
    dau = tai + p('M0,-84 C48,-84 72,-52 70,-12 C68,22 44,36 0,36 C-44,36 -68,22 -70,-12 C-72,-52 -48,-84 0,-84Z', F) + p('M-34,-66 L-6,-76 L-18,-44Z M20,-70 L44,-54 L26,-46Z M-56,-20 L-46,-6 L-58,4Z', S, 0)
    dau += nga_ + voi_ + d.doi_(e(38, -14, 9, 10, '#2F7FC4', 3) + e(38, -13, 4, 6, '#17304A', 0) + e(35, -18, 2.6, 3, '#FFFFFF', 0) + n_('M24,-30 L52,-34', 4.6))
    s = thu((F, DM, S), dau, 'tt42', bo_nguc=True, y_dau=-172)
    s = tren_minh(s, p('M60,-180 L104,-190 L92,-140Z M118,-176 L160,-170 L140,-128Z M84,-118 L112,-126 L104,-92Z M-68,-96 L-40,-90 L-58,-50Z M44,-92 L70,-86 L54,-48Z', S, 0) + n_('M92,-140 L118,-176 M92,-140 L112,-126 L140,-128', 2.6, '#8FC0DA'))
    s = s.replace('stroke="#2A2E33"', f'stroke="{VI}"')
    return nhoe(ma('tg'), p('M-180,0 C-206,-120 -120,-290 10,-300 C140,-300 210,-180 196,-50 C186,-4 140,10 50,10 C-30,14 -140,12 -180,0Z', '#D6F0FF', 0), .8, 14) + f'<g opacity=".9">{s}</g>'


def ba_bo_xuong():
    """2096: "ba bộ xương người trong suốt như ngọc", mỗi con cầm "một cái khiên bằng xương trắng như ngọc", một cốt chùy tỏa khí đen. Ba bộ so le."""
    x = '#EAF4EC'
    def con(px, py, k):
        chuy_ = nhoe(ma('bx'), p('M56,-150 C44,-190 66,-222 92,-226 C124,-220 134,-186 120,-150 C104,-132 72,-132 56,-150Z', '#22202A', 0), .7, 6) + d.ong('M84,-40 L88,-150', 9, x) + e(88, -172, 22, 24, x, 3.6) + ''.join(G.dat(88, -172, 1, p('M-6,-22 L0,-38 L6,-22Z', x, 3), g) for g in (-70, -35, 0, 35, 70))
        khien = p('M-122,-116 C-104,-124 -72,-124 -54,-116 C-50,-76 -64,-42 -88,-26 C-112,-42 -126,-76 -122,-116Z', '#F7FBF4', 3.6) + p('M-110,-106 C-98,-110 -78,-110 -66,-106 C-64,-78 -72,-56 -88,-44 C-104,-56 -112,-78 -110,-106Z', '#D3E6D8', 2.8) + n_('M-88,-106 L-88,-48', 3, '#8FB09A')
        return G.dat(px, py, k, bo_xuong(x, '#7A5AF0', cam=chuy_, toi='#22202E', lo='#E6DCFF') + khien)
    return con(4, -120, .7) + con(-88, -18, .72) + con(92, 0, .74)


def giap_si_roi():
    """2147: đội giáp sĩ trên tòa thành đất giữa sa mạc, "Khuôn mặt đám giáp sĩ này vô cảm", đủ loại áo giáp, binh khí, "chính là một loại rối đặc chế". Đồng sỉn ngả vàng đất; hai con so le, giáp và binh khí khác nhau."""
    b1 = dict(sam='#4A3A20', dam='#7C6238', vua='#A08250', sang='#BFA271', vien='#CDAE68')
    b2 = dict(sam='#4A3224', dam='#74503A', vua='#946A4C', sang='#B78E68', vien='#CDAE68')
    mu1 = p('M-98,4 C-104,-76 -56,-114 0,-114 C56,-114 104,-76 98,4 L78,-20 Q0,-46 -78,-20Z', b1['vua'], VD) + p('M-14,-110 L-8,-142 L8,-142 L14,-110Z', b1['vien'], 4)
    mu2 = p('M-108,-20 L-70,-60 C-50,-104 50,-104 70,-60 L108,-20 Q0,-46 -108,-20Z', b2['vua'], VD) + p('M-9,-94 L0,-128 L9,-94Z', b2['vien'], 4)
    return G.dat(-76, -90, .8, kl_nguoi(b2, mu=mu2, cam=d.giao_dai('#6E4A2C', '#B8B4A0'), nam=0)) + G.dat(54, 0, .96, kl_nguoi(b1, mu=mu1, cam=d.dao_dai('#C6C2AE', b1['dam']), nam=16))


def roi_ma_tinh():
    """2182: con rối ma tinh khổng lồ mặc "áo giáp màu đen, trên tay cầm một lưỡi hái lớn trong suốt, toàn thân được lửa đỏ bao bọc, mặt không một chút biểu cảm", mắt là tinh thạch đỏ đậm. Đồng sỉn ngả đen; mắt đỏ theo lời tả, khớp neon theo mẫu. Cũng là Ma Tinh Khôi Lỗi (2212)."""
    b = dict(sam='#17171B', dam='#2C2B2E', vua='#403D3E', sang='#7E7158', vien='#A8874A')
    hai_ = d.gay(84, 10, 84, -262, 8, '#3A302A') + p('M80,-258 C116,-290 164,-282 188,-226 C160,-250 124,-252 90,-236Z', '#D8F2F8', 3.6).replace('/>', ' fill-opacity=".78"/>') + n_('M100,-254 C126,-266 150,-260 168,-244', 2.8, '#FFFFFF') + p('M74,-262 L96,-262 L96,-232 L74,-232Z', b['vien'], 3)
    mu = p('M-102,10 C-110,-78 -58,-118 0,-118 C58,-118 110,-78 102,10 L80,-8 L72,-30 L-72,-30 L-80,-8Z', b['vua'], VD) + d.doi_(p('M44,-98 C54,-126 76,-142 98,-146 C96,-118 88,-92 72,-72Z', b['vien'], 4))
    mat_do = d.doi_(e(35, 20, 15, 13, '#C81E2A', 4.6) + p('M35,10 L45,20 L35,30 L25,20Z', '#FF7A72', 0))
    s = kl_nguoi(b, mat_them=mat_do, mu=mu, cam=hai_, nam=0, to_tay=1.2)
    return aura_ngon(ma('rm'), 0, -2, 1.12, .96, '#F2603A', '#FFB070') + s


DS = [('cự lang song đầu', lang_hai_dau), ('bò cạp ma', bo_cap_ma), ('Huyễn Khiếu Ma Lang', ma_lang_sa_mac), ('ma thú đầu lộc', dau_loc), ('ma linh', ma_linh), ('Lục Túc Ma Tích', luc_tuc), ('Sa Ảnh thú', sa_anh),
      ('cự lang khôi lỗi', lang_kl), ('Ngụy Tiên Khôi Lỗi', nguy_tien), ('Tinh Tượng Thú', tinh_tuong), ('ba bộ xương cốt', ba_bo_xuong), ('giáp sĩ rối', giap_si_roi), ('Con rối Ma tinh', roi_ma_tinh)]
