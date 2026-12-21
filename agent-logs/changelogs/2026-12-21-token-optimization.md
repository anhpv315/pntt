# Tối ưu token: luật làm việc + workflow tự động

date: 2026-12-21
state: DONE
commit: -

## Mục tiêu
Giảm token tiêu thụ dựa trên thói quen thật của user (phân tích 16 phiên 20/11–21/12), user giữ cách nhắn cũ, agent tự quy đổi sang workflow.

## Phát hiện
- Chi phí lớn nhất là điều phối: mỗi subagent xong → phiên chính đọc lại toàn bộ context (vd 276 agent ≈ 94M cache_read; 191 agent dưới Opus ≈ 216M).
- Khác: dán chương/báo cáo vào chat, góp ý UI từng điểm + ảnh chụp, resume/fork phiên dài (3 cụm phiên bị nhân bản), "ghi log, commit" lặp mỗi phiên.
- Claude Code chặn `claude -p` lồng trong phiên (cảnh báo làm sập phiên) → runner phải chạy từ terminal ngoài.
- Agent không đọc được % limit tuần → dùng checkpoint theo file + runner tự dừng khi chạm hạn mức.

## Quyết định
- Phiên chính mặc định Sonnet; Opus chỉ cho thiết kế/quyết định khó; agent nhắc khi model không hợp việc.
- Lạc chủ đề → dừng ngay, trả prompt cho phiên mới.
- Báo cáo agent chính/subagent theo mẫu cố định, luôn có dòng Lý do (CLAUDE.md rule 23).

## Thay đổi quan trọng
- CLAUDE.md: rule 18–24 + bảng "Model theo loại việc" và "Quy đổi thói quen → workflow".
- `tools/status.py`, `tools/set_status.py`, skill `/wrap`, `tools/run_batches.py`, `tools/ingest_inbox.py`, `data/inbox/`; `.gitignore` bỏ `data/runs/`, nội dung inbox.

## Bổ sung (cùng ngày)
- User không muốn chạy terminal ngoài / scheduled task → mặc định "tiếp tục" = tự chạy subagent trong phiên, lặp lượt đến hết: `run_batches.py --dry` (sinh task, nhóm, prompt mẫu) → ≤ 8 agent × 3 đối tượng → `--post` (kiểm + nạp, output gọn) → checkpoint STATUS + commit.
- Runner đầy đủ (`claude -p`) giữ làm tuỳ chọn; G-092 hạ ⚪.
