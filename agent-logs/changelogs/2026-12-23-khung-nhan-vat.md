# Khung nhân vật chibi (hình tĩnh)

date: 2026-12-23
state: IN_PROGRESS
commit: cdde527

## Mục tiêu
Bộ nhân vật vẽ đơn giản, dùng chung một khung, khác nhau ở màu da, tóc, râu, áo. Làm hình tĩnh trước, chưa làm hình động.

## Phát hiện
- Hàn Lập: da hơi ngăm, thanh bào, tướng mạo bình thường (ch. 1035, 1712, 2179).
- Ngân Nguyệt: tóc bạc, da trắng (ch. 1020, 1962); từng ở trong thân bạch hồ (ch. 598–602), bản thể là Ngân Nguyệt Lang.
- Nam Cung Uyển: cung trang trắng như tuyết (ch. 1167).
- Man Hồ Tử: áo lam, râu vàng cong, bước nặng ngàn cân (ch. 426). Chưa thấy đoạn tả màu tóc.

## Quyết định
- User tạm chốt khung A (Búp bê); giữ mọi phương án B–G trong `ve_nhap.py`, C và F đủ 4 nhân vật trong `ve_nhan_vat.py`.
- Hàn Lập để tóc xoã. Nam và nữ đều vai xuôi (đã thử vai rộng và cầu vai, user không chọn, bảng thử đã xoá).
- Ngân Nguyệt có nét hồ ly: tai, ria, mắt xếch, đuôi, cổ lông trắng. Man Hồ Tử vóc lớn, râu tóc cùng màu vàng.
- Tay áo khung A: nét trong dừng ở nách, không kẻ lên vai; đai kín hai bên hông.

## Thay đổi quan trọng
- `design/k6-nhan-vat/ve_nhan_vat.py`: thêm nhân vật bằng cách khai báo trong `NV` (màu, kiểu tóc, râu, `vai` vóc lớn, `tran` tay trần, `ho` nét hồ ly) → `khung-a.svg`, `nhan-vat.svg`.
- Render PNG: `google-chrome --headless --screenshot`.
- Khung C, F chưa sửa phần tay và đai như khung A.
- Skill `pntt-ve` (`.claude/skills/pntt-ve/`): quy trình vẽ, `phieu.py` tra gốc gác từ DB (in số file chương, vì `ro` lệch `seq`), `render.sh`.
- `khung-a.svg` tự xuống hàng khi quá 4 người.
- Vẽ xong đợt 1 (8 người) trên khung A → `khung-a.svg/png` có 12 người. Thêm khoá `phu`, `mat`, `rau_kieu`, `co`. Vẽ xong chờ user góp ý.
- User góp ý đợt 1: Cực Âm bỏ tím, dùng lửa đen và hắc khí (ch. 400, 442, 463); Nguyên Dao đổi sang cung trang lục (ch. 1789), bỏ lửa quỷ; Khúc Hồn nón thấp; Băng Phượng thay đuôi (nhầm đuôi công) bằng cánh băng (ch. 1055, 1077). Quy tắc màu theo phe ghi ở skill.
- Theo ảnh phim user đưa: Cực Âm áo trùm xanh đậm, lửa xanh lá; vẽ thêm Huyền Cốt (thiếu niên, lửa xanh lam).
- User: hai người vẽ theo ảnh phim quá nhiều chi tiết → lược choàng vảy, khóa xương, khói, khuyên tai, giáp cổ. Ảnh phim chỉ lấy màu và dáng chính.
- Thêm khoá `co_ao` (8 kiểu cổ, chọn theo thân phận); Băng Phượng cánh một lớp, bỏ ngọc trán.
- User chọn Nguyên Dao áo đỏ, cổ chữ V (thay cung trang lục).
