"""Lượt lớn: 199 nhân vật trên khung A, chia 11 bảng -> bang-2.svg ... bang-12.svg, và tat-ca.svg (cả 235 người).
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
    M('Vương Thiên Cổ', 'Quỷ Linh Môn, nho nhã', '#EFD9C2', '#2B2A33', '#2E2E36', '#6E9A72', '#48644C', dinh='bui', cai='quan', tram='#6E9A72', mai='chop', rau=True, rau_kieu='chom', nhin='sac', may='xech', mieng='mim', lot='khoac', ao2='#3E5A48'),
    M('Ô Sửu', 'thấp lùn, xấu xí, hung ác, hàm xương che cằm', '#B5A67E', '#2E2926', '#34486B', '#7C8CA8', '#22304A', co=.88, sau='xu', mai='xu', nhin='sac', mong='#B8342E', may='ram', mieng='mim', co_ao='ho', phu=['ham_xuong', 'nep_mat', 'mui_be']),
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
    M('Diệu Hạc', 'Diệu Hạc chân nhân, trung niên đạo sĩ, áo trắng thêu hạc', '#EBCBA8', '#4A4850', '#FCFCFA', '#33363E', '#33363E', sau='khong', dinh='nho', cai='mu_dao', tram='#33363E', mai='nguoc', nhin='ti', may='xuoi', mieng='mim', gia=1, rau=True, rau_kieu='ba_chom', phu=['dau_hac']),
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
]),
7: ('Nhân giới: tu sĩ, phàm nhân, yêu quỷ', [
    M('Chung Ngô', 'hán tử xấu xí, mặt lốm đốm, đeo đầy túi', '#D8B384', '#3A3430', '#77805A', '#C6C8A0', '#4A4A32', sau='vai', mai='xu', nhin='ti', may='ram', mieng='meo', co_ao='lech', phu=['dom_den', 'bao_tui', 'mui_be']),
    F('Bạch Mộng Hinh', 'Bắc Minh đảo, giống Bạch Dao Di, mặt lạnh như băng', '#FDF4F1', '#23263A', '#FBFCFE', '#C4D3E4', '#A3B7CE', dinh='vong1', cai='dai', tram='#8FB2D4', mai='bay', sau='duoi_thap', nhin='nu_sac', mong='#7FA6CB', may='xech', mieng='mim', ma=False, co_ao='dung', lot='khoac+tuyet', ao2='#C9DDEF', van='#8DAECB'),
    M('Ngô Cửu Chỉ', 'thanh niên áo vàng, cười hì hì, giỏi móc túi', DA, '#33292A', '#E9BE3E', '#FFF3C4', '#7A4E24', sau='duoi', cai='dai_duoi', tram='#7A4E24', mai='toi', nhin='thuong', may='xech', mieng='toe', co_ao='lech', co=.95, quang='#F8E08A', phu=['quang']),
    F('Nghiêm thị', 'chính thất Mặc phủ, mỹ phụ đoan trang', '#FBE6D8', '#2D262C', '#4F6379', '#E6DCC8', '#2F3E50', dinh='cao', cai='mien', nhin='nu', may='lieu', mieng='son', moi='#A8433E', ma=False, co_ao='cheo', lot='khoac', ao2='#E6DCC8'),
    F('Mặc Phượng Vũ', 'nghĩa nữ Mặc đại phu, áo vàng, giỏi y thuật', '#FDEBDD', '#322A28', '#F6DE8E', '#FFFFFF', '#7FA36A', co=.95, sau='bim', mai='bay', dinh='nho', cai='dai', tram='#7FA36A', nhin='nu_to', may='lieu', mieng='hong', co_ao='cheo', lot='vay', ao2='#FFF9E6'),
    F('Trương Tụ Nhi', 'Thất Huyền môn, người Lệ Phi Vũ thương', '#FBEEE6', '#2B2628', '#FFFFFF', '#E3C9C9', '#C49A9A', co=.94, sau='bim', dinh='khong', mai='bang', nhin='nu_to', may='lieu', mieng='hong', ma=False, co_ao='tron', tay='#F8EEEE'),
    M('Chu Nho', 'Kim Quang thượng nhân, lùn, đeo đầy vàng', '#E6BE92', '#3A322E', '#C23B32', '#F0C341', '#F0C341', co=.86, vai=(.96, .96), dinh='nho', cai='dai', tram='#F0C341', sau='khong', mai='nguoc', nhin='ti', may='xech', mieng='toe', gia=1, co_ao='tron', lot='vien', phu=['rang_vang', 'day_vang', 'chuong_vang']),
    M('Tùng Văn', 'đạo sĩ mặt trắng, phất trần, đạo bào xanh', '#FAEBDD', '#2C2B33', '#6FA0A8', '#F2F6F2', '#3E646C', sau='khong', dinh='nho', cai='mu_dao', tram='#3E646C', mai='nguoc', may='thang', mieng='cuoi', phu=['phat_tran']),
    F('Chung Vệ Nương', 'thất sư tỷ, mặt tròn, má lúm đồng tiền', '#FEEFE6', '#3A2A2C', '#F0A58C', '#FFF4EA', '#B8604A', dinh='hai_bui', cai='no2', tram='#FFF4EA', mai='giua', nhin='nu_to', mieng='toe', co_ao='v', phu=['lum'], lot='vien', sau='vai'),
    F('Trác Như Đình', 'hữu sứ Diệu Âm Môn, áo lục, cao ngạo', TRANG, '#241F28', '#3F9A5E', '#E4F2C8', '#C9A24A', dinh='buom', cai='luoc', nhin='nu_sac', may='xech', mieng='son', moi='#B8323E', ma=False, co_ao='ngang', lot='vay', ao2='#2B6E48', sau='duoi_thap', mai='bay'),
    F('Thi Tiêu', 'thiếu phụ thi yêu cụt một tay, áo đen, trâm gỗ', '#DDE5DC', '#22262A', '#35343E', '#7A8A80', '#59665E', dinh='lech', cai='tram_cao', tram='#8A5A36', mai='giua', nhin='nu_sac', mong='#5FAE7A', may='lieu', mieng='son', moi='#8E3A48', ma=False, phu=['tay_cut'], sau='song'),
    M('Hô lão ma', 'Thiên Ma tông, mộc quan, xanh xao ốm yếu', '#CCD3B8', '#B9B8B2', '#4B3A52', '#A78BB0', '#2D2234', dinh='bui', cai='khan_nho', tram='#7A5232', sau='vai', mai='nguoc', rau=True, rau_kieu='chom', nhin='sac', mong='#B8342E', may='xuoi', mieng='nhech', gia=2, co_ao='dung'),
    M('Huyễn vương', 'thi vương cổ mộ, cao quan, mặt không huyết sắc', '#DCDDE0', '#4B2F5E', '#3A3148', '#C9A24A', '#8A6A2C', cai='mu_cao', tram='#2E2838', mai='nguoc', nhin='trang', mong='#8FD08A', may='kiem', mieng='nanh', co_ao='dung', lot='vien', phu=['vuot']),
    M('Anh Lộ', 'lão giả Đột Ngột, mũ cáo lửa, đai ba màu', '#D9A878', '#8E8A86', '#A8814E', '#F2E2C2', '#5E4028', vai=(1.06, 1.02), sau='bim', cai='mu_long', tram='#D9583A', mai='nguoc', rau=True, rau_kieu='ngan', nhin='thuong', may='xuoi', mieng='cuoi', gia=1, co_ao='lech', phu=['day_tam']),
    M('Phong tiên sư', 'Phong Nhạc (Đột Ngột), lam bào, nón lá xanh', '#F6EDE6', '#2F2E38', '#4C7FC0', '#CFE0F4', '#2E4F80', sau='vai', cai='non_xanh', tram='#6FA86A', mai='lech', nhin='sac', may='thang', mieng='meo', co_ao='choang'),
    M('Phùng Chẩm', 'lão giả mắt ưng, tử bào', '#D9B48C', '#8A878C', '#6A4488', '#CDB4DE', '#412A56', dinh='bui', cai='quan', tram='#A98BC0', sau='vai', mai='chop', rau=True, rau_kieu='ria', nhin='doc', mong='#F0C850', may='kiem', mieng='meo', gia=1, phu=['mui_nhon']),
    M('Mộc Linh Anh', 'đệ nhị Nguyên Anh, khô lâu hắc bào, tay vàng bạc', '#E6E2D2', '#24222B', '#2C2E35', '#55705E', '#3A4A40', vai=(1.08, 1.06), kieu='trum', mat='kho_lau', mong='#6FE07A', co_ao='choang', phu=['tay_kim', 'khoi'], quang='#6E7A74'),
    M('Độc Giao', 'yêu tu đầu giao, vảy đỏ, mắt lục', '#CE6350', '#7A2A26', '#5A3034', '#D98A5A', '#33191C', vai=(1.12, 1.08), sau='khong', mai='troc', nhin='doc', mong='#7FE070', may='ram', may_mau='#7A2A26', mieng='nanh', co_ao='ho', vay='#8E2F28', duoi='#C0503F', sung='#E8C9A0', phu=['giac_ngan', 'vay', 'vay_tran', 'duoi']),
    M('Đề Hồn', 'Đề Hồn thú hoá hình giống Hàn Lập, hắc bào', '#D9A066', '#26242B', '#34343D', '#6E6E7C', '#1F1F26', kieu='bui', mat=None, phu=['tai_khi', 'duoi_khi']),
    M('Kim Linh', 'thương viên lông vàng, râu tóc bạc, song kiếm', '#F0C98E', '#F2F1EA', '#E3AE38', '#FFF0C0', '#9A6A20', co=.86, vai=(1.08, 1), sau='vai', mai='xu', rau=True, rau_kieu='quai', nhin='thuong', mong='#C98A1E', may='xuoi', mieng='cuoi', co_ao='tron', phu=['song_kiem', 'tai_khi']),
]),
8: ('Linh giới: nhân tộc, dị tộc', [
    M('Hỏa Lão', 'Linh tộc, tay trần khô như dây leo, móng dài hồng quang', '#D9A07A', '#A6A29C', '#B5452E', '#F2B870', '#5E241C', tran=True, sau='xu', mai='nguoc', nhin='sac', mong='#E8622E', may='dai', mieng='mim', gia=1, co_ao='ho', phu=['mong_do', 'tay_kho']),
    M('Hoàng Lương Linh Quân', 'hoàng bào rộng, mặt tái nhợt, vuốt râu', '#F0EBE0', '#2E2C34', '#D6B24C', '#FFF6D2', '#8A7030', vai=(1.14, 1), dinh='bui', cai='tram', tram='#8A7030', mai='nguoc', rau=True, rau_kieu='dai', nhin='ti', may='thang', mieng='mim', lot='soc', van='#B8942F'),
    M('Triệu Vô Quy', 'tu sĩ Kim Giáp, mặt trắng không râu, vận nho sinh', '#FBEDE2', '#2B2A33', '#8FB0A0', '#FBFBF4', '#4E6E62', dinh='bui', cai='khan_nho', tram='#35524A', mai='nguoc', nhin='sac', may='kiem', mieng='mim', lot='khoac', ao2='#F2F4EA', sau='vai'),
    M('Phong Khiếu', 'Thiên Bằng tộc, áo trắng đai bạc, cánh bạc', '#F8E4D4', '#4A4E5E', '#FFFFFF', '#C6CEDA', '#A9B4C4', sau='duoi', cai='dai_duoi', tram='#A9B4C4', mai='lech', nhin='sac', may='kiem', mieng='cuoi', canh=('#DCE3EC', '#8E9BB0'), canh_kieu='xoe', phu=['canh']),
    F('Ngao Thanh', 'Thất Việt tộc, đen gầy, cổ xăm đen, răng trắng', '#7E5A45', '#1E1B20', '#5C7A3E', '#C9B46A', '#3A4E28', co=.88, sau='khong', mai='bang', dinh='ba_chom', nhin='nu_to', mieng='toe_trang', ma=False, co_ao='v', phu=['xam_co']),
    F('Thanh Tiểu', 'cung trang xanh, cao quý', '#FDF0EA', '#26242F', '#4E9FC0', '#E6F5FA', '#2F6E8C', dinh='lech', cai='mien', tram='#E3EEF4', mai='bay', sau='duoi_thap', nhin='nu', may='lieu', mieng='son', moi='#C6453F', co_ao='ngang', ao2='#E6F5FA', lot='vay'),
    M('Giáp Thiên Mộc', 'Vạn Cổ tộc, tóc xám bù xù, khôi lỗi sư', '#DDB48A', '#B0ACA6', '#6E6455', '#C8B690', '#40382C', sau='xu', mai='xu', nhin='ti', may='ram', mieng='mim', gia=2, co_ao='lech', rau=True, rau_kieu='ngan'),
    M('Việt Tông', 'dị tộc tráng kiện, áo đen, mặt đầy sẹo', '#C69A8C', '#2C2630', '#33323B', '#7E5C94', '#4E3A5E', vai=(1.16, 1.08), sau='khong', mai='ngan', nhin='sac', may='ram', mieng='mim', co_ao='lech', phu=['seo_nhieu', 'van_tim']),
    M('Chi tiên', 'chi thảo thành linh, da xanh, tay chân tím', '#9CCB97', '#3F7F55', '#6FB083', '#E4F3D2', '#7A5CA0', sau='dai', mai='lech', nhin='trang', mong='#D9F2D8', may='thang', mieng='mim', giay='#A286C8', co_ao='tron', phu=['la_sam', 'tay_tim'], lot='la', van='#3F7F55'),
    M('Lôi Vân Tử', 'Minh tộc, tóc đỏ râu quai nón, cánh đỏ phát điện', '#E0AE86', '#B23A26', '#D3D9E0', '#8E99A8', '#6E7A8C', vai=(1.12, 1.08), sau='vai', mai='nguoc', rau=True, rau_kieu='quai', nhin='sac', may='ram', mieng='mim', canh=('#E8614A', '#9E2A20'), canh_kieu='cao', phu=['canh', 'tia_dien', 'mui_nhon']),
    F('Báo Lân thú', 'nữ đồng mũm mĩm, sừng xanh biếc, đốm báo', '#FDE6D2', '#D9A23A', '#F3C95A', '#FFF6DC', '#B8782A', co=.86, vai=(1.06, .96), sau='khong', dinh='hai_bui', mai='bang', nhin='nu_to', mong='#C98A1E', mieng='toe', co_ao='tron', sung='#4FC0A8', phu=['giac_ngan', 'dom_bao']),
    F('Diệp gia lão tổ', 'dáng thiếu nữ, võ y ngũ sắc, giống Diệp Dĩnh', '#FDEADF', '#3A2C2A', '#4F8FCB', '#FFF3D8', '#D2503E', sau='duoi', cai='dai_duoi', tram='#D2503E', mai='bang', nhin='nu_to', may='xech', mieng='cuoi', co_ao='lech', lot='ngu_sac', tay='#F0C64E'),
    M('Kim Diễm Hậu', 'kim quan kim bào, mặt như bạch ngọc, râu đen', '#FBF1E8', '#25242C', '#E8B93A', '#FFF4CC', '#A8482E', cai='mu_dao', tram='#F0C341', mai='nguoc', rau=True, rau_kieu='dai', nhin='thuong', may='kiem', mieng='mim', co_ao='dung', lot='may', van='#FFF0B8'),
    M('Thiên Thiền', 'tăng nhân béo trắng, tai to, cà sa tím', '#FCE8DA', '#8E7A6E', '#C7A6DC', '#8E5FB0', '#6A4490', vai=(1.22, 1), sau='khong', mai='troc', nhin='ti', may='xuoi', mieng='cuoi', ma=True, co_ao='tron', ngoai='ca_sa', ao2='#7A4C9E', phu=['cham_gioi', 'tai_to', 'mo_cam']),
    F('Lão Ảnh', 'mặt nạ sói đồng xanh, hắc bào, găng đen', '#2E2D35', '#24222C', '#393A45', '#5E8E86', '#1E1E25', dinh='khong', sau='duoi_thap', mai='giua', ma=False, co_ao='dung', phu=['na_soi']),
    M('Hoàng Nguyên Tử', 'Trường Nguyên tộc, gầy như củi, áo vàng', '#D2B07A', '#5E5648', '#CFA63C', '#F4E6B0', '#6A5222', vai=(.86, 1.04), sau='khong', dinh='tam_giac', cai='dai', tram='#6A5222', mai='nguoc', nhin='ti', may='xech', mieng='nhech', rau=True, rau_kieu='ria', phu=['ma_hop']),
    F('Điền Phi Nhi', 'Chân Long tộc, da trắng, sừng ngắn xanh biếc', '#FEF4EF', '#1F1E28', '#8CCB9E', '#F4FBF0', '#3F9A78', sau='dai', mai='bay', nhin='nu', mong='#3FA88A', may='lieu', mieng='son', moi='#D2505A', co_ao='v', sung='#3FC7A6', phu=['giac_ngan'], lot='may', van='#F4FBF0'),
    M('Vô Cấu lão tổ', 'nửa người nửa thi, da ngăm, thật thà đờ đẫn', '#94705A', '#2C2826', '#7E8A92', '#D2D4CC', '#474F56', vai=(1.16, 1.08), sau='khong', dinh='nho', cai='dai', tram='#474F56', mai='nguoc', nhin='trang', mong='#C9CCC4', may='thang', mieng='mim', co_ao='tron'),
    F('Hoa Tây tiên tử', 'đạo lữ Vô Cấu, kiều mị như hoa', '#FEEBE2', '#4A2430', '#F2789A', '#FFF0E4', '#C23A62', sau='song', dinh='tron', cai='hoa', tram='#FFD0DC', mai='bay', nhin='nu_sac', mong='#B0486A', may='lieu', mieng='son', moi='#D21E3E', co_ao='v', lot='vay', ao2='#FBD2C4'),
    M('Kim Đồng', 'Phệ Kim Trùng Vương, tiểu nhân tử kim', '#D9AE5E', '#5C3A78', '#7A4C9A', '#F0C858', '#F0C858', co=.86, sau='khong', mai='ngan', nhin='nu_to', mong='#9A5CD0', may='kiem', mieng='mim', co_ao='tron', phu=['aura_vang_tim', 'rau_trung', 'canh_giap'], lot='vien'),
]),
9: ('Ma giới, giới ngoại', [
    M('Phi Nha', 'thiếu niên ma tộc gầy yếu, áo trắng, lạnh như băng', '#EEF1F6', '#5A5F78', '#F6F8FC', '#8A90AC', '#5A5F78', co=.93, vai=(.9, 1), sau='vai', mai='toi', nhin='sac', mong='#7A8FD0', may='kiem', mieng='meo', co_ao='dung'),
    F('Cửu Dạ', 'ma thú hoá hình, tai nhọn, đuôi lông bạc', '#FDE6E0', '#5E6076', '#6E5A86', '#D9D2EA', '#3E3352', sau='song', dinh='khong', mai='bay', nhin='nu_sac', mong='#C09AE8', may='lieu', mieng='son', moi='#C23A5A', co_ao='v', phu=['tai_nhon', 'duoi_long'], duoi='#CDD3E0'),
    M('Lực tôn giả', 'lão giả ma tộc một sừng, giáp trắng', '#C9A79A', '#C4C2C0', '#D6D5D8', '#5E5866', '#4A4552', vai=(1.12, 1.04), sau='vai', mai='nguoc', rau=True, rau_kieu='chom', nhin='sac', mong='#C23A34', may='ram', mieng='meo', gia=1, ngoai='giap', ao2='#F1F1EE', sung='#E9E2D0', phu=['sung_mot'], co_ao='dung'),
    M('Thiên Khấp', 'đại hán ma tộc giáp xanh, uy nghiêm', '#D8B79E', '#23252E', '#3F6E66', '#A9C9BC', '#23403C', vai=(1.18, 1.1), dinh='bui', cai='quan', tram='#5F8E84', mai='nguoc', nhin='sac', mong='#6FC0A8', may='kiem', mieng='mim', co_ao='dung', ngoai='giap', ao2='#5FA092'),
    F('Hạc Nhan', 'bà lão ma tộc xấu xí, hồng bào, quải trượng', '#CDAE90', '#BDB9B6', '#A34A5E', '#E0B8B4', '#5A2432', co=.93, dinh='nho', cai='tram', tram='#5A2432', mai='nguoc_nu', nhin='ti', mong='#A83A34', may='ram', mieng='meo', gia=2, ma=False, co_ao='cheo', phu=['quai_truong', 'mui_nhon'], sau='khong'),
    M('Đồng Nha', 'Đại Thừa Thiên Nha giới, mặt vàng vọt, âm trầm', '#DCC06A', '#7E7C78', '#3E3A34', '#8E7A4A', '#26231F', dinh='nho', cai='mu_dao', tram='#4E463A', sau='vai', mai='chop', rau=True, rau_kieu='ba_chom', nhin='sac', may='xuoi', mieng='meo', gia=2, co_ao='dung'),
    M('Phong Tà', 'ma tướng hắc giáp, râu quai nón, tươi cười', '#C89A78', '#2A2024', '#2F3038', '#8E4A3A', '#4A221E', vai=(1.18, 1.08), sau='xu', mai='nguoc', rau=True, rau_kieu='quai', nhin='ti', mong='#E0703A', may='kiem', mieng='cuoi', co_ao='dung', ngoai='giap', ao2='#4A4B56'),
    F('Tà Liên', 'mặt giống Bảo Hoa, lạnh như băng, cung trang lục', '#FBEFEA', '#3A2436', '#2F7F56', '#BFE3C4', '#1E4E3A', sau='dai', dinh='vong1', cai='dai', tram='#BFE3C4', mai='giua', nhin='nu_sac', mong='#8E4A78', may='xech', mieng='mim', ma=False, co_ao='ngang', lot='soc', van='#1E5E40'),
    M('Bất Diệt Thiên Tôn', 'cự hán da ngăm, sừng cong, gai xương sau lưng', '#6E5548', '#28242A', '#4A4048', '#8E7A6A', '#2A2329', vai=(1.22, 1.16), tran=True, sau='khong', mai='ngan', nhin='ti', mong='#E8A03A', may='thang', mieng='toe_trang', co_ao='ho', sung='#D9CDB2', phu=['gai_lung', 'sung_cong']),
    M('Dương Lộc', 'chân linh đầu hươu thân gấu', '#B98756', '#6E4A2E', '#5C4030', '#A8835A', '#38261C', vai=(1.22, 1.1), sau='xu', mai='chop', nhin='nu_to', mong='#6E4A22', may='ram', mieng=None, co_ao='ho', sung='#D9C098', phu=['gac_giao', 'tai_huou', 'mui_huou', 'vuot_to']),
]),
10: ('Nhân giới: bang phái, Mộ Lan, ma tu', [
    M('Kim lão quái', 'Cổ Kiếm Môn, lão giả to béo mặt hồng, tay to', '#F2C2A2', BAC, '#A8843A', '#EFE3C0', '#5A4220', vai=(1.2, 1.1), sau='khong', dinh='khong', mai='nguoc', nhin='sac', may='ram', mieng='cuoi', gia=1, ma=True, phu=['tay_to']),
    M('Cổ Thiên Long', 'Dã Lang bang chủ "Kim lang", gầy tái nhợt tuấn tú', '#F3E1D3', '#24222B', '#2B2A38', '#C9A24A', '#17161E', vai=(.93, 1.0), sau='duoi_thap', dinh='khong', mai='bay', nhin='sac', may='kiem', mieng='mim', co_ao='dung'),
    M('Trầm Trọng Sơn', 'Tứ Bình bang chủ "Viên tí", lông ngực, tay dài', '#D3A077', '#1E1C22', '#6A3A2E', '#4A2A22', '#2A1C18', vai=(1.2, 1.1), tran=True, co_ao='ho', sau='khong', mai='troc', nhin='ti', may='ram', mieng='meo', phu=['long_nguc']),
    M('Ngô Kiếm Minh', 'công tử bạch diện mày kiếm, mặt lạnh kiêu ngạo', '#FBEEE4', '#24222B', '#E8EAF0', '#2F3E5A', '#2F3E5A', vai=(.96, 1.06), sau='duoi', dinh='bui', mai='nguoc', nhin='sac', may='kiem', mieng='mim', co_ao='dung'),
    F('Hồ Bình Cô', 'tán tu Thiên Thủy trại, thiếu phụ thanh tú có sẹo', '#F6DCC8', '#2B2628', '#8FB59A', '#E6F0E4', '#4E7A5E', dinh='cao', cai='tram', tram='#C9A24A', sau='duoi_thap', nhin='nu', may='xuoi', mieng='cuoi', ma=False, co_ao='tron', phu=['seo']),
    M('Phù Vân Tử', 'Thanh Hư môn, trung niên đạo sĩ gian trá, phất trần', DA, '#26242E', '#B9BEC4', '#F1F1EC', '#6B7480', dinh='cao', mai='nguoc', sau='khong', nhin='ti', may='xuoi', mieng='cuoi', gia=1, phu=['phat_tran']),
    M('Phong Nhạc', 'Thiên Khuyết Bảo, trung niên sẹo mặt, mũi ưng, áo lam', '#E6C3A0', '#1F1D24', '#2E4468', '#8FA3BF', '#1C2A44', sau='khong', mai='ngan', nhin='ti', may='ram', mieng='meo', co_ao='lech', gia=1, phu=['seo', 'mui_nhon']),
    M('Từ chủ tiệm', 'chủ tiệm luyện khí họ Từ, tóc bạc mặt hồng', '#F2C2A2', BAC, '#9C7A4E', '#EAD9B5', '#5A4630', co=.94, sau='khong', dinh='nho', mai='nguoc', nhin='hien', may='xuoi', mieng='cuoi', gia=1, ma=True, tui=True),
    M('Hoàng Long', 'Thiên Trúc Giáo Hộ Pháp, đại hán tóc vàng hoe, áo choàng', '#E2B78F', '#D9B54A', '#4A3F36', '#8A7A5E', '#2A231E', vai=(1.2, 1.1), sau='khong', mai='ngan', nhin='sac', may='ram', mieng='meo', co_ao='choang'),
    M('Điền Bất Khuyết', 'con thứ Hợp Hoan Tông, mỹ nam âm nhu, độc ác', '#F6E3D6', '#1E1C26', '#3A2A52', '#9C86C4', '#23182F', sau='dai', dinh='bui', cai='tram', tram='#C9CCD6', mai='lech', nhin='sac', mong='#7E5BAA', may='lieu', mieng='son', moi='#8E2E4A', co_ao='lech', vai=(.93, 1)),
    M('Việt hoàng', 'vua nước Việt, ma tu hút huyết, răng nanh', DA, '#1E1C20', '#6E1E24', '#C9A24A', '#3A1014', sau='dai', dinh='bui', mai='nguoc', cai='quan', tram='#C9A24A', nhin='sac', mong='#B8323A', may='ram', mieng='nanh', co_ao='dung'),
    M('Cố đông chủ', 'thương nhân trung niên ăn mặc xa hoa, Khôi Tinh Đảo', '#F0CDA9', '#2E2A28', '#2F6A5E', '#E2C060', '#7A5524', dinh='bui', cai='tram', tram='#E2C060', mai='nguoc', rau=True, rau_kieu='ngan', nhin='thuong', may='thang', mieng='cuoi', co_ao='cheo', tui=True),
    M('Văn Tường', 'thanh niên áo trắng thanh tú, văn nhược', '#FCE3D2', '#2A2A30', '#F6F8FA', '#8FA3C4', '#8C9AB4', sau='duoi_thap', dinh='bui', cai='dai', tram='#8FA3C4', mai='lech', nhin='thuong', may='thang', mieng='cuoi', co_ao='cheo', vai=(.94, 1)),
    F('Phạm Tĩnh Mai', 'phu nhân Diệu Âm Môn, khăn che mặt, kiều mị', TRANG, '#2A1D24', '#E49AA8', '#FBE9E0', '#B5546A', dinh='cao', cai='tram_cao', tram='#E0B070', mai='bay', nhin='nu', mong='#4A3A44', may='cong', mieng='son', moi='#B5485E', co_ao='v', phu=['khan_che']),
    M('Hứa Vân', 'tu sĩ áo tro, mặt sẹo, Trúc Cơ vãng lai', '#E6C4A0', '#3A3430', '#8E8E8A', '#C9C7BE', '#55534E', sau='khong', mai='ngan', nhin='thuong', may='thang', mieng='mim', co_ao='cheo', tui=True, phu=['seo']),
    M('Mục Thượng Sư', 'pháp sĩ Mộ Lan khô gầy, xăm xanh hai má', '#D2B48C', '#A9A8A4', '#4A3B30', '#B08A4E', '#2E2620', vai=(.9, 1), dinh='nho', mai='nguoc', nhin='sac', mong='#5A6A5E', may='xuoi', mieng='mim', co_ao='dung', gia=1, phu=['xam_xanh']),
    M('Cốc Song Bồ', 'lão giả Ngự Linh Tông áo xanh, mặt âm trầm, rắn phỉ thúy', '#E6CDA8', '#A9A8A4', '#5E9C7E', '#E3F0E4', '#33604A', dinh='nho', mai='nguoc', rau=True, rau_kieu='ngan', nhin='sac', mong='#4A5A40', may='xuoi', mieng='mim', co_ao='cheo', gia=1, phu=['ran']),
    M('Thiên Khốc tiên sinh', 'pháp sĩ hắc bào trùm kín, hắc khí yêu dị', '#2C2430', '#26222A', '#23202A', '#4A4458', '#18161C', kieu='trum', mat='ghep', nhin='trang', may='khong', mieng='mim', co_ao='choang', vai=(1.05, 1), quang='#6E6A80', phu=['khoi']),
    M('Điền Chung', 'thần sư thứ tư Mộ Lan, đại hán cẩm bào', '#D8B48A', '#2A2220', '#7A3E2A', '#D9B45A', '#4A2A1E', vai=(1.18, 1.1), dinh='nho', mai='nguoc', nhin='sac', mong='#6A4A30', may='ram', mieng='mim', co_ao='dung'),
    M('Quật Diệu', 'pháp sĩ Mộ Lan Bái Hỏa Bộ, hỏa mãng quấn người', '#D9A57C', '#2A2024', '#8E2A22', '#E0B890', '#4A2A22', dinh='bui', cai='khong', mai='nguoc', may='ram', nhin='sac', mong='#E0A030', mieng='meo', co_ao='ho', phu=['ran_do']),
]),
11: ('Nhân giới, Linh giới: Tinh Cung, Thiên Bằng, Xích Dung', [
    M('Âu Dương', 'Tiểu Cực Cung, thanh sam nho sinh', DA, '#2E2A2C', '#8DB5D6', '#EEF4FA', '#46688A', cai='khan_nho', tram='#46688A', mai='nguoc', sau='khong', nhin='thuong', may='thang', mieng='cuoi', gia=1),
    M('Liệt hỏa lão quái', 'trung niên Bách Xảo Viện, tử bào, mày rậm, mắt to', '#EFC9A4', '#2B2428', '#6B4A94', '#D8C8EE', '#3F2C5E', dinh='bui', cai='tram', tram='#4A3470', mai='nguoc', may='ram', nhin='doc', mong='#3A2F4A', mieng='mim', co_ao='dung', gia=1),
    M('Kim Nguyên', 'lão tán tu Liêu châu, tai vượn, mắt híp, hay cười', '#E8C7A0', '#A9A8A4', '#9C7A4A', '#E6D3A8', '#5E4A2E', dinh='khong', cai='khong', mai='nguoc', rau=True, rau_kieu='chom', nhin='cuoi', may='xuoi', mieng='cuoi', co_ao='cheo', gia=2, phu=['tai_khi']),
    M('Vân Dật', 'lão giả đội ô quan, cẩm bào, thận trọng', '#EBCBA4', '#A9A8A4', '#7A3E34', '#E6CC8C', '#3E2A24', dinh='khong', cai='quan', tram='#26242E', mai='nguoc', rau=True, rau_kieu='chom', nhin='ti', may='xuoi', mong='#3A332E', mieng='mim', co_ao='cheo', gia=2),
    M('Triệu lão', 'trưởng lão Tinh Cung, tóc hoa râm, mày dài nhỏ, ngọc đeo lưng', '#EFD0AC', '#A9A8A4', '#4F7098', '#D6E2EF', '#7FB8A4', dinh='khong', cai='khong', mai='nguoc', rau=True, rau_kieu='chom', may='lieu', may_mau='#8A8884', nhin='sac', mong='#3A3A40', mieng='cuoi', co_ao='dung', gia=2),
    F('Liễu nhi', 'thiếu nữ Đông Thương Hào, áo lam, khôn khéo', '#FCE6D8', '#2C2628', '#5B8CC4', '#E1ECF8', '#35598A', dinh='hai_bui', mai='bang', nhin='nu_sac', mong='#3A2F2C', mieng='cuoi', co_ao='v'),
    M('Tư lão', 'lão chủ tiệm Lạc Nhật Thành, da khô vàng, mũi ưng', '#D2B66A', '#A9A8A4', '#5E6A78', '#C9D0D8', '#3A424C', dinh='khong', cai='khong', mai='nguoc', rau=True, rau_kieu='ria', nhin='ti', may='xuoi', mong='#3A332E', mieng='mim', co_ao='cheo', gia=2, phu=['mui_nhon']),
    M('Kim Bàn Tử', 'gã béo mắt nhỏ xíu, cười xảo, lái buôn Thiên Uyên Thành', '#F2D2B0', '#2E2628', '#C99A3E', '#F0DCA0', '#6A4E22', vai=(1.2, 1.15), dinh='tron', cai='khong', mai='bang', nhin='cuoi', may='cong', mieng='cuoi', ma=True, co_ao='tron', gia=0),
    M('Lam thị Song Ma', 'ma đầu huynh muội Ma Nghiệt đảo, đại hán tóc xõa, lưỡi đỏ', '#EBD0B6', '#1F1C24', '#27315A', '#B0384A', '#1E1C2A', vai=(1.2, 1.1), sau='dai', dinh='khong', cai='khong', mai='bay', may='ram', nhin='sac', mong='#C8303C', mieng='toe', co_ao='ho', ma=False),
    M('Tàng Hình', 'Linh tộc, lão nho sinh, trận pháp', '#EAD3B5', HOARAM, '#9DBBA8', '#F2EEDC', '#5E7A68', mai='nguoc', sau='duoi_thap', cai='khan_nho', tram='#5E7A68', rau=True, rau_kieu='chom', nhin='thuong', may='ram', mieng='mim', gia=1),
    M('Húc Thiên', 'Khí Linh tộc, Huyền Linh, bào tím than, mắt sắc', '#EFE3D8', '#1F1D26', '#3E3B55', '#B7B2D0', '#26243A', mai='nguoc', cai='quan', tram='#B7B2D0', nhin='sac', may='kiem', mieng='meo', co_ao='dung'),
    F('Diệp Sở', 'Diệp gia nằm vùng Mộc tộc, mắt phượng, đai cam', '#FBEFE9', '#26282C', '#A9CDA0', '#F4F0D8', '#E58A2C', dinh='cao', cai='tram', tram='#C9A24A', nhin='nu_sac', mieng='mim', ma=False),
    M('Thiên Minh', 'Xích Dung tộc, đại hán đầu trọc, hồng bào, cánh lửa', NGAM, '#2A1F1C', '#A8302E', '#D9A23C', '#5A1E1C', vai=(1.18, 1.14), sau='khong', mai='troc', nhin='ti', may='ram', mieng='meo', co_ao='lech', canh=('#F26A3A', '#B8321E'), phu=['canh'], canh_kieu='cao'),
    M('Bạch Lôi', 'Thiên Bằng tộc, huynh của Bạch Ngưng, cánh bạc', DA, '#2F3A4A', '#EEF0F3', '#4F6A8F', '#3E4F6B', sau='duoi', cai='dai', tram='#B9C4D6', mai='nguoc', lot='khoac', ao2='#CBE3EA', canh=('#E6EBF2', '#A3B0C4'), phu=['canh'], canh_kieu='xoe'),
    F('Bạch Ngưng', 'Thiên Bằng tộc, muội của Bạch Lôi, cánh bạc', '#FBEDE6', '#3A2E32', '#F7F8FA', '#8FB4D0', '#5F8FBC', sau='duoi', dinh='cao', cai='dai_duoi', tram='#8FB4D0', nhin='nu_sac', mong='#5F8FBC', canh=('#E6EBF2', '#A3B0C4'), phu=['canh'], canh_kieu='xoe'),
    M('Chúc Âm Tử', 'Xích Dung tộc, thánh tử, da đỏ thẫm, mặt âm lệ', '#8E3F3A', '#201A1E', '#E07A6A', '#4A1E22', '#4A1E22', vai=(.95, 1.06), sau='duoi_thap', mai='chop', nhin='sac', may='kiem', mieng='mim', co_ao='dung', canh=('#F26A3A', '#B8321E'), phu=['canh'], canh_kieu='cao'),
    F('Hồng Sa', 'Xích Dung tộc, nữ kiều mị, cánh lửa', '#FBEFE9', '#2A1A1C', '#D2584A', '#F5D9A8', '#8E2A26', dinh='cao', cai='tram', tram='#E0A23A', mai='bay', nhin='nu_sac', mieng='son', moi='#B3262E', ma=False, canh=('#F26A3A', '#B8321E'), phu=['canh'], canh_kieu='xoe'),
    M('Phí Dạ', 'Nam Lũng tộc, đại hán cuồng ngạo, vác cự kiếm', '#D8B48C', '#2A2420', '#3E5A6E', '#D9B24A', '#26323E', vai=(1.16, 1.1), sau='xu', mai='nguoc', nhin='sac', may='ram', mieng='toe', co_ao='lech', phu=['kiem_to']),
    F('Tần Hiểu', 'Dạ Lục tộc, mỹ nữ cánh trắng, tóc xanh biếc', '#FBEFE9', '#3FB59A', '#CFEAD8', '#4FA88A', '#3C8F78', dinh='thap', nhin='nu', mong='#3FB59A', mieng='hong', ma=True, canh=('#FFFFFF', '#C9D3DC'), phu=['canh'], canh_kieu='cup'),
]),
12: ('Linh giới yêu tộc, Ma giới', [
    M('Huyết Độc', 'huyết giao hoá nho sinh trung niên, đầu đỏ tươi, huyết vụ', '#EBC9A8', '#C0282E', '#4A1F2C', '#B8424A', '#2A1218', dinh='bui', cai='tram', tram='#7A1E22', mai='nguoc', nhin='doc', mong='#E0353A', may='ram', mieng='nhech', co_ao='cheo', quang='#C8404A', sung='#8E2A2E', phu=['khoi', 'giac_ngan']),
    M('Ly Hoả Giao Vương', 'yêu vương cao hai trượng, một sừng đỏ sẫm, mắt xanh biếc, hồng bào', '#EBC9A8', '#2A1E22', '#B8302E', '#F0D08A', '#5A1A1C', vai=(1.22, 1.22), mai='nguoc', nhin='doc', mong='#2FC0B0', may='ram', mieng='mim', co_ao='dung', lot='vien', sung='#7A1F26', phu=['sung_mot']),
    F('Tần Tố Nhi', 'bạch y nữ tử Thiên Hồ Tộc, mặt trái xoan', TRANG, '#2B2532', '#FFFFFF', '#A9C8E4', '#8FA3C4', ho=True, sau='dai', mai='giua', nhin='nu_sac', mong='#6E5A9A', mieng='son', moi='#B8485A', co_ao='v'),
    F('Anh Nhi', 'thiếu nữ Tu La Thù kiều mị, váy ngắn đỏ, lẵng hoa xanh biếc', TRANG, '#2A2028', '#C23A3E', '#F6DDD0', '#8E2430', dinh='hai_bui', cai='no2', tram='#E8C24A', mai='bang', nhin='nu_sac', mong='#8E3A5A', mieng='son', moi='#B8262E', co_ao='ngang', lot='vay', ao2='#E0505A', phu=['lang_hoa_xanh']),
    M('Việt Long', 'lão giả Phi Linh tộc xấu xí, vũ y sặc sỡ, bản thể chim chín đầu', '#CDB48E', '#B8B2A6', '#D9573B', '#F0C25A', '#8A3A22', vai=(1.2, 1.12), sau='khong', mai='nguoc', nhin='ti', mong='#6E5A2E', may='xuoi', mieng='meo', gia=2, lot='soc', van='#3FA88A', co_ao='lech', canh=('#E65A3C', '#2F9C8C'), phu=['canh', 'quai_truong']),
    M('Huyết Sát', 'nam trung niên bình thường, áo xám, trâm đỏ máu, râu ngắn', '#E6C8A8', '#2A2428', '#8E8E92', '#5E5E64', '#7A1E26', sau='khong', dinh='bui', cai='tram', tram='#C2182E', mai='nguoc', rau=True, rau_kieu='ngan', nhin='sac', mong='#4A3A30', may='ram', mieng='nhech', co_ao='cheo'),
    M('Ngân Cương Tử', 'cự nhân bạc tộc Thiên Kỵ, tóc xanh biếc, ngực trần, khố vảy cá', '#C9D2DA', '#2FB09E', '#2F8F86', '#9FD8D0', '#2A6F6A', vai=(1.22, 1.22), tran=True, sau='xu', mai='xu', nhin='trang', mong='#E8D070', may='ram', mieng='toe', co_ao='ho'),
    M('Ngũ Khấp', 'ma thú hai sừng, chiến giáp đen, mặt dữ tợn', '#8E8088', '#1E1B22', '#2A2A32', '#6A6470', '#1A1A20', vai=(1.12, 1.08), sau='khong', mai='ngan', nhin='doc', mong='#E0A030', may='ram', mieng='nanh', co_ao='dung', ngoai='giap', ao2='#3A3A44', sung='#1E1C22', phu=['canh_giac']),
    M('Ma viên (Ma tôn)', 'cự viên ma thú đầu trọc ba sừng vàng, giáp tím, răng nanh', '#5A4A66', '#2A2230', '#6E4A9A', '#B8A0D8', '#32204A', vai=(1.22, 1.22), sau='khong', mai='troc', nhin='trang', mong='#C07AF0', may='ram', mieng='nanh', co_ao='ho', ngoai='giap', ao2='#8A5AC0', sung='#E8C24A', phu=['giac_ngan', 'sung_mot']),
    M('Vô Ưu', 'thanh niên Ma tộc, ấn ma văn đỏ giữa trán, cầm đầu nhóm đào quặng', '#E2C2A4', '#1F1D26', '#3A3844', '#A8323E', '#25232C', sau='duoi', cai='dai_duoi', tram='#A8323E', mai='lech', nhin='sac', mong='#C23A34', may='kiem', mieng='nhech', co_ao='cheo', phu=['phu_do']),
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

# ---- bộ phận của lượt 50 người (bảng 7–9)
_tay = lambda c, m=None: el(0, -107, 17, 13, m or c.da)
def _kho_lau(c): return (p('M-70,-24 C-66,-62 66,-62 70,-24 C76,10 62,34 44,42 L40,84 Q0,98 -40,84 L-44,42 C-62,34 -76,10 -70,-24Z', c.da) + both(el(30, 6, 20, 19, '#24222B') + el(30, 7, 8, 8, c.mong, ''))
                         + p('M0,24 L9,42 L-9,42Z', '#24222B', '') + net('M-34,60 L34,60 M-18,50 L-18,72 M0,50 L0,74 M18,50 L18,72', LINE, 3.5) + both(p('M24,60 L29,80 L35,60Z', '#fff')))
v.MAT['kho_lau'] = _kho_lau
v.CAI.update(
    mu_long=lambda c: p('M-92,-52 C-100,-128 -46,-150 0,-150 C46,-150 100,-128 92,-52Z', c.tram) + p('M-112,-40 L-104,-54 L-110,-68 L-92,-70 L-84,-84 L-64,-76 L-46,-90 L-26,-80 L0,-92 L26,-80 L46,-90 L64,-76 L84,-84 L92,-70 L110,-68 L104,-54 L112,-40 Q0,-74 -112,-40Z', '#F2B08A'),
    non_xanh=lambda c: p('M-154,-26 Q-72,-112 0,-130 Q72,-112 154,-26 Q0,10 -154,-26Z', c.tram) + net('M0,-130 Q-62,-84 -84,-14 M0,-130 Q-24,-76 -30,-9 M0,-130 Q24,-76 30,-9 M0,-130 Q62,-84 84,-14 M-88,-80 Q0,-52 88,-80', '#477A48', 3))
v.AO_LOT['ngu_sac'] = lambda c: ''.join(p(f'M{x*.86},-84 L{(x+36)*.86},-84 L{(x+36)*1.09},{-5-abs(x+36)*.1} L{x*1.09},{-5-abs(x)*.1}Z', m, '') for x, m in zip((-90, -54, -18, 18, 54), ('#D2503E', '#F0C64E', '#FFF7E6', '#4FA86E', '#4F8FCB'))) + net('M-46,-205 C-66,-180 -88,-70 -100,-16 Q0,8 100,-16 C88,-70 66,-180 46,-205')
v.SAU.update(
    song_kiem=lambda c: v.kiem_lung(-56, '#8E5A2A', '#6A3E1E', GOLD) + v.kiem_lung(56, '#8E5A2A', '#6A3E1E', GOLD),
    gai_lung=lambda c: both(''.join(f'<g transform="translate({x},{y}) rotate({g})">' + p(f'M-13,8 L0,{-h} L13,8Z', '#E3D9C2') + '</g>' for x, y, g, h in ((98, -218, 48, 50), (118, -176, 68, 54), (124, -130, 84, 50), (124, -88, 100, 40)))),
    duoi_long=lambda c: p('M40,-20 C90,14 156,-4 164,-66 C170,-120 138,-140 150,-186 C104,-168 86,-128 94,-96 C96,-70 74,-60 40,-60Z', c.duoi) + net('M84,-28 Q126,-34 130,-76 M116,-128 Q112,-108 122,-90', '#8E95AA', 3.5),
    duoi_khi=lambda c: net('M50,-26 C110,6 150,-30 136,-74 C128,-104 160,-116 166,-92', LINE, 19) + net('M50,-26 C110,6 150,-30 136,-74 C128,-104 160,-116 166,-92', '#4A4650', 11),
    canh_giap=lambda c: both(p('M46,-190 C96,-206 148,-150 138,-74 C130,-50 104,-44 84,-60Z', '#E0B040') + net('M66,-178 C104,-160 122,-116 116,-68', '#A87A20', 4)),
    tia_dien=lambda c: both(p('M142,-196 L118,-160 L134,-160 L116,-122 L158,-168 L140,-168 L156,-196Z', '#BFE6FF')))
v.TRUOC.update(
    day_vang=lambda c: net('M-46,-180 Q0,-126 46,-180', LINE, 14) + net('M-46,-180 Q0,-126 46,-180', '#F6D24A', 7) + el(0, -148, 11, 11, '#F6D24A'),
    chuong_vang=lambda c: ''.join(p(f'M{x-11},-46 C{x-11},-70 {x+11},-70 {x+11},-46Z', '#F6D24A') + el(x, -44, 4, 4, LINE, '') for x in (-52, 52)),
    phat_tran=lambda c: p('M62,-160 C96,-172 118,-132 112,-52 Q100,-38 90,-52 Q82,-40 72,-54 C80,-100 74,-130 56,-146Z', '#FBFBF7') + net('M84,-140 Q98,-104 92,-62', '#C9CBC8', 3) + net('M-30,-86 L62,-154', LINE, 14) + net('M-30,-86 L62,-154', '#7A4E32', 7) + _tay(c),
    quai_truong=lambda c: ''.join(net('M-92,-4 L112,-206 C140,-234 172,-206 150,-184 C140,-174 128,-182 132,-194', m, w) for m, w in ((LINE, 20), ('#7A5638', 12))) + _tay(c),
    day_tam=lambda c: ''.join(p(f'M{x},-82 L{x+13},-82 L{x+13},-26 L{x+6.5},-34 L{x},-26Z', m) for x, m in ((-20, '#D2402E'), (-7, '#F0C341'), (6, '#3F78B8'))),
    vuot_to=lambda c: f'<g transform="scale({c.vai[0]},{c.vai[1]})">' + v.TRUOC['vuot'](c) + '</g>',
    chuoi_xuong=lambda c: net('M-50,-182 Q0,-112 50,-182', LINE, 5) + ''.join(f'<g transform="translate({x},{y}) rotate({g})">' + p('M-7,-4 L7,-4 L0,26Z', '#EDE6D2') + '</g>' for x, y, g in ((-40, -166, 28), (-23, -152, 14), (23, -152, -14), (40, -166, -28))) + '<g transform="translate(0,-138) scale(.42)">' + p('M-34,-12 C-34,-48 34,-48 34,-12 L20,4 L18,22 L-18,22 L-20,4Z', '#EDE6D2') + both(el(14, -12, 9, 9, LINE, '')) + '</g>',
    tay_kim=lambda c: f'<g transform="scale({c.vai[0]},{c.vai[1]})">' + p('M0,-122 C-22,-122 -40,-129 -47,-152 L-88,-150 C-104,-130 -100,-112 -89,-99 C-70,-84 -28,-86 0,-92Z', '#E0B84A') + net('M-74,-150 Q-66,-120 -76,-94 M-44,-132 Q-40,-108 -46,-90', '#F6F2E0', 5) + el(0, -107, 17, 13, '#D9DEE4') + '</g>',
    mong_do=lambda c: both(p('M4,-100 L5,-66 L13,-96 L18,-64 L23,-98 L32,-70 L31,-106Z', '#F0553C')) + both(el(17, -108, 17, 12, c.da)),
    tay_kho=lambda c: both(net('M92,-136 Q82,-124 88,-106 M72,-116 Q64,-106 68,-94 M50,-112 Q46,-104 48,-94', '#96603F', 3)),
    tay_tim=lambda c: el(0, -107, 17, 13, '#A286C8'),
    xam_co=lambda c: net('M-19,-168 L-8,-158 L-13,-150 M19,-168 L8,-158 L13,-150 M0,-172 L0,-146', '#16141A', 5),
    dom_bao=lambda c: ''.join(el(x, y, 6, 5, '#9A6224', '') for x, y in ((-62, -34), (-34, -20), (-10, -40), (24, -24), (58, -36), (80, -20), (-82, -18), (-78, -140), (78, -140), (-66, -112), (66, -112))),
    tay_cut=lambda c: p('M8,-126 L88,-150 L92,-92 L8,-86Z', c.ao, '') + v.dai_eo(c, -95, -70) + p('M0,-122 L16,-122 L16,-94 L0,-92Z', c.ao, '')
        + p('M45,-205 C80,-190 100,-142 104,-88 C108,-66 104,-50 96,-40 L80,-52 L68,-38 C60,-60 60,-104 46,-150Z', '#55545F') + net('M66,-78 Q84,-68 104,-78', c.vien, 6) + _tay(c))
v.NEN_DAU.update(
    tai_khi=lambda c: both(el(107, 14, 25, 28, c.da) + el(108, 14, 13, 16, '#B97F58', '')),
    tai_to=lambda c: both(el(103, 24, 17, 32, c.da)),
    tai_huou=lambda c: both(p('M84,-50 C110,-84 146,-86 160,-68 C150,-40 118,-22 92,-24Z', c.da) + p('M104,-48 C120,-66 136,-70 146,-64 C136,-48 120,-40 104,-38Z', '#E9C9A6', '')),
    rau_trung=lambda c: both(net('M22,-104 C28,-150 58,-168 84,-160', LINE, 12) + net('M22,-104 C28,-150 58,-168 84,-160', '#E0B040', 5) + el(86, -160, 9, 9, '#E0B040')))
def _na_soi(c): return (both(p('M30,-72 L64,-128 L88,-44Z', '#5F9A8C')) + p('M-86,-46 Q0,-88 86,-46 C92,10 70,34 44,46 L22,88 Q0,100 -22,88 L-44,46 C-70,34 -92,10 -86,-46Z', '#6FA898')
                        + both(p('M16,14 L62,-6 L56,20 L26,26Z', '#1E1F24') + el(40, 11, 6, 6, '#F2E6A8', '') + net('M20,-34 L58,-42 M60,34 L42,40', '#3F6E64', 4) + p('M8,76 L13,90 L19,75Z', '#fff')) + p('M-13,48 Q0,42 13,48 L0,62Z', LINE) + net('M0,62 L0,74 M-24,74 Q0,80 24,74 M0,-64 L0,-20'))
v.DAU.update(
    na_soi=_na_soi,
    ham_xuong=lambda c: p('M-92,14 L-74,22 Q-66,42 -40,42 Q0,36 40,42 Q66,42 74,22 L92,14 C96,60 58,104 28,106 L0,98 L-28,106 C-58,104 -96,60 -92,14Z', '#EDE6D2') + p('M-46,52 Q0,46 46,52 L42,76 Q0,84 -42,76Z', '#3A3530') + ''.join(p(f'M{x-7},50 L{x+7},50 L{x},63Z', '#F8F4E6', '') + p(f'M{x-7},78 L{x+7},78 L{x},65Z', '#F8F4E6', '') for x in (-32, -16, 0, 16, 32)) + both(net('M66,48 L76,56 M58,72 L68,78', '#A89B7C', 4)),
    dom_den=lambda c: ''.join(el(x, y, r, r*.85, '#6E4E34', 'opacity=".8"') for x, y, r in ((-62, 30, 7), (-50, 52, 5), (-26, 70, 6), (62, 34, 6), (50, 56, 7), (22, 74, 5), (-12, -24, 6), (30, -26, 5), (-46, -14, 4))),
    rang_vang=lambda c: p('M-17,47 Q0,52 17,47 L14,56 Q0,60 -14,56Z', '#F6D24A') + net('M-6,50 L-6,57 M6,50 L6,57', LINE, 2),
    lum=lambda c: both(net('M34,52 Q40,58 35,64', '#C9786A', 4)),
    vay_tran=lambda c: ''.join(net(f'M{x-9},{y} Q{x},{y+12} {x+9},{y}', c.vay, 5) for x, y in ((-20, -56), (0, -56), (20, -56), (-10, -40), (10, -40), (0, -72))),
    giac_ngan=lambda c: both(p('M38,-92 C38,-118 46,-132 60,-142 C68,-124 68,-102 62,-80Z', c.sung)),
    sung_mot=lambda c: p('M-17,-88 C-14,-118 -6,-138 4,-150 C14,-134 18,-112 17,-88 Q0,-80 -17,-88Z', c.sung) + net('M-12,-104 L13,-104 M-7,-120 L11,-120', '#A89B7C', 3),
    sung_cong=lambda c: p('M-24,-90 C-34,-140 0,-176 58,-172 C30,-156 20,-128 24,-90 Q0,-80 -24,-90Z', c.sung) + net('M-23,-110 L20,-108 M-14,-132 L24,-126 M4,-152 L32,-146', '#A89B7C', 3),
    seo_nhieu=lambda c: net('M-66,-2 L-40,48 M22,-36 L52,-14 M58,30 L30,66 M-20,72 L4,80', '#8A4A44', 6) + net('M-62,20 L-46,14 M52,50 L40,42', '#8A4A44', 4),
    van_tim=lambda c: both(net('M74,-6 Q64,4 72,16 M76,26 Q66,34 72,44', '#8A5CB0', 5)),
    ma_hop=lambda c: both(net('M72,34 Q50,44 46,68', '#96703C', 4)),
    mui_huou=lambda c: el(0, 58, 32, 25, '#E3C39A') + p('M-13,42 Q0,35 13,42 Q9,55 0,56 Q-9,55 -13,42Z', LINE) + net('M0,56 L0,66 M-13,70 Q0,64 13,70'))
# ---- bộ phận của lượt 50 người (bảng 10–12)
v.SAU['ran_do'] = lambda c: b._ran(c, '#9E2A1E', '#F0803A', '#F7C27A')  # hỏa mãng của Quật Diệu
v.SAU['kiem_to'] = lambda c: '<g transform="translate(0,-128) scale(1.15) translate(0,128)">' + v.kiem_lung(58, '#E0B84A', '#5A4228', '#8A6A2A') + '</g>'  # cự kiếm của Phí Dạ
v.TRUOC['long_nguc'] = lambda c: net('M-16,-176 Q-11,-167 -16,-158 M0,-180 Q5,-171 0,-162 M16,-176 Q21,-167 16,-158', '#24222B', 3.5)  # lông ngực đen, Trầm Trọng Sơn
v.TRUOC['tay_to'] = lambda c: f'<g transform="scale({c.vai[0]},{c.vai[1]})">' + el(0, -107, 27, 20, c.da) + '</g>'  # tay to gấp đôi, Kim lão quái
v.TRUOC['lang_hoa_xanh'] = lambda c: v.TRUOC['lang_hoa'](c).replace('#A778D6', '#3FB0A0')  # lẵng hoa xanh biếc, Anh Nhi
_mieng_cu = b._mieng
b._mieng = lambda c: p('M-19,46 Q0,51 19,46 Q14,66 0,66 Q-14,66 -19,46Z', '#fff') + net('M-16,56 Q0,60 16,56', LINE, 2.5) if c.mieng == 'toe_trang' else _mieng_cu(c)

# bảng 13 trở đi: các lượt chạy hàng loạt (gop_luot.py ghi vào bang_them.py)
_them = pathlib.Path(__file__).with_name('bang_them.py')
if _them.exists(): exec(_them.read_text(encoding='utf8'))

if __name__ == '__main__':
    d = pathlib.Path(__file__).parent
    tat = list(v.NV)
    for k, (ten, ds) in BANG.items():
        assert 1 <= len(ds) <= 20, (k, len(ds))
        for c in ds:
            la = [x for x in c.phu if not any(x in b_ for b_ in (v.SAU, v.TRUOC, v.NEN_DAU, v.DAU))]
            assert not la, (c.ten, la)
        d.joinpath(f'bang-{k}.svg').write_text(v.bang(ds), encoding='utf8'); tat += ds
    assert len({c.ten for c in tat}) == len(tat)
    d.joinpath('tat-ca.svg').write_text(v.bang(tat, 12), encoding='utf8')
    print(len(tat), 'người')

# user 2026-12-25: Phệ Kim Trùng Vương (Kim Đồng) toàn thân aura ánh vàng pha tím
def _aura_vang_tim(c):
    g = lambda i, m, a: f'<radialGradient id="{i}"><stop offset="0" stop-color="{m}" stop-opacity="{a}"/><stop offset=".6" stop-color="{m}" stop-opacity="{a * .7}"/><stop offset="1" stop-color="{m}" stop-opacity="0"/></radialGradient>'
    e = lambda i, rx, ry: f'<ellipse cx="0" cy="-205" rx="{rx}" ry="{ry}" fill="url(#{i})"/>'
    return '<defs>' + g('kdv', '#FFD24A', .85) + g('kdt', '#A866E8', .65) + g('kdl', '#FFF3B0', .9) + '</defs>' + e('kdv', 196, 250) + e('kdt', 160, 220) + e('kdl', 118, 172)


v.SAU['aura_vang_tim'] = _aura_vang_tim
