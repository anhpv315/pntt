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

## Ghi chú dự án (tuỳ chỉnh từng dự án)

- `agent-logs/` là nguồn hiện trạng chính; `PROGRESS.md` chỉ là tài liệu lịch sử (phiên 1), không cập nhật nữa.
- Ngoại lệ rule 3: được dùng subagent (Sonnet) khi chạy skill `pntt-extract` / `pntt-audit` — user đã đồng ý.
- Khoá chương là `seq` (số file `data/chapters/NNNN.txt`), không dùng số in trong tiêu đề.
- Không đổi schema trong `tools/extract_prompt.md` giữa chừng Pha 1.
- Rà soát nguồn (`pntt-audit`) chỉ chạy sau khi xong toàn bộ Pha 1.
