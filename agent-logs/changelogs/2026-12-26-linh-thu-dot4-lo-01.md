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


## Lô 4-02 (rắn, giao, 14 ô): vòng 1 vẽ xong, chờ duyệt
- `dot4.py`: `LO['4-02']`; hàm mới `ran_mau`, `tach_ran`, `ran_canh`, 13 con; tái dùng `D1.bach_tri` (Bạch tri trù), `DB.bong_khong_ro` (cự thú Âm La Tông, truyện không tả), `d.hoa_mang` viết lại với `aura_ngon` (Hoả Mãng).
- Chỉ có tên, màu tự chọn: Kim quang mãng, Hắc lân mãng, Kê quan giao (vàng nâu, mào gà đỏ thay sừng giữa), Hỏa mãng dị chủng (không vòng hoa văn như Hoả Mãng).
- khôi lỗi xà vệ: HUYET + neon, hai đầu rắn trên hai cổ từ vai, tay dưới giáo xanh, tay trên roi đen (cách chia 4 tay là suy đoán).

## Lô 4-02 vòng 2 (sau rà soát, G-146)
- Ẩn 5 mục (user ok): x00277, x00316, x00297, x00259 trùng hình đã có; x00383 tên chung. Ghi `loc4/sua-tay.json`, `data/audit/curate.json` (hidden 403), DB tại máy (`pha2_b16_curate.py hidden --write`), bỏ khỏi `dot4.json`, `ke-hoach-dot4.md`. Lô còn 9.
- Vẽ lại theo câu gốc: rắn cánh tím thành cặp so le; Sí Ác thân lửa, cánh lửa nhòe; Yêu Quan Xà mào nụ sen Thất Hà Liên ba màu; xà vệ giáp vảy đen, giáo ngắn, nhuyễn tiên móc câu + khí xám trắng, cổ ngắn; song vĩ hai đuôi tõe một chóp (`lien_khoi`); Phá Hồn xà đầu mũi giáo, sừng nhỏ, không vảy, quầng xanh đen, lơ lửng.
- Góp ý user: cánh phải gắn thân (`gan_canh()`: gốc cánh nằm trong cổ, chèn sau đuôi trước cổ); mào Kê quan giao dựng đứng.
- Linh cầm trắng vẽ lại trên khung 06 user vẽ (`G.doc('06')` đổi màu trắng tuyết), bỏ bản vẽ bằng mã `K.chim_xoe` (user 2026-12-26).
