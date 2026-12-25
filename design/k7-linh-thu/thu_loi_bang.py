"""Thử các kiểu sét trên hai cánh Lôi Bằng điểu cho user chọn (đã bỏ: kiểu 7, tia có nhánh cong như củ sâm); bản chính vẫn là dot2.loi_bang() -> thu-loi-bang.svg/png."""
import math
import re
import sys

import dot2 as d
import ghep as G

V = ('#FFE24A', '#4E4592')      # ruột vàng, viền tím đậm
# chỗ đặt bốn tia (toạ độ khung 06): tâm, cỡ, góc xoay thêm; chéo từ trên phải xuống dưới trái theo người xem
CHO = ((-110, -186, .82, 6), (-112, -112, .74, -4), (134, -192, .86, -2), (88, -114, .72, 8))
CHO_NHO = ((-143, -208, .4, 0), (124, -118, .42, 4))


def dat_(q, x, y, k, r):
    c, n = math.cos(math.radians(r)), math.sin(math.radians(r))
    return [(x + (a * c - b * n) * k, y + (a * n + b * c) * k) for a, b in q]


def da_giac(q):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in q) + 'Z'


def mieng(v, vien_day=4.4):
    """Viền trước, ruột sau; góc sắc (miter), không bo tròn."""
    return ''.join(f'<path d="{q}" fill="{V[1]}" stroke="{V[1]}" stroke-width="{vien_day}" stroke-linejoin="miter" stroke-miterlimit="5"/>' for q in v) + ''.join(f'<path d="{q}" fill="{V[0]}"/>' for q in v)


def dai(diem, w, goc_day=False):
    """Dải gấp khúc cạnh thẳng, bề dày đều, chỉ vuốt nhọn ở hai đoạn đầu mút."""
    n = len(diem) - 1
    ph = []
    for (x0, y0), (x1, y1) in zip(diem, diem[1:]):
        l = math.hypot(x1 - x0, y1 - y0)
        ph.append((-(y1 - y0) / l, (x1 - x0) / l))
    a, b = [], []
    for i, (x, y) in enumerate(diem):
        r = 0 if i == n or (i == 0 and not goc_day) else w / 2
        (ax, ay), (bx, by) = ph[max(i - 1, 0)], ph[min(i, n - 1)]
        mx, my = ax + bx, ay + by
        l = math.hypot(mx, my)
        mx, my = mx / l, my / l
        r /= max(.45, mx * ax + my * ay)
        a.append((x + mx * r, y + my * r))
        b.append((x - mx * r, y - my * r))
    return da_giac(a + b[::-1])


# A: tia chớp khối kiểu biểu tượng, sáu góc, nhọn hai đầu, không nhánh
KHOI = [(24, -48), (-15, 3), (-1, 1), (-22, 46), (17, -9), (3, -7)]
# B: tia mảnh gấp khúc chữ Z, đoạn dài đoạn ngắn, góc gắt
ZIC = [(30, -48), (0, -14), (13, -10), (-12, 16), (-1, 20), (-30, 50)]
# C: như B, thêm một nhánh thẳng: nhánh là phần kéo dài của chính đoạn tia tại góc gãy
NHANH = [(0, -14), (-17, 5)]


def kieu_a():
    return mieng([da_giac(dat_(KHOI, *q)) for q in CHO + CHO_NHO], 4)


def kieu_b():
    return mieng([dai(dat_(ZIC, *q), 5) for q in CHO] + [dai(dat_(ZIC, *q), 3) for q in CHO_NHO])


def kieu_c():
    return mieng([dai(dat_(ZIC, *q), 5) for q in CHO] + [dai(dat_(NHANH, *q), 3.6, True) for q in CHO] + [dai(dat_(ZIC, *q), 3) for q in CHO_NHO])


NHANH_RONG = [(1, -15), (-30, 3)]      # nhánh mở góc hơn kiểu C để thu nhỏ vẫn thấy


def kieu_tron():
    """User 2026-12-25: trộn A và C. Mỗi cánh một tia khối, một tia mảnh có nhánh, đổi chỗ trên dưới giữa hai cánh."""
    khoi, manh = (CHO[0], (84, -107, .68, 8)), (CHO[1], (136, -196, .82, -2))
    return mieng([dai(dat_(ZIC, *q), 5) for q in manh] + [dai(dat_(NHANH_RONG, *q), 4, True) for q in manh] + [dai(dat_(ZIC, *CHO_NHO[0]), 3)]
                 + [da_giac(dat_(KHOI, *q)) for q in khoi + CHO_NHO[1:]], 4.2)


def thu(net):
    s = d.loi_bang()
    s, n = re.subn(r'<g opacity="[^"]*"><path d="[^"]*" fill="#4E4592" stroke="#4E4592"[^>]*/><path [^>]*/></g>', '', s)      # bỏ sét tạm
    assert n == 9, n
    return G.truoc(s, '<ellipse cx="0" cy="-108" rx="51"', net)


DS = [('A. Tia chớp khối', lambda: thu(kieu_a())), ('C. Tia mảnh có nhánh', lambda: thu(kieu_c())), ('Trộn A và C', lambda: thu(kieu_tron()))]

if __name__ == '__main__':
    if sys.argv[1:]:
        G.soi(sys.argv[1], DS)
    else:
        G.bang(d.t.D, 'thu-loi-bang', DS, 3)
