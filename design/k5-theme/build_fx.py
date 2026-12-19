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

def tips(content, t):
    """Ngọn trúc: thiết kế cắt thân ngang ở mép trên; vẽ tiếp 2 đốt thon dần thành mũi nhọn + vòng đốt + vài lá non,
    theo đúng hướng và bề rộng của từng thân (đọc từ path tô gradient của thân)."""
    import math
    out = []
    for m in re.finditer(r'<path d="M([\d.]+) ([\d.]+) L([\d.]+) ([\d.]+) L([\d.]+) ([\d.]+) L([\d.]+) ([\d.]+)Z" fill="url\(#(bb\w)\)"', content):
        x1, y1, x2, y2, x3, y3, x4, y4 = map(float, m.groups()[:8]); grad = m.group(9)
        tx, ty = (x1 + x4) / 2, (y1 + y4) / 2
        bx, by = (x2 + x3) / 2, (y2 + y3) / 2
        L = math.hypot(tx - bx, ty - by); ux, uy = (tx - bx) / L, (ty - by) / L      # hướng lên theo thân
        w = math.hypot(x4 - x1, y4 - y1); nx, ny = (x4 - x1) / w, (y4 - y1) / w      # ngang thân
        P = lambda d, h: (tx + ux * d + nx * h, ty + uy * d + ny * h)
        f = lambda pts: ' '.join(f'{a:.1f} {b:.1f}' for a, b in pts)
        # ngọn thuôn dài: đốt dưới hẹp dần vừa phải (.5w → .34w), đốt trên vuốt nhọn và cong nhẹ về một bên
        L1, L2 = 62, 92
        lean = w * .9
        seg1 = [P(0, -w / 2), P(L1, -w * .34), P(L1, w * .34), P(0, w / 2)]
        seg2 = [P(L1, -w * .32), P(L1 + L2 * .35, -w * .21), P(L1 + L2 * .7, -w * .08 + lean * .35), P(L1 + L2, lean),
                P(L1 + L2 * .7, w * .06 + lean * .35), P(L1 + L2 * .35, w * .19), P(L1, w * .32)]
        for pts in (seg1, seg2):
            out.append(f'<path d="M{f(pts[:1])} L{f(pts[1:])}Z" fill="url(#{grad})" stroke="{t["bbEdge"]}" stroke-width="1" stroke-linejoin="round"></path>')
        for d, k in ((0, .5), (L1, .34)):
            (a, b), (c, e) = P(d, -w * k - 1.2), P(d, w * k + 1.2)
            out.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{e:.1f}" stroke="{t["bbNode"]}" stroke-width="2.6" stroke-linecap="round"></line>')
        up = math.degrees(math.atan2(uy, ux))
        # lá non so le, lệch về một phía, dài ngắn khác nhau (không đối xứng)
        for d, h, rot, ln, wd, col in ((L1 - 3, -w * .2, up - 64, 46, 4.2, 'bbLeafA'), (L1 + 26, -w * .15, up - 34, 30, 3.4, 'bbLeafB'),
                                       (L1 + 11, w * .18, up + 41, 24, 3.0, 'bbLeafB'), (L1 + L2 * .62, lean * .3, up - 15, 17, 2.4, 'bbLeafA')):
            x, y = P(d, h); q = ln * .32
            out.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.0f})"><path d="M0 0 Q{q:.1f} -{wd} {ln} 0 Q{q:.1f} {wd} 0 0Z" fill="{t[col]}" stroke="{t["bbEdge"]}" stroke-width=".7"></path>'
                       f'<line x1="2" y1="0" x2="{ln * .85:.1f}" y2="0" stroke="{t["bbVein"]}" stroke-width=".45" opacity=".7"></line></g>')
    return content + ''.join(out)


# Ngọc giản: 2 khóm trúc (Thanh Trúc Phong Vân Kiếm) + sét vàng bám thân; khung nới lên trên 160 cho phần ngọn
save('bamboo-r.svg', (0, -160, 360, 620), 40, tips(fill(inner(block(r'width="330" height="422"')), LIGHT), LIGHT), CRACK)
save('bamboo-l.svg', (0, -160, 360, 620), 40, tips(fill(inner(block(r'width="240" height="307"')), LIGHT), LIGHT), CRACK)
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
