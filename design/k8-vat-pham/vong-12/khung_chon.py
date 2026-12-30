"""Vòng 12: 11 món sửa lại và 25 món hạng B trên khung mới (lô 1), trên trang chon_server.py."""
import importlib.util, pathlib
import hang_a2 as A, hang_b3 as B3
from hang_b4 import DS
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng B trên khung mới', 'Nội dung', 'Khung gốc hoặc bản trước'
def _nap(ten):
    s = importlib.util.spec_from_file_location(ten + '_cu', pathlib.Path(__file__).parent / f'vong-11/{ten}.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
C2, C3 = _nap('hang_a2'), _nap('hang_b3')
b = lambda f, *a: lambda m: f(*a)
_ds = [(307, 'Ngự Phong Xa', 'mẫu A trước, hai cánh cùng hất về phía sau, đỏ đen tối, phù văn nhiều màu', 'ngu_phong_xa', ('Cánh hất chếch', 'Cánh hất cao', 'Cánh hạ thấp, nhỏ hơn')),
 (403, 'Vạn Niên Linh Dịch', 'bình nhỏ xanh trắng ngả lục', 'linh_dich', ('Vừa', 'Trắng nhiều hơn', 'Lục rõ hơn')),
 (404, 'Lục dịch', 'dùng nguyên Chưởng Thiên Bình đã duyệt, giọt nước trắng pha xanh lá', 'luc_dich', ('Bình nghiêng rót, giọt xanh lá pha trắng', 'Bình nghiêng rót, giọt trắng phớt xanh', 'Bình dựng, giọt bên cạnh')),
 (408, 'Nguyệt Quang Thạch', 'khung 41 tô màu, ánh trắng hòa nhã (ch.194)', 'nguyet_quang', ('Trắng xám', 'Trắng ngà', 'Trắng xanh')),
 (409, 'Canh Tinh', 'khung 41 tô màu vàng (ch.664)', 'canh_tinh', ('Vàng vừa', 'Vàng sáng', 'Vàng đậm')),
 (411, 'Linh Chúc Quả', 'quả đỏ, lá xanh. Đã đọc lại: "trên nhỏ dưới to, trên đỉnh lóe ra hồng quang" là tả đỉnh của từng quả, không phải đỉnh cây (ch.798)', 'linh_chuc', ('Đúng khung 37', 'Trên nhỏ dưới to', 'Trên nhỏ dưới to, thon như nến')),
 (413, 'Dưỡng Hồn Mộc', 'đổi sang màu gỗ tối', 'duong_hon', ('Nâu tối', 'Nâu vừa', 'Nâu đen')),
 (414, 'Cửu Khúc Linh Sâm', 'thân trắng', 'linh_sam', ('Trắng tinh', 'Trắng ngà', 'Trắng ánh lam')),
 (415, 'Nghê Thường Thảo', 'khung 35 tô lại màu. Ánh trắng mờ rực rỡ, đổi màu theo nơi mọc (ch.389)', 'nghe_thuong', ('Hồng và lam', 'Vàng và lục', 'Tím và lam')),
 (416, 'Kim Lôi Trúc', 'hai thân mảnh dài, chụm gốc, nghiêng nhẹ sang hai bên, lá thon dài', 'kim_loi_truc', ('Mảnh vừa', 'Mảnh nhất, nghiêng hơn', 'Dày hơn, ít nghiêng')),
 (417, 'Kiền Lam Băng Diễm', 'bỏ bớt lớp nhân, ngoài xanh hơi đậm, trong xanh da trời nhạt', 'kien_lam', ('Vừa', 'Đậm hơn', 'Nhạt hơn'))]
KT = 'truyện không tả hình, '
MO_TA = [KT + 'màu vàng kim suy từ tên', KT + 'màu hồng phấn suy từ công dụng giữ dung nhan', 'luyện từ Chi Long Quả (ch.1464), ' + KT + 'màu cam đỏ là suy luận', 'tán là thuốc bột nên vẽ gói bột. Màu xanh nhạt suy từ chữ "thanh"',
 'bằng ngón cái, màu xanh biếc (ch.1032)', 'bình trắng ngà chạm hoa văn cổ, có ba chữ cổ (ch.1293). Chữ là nét giả, màu viên đan là suy luận', 'ánh vàng rực rỡ (ch.2423), ngoài có ánh bạc và tia màu ngà bay quanh (dữ liệu trích, ch.2332)', 'luyện từ Linh Chúc Quả (ch.724), màu đỏ suy theo quả',
 'ba viên đen nhánh bằng ngón cái (ch.1326)', KT + 'màu tím nhạt là suy luận', KT + 'màu trắng xanh băng suy từ tên và công dụng băng hàn (ch.900)', KT + 'màu lục ngả vàng là suy luận', 'màu phấn hồng (ch.19)',
 'phù triện màu bạc, hóa thành hai giáp sĩ giáp vàng (ch.1560, 1438). Mặt giáp giữa phù là tôi thêm để gợi giáp sĩ', 'màu thúy lục (ch.1283), vặn vẹo như vật sống (dữ liệu trích, ch.929)', 'màu vàng nhạt (ch.1020), phù văn phiêu động (ch.1076)', 'phù màu bạc, kín ngân khoa văn (ch.1706). Chữ là nét giả', 'giấy vàng (ch.56), vẽ bằng đan sa nên nét đỏ (ch.137)', 'khi thi triển hiện ra lầu các mờ ảo (ch.1838). Bản thân lá phù không tả, màu là suy luận',
 'giọt to bằng nắm tay (ch.625), bắn ra hai tia lam mảnh như tơ (dữ liệu trích, ch.625). Màu nước là suy luận', 'rượu chế từ Hồng La quả (ch.1693). Vò, chén và màu đỏ đều là suy luận', 'giọt chất lỏng màu bạc trông như hạt châu (ch.937). Màu bình là suy luận', 'một mặt vàng, một mặt bạc, đầy cổ văn, một góc bị vỡ (ch.1524). Vẽ hai mặt của cùng một lệnh', 'hai đạo quang hoa vàng và bạc hợp thành linh toa (ch.997)', 'bút lông màu vàng rực, thân kim tinh và ô thiết (ch.136). Đốt trúc suy từ tên']
assert len(MO_TA) == len(DS) == 25
_m = lambda f, cu=False: getattr((C3 if cu else B3) if f == 'ngu_phong_xa' else (C2 if cu else A), f)
CHON = [(n, t, mt, [(k, c, b(_m(f), k)) for k, c in zip('ABC', ct)]) for n, t, mt, f, ct in _ds]
CHON += [(501 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {**{n: b(_m(f, True)) for n, _, _, f, _ in _ds}, **{501 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
