# Current State

<!-- STATUS:BEGIN -->
project: pntt
updated: 2026-12-17
branch: main
task: Pha 1 – trích xuất tri thức theo lô (schema v3, subagent Sonnet) — đã xong 404/404
state: DONE
stopped_at: Xong Pha 1: 404/404 lô, 0 lỗi nghiêm trọng; 13 lô cuối 0 quote lệch (xem G-035)
next: -
blocker: -
changelog: agent-logs/changelogs/2026-12-17-extract-2371-2439.md
<!-- STATUS:END -->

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
