# Linh thú: xếp lại phạm vi, vẽ đợt bù, đưa lên web
date: 2026-12-25
state: DONE
commit: aa6f368

## Mục tiêu
Xếp lại mục linh thú theo luật user chốt, vẽ phần còn thiếu, đưa hình đã duyệt lên web.

## Quyết định
- Đã có hình ở mục nhân vật thì là nhân vật; hình thái phép không phải linh thú; tên gọi chung tạm ẩn; truyện không tả hình vẫn vẽ; nhóm người vẽ hình đại diện cho tộc.
- Con lơ lửng không có bóng đất.
- Tử huyết khôi lỗi theo truyện (xám trắng), không ngả tím theo tên.

## Thay đổi quan trọng
- Ẩn 45 mục khỏi danh sách linh thú (`data/audit/curate.json`).
- `design/k7-linh-thu/dot_bu.py`: 19 mục bù + hình bóng không xác định, user đã duyệt.
- `tools/xuat_linh_thu.py` (`DOT_SAU`): thêm 83 hình, tổng 129; Mặc Giao, Chân Long, Thiên Long giữ bản cũ.
- Hình bóng không xác định chưa gắn vào web (chờ đợt 4).
