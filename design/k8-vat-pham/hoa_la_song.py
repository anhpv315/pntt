"""Hoa văn cách điệu hoa, lá, sóng; suy từ quy luật vân mây (van_may.py): khối liền một màu, nét khoét cuộn vào tâm, đuôi vuốt nhọn.
f = màu khối, k = màu nét khoét (thường = màu nền). Gốc (0,0): hoa ở tâm, lá ở cuống, sóng ở giữa đáy.
Chạy: python3 hoa_la_song.py -> hoa-la-song.png"""
import math
from khung_vat import P, G, C, Mau, o, xuat, NET
from van_may import cuon, dat, may
import khung_vat as K

def tron(x, y, r, f):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}"/>'
def noi(ds):
    return 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in ds)

def giot(B, r, f, k, net=2.4, ben=1, vong=1.15, tach=0):   # net=0: khối trơn, không khoét
    """Giọt cuộn: đầu tròn bán kính r tại B[0], thuôn dần theo Bezier B tới chót nhọn B[3]. Nét khoét chạy dọc đuôi rồi cuộn vào đầu tròn.
    ben = 1/-1: nét nằm bên nào; tach > 0: viền màu k bao ngoài để tách với khối nằm dưới."""
    bez = lambda u: tuple(sum(c * p[i] for c, p in zip(((1-u)**3, 3*(1-u)**2*u, 3*(1-u)*u*u, u**3), B)) for i in (0, 1))
    tr, ph, giua = [], [], []
    for i in range(41):
        u = i / 40
        (x, y), (x0, y0), (x1, y1) = bez(u), bez(max(u - .01, 0)), bez(min(u + .01, 1))
        d = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny, w = -(y1 - y0) / d, (x1 - x0) / d, r * (1 - u) ** .8
        tr.append((x + nx * w, y + ny * w)); ph.append((x - nx * w, y - ny * w))
        if u <= .8:
            giua.append((x + ben * nx * w * .62, y + ben * ny * w * .62))
    a0 = math.atan2(giua[0][1] - B[0][1], giua[0][0] - B[0][0])
    xoay = [(B[0][0] + r * .62 * (1 - .78 * j / 40) * math.cos(a0 + ben * j / 40 * vong * 2 * math.pi),
             B[0][1] + r * .62 * (1 - .78 * j / 40) * math.sin(a0 + ben * j / 40 * vong * 2 * math.pi)) for j in range(41)]
    than = noi(tr + ph[::-1]) + ' Z'
    s = P(than, k, tach * 2, k) + f'<circle cx="{B[0][0]}" cy="{B[0][1]}" r="{r + tach}" fill="{k}"/>' if tach else ''
    return s + P(than, f, 0) + tron(*B[0], r, f) + (P(noi(giua[::-1] + xoay), 'none', net, k) if net else '')
def doi(s):
    return s + G(s, 'scale(-1,1)')

# ---------- HOA (user 2026-12-30: chọn sen và cúc xoay, bớt nét: không khoét trong cánh, chỉ chừa khe giữa các cánh) ----------
def hoa_sen(f, k, khe=3.4):
    canh = lambda a, d, w: G(P(f'M0 0 C{-w} {-.3*d:.1f} {-w} {-.62*d:.1f} 0 {-d} C{w} {-.62*d:.1f} {w} {-.3*d:.1f} 0 0 Z', f, khe, k), f'rotate({a})')
    return G(doi(canh(80, 42, 12)) + doi(canh(42, 46, 15)) + canh(0, 49, 16), 'translate(0 14)') + P('M-26 21 Q0 31 26 21 Q0 24 -26 21 Z', f, 2, f)
