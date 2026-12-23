"""Lượt lớn: 100 nhân vật trên khung A, chia 5 bảng -> bang-2.svg ... bang-6.svg, và tat-ca.svg (cả 136 người).
Nguồn từng chi tiết: nguon-luot-lon.md."""
import pathlib
from types import SimpleNamespace as NS
import ve_nhan_vat as v
from bo_phan import MD
def toi(m, k=.7): return '#' + ''.join(f'{int(int(m[i:i+2], 16)*k):02X}' for i in (1, 3, 5))
def M(ten, ta, da, toc, ao, vien, dai, **k):  # nam
    d = dict(MD, nu=False, ten=ten, ta=ta, da=da, toc=toc, ao=ao, ao_d=toi(ao), vien=vien, dai=dai, giay=toi(dai, .8), ho=False, vai=(1, 1), tran=False,
             rau_kieu='ram', co_ao='cheo', phu=(), co=1, da2=None, may=None, lot=None, ngoai=None)
    d.update(k)
    if d['rau']: d['rau'] = toc  # râu tóc luôn cùng màu
    return NS(**d)
def F(*a, **k): return M(*a, **{**dict(nu=True, mai='giua', nhin='nu', may='cong', mieng='hong', ma=True, co_ao='v'), **k})
DEN, DA, TRANG, NGAM = '#26242E', '#F0CDA9', '#FBE9E0', '#D3A077'
BAC, HOARAM = '#DADCDD', '#A9A8A4'

