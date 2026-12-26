# Linh thú đợt 4: lô 4-01 (rồng)

date: 2026-12-26
state: DONE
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

## Cập nhật (cùng ngày): tô màu trên SVG user vẽ
- Dị thú đầu cá và cự kình hải thú bỏ cách tự vẽ, chuyển sang tô màu lên SVG nét đen user gửi (`mau-user/rong_ran_net_den.svg`, `ky_lan_bien_net_den.svg`); giữ nguyên nét đen, chỉ thêm lớp màu dưới nét.
- `to_di_thu.py` -> `di-thu-dau-ca-mau.svg/png`: chi tiết như con cũ (vảy, bụng cổ, dải bụng đuôi theo đường cong A-C-B user chốt, nét cong đo tâm nét đen), xóa 2 gai cuối đuôi rồi vẽ lại nhỏ dần trong đường cong user chốt.
- `to_cu_kinh.py` -> `cu-kinh-mau.svg/png`: thân kỳ lân biển, mặt cự kình cũ (mắt vàng chanh, mày, miệng nhỏ), vảy nửa đầu, xúc tu phải sẫm, bụng dưới gần đuôi cùng màu bụng.
- Đã đưa 2 hình vào bảng `dot4-4-01` qua `cu_kinh_mau()`, `di_thu_mau()` trong `dot4.py` (bọc `ve()` của `to_*.py`, id có tiền tố); hàm cũ `cu_kinh`, `di_thu_dau_ca` còn trong file. User duyệt các ô còn lại, cho commit.