def hoa_cuc(f, k, khe=1.8, n=6):
    canh = giot(((0, -23), (13, -17), (11, -5), (0, 0)), 11, f, k, 0, tach=khe)
    s = ''.join(G(canh, f'rotate({360 / n * i})') for i in range(n))
    # khép vòng: cánh đầu phải đè cánh cuối, nên vẽ lại phần của nó tới sát cánh thứ hai
    s += '<clipPath id="nua-cuc"><rect x="-40" y="-50" width="47" height="50"/></clipPath><g clip-path="url(#nua-cuc)">' + canh + '</g>' + P('M7 -31 V-7', 'none', .7, f)   # vạch cuối che đường ráp
    return s + tron(0, 0, 9, k) + tron(0, 0, 6, f)
# ---------- LÁ (vẽ lại 2026-12-30: phiến lá thật, chót nhọn, một gân; bỏ đầu tròn) ----------
def phien(B, w, f, k, gan=2.6, thuy=0, ben=1):
    """Phiến lá theo Bezier B (cuống tới chót), nửa bề rộng w; thuy > 0: mép một bên chia thuỳ lượn."""
    bez = lambda u: tuple(sum(c * p[i] for c, p in zip(((1-u)**3, 3*(1-u)**2*u, 3*(1-u)*u*u, u**3), B)) for i in (0, 1))
    tr, ph, g = [], [], []
    for i in range(61):
        u = i / 60
        (x, y), (x0, y0), (x1, y1) = bez(u), bez(max(u - .01, 0)), bez(min(u + .01, 1))
        d = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny, h = -(y1 - y0) / d, (x1 - x0) / d, w * math.sin(math.pi * u ** .75)
        h1 = h * (1 + .5 * abs(math.sin(thuy * math.pi * u))) if thuy else h
        a, b = (h1, h) if ben > 0 else (h, h1)
        tr.append((x + nx * a, y + ny * a)); ph.append((x - nx * b, y - ny * b))
        if .0 <= u <= .7:
            g.append((x, y))
    return P(noi(tr + ph[::-1]) + ' Z', f, 0) + (P(noi(g), 'none', gan, k) if gan else '')
def la_don(f, k):
    """Một lá cong, chót hất."""
    return phien(((-26, 14), (-10, -16), (12, -14), (34, -22)), 12, f, k)
def la_doi(f, k):
    """Hai lá mọc đối từ một cuống, chót hất lên."""
    return doi(phien(((0, 10), (12, 2), (26, 6), (40, -16)), 9.5, f, k, 2.4)) + phien(((0, 6), (-3, -10), (3, -24), (0, -36)), 8.5, f, k, 2.4)
def la_truc(f, k):
    """Lá trúc: chùm lá thon rủ, không gân."""
    la = lambda a, d, w: G(phien(((0, 0), (d * .3, -3), (d * .7, -2), (d, 3)), w, f, k, 0), f'rotate({a})')
    return G(la(28, 46, 6) + la(80, 44, 6.5) + la(132, 46, 6) + la(-12, 34, 5) + la(172, 34, 5), 'translate(0 -22)')
def la_luon(f, k):
    """Lá quyển thảo: mép ngoài chia thuỳ như mây, chót cuộn xuống."""
    return phien(((-32, 14), (-26, -22), (14, -32), (30, -2)), 11, f, k, 2.6, 4, -1)
# ---------- SÓNG ----------
def song_cuon(f, k, net=2.6, so=4, buoc=25, r=15):
    """Sóng cuộn liên tiếp (user 2026-12-30): các đầu cuộn nối sát nhau trên một nền liền khối, chân đặc, không khe hở.
    Mỗi đầu chỉ một nét khoét: men mép giáp đầu kế bên rồi cuộn vào tâm; đầu bên trái đè đầu bên phải."""
    x0 = -(so - 1) * buoc / 2
    x1 = -x0
    s = P(f'M{x0-44} 12 C{x0-26} 10 {x0-22} -30 {x0+2} -31 L{x0+6} -10 H{x1} L{x1+r} -14 C{x1+r+1} 2 {x1+r+12} 9 {x1+r+26} 12 Z', f, 0)
    for i in reversed(range(so)):
        x = x0 + i * buoc
        s += tron(x, -16, r, f) + P(cuon(x, -16, r, -28, 1, 1.5) if i < so - 1 else cuon(x, -16, r * .82, 60, 1, 1.25), 'none', net, k)   # đầu cuối thu nét vào trong, không cắt mép
    return s
