# Footer mới và chú thích cuối trang

date: 2026-12-23
state: DONE
commit: d5c6bb2

## Mục tiêu
Footer gọn, có tên đầy đủ và lời giới thiệu có cảm xúc; chú thích ra khỏi footer.

## Phát hiện
- Hai chú thích chung bị viết thẳng trong footer, sai quy ước user chốt 2026-12-20.
- HTML cache 1 ngày ở trình duyệt: sau deploy, người đã mở trang có thể còn thấy bản cũ tới 1 ngày (Ctrl+F5 để thấy ngay).

## Quyết định
- Chú thích: `**` ở đầu, mỗi ý 1 dòng, cuối main, không ở footer.
- Footer có "Bách Khoa Toàn Thư Phàm Nhân Tu Tiên" dưới logo; user bỏ câu "Một phàm nhân tư chất tầm thường…" vì thừa.
- Thanh trên cùng giữ "Bách Khoa Toàn Thư" (chưa có yêu cầu đổi).

## Thay đổi quan trọng
- `base.html`: block `notes` (chú thích riêng từng trang) và `notes_common` (chung; trang thông tin/lỗi để trống).
- `.page-note` cũ thay bằng `ul.page-notes`.
