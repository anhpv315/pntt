# Gaps

## Đang mở

- **G-001** 🟠 🔓 Chương nguồn bị gộp do tiêu đề gõ sai: seq 401, 424, 429, 499 (mỗi file 2 chương), seq 1270 (4 chương: in 1277, 1330, 1331, 1332; ba chương sau khác nội dung seq 1323-1325 cùng số in). Giữ nguyên seq; chi tiết `data/audit/overrides.json` → `merged_chapters`. Cần rà soát.
- **G-002** 🟠 🔓 Bản sao: seq 2278 trùng 100% seq 2277 ("Cuộc chiến với Tu La Thù(3)"); phần (4) có thể mất. Đã ghi `skip_seq`.
- **G-003** ⚪ 🔓 Số in bất thường: nhảy số (25, 264, 325, 746, 1545, 1877, 2061, 2247...), trùng số in (324, 1375, 1821 — hai chương thật khác nhau), số in sai (seq 1539 in "155"), chương Thượng/Trung/Hạ (seq 2054-2056).
- **G-004** 🟠 🔓 12 chương rất dài (vd seq 430: 46k ký tự; seq 1160: 146k) nghi bị gộp; chờ `pntt-audit` chế độ A.
- **G-005** 🟠 🔓 `quote` trong `state_changes`/`relations` ~8-15% không khớp nguồn; bot phải mở lại chương gốc, không coi là bằng chứng tuyệt đối.
- **G-006** ⚪ 🔓 Dòng "Quyển N: <tên>" lặp xen trong văn bản các chương cuối: vừa là nhãn giai đoạn cho Pha 2, vừa là nhiễu cần lọc.
- **G-007** ⚪ 🔓 Ghi chú agent chờ xử lý ở Pha 2: `data/audit/agent_notes.md` (chương gộp nghi ngờ seq 262, tên viết lệch, mâu thuẫn "Tam/Tứ muội" seq 297...).
- **G-008** ⚪ 🔓 Câu hỏi user: có nguồn phim để phân biệt truyện/phim không? Nền tảng bot (web/Discord/Telegram/CLI) chưa chọn.
- **G-009** ⚪ 🔓 File cũ có thể xoá: `data/summaries/`, `data/extract/0001-0009_v2.json`, `data/extract_test/`.
- **G-010** ⚪ 🔓 Tóm tắt "mỏng" (<130 ký tự) ở seq 728, 729, 730, 750; agent cũng báo seq 760 ngắn, tóm tắt mạnh tay. Xem lại khi hợp nhất/tạo Knowledge Card.
- **G-011** ⚪ 🔓 Tên viết lệch/nghi ngờ trong lô 0677-0785 (chi tiết ở `data/audit/agent_notes.md`): Hoàng/Hỏa Long Sơn, Âm/Ấm thượng sư, Nam Cung Uyển/Nam Cung Nguyệt/Cung Uyển, Mộ Phái Linh/"Mạc đạo hữu", Lữ sư huynh/"Cổ tiền bối", Trần Xảo Thiên/Thiến, "Lâm Hiên" lạ ở seq 723, "Nữ tử họ Nhạc" = "đệ nhất nữ thượng sư Mộ Lan tộc"?, "Trọng thần sư" = Mộ Lan Thần sư (agent đã gộp).

## Đã đóng
