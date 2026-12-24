"""Bảng 8 linh thú theo phong cách đã duyệt (bo_thu.py) -> thu-mau5.svg/png."""
import pathlib
import subprocess

import bo_thu as t

D = pathlib.Path(__file__).parent
THU = [('Phệ Kim Trùng', t.phe_kim), ('Lục Dực Sương Công', t.suong_cong), ('Huyết Ngọc Tri Chu', t.huyet_ngoc), ('Đề Hồn Thú', t.de_hon),
       ('Phệ Linh Hỏa Điểu', t.hoa_dieu), ('Báo Lân Thú', t.bao_lan), ('Mặc Giao', t.mac_giao), ('Hỏa Thiềm Thú', t.hoa_thiem)]
W, H, k = 864, 1080, .56
w, h, o = W * k + 14, H * k + 14, ''
for n, (ten, ve) in enumerate(THU):
    s = ve()
    o += f'<g transform="translate({8 + n % 4 * w},{8 + n // 4 * h}) scale({k})"><rect width="{W}" height="{H}" rx="30" fill="#E4E3DA"/><g transform="translate(432,-60)"><ellipse cy="1022" rx="215" ry="28" fill="#000" opacity=".16"/><g class="v">{s}</g>{s}</g><text x="432" y="1045" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="38" fill="#14302A">{ten}</text></g>'
TW, TH = int(4 * w + 2), int(2 * h + 2)
svg = D / 'thu-mau5.svg'
svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}"><style>.v *{{stroke:#F7F1E6!important;stroke-width:calc(var(--r,8px) + 32px)!important;stroke-linejoin:round;stroke-linecap:round}}</style><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={D / "thu-mau5.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)
