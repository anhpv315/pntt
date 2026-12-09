# Current State

<!-- STATUS:BEGIN -->
project: pntt
updated: 2026-12-08
branch: main
task: Pha 1 – trích xuất tri thức theo lô (schema v3, subagent Sonnet)
state: IN_PROGRESS
stopped_at: 116/404 lô xong, phủ chương seq 1-785; lô cuối 0780-0785, 0 lỗi nghiêm trọng
next: Chạy /pntt-extract 20 bắt đầu từ lô 0786-0791, rồi python tools/check_extract.py
blocker: -
changelog: agent-logs/changelogs/2026-12-08-extract-0677-0785.md
<!-- STATUS:END -->

### 🚧 2026-12-08 — Pha 1 trích xuất (116/404 lô)
- Kết quả ở `data/extract/`; lô chưa làm: `python tools/next_batches.py 20`. Lô lỗi thì xoá file hỏng và giao lại.
- Lô chứa seq 1270 (gần 1265-1275): dặn agent file gộp 4 chương (in 1277, 1330, 1331, 1332). Lô chứa seq 2278: bỏ qua (bản sao seq 2277). Xem `data/audit/overrides.json`.
- Gặp `rate_limit` (giới hạn 5 giờ): chờ reset rồi chạy lại các lô chưa có file.
- Bộ kiểm tra an toàn báo "no verdict": lỗi tạm thời, thử lại đúng lệnh một lần.
- Sau Pha 1: `pntt-audit` chế độ A → B → Pha 2 (xem overview.md).

### ✅ 2026-11-20 — Khởi tạo agent-logs
- Chuyển nội dung `PROGRESS.md` sang `agent-logs/` theo chuẩn trong `CLAUDE.md`.
