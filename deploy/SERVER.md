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

- **Khi Caddy/mạng của thuyengiay ngừng hẳn** (G-054): dùng `compose.rieng.yml` (Caddy riêng, mạng riêng), lệnh bật và lệnh trả lại
  ghi ở đầu file. Chỉ bật khi cổng 80/443 trống. Nếu cả máy chủ mất: dựng `~/pntt` ở máy khác bằng `PNTT_HOST=… deploy/deploy.sh`
  rồi đổi bản ghi DNS A.
- Đồng bộ DB giữa các máy dev: `tools/db_sync.sh` (so), `tools/db_sync.sh --pull` (kéo bản trên web về, giữ bản cũ).

## Giám sát + thống kê (K4, deploy 2026-12-23)

- **Theo dõi sập từ ngoài**: `.github/workflows/uptime.yml` gọi `https://pnttwiki.io.vn/healthz` 10 phút/lần (thử 3 lần).
  Chỉ chạy khi file nằm ở nhánh mặc định `main`. Sập → mở issue nhãn `uptime` (GitHub gửi email), có lại → đóng issue.
  Telegram (tuỳ chọn): repo Settings → Secrets → `TG_TOKEN` (token bot từ @BotFather), `TG_CHAT` (chat id). Đổi URL: biến repo `PNTT_HEALTH_URL`.
  Phương án thay thế không cần GitHub: UptimeRobot bản miễn phí, monitor HTTP(s) 5 phút → `/healthz`, từ khoá `ok`.
- `/healthz` kiểm sâu: đọc bảng `characters`, trả `ok db=…ms`; DB lỗi/rỗng → 503 `fail db`. Không tính hạn mức, không ghi log.
- **Cron trên máy chủ** (`deploy.sh` tự chép `monitor/` + cài dòng `*/5 * * * * /home/deploy/pntt/monitor/collect.sh`):
  - `monitor/collect.py`: gom `docker logs` → `monitor/data/logs/YYYY-MM-DD.jsonl.gz` (giữ 30 ngày); 1 dòng chỉ số/5 phút
    → `monitor/data/metrics/YYYY-MM.jsonl` (13 tháng); cảnh báo → `monitor/data/alerts.log` (+ Telegram nếu có `monitor/data/.env`
    với `TG_TOKEN=…`, `TG_CHAT=…`, nên `chmod 600`). Ngưỡng ở biến `ALERTS` đầu file.
  - 23:55 mỗi ngày `monitor/stats_build.py` dựng `monitor/data/stats.db` (bảng tổng hợp theo ngày, giữ mãi).
  - Cần `python3` + `flock` trên máy chủ (deploy.sh cảnh báo nếu thiếu python3); user `deploy` phải chạy được `docker`.
  - Kiểm tra sau deploy: `crontab -l`, `tail monitor/data/collect.out`, `tail -1 monitor/data/metrics/*.jsonl`;
    thử cảnh báo: `docker stop pntt-wiki` → chờ ≤ 5 phút thấy "container không chạy" trong `alerts.log` → `docker start pntt-wiki`.
- **Xem thống kê** (từ máy dev): `tools/stats_pull.sh` → dựng `data/monitor/dashboard.html` và mở.
  Báo cáo nhanh 1 ngày log thô: `ssh … 'zcat ~/pntt/monitor/data/logs/2026-12-24.jsonl.gz' | python tools/log_report.py`.
- Gỡ giám sát: `crontab -l | grep -v pntt/monitor | crontab -`, xoá `~/pntt/monitor/`.

## Trung tâm giám sát trên server munbox (deploy/hub, 2026-12-23)

- Địa chỉ: `https://pnttwiki.munbox.io.vn` (Basic auth). Server: `ssh munbox` (192.168.0.8), thư mục `~/pntt-monitor`,
  container `pnttwiki-monitor`, SQLite ở `data/hub.db`. NPM (`nginx-proxy-app-1`, quản trị cổng 81) trỏ tới
  `http://pnttwiki-monitor:8000` qua mạng `nginx-proxy_npm_net`.
- `hub.py`: 1 phút gọi `/healthz`; 5 phút kéo `/api/monitor` (Bearer token) và kiểm TLS; cảnh báo ghi DB + Telegram nếu có.
  `dashboard.html`: giao diện, đọc `/api/data?range=24h|7d|30d`.
- `/api/monitor` (`web/monitor_api.py`) đọc `monitor/data` gắn chỉ đọc; không token hoặc sai token → 404. `collect.sh` dựng lại
  `stats.db` mỗi lượt để có số trong ngày.
- Bí mật (chmod 600, không commit): `~/pntt-monitor/.env` trên munbox (`HUB_PASSWORD` ≥ 8 ký tự, `PNTT_MONITOR_TOKEN`,
  `TG_TOKEN`, `TG_CHAT`) và `~/pntt/monitor.env` trên VPS (cùng `PNTT_MONITOR_TOKEN`).
- Cập nhật: `scp deploy/hub/{hub.py,dashboard.html,compose.yml} munbox:pntt-monitor/` rồi trên munbox
  `cd ~/pntt-monitor && docker compose up -d --force-recreate`.

## Quy tắc khi deploy pntt

- Không đọc/sửa `.env`, `compose.yml`, `secrets/` của thuyengiay.
- pntt dùng thư mục riêng `/home/deploy/pntt/` và container riêng `pntt-wiki` (python:3.12-slim, giới hạn ~128-160 MB, 1 worker), `pntt.db` gắn chỉ đọc, nối mạng `thuyengiay_default`; chỉ thêm 1 file `pntt.caddy`.
- Đã chốt 2026-12-18: tên miền pnttwiki.io.vn, công khai, dùng chung Caddy thuyengiay (user yêu cầu deploy).
