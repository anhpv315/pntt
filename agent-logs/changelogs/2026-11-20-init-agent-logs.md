# Khởi tạo agent-logs

date: 2026-11-20
state: DONE
commit: -

## Mục tiêu
Áp dụng chuẩn Agent Logs trong `CLAUDE.md` cho dự án.

## Phát hiện
- Tiến độ thực tế (96/404 lô, đến seq 676) đi trước `PROGRESS.md` (ghi 94/404, đến 663).

## Quyết định
- `agent-logs/` là nguồn hiện trạng chính; `PROGRESS.md` giữ làm tài liệu lịch sử.
- Ngoại lệ Subagent Policy: được dùng subagent khi chạy `pntt-extract` / `pntt-audit` (user đã chốt từ phiên 1).

## Thay đổi quan trọng
- Tạo `overview.md`, `current-state.md`, `gaps.md`, changelog này; thêm ghi chú dự án vào `CLAUDE.md`.
