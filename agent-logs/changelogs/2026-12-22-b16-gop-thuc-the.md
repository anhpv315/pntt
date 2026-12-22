# B16 — Gộp / tách / ẩn thực thể sau B14

date: 2026-12-22
state: DONE
commit: 48b1f3c

## Mục tiêu
Xử lý phần đã rõ của G-094, G-096–G-104 theo danh sách user duyệt: `data/audit/entity_review_2026-12-22.md`.

## Thay đổi quan trọng
- `tools/pha2_b16_curate.py` (split | merge | cross | hidden; mặc định chạy thử, `--write` mới ghi) + `data/audit/curate.json`.
- DB local: 9 phần tách, 34 nhóm gộp cùng loại, 11 nhóm khác loại, 97 mục ẩn; dòng đời 10790 → 10399 mốc.
- Web: id cũ chuyển hướng 301 kể cả khi đổi loại; mục `hidden` không hiện ở danh sách và tìm kiếm, vẫn mở được từ liên kết.

## Quyết định
- Hậu xử lý theo id, không chạy lại B3/B4. Sau khi chạy lại `b14 load`: chạy `merge`, `cross` rồi `hidden` với `--write`.
- Nếu chạy lại B3/B4 thì id có thể đổi, phải kiểm lại curate.json trước khi áp dụng.
- Khử mốc trùng: giữ trọn bộ của id nhiều mốc nhất, chỉ thêm mốc cách > 1 chương; bỏ mốc "trước truyện" của id bị gộp. Bản gốc còn ở `data/audit/b14/result_*.json`.
- Sao lưu: data/pntt.db.bak-b16 (gốc), -m2, -m3, -m4. Xoá được sau khi deploy ổn.
