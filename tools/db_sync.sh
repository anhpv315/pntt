#!/usr/bin/env bash
# Đồng bộ data/pntt.db giữa các máy qua máy chủ (G-080): DB không nằm trong git, bản trên web là bản chuẩn.
#   tools/db_sync.sh          so bản ở máy với bản trên web (chỉ đọc)
#   tools/db_sync.sh --pull   kéo bản trên web về; bản cũ giữ ở data/pntt.db.bak-sync-<giờ>
# Đẩy lên thì dùng deploy/deploy.sh. Sau khi kéo về cần `git pull` để script và data/audit khớp với DB.
set -euo pipefail
HOST=${PNTT_HOST:-deploy@45.117.177.13}
KEY=${PNTT_KEY:-$HOME/.ssh/id_ed25519}
REMOTE=/home/deploy/pntt/data/pntt.db
cd "$(dirname "$0")/.."
DB=data/pntt.db
SSH=(ssh -i "$KEY" -o BatchMode=yes "$HOST")

info=$("${SSH[@]}" "sha256sum $REMOTE; date -r $REMOTE '+%F %T %z'")
web_sum=$(head -1 <<<"$info" | cut -d' ' -f1)
echo "web: ${web_sum:0:12}  $(sed -n 2p <<<"$info")"
my_sum=-
if [[ -f $DB ]]; then
  my_sum=$(sha256sum "$DB" | cut -d' ' -f1)
  echo "máy: ${my_sum:0:12}  $(date -r "$DB" '+%F %T %z')"
else
  echo "máy: chưa có $DB"
fi
if [[ $my_sum == "$web_sum" ]]; then echo "GIỐNG NHAU"; exit 0; fi
echo "KHÁC NHAU"
if [[ ${1:-} != --pull ]]; then
  echo "Kéo bản web về: tools/db_sync.sh --pull. Nếu bản ở máy mới hơn (vừa sửa, chưa deploy) thì đừng kéo."
  exit 1
fi
scp -C -i "$KEY" -o BatchMode=yes "$HOST:$REMOTE" "$DB.new"
if [[ $(sha256sum "$DB.new" | cut -d' ' -f1) != "$web_sum" ]]; then
  rm -f "$DB.new"; echo "Tải hỏng, giữ nguyên bản ở máy"; exit 1
fi
if [[ -f $DB ]]; then b="$DB.bak-sync-$(date +%Y%m%d-%H%M%S)"; mv "$DB" "$b"; echo "bản cũ: $b"; fi
mv "$DB.new" "$DB"
echo "Đã kéo về."
