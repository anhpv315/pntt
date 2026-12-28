"""Lô 4-28 linh thú đợt 4 (chim, dơi, chân linh). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-28.md."""
from thu4 import *


def that_thu_kieu():
    """2121: Thất Thủ Kiêu, "một trong những Phi Cầm Chân Linh thích giết chóc nhất". Kiêu là chim cú: thân chim nâu sẫm, bảy đầu cú (theo tên)."""
    F, D_ = '#6E5A4C', '#3A2E28'
    dau = dau_cu(F, '#CDB99C', D_, '#F0482E', '#E0A83A')
    cac = (((-104, -258, -22), (104, -258, 22), (-54, -304, -10), (54, -304, 10)), ((-62, -218, -12), (62, -218, 12), (0, -250, 0)))
    s = chim('06', F, D_, '#B8A488', '#F0482E', '#E0A83A', vuot='#23201E', dau='', them=nhieu_dau_chim(cac, F, dau, .56))
    return G.dat(0, -12, 1.04, s)


def doi_dau_dan():
    """2203: con dơi lớn nhất giữa biển dơi, "hoa văn màu vàng nhạt phủ kín cơ thể", "trên trán còn có một con mắt thứ ba đỏ như máu"."""
    V = '#F2D27A'
    van = n_('M-22,-140 C-14,-152 -6,-148 0,-138 C6,-148 14,-152 22,-140 M-26,-120 C-16,-132 -6,-126 0,-116 C6,-126 16,-132 26,-120 M-18,-98 C-10,-108 -4,-104 0,-96 C4,-104 10,-108 18,-98', 4, V)
    canh = d.doi_(n_('M74,-150 C86,-164 100,-158 98,-146 C96,-138 86,-140 88,-147 M112,-160 C124,-176 140,-168 136,-156 C133,-148 123,-151 126,-158', 4, V) + n_('M42,-176 Q50,-188 46,-200', 3.4, V))
    s = doi_bay('#8E1A22', '#B8303A', '#4E0A12', '#F2C23A', TAI='#D87A70', bung='#A02A32', them=van, dau_them=canh + mat_thu_ba(0, -232, .5))
    return G.dat(0, -8, 1.08, s)


def bay_doi_do():
    """2203: "biển dơi đỏ như máu", mỗi con bằng đầu người, "răng nanh trong miệng hoàn toàn lộ ra". Ba con so le, con nhỏ ở xa."""
    con = lambda n: doi_bay('#C8242C', '#E85A58', '#6E1018', '#F6E04A', TAI='#F4B0A8', nanh=1.5)
    return G.dat(-96, -210, .5, con(0), -8) + G.dat(112, -238, .38, con(1), 8) + G.dat(30, -16, .82, con(2))


def quai_cam_do():
    """2206: quái cầm cấp Hợp Thể "cả người đỏ rực như lửa, hình thể khổng lồ như trâu", đậu cành cây canh gác. Chim đỏ đậu, thân to tròn, ngực ưỡn."""
    s = chim('07', '#E03A22', '#8E1A10', '#F8A04A', '#F6E04A', '#E8B03A', mao='#F6A02A')
    return G.dat(0, 0, 1.16, s)


def quai_cam_xam():
    """2206: quái cầm Hợp Thể "lông cứng màu xám tro khắp mình mẩy, ở trên đầu có một cái bướu thịt xấu xí", con lim dim ngủ hai mắt nửa nhắm nửa mở."""
    F, D_ = '#8A8C90', '#505358'
    buou = p('M-28,-40 C-38,-62 -20,-84 0,-80 C10,-92 36,-80 30,-60 C38,-52 34,-42 26,-38 Q0,-52 -28,-40Z', '#B87A6E', 3.6) + n_('M-16,-60 Q-10,-68 -2,-64 M10,-70 Q18,-72 20,-64 M4,-54 Q12,-58 16,-52', 3, '#7E4A42')
    dau = G.bo(dau_chim('07', F, D_, '#E0A83A', '#6A6258', mao=False), 'M15,-211') + d.doi_(G.p('M14,-8 C18,-18 38,-18 43,-8 L43,6 Q28,2 14,6Z', F, 0) + n_('M15,5 Q28,1 42,5', 4)) + buou
    long_ = ''.join(p(f'M{x - 5},{y} L{x + (3 if x > 0 else -3)},{y + 17} L{x + 5},{y}Z', D_, 0) for x, y in ((-24, -128), (0, -132), (24, -128), (-34, -104), (-12, -106), (12, -106), (34, -104), (-24, -80), (0, -82), (24, -80)))
    canh = d.doi_(''.join(p(f'M{x},{y} L{x + 12},{y + 10} L{x - 1},{y + 11}Z', D_, 2.4) for x, y in ((64, -120), (69, -100), (71, -80), (68, -60))))
    s = chim('07', F, D_, '#B4B5B6', '#E0A83A', '#6A6258', dau=dau)
    return G.dat(0, 0, 1.12, canh + G.bo(s, 'M-20,-118') + long_)


