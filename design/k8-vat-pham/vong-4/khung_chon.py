"""Vòng duyệt 14 món hạng A (hang_a.py) trên trang chon_server.py."""
from hang_a import DS, tan_nhan, ma_giap, TN_KIM, MG_DEN
TIEU_DE, NHAN = 'Duyệt bảo vật hạng A', 'Theo truyện'
MO_TA = [
 'dài nửa thước, tử quang, mất nửa trên, thân nửa trong suốt (ch.1562), nguyên hình màu tím (ch.1569). Khi kim thân của Hàn Lập cầm thì vàng kim (ch.1623, 1652, 1662). Chuôi là suy luận',
 'dài mấy tấc, trong suốt, đen như mực (ch.986), hào quang đen yếu ớt (ch.1061)',
 'thước bạc ngắn, đằng chuôi có một đám ngân khoa văn, phóng điện hồ bạc (ch.1660)',
 'hai màu vàng đỏ, khắc con sói sống động (ch.471), như ý đầu sói (ch.842). Đã thay đầu trượng của khung bằng đầu sói',
 'châu xám (ch.451), sau khi luyện hóa là châu đen (ch.481). Đế châu là của khung',
 'lôi châu Hàn Lập tự luyện màu xanh (ch.1430, 1432); có loại màu bạc (ch.1319). Tia sét là của khung. Dùng khung 46 thay khung 12',
 'bọt vàng chói sáng lơ lửng (ch.886), quang tráo vàng kim bao quanh người (ch.1187). Không dùng khung 21 vì khung đó là cái bát. Viên châu ở giữa là xá lợi cỡ ngón cái (ch.1160)',
 'năm ngọn núi dung hợp một thể (ch.2174). Có căn cứ: ngọn đen Nguyên Từ, ngọn xanh Thái Ất. Ba màu còn lại là suy luận',
 'phiên đen nhẻm (ch.848), lục quang lấp lóe (ch.754). Mặt phiên truyện không tả nên để trơn',
 'lá cờ đen thui, hắc mang (ch.1005), hóa thành vô số lốc xoáy đen (ch.1022)',
 'quạt lông bảy màu, hồng quang mờ (ch.1991), phù văn đỏ sậm (ch.1992)',
 'chiến giáp tím dữ tợn, gai nhọn ở vai và gối, hoa văn đen (ch.1519); sau khi sửa chữa hiện màu đen (ch.1652). Khung 31 là áo bào nên phải dựng dáng giáp mới',
 'thuyền nhỏ trắng xinh xắn, lớn lên thành thuyền độc mộc (ch.225), trắng sáng như ngọc (ch.291). Đã bỏ khoang lầu của khung',
 'thuyền đen lớn như tòa núi (ch.2332), phù văn đen tuôn quanh thân (ch.2333). Thuyền có nhiều tầng (ch.2252, 2295) nên vẽ khoang hai tầng',
]
CHON = [(i + 1, t, MO_TA[i], [('A', 'Bản vẽ. Bấm chọn nếu đạt', lambda m, f=f: f())]) for i, (_, _, t, f) in enumerate(DS)]
CU = {i + 1: f for i, (_, f, _, _) in enumerate(DS)}
CHU_CU = 'Khung gốc, để so'
GHI_CHU = {}
CHON[0][3][:] = [('A', 'Màu tím, nguyên hình', lambda m: tan_nhan()), ('B', 'Màu vàng kim, khi kim thân cầm', lambda m: tan_nhan(TN_KIM))]
CHON[11][3][:] = [('A', 'Màu tím, lúc mới có', lambda m: ma_giap()), ('B', 'Màu đen, sau khi sửa chữa', lambda m: ma_giap(MG_DEN))]
