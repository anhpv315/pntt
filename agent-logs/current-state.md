# Current State

<!-- STATUS:BEGIN -->
project: pntt
updated: 2026-12-18
branch: main
task: Pha 2 — hợp nhất dữ liệu và nạp SQLite (B0-B8)
state: DONE
stopped_at: Xong B0-B8 + lọc rác diễn đàn ở B1 + hồ sơ nhân vật (character_profiles); B6 0 lỗi; dữ liệu đủ cho wiki tra cứu
next: -
blocker: -
changelog: agent-logs/changelogs/2026-12-18-pha2-loc-rac-ho-so.md
<!-- STATUS:END -->

### ✅ 2026-12-18 — Pha 2
Quy mô vào: 3.785 tên nhân vật, 1.861 địa danh, 942 thế lực, 4.521 vật phẩm, 1.575 công pháp/thần thông, 1.487 sinh vật, 323 cảnh giới, 3.175 sự kiện, 10.946 state_changes, 3.495 quan hệ, 2.118 mạch truyện.
Ý tưởng visualization (5 góc nhìn, mockup dữ liệu giả định): canvas https://claude.ai/artifact/Df1d1qqoptAKL1rQeTop4q — B7/B8 phục vụ phần này.
- [x] B0 `tools/pha2_b0_chapters.py` → `data/pha2/chapters_ordered.json`: 2.377 chương, số gốc phủ 1-2446, không đi lùi.
- [x] B1 `tools/pha2_b1_db.py` → `data/pntt.db` (không commit, có `.gitignore`): `chapters`, `chapter_goc`, FTS5 có dấu + không dấu (`fold()`: bỏ dấu, đ→d).
- [x] B2 `tools/pha2_b2_realms.py` → bảng `realms`, `realm_alias` (+ `data/pha2/realm_aliases.json`): 88,4% lượt nhận diện, cột `reliable` loại giả/phong ấn/phân thân/sắp đột phá/tin đồn.
- [x] B3 `tools/pha2_b3_characters.py`: 6.671 mục → 3.633 nhân vật (970 tên riêng, 2.663 cách gọi chung theo cảnh). User chọn duyệt ngay bằng subagent: `pntt-audit` B3, 5 agent Sonnet (`tools/pha2_b3_tasks.py` → `data/audit/b3/`), gộp bằng `tools/pha2_b3_merge_results.py` → `data/audit/char_merges.json` (204 quyết định; áp dụng high/medium; 1 mâu thuẫn bỏ merge).
- [x] B4 `tools/pha2_b4_entities.py` → bảng `entities` (8.708: 1.541 địa danh, 740 thế lực, 3.900 vật phẩm, 1.278 công pháp, 1.249 sinh vật); cây địa danh 1.074 có parent, 951 biết giới; 32 loại vật phẩm hàng hoá cờ `generic`.
- [x] B5 `tools/pha2_b5_facts.py`: relations (nhóm su/than/dong/thu/member/owner/other), events (+311 nhóm nối ranh giới lô), state_changes (gắn realm, value_id, audit death_wrong), plot_threads, concepts, chapter_summaries. Nối tên→id ≥97%.
- [x] B6 `tools/pha2_b6_check.py`: 0 lỗi toàn vẹn; truy vấn mẫu, chống spoiler theo số gốc chạy đúng.
- Chạy lại toàn bộ: B0 → B1 → B2 → B3 → B4 → B5 → B6 → B8 → B7 (B3 trước B4 vì B4 đọc tên nhân vật). Dùng `python` (không phải `python3`) + `PYTHONIOENCODING=utf-8`.
- [x] B7 `tools/pha2_b7_export.py` → `data/viz/` (không commit): meta, journey, characters, relations, events, items, entities; mọi bản ghi có `ch` = số gốc. Hạn chế: G-052.
- [x] B8 `tools/pha2_b8_arcs.py` + `data/pha2/arcs.json` (định nghĩa tay) → bảng `arcs` 10 arc + `chapters.arc_id`: Thất Huyền Môn 1-146, Hoàng Phong Cốc -349, Loạn Tinh Hải -593, Lạc Vân Tông -898, Đại Tấn và phi thăng -1261, Thiên Uyên Thành -1420, Các đại lục Linh giới -1749, Hợp Thể và Ma kiếp -2010, Ma giới -2142, Đại Thừa và phi thăng -2446.
- ✅ 2026-12-18: lọc rác diễn đàn ở B1 (`clean_text`, 2.736 dòng) và nạp hồ sơ nhân vật (`character_profiles`, `profile` trong characters.json) — G-006, G-053 đóng.
- Tồn đọng sau Pha 2: (2) có thể dời arc cuối theo Quyển 11 = gốc 2176 (G-052); (3) chuẩn hoá địa danh/vật phẩm, phân lại quan hệ "khác", duyệt `death_ch` (G-051, G-052); (4) đóng các gap Pha 2 đã xử lý nhưng còn mở: G-002, G-036, G-041, G-043, G-044, G-045, G-047, phần nhân vật của G-011/G-018.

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
