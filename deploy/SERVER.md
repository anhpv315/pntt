# Máy chủ deploy wiki PNTT

Kiểm tra lần đầu: 2026-12-18 (chỉ đọc, chưa thay đổi gì trên máy chủ).

## Kết nối

| Mục | Giá trị |
|---|---|
| Host | `45.117.177.13` |
| Port | `22` |
| User | `deploy` (có sudo nhưng cần mật khẩu; không lưu mật khẩu ở đây) |
| Xác thực | khoá SSH `~/.ssh/id_ed25519` (trên máy dev Windows: `C:\Users\PC\.ssh\id_ed25519`) |

```bash
ssh -i ~/.ssh/id_ed25519 deploy@45.117.177.13
```

User `deploy` thuộc nhóm `docker` → chạy được Docker không cần sudo. Không cài được systemd unit nếu không có mật khẩu sudo.

## Tài nguyên (đo 2026-12-18)

- Ubuntu 24.04.1 LTS, kernel 6.8, 1 vCPU, RAM 1,4 GB (còn khoảng 500 MB trống), đĩa 15 GB (trống 6,6 GB).
- Python 3.12.3, SQLite 3.45.1 có FTS5.

## Dịch vụ đang chạy (của dự án KHÁC: thuyengiay)

| Container | Vai trò | RAM |
|---|---|---|
| `thuyengiay-backend-1` | API Java, `127.0.0.1:8080` | ~400 MB (giới hạn 700) |
| `thuyengiay-postgres-1` | Postgres 17 | ~41 MB |
| `thuyengiay-caddy-1` | Caddy 2, cổng 80/443 | ~24 MB |
| `llm-trial-llm-trial-web-1` | trang thử Python | ~28 MB (giới hạn 128) |

Mạng Docker chung: `thuyengiay_default`.

## Caddy: cách thêm site

- Caddyfile chính: `/opt/thuyengiay/Caddyfile` có `import /etc/caddy/sites/*.caddy`.
- Thư mục site trên host: `/opt/thuyengiay/caddy-sites/` (gắn vào `/etc/caddy/sites`). Mẫu: `llm-trial.caddy`.
- Nạp lại không gián đoạn: `docker exec thuyengiay-caddy-1 caddy reload --config /etc/caddy/Caddyfile`
  (tránh `docker compose restart caddy` vì làm ngắt API thuyengiay).
- Quy ước của họ: DNS ở Cloudflare để "DNS only"; Caddy không ghi access log.

## PNTTWIKI đã deploy (2026-12-18)

- URL: https://pnttwiki.io.vn (DNS A → 45.117.177.13; `www` chưa có bản ghi nên không cấu hình).
- Thư mục: `/home/deploy/pntt/` (`app/` code + Dockerfile, `data/pntt.db`, `compose.yml`, `pntt.caddy`). Không dùng `/opt/pntt` vì `/opt` thuộc root.
- Container `pntt-wiki` (compose project `pntt`): 1 worker uvicorn, 0,8 CPU, 320 MB, read_only, user nobody, mạng `thuyengiay_default`, không mở cổng.
- Caddy: `/opt/thuyengiay/caddy-sites/pntt.caddy` → `reverse_proxy pntt-wiki:8000`.
- Deploy: từ máy dev chạy `deploy/deploy.sh` (code + DB nếu đổi) hoặc `deploy/deploy.sh --no-db`.
- Xem log: `ssh … docker logs --tail 100 pntt-wiki`; RAM: `docker stats --no-stream pntt-wiki`.
- Log truy cập (K3 đợt 2): mỗi request 1 dòng JSON (IP băm theo ngày, cookie `vid`, status, ms, lý do chặn); uvicorn chạy `--no-access-log` để không ghi IP thô. Báo cáo: `ssh … docker logs pntt-wiki 2>&1 | python tools/log_report.py --hours 24`. Docker giữ tối đa 2 × 5 MB log.
- Chỉnh hạn mức không cần sửa code: env `PNTT_LIMIT_PAGE`, `PNTT_LIMIT_HEAVY`, `PNTT_LIMIT_IP` (dạng `rate,burst,/phút,/ngày`), `PNTT_ACCESS_LOG=0` tắt log.
- Gỡ: `cd ~/pntt && docker compose down`, xoá `/opt/thuyengiay/caddy-sites/pntt.caddy` rồi `caddy reload`.

## Quy tắc khi deploy pntt

- Không đọc/sửa `.env`, `compose.yml`, `secrets/` của thuyengiay.
- pntt dùng thư mục riêng `/home/deploy/pntt/` và container riêng `pntt-wiki` (python:3.12-slim, giới hạn ~128-160 MB, 1 worker), `pntt.db` gắn chỉ đọc, nối mạng `thuyengiay_default`; chỉ thêm 1 file `pntt.caddy`.
- Đã chốt 2026-12-18: tên miền pnttwiki.io.vn, công khai, dùng chung Caddy thuyengiay (user yêu cầu deploy).