BANG = {
2: ('Yêu tộc, linh vật', [
    M('Phong Hi', 'Liệt Phong Thú, tóc xanh, mũ bạc, cánh xanh', '#EFE3D0', '#23614F', '#3F8F86', '#CDE9DF', '#28625C', cai='quan', tram='#C9D1DA', mai='nguoc', nhin='ti', mong='#2FA58E', may='xech', mieng='nhech', co_ao='dung', vai=(.95, 1.06), canh=('#8FE0CC', '#2F9C8C'), phu=['canh', 'mui_nhon']),
    M('Thiên Lan thánh thú', 'tiểu đồng tóc đỏ, chân trần', '#FCE3D2', '#C8432F', '#5FB08C', '#F3E7B8', '#D99A3A', co=.86, sau='khong', dinh='hai_bui', mai='tre', cai='no2', tram='#F0C341', nhin='nu_to', mong='#8A3FC0', may='xech', mieng='toe', ma=True, co_ao='tron', canh=('#C9A2EE', '#8A5BC4'), phu=['canh', 'tay_tran'], giay='#FCE3D2'),
    M('Địa Huyết', 'toàn thân trong huyết bào, huyết vụ quanh người', '#2C0F14', '#3A1518', '#8E1822', '#4A0D13', '#4A0D13', kieu='trum', mat='ghep', nhin='trang', mong='#F04A3A', may='khong', mieng='mim', co_ao='choang', quang='#C8404A', phu=['khoi']),
    F('Hắc Phượng Yêu Vương', 'Tiêu Quán, hắc y phụ nhân cao gầy, uy nghiêm', TRANG, '#1F1D28', '#2B2833', '#C9A24A', '#C9A24A', co=1, dinh='cao', cai='mien', nhin='nu_sac', mong='#8E5BB8', canh=('#4B4660', '#24222E'), phu=['canh'], vai=(0.98, 1.05), mieng='son', moi='#A8323E', ma=False, co_ao='dung', canh_kieu='cao'),
    M('Hoa Thạch lão tổ', 'Thủy tộc, giáp vảy cá', '#8FB8AE', '#2F5A66', '#3D7C86', '#BFE3D6', '#2A4F58', mai='nguoc', dinh='nho', may='ram', nhin='doc', mong='#F0D35A', mieng='nanh', ngoai='giap', ao2='#79B5B0', vay='#4F8F88', phu=['vay'], gia=1),
    F('Mộc Thanh', 'Mộc Linh da đen, ngồi trên hoa vàng', '#7A6358', '#1E3A2C', '#2E4A3C', '#7CC08A', '#1E3228', sau='song', nhin='nu_sac', mong='#5FD08A', mieng='hong', moi='#B5545A', ma=False, vai=(.97, 1.04), phu=['hoa_vang', 'hoa_vang2']),
    F('Quỷ Bà', 'mỹ phụ quỷ yêu tóc trắng', '#E6EAEC', '#EDEFF2', '#4B5566', '#A9B8C8', '#2C3340', dinh='cao', cai='tram_cao', tram='#6E7F95', mai='bay', nhin='nu_sac', mong='#7FA6C4', mieng='son', moi='#7A2A40', ma=False, co_ao='dung', quang='#A9BCCB', phu=['khoi']),
    M('Thạch Côn', 'Thạch Kiến tộc, da vàng, chiến giáp ánh vàng', '#C2A46C', '#4A3F33', '#6A6258', '#C9B68E', '#3E382F', vai=(1.18, 1.12), tran=True, sau='khong', mai='ngan', may='ram', nhin='ti', mieng='meo', co_ao='ho', phu=['mui_be', 'nut_da'], ngoai='giap', ao2='#E2B948'),
    F('Khúc Nhi', 'nữ đồng linh sâm, tết bím', '#FDEBDD', '#2F2A2C', '#FFFFFF', '#CFE6BE', '#7DB868', co=.86, sau='bim', mai='bang', nhin='nu_to', co_ao='tron', phu=['la_sam']),
    F('Tiểu Hồng', 'thiếu phụ Hắc Phượng tộc, váy đen', TRANG, '#2A1D24', '#2C2830', '#C2452F', '#C2452F', dinh='cao', cai='tram_cao', tram='#E0703A', mai='bay', nhin='nu_sac', mong='#D0542E', mieng='son', moi='#B3262E', long='#B8402C', phu=['long_den'], lot='vien', tay='#4A3236'),
    F('Đại Nhi', 'giống Nam Cung Uyển, áo tím', '#FCE6DA', DEN, '#8D6BB8', '#E2D3F2', '#5E4488', dinh='vong2', cai='mien', tram='#4B4660', mong='#6E4FA0', co_ao='ngang', long='#4B4660', phu=['long_den']),
    M('Ngân Sí Dạ Xoa', 'thi yêu lông xanh, cánh bạc, răng nanh', '#A9B7A0', '#4F7F5E', '#4B4F55', '#C2A860', '#33363B', sau='xu', mai='xu', nhin='trang', mong='#DDE6F2', may='ram', mieng='nanh', co_ao='ho', canh=('#EEF1F6', '#A7B0BF'), phu=['canh'], canh_kieu='cao'),
    F('Khuê Linh', 'huyền quy hoá hình, tóc ngắn, da ngăm', '#8A6A54', '#1F1E22', '#3A3B40', '#A5443A', '#A5443A', vai=(1.2, 1.02), sau='khong', dinh='nho', cai='dai', tram='#A5443A', mai='nguoc_nu', nhin='nu', may='ram', mieng='meo', moi='#8A3A34', ma=False, co_ao='lech', phu=['mai_rua', 'mui_be']),
    M('Vạn Niên Thi Hùng', 'gấu trắng thi yêu, dạng lão giả', '#CFC8BA', '#EEEDE8', '#6B7560', '#D8D6C4', '#454C3E', vai=(1.16, 1.08), mai='nguoc', rau=True, rau_kieu='quai', nhin='trang', mong='#58D66A', may='xuoi', mieng='mim', gia=1, phu=['tai_gau']),
    M('Lục Dực', 'sương công, sáu cánh ve, linh văn', '#F4EFEA', '#E6ECF2', '#FAFBFD', '#B9C9DA', '#8FA3BC', mai='lech', nhin='sac', mong='#7FA6CB', may='kiem', may_mau='#8597AE', mieng='meo', co_ao='dung', phu=['canh_ve', 'linh_van']),
    M('Xa lão yêu', 'hoá thân ấu đồng ba chỏm, khoá bạc', '#FBE3D6', '#2A2529', '#B23A3A', '#F0D9A0', '#5A2424', co=.86, sau='khong', dinh='ba_chom', mai='tre', nhin='thuong', mong='#E0353A', may='xech', mieng='nhech', ma=True, co_ao='tron', phu=['ngan_toa']),
    F('Lôi Lan', 'Thiên Bằng tộc, cánh bạc', '#FBEDE6', '#3B3F52', '#D5DBE4', '#8FA3C4', '#6F84AA', dinh='nho', cai='dai', tram='#8FA3C4', mai='bay', mong='#6F84AA', canh=('#F2F5FA', '#AEBACC'), phu=['canh'], canh_kieu='cup', lot='may', van='#8FA3C4'),
    M('Bạch Bích', 'Thiên Bằng tộc, cánh vàng', DA, '#3A2E26', '#EBCB62', '#FFF5D6', '#A8792A', dinh='bui', cai='tram', tram='#A8792A', canh=('#F7D667', '#D19A2A'), phu=['canh'], canh_kieu='cao'),
    F('Kim Duyệt', 'thiếu nữ Thiên Bằng, lông vàng', '#FDE8DA', '#5A4028', '#FFFFFF', '#F0CF72', '#D19A2A', co=.93, dinh='hai_bui', cai='no2', tram='#D19A2A', mai='bang', nhin='nu_to', canh=('#FBE28C', '#E0AE3A'), phu=['canh']),
    F('Lung Mộng', 'công chúa Ngân Nguyệt Lang, mắt biếc', '#FBEFE9', '#C3CAD8', '#5B6C9A', '#DCE3F2', '#39466E', mai='bay', nhin='nu_sac', mong='#2FB08E', mieng='son', moi='#B8485A', co_ao='dung', phu=['tai_soi']),
]),
3: ('Ma giới, dị tộc, tiên nhân', [
    M('Kim Giao Vương', 'giao long, kim giáp, sừng', '#E9C78E', '#6A4A1E', '#D9A62E', '#8A5A16', '#8A5A16', vai=(1.14, 1.08), mai='nguoc', nhin='doc', mong='#F6E27A', may='ram', mieng='mim', ngoai='giap', ao2='#F3CC58', sung='#F0E2B8', duoi='#D9A62E', phu=['duoi', 'gac_giao']),
    F('Nguyên Sát', 'Thánh tổ Ma giới, mắt bích, lục mang trên trán', '#EFF0F6', '#20222E', '#2F4F8C', '#7FB4D8', '#1C2F58', dinh='cao', cai='luoc', tram='#5C6E9E', nhin='nu_sac', mong='#37B58C', mieng='son', moi='#7A2A50', ma=False, co_ao='dung', phu=['ban_luc']),
    F('Lục Cực', 'nữ ma giáp đen, mũ giáp trùm kín, mắt lam', '#33353F', '#24222B', '#34363F', '#6C86A8', '#1F2027', cai='mu_giap', tram='#4A4E5A', nhin='nu_sac', mong='#7CC4F0', ma=False, co_ao='dung', ngoai='giap', ao2='#4A4E5A', phu=['mat_giap']),
    F('Thải Lưu Anh', 'mỹ phụ Tinh tộc', '#F6F3FA', '#54406E', '#B58CC8', '#F2E3F6', '#76508E', dinh='tron', cai='tram_cao', tram='#E6D08A', mieng='son', moi='#B5485E', co_ao='ngang', phu=['tai_nhon', 'tinh_thach'], lot='sao', van='#F2E3F6'),
    F('Thiên Thu thánh nữ', 'Khí Linh tộc, bản thể gương đồng', '#FDE6CF', '#4A3524', '#F1C94E', '#FFF6DA', '#C2872A', co=.95, dinh='vong1', cai='dai', tram='#C2872A', mai='bang', co_ao='ngang', phu=['guong']),
    F('Liễu Thuý Nhi', 'áo choàng trắng, che mặt', '#FBE9E0', '#2C2A38', '#F6F8FA', '#A7D3E8', '#8DB9D2', kieu='trum', mat='ghep', nhin='nu', mong='#4E9CC4', co_ao='choang', ma=False, phu=['khan_che']),
    M('Mã Lương', 'Chân Tiên ốm yếu, hắc bào', '#F0F0EC', '#26262C', '#2B2C33', '#8C8F9A', '#4A4C56', vai=(.92, 1), mai='toi', sau='vai', nhin='sac', mong='#C9A02E', may='kiem', mieng='meo', phu=['quang'], quang='#F6E3A0'),
    M('Thiên Cơ Tử', 'Vạn Cổ tộc, thấp mập, túi sau lưng', '#EDC79C', HOARAM, '#D9A83C', '#FFF1C8', '#7A5524', co=.92, vai=(1.18, .98), dinh='nho', cai='tram', mai='nguoc', rau=True, rau_kieu='ba_chom', nhin='cuoi', may='xuoi', mieng='toe', gia=1, ma=True, phu=['tui_lung']),
    M('Bạch Thích', 'Linh tộc, cẩm y, linh ban tím', '#EFE3D8', '#6A6A74', '#D4DCE8', '#FFFFFF', '#8C9AB4', dinh='bui', cai='quan', tram='#AEB8C8', mai='nguoc', lot='vien', phu=['quang', 'ban_tim']),
    M('Chỉ Thủy', 'Linh tộc, ngân giáp, mặt đờ đẫn', '#EEF0F0', '#3C4A5A', '#8FA6B8', '#E6EEF4', '#54697C', sau='duoi', cai='dai_duoi', tram='#54697C', nhin='trang', mong='#BFD4E4', mieng='mim', co_ao='dung', ngoai='giap', ao2='#DDE4EC'),
    M('Niết Bàn', 'Thánh tổ, giáp trong ánh vàng bạc', '#F3E4D2', '#7A5A2A', '#C9A24A', '#F8EEC8', '#7E5E22', mai='toi', sau='dai', nhin='sac', mong='#D0A030', may='kiem', mieng='mim', co_ao='dung', ngoai='giap', ao2='#DCE6EC'),
    M('Bích Ảnh', 'lão già khô héo, mắt đục, áo lục', '#B9A98A', '#C9CBC4', '#4E7A4C', '#A9C49A', '#33502F', co=.94, mai='nguoc', dinh='nho', cai='tram', tram='#6E4A35', nhin='trang', mong='#D3D3C4', may='dai', mieng='mim', gia=2, rau=True, rau_kieu='chom'),
    M('Tiêu Minh', 'mặt nạ trắng khắc linh văn bạc', DA, '#23222A', '#5A2A34', '#C9B4A0', '#33181E', mai='chop', co_ao='dung', phu=['na_trang']),
    M('Xa Kỵ Cung', 'lão ma mày dài, búi tam giác', '#D8D2C0', '#B4B8B8', '#24504A', '#C9A24A', '#15332F', dinh='tam_giac', cai='dai', tram='#D9A92E', mai='nguoc', nhin='sac', mong='#C6CEDA', may='dai', mieng='meo', gia=1, co_ao='dung'),
    M('Huyết Nhiên', 'da vảy sừng, sát khí đỏ', '#5E4A48', '#2A1A1C', '#6E1E24', '#B0483C', '#3A1014', vai=(1.12, 1.06), sau='xu', mai='nguoc', nhin='trang', mong='#F0563C', may='ram', mieng='mim', vay='#3A2C2C', quang='#E08070', phu=['khoi', 'vay']),
    M('Hắc Lân', 'da vảy sừng, khí đen', '#4F5058', '#1C1C22', '#32343C', '#7C8494', '#1C1D22', vai=(1.12, 1.06), sau='khong', mai='ngan', nhin='trang', mong='#C9D2E2', may='ram', mieng='nanh', co_ao='ho', vay='#2A2B31', quang='#8A8894', phu=['khoi', 'vay']),
    F('Lam Dĩnh', 'nữ ma trán rộng, áo gai mộc', '#E2C8AE', '#4A4038', '#B7A07A', '#8A7450', '#6A573A', mai='nguoc_nu', dinh='nho', cai='dai', tram='#6A573A', nhin='nu', ma=False, mieng='mim', co_ao='tron'),
    M('Thiết Long', 'ma tướng giáp đen, bướu đỏ, cốt chuỳ đen', '#8C7A78', '#2A2428', '#3A3A42', '#A83A34', '#1F1F25', vai=(1.18, 1.1), sau='khong', mai='troc', nhin='ti', mong='#F0563C', may='ram', mieng='nanh', ngoai='giap', ao2='#4C4D58', phu=['chuy', 'buou']),
    F('Oa oa', 'khôi lỗi bạch y, mắt lam', '#F6F8FA', '#2E3040', '#FFFFFF', '#A9C8E4', '#5F8FBC', sau='duoi', cai='dai_duoi', tram='#5F8FBC', mai='bang', nhin='trang', mong='#3F8FE0', may='thang', mieng='mim', ma=False, co_ao='lech', tay='#DCEAF6'),
    M('Minh Tôn', 'lão giả tóc đỏ, vóc nhỏ', '#EFC9A4', '#B8402A', '#5E4A6E', '#E4C27A', '#3E304A', co=.93, dinh='bui', cai='tram', mai='nguoc', rau=True, rau_kieu='chom', nhin='ti', may='xuoi', gia=1, sau='xu', lot='soc', van='#8A6E9E'),
]),
4: ('Lão quái, ma đạo', [
    M('Càn lão ma', 'Âm La tông, lão giả hoa râm, khí bụi che mặt', '#A9A6A0', '#A9A8A4', '#6F6E70', '#B0AEAA', '#3E3D40', sau='dai', mai='nguoc', nhin='trang', mong='#C23A34', may='ram', mieng='nhech', quang='#A9A7A4', phu=['khoi', 'khi_che'], dinh='bui', cai='tram', tram='#4A494C'),
    M('Hợp Hoan lão ma', 'đại hán hắc bào', NGAM, '#2A2428', '#2C2A33', '#8E3A5A', '#8E3A5A', vai=(1.16, 1.1), sau='xu', mai='toi', rau=True, rau_kieu='chom', nhin='sac', may='ram', co_ao='dung', lot='vien'),
    M('Lục Đạo Cực Thánh', 'sáu hư ảnh yêu ma sau lưng', '#DCD3CC', '#2A2636', '#4A3E66', '#B9A4D8', '#2A2240', cai='quan', tram='#7E6CA6', dinh='bui', mai='chop', nhin='sac', mong='#A060D0', may='kiem', mieng='nhech', co_ao='dung', phu=['sau_quy']),
    M('Vương Thiên Cổ', 'môn chủ Quỷ Linh Môn, nho nhã', '#EFD9C2', '#2B2A33', '#2E2E36', '#6E9A72', '#48644C', dinh='bui', cai='quan', tram='#6E9A72', mai='chop', rau=True, rau_kieu='chom', nhin='sac', may='xech', mieng='mim', lot='khoac', ao2='#3E5A48'),
    M('Ô Sửu', 'thấp lùn, xấu xí, âm hiểm', '#C2B48E', '#3A3530', '#34486B', '#7C8CA8', '#22304A', co=.88, sau='vai', mai='toi', nhin='ti', mong='#8A2A2A', may='ram', mieng='nhech', phu=['mui_be', 'nep_mat']),
    M('Thanh Dịch cư sĩ', 'nho sinh già, thẻ tre', '#EACBA4', '#E4E4DE', '#E2C05A', '#FFF4CE', '#8A6A2C', vai=(.95, 1), cai='khan_nho', tram='#6E5A3A', mai='nguoc', rau=True, rau_kieu='ba_chom', nhin='ti', may='xuoi', mieng='mim', gia=1, phu=['the_tre']),
    M('Vạn Thiên Minh', 'môn chủ Vạn Pháp, tử bào đai ngọc', DA, '#2B2A33', '#7A4F9A', '#E3CFF0', '#A9D8B8', vai=(1.08, 1.04), dinh='bui', cai='quan', tram=v.GOLD, mai='nguoc', may='ram', mieng='mim', rau=None, rau_kieu='ria', co_ao='dung', lot='vien'),
    M('Ngụy Vô Nhai', 'lão giả thanh sam hoa râm, độc công, độc xà', '#F2CDB0', '#8E8E8C', '#4F8F7A', '#CFE8DA', '#2F5E4E', dinh='bui', cai='tram', tram='#6E4A35', mai='nguoc', rau=True, rau_kieu='dai', nhin='sac', may='xuoi', gia=1, quang='#7FD08A', phu=['khoi', 'ran'], lot='vien'),
    M('Cát Thiên Hào', 'Âm La tông, mặt phủ hắc khí', '#DDD0C2', '#24222B', '#2A2A32', '#7A3038', '#7A3038', mai='nguoc', sau='dai', nhin='sac', mong='#A83A34', may='kiem', mieng='meo', co_ao='lech', phu=['hac_khi'], tay='#4A2A32'),
    M('Hoa Thiên Kỳ', 'Độc Thánh Môn, khăn đỏ, xăm xanh', '#C9A27C', '#2E2A2C', '#3F6FA0', '#B8D67E', '#28486A', sau='vai', mai='nguoc', cai='khan_dau', tram='#B8382E', nhin='sac', may='ram', mieng='mim', co_ao='lech', phu=['xam_xanh']),
    M('Vân Lộ lão ma', 'Hợp Hoan tông, tuấn mỹ âm nhu', '#FBEBE2', '#3A2A3A', '#C77FA0', '#FBE6EE', '#8A4668', cai='tram', dinh='bui', tram='#E9C8D8', mai='toi', nhin='sac', mong='#A05A80', may='lieu', mieng='nhech', lot='khoac+hoa', ao2='#F6E2EA', van='#D77FA6'),
    M('Thất thúc', 'Diệp gia, đầu to kì dị', '#EBCBA2', '#8E8C8A', '#7C8C5E', '#DDE4C4', '#4E5A38', dau=1.16, co=.94, sau='khong', mai='nguoc', dinh='nho', cai='dai', tram='#4E5A38', nhin='ti', may='xuoi', mieng='mim', gia=2, rau=True, rau_kieu='ngan', tay='#A3B084'),
    M('Phong lão quái', 'mặt ngựa, búi tam giác, chân trần', '#DDB58C', '#9A9892', '#8C7A5E', '#D6C8A4', '#5A4C36', sau='khong', dinh='tam_giac', cai='dai', tram='#5A4C36', mai='nguoc', nhin='ti', may='xuoi', mieng='nhech', gia=2, giay='#DDB58C', phu=['mui_nhon', 'tay_tran']),
    M('Đông Môn Đồ', 'Lục bào, râu dài, âm trầm', '#D9C6A6', '#4A4A4E', '#3F7F4A', '#A9D49A', '#244C2C', mai='nguoc', dinh='nho', cai='quan', tram='#55705A', rau=True, rau_kieu='dai', nhin='sac', may='ram', co_ao='dung', lot='soc', van='#2C5E36'),
    M('Huyền Thanh Tử', 'Thái Nhất Môn, tiên phong đạo cốt', '#F6CDB4', '#EDEFF0', '#7FB2CC', '#FFFFFF', '#4E7E98', cai='mu_dao', tram='#4E7E98', mai='nguoc', rau=True, rau_kieu='ba_xich', nhin='thuong', may='xuoi', gia=1, lot='may', van='#FFFFFF'),
    M('Thiên Ngộ Tử', 'lão đạo tóc bạc, mặt hồng', '#F4BFA2', '#E3E5E6', '#EDE8DA', '#5E7FA0', '#5E7FA0', sau='khong', dinh='nho', cai='dai', tram='#5E7FA0', mai='nguoc', rau=True, rau_kieu='ba_chom', nhin='thuong', may='xuoi', gia=1, ma=True, lot='vien'),
    M('Diệu Hạc', 'đạo sĩ hạc sam, trẻ lại', '#F6DEC8', '#2A2A32', '#FCFCFA', '#33363E', '#33363E', sau='khong', dinh='nho', cai='mu_dao', tram='#33363E', mai='lech', phu=['dau_hac']),
    M('Lỗ Vệ Anh', 'từ mi thiện mục, bạch bào', '#F0CFB0', '#CFCFCB', '#F7F5EE', '#C9A96A', '#A8884A', mai='nguoc', dinh='bui', cai='tram', nhin='cuoi', may='dai', rau=True, rau_kieu='dai', gia=1),
    M('Lệnh Hồ lão tổ', 'mặt vàng vọt, mắt nhỏ, áo gấm vàng', '#D9BE72', BAC, '#C79A34', '#7A5420', '#7A5420', sau='vai', mai='nguoc', dinh='bui', cai='quan', tram='#8A6420', nhin='ti', may='xuoi', rau=True, rau_kieu='chom', gia=2, lot='sao', van='#F0D488'),
    M('Hàn Ly', 'lão lùn râu tuyết, ấn sen', '#F3D6C0', '#F2F5F7', '#4F88B8', '#DDEEF8', '#2F5A80', co=.86, mai='nguoc', dinh='nho', cai='dai', tram='#2F5A80', rau=True, rau_kieu='ba_xich', nhin='thuong', may='xuoi', gia=1, phu=['an_sen']),
]),
5: ('Tu sĩ Nhân giới, Linh giới', [
    M('Lý Hóa Nguyên', 'sư phụ Hàn Lập, dáng nho sinh', '#EBD0B4', '#2E2D36', '#5F7F8C', '#DCE6E6', '#34505C', dinh='bui', cai='khan_nho', tram='#4C6A82', mai='nguoc', may='kiem', mieng='meo', rau=True, rau_kieu='ria', lot='vien'),
    M('Lữ Lạc', 'Lạc Vân Tông, hiền hậu, lam bào', DA, '#35333A', '#4E7FB4', '#D3E4F4', '#30527A', dinh='bui', cai='tram', mai='nguoc', rau=True, rau_kieu='chom', may='xuoi', mieng='cuoi', tay='#7FA6D0'),
    M('Nam Lũng Hầu', 'cẩm bào, mũ cao bích ngọc, râu hung', '#E8C39A', '#8A4A24', '#5E3A7E', '#E9C86A', '#3C2452', vai=(1.12, 1.08), cai='mu_cao', tram='#4FA888', mai='nguoc', rau=True, rau_kieu='dai', nhin='sac', may='ram', co_ao='dung', lot='vien'),
    M('Lăng Khiếu Phong', 'Thiên Tinh Song Thánh (nam), mày kiếm', '#EFDCCB', '#201F28', '#F8F8F8', '#7E8CA8', '#46546E', dinh='bui', cai='quan', tram='#B9C4D4', mai='nguoc', may='kiem', nhin='sac', mieng='meo', co_ao='dung', lot='may', van='#9FB0CC'),
    F('Ôn Thanh', 'Thiên Tinh Song Thánh (nữ), cung trang thúy lục', '#FDEFE8', '#23222C', '#4FA98A', '#D6F0E2', '#2E7560', dinh='vong2', cai='mien', nhin='nu', mieng='son', moi='#B8404A', co_ao='ngang', ngoai='lua', ao2='#BFE6D4'),
    F('Lăng Ngọc Linh', 'Tinh Cung, áo trắng, nét trung tính', '#FCF1EA', '#262530', '#FFFFFF', '#B9C6E0', '#7E90B8', sau='dai', cai='quan', tram='#C3CFE4', mai='bay', nhin='nu_sac', may='xech', mieng='hong', ma=False, co_ao='cheo', dinh='bui', lot='khoac+may', ao2='#DCE6F6', van='#9FB2D8'),
    M('Long Hàm', 'Loan Minh Tông, tướng mạo kỳ vĩ', '#DDB184', '#2E2A2C', '#8E8E8C', '#E2DDD0', '#54524E', vai=(1.12, 1.1), sau='dai', dinh='bui', cai='mien', tram='#A8884A', mai='nguoc', may='kiem', rau=True, rau_kieu='ria', lot='khoac', ao2='#CFCBC0'),
    M('Chung Linh Đạo', 'chưởng môn Hoàng Phong cốc, ba chòm râu', DA, '#3A3840', '#E0B848', '#FFF6D8', '#7E5C24', cai='mu_dao', tram='#7E5C24', mai='nguoc', rau=True, rau_kieu='ba_chom', may='xuoi', lot='khoac', ao2='#FFF0C4'),
    M('Lôi Vạn Hạc', 'cực mập, mắt híp', '#F6D2B4', '#2E2C30', '#C9713C', '#FBE3C4', '#7A3E1E', vai=(1.22, 1), sau='khong', dinh='nho', cai='dai', tram='#7A3E1E', mai='nguoc', nhin='cuoi', mieng='toe', ma=True, phu=['mo_cam']),
    M('Tề Vân Tiêu', 'lùn thô, mặt nạ đầu hổ', NGAM, '#33302E', '#8A5A3A', '#E3C79A', '#4E3220', co=.92, vai=(1.12, 1), sau='vai', mai='toi', co_ao='lech', phu=['na_ho']),
    M('Tống Mông', 'cuồng chiến đấu, vạm vỡ', NGAM, '#2A262A', '#A8483A', '#E8C9A0', '#4A2A24', vai=(1.12, 1.06), tran=True, sau='duoi', cai='dai_duoi', tram='#A8483A', may='ram', mieng='nhech', co_ao='ho', phu=['khan_dai']),
    M('Tôn Nhị Cẩu', 'mắt lé mày lệch, áo vá', '#D9AE82', '#3A322C', '#8E8468', '#B9AE8C', '#5A4E38', co=.94, vai=(.94, 1), sau='vai', mai='xu', mat='le', co_ao='tron', phu=['mieng_va']),
    M('Trương Khuê', 'mặt sẹo, tay thô', '#C78F64', '#2A2628', '#5E4A3A', '#B58A5A', '#33281E', vai=(1.14, 1.06), tran=True, sau='vai', mai='ngan', may='ram', nhin='sac', mieng='meo', co_ao='ho', phu=['seo']),
    M('Lũng gia lão tổ', 'huyết mạch Chân Long, sừng vàng', '#EBCF8C', '#3A342C', '#B8862E', '#F6E2A8', '#6A4A18', dinh='nho', cai='dai', tram='#6A4A18', mai='nguoc', nhin='sac', may='kiem', mieng='mim', co_ao='dung', rau=True, rau_kieu='ria', sung='#F0C341', phu=['canh_giac'], lot='vien'),
    M('Lũng Đông', 'anh tuấn, tử bào, nốt ruồi đỏ', '#F8DEC8', '#26242E', '#7C5AA8', '#E9DDF6', '#4E3674', sau='dai', dinh='bui', cai='quan', tram='#E0B84A', mai='lech', nhin='sac', may='kiem', mieng='nhech', phu=['not_ruoi'], lot='may', van='#C9B2E6'),
    M('Thiên Nguyên Thánh Hoàng', 'nho bào trắng, quang bạc', '#F6E0CC', '#2C2B34', '#FFFFFF', '#C9D3E2', '#94A3BC', dinh='bui', cai='quan', tram='#D3DBE6', mai='lech', nhin='thuong', may='thang', phu=['quang', 'tai_dai'], quang='#DCE8F8'),
    M('Phách Hoàng', 'râu quai nón, hắc khí', NGAM, '#262329', '#4A3A34', '#C99A4B', '#2A1F1C', vai=(1.2, 1.18), sau='xu', mai='nguoc', cai='quan', tram=v.GOLD, rau=True, rau_kieu='quai', may='ram', nhin='sac', co_ao='dung', phu=['khoi'], quang='#8E8A92'),
    M('Thanh Long thượng nhân', 'nho bào vàng, sách ngọc, bút lông', '#EFD2B2', '#2F2E36', '#E8C766', '#FFF7DC', '#6E8E7A', dinh='bui', cai='khan_nho', tram='#6E8E7A', mai='nguoc', may='kiem', mieng='mim', rau=True, rau_kieu='chom', phu=['but', 'sach']),
    M('Kim Việt thiền sư', 'lão tăng mày trắng dài, cà sa vàng', '#EBC498', '#F2F1EC', '#E9C25A', '#B8702A', '#B8702A', sau='khong', mai='troc', may='dai', nhin='cuoi', mieng='cuoi', gia=2, co_ao='tron', ngoai='ca_sa', ao2='#C9742E', phu=['cham_gioi']),
    F('Hồng Phất', 'áo hồng, mặt lạnh', '#FBE6DC', '#2A2530', '#E58FA6', '#FCE6EC', '#A84A66', dinh='tron', cai='tram_cao', tram='#C9506E', mai='bay', nhin='nu_sac', may='xech', mieng='mim', ma=False, co_ao='cheo', lot='khoac', ao2='#C9506E'),
]),
6: ('Nữ tu', [
    F('Ngân Quang tiên tử', 'mặt nạ bạc, ngân bào', '#FBE9E0', '#23222C', '#DDE2EA', '#A9B4C6', '#8792A8', dinh='cao', cai='tram_cao', tram='#C3CCDA', co_ao='dung', phu=['na_bac'], lot='may', van='#8792A8'),
    F('Hứa tiên tử', 'hậu duệ Băng Phách, mắt sáng, áo lam', '#FDF4F0', '#2A2A38', '#6FA3D6', '#E3F0FB', '#3F6E9E', nhin='nu_to', mong='#6FB4E8', mai='bay', dinh='nho', cai='dai', tram='#CFE6F8', ma=False, co_ao='ngang', lot='sao', van='#FFFFFF'),
    F('Huyết Phách', 'huyết thân, mắt đỏ, phù văn đỏ', '#FBEFEA', '#3A1C26', '#A02434', '#F0B4B0', '#5E1220', nhin='nu_sac', mong='#E8303A', mieng='son', moi='#B01E2C', ma=False, dinh='cao', cai='tram_cao', tram='#E06A6A', co_ao='ngang', phu=['phu_do'], lot='vien'),
    F('Bạch Dao Di', 'Bắc Minh đảo, cung trang ngân quang', '#FCEFEA', '#2B2C3A', '#F1F6FB', '#A8CBE6', '#78A6CC', dinh='vong1', cai='dai', tram='#A8CBE6', co_ao='ngang', ngoai='lua', ao2='#D6E8F6', lot='tuyet', van='#8DBBDD'),
    F('Diệp Dĩnh', 'lanh lợi, hay cười, bạch bào', '#FDEADF', '#3A2C2A', '#FFFFFF', '#F2B66A', '#E08A4A', co=.94, sau='vai', mai='bang', nhin='nu_to', mieng='toe', cai='no', tram='#E08A4A', co_ao='cheo', dinh='thap', tay='#F6B77A'),
    F('Liễu Ngọc', 'Ngự Linh Tông, mày liễu mắt phượng', TRANG, '#25242C', '#FBFBF8', '#8CBF8A', '#5A9462', dinh='lech', cai='hoa', tram='#A9D89A', nhin='nu_sac', may='lieu', mieng='son', moi='#C6453F', co_ao='v', lot='la', van='#8CBF8A', mai='bay'),
    F('Tống sư điệt', 'Bạch Phượng Phong, cung trang xanh', '#FDE7DA', '#33283A', '#69B0A8', '#E3F5F0', '#3C7C78', sau='vai', dinh='hai_bui', cai='no2', tram='#E3F5F0', co_ao='ngang', tay='#CDEBE5'),
    F('Điền Cầm Nhi', 'đồ đệ Hàn Lập, trong trẻo', '#FBE3CC', '#3A3028', '#A9CF8E', '#F8F6DC', '#5F9152', co=.94, dinh='lech', cai='khong', nhin='nu_to', mai='bay', co_ao='cheo', lot='vay+la', ao2='#F6F3DC', van='#7DB868'),
    F('Đổng Huyên Nhi', 'Hợp Hoan tông, quyến rũ', '#FDE4DA', '#4A2634', '#FCF4F6', '#E87FA0', '#D2557E', sau='song', mai='bay', cai='hoa', tram='#F08CAE', nhin='nu', mieng='son', moi='#D2334E', co_ao='v', lot='vay+hoa', ao2='#F9D3DE', van='#E87FA0'),
    F('Yến Như Yên', 'Yến gia, thiếu phụ tuyệt sắc', '#FDEBE2', '#2C2026', '#8A3F63', '#F6DDE6', '#C9A24A', dinh='buom', cai='luoc', tram=v.GOLD, mieng='son', moi='#C8202E', co_ao='ngang', ngoai=None, ao2='#F7EDE6', lot='vay', mai='giua'),
    F('Hạm Vân Chi', 'Linh Thú Sơn, dịu dàng, hoàng sam', '#FCF0E8', '#3A2E2A', '#F5E08C', '#FFFBE6', '#B39A3E', sau='vai', dinh='thap', nhin='nu_to', mieng='hong', co_ao='v', tay='#FFF8D8', lot='la', van='#B9A045'),
    F('Nhạc thượng sư', 'pháp sĩ Mộ Lan, tay chân trần, áo ngắn xanh', '#EBC3A0', '#33241E', '#3E8E9E', '#F0D48A', '#8A5A34', tran=True, sau='bim', mai='giua', nhin='nu_sac', mieng='mim', ma=False, co_ao='lech', tram='#F0D48A', giay='#EBC3A0', phu=['day_tran', 'tay_tran']),
    F('Mai Ngưng', 'hay thẹn, áo vàng', '#FEEFE6', '#2E2830', '#F7D873', '#FFFFFF', '#E59AA6', co=.95, dinh='vong2', cai='no', tram='#E59AA6', mai='bang', nhin='nu_to', co_ao='v', lot='vay', ao2='#FFF7E0'),
    F('Mặc Thải Hoàn', 'con gái Mặc đại phu, tinh nghịch', '#FDE6D6', '#2F2624', '#F29A6A', '#FFF1DE', '#C25B3A', co=.92, dinh='hai_bui', cai='no2', tram='#D2402E', mai='bang', nhin='nu_to', mieng='toe', co_ao='lech', tay='#FFF1DE'),
    F('Trần Xảo Thiến', 'Hoàng Phong cốc, kiêu lạnh, áo trắng', '#FCEDE4', '#24222C', '#FCFCFC', '#D6B86A', '#B8963E', dinh='khong', cai='mien', tram='#E3C878', nhin='nu_sac', may='xech', mieng='hong', ma=False, co_ao='dung', sau='duoi_thap', lot='vien'),
    F('Văn Tư Nguyệt', 'Diệu Âm Môn, thiếu phụ dịu dàng', '#FDF1EC', '#2B2532', '#F3EDF8', '#B79AD6', '#8E70B4', kieu='ghep', toc_vat=None, mat='ghep', co_ao='v', phu=[], sau='duoi_thap', dinh='tron', cai='tram_cao', tram='#B79AD6', may='lieu', lot='vay', ao2='#E9E0F4'),
    F('Hiểu Phong tiên tử', 'Cốc gia, cung trang lam trắng', '#FDF0E8', '#26262F', '#EDF4FB', '#5B8FCB', '#3F6FAE', dinh='tron', cai='luoc', tram='#8FB6E2', may='lieu', co_ao='ngang', lot='vay', ao2='#5B8FCB'),
    F('Lâm Loan tiên tử', 'Ỷ Thiên thành, lẵng hoa tím', '#FCE8DC', '#2E2A34', '#5EAE8E', '#E8DCF6', '#6E4F9A', dinh='lech', cai='khong', mai='giua', co_ao='v', phu=['lang_hoa'], tay='#A8DCC4'),
    F('Mặc Ngọc Châu', 'trưởng nữ Mặc phủ, thích võ', '#FDF0E8', '#1F1E26', '#C23A48', '#FBE3DC', '#5A1A24', sau='duoi', cai='dai_duoi', tram='#C23A48', mai='giua', nhin='nu', mong=None, may='xech', mieng='son', moi='#C8202E', co_ao='lech', ma=False, lot='vay', ao2='#5A1A24', tay='#D9606C'),
    F('Phượng Băng', 'Loan Minh Tông, mỹ phụ hồng y', '#FCE6DC', '#33222A', '#E8708A', '#FFE9EC', '#9E3450', dinh='vong1', cai='luoc', tram=v.GOLD, mieng='son', moi='#B82038', co_ao='ngang', ngoai='lua', ao2='#F9C9D2', lot='hoa', van='#FFE3E8'),
])}