def song_vay(f, k, net=2.2, cot=5, hang=3, r=13):
    """Thủy ba: vảy nước xếp lớp, hàng dưới đè hàng trên."""
    s = ''
    for h in range(hang):
        for c in range(cot + h % 2):
            x, y = (c - (cot - 1 + h % 2) / 2) * 2 * r, -(hang - 1 - h) * r * .62
            s += f'<path d="M{x-r} {y} A{r} {r} 0 0 1 {x+r} {y} Z" fill="{f}" stroke="{k}" stroke-width="{net}"/>' + ''.join(P(f'M{x-r*q:.1f} {y} A{r*q:.1f} {r*q:.1f} 0 0 1 {x+r*q:.1f} {y}', 'none', net, k) for q in (.64, .3))
    return s
BO = [('Hoa', ((hoa_sen, 6), (hoa_cuc, 0))), ('Lá', ((la_don, 6), (la_doi, 12), (la_truc, 0), (la_luon, 10))), ('Sóng', ((song_cuon, 14), (song_vay, 12)))]
if __name__ == '__main__':
    s, D_, NEN = '', '#C8302E', '#EFE9DC'
    for h, (ten, ds) in enumerate(BO):
        s += f'<text x="12" y="{52 + h*84}" font-size="13" font-weight="bold" fill="{NET}">{ten}</text>'
        for i, (f, dy) in enumerate(ds):
            x = (105 if len(ds) > 2 else 145) + i * (125 if len(ds) > 2 else 215)
            s += dat(f(D_, NEN), x, 48 + h * 84 + dy) + dat(f(D_, NEN), x + (62 if len(ds) > 2 else 105), 48 + h * 84 + dy * .3, .3)   # kèm bản thu nhỏ
            s += f'<text x="{x}" y="{88 + h*84}" text-anchor="middle" font-size="9" fill="{NET}">{ten} {i + 1}</text>'
    # thử lên vật
    ao = K.giap(Mau('#2F6F78', '#235660', '#D9B45B'))
    than_ao = 'M45 96 H115 L124 154 Q80 162 36 154 Z'
    ao += f'<clipPath id="ta"><path d="{than_ao}"/></clipPath><g clip-path="url(#ta)">' + dat(song_cuon('#BFE3DF', '#2F6F78', 3, 6), 80, 152, .66) + '</g>' + P('M36 154 Q80 162 124 154', 'none') + dat(may('don', '#BFE3DF', '#2F6F78', None, 3), 28, 88, .3, -66) + dat(may('don', '#BFE3DF', '#2F6F78', None, 3), 132, 88, .3, 66)
    quat = K.phienquat(Mau('#F3E6CF', '#A8553C', '#B8413C')) + dat(la_don('#5E8F6A', '#F3E6CF'), 106, 66, .5, 14) + G(dat(la_don('#5E8F6A', '#F3E6CF'), 106, 66, .5, 14), 'matrix(-1 0 0 1 160 0)') + dat(hoa_cuc('#C8433E', '#F3E6CF'), 80, 56, .62)
    bat = K.bat(Mau('#4F86A6', '#3A6884', '#E3D3A4')).replace(K.L('M36 96 Q80 112 124 96', NET, 3), '') + dat(hoa_sen('#D8ECF5', '#4F86A6'), 80, 110, .66)
    s += ''.join(o(10 + i * 192, 262, a, b) for i, (a, b) in enumerate((('Áo bào: sóng + mây', ao), ('Quạt: hoa + lá', quat), ('Bát: sen', bat))))
    xuat('hoa-la-song', G(s, 'scale(2)'), 1180, 944)
