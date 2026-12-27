# Audit linh thú đợt 4 (2026-12-28)

Phạm vi: 51 lô, 593 con. Cách làm: `ke-hoach-audit.md`.

## Kết quả
| Tầng | Đã làm | Kết quả |
|---|---|---|
| 1. Máy | `audit4.py` cả 51 lô | 51 lô đạt |
| 2. Mắt | Soi bảng từng lô khi vẽ, trước khi chốt | Sửa trong lô |
| 3. Rà chéo | Đo độ giống mọi cặp trong đợt và với 128 hình đã lên web; mở xem 72 cặp giống nhất trong đợt, 48 cặp giống nhất với web | Sửa 1 con, ẩn 2 mục trùng |

Giới hạn: tầng 3 chỉ mở lại các cặp giống nhau nhất, không soi lại phóng to cả 593 con lần nữa. Truyện không tả hình thì audit không chứng minh được hình đúng.

## Đã sửa
- **Ghi chú của 29 con** (4-01 đến 4-19): câu trích lược bớt chữ hoặc sửa chính tả mà vẫn để trong ngoặc kép, đã bỏ ngoặc. Lô 4-01 ghi số file thay vì số thứ tự đọc; đã đổi. Hình của các con này không sai, không phải vẽ lại.
- **Tam Mục Yêu Thú** (4-48): màu tím tự chọn gần giống ma thú hổ (4-39); đổi sang xanh rêu xám.
- **x01231 Hắc Nghê Thú**: ẩn, cùng con với x01227 Hắc Nghê (4-01).
- **x01082 xác Minh Trùng mặt người**: ẩn, cùng loài với x01081 Nhân Diện Trùng (4-20). Hình 4-14 user đã góp ý vẫn dùng: Nhân Diện Trùng dựng trên chính dáng đó, thêm hai côn.

## Giống nhau nhưng giữ
- Tam nhãn ám thú (4-50) và ám thú x00196: cùng loài khác cấp, truyện chỉ tả khác ở mắt thứ ba.
- Phó Thốn Điệu (4-20) và lê thú (4-24): cùng dùng hình bóng không xác định vì truyện không tả gì.
- Các nhóm chung khung, khác nhau ở nét truyện tả: chim đen (sừng, ba chân, mỏ, mào), bọ cạp (màu, cánh, ngòi), cá voi (số mắt, tia sét, dây kéo), khôi lỗi người (mũ, vũ khí), giao và mãng (màu, sừng).

## Chờ user chốt
- Các con vẽ theo tên hoặc suy luận: danh sách theo từng đợt trong `agent-logs/changelogs/2026-12-26-linh-thu-dot4-lo-03-51.md`.
- Các mục đã ẩn vì trùng: lý do từng mục trong `ke-hoach-dot4.md`.
- Âm thú bốn mắt x00124 (đợt trước, đã duyệt): câu gốc có đôi cánh, hình không có (G-148).
