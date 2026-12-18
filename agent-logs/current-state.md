# Current State

<!-- STATUS:BEGIN -->
project: pntt
updated: 2026-12-18
branch: main
task: Nạp chương mất và bổ sung nguồn ngoài (in 2247, 2285, 2427, 2144, 15, 1229, 2223, 2225), ghi số gốc
state: DONE
stopped_at: Đã nạp, bổ sung và ghi goc_numbers; 407/407 lô, 0 lỗi nghiêm trọng; G-048 đóng; kế hoạch Pha 2 B0-B6 đã lập (mục bên dưới), chưa bắt đầu
next: -
blocker: -
changelog: agent-logs/changelogs/2026-12-18-insert-missing-chapters.md
<!-- STATUS:END -->

### 📋 2026-12-18 — Kế hoạch Pha 2 (chưa bắt đầu)
Quy mô vào: 3.785 tên nhân vật, 1.861 địa danh, 942 thế lực, 4.521 vật phẩm, 1.575 công pháp/thần thông, 1.487 sinh vật, 323 cảnh giới, 3.175 sự kiện, 10.946 state_changes, 3.495 quan hệ, 2.118 mạch truyện.
- [ ] B0 chuẩn bị: lọc `skip_seq`, gán `read_order` theo `inserted_chapters.after_seq` (2440 sau 2240, 2441 sau 2277, 2442 sau 2419), gắn số gốc từ `goc_map.json` → `data/pha2/chapters_ordered.json`.
- [ ] B1 SQLite `data/pntt.db`: bảng chapters + FTS5.
- [ ] B2 thang cảnh giới (323 tên → `rank`).
- [ ] B3 hợp nhất nhân vật: tự động chắc chắn (trùng chuẩn hoá, aliases) → chỉ báo (`identity_hints`, links/conflicts) → mơ hồ giữ nguyên; nhóm mơ hồ ⏸ chờ user chọn cách duyệt (tự duyệt / subagent Sonnet / chỉ gộp chắc chắn).
- [ ] B4 hợp nhất địa danh (cây parent), thế lực, vật phẩm, công pháp, sinh vật; chuẩn hoá Tử Sắc/Ngũ Sắc Khổng Tước; bản đồ Khấp Linh.
- [ ] B5 nạp relations, events (nối ranh giới lô), state_changes (giữ quote), plot_threads.
- [ ] B6 nghiệm thu: truy vấn mẫu, chống spoiler `read_order ≤ N`, cập nhật log.

### ✅ 2026-12-18 — Bổ sung nguồn ngoài: in 15, 1229, 2223, 2225 (+ số gốc)
- Ghi `goc_numbers` vào overrides.json; G-048 đóng. Pha 1 + bổ sung nguồn hoàn tất, sẵn sàng Pha 2.
- Nối phần thiếu chương in 15 (seq 15), chèn câu ở in 1229 (seq 1222), sửa in 2225, vá một phần in 2223 (còn cụt "Bảo Hoa liếc m"); lô 0010-0019 cập nhật; 407/407, 0 lỗi nghiêm trọng. Chưa commit.

### ✅ 2026-12-18 — Nạp chương mất 2247, 2285 và 2427
- Thêm 2026-12-18: seq 2442 (in 2427, after_seq 2419) nạp xong; không còn chương mất hoàn toàn. Còn có thể thiếu một câu ở chương in 1229 (seq 1222, dòng 299-301); nguồn user dùng số chương lệch (1228 của user = in 1182 của ta).
- Xong: `data/chapters/2440.txt` (in 2247, Tâm Tư Của Tử Linh) và `2441.txt` (in 2285, Cuộc chiến với Tu La Thù (4)); `overrides.json` → `inserted_chapters` (after_seq 2240 và 2277); thêm vào `index.json` và manifest; trích xuất 2 lô bằng Sonnet; `check_extract.py` 406/406, 0 lỗi.
- 2026-12-18: khôi phục chương in 2144 (seq 2138, từng chỉ có link ảnh) từ bản user dán; G-046 đóng. Còn nghi: chương in 1229 thiếu một câu, bản dán 2247/2285 có thể thiếu cuối; mục lục Việt/Trung xem G-047.
- Pha 2: thứ tự truyện của seq 2440 và 2441 lấy từ `inserted_chapters.after_seq`, không phải số seq.

