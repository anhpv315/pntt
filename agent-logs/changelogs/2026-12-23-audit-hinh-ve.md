# Audit hình vẽ nhân vật: skill và kế hoạch

date: 2026-12-23
state: IN_PROGRESS
commit: -

## Mục tiêu
Dựng quy trình rà soát 585 nhân vật chibi đã vẽ, theo góp ý của user.

## Quyết định (user chốt)
- Chi tiết truyện đã tả phải giống, trừ ngoại lệ user đưa ra. Không giống thì rà chương gốc, không chỉ dùng DB hoặc phiếu.
- Suy đoán phải có cơ sở, theo thứ tự: giới tính, tuổi, tầm vóc → bối cảnh (khu vực, cảnh giới, chính/tà, tộc) → quan hệ → màu theo tính cách, aura, nền. Lão giả không có tả tóc thì dùng tóc hoa râm hoặc bạc.
- Hai người trùng cả chi tiết lẫn màu chỉ hợp lệ khi có quan hệ và đều là nhân vật phụ.
- Quan hệ (họ hàng, đồng môn, thầy trò, chủ tớ) là cơ sở suy đoán ngoại hình và trang phục.
- Không suy được thì không bịa: đưa vào `design/k6-nhan-vat/hang-doi/can-chot.md` để user quyết định.

## Thay đổi quan trọng
- Skill mới `.claude/skills/pntt-ve-audit/` (SKILL.md: quy trình; quy-tac.md: chuyển từ `design/k6-nhan-vat/quy-tac-audit.md`, thêm mục 0, 9b, 18–20).
- `design/k6-nhan-vat/ke-hoach-audit.md`: các pha P0–P5 (kiem_ve.py gắn cờ 🔴/🟠/⚪ kèm quan hệ từ DB `relations` → chạy thử L5 → agent rà nguồn + kiểm chéo → sửa, kiểm lại → bảng chờ chốt → checkpoint mỗi lượt).
- `pntt-ve` SKILL.md: nhắc chạy audit sau mỗi lượt lớn.

## Đợt 1 chạy tự động (cả bộ 585 người)
- Công cụ: `design/k6-nhan-vat/hang-doi/kiem_ve.py` (cờ QT0.1 màu áo/tóc đã tả, QT4, QT5, QT6, QT7, QT9 giống kèm quan hệ DB, QT18.2b, QT19) → `hang-doi/audit/co.json|co.md`; danh sách báo nhầm `audit/da-ra.json`; prompt worker `audit/prompt.md`.
- Phát hiện: lần 1 có 166 người bị cờ (🔴 5, 🟠 36). Worker xác nhận 22 cờ là báo nhầm, phần lớn do câu tả trong DB/nguồn là của người khác cùng cảnh. Regex "yêu/ma" khớp cả tên người khác trong nguồn (Thiết La lọt vì nguồn có tên "Băng Yêu"), nên đã lọc lại lần 2, lần 3 sau khi bỏ tên người khác.
- Quyết định tự áp dụng: thiếu nữ không vẽ mặt trẻ con (QT7); bỏ nanh/mắt trắng không có nguồn (QT5); bỏ râu tự thêm ở lượt 1–5 khi người không phải lão giả (QT6, 14 người); không sửa khung A. Các việc cần user quyết định được đưa vào `can-chot.md`, không tự áp dụng.
- Thay đổi: sửa 44 người, render lại 16 bảng và tat-ca.png (nửa cỡ). Kết quả cuối: 0 cờ 🔴/🟠, cặp giống thấp nhất 6.1.

## User chốt bảng can-chot và phát hiện lỗi DB
- Áp dụng 11 dòng chốt và thêm quy tắc QT21–24. Hợp Hoan lão ma giữ dáng đại hán hắc bào. Vân Lộ lão ma là người nửa nam nửa nữ, lão tổ Hợp Hoan Tông; Đổng Huyên Nhi là con của Vân Lộ và Hồng Phất (user xác nhận). Hình của ba người đã khớp, không phải vẽ lại.
- Khoảng 1/3 cờ báo nhầm là do DB gán nhầm ngoại hình hoặc lệch chương → G-118, kế hoạch `docs/ke-hoach-kiem-ngoai-hinh.md` (có bộ lỗi chuẩn đo recall và cách rà mù để bắt loại lỗi các lần kiểm trước bỏ lọt).
