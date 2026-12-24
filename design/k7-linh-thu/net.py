"""Bộ nét vẽ linh thú (phong cách 2, theo góp ý user 2026-12-24: chỉn chu, không trẻ con): chi thuôn có khớp, mảng chuyển sắc, viền mảnh cùng tông."""
import math
import random


NET = 4      # độ dày viền chung, bằng hình nhân vật (user bảo thử 2026-12-24, trước là 3.6)


class But:
    """Gom gradient của một con; ten = tiền tố id để nhiều hình chung một SVG không đụng nhau."""
    def __init__(self, ten, vien='#20242B', day=2.6):
        self.ten, self.vien, self.day, self.defs, self.n = ten, vien, day, [], 0

    def gr(self, *mau, goc=90, tron=None):
        self.n += 1
        i = f'{self.ten}{self.n}'
        st = ''.join(f'<stop offset="{k / (len(mau) - 1):.2f}" stop-color="{m[:7]}"' + (f' stop-opacity="{int(m[7:], 16) / 255:.2f}"' if len(m) > 7 else '') + '/>' for k, m in enumerate(mau))
        if tron:
            self.defs.append(f'<radialGradient id="{i}" cx="{tron[0]}" cy="{tron[1]}" r="{tron[2]}">{st}</radialGradient>')
        else:
            a = math.radians(goc)
            x, y = math.cos(a) / 2, math.sin(a) / 2
            self.defs.append(f'<linearGradient id="{i}" x1="{.5 - x:.2f}" y1="{.5 - y:.2f}" x2="{.5 + x:.2f}" y2="{.5 + y:.2f}">{st}</linearGradient>')
        return f'url(#{i})'

    def s(self, w=None, c=None):
        return f'stroke="{c or self.vien}" stroke-width="{w or self.day}" stroke-linejoin="round" stroke-linecap="round"'

    def p(self, d, f, w=None, c=None, ex=''):
        return f'<path d="{d}" fill="{f}" {self.s(w, c) if w != 0 else ""} {ex}/>'

    def e(self, x, y, rx, ry, f, w=None, c=None, ex=''):
        return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{f}" {self.s(w, c) if w != 0 else ""} {ex}/>'

    def n_(self, d, w=2, c=None, ex=''):
        return f'<path d="{d}" fill="none" {self.s(w, c)} {ex}/>'

    def dot(self, a, b, ra, rb, f, phong=.0, w=None):
        """Một đốt chi thuôn từ a (bán kính ra) tới b (rb); phong > 0: bụng đốt phồng."""
        (x1, y1), (x2, y2) = a, b
        L = math.hypot(x2 - x1, y2 - y1) or 1
        nx, ny = -(y2 - y1) / L, (x2 - x1) / L
        mx, my, rm = (x1 * .6 + x2 * .4), (y1 * .6 + y2 * .4), (ra + rb) / 2 * (1 + phong)
        q = lambda x, y, r: f'{x + nx * r:.1f} {y + ny * r:.1f}'
        return self.p(f'M{q(x1, y1, ra)}Q{q(mx, my, 2 * rm - (ra + rb) / 2)} {q(x2, y2, rb)}L{q(x2, y2, -rb)}Q{q(mx, my, -(2 * rm - (ra + rb) / 2))} {q(x1, y1, -ra)}Z', f, w)


def gap(a, g, c, r):
    """Chân gập liền nét: gốc a, gối g, mũi nhọn c (bên phải thân); gối bo tròn."""
    def dv(p, q):
        L = math.hypot(q[0] - p[0], q[1] - p[1])
        return (q[0] - p[0]) / L, (q[1] - p[1]) / L
    (ux, uy), (vx, vy) = dv(a, g), dv(g, c)
    # pháp tuyến phía ngoài (trên / xa thân)
    n1, n2 = (uy, -ux), (vy, -vx)
    q = lambda p, n, k: f'{p[0] + n[0] * k:.1f} {p[1] + n[1] * k:.1f}'
    k = r / max(.35, 1 + n1[0] * n2[0] + n1[1] * n2[1])
    trong = (g[0] - (n1[0] + n2[0]) * k, g[1] - (n1[1] + n2[1]) * k)
    ngoai = (g[0] + (n1[0] + n2[0]) * k * 1.15, g[1] + (n1[1] + n2[1]) * k * 1.15)
    return (f'M{q(a, n1, r)}L{q((g[0] - ux * r * .5, g[1] - uy * r * .5), n1, r)}Q{ngoai[0]:.1f} {ngoai[1]:.1f} {q((g[0] + vx * r * .5, g[1] + vy * r * .5), n2, r)}'
            f'L{c[0]} {c[1]}L{trong[0]:.1f} {trong[1]:.1f}L{q(a, n1, -r)}Z')


def doi(s):
    return s + f'<g transform="scale(-1,1)">{s}</g>'


def cong(P, n=14):
    """Catmull-Rom qua các điểm P (x, y, r) -> [(x, y, r, góc tiếp tuyến)]."""
    Q = [P[0]] + P + [P[-1]]
    r = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for k in range(n):
            t = k / n
            r.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(3)))
    r.append(P[-1])
    return [(*p, math.atan2(r[min(i + 1, len(r) - 1)][1] - r[max(i - 1, 0)][1], r[min(i + 1, len(r) - 1)][0] - r[max(i - 1, 0)][0])) for i, p in enumerate(r)]


def deu(C, k):
    """Chọn điểm cách nhau k * bán kính dọc đường cong."""
    ra, di = [C[0]], 0
    for a, b in zip(C, C[1:]):
        di += math.hypot(b[0] - a[0], b[1] - a[1])
        if di >= k * b[2]:
            ra.append(b)
            di = 0
    return ra


def long_(cx, cy, rx, ry, n, dai, seed=1, xoay=.35, a0=0, a1=360):
    """Đường viền lông xù quanh elip: túm nhọn cong, dài ngắn lệch nhau."""
    R = random.Random(seed)
    d, dau = [], None
    for k in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * k / n)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        if dau is None:
            d.append(f'M{x:.1f} {y:.1f}')
            dau = a
            continue
        m = (dau + a) / 2 + xoay * (a - dau)
        L = dai * R.uniform(.55, 1.25)
        tx, ty = cx + (rx + L) * math.cos(m), cy + (ry + L) * math.sin(m) + L * .25
        g = dau + (a - dau) * .35
        d.append(f'Q{cx + (rx + L * .55) * math.cos(g):.1f} {cy + (ry + L * .55) * math.sin(g):.1f} {tx:.1f} {ty:.1f}Q{cx + (rx + L * .1) * math.cos(m):.1f} {cy + (ry + L * .1) * math.sin(m):.1f} {x:.1f} {y:.1f}')
        dau = a
    return ''.join(d) + 'Z'