def quai_dieu_chin_dau():
    """2238: dạng thật của Việt Long, "quái điểu chín đầu thân dài hơn nghìn trượng", các đầu hung ác, "một thân bao phủ bởi linh vũ ngũ sắc rực rỡ diễm lệ"."""
    cac = (((-124, -268, -26), (124, -268, 26), (-68, -318, -12), (68, -318, 12), (0, -336, 0)), ((-86, -222, -16), (86, -222, 16), (-32, -262, -6), (32, -262, 6)))
    F, D_ = '#3F8FCC', '#1F4E7E'
    dau = dau_chim('06', F, D_, '#F6E04A', '#F0A23A', mao='#D8483E')
    s = chim_ngu('#D8483E', '#7E2A6A', '#FFE7A8', '#F6E04A', '#F0A23A', '#4FAE6E', dau='', vuot='#3A2A40', them=nhieu_dau_chim(cac, '#4FAE6E', dau, .44, day=7))
    return G.dat(0, -10, 1.04, s)


def ung_khong_lo():
    """2253: ưng khổng lồ vệ sĩ Dị Hùng Tộc cưỡi, "màu ngăm đen, hình thể to lớn dị thường", "thần dũng". Ưng đen nâu đậu."""
    s = chim('07', '#45403E', '#262220', '#6A625C', '#F0A82E', '#E8B83A', ung=True, mao=False)
    return G.dat(0, 0, 1.18, sang_vien(s, '#8A8078'))


def dau_huou_than_nguoi():
    """2291: "một con quái vật đầu hươu thân người, thân mang lân giáp màu đen xì, cầm trong tay một con dao khổng lồ màu bạc"."""
    dau = G.dat(0, -216, .84, dau_huou('#9A6E46', '#E2CBA6', '#E8503A'))
    dao = G.dat(84, -66, 1.34, G.dat(-84, 66, 1, d.dao_dai('#DCE3EB', '#4A4E58')))
    s = d.nguoi('#9A6E46', '#7E5836', '#3A3C46', '#26282F', dau, giap='#454854', dam='#7A8094', cam=dao, nam=16)
    vay = ''.join(n_(f'M{x - 7},{y} Q{x},{y + 9} {x + 7},{y}', 2.6, '#7A8094') for y, xs in ((-116, (-34, -18, 18, 34)), (-104, (-26, -10, 10, 26))) for x in xs)
    return s + vay


def chim_gay():
    """2301: "vài chục con chim gáy màu huyết sắc khổng lồ" từ linh thú hoàn, kêu u u. Chim cu gáy đỏ máu, cườm cổ, gốc mỏ sáng."""
    F, D_ = '#B4202A', '#6A0E16'
    s = chim('07', F, D_, '#E0787A', '#F2B03A', '#4A3A3E', mao=False)
    cuom = ''.join(e(x, y, 3.8, 3.8, '#FBE3D8', 0) for x, y in ((-19, -132), (-7, -129), (7, -129), (19, -132), (-25, -126), (-9, -120), (9, -120), (25, -126)))
    return G.dat(0, 0, 1.12, s + cuom)


def chon_bac():
    """2307: tiểu thú của Văn Tâm Phượng hóa thành "một con Chồn lớn màu bạc có hai cánh thịt mọc sau lưng"."""
    sau, truoc = canh_vai(canh_mang('#8E8AA0', '#D8B8C4'), 1.04, 4, x=60, y=-110, goc_canh=(62, -122))
    return G.dat(24, 0, 1, thu(('#D3DAE4', '#97A2B2', '#FFFFFF'), dau_chon('#D3DAE4', '#FFFFFF', '#8A6AD0'), 'cbac', sau_than=sau, tren_than=truoc, bo_nguc=True))


def cu_tuoc():
    """2331: Chân linh "chim Tước khổng lồ toàn thân bao phủ bởi quang diễm mênh mông màu xám xịt" (Thái Tước, 2329). Chim xám, quầng xám mờ quanh thân."""
    qd = nhoe('ctx', ''.join(e(x, y, a, b_, '#8F939C', 0) for x, y, a, b_ in ((0, -170, 150, 130), (-110, -190, 70, 80), (110, -190, 70, 80), (0, -60, 100, 60))), .42, 16)
    dau = dau_chim('06', '#7E828C', '#4A4D56', '#F0D27A', '#4A4D56', mao=False, yem='#C9CCD2')
    return qd + G.dat(0, -12, 1.08, chim('06', '#8C909A', '#4F535D', '#D3D6DB', '#F0D27A', '#4A4D56', chan='#6A6E78', vuot='#33353C', dau=dau))


def quai_dieu_den():
    """2376: "một con quái điểu đen sì", thiếu nữ Đại Nhi đứng trên đầu nó. Chim đen lớn mỏ dài, mào lông dựng (tự chọn)."""
    dau = dau_chim('06', '#33343E', '#1E1F27', '#E8503A', '#7A7E8A', mao='#4A4C5A') + mo_nhon('#7A7E8A', .9)
    return G.dat(0, -10, 1.1, sang_vien(chim('06', '#33343E', '#1E1F27', '#4A4C5A', '#E8503A', '#7A7E8A', dau=dau, vuot='#1A1B22'), '#787E90'))


DS = [('Thất Thủ Kiêu', that_thu_kieu), ('dơi đầu đàn', doi_dau_dan), ('bầy dơi đỏ', bay_doi_do), ('quái cầm đỏ rực', quai_cam_do), ('quái cầm xám tro', quai_cam_xam), ('quái điểu chín đầu', quai_dieu_chin_dau), ('ưng khổng lồ', ung_khong_lo),
      ('quái thú đầu hươu', dau_huou_than_nguoi), ('chim gáy huyết sắc', chim_gay), ('Chồn lớn màu bạc', chon_bac), ('Cự Tước màu xám', cu_tuoc), ('quái điểu đen sì', quai_dieu_den)]
