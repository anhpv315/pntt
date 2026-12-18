# Web wiki: deploy pnttwiki.io.vn, trang DMCA

date: 2026-12-18
state: DONE
commit: 280c824

## Mục tiêu
Đưa PNTTWIKI lên máy chủ với tên miền pnttwiki.io.vn; thêm trang bản quyền/DMCA; gọn mục "Nơi xuất hiện" ở trang thực thể.

## Phát hiện
- `/opt` thuộc root, sudo cần mật khẩu → code ở `/home/deploy/pntt` (app/, data/, compose.yml, pntt.caddy).
- RAM tiến trình trên Linux 222 MB (Windows báo 70 MB): `graph_json` ~3,9 MB/mốc × cache 48 mốc. Sau khi giảm cache: ~60-90 MB qua 10 mốc.
- Lần đầu sau deploy, tải song song làm `/`, `/canh-gioi` > 30 s (1 vCPU, load 19); khi đã cache: < 1 s; mốc mới ~2 s trang chủ.
- `/doc-den?next=/\evil.com` là open redirect (trình duyệt coi `\` như `/`).

## Quyết định
- User yêu cầu deploy dùng chung Caddy thuyengiay: chỉ thêm `/opt/thuyengiay/caddy-sites/pntt.caddy`, `caddy validate` rồi `caddy reload` (không restart); validate lỗi thì trả lại bản cũ.
- Container `pntt-wiki` (python:3.12-slim, 1 worker) nối mạng `thuyengiay_default`, không mở cổng; giới hạn 0,8 CPU / 320 MB, read_only, user nobody, cap_drop ALL, no-new-privileges.
- Chỉ cấu hình `pnttwiki.io.vn` (www chưa có DNS).
- "Nơi xuất hiện" gọn: Lần đầu (chương xuất hiện đầu; kèm nơi nếu ghi chép nơi sớm nhất trong 10 chương), Nơi tồn tại (chỉ địa danh tên riêng, ngoài thời gian có chủ), Đi theo / Thuộc về (đoạn chủ từ ghi chép owner, "tự do" kết thúc đoạn).
- Email DMCA do user cung cấp, cấu hình qua `PNTT_CONTACT_EMAIL`.

## Thay đổi quan trọng
- Mới: `deploy/Dockerfile`, `deploy/compose.yml`, `deploy/pntt.caddy`, `deploy/deploy.sh` (đóng gói code, chép DB khi sha256 đổi, build + chạy, chờ app trả lời, cập nhật Caddy an toàn; `--no-db` chỉ code).
- `web/db.py`: `places_of` viết lại (first/homes/owners), `loc_by_name`; cache `graph_json` 6, `journey` 24.
- `web/app.py`: chặn open redirect, cookie `Secure` khi HTTPS, `PNTT_CONTACT_EMAIL`, route `/dmca` (+ `/ban-quyen` → 301).
- `web/templates/dmca.html` (VI + EN, `lang="en"`), link "Bản quyền & DMCA" ở chân trang.
- Gaps: G-059 (bảo mật/tải/chống tấn công còn lại), G-060 (nội dung DMCA chưa khớp site), cập nhật G-054.
