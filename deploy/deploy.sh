#!/usr/bin/env bash
# Deploy PNTTWIKI lên máy chủ (chạy từ gốc dự án, Git Bash/Linux).
#   deploy/deploy.sh          chép code + DB (nếu DB đổi), build lại, chạy container, cập nhật Caddy
#   deploy/deploy.sh --no-db  chỉ code
#   deploy/deploy.sh --rollback  trả về bản code (app.prev) và DB (pntt.db.prev) của lần deploy trước
set -euo pipefail
HOST=${PNTT_HOST:-deploy@45.117.177.13}
KEY=${PNTT_KEY:-$HOME/.ssh/id_ed25519}
DIR=/home/deploy/pntt
SSH="ssh -i $KEY -o BatchMode=yes $HOST"
cd "$(dirname "$0")/.."

if [[ "${1:-}" == "--rollback" ]]; then
  echo "== rollback"
  $SSH "set -e; cd $DIR; [ -d app.prev ] || { echo 'không có app.prev'; exit 1; }
    rm -rf app && mv app.prev app
    if [ -f data/pntt.db.prev ]; then mv data/pntt.db data/pntt.db.bad && mv data/pntt.db.prev data/pntt.db && mv data/pntt.db.bad data/pntt.db.prev; fi
    docker compose up -d --build --force-recreate"
  echo "== xong rollback (bản lỗi giữ ở data/pntt.db.prev nếu có)"
  exit 0
fi

echo "== đóng gói code"
tmp=$(mktemp -d)
mkdir -p "$tmp/app"
cp deploy/Dockerfile "$tmp/app/"
tar --exclude='__pycache__' -cf - web | tar -xf - -C "$tmp/app"
cp deploy/compose.yml deploy/compose.rieng.yml deploy/pntt.caddy "$tmp/"
mkdir -p "$tmp/monitor" && cp deploy/monitor/*.py deploy/monitor/*.sh "$tmp/monitor/"   # K4: dữ liệu ở monitor/data, không bị ghi đè
python3 tools/xuat_trang_loi.py "$tmp/pntt-loi"   # trang bế quan tự chứa cho Caddy
tar -czf "$tmp/pntt-app.tgz" -C "$tmp" app compose.yml compose.rieng.yml pntt.caddy pntt-loi monitor

echo "== chép code"
$SSH "mkdir -p $DIR/data"
scp -q -i "$KEY" "$tmp/pntt-app.tgz" "$HOST:$DIR/"
# giữ bản trước ở app.prev để --rollback
$SSH "cd $DIR && rm -rf app.prev && { [ -d app ] && mv app app.prev || true; } && tar -xzf pntt-app.tgz && rm pntt-app.tgz"

if [[ "${1:-}" != "--no-db" ]]; then
  local_sum=$(sha256sum data/pntt.db | cut -d' ' -f1)
  remote_sum=$($SSH "sha256sum $DIR/data/pntt.db 2>/dev/null | cut -d' ' -f1" || true)
  if [[ "$local_sum" != "$remote_sum" ]]; then
    echo "== chép DB ($(du -h data/pntt.db | cut -f1))"
    scp -q -i "$KEY" data/pntt.db "$HOST:$DIR/data/pntt.db.new"
    $SSH "cd $DIR/data && { [ -f pntt.db ] && mv pntt.db pntt.db.prev || true; } && mv pntt.db.new pntt.db"
  else
    echo "== DB không đổi"
  fi
fi

echo "== build + chạy container"
$SSH "cd $DIR && docker compose up -d --build --force-recreate && docker image prune -f >/dev/null"

echo "== chờ app sẵn sàng"
$SSH 'for i in $(seq 1 40); do docker exec pntt-wiki python -c "import urllib.request; urllib.request.urlopen(\"http://127.0.0.1:8000/healthz\", timeout=3)" 2>/dev/null && { echo "app OK"; exit 0; }; sleep 2; done; echo "app không lên"; docker logs --tail 40 pntt-wiki; exit 1'

echo "== Caddy"
# Caddy dùng chung với dự án thuyengiay: chỉ thêm/sửa đúng file pntt.caddy; validate lỗi thì trả lại bản cũ ngay
# (để file hỏng không làm lần reload sau của họ thất bại). reload không làm ngắt dịch vụ của họ.
$SSH 'set -e
SITES=/opt/thuyengiay/caddy-sites; NEW='"$DIR"'/pntt.caddy
# trang bế quan: Caddy đọc thẳng từ đĩa, không cần reload
mkdir -p "$SITES/pntt-loi" && cp '"$DIR"'/pntt-loi/*.html "$SITES/pntt-loi/"
if cmp -s "$NEW" "$SITES/pntt.caddy"; then echo "Caddy không đổi"; exit 0; fi
[ -f "$SITES/pntt.caddy" ] && cp "$SITES/pntt.caddy" "$SITES/.pntt.caddy.bak" || rm -f "$SITES/.pntt.caddy.bak"
cp "$NEW" "$SITES/pntt.caddy"
if docker exec thuyengiay-caddy-1 caddy validate --config /etc/caddy/Caddyfile >/dev/null 2>&1; then
  docker exec thuyengiay-caddy-1 caddy reload --config /etc/caddy/Caddyfile && rm -f "$SITES/.pntt.caddy.bak"
else
  echo "Caddy validate lỗi: trả lại bản cũ"; if [ -f "$SITES/.pntt.caddy.bak" ]; then mv "$SITES/.pntt.caddy.bak" "$SITES/pntt.caddy"; else rm -f "$SITES/pntt.caddy"; fi; exit 1
fi'

echo "== giám sát K4 (cron 5 phút)"
# Cài 1 dòng crontab cho user deploy (chạy lại không nhân đôi). Cảnh báo Telegram: tạo monitor/data/.env (TG_TOKEN, TG_CHAT).
$SSH "chmod +x $DIR/monitor/collect.sh $DIR/monitor/*.py
command -v python3 >/dev/null || echo 'CẢNH BÁO: máy chủ không có python3 — giám sát K4 không chạy'
(crontab -l 2>/dev/null | grep -v 'pntt/monitor/collect.sh'; echo '*/5 * * * * $DIR/monitor/collect.sh') | crontab -
crontab -l | grep -c 'pntt/monitor/collect.sh' | sed 's/^/dòng cron: /'"

rm -rf "$tmp"
echo "== xong: https://pnttwiki.io.vn"
