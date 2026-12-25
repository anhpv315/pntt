"""Hoa văn cổ: dấu nhận diện chung của mọi con truyện gọi là "cổ thú" (user 2026-12-25, theo ba ảnh mẫu).
Móc xoáy: đuôi nhọn uốn chữ S, thân dày dần, đầu cuộn xoắn ốc. Ba nhánh: ba móc xoáy chung một tâm.
Mảng đặc viền mảnh, vẽ dán trên da; đặt vài hoa văn lớn theo chiều cơ thể, không rải đều."""
import math

import ghep as G

VANG_CO = '#E8B33C'      # vàng cổ
VANG_SANG = '#FBE08A'    # vệt sáng dọc lưng móc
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
    ds = _tim(dai, cong, R, vong, goc)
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
    s = s.replace(G.VIEN, vien) + G.n_('M' + noi(ll), day * .2, sang)
    return G.dat(x, y, k, G.lat(s) if lat else s, r)


def ba_nhanh(x, y, k=1, r=0, day=9, **kw):
    """Xoáy ba nhánh: ba móc đuôi chụm ở tâm (x, y)."""
    mot = moc(-11, 24, 0, 1, 25, 2, 10.5, day, 1.05, goc=.5, **kw)
    return G.dat(x, y, k, ''.join(G.dat(0, 0, 1, mot, g) for g in (0, 120, 240)) + G.e(0, 0, 4.4, 4.4, kw.get('f', VANG_CO), 0), r)


def doi(s):
    return s + G.lat(s)
