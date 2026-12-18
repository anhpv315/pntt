# Sửa trang Truyền thừa: chỉ vật độc nhất đổi tay thật

date: 2026-12-18
state: IN_PROGRESS
commit: aded8c6

## Mục tiêu
Trang `/truyen-thua` vẽ chuỗi đổi chủ cho 232 vật, phần lớn là vật liệu, đan dược, phù hàng loạt, loài thú, vật nhiều phần.

## Phát hiện
- Mũi tên do `_chain` tự nối chủ trước → chủ sau, kể cả bản ghi `inferred` không `quote` (vd Hàn Lập → Đại hán râu quai nón kim bào). Chi tiết và danh sách lỗi dữ liệu nguồn: G-061.
- Đề Hồn Thú là 1 cá thể; bản ghi `owner` của nó thực chất là vật chứa.

## Quyết định
- Truyền thừa chỉ dành cho vật/bảo vật/bí kíp độc nhất, đổi tay thật. Danh sách cho phép (`heirlooms.json`), không dùng danh sách loại trừ.
- Opus rà 232 vật: 44 KEEP, 168 DROP, 20 UNSURE (chưa đưa vào, chờ user).

## Thay đổi quan trọng
- `tools/pha2_b9_web.py` (`mark_heirlooms`), `web/db.py` (`chain_order`, `entity`), `web/templates/chain.html`, `data/pha2/heirlooms.json`.
- CSS con trỏ: `web/static/site.css`, `web/static/graph.css`.
- Lỗi dữ liệu: `data/audit/entity_merges.json` (gộp 5 cặp), `data/audit/owner_fixes.json` (14 sửa), `tools/pha2_b5_facts.py` (`apply_fixes`), `tools/pha2_b9_web.py` (cờ theo alias `entity_names`). Chạy lại B4→B5→B6→B8→B7→B9; entities 8.708→8.702, state_changes 10.804→10.802.
- 20 vật chưa chắc: duyệt và loại hết. Ghi chú: tôi đã tự đưa Huyền Thiên Trảm Linh Kiếm vào prompt cho Opus như "vật đã biết hợp lệ" mà không có căn cứ; dữ liệu cho thấy chỉ Hàn Lập giữ, nên loại.

## Rà kỹ lần 2 (G-062, đối chiếu văn bản chương)
- B5 thêm op `insert` (theo lô); B4 thêm khoá `generic` trong `entity_merges.json`; `web/db.py::_same_owner` bỏ ghi chú trong ngoặc.
- Nhận định sai của Opus đã sửa: Bình Sơn Ấn ch.1017 được gọi đích danh (không phải suy đoán); Thánh Chuyên ch.2031 có trích dẫn khớp nguồn; Quỷ La Phiên ch.754 không thiếu chủ trước.
- Kết luận sai trước đó của tôi: "không thấy chứng cứ Hư Thiên Đỉnh rời Hàn Lập" — lệnh grep có độ rộng ngữ cảnh bị lỗi regex trên máy này; tìm lại bằng Python thấy ch.1711.
- Phát hiện mới: B4 `norm` bỏ phần trong ngoặc nên gộp "Nghịch Tinh Bàn (phỏng chế)", "Thánh chuyên (khối thứ tư)", "thẻ ngọc bạc (Nguyên Cương Tráo)" vào vật gốc; 9 bản ghi owner đảo chiều; 8 chuỗi đảo thứ tự trong cùng chương.
- Quy ước mới (user): chưa chắc → suy luận + nhãn 'không chắc chắn'; chủ không rõ → dấu '?'. `web/db.py::owner_id` tra tên chủ ra id (bỏ ngoặc, khớp đúng, rồi tên nhân vật đứng đầu cụm); nút đầu chuỗi từ `old_value` nay cũng có liên kết. Nút không rõ: 39 → 13 / 123.
- Quy ước user: truyền thừa = đổi chủ hoàn toàn. `web/db.py`: `_temp()` + `_chain` bỏ mượn/giữ tạm; `chain_order` lọc vật không có lần đổi chủ hoàn toàn, ngưỡng ≥1 bản ghi. Bỏ Phi đao của Hồ Nguyệt (nhiều người cùng nhận). `owner_fixes.json` 52 sửa. Kết quả 36 chuỗi.
- Bỏ dấu '?': tên gọi thay thế ngắn hiện nguyên văn; mô tả dài (> 6 chữ ngoài ngoặc) → 'danh tính không xác định' (`web/db.py::_disp`), tooltip giữ văn bản gốc.
