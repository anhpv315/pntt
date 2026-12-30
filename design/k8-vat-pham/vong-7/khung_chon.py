"""Vòng 7: Kim Cương Tráo và 18 món hạng B lô 2a, trên trang chon_server.py."""
import hang_a as H
from hang_b1 import DS
from khung_vat import bat
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng B lô 1', 'Nội dung', 'Khung gốc, để so'
MO_TA = ['đỏ như máu, trong thân có tia hắc khí di chuyển (ch.815)', 'tiểu kiếm xanh dài một tấc, lưu quang lấp lánh (ch.339), khắc hai chữ cổ Lục hoàng. Hai chữ vẽ bằng nét giả',
 'thanh vàng nhỏ, phóng ra cả bộ (ch.1120, 1248). Vẽ ba thanh thay cả bộ', 'kiếm quang vàng đậm (ch.1021), chuyên khắc yêu ma (ch.994). Màu đồng cổ của thân là suy luận',
 'một mẫu nhận điều khiển bảy tử nhận, hóa kim mang (ch.198)', 'đoản nhận đỏ tươi như máu, huyết vụ nhàn nhạt bao quanh (ch.1006)',
 'trượng màu vàng đất, hoàng quang, Phật quang bảy màu (ch.1033, 1066)', 'tinh thạch đen như mực, cỡ ngón cái (ch.843), hai khỏa tản hắc khí (ch.920). Không phải mũi khoan nên dùng khung 41',
 'hồng quang, tên kim lôi trúc có ánh chớp (ch.1011), xích diễm bao quanh (ch.1063)', 'châu trong suốt như tuyết (ch.858), tỏa hàn vụ', 'viên cầu đỏ đậm (ch.1180), hai viên một đỏ một đen, có tia sáng chớp động (ch.1228)',
 'hạt màu lam bé như viên thuốc, ngưng luyện từ lôi điện (ch.162)', 'nhiều tiểu ngọc châu khác màu, có phù văn bạc (ch.1278)', 'kim châu (ch.884), bề ngoài tầm thường nên phát quang rất nhẹ',
 'truyện không tả hình, chỉ nói luyện từ ma hạch Cổ Ma, chứa ma khí (ch.1768). Màu tím đen là suy luận', 'năm vòng đồng khóa cổ và tay chân (ch.479), hợp thành vòng nhiều màu (ch.545)',
 'chiếc nhẫn đen (ch.705), có ký hiệu chớp động (ch.978). Đây là âm hoàn', 'tấm gương nhỏ (ch.266), phát thanh quang (ch.200). Vành bát quái là của khung']
b = lambda f, *a: lambda m: f(*a)
CHON = [(7, 'Kim Cương Tráo', 'xá lợi đặt đúng đỉnh theo không gian 3D, màu vàng nhạt, bát nông hơn', [('A', 'Hai đường chỉ', b(H.kim_cuong, 'A')), ('B', 'Đài sen quanh xá lợi', b(H.kim_cuong, 'B')), ('C', 'Vành ngọc nhỏ', b(H.kim_cuong, 'C'))])]
CHON += [(101 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {7: bat, **{101 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
