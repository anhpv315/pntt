"""Lô 4-21 linh thú đợt 4 (chim). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-21.md."""
from chim4 import *


def phi_linh():
    """193: Phi Linh khổng tước trung giai, "lông vũ dài nhiều màu sắc có khả năng thoát ly thân thể tự động truy kích đả thương người". Khổng tước lam tím, lông vũ nhiều màu đang tách ra bay hai bên."""
    long_ = lambda m, m2: p('M0,34 C-13,14 -13,-14 0,-38 C13,-14 13,14 0,34Z', m, 3) + n_('M0,46 V-24', 3, '#2A2E33') + e(0, -8, 5.5, 7.5, m2, 2.4)
    mau = (('#E8544A', '#FFE08A'), ('#F2B42A', '#2E7AC0'), ('#8A5AD0', '#FFE08A'))
    bay_ = d.doi_(''.join(G.dat(x, y, .8, long_(*m), g) for (x, y, g), m in zip(((112, -84, 118), (152, -48, 124), (100, -30, 132)), mau)))
    return G.dat(0, -34, 1.12, cong('#2FA3B0', '#F2C24A', '#5A4AB8', '#33287A', '#F2B03A')) + bay_


def bach_dieu():
    """197: "một con chim điêu nhỏ màu trắng" của cô gái áo lục Linh Thú sơn. Điêu nhỏ, đầu ưng."""
    return G.dat(0, 0, .82, chim('07', '#F8F9FB', '#C3CAD4', '#FFFFFF', '#E8A22E', '#E8B83A', ung=True))


def hoa_nha():
    """219: hỏa nha nhà họ Từ, phun yêu hỏa dùng luyện khí. Quạ lửa đỏ thẫm (theo tên và hỏa nha 975 "toàn thân xích hồng"), mỏ quạ đen to, phun lửa."""
    s = chim('06', '#B8281E', '#5E120E', '#E8573A', '#FFD84A', '#2E2A30', chan='#3A2E30', mao='#7E1812', them=G.dat(0, -201, 1, mo_nhon('#2E2A30', .78, '#6A6068')))
    return G.dat(0, -34, 1.04, s + luong_lua('hna', -140, 104, 44))


def phong_khieu():
    """252: trứng Phong khiếu ưng, "ma thú bậc một cấp cao", nuôi lớn giúp canh gác, tìm đồ. Ưng đậu, lông xám lục (tự chọn)."""
    return chim('07', '#7E9488', '#4A5E54', '#DDE6DC', '#F2C22E', '#E8B83A', ung=True, vuot='#3A3D47')


def chi_duong():
    """418: Chi Dương điểu, "toàn thân bao bọc bởi lửa, có hình dáng giống như chim yến bình thường", bay ra từ bức họa thành đàn. Yến lửa: đuôi chẻ đôi dài, cằm đỏ sẫm, không mào."""
    duoi = d.doi_(p('M4,-66 C16,-40 34,-14 58,14 C32,2 8,-18 -4,-46Z', '#D8481E'))
    def yen():
        s = chim('06', '#F2702A', '#B8381A', '#FFE29A', '#8A1E12', '#5A2A1E', mao=False, sau=duoi, yem='#C83A1C')
        s = G.bo(s, 'cy="30" rx="11"', 'M24,-56 L24,-8')
        return s
    con = yen()
    return aura_ngon('cdd', 0, -24, 1.1, .98) + G.dat(-146, -300, .28, bo_bong(yen()), -14) + G.dat(146, -300, .28, bo_bong(yen()), 14) + G.dat(0, -52, .98, con)


def linh_cam_thu_ho():
    """435: Linh Cầm Thử Hổ, chỉ nói "bay một mạch rất xa". Ghép theo tên: mình chim (linh cầm), đầu chuột (thử), vằn hổ (hổ)."""
    van = n_('M0,-52 V-30 M-14,-50 L-10,-32 M14,-50 L10,-32', 5, '#3A2A1E') + d.doi_(n_('M56,-10 L42,-7 M57,6 L43,6', 4.6, '#3A2A1E'))
    s = chim('06', '#E8A03A', '#5E3A1A', '#FFF0CC', '#2A2E33', '#C98A6A', dau=dau_chuot('#E8A03A', '#FFF0CC', '#2A2024') + van, long_canh='#3A2A1E')
    return G.dat(0, -30, 1.04, s)


def tu_van_ung():
    """500: Tử Vân Ưng thổ thuộc tính cấp bốn, "một thân cứng rắn như sắt", "một đôi lợi trảo". Ưng tím xòe cánh, vuốt liềm lớn sắc thép."""
    s = chim('06', '#6A4A9A', '#3E2A66', '#B9A6D8', '#F2B42A', '#E8B83A', ung=True, vuot='#4A4E5C', canh2='#8E70C0')
    return G.dat(0, -10, 1.06, s)


def ngan_duc():
    """503: Ngân Dực Điểu, yêu thú cấp bốn, chỉ có tên. Cánh bạc (theo tên), mình xám lam (tự chọn)."""
    s = chim('06', '#5E7690', '#8D98A8', '#DCE6EF', '#F2C23A', '#E2A448', canh='#CDD5DF', canh2='#F4F7FB')
    return G.dat(0, -30, 1.04, s) + d.sao4(-128, -214, 8, '#FFFFFF') + d.sao4(136, -180, 9, '#FFFFFF') + d.sao4(98, -250, 6, '#FFFFFF')


def ung_dien():
    """516: quái điểu màu lam dài khoảng một trượng, "trên đầu có mào đỏ, mỏ nhọn móng sắc, cả người phát tán ra thanh quang nhàn nhạt, bộ dáng cực kỳ hung ác, xấu xí"."""
    s = chim('06', '#3A6EB0', '#1E3F6E', '#A9C6E4', '#F0483A', '#5A5248', ung=True, mao=False, vuot='#2E3038', them=G.dat(0, -201, 1, mao_do() + mo_nhon('#8A7E6A', .8)))
    return G.dat(0, -20, 1.04, d.quang(s, '#7AE0D0') + s)


def sau_mat():
    """555: ba quái điểu xanh kéo thú xa của Ôn Thiên Nhân, "sáu mắt bốn cánh, dự tợn hung ác nhưng lại bay cực nhanh". Vẽ một con."""
    dau = dau_chim('06', '#2F8F86', '#17534E', '#F2D23A', '#3A3D47', mao='#1F6E66') + nhieu_mat(((25, -21, .62), (15, -38, .46)), '#F2D23A')
    dau = G.bo(dau, 'M15,-211 L43')
    s = chim('06', '#2F8F86', '#17534E', '#A6DCD2', '#F2D23A', '#3A3D47', dau=dau, vuot='#2E3038', sau=canh_sau('#23766E', '#124A44'))
    return G.dat(0, -24, 1.02, s)


DS = [('Phi linh khổng tước', phi_linh), ('bạch điêu', bach_dieu), ('Hỏa Nha', hoa_nha), ('Phong khiếu ưng', phong_khieu), ('Chi Dương điểu', chi_duong), ('Linh Cầm Thử Hổ', linh_cam_thu_ho),
      ('Tử Vân Ưng', tu_van_ung), ('Ngân Dực Điểu', ngan_duc), ('Ưng Diên Thú', ung_dien), ('quái điểu sáu mắt bốn cánh', sau_mat)]
