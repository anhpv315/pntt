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

## Bổ sung state_changes 50 lô tiếp theo (G-039)
- 50 lô seq 804-1082 (trừ 1089-1094 đã thử), prompt `tools/supplement_sc_prompt.md`, Sonnet, 3 đợt (11/20/19 agent). Sao lưu trước ở `data/extract_bak_g039b/` (chưa commit, có thể xoá sau khi duyệt).
- Đo độc lập: `state_changes` 469→1.268 (x2.7), mật độ 0.5-2.8 → 2.2-7.6 mục/10KB; audit 50/50 0 lỗi nghiêm trọng; 0 quote mới lệch; chỉ 1 mục cũ đổi `entity_type` (Ma hồn, lô 0816-0821, creature→character).
- Chi phí ~80-90 nghìn token/lô (~4,2 triệu cho 50 lô). Mức tăng cao ở lô thưa (x4-5), thấp ở lô dày (1015-1020 x1.4).
- Chưa đối chiếu nội dung từng mục mới với nguồn.

## Bổ sung state_changes 30 lô tiếp theo (G-039, đợt 2)
- 30 lô seq 1083-1252 (20 + 10 agent Sonnet), sao lưu ở `data/extract_bak_g039c/` (chưa commit). Prompt dặn thêm: xem đủ kết quả audit, kiểm `overrides.json`.
- Đo độc lập: 394→841 (x2.1), mật độ gốc 0.8-4.5 → 1.7-8.2 mục/10KB; audit 30/30 0 lỗi nghiêm trọng, 0 "enum lạ/khoá lạ/tham chiếu sai"; 0 mục cũ bị đổi; 0 quote mới lệch.
- Tổng đã bổ sung: 86 lô (6 thử + 50 + 30), 187 lô còn lại. Chi phí ~80-100 nghìn token/lô.
- Chưa đối chiếu nội dung từng mục mới với nguồn. Các điểm cần xem lại ghi ở G-040.

## Bổ sung state_changes 30 lô tiếp theo (G-039, đợt 3)
- 30 lô seq 1253-1442 (trừ 1385-1391 đã thử), 2 đợt agent (20 + 10), sao lưu ở `data/extract_bak_g039d` (untracked).
- Đo độc lập: 505→971 (x1.92); audit 30/30 0 lỗi nghiêm trọng; 0 mục cũ bị mất/đổi, 0 phần khác bị mất; 0 quote mới lệch; `skip_seq` (1808-1870, 2277/2278) không chạm dải này; không còn file tạm.
- Tổng đã bổ sung: 116 lô (6 thử + 50 + 30 + 30), 157 lô còn lại.

## Bổ sung state_changes 50 lô tiếp theo (G-039, đợt 4)
- 50 lô seq 1443-1749 (trừ 1544-1548 đã thử), chạy tối đa 20 agent đồng thời; sao lưu ở `data/extract_bak_g039e` (untracked). Từ lô 1572 prompt bắt buộc đọc trọn chương và quote ≤15 từ.
- Đo độc lập: 691→1.480 (x2.14); audit 50/50 0 lỗi nghiêm trọng; 0 mục cũ bị mất/đổi, 0 phần khác bị mất; 0 quote lệch; `skip_seq` (1808-2278) không chạm dải này; rút 5 quote >15 từ (1596-1600); không còn file tạm.
- Tổng đã bổ sung: 166 lô, 107 lô còn lại. Lô tăng ít: 1467-1473 (+7), 1578-1583 (+4).

## Bổ sung state_changes 107 lô còn lại (G-039, đợt 5)
- Phạm vi: seq 1750-2439 (119 lô trừ 3 lô thử), tối đa 20 agent đồng thời; sao lưu ở `data/extract_bak_g039f` (untracked). 12 lô nằm trong skip_seq 1808-1870 không sửa; 3 lô agent lỡ sửa (1813, 1834-1839, 1840-1845) đã hoàn lại từ sao lưu. Từ lô 1936 prompt ghi rõ skip_seq là dict khoá chuỗi seq.
- Đo độc lập: 107 lô đổi, 1.306→2.910 (x2.23); audit 107/107 0 lỗi nghiêm trọng, không có enum/khoá lạ/tham chiếu sai; 0 mục cũ bị mất/đổi, 0 phần khác bị mất; 0 quote mới lệch hoặc >15 từ; không mục mới nào ở chương skip_seq; entity_type chỉ character/creature/item/faction/location (hợp lệ); không còn file tạm. Sửa 1 mục inferred còn quote (2377-2381).
- Tổng đã bổ sung: 273/273 lô. Điểm cần xem lại ghi ở G-040 mục (9).



## Bổ sung: xử lý seq 2420 và quote seq 2312 (G-041)
- seq 2420 trùng 100% thân bài seq 2419 (chỉ khác tiêu đề) → thêm `skip_seq['2420']`; phần Trung mất khỏi nguồn, chỗ hở giữa 2419 và 2421 ghi nghi ngờ ở `boundary.ending_note` của `2417-2421.json`.
- seq 2312: sửa quote `trữ vật hoàn trắng` theo nguyên văn, chủ cũ ghi là suy diễn.

## Bổ sung: chạy lại 2 lô state_changes (G-042)
- 1467-1473: 29→46; 1578-1583: 15→33 (+1 item). Mục cũ giữ nguyên, 0 quote lệch. Sao lưu `data/extract_bak_g039g/`.

## pntt-audit chế độ A (G-043)
- 3 agent Sonnet kiểm 12 gap, 6 oversize, 2 dup_label; kết quả gộp vào `data/audit/verdicts.json` (kèm kết luận cũ). Phát hiện: 2 mất chương thật (in 2247, in 2285), 4 chương gộp lẻ, 1160≈13 và 1222≈5 chương gộp; 718/739 nghi gộp độ tin cậy thấp.

## pntt-audit chế độ B1 (G-044)
- 8 agent Sonnet nối sự kiện mở ở ranh giới cho 396 cặp lô; kết quả `data/audit/links.json` (319 merge, 102 cần soát). Chỉ đọc tóm tắt sự kiện.

## pntt-audit chế độ B2 (G-045)
- 5 agent Sonnet xác minh 173 cảnh báo (cảnh giới, chuỗi đổi chủ, chết rồi xuất hiện); `data/audit/conflicts.json`: 59 mục cần xử lý, còn lại báo động giả. Chưa sửa dữ liệu gốc.

## Sửa dữ liệu theo B2 (G-045)
- Sửa trực tiếp ~15 mục trong `data/extract/` (xoá/sửa mục sai), agent đọc chương thêm 4 owner và sửa/xoá 9 mục; sao lưu `data/extract_bak_b2/`; 0 quote lệch, 0 lỗi nghiêm trọng. Trùng tên/tách thực thể để Pha 2.
