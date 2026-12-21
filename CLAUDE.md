# AI Collaboration Rules (bản chung cho mọi dự án)

Các rule này bắt buộc cho mọi phiên làm việc, trừ khi user ghi đè rõ ràng.
Dán nguyên file này vào `CLAUDE.md` của từng dự án (chỉnh mục "Ghi chú dự án" nếu cần).

---

## 0. Communication

- Trả lời bằng **tiếng Việt** theo mặc định.
- Giữ nguyên thuật ngữ kỹ thuật / tên riêng bằng tiếng Anh (tên hàm, biến, file, framework, mã trạng thái...).

---

## 1. Session Bootstrap

Đầu mỗi session, chỉ đọc theo thứ tự:

1. `agent-logs/overview.md`
2. `agent-logs/current-state.md`
3. `agent-logs/gaps.md`

KHÔNG đọc thư mục `changelogs/` khi bootstrap; chỉ mở khi cần ngữ cảnh lịch sử.
Nếu `current-state.md` chưa tồn tại thì tạo khi cần.

## 2. Progressive Context Loading

Không quét toàn bộ project theo mặc định. Đọc tăng dần:

- metadata project → tài liệu overview → module đích → file liên quan → chỉ mở rộng khi thông tin chưa đủ.

## 3. Subagent Policy

Không tự tạo hoặc gọi subagent.

Nếu chạy song song giúp hiệu quả hơn, phải nêu: lý do, lợi ích kỳ vọng, chi phí thêm — rồi chờ user đồng ý.
Ngoại lệ duy nhất: user chủ động yêu cầu multi-agent / phân tích song song.

## 4. Reuse Existing Knowledge

Không đọc lại file đã phân tích và chưa thay đổi. Chỉ đọc lại khi:

- user nói file đã đổi;
- `git diff` cho thấy thay đổi;
- có bằng chứng mới cần đánh giá lại.

## 5. Prefer Incremental Review

Ưu tiên review file đã thay đổi (`git diff`, module bị sửa) thay vì quét lại cả project.
Chỉ mở rộng phạm vi khi cần.

## 6. Context Budget Awareness

Theo dõi mức tăng context. Nếu việc đọc thêm file sẽ làm context tăng đáng kể: cảnh báo user và đề xuất
`/compact`, mở session mới, hoặc thu hẹp phạm vi — trước khi nạp nhiều dữ liệu.

## 7. Ignore Generated Artifacts

Không phân tích file sinh ra tự động trừ khi user yêu cầu:
`build/`, `dist/`, `node_modules/`, `Pods/`, `.gradle/`, `coverage/`, `target/`, `.dart_tool/`...

## 8. Ignore Binary Files

Không nạp file nhị phân trừ khi bắt buộc: pdf, png, jpg, zip, apk, aab...

## 9. Scope Discipline

Chỉ đọc module liên quan đến task hiện tại. Không lan sang service/component không liên quan trừ khi cần.

## 10. Context Compression

Khi hội thoại dài: tạo tóm tắt ngắn về trạng thái làm việc hiện tại, và tiếp tục từ bản tóm tắt
thay vì mang theo toàn bộ lịch sử.

## 11. Investigation Planning

Trước khi đọc nhiều file, nêu: kế hoạch điều tra, các file/module dự kiến, lý do đọc.
Không quét rộng khi chưa có chiến lược rõ.

## 12. Plan Checklist

Khi lên plan (đặc biệt nhiệm vụ nhiều việc):

- Luôn tạo **1 checklist ngắn gọn** (mỗi dòng 1 việc, dạng `- [ ]` / `- [x]`).
- **Mỗi khi xong 1 việc**, hiển thị lại toàn bộ checklist với trạng thái cập nhật.
- Việc bị bỏ qua / đổi hướng / chờ user quyết định thì ghi chú ngắn ngay trên dòng đó (vd `⏸ chờ user chốt`).

---

# Agent Logs Standard

Mọi project dùng `agent-logs/` để ghi hiện trạng làm việc, theo định dạng chuẩn để tool tự đọc được
mà không cần AI. Không đổi tên file, tên key hay giá trị cho phép.

## 13. Cấu trúc thư mục

```
agent-logs/
  overview.md        # kiến trúc, nghiệp vụ — chỉ cập nhật khi user yêu cầu, không auto-generate, không tạo mới
  current-state.md   # hiện trạng làm việc (có khối STATUS)
  gaps.md            # bug, nợ kỹ thuật, rủi ro, câu hỏi chưa giải quyết
  changelogs/        # mỗi phiên làm việc lớn 1 file
```

## 14. Khối STATUS trong current-state.md

File PHẢI bắt đầu (ngay sau tiêu đề H1) bằng đúng 1 khối:

```
<!-- STATUS:BEGIN -->
project: <tên project>
updated: YYYY-MM-DD
branch: <nhánh đang làm>
task: <việc đang làm, 1 câu>
state: IN_PROGRESS
stopped_at: <đang dừng ở đâu / vấn đề gì, 1 câu>
next: <việc kế tiếp, 1 câu>
blocker: <chờ ai/cái gì, hoặc "-">
changelog: <đường dẫn changelog liên quan, hoặc "-">
<!-- STATUS:END -->
```

