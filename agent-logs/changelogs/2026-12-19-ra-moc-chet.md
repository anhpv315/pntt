# Rà mốc chết nhân vật và id nhân vật ổn định

date: 2026-12-19
state: IN_PROGRESS
commit: aded8c6

## Mục tiêu
Kiểm tra ngẫu nhiên Cực Âm tổ sư cho thấy nhãn 'độ chắc thấp' sai và chữ 'chết'/'tử vong' lặp → rà toàn bộ mốc chết.

## Phát hiện
- Quy tắc cũ 'còn được nhắc > 100 chương sau khi chết' gắn nhầm độ chắc thấp (nhân vật chết hay được nhắc lại).
- Bộ lọc từ khoá chết khớp nhầm: chết của người khác trong câu ('khi Hàn Lập tọa hóa'), chỉ hóa thân/phân thân chết, 'tự bạo một cánh tay'.
- B3 đánh số lại toàn bộ id nhân vật khi gộp/tách (G-064).
- Nguồn có chương trùng 2442 (G-065).

## Quyết định
- Độ chắc cái chết: quy tắc `death_low` (B7, dùng chung B9) + ghi đè theo kết luận đối chiếu chương `data/audit/death_overrides.json`.
- Sửa dữ liệu qua `owner_fixes.json` (B5 nay sửa được `status`, chèn bản ghi status); gộp/tách nhân vật qua `char_merges.json` (B3).
- Id nhân vật phải ổn định giữa các lần chạy; id bị gộp chuyển hướng 301.

## Thay đổi quan trọng
- `tools/pha2_b3_characters.py` (`assign_stable_ids`, `char_redirects.json`), `tools/pha2_b5_facts.py`, `tools/pha2_b7_export.py` (`death_low`, `DEATH_OVERRIDES`), `tools/pha2_b9_web.py` (bảng `char_redirect`).
- `web/db.py` (`death_detail`, `char_redirects`), `web/app.py` (301), `web/templates/char.html` ('Đã chết ở ch.', '(không chắc chắn)', thẻ 'nhân vật'), `web/static/graph.js`, `web/templates/home.html`.
