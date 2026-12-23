#!/usr/bin/env bash
# Render SVG -> PNG cùng tên, cỡ lấy từ viewBox: render.sh a.svg [b.svg ...]
set -euo pipefail
for f in "$@"; do
  f=$(realpath "$f"); png="${f%.svg}.png"
  size=$(grep -om1 'viewBox="[^"]*"' "$f" | head -1 | tr -d '"' | awk '{printf "%d,%d", $3, $4}')
  google-chrome --headless --disable-gpu --hide-scrollbars --window-size="$size" --screenshot="$png" "file://$f" >/dev/null 2>&1
  echo "$png ($size)"
done