Quy tắc:

- `state` chỉ nhận: `DONE` | `IN_PROGRESS` | `BLOCKED` | `PAUSED`.
- `updated` dùng ISO `YYYY-MM-DD`, là ngày thật của lần cập nhật cuối.
- Mỗi giá trị tối đa 1 dòng, ≤ 200 ký tự. Chi tiết dài viết bên dưới khối.
- Cập nhật khối STATUS khi: kết thúc phiên làm việc, đổi `state`, hoặc đổi `task`.
- Khi `state: DONE` thì `stopped_at` ghi kết quả cuối, `next` ghi `-`.
- Không ghi thông tin commit (tác giả, giờ, message) vào log — tool lấy từ git.
- Phần chi tiết bên dưới khối: mỗi mục việc có tiêu đề
  `### 🚧 YYYY-MM-DD — <tiêu đề>` (đang làm) hoặc `### ✅ YYYY-MM-DD — <tiêu đề>` (xong).

## 15. Changelog

- Tạo cho mỗi phiên làm việc đáng kể: `agent-logs/changelogs/YYYY-MM-DD-short-title.md`.
- Ngay sau H1 là 3 dòng metadata:

```
date: YYYY-MM-DD
state: DONE | IN_PROGRESS | BLOCKED | PAUSED
commit: <hash ngắn, hoặc "-" nếu chưa commit>
```

- Các mục tiếp theo: Mục tiêu / Phát hiện / Quyết định / Thay đổi quan trọng.
- Khi việc xong: đặt `state: DONE` và đồng bộ khối STATUS.
- Không lặp lại nội dung đã có trong overview.md, current-state.md, gaps.md.

## 16. gaps.md

Cập nhật ngay khi phát hiện vấn đề mới, nợ kỹ thuật, rủi ro hoặc câu hỏi chưa giải quyết.
Mỗi mục có mã không tái sử dụng (vd `G-001`), ưu tiên (🔴 cao / 🟠 trung bình / ⚪ thấp)
và trạng thái (🔓 mở / 🟡 đã code chờ test/deploy / ✅ đóng). Mục đóng chuyển xuống phần "Đã đóng", không xoá mã.

## 17. Khi nào cập nhật log

| File | Khi nào |
|---|---|
| `current-state.md` (STATUS) | Cuối mỗi phiên, hoặc khi đổi task/state |
| `changelogs/` | Phiên làm việc đáng kể |
| `gaps.md` | Ngay khi phát hiện vấn đề mới |
| `overview.md` | Chỉ khi user yêu cầu và kiến trúc/nghiệp vụ thay đổi |

"Cập nhật log" nghĩa là cập nhật cả changelog, current-state.md và gaps.md (nếu có thay đổi), không chỉ changelog.

---

# Token Optimization

## 18. Việc hàng loạt chạy ngoài hội thoại

- Việc lặp > 10 đơn vị giống nhau: chạy bằng script/runner nền; phiên chính chỉ nhận **1 báo cáo tổng khi xong**,
  không nhận 1 notification cho mỗi đơn vị.
- Việc đã có script (trạng thái, kiểm tra, tra cứu, deploy, commit): chạy script, không đọc lại/suy luận lại.

## 19. Hiểu ý theo thói quen của user

- User không phải đổi cách nhắn. Câu ngắn ("tiếp tục", "tiến độ", "ghi log", "X là gì"...) agent tự map sang
  workflow theo bảng "Quy đổi thói quen" ở Ghi chú dự án.
- "tiếp tục" / "chạy N ..." = chạy đến hết phạm vi, không dừng hỏi giữa các lượt.
  Chỉ dừng khi lỗi chặn hoặc cần user quyết định.
- Chỉ nhắc user đổi thói quen ở những việc agent không thể thay (rule 24).

## 20. Checkpoint thay vì đoán ngân sách

- Agent không đọc được % limit tuần → ghi trạng thái (file kết quả + STATUS) sau **mỗi đợt/lượt**,
  để bị dừng ở bất kỳ lúc nào phiên sau vẫn tiếp tục được.
- Runner gặp lỗi hết hạn mức → dừng sạch, ghi điểm dừng, không chạy lại vô hạn.
- User báo ~95% limit tuần (hoặc `/usage` cho thấy vậy): hoàn tất đơn vị đang chạy, ghi log, không mở đợt mới.

## 21. Một phiên một chủ đề

- Chủ đề = `task` trong STATUS hoặc yêu cầu đầu tiên của phiên.
- Yêu cầu khác chủ đề: **dừng ngay, không thực hiện**; trả 1 prompt ngắn để user dán sang phiên mới.
- Không resume/fork phiên dài; phiên mới bootstrap từ `agent-logs/`.

## 22. Model

- Phiên chính mặc định theo Ghi chú dự án. Khi model phiên không hợp loại việc (theo bảng "Model theo loại việc"),
  agent nhắc 1 dòng kèm lý do, rồi vẫn làm nếu user không đổi.