### ✅ 2026-12-17 — Rà soát toàn bộ Pha 1
- Xong: kiểm máy móc, kiểm liên kết, sửa 365 mục, chạy lại 2105-2109/2348-2353/2354-2359, phát hiện và loại khối lặp seq 1808-1870 (G-036).
- Xong G-037: bổ sung state_changes 119 lô seq 1-799 (829→3104 mục).
- Bổ sung phần sau truyện (G-039): 6 lô thử (x2.6) + 50 lô seq 804-1082 (469→1.268, x2.7) + 30 lô seq 1083-1252 (394→841, x2.1) + 30 lô seq 1253-1442 (505→971, x1.92) + 50 lô seq 1443-1749 (691→1.480, x2.14); 0 lỗi nghiêm trọng. Đợt 5: 107 lô seq 1750-2439 (1.306→2.910, x2.23), 0 lỗi nghiêm trọng. Xong 273/273 lô.
- Xong 2026-12-17: G-041 (seq 2420 trùng 2419 → skip_seq; quote seq 2312 sửa theo nguyên văn).
- Xong 2026-12-17: G-042 (chạy lại 1467-1473, 1578-1583).
- Xong 2026-12-17: commit 6342b5a; pntt-audit chế độ A (G-043, data/audit/verdicts.json). B1 xong (G-044, links.json); B2 xong và đã sửa dữ liệu (G-045, conflicts.json). B3 để Pha 2.
- Việc kế (Pha 2, chưa bắt đầu): lọc `skip_seq` (G-036, 2278, 2420); tách thực thể trùng tên và chuẩn hoá tên (G-038, G-018, G-024, G-028, G-030, G-045); nối nhân vật B3; đọc `data/audit/links.json` (chỉ tin merge high) và `conflicts.json`; hai chỗ mất chương in 2247 và 2285 coi là thiếu thông tin (G-043); seq 718/739 nghi gộp, độ tin cậy thấp.

### ✅ 2026-12-17 — Pha 1 trích xuất (404/404 lô)
- Bước kế (chờ user chốt): bổ sung 2411-2416 (mật độ 8.3); chạy lại G-031/G-032 nếu cần; rồi `pntt-audit` chế độ A → B → Pha 2.
- 13 lô cuối 2371-2439 xong; 8 lô lệch nhiều đã chạy lại, 2 lô bổ sung độ phủ (G-034). Đợt 2256-2370 xong (20 lô). Đợt 2199-2255 xong (10 lô). Đợt 2110-2198 xong (15 lô). Đợt 1994-2109 xong (20 lô). Đợt 1658-1772, 1773-1875 và 1876-1993 xong (60 lô). Prompt đã thêm: tóm tắt ≥130 ký tự, ghi rõ nếu chương lặp (nên giữ). Máy này dùng `python3`. Phần dưới là quy trình chung, vẫn áp dụng.

- Kết quả ở `data/extract/`; lô chưa làm: `python tools/next_batches.py 20`. Lô lỗi thì xoá file hỏng và giao lại.
- Prompt agent nên thêm câu (G-017): "tạo mục riêng cho MỌI nhân vật, vật phẩm, linh dược, tài liệu, công pháp, thần thông, cảnh giới, địa danh, thế lực được nêu tên, kể cả chỉ nhắc qua; ghi state_changes cho mọi lần lộ/đổi cảnh giới, đổi chủ vật phẩm; mục explicit phải có quote đúng chương". Nhắc agent không thêm khoá ngoài schema.
- Sau mỗi đợt, đo mật độ (số mục/10KB văn bản); dưới khoảng 10 thì xem lại lô đó.
- Lô chứa seq 2278: bỏ qua (bản sao seq 2277). Xem `data/audit/overrides.json`.
- Prompt agent phải có câu: "Chỉ đọc đúng các file này; kiểm tra dòng đầu mỗi file và ghi đúng tiêu đề đó vào `title`." File >60KB: dặn đọc theo phần, ghi điểm nghi gộp chương (kèm số dòng) vào `boundary.ending_note`.
- Sau mỗi đợt: `PYTHONIOENCODING=utf-8 python tools/check_extract.py` + quét so số trong `title` với dòng đầu `data/chapters/NNNN.txt` (G-014, chưa đưa vào tool) → cập nhật STATUS, changelog, gaps.
- Gặp `rate_limit` (giới hạn 5 giờ): chờ reset rồi chạy lại các lô chưa có file.
- Bộ kiểm tra an toàn báo "no verdict": lỗi tạm thời, thử lại đúng lệnh một lần.
- Sau Pha 1: `pntt-audit` chế độ A → B → Pha 2 (xem overview.md).

### ✅ 2026-11-20 — Khởi tạo agent-logs
- Chuyển nội dung `PROGRESS.md` sang `agent-logs/` theo chuẩn trong `CLAUDE.md`.
