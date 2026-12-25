"""Hoa văn cổ: dấu nhận diện chung của mọi con truyện gọi là "cổ thú" (user 2026-12-25, theo ba ảnh mẫu).
Móc xoáy: đuôi nhọn uốn chữ S, thân dày dần, đầu cuộn xoắn ốc. Ba nhánh: ba móc xoáy chung một tâm.
Mảng đặc viền mảnh, vẽ dán trên da; đặt vài hoa văn lớn theo chiều cơ thể, không rải đều."""
import math

import ghep as G

VANG_CO = '#C4984A'      # vàng cổ xỉn (user 2026-12-25: làm xỉn đi một mức)
VANG_SANG = '#E0C482'    # vệt sáng dọc lưng móc
VIEN_CO = '#4A2A12'      # viền nâu sẫm, mảnh hơn viền thân


def _tim(dai, cong, R, vong, goc=0):
    """Đường tim của móc: đuôi từ chót nhọn tới vành xoáy, rồi cuộn vào tâm (0,0). Trả về [(x, y, tỉ lệ bề dày)]."""
    P = ((R + cong, -dai), (R + cong * 1.25 - dai * .28, -dai * .62), (R, -dai * .4), (R, 0))
    ds = []
    for i in range(24):
        u = i / 24
        b = ((1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3)
        ds.append((sum(k * p[0] for k, p in zip(b, P)), sum(k * p[1] for k, p in zip(b, P)), goc + (1 - goc) * math.sin(u * math.pi / 2) ** 1.1))
    for i in range(41):
        u = i / 40
        a, r = u * vong * 2 * math.pi, R * (1 - .84 * u ** .9)
        ds.append((r * math.cos(a), r * math.sin(a), 1 - .56 * u))
    return ds


def moc(x, y, r=0, k=1, dai=34, cong=8, R=11, day=8.4, vong=1.2, goc=0, lat=False, f=VANG_CO, sang=VANG_SANG, vien=VIEN_CO):
    """Một móc xoáy, tâm xoáy tại (x, y), đuôi chĩa lên trước khi xoay r độ; dai = độ dài đuôi, cong = độ uốn chót đuôi, goc = bề dày chót đuôi (0 = nhọn)."""
    s = _ve(_tim(dai, cong, R, vong, goc), day, f, sang, vien)
    return G.dat(x, y, k, G.lat(s) if lat else s, r)


def _ve(ds, day, f, sang, vien):
    """Tô đường tim ds [(x, y, tỉ lệ bề dày)] (24 điểm đuôi rồi tới xoáy) thành mảng đặc có viền và vệt sáng."""
    tr, ph, ll = [], [], []
    for i, (a, b, w) in enumerate(ds):
        (x0, y0), (x1, y1) = ds[max(i - 1, 0)][:2], ds[min(i + 1, len(ds) - 1)][:2]
        d = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny, h = -(y1 - y0) / d, (x1 - x0) / d, day * w / 2
        tr.append((a + nx * h, b + ny * h))
        ph.append((a - nx * h, b - ny * h))
        if 8 <= i <= 44:
            ll.append((a - nx * h * .3, b - ny * h * .3))
    cx, cy, w = ds[-1]
    noi = lambda q: ' L'.join(f'{a:.1f},{b:.1f}' for a, b in q)
    s = G.e(round(cx, 1), round(cy, 1), day * .34, day * .34, f, 2)
    s = G.p('M' + noi(tr + ph[::-1]) + 'Z', f, 2) + s.replace('stroke-width="2"', 'stroke-width="0"')
    return s.replace(G.VIEN, vien) + G.n_('M' + noi(ll), day * .2, sang)


def moc_theo(P, R=5.4, day=5, vong=1.15, f=VANG_CO, sang=VANG_SANG, vien=VIEN_CO):
    """Móc xoáy có đuôi chạy theo đường Bezier P (4 điểm, từ chót nhọn tới vành xoáy) để ôm đường cong của thân (user 2026-12-25); xoáy cuộn sang trái hướng đi."""
    ds = []
    for i in range(24):
        u = i / 24
        b = ((1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3)
        ds.append((sum(k * p[0] for k, p in zip(b, P)), sum(k * p[1] for k, p in zip(b, P)), math.sin(u * math.pi / 2) ** 1.1))
    a0 = math.atan2(P[3][1] - P[2][1], P[3][0] - P[2][0]) - math.pi / 2
    cx, cy = P[3][0] - R * math.cos(a0), P[3][1] - R * math.sin(a0)
    for i in range(41):
        u = i / 40
        a, r = a0 + u * vong * 2 * math.pi, R * (1 - .84 * u ** .9)
        ds.append((cx + r * math.cos(a), cy + r * math.sin(a), 1 - .56 * u))
    return _ve(ds, day, f, sang, vien)


def ba_nhanh(x, y, k=1, r=0, day=9, **kw):
    """Xoáy ba nhánh: ba móc đuôi chụm ở tâm (x, y)."""
    mot = moc(-11, 24, 0, 1, 25, 2, 10.5, day, 1.05, goc=.5, **kw)
    return G.dat(x, y, k, ''.join(G.dat(0, 0, 1, mot, g) for g in (0, 120, 240)) + G.e(0, 0, 4.4, 4.4, kw.get('f', VANG_CO), 0), r)


def doi(s):
    return s + G.lat(s)


def moc_s(f=VANG_CO, sang=VANG_SANG, vien=VIEN_CO, day=8.6, nho=1, ha=0):
    """Chữ S cuộn hai đầu, MỘT khối một viền (user 2026-12-25): xoáy nhỏ trên, thân nở, xoáy lớn dưới tại (0,0); cao ~40."""
    ds = []                                            # (x, y, bề dày)
    tx, ty = 3.5, -31 - ha
    for i in range(41):                                # xoáy nhỏ: từ tâm ra, tới điểm trái nhất đang đi xuống
        u = i / 40
        g, r = math.pi + (1 - u) * 2.2 * math.pi, (2.2 + 4.6 * u) * nho
        ds.append((tx + r * math.cos(g), ty + r * math.sin(g), (1.3 + 2.0 * u)))
    P = ((tx - 6.8 * nho, ty), (tx - 6.8 * nho, ty + 18), (11, -19), (11, 0))
    for i in range(1, 30):                             # thân
        u = i / 30
        b = ((1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3)
        ds.append((sum(k * p[0] for k, p in zip(b, P)), sum(k * p[1] for k, p in zip(b, P)), 3.3 + (day - 3.3) * u ** .8))
    for i in range(49):                                # xoáy lớn: từ ngoài vào tâm
        u = i / 48
        g, r = u * 2.35 * math.pi, 11 - 8 * u
        ds.append((r * math.cos(g), r * math.sin(g), day - (day - 3.2) * min(1, u * 1.5)))
    tr, ph, ll = [], [], []
    for i, (a, b, w) in enumerate(ds):
        (x0, y0), (x1, y1) = ds[max(i - 1, 0)][:2], ds[min(i + 1, len(ds) - 1)][:2]
        d = math.hypot(x1 - x0, y1 - y0) or 1
        nx, ny = -(y1 - y0) / d, (x1 - x0) / d
        tr.append((a + nx * w / 2, b + ny * w / 2))
        ph.append((a - nx * w / 2, b - ny * w / 2))
        if 30 <= i <= 100:
            ll.append((a - nx * w * .18, b - ny * w * .18))
    noi = lambda q: ' L'.join(f'{a:.1f},{b:.1f}' for a, b in q)
    mut = [(ds[0][0], ds[0][1], ds[0][2] / 2), (ds[-1][0], ds[-1][1], ds[-1][2] / 2)]
    s = ''.join(G.e(round(a, 1), round(b, 1), r, r, f, 1.8) for a, b, r in mut)
    s += G.p('M' + noi(tr + ph[::-1]) + 'Z', f, 1.8)
    s += ''.join(G.e(round(a, 1), round(b, 1), r - .4, r - .4, f, 0) for a, b, r in mut)
    return s.replace(G.VIEN, vien) + G.n_('M' + noi(ll), 1.6, sang)


def dai_song(duong, x_cuoi, k=.8, so=4, mut=10, x_mut=None, nen='#A07A38'):
    """Dải sóng cổ mạ vàng đối xứng, đổ ra hai bên (user chốt từng bước 2026-12-25): chữ S `moc_s` nghiêng 30 độ, xếp sát,
    đầu to đè đầu nhỏ, khoảng trống tô vàng sẫm liền một khối với đường viền chân.
    duong(x) = y của đường chân; x_cuoi = tâm xoáy to ngoài cùng; k = cỡ; so = số sóng mỗi bên; x_mut = mút đường chân."""
    x_mut = x_mut or x_cuoi + mut
    goc = lambda x: math.atan((duong(x + .5) - duong(x - .5)))
    def tren(x, h):                                    # điểm cách đường chân h theo pháp tuyến
        g = goc(x)
        return x + h * math.sin(g), duong(x) - h * math.cos(g)
    xs = [-x_mut + 2 * x_mut * i / 60 for i in range(61)]
    day = 'M' + ' L'.join(f'{x:.1f},{duong(x):.1f}' for x in xs)
    trong = [x for x in xs if abs(x) <= x_cuoi]
    cao = [tren(x, 22 * k) for x in trong[::-1]]
    to = 'M' + ' L'.join(f'{x:.1f},{duong(x):.1f}' for x in xs) + ' L' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in cao) + 'Z'
    ben = ''
    for i in range(so):                                # từ ngoài vào: sóng trong đè lên đầu nhỏ của sóng ngoài
        x = x_cuoi - i * 30.5 * k
        a, b = tren(x, 21.5 * k)
        ben += G.dat(round(a, 1), round(b, 1), k, G.e(0, 0, 10, 10, nen, 0) + moc_s(nho=.78, ha=4), round(math.degrees(goc(x)) - 120, 1))
    return (G.n_(day, 6.4 * k + 1.6, VIEN_CO) + G.p(to, nen, 2.4).replace(G.VIEN, VIEN_CO) + G.p(to, nen, 0) + G.n_(day, 3.2 * k, VANG_CO) + G.n_(day, .9 * k, VANG_SANG) + doi(ben))
