# Rà soát toàn bộ kết quả Pha 1

date: 2026-12-17
state: IN_PROGRESS
commit: dcf9d68

## Mục tiêu
Rà 404 lô trích xuất trước Pha 2: lỗi từng lô, liên kết giữa các lô liền kề, đối chiếu với văn bản gốc; sửa những gì sửa được.

## Phát hiện
- Kiểm máy móc (`tools/audit_extract.py`): 0 lỗi nghiêm trọng; 3 lô lệch cột toàn bộ (2105-2109, 2348-2353, 2354-2359), vài lô lệch lẻ tẻ; khoá cũ (`continues_*`, `meth`, `win`); số in ghi thay `seq` ở 0798-0803, 1491-1496, 1621-1627, 2227-2231; 297 quote không khớp + 193 khớp mờ.
- Liên kết (`tools/audit_continuity.py`): cảnh giới Hàn Lập có 8 mục sai (gán nhầm thực thể, suy diễn sai, nhắc lại bị ghi như tiến giai, tu vi giả, cấp thần niệm ghi thành cảnh giới).
- Nguồn: khối lặp 63 chương seq 1808-1870 (G-036, `tools/find_dup_chapters.py`).
- Độ phủ: tên riêng đủ (`tools/audit_recall.py`), nhưng `state_changes` thiếu ở seq 0-799 (G-037).

## Quyết định
- Lỗi máy móc sửa bằng `tools/fix_extract.py` (log từng thay đổi ở `data/audit/fix_log.json`): quote thay bằng câu nguyên văn khi điểm ≥0.7, câu ≥4 từ và chứa ≥60% từ của quote; không đạt thì hạ `inferred`, quote cũ chuyển vào `note`. Quote lược bằng "..." mà từng đoạn đúng nguyên văn thì giữ.
- Chạy lại 3 lô lệch cột bằng Sonnet (lỗi định dạng, không phải lỗi hiểu truyện) với bước tự chạy `audit_extract.py`: 25/25, 33/33, 30/30 quote khớp.
- Giữ seq 1871-1951, bỏ 1808-1870 qua `skip_seq`.

## Thay đổi quan trọng
- 365 thay đổi trên ~157 lô (xem `fix_log.json`); xoá `data/extract/0001-0009_v2.json` (bản nháp cũ).
- Sau sửa: quote exact 7173→7398, khớp mờ 193→37, `state_changes` sai chương 31→0; cảnh giới tụt lùi của Hàn Lập 30→14 (còn lại là che giấu/phong ấn/tán Nguyên Anh, hợp lệ).
- `audit_continuity.py` lọc chương trong `skip_seq`.

## Bổ sung state_changes seq 1-799 (G-037)
- Prompt riêng `tools/supplement_sc_prompt.md`: chỉ thêm, không sửa mục cũ; quote nguyên văn tự kiểm; bỏ mục vụn; chạy `audit_extract.py` trước/sau.
- 119 lô, 5 đợt (10/20/30/30/29), Sonnet. Đợt 1 bị ngắt do giới hạn 5 giờ: khôi phục 2 lô ghi dở từ bản sao lưu rồi chạy lại.
- Kết quả: `state_changes` các đợt 75→420, 143→473, 211→804, 187→708, 213→699; mật độ seq 0-799 từ ~0.8 lên 2.75-3.2 mục/10KB. Mục cũ giữ nguyên (đối chiếu từng lô với bản sao lưu), 0 quote mới lệch.
- Đối chiếu nguồn ~40 mục mới: sửa/ghi chú seq 17 ("giả" sai), 250/287/278/729 (nhắc lại, hồi tưởng), 690 (ý định), xoá lại mục sai seq 610 (agent thêm lại mục đã xoá ở lượt rà soát).
- Sau cùng: 404/404 lô, 0 lỗi nghiêm trọng; quote exact 9619.

## Thử bổ sung phần sau truyện (G-039)
- 6 lô mật độ trung vị rải đều seq 800-2439: 70→183 mục, mật độ TB 1.35→3.52 (x2.6); mục cũ giữ nguyên, 0 quote lệch; 12 mục đối chiếu nguồn đều có trong văn bản (1 chưa chắc chủ: Huyết Độc seq 1389).
- Nguyên nhân chênh lệch (so 899 mục gốc với 2.388 mục bổ sung): lượt gốc phải điền 15 phần cùng lúc nên ghi `state_changes` tối thiểu; lượt bổ sung chỉ làm một việc, có danh sách mục cũ làm mốc; prompt bổ sung mở rộng phạm vi (location 13%→21%, cultivation 8%→14%, thực thể không tên 5%→15%). Lợi ích thực chất ước ~x2, phần còn lại là độ chi tiết.
- Chờ user quyết làm nốt 267 lô (~24 triệu token Sonnet).
