# Trung tâm giám sát PNTTWIKI trên server munbox

date: 2026-12-23
state: DONE
commit: 3956231

## Mục tiêu
Dựng service trên munbox kiểm tra sức khoẻ web định kỳ, lấy số liệu truy cập và tài nguyên qua API của pntt, cảnh báo khi có nguy cơ; vào qua pnttwiki.munbox.io.vn bằng NPM.

## Phát hiện
- VPS đã có cron K4 thu đủ chỉ số nên API chỉ cần đọc lại, không viết bộ thu mới.
- "munbox" trong SSH config là server 192.168.0.8, khác máy dev (cũng có hostname munbox, 192.168.0.75).
- NPM bị treo backend từ 17/12 (G-115).

## Quyết định
- munbox kéo số liệu từ VPS bằng token; VPS không cần biết munbox.
- Hub chỉ dùng thư viện chuẩn Python, 1 container giới hạn 128 MB, SQLite; giữ ping 90 ngày, chỉ số 400 ngày.
- Mật khẩu tối thiểu hạ từ 12 xuống 8 để giữ mật khẩu user chọn.
- Giao diện tách riêng `dashboard.html`, không phụ thuộc CDN; logo lấy từ `web/static/brand/logo-nho-*.svg` (nhúng, đổi logo thì phải nhúng lại).

## Thay đổi quan trọng
- Mới: `deploy/hub/`, `web/monitor_api.py`, route `/api/monitor` (miễn hạn mức và log truy cập).
- `collect.sh` dựng `stats.db` mỗi 5 phút thay vì 23:55; `compose.yml` thêm `monitor.env` và gắn `monitor/data` chỉ đọc.
- Deploy prod cùng lượt: K2 + G-112 + DB. Bản DB trước: `data/pntt.db.prev` trên VPS.