# vài nét chỉ dùng ở đây
from ve_nhan_vat import p, el, both, net, LINE, GOLD
import bo_phan as b
v.MAI['nguoc_nu'] = b._nu('C76,60 84,10 76,-24 C54,-66 24,-76 0,-76 C-24,-76 -54,-66 -76,-24 C-84,10 -76,60')
v.TRUOC['mieng_va'] = lambda c: '<g transform="rotate(8 -46 -40)">' + p('M-62,-54 L-34,-54 L-34,-28 L-62,-28Z', '#B08A5A') + '</g>' + net('M-66,-48 L-58,-48 M-38,-36 L-30,-36', LINE, 3)
v.TRUOC['dau_hac'] = lambda c: '<g transform="translate(40,-32) scale(1.05)">' + net('M-16,16 Q-20,-10 -2,-16 Q8,-20 6,-30', '#33363E', 5) + p('M-16,16 Q14,20 26,0 Q4,0 -8,-8Z', '#33363E', '') + el(6, -32, 5, 5, '#D4202A', '') + '</g>'
v.DAU['nut_da'] = lambda c: net('M-60,-20 L-50,-4 L-58,8 M58,40 L48,54 L54,66', '#7E6638', 4)
v.DAU['cham_gioi'] = lambda c: ''.join(el(x, y, 5, 5, '#A8743F', '') for x in (-20, 0, 20) for y in (-78, -60))
v.DAU['day_tran'] = lambda c: v.vong_vang(c)
def _le(c): return (el(-35, 20, 11, 12, '#fff') + el(-29, 23, 5, 6, LINE, '') + el(35, 20, 9, 10, '#fff') + el(28, 17, 5, 6, LINE, '') + net('M-52,-2 L-20,-12') + net('M20,-2 L50,6') + net('M-14,56 Q4,64 20,48') + p('M2,59 L10,58 L8,67Z', '#fff'))
v.MAT['le'] = _le

if __name__ == '__main__':
    d = pathlib.Path(__file__).parent
    tat = list(v.NV)
    for k, (ten, ds) in BANG.items():
        assert len(ds) == 20, (k, len(ds))
        for c in ds:
            la = [x for x in c.phu if not any(x in b_ for b_ in (v.SAU, v.TRUOC, v.NEN_DAU, v.DAU))]
            assert not la, (c.ten, la)
        d.joinpath(f'bang-{k}.svg').write_text(v.bang(ds), encoding='utf8'); tat += ds
    assert len({c.ten for c in tat}) == len(tat)
    d.joinpath('tat-ca.svg').write_text(v.bang(tat, 12), encoding='utf8')
    print(len(tat), 'người')
