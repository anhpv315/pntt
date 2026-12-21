---
name: wrap
description: Kết thúc / chốt một phần việc của phiên pntt: cập nhật khối STATUS, mục chi tiết, changelog, gaps rồi commit. Dùng khi user nhắn "ghi log", "commit", "ghi log và commit", "ghi log để tiếp tục phiên sau", hoặc trước khi dừng vì gần hết hạn mức.
---

# Wrap — ghi log + commit (CLAUDE.md rule 14–17, 20, 23)

Mục tiêu: tốn ít token nhất. KHÔNG Read cả `current-state.md`, KHÔNG đọc `changelogs/` cũ.

## Các bước
1. `python tools/status.py` và `git status --short` + `git diff --stat` — lấy số liệu và danh sách file đổi.
2. Cập nhật STATUS + mục chi tiết bằng script (không Edit tay):
   ```
   python tools/set_status.py state=<...> task="<1 câu>" stopped_at="<1 câu>" next="<1 câu|->" blocker="<...|->" changelog=<đường dẫn|-> \
     --item "<✅|🚧> <tiêu đề>" "<dòng 1>" "<dòng 2>"
   ```
   - Mục chi tiết: chỉ điều phiên sau cần (kết quả, số liệu, quyết định, điểm dở) — tối đa ~6 dòng.
   - Nếu mục 🚧 cùng việc đã có ngay dưới khối STATUS: dùng Grep tìm đúng dòng rồi Edit thêm dòng vào mục đó
     thay vì tạo mục mới.
   - `state: DONE` → `next=-`, `stopped_at` ghi kết quả cuối.
3. Changelog — chỉ khi phiên có việc đáng kể (quyết định, công cụ mới, thay đổi dữ liệu lớn):
   - Phiên tiếp nối cùng việc đã có changelog (trường `changelog` trong STATUS) → Edit thêm vào file đó.
   - Việc mới → tạo `agent-logs/changelogs/YYYY-MM-DD-<ngắn>.md` theo rule 15. Không lặp nội dung STATUS.
4. `gaps.md` — chỉ khi phát hiện vấn đề mới / đóng gap: Grep mã lớn nhất (`G-\d+`) rồi thêm/chuyển mục, không đọc cả file.
5. Commit:
   - `git add` đúng các file của việc này (code, `agent-logs/`, dữ liệu kết quả). KHÔNG add `*.bak*`, `data/runs/`,
     file tạm, secrets.
   - Message tiếng Việt, 1 dòng tóm tắt kết quả có số liệu (theo phong cách các commit gần đây), kèm dòng attribution
     theo hướng dẫn hệ thống.
6. Báo user theo rule 23 (✅ dòng kết quả / Lý do / Hiện trạng / Vấn đề / Tiếp), kèm hash commit.

## Khi dừng vì gần hết hạn mức (rule 20)
Bỏ bước 3 nếu không cần; bắt buộc ghi rõ `stopped_at` (đơn vị nào xong, đơn vị nào dở) và `next` (lệnh chạy tiếp,
vd `python tools/run_batches.py b14 D3`) để phiên sau chỉ cần "tiếp tục".
