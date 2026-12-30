"""Vòng 13: 6 món sửa lại và 25 món hạng B trên khung mới (lô 2), trên trang chon_server.py."""
import importlib.util, pathlib
import hang_a2 as A, hang_b3 as B3, hang_b4 as B4
from hang_b5 import DS
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng B lô cuối', 'Nội dung', 'Khung gốc hoặc bản trước'
def _nap(ten):
    s = importlib.util.spec_from_file_location(ten + '_cu', pathlib.Path(__file__).parent / f'vong-12/{ten}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
CA, C3, C4 = _nap('hang_a2'), _nap('hang_b3'), _nap('hang_b4')
b = lambda f, *a: lambda m: f(*a)
_ds = [(307, 'Ngự Phong Xa', 'đổi hướng hai cánh. Nếu vẫn chưa đúng, bạn ghi giúp mũi thuyền nằm bên trái hay bên phải', B3.ngu_phong_xa, C3.ngu_phong_xa, ('Hai cánh hất sang phải', 'Hai cánh hất sang trái, chếch mạnh', 'Hai cánh hất sang phải, chếch mạnh')),
 (415, 'Nghê Thường Thảo', 'mẫu A trước, lá đậm hơn, đúng màu cỏ', A.nghe_thuong, CA.nghe_thuong, ('Xanh cỏ', 'Xanh cỏ đậm', 'Xanh cỏ ngả vàng')),
 (507, 'Chân Hồn Đan', 'tia sáng vàng mảnh, phát quang', B4.chan_hon, C4.chan_hon, ('Tia bay quanh', 'Tia tỏa thẳng', 'Tia đan chéo')),
 (514, 'Giáp Nguyên Phù', 'bỏ hình giáp, chỉ còn phù văn', B4.giap_nguyen, C4.giap_nguyen, ('Một nét phù liền', 'Một cột phù văn', 'Hai cột phù văn nhỏ')),
 (519, 'Cửu Cung Thiên Kiền Phù', 'chỉ còn lá phù', B4.cuu_cung, C4.cuu_cung, ('Một nét phù liền', 'Chín phù văn xếp ba hàng', 'Một cột phù văn đỏ')),
 (520, 'Minh Thanh Linh Thủy', 'bỏ tia và chi tiết phụ', B4.minh_thanh, C4.minh_thanh, ('Đúng khung 43', 'Chỉ một giọt', 'Bình và một giọt'))]
KT = 'truyện không tả hình, '
MO_TA = ['một đôi pháp khí màu đen, luyện bằng máu giao long (ch.258, 265). Truyện không tả dáng, cán ngắn có lưỡi móc là suy luận', 'không phải cái đấu mà là nhiều lớp lưới tơ tím, mỏng và trong (ch.686)', 'đao trắng bạc, sáng như gương (ch.1424), khi dùng hóa năm giao long năm màu (dữ liệu trích, ch.1428). Năm màu chỉ vẽ thành quầng sau',
 'ấn ngọc màu lục (ch.980). Núm nghê theo khung ấn', 'mai rùa lớn, đen toàn bộ, không phát sáng (ch.304), nên không vẽ aura màu', 'phủ nhỏ, quầng sáng trắng (dữ liệu trích, ch.907)', 'mặt nước bàng bạc, mây năm màu phía trên (ch.2097). Bờ đá là suy luận',
 'khoáng thạch hai màu trắng đen (ch.2058)', 'xanh biếc, tỏa âm khí xanh lục (ch.663, 804)', 'máu đựng trong bình, bay ra hóa chim đại bàng xanh (ch.1358)', 'ngọc trắng trên tảng đá, chớp sáng trắng nhạt (ch.1069)', 'mũi tên xanh lục có hồ quang vàng (ch.1160)',
 KT + 'màu vàng hổ phách là suy luận', 'màu tím (dữ liệu trích, ch.1301), bên trong như có tiểu long (ch.1464)', 'quả xanh biếc (ch.1365), hột đỏ đậm (ch.1459)', 'giống quả ớt đỏ, lá vàng nhạt, tỏa hồng quang (dữ liệu trích, ch.1643)', 'đỏ như máu, một đầu to, một đầu nhọn (ch.2078)', 'thân ngũ sắc, mỗi lá một quả tím đen gồ ghề, trông xấu xí (ch.1643)',
 'dây leo rất xanh, ánh kim, vân lá huyền ảo (ch.1194). Quả tròn trắng lấy từ dữ liệu trích, ch.1264', 'đoạn trúc khô ngắn, còn chút rễ (ch.404), sét trắng vì chưa đủ tuổi (dữ liệu trích)', '"hoa lam" nghĩa là lẵng hoa (ch.472, 560), tỏa bạch quang. Dữ liệu trích lại ghi là một đóa hoa. Dáng lẵng và màu hoa là suy luận',
 KT + 'hai luồng trắng đen suy từ chữ "nhị khí"', 'lửa tím (ch.710), hai lớp như Kiền Lam đã duyệt', 'lửa lạnh năm màu (ch.1564)', 'tơ vàng bạc mảnh như sợi tóc (ch.1557)']
assert len(MO_TA) == len(DS) == 25
CHON = [(n, t, mt, [(k, c, b(f, k)) for k, c in zip('ABC', ct)]) for n, t, mt, f, _, ct in _ds]
CHON += [(601 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {**{n: b(f) for n, _, _, _, f, _ in _ds}, **{601 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
