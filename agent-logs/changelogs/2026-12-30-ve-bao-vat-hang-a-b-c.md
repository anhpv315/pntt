# Vẽ bảo vật K8: khung mới, hạng A, B và đầu hạng C

date: 2026-12-30
state: IN_PROGRESS
commit: -

## Mục tiêu
Phân loại vật phẩm theo độ phổ biến, bổ sung khung dáng còn thiếu, vẽ lần lượt hạng A, B, C và để user duyệt trên trang local.

## Quyết định (user)
- Không tự thêm hoa văn khi truyện không tả. Tra chương gốc trước, thiếu mới suy luận và phải nói rõ.
- Thân vật tô phẳng, hạn chế vệt bóng; aura quanh vật giữ rõ, không tràn ô, không đè lên nét.
- "Diễm" là quầng sáng nhòe dáng lửa, không vẽ ngọn lửa đặc. Sét mảnh, có nhánh, không chấm tròn ở gốc.
- Chắn phi kiếm là thanh thẳng ngắn, hai đầu bầu nhẹ (khung 01, áp cho mọi kiếm).
- Ưu tiên giữ khung gốc rồi tô màu; phù chỉ là lá phù với phù văn, không vẽ thêm hình; bỏ chi tiết rườm rà.
- Mẫu chưa đạt thì đưa tối thiểu 3 phương án trên trang local kèm ô góp ý.
- Bỏ khung 47 Linh khí (không phải đồ vật), để trống số.

## Phát hiện
- Tên gọi dễ gây vẽ sai: Phạm Thánh Chân Phiến là mảnh đồng, Hư Thiên tàn đồ là khăn gấm, Trấn Ma Tỏa là hộp gỗ, Kim Khuyết Ngọc Thư là trang rời, Tử Vân Đấu là lưới, Hỗn Nguyên Bát là pháp bảo tròn đạp dưới chân.
- Số chương trong DB có chỗ lệch số file; trong mã, "DB ch." là chi tiết chưa mở lại chương gốc.
- Mục nghi trùng hoặc không phải đồ vật: G-152, G-153, G-154.

## Thay đổi quan trọng
- `design/k8-vat-pham/`: `khung_moi.py` (khung 34-56), `hang_a.py`, `hang_a2.py`, `hang_b1.py` đến `hang_b5.py`, `hang_c1.py`; mỗi file sinh PNG và SVG cùng tên.
- `phan_loai.py` sinh `phan-loai.tsv` (3.703 món); `ke-hoach.md` là checklist các bước.
- `chon_server.py` + `khung_chon.py`: trang duyệt, lưu `chon-khung.json`; `vong-1/` đến `vong-13/` giữ góp ý và bản cũ từng vòng (`khung_chon.py` nạp bản cũ từ đây, không xoá).
