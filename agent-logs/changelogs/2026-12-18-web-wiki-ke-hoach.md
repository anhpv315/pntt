# Web wiki: chọn nền tảng và kiểm tra máy chủ

date: 2026-12-18
state: DONE
commit: 280c824

## Mục tiêu
Chọn cách làm web wiki từ dữ liệu Pha 2 và kiểm tra máy chủ deploy của user.

## Phát hiện
- Máy chủ `45.117.177.13` (Ubuntu 24.04, 1 vCPU, 1,4 GB RAM, còn ~500 MB): SSH bằng khoá OK; sudo cần mật khẩu; user `deploy` thuộc nhóm docker.
- Cổng 80/443 do Caddy trong Docker của dự án thuyengiay giữ; có cơ chế thêm site qua `/opt/thuyengiay/caddy-sites/*.caddy`, mạng `thuyengiay_default`. Chi tiết: `deploy/SERVER.md`.

## Quyết định
- User chọn SSR thay vì web tĩnh. Stack: Python FastAPI + Jinja2, SQLite chỉ đọc, 1 worker, cache trong tiến trình; không Redis/Postgres (RAM đủ nhưng không có lợi với dữ liệu chỉ đọc < 100 MB).
- Chống spoiler phía máy chủ bằng cookie "đã đọc đến"; đổi giao diện không cần build lại.
- Deploy bằng container riêng `pntt-wiki` (không systemd vì sudo cần mật khẩu), chỉ thêm 1 file `pntt.caddy`, nạp lại bằng `caddy reload`.

## Thay đổi quan trọng
- Mới: `deploy/SERVER.md` (thông tin kết nối, tài nguyên, cách thêm site Caddy, quy tắc không đụng thuyengiay).
- Chờ user: tên miền, công khai hay dùng riêng, xác nhận dùng chung Caddy (G-054).
- Cập nhật cuối ngày: user trỏ tên miền pnttwiki.io.vn và yêu cầu deploy (dùng chung Caddy) → đã deploy, xem `2026-12-18-web-wiki-deploy.md`.
