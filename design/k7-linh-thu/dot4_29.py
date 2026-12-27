"""Lô 4-29 linh thú đợt 4 (vượn, khỉ). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-29.md."""
from thu4 import *


def kim_tinh_vien():
    """136: Kim Tình Viên, yêu thú cấp hai, lông chế ngòi "bút lông màu vàng tỏa ra ánh sáng vàng rực". Vượn lông vàng, mắt vàng kim sáng (kim tình)."""
    dau = G.dat(0, 0, .86, dau_vuon('#E0A834', '#F2DDB6', '#FBF0D6', '#FFD21E', '#F0C45A'))
    return vuon_dau('#E0A834', '#F2DDB6', '#F6D98A', dau)


def thiet_ti():
    """197: hai Thiết tí viên, yêu thú hạ cấp gặp ven đường. Vượn xám nâu (tự chọn), hai cẳng tay và bàn tay như sắt (theo tên)."""
    dau = G.dat(0, 0, .86, dau_vuon('#6B5D55', '#BFA48E', '#D9C4B0', '#E8A02E', '#85756A', nanh=12))
    return vuon_dau('#6B5D55', '#BFA48E', '#8E7D70', dau, tay_sat=('#7C8794', '#C7D1DC'))


def hai_vien():
    """379: Hải Viên "giống với viên hầu", biết Thủy Tiễn Thuật, lặn biển bắt cá. Khỉ xám lam (tự chọn), tay cầm cá."""
    ca = G.dat(88, -50, 1, p('M-6,18 C-24,-8 -20,-52 0,-72 C18,-50 20,-8 6,18Z', '#9FC4D8') + p('M0,14 L-18,38 L0,31 L18,38Z', '#6F9AB4') + e(-6, -52, 3.4, 4, '#1A1C20', 0) + n_('M-12,-36 Q0,-28 13,-36', 3, '#5A86A0'), 14)
    dau = G.dat(0, 0, .86, dau_vuon('#5F8296', '#CFE0DE', '#E8F1EE', '#2E6FA8', '#7FA2B4'))
    return G.dat(0, 0, .94, vuon_dau('#5F8296', '#CFE0DE', '#A9C6D0', dau, cam=ca, duoi=duoi_khi('#5F8296')))


def hoa_thach():
    """468: Hoá thạch thú, "một con khỉ màu lam, như một tia chớp bay đến bám vào cánh tay", ẩn trong đá. Khỉ nhỏ lông lam, đuôi dài."""
    dau = G.dat(0, 0, .92, dau_vuon('#3F78C0', '#D6E4F2', '#F0F6FB', '#F2C23A', '#6A9CD8'))
    return G.dat(0, 0, .84, vuon_dau('#3F78C0', '#D6E4F2', '#9CC0E8', dau, duoi=duoi_khi('#3F78C0')))


def thanh_lan():
    """653: Thanh Lân Phi giáp kéo xe Nam Lũng Hầu, "đầu một sừng không khác gì Kỳ Lân tiên thú". Dáng lân đã chốt, vảy xanh, bỏ hai sừng khung, một sừng giữa trán."""
    s = d.lan('#3E9C8C', '#23695E', '#D8F0DE', '#1F5F7A', '#4FB0C0', '#E8D9A8', '#F2C23A', '#2B7A6C', co_lua=False)
    s = G.bo(s, 'M22,-218', 'M29,-244', 'M0,-226 L10,-210')
    sung = p('M-13,-214 C-13,-246 -6,-278 5,-302 C12,-276 16,-246 14,-214 Q0,-204 -13,-214Z', '#E8D9A8') + n_('M-12,-230 Q1,-223 14,-231 M-9,-250 Q2,-244 13,-251 M-5,-270 Q3,-265 10,-271', 2.6, '#A8926A')
    i = s.rindex('</g></g>')
    return s[:i] + sung + s[i:]


def tu_nhi():
    """718: khí linh trong cây côn của Lục mỗ, cự viên lông vàng "hung ác dị thường", ôm đại côn trắng. Tứ nhĩ kim viên: bốn tai lông."""
    tai = d.doi_(p('M52,-34 C66,-66 92,-76 112,-70 C108,-48 92,-26 66,-14Z', '#D99A2A') + p('M66,-36 C76,-52 90,-60 101,-60 C97,-46 86,-34 72,-26Z', '#F6DFB4', 0) + p('M62,2 C86,-10 110,-8 122,4 C112,20 88,28 62,22Z', '#D99A2A') + p('M76,8 C90,2 104,3 112,8 C102,16 88,19 76,17Z', '#F6DFB4', 0))
    h = G.bo(dau_vuon('#E8AE36', '#E6C79A', '#F4DFBC', '#E8402E', '#F2C75A', nanh=16), 'cx="82"', 'cx="83"')
    con = G.dat(88, -50, 1, n_('M0,34 V-250', 21, '#2A2E33') + n_('M0,34 V-250', 14, '#F4F2EA') + n_('M-7,-20 H7 M-7,20 H7 M-7,-226 H7 M-7,-238 H7', 3, '#B9B4A4'), 6)
    return G.dat(0, 0, 1.04, vuon_dau('#E8AE36', '#E6C79A', '#F6D98A', G.dat(0, 0, .86, tai + h), cam=con))


