"""Tách hình nền hiệu ứng từ thiết kế K5 (Page.dc.html) ra file SVG tĩnh cho web/static/fx/.

Chạy lại khi sửa thiết kế:  python3 design/k5-theme/build_fx.py
Mỗi file là ảnh độc lập (CSS animation + prefers-reduced-motion nằm trong SVG), web dùng làm background-image
nên chỉ tải hình của theme đang bật.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'web' / 'static' / 'fx'
src = (HERE / 'Page.dc.html').read_text(encoding='utf-8')
lines = src.split('\n')

# token của 2 theme: object `const t = L ? {...} : {...};`
body = src[src.index('const t = L ?'):src.index('const G = {')]
light_s, dark_s = body.split('} : {', 1)
tok = lambda s: dict(re.findall(r"(\w+): '([^']*)'", s))
LIGHT, DARK = tok(light_s), tok(dark_s)


def fill(text, t):
    return re.sub(r'\{\{\s*t\.(\w+)\s*\}\}', lambda m: t[m.group(1)], text)


def block(start_pat, nth=0):
    """Khối <svg ...>...</svg> bắt đầu ở dòng khớp start_pat thứ nth."""
    idx = [i for i, l in enumerate(lines) if re.search(start_pat, l)][nth]
    out = []
    for l in lines[idx:]:
        out.append(l.strip())
        if l.strip() == '</svg>' or (l.strip().endswith('</svg>') and len(out) == 1):
            break
    return out


def inner(b):
    if len(b) == 1:  # svg một dòng
        return re.sub(r'^<svg[^>]*>|</svg>$', '', b[0])
    return '\n'.join(b[1:-1])


def save(name, vb, pad, content, style=''):
    x, y, w, h = vb
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x - pad} {y - pad} {w + 2 * pad} {h + 2 * pad}" '
           f'width="{w + 2 * pad}" height="{h + 2 * pad}">'
           + (f'<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>' if style else '')
           + content + '</svg>\n')
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding='utf-8')
    print(f'{name:18} {len(svg) / 1024:6.1f} KB  pad {pad}')


CRACK = ('@keyframes crack{0%,100%{opacity:.35}8%{opacity:1}10%{opacity:.15}13%{opacity:.9}18%{opacity:.4}'
         '46%{opacity:.25}50%{opacity:1}53%{opacity:.3}}'
         '.bolt{animation:crack 3.1s infinite}.bolt2{animation:crack 4.3s 1.1s infinite}.bolt3{animation:crack 2.6s .6s infinite}'
         '.flicker{animation:crack 2.2s infinite}')

# Ngọc giản: 2 khóm trúc (Thanh Trúc Phong Vân Kiếm) + sét vàng bám thân
save('bamboo-r.svg', (0, 0, 360, 460), 40, fill(inner(block(r'width="330" height="422"')), LIGHT), CRACK)
save('bamboo-l.svg', (0, 0, 360, 460), 40, fill(inner(block(r'width="240" height="307"')), LIGHT), CRACK)
# Ngọc giản: 7 tia sét nhỏ (mỗi file một hình; nhịp chớp đặt ở CSS)
for k in range(7):
    save(f'strike-{k + 1}.svg', (0, 0, 120, 170), 30, inner(block(r'<svg class="strike"', k)))
# Ma hoá: 2 vết chém Huyết Ma Kiếm
save('slash-r.svg', (0, 0, 300, 600), 70, fill(inner(block(r'<svg class="flame" ')), DARK), CRACK)
save('slash-l.svg', (0, 0, 300, 600), 70, fill(inner(block(r'<svg class="flame2"')), DARK), CRACK)

# Texture nền phủ toàn khung nhìn (không viewBox: 1 đơn vị = 1px của lớp nền)
def texture(name, b):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%">' + inner(b) + '</svg>\n')
    (OUT / name).write_text(svg, encoding='utf-8')
    print(f'{name:18} {len(svg) / 1024:6.1f} KB')


def around(marker):
    """Khối <svg> chứa dòng có marker (svg nền nhiều dòng, mở ngay dòng trước)."""
    i = next(k for k, l in enumerate(lines) if marker in l)
    return _from(i - 1)


def _from(i):
    out = []
    for l in lines[i:]:
        out.append(l.strip())
        if l.strip() == '</svg>':
            return out


texture('paper.svg', around('id="paperM"'))
texture('smoke.svg', around('id="smoke"'))
