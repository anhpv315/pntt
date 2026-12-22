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

## M7 — các dòng "?" (đọc mô tả theo từng lần nhắc + trích chương)
- Gộp thêm A35–A52, C10, C13; thêm 44 phần tách (T1–T42, B11, B12); 98 mục ẩn; dòng đời 10399 → 10197 mốc.
- A50: Ma viên = thánh giai ma thú vì cùng mục tiêu ma hạch / Chân linh chi huyệt (1546 → 1566 → 1591). A51: Ngô Cửu Chỉ = Diệp Xà là suy luận loại trừ trong Tứ đại huyết thị (314–315), truyện không nói thẳng.
- i00305 seq 2276 là Nguyên minh đăng → i00423. i00593 seq 1920 là Vạn Niên Linh Dịch → i00056.
- Tách: mốc dòng đời đi theo lần nhắc gần nhất. Giữ nguyên, không tách: c00374, c00392, c00538, i00265, i00276, i00648, x00177, x00191.
- Sau `b14 load`, lệnh `split` bỏ qua phần đã tách nên mốc của chúng về lại id gốc; cần bổ sung nếu nạp lại B14.
- Sao lưu trước M7: data/pntt.db.bak-b16-m6.

## Deploy
- Đã deploy prod từ máy Linux: khoá SSH ở /run/media/munbox/HDD/backup/.ssh/ (chạy `PNTT_KEY=<bản sao quyền 600> deploy/deploy.sh`); đã thêm host key của server vào ~/.ssh/known_hosts.
- Rollback: `deploy/deploy.sh --rollback` (DB cũ ở pntt.db.prev trên server).
- Bản đã deploy gồm web/static/site.css, web/templates/base.html chưa commit.

## Dọn dẹp (user duyệt web và đồng ý)
- Commit site.css, base.html, design/k1-icons/; đưa 4.497 file chỉ khác CRLF về bản trong git; core.autocrlf=input (G-093, G-106).
- Xoá 6 bản sao data/pntt.db.bak*; rollback còn trên server (pntt.db.prev).