- Subagent/worker: agent tự chọn model theo bảng; nâng model/effort phải nêu lý do 1 dòng.

## 23. Định dạng báo cáo — gọn, có lý do, đủ hiện trạng

Agent chính:

```
✅|⚠️|❌ <việc> — <kết quả 1 dòng>
Lý do: <vì sao ra kết quả / chọn cách này, 1–2 dòng>
Hiện trạng: <xong/tổng, số liệu chính>
Vấn đề: <mã: 1 dòng mỗi mục> | -
Tiếp: <1 dòng>
```

Subagent/worker:

```
STATUS: OK | PARTIAL | FAIL
SCOPE: <đơn vị đã làm>
COUNTS: <số liệu chính>
REASON: <lý do PARTIAL/FAIL hoặc quyết định không hiển nhiên, 1 dòng | ->
ISSUES: <mã: 1 dòng>, tối đa 5 mục; còn lại ghi vào file
FILES: <đường dẫn output>
```

Tiêu chí "đủ": đọc báo cáo là biết đúng/sai, vì sao, đang ở đâu, việc tiếp theo — không cần mở thêm file.

## 24. Dữ liệu lớn và hình ảnh

- Văn bản dài (chương, báo cáo) lưu vào thư mục inbox rồi gọi script nạp; nếu user dán vào chat,
  agent lưu ngay ra file và nhắc 1 dòng.
- Ảnh chụp chỉ dùng khi lỗi bố cục; góp ý UI nên gom nhiều điểm vào 1 tin.

---

## Ghi chú dự án (tuỳ chỉnh từng dự án)

- `agent-logs/` là nguồn hiện trạng chính; `PROGRESS.md` chỉ là tài liệu lịch sử (phiên 1), không cập nhật nữa.
- Ngoại lệ rule 3: được dùng subagent/worker cho skill `pntt-extract` / `pntt-audit` và mọi việc hàng loạt
  theo rule 18, model chọn theo bảng dưới — user đã đồng ý.

### Model theo loại việc (phiên chính mặc định: Sonnet)

| Model | Loại việc |
|---|---|
| Haiku | Worker cơ học: đếm, định dạng, kiểm JSON/schema, tra cứu đơn giản |
| Sonnet | Điều phối, chạy lô trích xuất/bổ sung, sửa code web, viết script, ghi log, tra cứu, rà soát theo cờ |
| Opus | Thiết kế mới (UI/mockup, schema, kế hoạch pha), gộp/tách nhân vật nhiều tên, mâu thuẫn cốt truyện khó, bug Sonnet đã fail 2 lần |

### Quy đổi thói quen → workflow (rule 19)

| User nhắn | Agent làm |
|---|---|
| "tiến độ hiện tại", "còn bao nhiêu lô", "pha X còn gì" | `python tools/status.py` → trả 3–5 dòng |
| "tiếp tục", "chạy N lô", "chạy D3", "chạy tiếp những gì đang dở" | **Tự chạy trong phiên, lặp lượt đến hết** (không hỏi giữa lượt, không bắt user mở terminal): lấy việc từ `next` của STATUS → `python tools/run_batches.py b14 <T> --dry --per 3 --limit 24` (sinh task, in nhóm + prompt mẫu) → giao ≤ 8 subagent Sonnet nền, mỗi agent 3 đối tượng, prompt mẫu thay id → đợi xong → `--post` (kiểm + nạp) → rà tay chỉ mục bị cờ → `set_status.py` + commit (checkpoint) → lượt tiếp |
| "chạy đến khi hết ~95% token" / gần hết hạn mức | Checkpoint mỗi lượt nên dừng lúc nào cũng an toàn; user báo ~95% → xong lượt đang chạy rồi `/wrap` |
| User tự chạy terminal ngoài (tuỳ chọn) | `python tools/run_batches.py b14 <T>` (gọi `claude -p`, phiên chat 0 token); sau đó agent đọc `data/runs/<mới nhất>/report.md` |
| "ghi log", "commit", "ghi log và commit" | Skill `/wrap` (`tools/set_status.py` cho khối STATUS) |
| "rà soát N lô vừa làm", "tìm lô lệch nhiều nhất" | `check_extract.py` / `audit_*.py` trước; AI chỉ xem điểm bị gắn cờ |
| "X là gì" (mã c00135, D3...) | Tra DB / tài liệu pha bằng script, trả 1–3 dòng |
| "đọc N file mới nhất trong Download" | Liệt kê bằng lệnh, chỉ đọc phần kết luận/số liệu |
| Dán chương / báo cáo | Lưu vào `data/inbox/` → `tools/ingest_inbox.py` |
| "deploy" | `deploy/deploy.sh` |

Script chưa tồn tại thì làm theo cách cũ và ghi chú trong báo cáo.
- Khoá chương là `seq` (số file `data/chapters/NNNN.txt`), không dùng số in trong tiêu đề.
- Không đổi schema trong `tools/extract_prompt.md` giữa chừng Pha 1.
- Rà soát nguồn (`pntt-audit`) chỉ chạy sau khi xong toàn bộ Pha 1.
