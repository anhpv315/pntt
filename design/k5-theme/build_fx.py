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


def goc(content, t, lat=1):
    """Gốc trúc cắm đất: mô đất nhỏ ôm chỗ thân bị cắt (tâm x=108, y=445). Không viền; chất đất = khối sáng tối + hạt vụn
    (ngẫu nhiên có seed nên sinh lại không đổi) + bóng dưới thân + rêu trên mặt. lat=-1: lật ngang, hạt khác đi."""
    import math
    import random
    r = random.Random(7 if lat > 0 else 23)
    e, a, b = t['bbEdge'], t['bbLeafA'], t['bbLeafB']
    X0, X1, Y = 60, 157, 456
    dinh = lambda x: Y - 21 * max(0, math.sin(math.pi * (x - X0) / (X1 - X0))) ** .7      # mặt mô đất
    day = lambda x: Y + 4 * max(0, math.sin(math.pi * (x - X0) / (X1 - X0))) ** .5
    xs = [X0 + (X1 - X0) * k / 32 for k in range(33)]
    vien = [(x, dinh(x) + r.uniform(-1, .9)) for x in xs] + [(x, day(x) + r.uniform(-.7, .9)) for x in reversed(xs[1:-1])]
    P = ' '.join(f'{x:.1f} {y:.1f}' for x, y in vien)
    cuc = lambda x, y, w, c, o=1: (f'<path d="M{x - w:.1f} {y + w * .3:.1f} L{x - w * .4:.1f} {y - w * .6:.1f} L{x + w * .6:.1f} {y - w * .5:.1f} '
                                   f'L{x + w:.1f} {y + w * .3:.1f} L{x:.1f} {y + w * .65:.1f}Z" fill="{c}"' + (f' opacity="{o}"' if o < 1 else '') + '></path>')
    dat = ('<defs><linearGradient id="datG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d5142"></stop>'
           '<stop offset=".45" stop-color="#41372c"></stop><stop offset="1" stop-color="#241e18"></stop></linearGradient>'
           '<radialGradient id="datB"><stop offset="0" stop-color="#0d1512" stop-opacity=".85"></stop><stop offset="1" stop-color="#0d1512" stop-opacity="0"></stop></radialGradient></defs>')
    g = f'<path d="M{P}Z" fill="url(#datG)"></path>'
    # hạt đất: gần mặt thì sáng, xuống dưới tối dần
    for _ in range(110):
        x = r.uniform(X0 + 4, X1 - 4); u = r.random(); y = dinh(x) + 1 + (day(x) - dinh(x) - 2) * u
        g += cuc(x, y, r.uniform(.5, 1.7), r.choice(('#7d6d58', '#6b5d4b', '#8a7a63') if r.random() > u else ('#1c1713', '#2d261f', '#4d4235')), .8)
    # vụn đất rơi quanh chân mô: mép không thành đường cong trơn
    for _ in range(20):
        x = r.choice((r.uniform(X0 - 9, X0 + 9), r.uniform(X1 - 9, X1 + 9), r.uniform(X0, X1)))
        g += cuc(x, day(x) + r.uniform(-.8, 1.6), r.uniform(.6, 1.6), r.choice(('#3a3128', '#4d4235', '#2d261f')))
    g += '<ellipse cx="108" cy="439" rx="21" ry="5" fill="url(#datB)"></ellipse>'
    # đất vun che chân thân (vẽ sau bóng) + rêu
    for _ in range(26):
        x = r.uniform(92, 125); g += cuc(x, dinh(x) + r.uniform(1.5, 6), r.uniform(1, 2.2), r.choice(('#5d5142', '#6b5d4b', '#4d4235')))
    for _ in range(34):
        x = X0 + 12 + (X1 - X0 - 24) * r.random(); w = r.uniform(1.2, 3)
        if 96 < x < 121:
            continue
        g += f'<ellipse cx="{x:.1f}" cy="{dinh(x) + r.uniform(0, 1.8):.1f}" rx="{w:.1f}" ry="{w * .45:.1f}" fill="{r.choice(("#2c5a48", "#23493c", "#3a6b52"))}" opacity=".85"></ellipse>'
    # đá: mặt trên sáng, sườn tối
    for x, y, w in ((139, 454, 6.5), (71, 456, 4)):
        q = lambda *pt: ' '.join(f'{x + u * w:.1f} {y + v * w:.1f}' for u, v in pt)
        g += (f'<path d="M{q((-1, .5), (-.75, -.35), (-.1, -.8), (.65, -.55), (1, .1), (.85, .6))}Z" fill="#4c4f49"></path>'
              f'<path d="M{q((-.75, -.35), (-.1, -.8), (.65, -.55), (.25, -.1), (-.45, .02))}Z" fill="#7f857c"></path>'
              f'<path d="M{q((.25, -.1), (.65, -.55), (1, .1), (.85, .6), (.3, .55))}Z" fill="#33362f"></path>')
    # cỏ mảnh + búp măng
    for x, la in ((86, ((-6, 9), (-2, 13), (3, 10))), (130, ((-4, 9), (1, 13), (6, 8))), (77, ((-3, 6), (2, 8)))):
        y = dinh(x) + 2
        for dx, h in la:
            g += (f'<path d="M{x - .9} {y:.1f} Q{x + dx * .2:.1f} {y - h * .7:.1f} {x + dx} {y - h:.1f} Q{x + dx * .2 + 1.3:.1f} {y - h * .55:.1f} {x + .9} {y:.1f}Z" '
                  f'fill="{r.choice((a, b))}" stroke="{e}" stroke-width=".35"></path>')
    mang = f'<path d="M76.500 446 Q75 433 80.500 424 Q86 434 86 444Z" fill="{b}" stroke="{e}" stroke-width=".6"></path><path d="M76.500 440 Q81 438 84 431" fill="none" stroke="{t["bbVein"]}" stroke-width=".5" opacity=".7"></path>'.replace('.500', '.5')
    lat_tf = ' transform="translate(217 0) scale(-1 1)"' if lat < 0 else ''
    return content + dat + f'<g{lat_tf}>{mang}{g}</g>'


# Ngọc giản: 2 khóm trúc (Thanh Trúc Phong Vân Kiếm) + sét vàng bám thân; khung nới lên trên 160 cho phần ngọn
save('bamboo-r.svg', (0, -160, 360, 620), 40, goc(tips(fill(inner(block(r'width="330" height="422"')), LIGHT), LIGHT), LIGHT), CRACK)
save('bamboo-l.svg', (0, -160, 360, 620), 40, goc(tips(fill(inner(block(r'width="240" height="307"')), LIGHT), LIGHT), LIGHT, -1), CRACK)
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
