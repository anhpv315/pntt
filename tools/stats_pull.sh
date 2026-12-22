#!/usr/bin/env bash
# K4 — Lấy số liệu giám sát từ máy chủ về data/monitor/ rồi dựng dashboard HTML ở local (có pntt.db để tra tên).
#   tools/stats_pull.sh            # dựng lại thống kê trên máy chủ (gồm cả hôm nay), chép về, mở dashboard
#   tools/stats_pull.sh --no-open
# Cùng biến môi trường với deploy/deploy.sh: PNTT_HOST, PNTT_KEY.
set -euo pipefail
HOST=${PNTT_HOST:-deploy@45.117.177.13}
KEY=${PNTT_KEY:-$HOME/.ssh/id_ed25519}
DIR=/home/deploy/pntt/monitor
cd "$(dirname "$0")/.."
OUT=data/monitor
mkdir -p "$OUT/metrics"

echo "== dựng thống kê trên máy chủ"
ssh -i "$KEY" -o BatchMode=yes "$HOST" "python3 $DIR/stats_build.py | tail -3"

echo "== chép về $OUT"
scp -q -i "$KEY" "$HOST:$DIR/data/stats.db" "$OUT/stats.db"
# 2 tháng chỉ số gần nhất + alerts.log (có thể chưa có)
ssh -i "$KEY" -o BatchMode=yes "$HOST" 'cd '"$DIR"'/data && set -- $(ls metrics/*.jsonl 2>/dev/null | tail -2)
  [ -f alerts.log ] && set -- "$@" alerts.log; [ $# -gt 0 ] && tar -czf - "$@" || true' | tar -xzf - -C "$OUT" 2>/dev/null || true

PY=.venv/bin/python; [ -x "$PY" ] || PY=python3
"$PY" deploy/monitor/stats_html.py --data "$OUT" --db data/pntt.db --out "$OUT/dashboard.html"
[ "${1:-}" = "--no-open" ] || open "$OUT/dashboard.html" 2>/dev/null || true
