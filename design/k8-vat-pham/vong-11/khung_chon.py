"""Vòng 11: 4 món hạng B sửa lại và 23 món hạng A trên khung mới, trên trang chon_server.py."""
import importlib.util, pathlib
import hang_b2 as B, hang_b3 as B3
from hang_a2 import DS
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng A trên khung mới', 'Nội dung', 'Khung gốc hoặc bản trước'
def _nap(ten):
    s = importlib.util.spec_from_file_location(ten + '_cu', pathlib.Path(__file__).parent / f'vong-10/{ten}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
C2, C3 = _nap('hang_b2'), _nap('hang_b3')
b = lambda f, *a: lambda m: f(*a)
_ds = [(211, 'Thanh Giao Kỳ', 'giao thu nhỏ, giản nét: thân một màu, một sừng, mỗi chân một nét', B.thanh_giao, C2.thanh_giao, ('Uốn chữ S', 'Cuộn vòng', 'Uốn sóng ngang')),
 (212, 'Phạm Thánh Chân Phiến', 'dáng A, dài hơn và hơi vuông', B.pham_thanh, C2.pham_thanh, ('Vuông nhẹ', 'Hẹp và dài nhất', 'Rộng và vuông nhất')),
 (307, 'Ngự Phong Xa', 'thân thuyền trắng, hai cánh đỏ đậm có phù văn, lấy dáng cánh của bộ linh thú, cỡ vừa. Truyện gọi là xe, không thú kéo (ch.670)', B3.ngu_phong_xa, C3.ngu_phong_xa, ('Có khoang', 'Không khoang', 'Nhìn chính diện')),
 (309, 'Nghịch Tinh Bàn', 'bỏ hình ngôi sao, chỉ còn chấm tròn', B3.nghich_tinh, C3.nghich_tinh, ('Chấm vừa', 'Ít chấm, to', 'Nhiều chấm, nhỏ'))]
MO_TA = ['không phải ổ khóa mà là hộp gỗ trắng, ngoài khảm ký hiệu vàng và bạc (ch.1839). Ký hiệu là nét giả',
 'chứa trong thủy trì xanh biếc, ẩn huyết mang (dữ liệu trích, ch.1433). Giọt màu sữa là suy luận từ tên, bình là của khung',
 'đựng trong bình nhỏ màu xanh (ch.487, 550), chất lỏng trong suốt (dữ liệu trích, ch.487)',
 'giọt xanh biếc bằng hạt đậu trong Chưởng Thiên Bình (ch.14). Bình dùng dáng của khung, màu theo Chưởng Thiên Bình',
 'truyện không tả hình viên đan. Màu vàng là suy luận từ tên', 'hào quang ngũ sắc (ch.473, 486), vẽ một viên lớn',
 'màu lam lấp lánh (ch.168, 212), vẽ hai viên', 'to bằng quả trứng gà, ánh trắng hòa nhã (ch.194)', 'quặng cỡ hạt hạch đào, màu vàng, hào quang chớp động (ch.664)',
 'lệnh bài xanh lam lấp lánh, có hoa văn cổ và chữ cổ (ch.267). Chữ là nét giả', 'cây xanh mướt, lá bầu dục, bốn quả đỏ trên nhỏ dưới to, đỉnh lóe sáng như nến (ch.798)',
 'thân trong suốt như thủy tinh, bên trong có tơ máu (ch.2096), hoa màu thịt hồng (ch.2097)', 'đoạn rễ bằng lóng tay (ch.486), khắc thành châu thì đen thui (dữ liệu trích, ch.509). Dáng rễ và quầng lam là suy luận',
 'truyện không tả củ sâm, chỉ tả hóa thân là thỏ trắng (ch.438, 1194). Hình theo khung 39', 'lá cuốn thành hình trụ, ánh trắng mờ rực rỡ (ch.389). Vẽ bốn lá đã giăng, màu nhạt vì ánh sáng đổi theo nơi mọc',
 'trúc xanh biếc, hào quang nhạt (ch.404), phóng lôi điện vàng nhạt (ch.406). Dựng dáng trúc vì khung 38 là cây tán tròn', 'lửa lam tỏa hàn khí (ch.481), bên trong có băng châu (dữ liệu trích)',
 'điện hồ vàng nhạt (ch.419), tụ thành quang cầu bằng nắm tay (dữ liệu trích, ch.739)', 'trang giấy ngọc trắng ngà, văn tự bạc (ch.1594, 1985), nên vẽ trang rời, không phải cuốn sách. Văn tự là nét giả',
 'phù đỏ như lửa, có huyết giao di chuyển trên mặt (dữ liệu trích, ch.818, 954)', 'phù bằng ngọc trắng, gồm hai nửa (ch.1206), hiện hàng văn tự (ch.1314)',
 'phù tím lấp lánh như kim loại, nhiều ngân văn nhỏ (ch.1280), tỏa phù văn bạc (ch.1432)', 'truyện không tả màu túi của Hàn Lập. Màu đen nhạt lấy từ túi khác (ch.467). Chấm vàng là đàn Phệ Kim Trùng thả ra']
assert len(MO_TA) == len(DS) == 23
CHON = [(n, t, mt, [(k, c, b(f, k)) for k, c in zip('ABC', ct)]) for n, t, mt, f, _, ct in _ds]
CHON += [(401 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {**{n: b(f) for n, _, _, _, f, _ in _ds}, **{401 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
