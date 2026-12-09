# Ghi chú từ agent trích xuất (để dùng khi chạy pntt-audit)
- seq 262 (in "Chương 263: Chiến huống", 28KB): có vẻ gộp chương 263 và 264; không có tiêu đề "Chương 264". (lô 0260-0264)
- Tên viết không nhất quán trong nguồn (lô 0260-0264): Từ Hưng/Dư Hưng, Lữ/Lỗ Thiên Mông, Trung/Chung Ngô, Yểm Nguyệt/Nguyện/Nguyêt. Đã ghi thành alias; cần hợp nhất ở Pha 2.
- Lô 0293-0299: seq 297 nguồn mâu thuẫn "Tứ muội" ở lại thành vs các chỗ khác "Tam muội" (chưa kiểm chứng).
- Lô 0279-0285: nguồn viết lệch "Mặc Phương Vũ/Phượng Vũ/Phong Vũ", agent gộp thành "Mặc Phượng Vũ" (cần xác nhận ở Pha 2).
- Lô 0254-0259: "Điền mỗ" (nam tử diễm lệ) và "Điền Bất Khuyết" (Hợp Hoan Tông) được ghi là hai mục riêng, chưa rõ cùng người hay không.
- Lô 0335-0341: "Bạch Tri chu" và "Huyết Ngọc tri chu" ghi thành hai sinh vật riêng nhưng truyện nói cùng một loài (hợp nhất ở Pha 2). Khúc Hồn là thân cương thi; nguyên thần Ngự Linh tông bên trong chưa có tên riêng.
- Lô 0321-0327: seq 322/323 cùng in "Chương 324" (hai chương thật), không có "Chương 325" trong nguồn (trùng điểm gap đã biết).
- PHÁT HIỆN (2026-11-17, từ lô 0429-0430): script chia chương bỏ sót 5 tiêu đề gõ sai ("Chưong 404/434", "Ch428", "Chuơng 505", "Chươmg 1330"), gộp hai chương nguồn vào một file ở seq 401, 424, 429, 499, 1270. Chi tiết ở data/audit/overrides.json mục merged_chapters. Chương nguồn thật sự thiếu còn lại cần rà soát: 25, 264, 325, 746, 1545, 1877, 2061, 2247...
- Sửa phát hiện trước: seq 1270 gộp 4 chương (in 1277 + ba tiêu đề gõ sai in 1330/1331/1332, nội dung khác seq 1323-1325 cùng số in). Chi tiết ở overrides.json mục merged_chapters.
- Nguồn có dòng đầu trang lặp "Quyển N: <tên quyển>" xen trong văn bản các chương cuối (từ khoảng dòng nguồn 230876 đến hết; Quyển 10 'Ma Giới Chi Chiến', Quyển 11 'Chân Tiên Giáng Thế/Hàng Lâm'): dùng làm nhãn quyển cho chia giai đoạn ở Pha 2, và là nhiễu cần lọc khỏi văn bản.
- Lô 0581-0584: nguồn mâu thuẫn vị trí "Khê Quốc" (seq 581: đông bắc Thiên Nam; seq 582: tây bộ). "Cổ Kiếm Viện" (582) và "Cổ Kiếm Môn" (583, 584) có thể là cùng một nơi; "Tử Tinh" (582) là lỗi gõ của Tử Linh. seq 584 dài ~40KB chỉ có một tiêu đề (chương dài, chưa kiểm chứng có gộp không).
- Lô 0619-0623: seq 619 gọi "lão giả họ Hồ" ra lệnh cấm địa, trong khi người cầm đầu nhóm Kết Đan là "Phùng"; agent giữ nguyên và ghi chú nghi vấn ở mục "gian tế họ Hồ".
- Lô 0650-0656: seq 658 gọi Lữ Lạc là "thanh niên mặt dữ" rồi "trung niên họ Lữ"; agent coi là cùng một người nhưng truyện chưa nói thẳng (kiểm tra khi hợp nhất, đang là suy luận).
- Rà soát sau (tóm tắt chương hơi ngắn <130 ký tự): seq 77 (lô 0069-0078) và seq 441 (lô 0438-0444). Lô 0664-0669 lần đầu quá mỏng (1 state_change/6 chương), bản cũ ở data/extract_test/0664-0669_thin.json, đã chạy lại.


## Lô 0677-0785 (phiên 2026-12-08)
- seq 718: nguồn lẫn "Hoàng Long Sơn"/"Hỏa Long Sơn", "Âm thượng sư"/"Ấm thượng sư". Việc Lục đạo hữu chết chỉ do Mã lão giả báo miệng.
- seq 745-750: Nam Cung Uyển bị gọi "Nam Cung Nguyệt"/"Cung Uyển"; Mộ Phái Linh gọi "Mạc đạo hữu"; "Đại Canh Kiếm Trận (tiểu canh kiếm trận)"; "Nữ tử họ Nhạc" ghi chung với "vị đệ nhất nữ thượng sư Mộ Lan tộc" (seq 746) - cần xác nhận ở Pha 2.
- seq 762-767: "Vân thị huynh đệ" gán alias hai ma tu Ngự Linh Tông (suy đoán); nữ tử họ Tống (Lạc Vân Tông, gọi Hàn Lập sư thúc, seq 762) chưa có tên; tên "Trần Xảo Thiến" vs "Trần Xảo Thiên" lệch.
- seq 698-704: Lữ sư huynh bị gọi "Cổ tiền bối/Cổ sư huynh" (lỗi nguồn, đã vào aliases).
- seq 719-724: chương 723 có "Lâm Hiên" phát biểu trong đại điện Thiên Đạo Minh (nghi lỗi nguồn); "Trọng thần sư" đã gộp với Mộ Lan Thần sư.
- Mỏng: seq 728-730, 750 (tóm tắt <130 ký tự); seq 760 ngắn.
- Số in lệch seq: +6 (seq 677) đến +7 (seq 745-785); không nhảy số trong lô.
