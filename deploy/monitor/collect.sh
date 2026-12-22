#!/bin/sh
# K4 — cron 5 phút/lần (deploy.sh cài): */5 * * * * /home/deploy/pntt/monitor/collect.sh
# flock: lượt trước chưa xong (docker treo) thì bỏ lượt này; cuối ngày (23:55) dựng thống kê.
D=$(dirname "$0")
mkdir -p "$D/data"
exec 9>"$D/data/.lock"
if command -v flock >/dev/null; then flock -n 9 || exit 0; fi   # không có flock thì chạy không khoá
python3 "$D/collect.py" >>"$D/data/collect.out" 2>&1
[ "$(date +%H%M)" = "2355" ] && [ -f "$D/stats_build.py" ] && python3 "$D/stats_build.py" >>"$D/data/collect.out" 2>&1
# giữ file out nhỏ
[ "$(wc -c <"$D/data/collect.out")" -gt 1000000 ] && tail -c 200000 "$D/data/collect.out" >"$D/data/collect.out.1" && mv "$D/data/collect.out.1" "$D/data/collect.out"
exit 0
