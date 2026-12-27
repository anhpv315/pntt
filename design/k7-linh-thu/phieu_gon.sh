#!/bin/zsh
# In phiếu gọn của các lô: ./phieu_gon.sh 4-12 4-13 [độ dài dòng]
for k in "$@"; do echo "##### $k"; grep -v '^$\|^# ' "$(dirname $0)/phieu4/$k.md" | cut -c1-430; done
