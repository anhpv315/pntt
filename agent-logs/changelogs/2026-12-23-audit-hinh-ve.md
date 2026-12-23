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
