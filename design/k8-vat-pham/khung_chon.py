"""Vòng 14: 7 món hạng B sửa lại và 23 món hạng C lô 1, trên trang chon_server.py."""
import importlib.util, pathlib
import hang_b3 as B3, hang_b5 as B5
from hang_c1 import DS
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng C lô 1', 'Nội dung', 'Khung gốc hoặc bản trước'
def _nap(ten):
    s = importlib.util.spec_from_file_location(ten + '_cu', pathlib.Path(__file__).parent / f'vong-13/{ten}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
C3, C5 = _nap('hang_b3'), _nap('hang_b5')
b = lambda f, *a: lambda m: f(*a)
_ds = [(307, 'Ngự Phong Xa', 'hai cánh gần trùng nhau, phù văn nhỏ màu vàng', B3.ngu_phong_xa, C3.ngu_phong_xa, ('Hất sang phải', 'Hất sang phải, thấp hơn', 'Hất sang trái')),
 (602, 'Tử Vân Đấu', 'dùng khung 28 Võng, lưới tơ tím (ch.686)', B5.tu_van, C5.tu_van, ('Tím vừa', 'Tím đậm', 'Tím nhạt, mỏng')),
 (610, 'Côn Bằng Chân Huyết', 'giọt máu đỏ, đại bàng bên trong', B5.con_bang, C5.con_bang, ('Đại bàng vàng nhạt', 'Đại bàng xanh, theo màu chim trong truyện (ch.1358)', 'Đại bàng đỏ sẫm')),
 (612, 'Kim Lôi Trúc Tiểu Tiễn', 'vẽ lại tia sét dài, rẽ nhánh rõ hơn', B5.tieu_tien, C5.tieu_tien, ('Sét phóng từ thân tên', 'Sét chạy dọc hai bên', 'Sét tụ ở đầu tên')),
 (619, 'Huyền Thiên Tiên Đằng', 'quả nối cuống vào nhánh, quầng sáng nằm dưới nét', B5.tien_dang, C5.tien_dang, ('Quả treo bên phải', 'Quả treo giữa', 'Hai quả')),
 (620, 'Thiên Lôi Trúc', 'rễ mọc quanh khấc đốt', B5.thien_loi, C5.thien_loi, ('Rễ vừa, một khấc', 'Rễ ngắn, một khấc', 'Rễ dài, hai khấc')),
 (621, 'Hoa Lam Cổ Bảo', 'một bông hoa, có sắc. Màu xanh lam suy từ chữ "lam"', B5.hoa_lam, C5.hoa_lam, ('Sáu cánh, xanh lam', 'Tám cánh, lam tím', 'Đúng khung 36'))]
KT = 'truyện không tả hình, '
MO_TA = ['cự kiếm màu bạc (ch.198)', 'thước ngọc trắng ngà (ch.980)', 'mũi dùi đỏ dài một tấc (dữ liệu trích, ch.326)', 'một bộ mười ba châm (ch.356), màu đỏ (dữ liệu trích, ch.351)', 'vòng đeo tay có bốn hạt lớn nhỏ khác nhau, tỏa thanh quang (ch.455)', 'lóe bạch quang, lạnh buốt (ch.446)',
 'hạt năm màu (dữ liệu trích, ch.504), có sáu viên (ch.508), vẽ ba', 'châu tím bằng nắm tay (dữ liệu trích, ch.944)', KT + 'màu lục và nâu gỗ suy từ tên', 'châu màu lam, sáng chói mắt (ch.1594)', 'vòng màu hồng (dữ liệu trích, ch.202), bốc lửa khi dùng (ch.697)', 'năm chiếc vòng xanh biếc (ch.1014)',
 'vòng luyện bằng xương trắng (ch.969)', KT + 'màu lam lục là suy luận', 'bắn cột sáng năm màu (ch.808), vẽ thành quầng. Màu gương là suy luận', KT + 'màu vàng đồng là suy luận', 'cổ kính đen như mực (dữ liệu trích, ch.1984)', 'ấn như ngọc, có ký hiệu vàng bạc (dữ liệu trích, ch.1017)',
 'ấn bạc cổ xưa, chữ khắc ở đáy nên không thấy (ch.1607)', 'ấn đỏ máu, to gần một tấc (ch.2399)', 'đỉnh nhỏ tỏa lam quang, bốc lửa lam (ch.1059, 1069)', 'hỏa đỉnh nhỏ, bắn hồng quang (ch.1074). Màu đỏ là suy luận', 'núi màu xanh, tỏa thanh quang (ch.1634)']
assert len(MO_TA) == len(DS) == 23
CHON = [(n, t, mt, [(k, c, b(f, k)) for k, c in zip('ABC', ct)]) for n, t, mt, f, _, ct in _ds]
CHON += [(701 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {**{n: b(f) for n, _, _, _, f, _ in _ds}, **{701 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
