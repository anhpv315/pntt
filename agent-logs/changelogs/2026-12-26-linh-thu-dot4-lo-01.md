# Linh thú đợt 4: lô 4-01 (rồng)

date: 2026-12-26
state: PAUSED
commit: 6485e9b

## Mục tiêu
Vẽ lô 4-01 (19 mục rồng, giao, long mã) theo ke-hoach-dot4.md bằng skill pntt-linh-thu; sửa theo góp ý user.

## Phát hiện
- Vài mục không phải rồng: Hắc Giáp Thiên Long Thù là nhện, cự kình là cá voi, Thử Liệt là thú ba đầu, Hỏa Long trùng là sâu.
- Hắc Nghê và Hắc Nghê Thú cùng một loài, dùng chung một hình; Chân Long Thiên Phượng và mười hai dị thú là mục gộp.
- Sinh dáng xúc tu bằng công thức ngẫu nhiên cho kết quả giống nhau hoặc rối; user phải gửi ảnh mẫu.

## Quyết định
- 17 ô cho 19 mục; trấn tông tam thú để sau (cần song đầu yêu sư lô 4-48, bọ cạp đỏ lô 4-11).
- Aura lửa: một ngọn lửa lớn màu nhạt phía sau bao thân (`aura_ngon()`), không rải lưỡi lửa.
- Ảnh gộp hai con đặt so le chéo; thú nhiều đầu thì đầu gắn vai, không cổ.
- Không tự commit/push; chỉ khi user yêu cầu (memory `khong-tu-commit`).

## Thay đổi quan trọng
- `design/k7-linh-thu/dot4.py` (mới): hàm vẽ 17 ô; tiện ích `thuon()`, `thuon_pts()`, `lien_khoi()` (kẻ viền trước, tô sau), `aura_ngon()`, `dau_rong()`/`thu_dau_rong()` (đầu rồng mẫu trên thân khung 01).
- `duyet-dot4-01.md`: phiếu và trạng thái duyệt từng ô qua 5 vòng sửa.
- SKILL.md pntt-linh-thu: thêm bài học lô 4-01; bỏ dòng "mỗi lô commit + push ngay".
