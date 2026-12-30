"""Vòng 10: 6 món lô 2b sửa lại và 13 món hạng B lô 2c, trên trang chon_server.py."""
import importlib.util, pathlib
import hang_b2 as B
from hang_b3 import DS
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng B lô 3', 'Nội dung', 'Khung gốc hoặc bản trước'
_s = importlib.util.spec_from_file_location('b2_cu', pathlib.Path(__file__).parent / 'vong-9/hang_b2.py'); CUB = importlib.util.module_from_spec(_s); _s.loader.exec_module(CUB)
MO_TA = ['tiểu thuẫn ngân quang lóng lánh, tỏa bạch quang bao trùm (ch.990). Núm và đinh là của khung', 'bề mặt trơn nhẵn, bạch quang chói mắt (ch.303), nên bỏ núm và không vẽ vảy dù tên có chữ Lân', 'thuẫn màu lam (ch.739), hóa tầng hào quang màu lam (ch.864). Quang ảnh thuẫn lớn vẽ phía sau', 'áo choàng đỏ máu, khoác lên hóa hào quang đỏ như sao chổi (ch.486, 670). Nút cài là suy luận', 'nội giáp màu đen, có một ít lân phiến trắng (ch.455). Dáng không tay là suy luận', 'trường bào hai màu kim ngân, đầy lôi điện phù văn (ch.1279), điện hồ xanh trắng (ch.1469). Chia nửa vàng nửa bạc là suy luận', 'xe vuông trắng tinh, không bánh, không thú kéo, hai cánh gỗ đỏ đậm có phù văn ngũ sắc (ch.670). Mái xe là suy luận', 'thuyền phát ra kim sắc rực rỡ (ch.1284). Dáng thuyền và khoang theo khung', 'vòng tròn đen nhánh, hiện nhiều điểm sáng bên trong (ch.1020), hình cái đĩa (ch.2203). Tinh quang vàng ở tâm lấy từ dữ liệu trích sẵn', 'pháp trận khắc phù văn trên đất (ch.483), màu trắng, bạch quang (ch.991, 1284). Đài tám cạnh theo khung', 'một bộ trận kỳ cùng trận bàn (ch.271). Năm cờ năm màu ngũ hành là suy luận từ tên', 'kiếm quang hóa kim ti (ch.799). Quang cầu vàng và 36 phi kiếm lấy từ dữ liệu trích sẵn, vẽ 12 thanh', 'khăn đen, tế ra hóa vật bán trong suốt, chụp xuống thì ẩn hình (ch.1483, 1484)']
b = lambda f, *a: lambda m: f(*a)
_ds = [(204, 'Hỗn Nguyên Bát', 'đọc lại truyện: đây là pháp bảo hình tròn màu vàng đất, đạp dưới chân để bay (ch.377), chém ra ánh sáng hình lưỡi liềm (ch.390), không phải bát ăn. Dáng chũm chọe là suy luận', 'hon_nguyen_bat', ('Chũm chọe', 'Đĩa tròn lòng nông', 'Chũm chọe và quang nhận lưỡi liềm')),
 (205, 'Tụ Hồn Bát', 'hồn phách bay lên từ miệng bát (ch.334: chứa hơn trăm hồn phách)', 'tu_hon_bat', ('Đuôi cuộn', 'Đuôi tách hai dải', 'Đuôi khói dài')),
 (209, 'Âm La Phiên', 'đuôi quỷ thuôn liền thân, hướng về mặt phiên như đang bay ra', 'am_la', ('Đuôi cuộn', 'Đuôi tách hai dải', 'Đuôi khói dài')),
 (211, 'Thanh Giao Kỳ', 'vẽ lại giao long: có bờm, sừng, vây lưng, nanh, móng (ch.166: nhe nanh múa vuốt)', 'thanh_giao', ('Uốn chữ S, đầu ở trên', 'Cuộn vòng tròn', 'Lao xuống')),
 (212, 'Phạm Thánh Chân Phiến', 'mảnh đồng elip dài, cạnh nham nhở nhẹ, ba đầu liền một cổ với thân', 'pham_thanh', ('Elip dọc, hình nổi', 'Elip ngang', 'Elip dọc, hình khắc chìm')),
 (214, 'Vạn Kiếm Đồ', 'kiếm bay ngang, vẽ thưa', 'van_kiem', ('Ba kiếm', 'Năm kiếm', 'Hai kiếm lớn'))]
CHON = [(n, t, mt, [(k, c, b(getattr(B, f), k)) for k, c in zip('ABC', ct)]) for n, t, mt, f, ct in _ds]
CHON += [(301 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {**{n: b(getattr(CUB, f)) for n, _, _, f, _ in _ds}, **{301 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
