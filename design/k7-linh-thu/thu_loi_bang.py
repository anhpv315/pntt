"""Thử áp sét kiểu 7 (Minh Lôi Thú) lên hai cánh Lôi Bằng điểu, chỉ để user tham khảo; bản chính vẫn là dot2.loi_bang() -> thu-loi-bang.svg/png."""
import math
import re
import sys

import dot2 as d
import ghep as G
from dot1_lai import SET, SET_VIEN, set_nhanh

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


def thu(ruot, vien):
    s = d.loi_bang()
    s, n = re.subn(r'<g opacity="[^"]*"><path d="[^"]*" fill="#4E4592" stroke="#4E4592"[^>]*/><path [^>]*/></g>', '', s)      # bỏ sét tạm
    assert n == 9, n
    return G.truoc(s, '<ellipse cx="0" cy="-108" rx="51"', ''.join(set_nhanh(*q, 7, ruot, vien) for q in TIA))


DS = [('1. Hiện tại', d.loi_bang), ('2. Kiểu 7, vàng', lambda: thu('#FFE24A', '#4E4592')), ('3. Kiểu 7, bạc viền xanh', lambda: thu(SET, SET_VIEN))]

if __name__ == '__main__':
    if sys.argv[1:]:
        G.soi(sys.argv[1], DS)
    else:
        G.bang(d.t.D, 'thu-loi-bang', DS, 3)
