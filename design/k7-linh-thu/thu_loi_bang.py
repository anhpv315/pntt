"""Thử áp sét kiểu 7 (Minh Lôi Thú) lên hai cánh Lôi Bằng điểu, chỉ để user tham khảo; bản chính vẫn là dot2.loi_bang() -> thu-loi-bang.svg/png."""
import math
import re
import sys

import dot2 as d
import ghep as G
from dot1_lai import set_nhanh

# toạ độ khung 06; hai cánh hai dáng tia, cùng chéo từ trên phải xuống dưới trái theo người xem
TIA = (([(157, -226), (136, -198), (144, -190), (113, -160), (120, -151), (88, -122), (94, -113), (64, -82)],
        [[(144, -190), (152, -174), (146, -168), (153, -146)], [(113, -160), (95, -160), (92, -167), (70, -160)]],
        [(130, -130), (117, -118), (120, -111), (104, -92)]),
       # cánh trái: nằm gọn trên cánh, cách thân; hai nhánh so le, không đối nhau (đối nhau thành chữ thập, user chê)
       ([(-69, -214), (-99, -168), (-91, -163), (-115, -138), (-106, -131), (-127, -107), (-120, -102), (-139, -80)],
        [[(-99, -168), (-115, -173), (-119, -166), (-139, -174)], [(-106, -131), (-96, -117), (-89, -120), (-77, -100)]],
        [(-134, -226), (-141, -211), (-134, -209), (-143, -192)]))


def doi_tia(q, goc, dx, dy, tam=(-110, -137)):
    """Xoay tia lớn và nhánh quanh tâm (goc dương = đầu trên ngả sang trái) rồi dời; sợi mảnh giữ nguyên."""
    c, n = math.cos(math.radians(goc)), math.sin(math.radians(goc))
    f = lambda ds: [(tam[0] + (x - tam[0]) * c + (y - tam[1]) * n + dx, tam[1] - (x - tam[0]) * n + (y - tam[1]) * c + dy) for x, y in ds]
    return f(q[0]), [f(b) for b in q[1]], q[2]


TIA = (TIA[0], doi_tia(TIA[1], 13, -9, -4))      # user 2026-12-25: cánh trái xoay một chút, lùi ra ngoài


# tách tia lớn thành hai tia, chỉnh dáng (user 2026-12-25: "oằn oèo như binh khí"): tia gãy khúc xuôi một chiều, không gập ngược;
# nhánh ngắn, mảnh, tách theo hướng tia chạy, không dài ngang thân tia. Mỗi mục: (thân, nhánh hoặc None, bề dày)
TIA_2 = (([(-86, -222), (-101, -207), (-100, -193), (-117, -178), (-116, -166), (-130, -148)], [(-101, -207), (-114, -203), (-118, -195), (-128, -192)], 6.4),
         ([(-90, -143), (-102, -133), (-101, -119), (-119, -104), (-119, -94), (-132, -77)], [(-119, -104), (-108, -95), (-107, -87)], 6),
         ([(-135, -228), (-143, -215), (-141, -206), (-149, -191)], None, 3.6),
         ([(156, -230), (143, -216), (145, -202), (127, -186), (128, -175), (112, -157)], [(127, -186), (115, -184), (110, -176)], 6.4),
         ([(108, -148), (97, -134), (98, -122), (80, -107), (81, -97), (66, -80)], [(97, -134), (84, -129), (81, -121), (70, -117)], 6),
         ([(134, -136), (124, -123), (125, -114), (114, -98)], None, 3.6))


def dai_xuoi(diem, w, nhanh=False):
    """Tia thon dần từ gốc tới ngọn; gốc cũng nhọn, trừ nhánh (gốc chìm trong thân tia)."""
    n = len(diem) - 1
    a, b = [], []
    for i, (x, y) in enumerate(diem):
        (x0, y0), (x1, y1) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
        l = math.hypot(x1 - x0, y1 - y0)
        r = w / 2 * (1 - i / n) ** .7 * (1 if i or nhanh else 0) * 1.15
        # bề dày lấy theo phương ngang tia: mặt gãy sắc, kiểu tia chớp
        nx, ny = -(y1 - y0) / l * r, (x1 - x0) / l * r
        a.append(f'{x + nx:.1f},{y + ny:.1f}')
        b.append(f'{x - nx:.1f},{y - ny:.1f}')
    return 'M' + ' L'.join(a + b[::-1]) + 'Z'


def ve_tia_2(ruot, vien):
    v = [dai_xuoi(q, w) for q, _, w in TIA_2] + [dai_xuoi(m, w * .62, True) for _, m, w in TIA_2 if m]
    return ''.join(f'<path d="{q}" fill="{vien}" stroke="{vien}" stroke-width="4" stroke-linejoin="round"/>' for q in v) + ''.join(f'<path d="{q}" fill="{ruot}"/>' for q in v)


def thu(net):
    s = d.loi_bang()
    s, n = re.subn(r'<g opacity="[^"]*"><path d="[^"]*" fill="#4E4592" stroke="#4E4592"[^>]*/><path [^>]*/></g>', '', s)      # bỏ sét tạm
    assert n == 9, n
    return G.truoc(s, '<ellipse cx="0" cy="-108" rx="51"', net)


V = ('#FFE24A', '#4E4592')
DS = [('1. Một tia lớn mỗi cánh', lambda: thu(''.join(set_nhanh(*q, 7, *V) for q in TIA))), ('2. Tách đôi hai cánh, dáng mới', lambda: thu(ve_tia_2(*V)))]

if __name__ == '__main__':
    if sys.argv[1:]:
        G.soi(sys.argv[1], DS)
    else:
        G.bang(d.t.D, 'thu-loi-bang', DS, 2)
