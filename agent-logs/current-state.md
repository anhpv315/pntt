# Current State

<!-- STATUS:BEGIN -->
project: pntt
updated: 2026-12-10
branch: main
task: Pha 1 – trích xuất tri thức theo lô (schema v3, subagent Sonnet)
state: IN_PROGRESS
stopped_at: 226/404 lô (seq 1-1412); đã làm lại cả 30 lô 1229-1412 theo prompt mới, 0 lỗi nghiêm trọng
next: /pntt-extract tiếp từ lô 1413 (skill đã có lời nhắc trích mọi thực thể, G-017)
blocker: -
changelog: agent-logs/changelogs/2026-12-10-extract-0786-1412.md
<!-- STATUS:END -->

### 🚧 2026-12-10 — Pha 1 trích xuất (226/404 lô)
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
