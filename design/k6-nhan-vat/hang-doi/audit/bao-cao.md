# Audit hình vẽ cả bộ 585 người (2026-12-23)

Chạy tự động theo skill `pntt-ve-audit`. Kiểm máy bằng `hang-doi/kiem_ve.py --giong` (cờ ở `audit/co.json`, `co.md`). Có 8 worker Sonnet rà chương gốc cho 40 người bị cờ 🔴/🟠 (`audit/task-N.json` → `audit/kq-N.json`, prompt ở `audit/prompt.md`). Kiểm máy câu trích: chỉ 1 câu không khớp nguyên văn với chương, câu đó thuộc một người có kết luận "khớp", không phải sửa gì.
Mọi sửa nằm ở cuối `bang_them.py` (mục `# ---- audit 2026-12-23`). Các cờ đã rà mà là báo nhầm được ghi ở `audit/da-ra.json`, để `kiem_ve.py` bỏ qua ở lần chạy sau.

## Số liệu
- Lần đầu: 166 người bị cờ, trong đó 🔴 5 (QT7 ×3, QT9 ×2) và 🟠 36. Có 91 cặp giống < 8.
- Sau sửa: không còn cờ 🔴/🟠. Còn 119 người chỉ có cờ ⚪: QT9 là cặp 6–8, QT18.2b là họ hàng có màu tóc lệch nhau. Không còn cặp nào < 6, cặp thấp nhất là 6.1.
- Đã sửa 44 người. Có 11 dòng chờ user chốt (`hang-doi/can-chot.md`).

## Đã sửa
| Quy tắc | Người | Sửa | Nguồn |
|---|---|---|---|
| QT7 mặt trẻ con | Kim Duyệt, Diệp Dĩnh, Ngao Thanh (bỏ ba chỏm), Thuyên nhi (tạm, chờ chốt) | mặt thiếu nữ/người lớn | ch. 1777, 1292, 1374, 1212 |
| QT5 mắt trắng/nanh | Chỉ Thủy, Bích Ảnh, Huyết Nhiên, Hắc Lân, Oa oa, Chi tiên, Vô Cấu lão tổ, Huyết Thị (mắt đỏ theo ch. 303), Hoàng Thạch Công, Mộc Thụy | mắt sắc, bỏ nanh | ch. 2005, 2330, 2259, 1690, 1598, 2341, 302–303, 1241, 1310 |
| QT5 (lọc lần 2, 3) | Thiết La, Càn lão ma, Ngân Cương Tử, Ác Hỏa đầu đà, Hắc Hùng, Vương quản gia, Ô Ích, Khôn Vô Cực, Lãnh Hàn | mắt sắc / miệng méo | nguồn từng người |
| QT4 quang/khói | Mã Lương, Thủy Mị, Mộc Linh Anh | bỏ quang/khói | ch. 2412, 1237, 1133 |
| QT6 tóc lão giả | Thiên Phong chân quân, Chiêu Tiều, Việt Liên Thiên | tóc hoa râm | ch. 884, 554, 2024 |
| QT6 râu tự thêm | Vương Thiên Cổ, Hoàng Nguyên Tử, Tần tiên sư, Ngô Minh Thụy, Hắc Hùng, Hác Viễn Thiên, Vương Thiết Thương, Cam Trì, Lý Trung Khiêm, Triệu Thống lĩnh, Phạm bàn tử, Điền Hưng, Thiết thống lĩnh, Vạn Phong | bỏ râu | nguồn không tả râu |
| QT0.1 chi tiết đã tả | Lãnh Hàn | đôi sừng (trước chỉ vẽ 1) | ch. 1659 |
| QT9 giống | Lãnh (đạo bào vàng đất, tóc tết), Thiên Phong chân quân (tóc tết + búi), Vương Tuyệt Sở (tóc tết) | tách bằng chi tiết suy đoán | – |
| QT13 phụ kiện | Mộc Thụy | bỏ trâm lơ lửng trên đầu trọc | – |

## Báo nhầm (đã rà, giữ nguyên)
22 cờ, xem lý do trong `audit/da-ra.json`. Ví dụ: tóc bạc của Tiểu Hắc thật ra là câu tả lão chủ tiệm (ch. 219), áo tím của Đồng Cảnh là câu tả người cha (ch. 285), mắt trắng của Cam Lâm có tả trong truyện (ch. 1084).

## Lá chữ ký (QT14)
Đếm được 586 lá cho 585 người. Lá thừa là của Thi Tiêu: `tay_cut` vẽ lại đai, nên có hai lá chồng đúng một chỗ và nhìn vẫn như một lá. Không phải lỗi.

## Chưa làm, ghi lại
- 86 cặp giống 6–8 chưa xem hết bằng mắt. Mới soi 10 cặp thấp nhất và chỉ tách cặp Vương Tuyệt Sở.
- Phép kiểm màu áo/tóc (QT0.1) dùng regex trên `nguon-luot-lon.md`, chỉ bắt được câu có dạng "áo/bào + màu" hoặc "tóc + màu". Màu tả theo kiểu khác có thể bị lọt.
- Khung A (36 người) không có dòng nguồn trong `nguon-luot-lon.md`, nên phép kiểm màu không chạy được cho nhóm này.

## User chốt (2026-12-23, cùng ngày)
- Áp dụng: Bích Ảnh vẽ bản thể là lão tăng áo bào tro; Hắc Lân trả lại ánh mắt yêu tộc; Mặc Thải Hoàn vẽ thiếu phụ tú lệ, áo xanh ngọc rất nhạt gần trắng, tóc theo Tử Linh, tách khỏi Vân Lộ lão ma; Kim Hoa lão tổ thêm kim quang nhạt.
- Giữ nguyên: lửa lam của Huyền Cốt (ngoại lệ user), tóc xanh của Hoa Thạch, áo Việt hoàng, áo Húc Thiên, tóc Linh Long, Hoa tiên tử là 2 người khác nhau, Thuyên nhi là thiếu nữ.
- Hợp Hoan lão ma: bỏ râu tự thêm. Chuyện ngoại hình "ái nam ái nữ" mâu thuẫn với truyện (truyện tả hắc bào đại hán; người âm nhu là Vân Lộ lão ma), nên đã đưa vào can-chot.md.
- Thiết La: áo/giáp đổi sang nâu sẫm để tách khỏi Tiểu Ngạc (cặp này xuống 6.0 sau khi bỏ nanh).
- Quy tắc mới: QT21–24 trong quy-tac.md. Kế hoạch kiểm ngoại hình DB: docs/ke-hoach-kiem-ngoai-hinh.md (G-118).
