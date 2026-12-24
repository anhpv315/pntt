#!/bin/bash
# G-118: chốt 1 đợt rà ngoại hình. Dùng: bash tools/looks_checkpoint.sh "<nhãn đợt, vd t009-t016>" "[ghi chú thêm]"
set -e
cd "$(dirname "$0")/.."
LBL="$1"; NOTE="$2"
python3 tools/looks_review.py fixes > /tmp/looks_fx.txt
ST=$(python3 tools/looks_review.py status | head -1)
FX=$(cat /tmp/looks_fx.txt | sed 's#-> .*##')
CL=agent-logs/changelogs/2026-12-24-g118-ra-ngoai-hinh.md
echo "- Đợt $LBL xong. $ST. Tổng $FX${NOTE:+ — $NOTE}" >> $CL
python3 tools/set_status.py "stopped_at=Xong đợt $LBL; ${ST:0:120}" > /dev/null
git add data/audit/looks agent-logs tools/looks_checkpoint.sh
git commit -q -m "G-118 rà ngoại hình: đợt $LBL

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git push -q origin web-wiki
git log --oneline -1
echo "$ST"; echo "$FX"
