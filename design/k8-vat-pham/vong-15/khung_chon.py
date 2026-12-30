"""Vòng 15: trang lướt hạng C (88 món mới) và 2 món hạng B sửa lại. LUOT = True: chon_server.py hiện lưới gọn, chỉ cần ghi góp ý ở món chưa đạt."""
import hang_b3 as B3, hang_b5 as B5, hang_c2, hang_c3
LUOT, TIEU_DE, NHAN, CHU_CU = True, 'Bảo vật hạng C, phần còn lại', 'Nguồn', ''
b = lambda f, *a: lambda m: f(*a)
XA = 'phù văn nhỏ hơn, thuyền có màu. Truyện tả thân trắng, chọn một trong ba màu'
CHON = [(307 + i/10, f'Ngự Phong Xa, thuyền {t}', XA, [('A', t, b(B3.ngu_phong_xa, 'B', s))]) for i, (t, s) in enumerate((('vàng', 'vang'), ('đỏ', 'do'), ('lam', 'lam')), 1)]
CHON += [(602, 'Tử Vân Đấu', 'thêm lông chim dưới các hạt tròn', [('A', '', b(B5.tu_van, 'A'))])]
CHON += [(724 + i, v[2], v[3], [('A', '', b(v[4]))]) for i, v in enumerate(hang_c2.DS + hang_c3.DS)]
CU, GHI_CHU = {}, {}