def nghiet_vien():
    """946: "đúng là một quái vật thân rắn mặt vượn lại còn có một đôi tay dài", phủ "ô hắc lân phiến", tay cầm "một đoạn cốt mâu sắc bén dị thường", mắt đỏ ngầu."""
    F, B, DM = '#3C404C', '#7C8294', '#22242C'
    than, _ = tach_ran(ran_mau(F, B, DM, '#E8402E', v='#5A6072'))
    i, j = than.index('<path', than.index('<path') + 1), than.index('<path d="M-84-122')
    MINH = 'M-22,-196 C-50,-190 -58,-166 -46,-138 C-36,-118 -40,-104 -46,-88 L60,-88 C54,-104 48,-118 56,-138 C64,-166 50,-190 22,-196Z'
    vay = ''.join(f'M{x - 9},{y} Q{x},{y + 10} {x + 9},{y} ' for n, y in enumerate(range(-182, -84, 12)) for x in range(-54 + (9 if n % 2 else 0), 70, 18))
    minh = p(MINH, F) + G.cat('nv-minh', MINH, n_(vay, 2.6, '#6A7084'))
    tay = d.ong('M-44,-176 C-92,-168 -112,-116 -84,-84', 17, F) + d.ong('M44,-176 C98,-174 116,-200 98,-232', 17, F)
    mau_ = G.dat(8, -158, 1, d.gay(-140, 0, 122, 0, 7, '#E9E2CC') + G.p('M116,-13 L138,-20 L134,-9 L186,0 L134,9 L138,20 L116,13Z', '#F6F1E0', 3.4) + G.n_('M128,0 L166,0', 2.4, '#B5AA88'), -39)
    ban = lambda x, y: G.dat(x, y, 1, G.e(0, 0, 14, 14, '#5A6072', 3.6) + G.n_('M-4,-11 V-1 M3,-11 V-1', 2.4), -39)
    dau = G.dat(0, -240, .84, dau_vuon(F, '#A49AA0', '#C2B8BA', '#E8302A', '#565C6E', nanh=18))
    return G.dat(0, 0, .98, than[:i] + minh + than[j:] + tay + mau_ + dau + ban(-86, -82) + ban(98, -232))


def bich_tinh():
    """951: Bích Tình Linh Viên, linh thú cắn nuốt quỷ vật, chỉ nhắc tên. Vượn lông xám bạc (tự chọn), mắt xanh biếc (bích tình)."""
    dau = G.dat(0, 0, .86, dau_vuon('#A9B4BE', '#E6DAD0', '#F6EEE6', '#27C48E', '#C9D2DA'))
    return vuon_dau('#A9B4BE', '#E6DAD0', '#D9E0E6', dau)


def tuyet_vuon():
    """1037: linh thú canh cửa băng thành Tiểu Cực cung, "tuyết vượn chuyên môn sinh trưởng ở cực hàn chi địa", to hơn loại thường. Lông trắng dày rủ ở tay và hông."""
    F = '#F4F7FA'
    dau = G.dat(0, 0, .88, dau_vuon(F, '#A9BCCB', '#C9D8E3', '#3F8FCC', '#DDE6EE'))
    return G.dat(0, 0, 1.08, long_xu(vuon_dau(F, '#A9BCCB', '#E3EBF2', dau)))


def kim_phong_ly():
    """1039: Kim Phong Ly thú "trông như một con mèo lớn", mắt phóng hoàng quang, lông "tựa như được tạo ra từ vàng ròng"; sống thành đôi, con sau "nhỏ hơn một chút". Hai con so le chéo."""
    con = lambda ma: G.bo(thu_goc(('#F2BE34', '#B9822A', '#FFE9A8'), '#FFE14A'), 'M-11,-232')
    s = lambda n: bo_bong(con(n))
    sao = ''.join(d.sao4(x, y, 8, '#FFF6D0') for x, y in ((70, -132), (112, -150), (-34, -60), (124, -64)))
    return G.dat(-86, -128, .56, bong_dat(110) + s(1)) + G.dat(38, 0, .84, G.dat(20, 0, 1, bong_dat(130)) + s(2) + G.dat(-30, 0, 1, sao))


def thuong_vien():
    """1188: "nhiều con Thương Viên chừng một trượng, mặt mày hung ác dị thường", hôi sắc ảnh tử do huyết tế yêu thú hóa thành. Vượn xám, chân tan vào sương xám."""
    dau = G.dat(0, 0, .86, dau_vuon('#7E848E', '#AEB2B8', '#C8CBD0', '#E8402E', '#9AA0AA', nanh=18))
    s = G.bo(vuon_dau('#7E848E', '#AEB2B8', '#A3A8B0', dau), 'cx="0" cy="0" rx="96"')
    khoi = lambda ma, y, mo, m: nhoe(ma, ''.join(e(x, y + dy, r, r * .5, m, 0) for x, dy, r in ((-70, 0, 52), (-20, 8, 56), (34, 6, 56), (78, -2, 48))), mo, 9)
    return G.dat(0, -18, 1, nhoe('tvs', e(0, -140, 120, 130, '#B4B8C0', 0), .45, 16) + s + khoi('tvt', -8, .85, '#C4C8CE'))


DS = [('Kim Tình Viên', kim_tinh_vien), ('Thiết tí viên', thiet_ti), ('Hải Viên', hai_vien), ('Hoá thạch thú', hoa_thach), ('Thanh Lân Phi giáp', thanh_lan), ('tứ nhĩ kim viên', tu_nhi), ('Nghiệt viên', nghiet_vien),
      ('Bích Tình Linh Viên', bich_tinh), ('tuyết vượn', tuyet_vuon), ('Kim Phong Ly thú', kim_phong_ly), ('Thương Viên', thuong_vien)]
