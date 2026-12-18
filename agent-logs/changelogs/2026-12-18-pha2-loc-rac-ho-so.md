# Pha 2: lọc rác diễn đàn và nạp hồ sơ nhân vật

date: 2026-12-18
state: DONE
commit: 5d3894e

## Mục tiêu
Chuẩn bị dữ liệu cho web wiki: văn bản chương sạch cho tìm toàn văn (G-006, G-022) và trang nhân vật có mô tả (G-053).

## Phát hiện
- Ngoài các mẫu đã biết, còn 1.613 dòng ghi công/nguồn ("Nguồn: bachngocsach.com", "Nhóm dịch: …", "Dịch giả: …", "Biên: …", 132 mẫu khác nhau); đã xem hết phần đuôi, không bắt nhầm văn truyện.
- Cả 203 dòng đứng ngay trước dòng ngày giờ đăng bài đều là tên người đăng (Yến Linh Điêu, banhan, minh197930…).
- Mỗi mục nhân vật Pha 1 đều có ít nhất một trường hồ sơ → 6.671 dòng `character_profiles`.

## Quyết định
- Chỉ lọc khi nạp DB; file `data/chapters/*.txt` giữ nguyên (số dòng trong các gap cũ vẫn đúng).
- Hồ sơ lưu theo lô (`ro`), không gộp thành một mô tả: front-end hiện các mục có `ch` ≤ chương đang đọc, nên tránh lộ nội dung. Tổng hợp thành bài viết để cho lớp tổng hợp.

## Thay đổi quan trọng
- `tools/pha2_b1_db.py`: `clean_text()` lọc 2.736 dòng (ghi công 1.613, Quyển 552, ngày giờ 203 + người đăng 203, Tác giả 150, `:xx:` 14, Giới thiệu 1).
- `tools/pha2_b3_characters.py`: bảng `character_profiles(char_id, batch, name, ro, description, appearance, personality, origin, age_note, identity_hints)`.
- `tools/pha2_b7_export.py`: `characters.json` thêm `profile` (3.732 mục sau bỏ trùng, 1,5 MB).
- Đã chạy lại B1, B3, B4, B5, B6, B8, B7; id nhân vật/thực thể/quan hệ/state_changes không đổi (so md5), B6 0 lỗi.
