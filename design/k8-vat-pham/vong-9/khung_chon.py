"""Vòng 9: 2 món lô 2a sửa lại và 14 món hạng B lô 2b, trên trang chon_server.py."""
import khung_vat as K
from hang_b1 import hang_ma, ma_tuy_toan
from hang_b2 import DS
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật, hạng B lô 2', 'Nội dung', 'Khung gốc, để so'
MO_TA = ['tiểu đỉnh màu tím, trên đỉnh có tử văn (ch.1842, 1848), tầng ánh sáng tím (ch.2032). Chữ trên thân là nét giả', 'chuông nhỏ bằng đồng, thành chuông ẩn hiện vết máu nhạt (ch.62), phát ánh sáng trắng nhàn nhạt (ch.333). Tua dưới chuông là của khung', 'chuông bạc phóng lớn, thả sóng âm màu bạc (ch.718), ngân quang chói mắt (ch.560)', 'hoàng mang (ch.414), phi mang hình lưỡi liềm màu vàng (ch.390). Vệt lưỡi liềm vẽ sau bát', 'bát đen nhánh như mực (ch.326), chứa hồn phách, hắc vụ vờn quanh (ch.334)', 'hồ lô vàng nhạt cao một tấc, hoa văn trong suốt (ch.2411), cát óng ánh chui ra (ch.2304). Hình hoa văn là suy luận', 'hai tòa Cực Sơn (ch.2086), Nguyên Từ Cực Sơn đen nhánh, sáng màu tro (ch.2124). Màu tòa thứ hai là suy luận', 'ngọn núi nhỏ màu đen, dưới đáy khắc ba chữ vàng kim nhạt (ch.674). Nghiêng để thấy đáy, ba chữ là nét giả', 'phiên kỳ xanh nhạt (ch.989), ác quỷ và quỷ vụ bay ra (ch.986). Cả bộ 18 cây, vẽ một', 'phiên kỳ u tối, u quang bao phủ, trong mặt phiên đầy yêu xà, quỷ quái (ch.1053). Sắc tím lam là suy luận', 'cờ xanh lục, thêu giao long xanh nhe nanh múa vuốt (ch.166)', 'không phải quạt mà là mảnh đồng ghi công pháp (ch.532), khắc yêu thần ba đầu sáu tay, mắt trợn tròn, tay giơ lên trời (ch.679). Dáng mảnh vỡ là suy luận', 'không phải quyển trục mà là khăn gấm cũ ố vàng (ch.422). Nét bản đồ là suy luận từ tên', 'quyển trục in vô số phi kiếm vàng kim giống hệt nhau (ch.1693), kiếm quang vàng chói tuôn ra (ch.1846)']
b = lambda f, *a: lambda m: f(*a)
CHON = [(107, 'Hàng Ma Trượng', 'vùng tỏa rộng gần hết ô, trượng nhỏ lại', [(k, c, b(hang_ma, k)) for k, c in zip('ABC', ('Tia rộng', 'Tia mảnh dài ngắn', 'Ánh sáng nhòe'))]),
        (108, 'Ma Tủy Toản', 'theo mẫu B, hai viên cách nhau, tô phẳng, nét bóng ở góc trên bên trái', [(k, c, b(ma_tuy_toan, k)) for k, c in zip('ABC', ('Một nét cong', 'Nét cong và chấm nhỏ', 'Mảng bóng thon'))])]
CHON += [(201 + i, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', b(f))]) for i, (_, _, t, f) in enumerate(DS)]
CU = {107: K.truong, 108: K.chau, **{201 + i: f for i, (_, f, _, _) in enumerate(DS)}}
GHI_CHU = {}
