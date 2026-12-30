# Khung dáng bảo vật (K8)

date: 2026-12-29
state: IN_PROGRESS
commit: -

## Mục tiêu
Phần vật phẩm: dựng khung dáng trước; chi tiết vẽ theo mô tả chương gốc và theo người dùng vật; sau đó mới bù ngoại hình và vẽ.

## Phát hiện
- Vật phẩm không ẩn, không generic: 3.703; có ngoại hình 292; thiếu & nhắc ≥ 2 lô 194 (181 món từng rà trả rỗng, không đáng tin: vd Ma Tủy Phi Đao có tả).
- Nhóm vũ khí/pháp bảo/trang bị nhắc ≥ 3 lô: 130 món (30 chưa có, 44 mô tả < 100 ký tự).

## Quyết định (user chốt khi duyệt khung)
- Thương, xoa, kích là 3 khung; thước = xích, trượng riêng; cung và tên đặt cạnh nhau trong một khung.
- Hoàn là nhẫn bản to; luân có tay cầm chữ S trong vành; kính là gương bát quái không tay cầm.
- Đèn hoa sen một lớp cánh (hai lớp rối mắt); kỳ đuôi nhọn treo giữa cột, lộ chân cột; lô đỉnh ba chân choãi, quai cong; giáp/y dùng áo bào; trận pháp là trận kỳ trên bàn bát quái.
- Ấn (chốt 2026-12-30): núm nghê, dùng đầu Lân của bộ linh thú (`lan()` trong k7-linh-thu/dot2.py) có sừng, thân quay thẳng; thân, chân, đế liền một khối; mõm rộng nằm thấp, cánh mũi gồ hai bên, không tô vàng mũi. Chuyên (gạch) tách khung riêng.
- Nguyên tắc: chọn nét đặc trưng rồi giữ lại, bỏ chi tiết phụ gây rối mắt.
- User duyệt cả bảng 33 khung (2026-12-30). Vòng cuối: cung tiễn đặt chéo, mảnh, dài; nhẫn hai đường lượn sóng; gạch nằm ngang, chữ ở mặt trên; chuông một chùm nhỏ; kỳ chỉ có cán, một đường viền trong; quyển trục có thanh cuộn hai bên.
- Mảng tối chỉ dùng cho vật có khối cong hoặc mặt gấp; vật phẳng (kỳ, quạt, thước, gương, thuẫn, áo) tô một màu.

## Đề xuất chưa được chốt
- Mô tả chương gốc thắng chủ nhân (chủ nhân chỉ quyết hiệu ứng và chỗ truyện không tả); vật đổi chủ thì hình theo mốc chương.

## Thay đổi quan trọng
- `design/k8-vat-pham/khung_vat.py` → `khung.png` (33 khung), `an-nghe.png` (ấn phóng to), `thu-bien-the.png` (ví dụ biến thể, màu chưa tra chương).
