"""Vòng 8: 9 món hạng B lô 2a sửa theo góp ý vòng 7, trên trang chon_server.py."""
import importlib.util, pathlib
import hang_b1 as B
TIEU_DE, NHAN, CHU_CU = 'Duyệt lại 9 món hạng B', 'Đã sửa', 'Bản trước, để so'
_s = importlib.util.spec_from_file_location('b1_cu', pathlib.Path(__file__).parent / 'vong-7/hang_b1.py'); CUB = importlib.util.module_from_spec(_s); _s.loader.exec_module(CUB)
b = lambda f, *a: lambda m: f(*a)
_ds = [(103, 'Kim Sắc Tiểu Kiếm', 'thanh giữa ở phía trước, hai thanh bên nhỏ hơn', 'kim_kiem', ('Thanh giữa nhích lên trước', 'Hai thanh bên xòe quạt', 'Thanh giữa lớn hẳn')),
 (105, 'Kim nhận', 'mẫu nhận ở giữa tách rời, tử nhận màu tím. Truyện tả bảy tử nhận bay ra thành kim quang, kim mang (ch.183, 198), nên có thêm bản vàng để so', 'kim_nhan', ('Tím, xòe tròn', 'Vàng theo truyện', 'Tím, cùng hướng')),
 (107, 'Hàng Ma Trượng', 'bảy màu là các tia xen kẽ tỏa ra từ đầu trượng', 'hang_ma', ('Tia rộng', 'Tia mảnh dài ngắn', 'Ánh sáng nhòe')),
 (108, 'Ma Tủy Toản', 'khối tròn. Truyện: tinh thạch đen trong suốt, cỡ ngón cái (ch.843). Góp ý trước bị cụt ở chữ "có độ", nếu chưa đúng ý thì ghi thêm', 'ma_tuy_toan', ('Tròn cắt giác', 'Cầu trơn, có độ khối', 'Tròn, mặt vỡ lớn')),
 (109, 'Lôi Hỏa Cung', 'vẽ lại ánh lôi mảnh, sắc hơn, màu vàng của kim lôi trúc', 'loi_hoa_cung', ('Quanh thân tên', 'Phóng ra ngoài', 'Men theo tên')),
 (111, 'Diệt Tiên Châu', 'vẽ lại tia sét. Truyện: tia sáng chớp động ở mặt ngoài (ch.1228)', 'diet_tien', ('Trên mặt châu', 'Rời quanh châu', 'Cả hai')),
 (112, 'Thiên lôi tử', 'sét mảnh hơn, không dính vào hạt', 'thien_loi_tu', ('Tỏa ra ngoài', 'Phóng giữa các hạt', 'Vòng quanh hạt')),
 (116, 'Ngũ Hành Hoàn', 'mỗi vòng một màu: kim vàng, mộc xanh lá, thủy xanh dương, hỏa đỏ, thổ nâu', 'ngu_hanh', ('Rời, có mảng tối', 'Rời, màu phẳng', 'Năm vòng móc nhau')),
 (117, 'Lưỡng Nghi Hoàn', 'một cặp, một đen một trắng', 'luong_nghi', ('Xếp chéo', 'Đặt cạnh nhau', 'Chồng trên dưới'))]
CHON = [(n, t, mt, [(k, c, b(getattr(B, f), k)) for k, c in zip('ABC', ct)]) for n, t, mt, f, ct in _ds]
CU = {n: b(getattr(CUB, f)) for n, _, _, f, _ in _ds}
GHI_CHU = {}
