# Bản nháp mục "Quyền riêng tư" (K4 → dùng cho trang K2)

Viết theo hiện trạng code sau K3 đợt 2 + K4 (2026-12-23). Khi làm trang K2, chép phần dưới đường kẻ vào template;
sửa code thu thập dữ liệu thì phải sửa cả bản này (nguồn: `web/guard.py::_log`, `deploy/monitor/`).

---

## Quyền riêng tư

PNTTWIKI không có tài khoản, không quảng cáo, không dùng công cụ theo dõi của bên thứ ba (không Google Analytics,
không pixel mạng xã hội). Tại hạ chỉ ghi lại những gì cần để giữ trang chạy ổn và biết phần nào được đạo hữu đọc nhiều.

**Cookie trang này đặt** (chỉ dùng cho chính trang này, không chia sẻ):

| Cookie | Để làm gì | Thời hạn |
|---|---|---|
| `doc_den` | Nhớ chương đạo hữu đã đọc đến, để ẩn nội dung phía sau (chống lộ nội dung) | 400 ngày |
| `theme` | Nhớ giao diện sáng "Ngọc giản" hoặc tối "Ma hoá" | 400 ngày |
| `vid` | Một mã ngẫu nhiên, không gắn với danh tính, dùng để chia hạn mức truy cập công bằng giữa những người dùng chung một mạng và để đếm số người đọc | 400 ngày |

**Nhật ký truy cập.** Mỗi lần tải trang, máy chủ ghi 1 dòng gồm: thời điểm, đường dẫn và tham số (ví dụ từ khoá
tìm kiếm), mã kết quả, thời gian xử lý, mốc `doc_den`, mã `vid`, loại trình duyệt (chỉ tên họ trình duyệt như
Chrome/Safari, có phải điện thoại hay không), và tên miền trang dẫn tới (nếu đạo hữu bấm liên kết từ trang khác).
**Địa chỉ IP không được lưu**: IP chỉ được băm một chiều cùng một khoá bí mật đổi mỗi ngày, nên không thể lần ngược
ra IP hay nối các ngày với nhau.

**Thời gian lưu.** Nhật ký chi tiết được giữ 30 ngày rồi xoá. Sau đó chỉ còn số liệu tổng hợp theo ngày (số lượt xem
mỗi trang, số người đọc, các từ khoá được ít nhất 2 người tìm trong ngày), không còn mã `vid` hay IP băm.

**Dùng vào việc gì.** Phát hiện lỗi và tình trạng quá tải, chặn máy cào dữ liệu, và biết nhân vật/mục nào được
quan tâm để ưu tiên bổ sung. Không bán, không trao đổi, không dùng để quảng cáo.

**Đạo hữu có thể** xoá cookie trong trình duyệt bất cứ lúc nào (trang vẫn dùng được, chỉ phải chọn lại chương đã
đọc đến), hoặc liên hệ qua email ở trang Liên hệ để hỏi thêm.
