#!/usr/bin/env python3
"""Sinh trang "Đang bế quan tu sửa" tự chứa cho Caddy (dùng khi app sập): <thư mục>/ngoc.html và ma.html.
Nguồn chữ + bố cục: web/errors.py. deploy/deploy.sh gọi mỗi lần deploy; xem thử: python3 tools/xuat_trang_loi.py /tmp/x"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'web'))
import errors  # noqa: E402  (chỉ dùng thư viện chuẩn, không cần .venv)

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for theme in ('ngoc', 'ma'):
    p = os.path.join(out, theme + '.html')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(errors.standalone_html(theme))
    print(p, os.path.getsize(p) // 1024, 'KB')
