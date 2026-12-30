"""Vòng 16: trang lướt hạng D (197 món) và món hạng C sửa theo vòng 15. Mã hạng D bắt đầu từ 812. Trang gọn, xem chon_server.trang_luot."""
import hang_b3 as B3, hang_c2, hang_c3, hang_d1, hang_d2, hang_d3
LUOT, TIEU_DE, NHAN, CHU_CU = True, 'Bảo vật hạng D', 'Nguồn', ''
b = lambda f, *a: lambda m: f(*a)
XA = 'còn chờ bạn chọn màu thuyền. Truyện tả thân trắng'
CHON = [(307 + i/10, f'Ngự Phong Xa, thuyền {t}', XA, [('A', t, b(B3.ngu_phong_xa, 'B', s))]) for i, (t, s) in enumerate((('vàng', 'vang'), ('đỏ', 'do'), ('lam', 'lam')), 1)]
SUA = {'Ngân Sắc Đài Sen': 'đã sửa: đài gắn vào thân, rễ mọc trên thân', 'Linh Nhãn Chi Thụ': 'đã sửa: thân và rễ cùng màu, rễ đậm hơn', 'Ngọc giản trắng': 'đã sửa: đổi chữ', 'Ngọc giản danh sách tài liệu': 'đã sửa: đổi chữ', 'Đại Diễn Bảo Kinh': 'đã sửa: đổi chữ'}
CHON += [(724 + i, v[2], SUA[v[2]], [('A', '', b(v[4]))]) for i, v in enumerate(hang_c2.DS + hang_c3.DS) if v[2] in SUA]
CHON += [(812 + i, v[3], v[4], [('A', '', b(v[5]))]) for i, v in enumerate(hang_d1.DS + hang_d2.DS + hang_d3.DS)]
CU, GHI_CHU = {}, {}
