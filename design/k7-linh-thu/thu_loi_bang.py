"""Thử áp sét kiểu 7 (Minh Lôi Thú) lên hai cánh Lôi Bằng điểu, chỉ để user tham khảo; bản chính vẫn là dot2.loi_bang() -> thu-loi-bang.svg/png."""
import re
import sys

import dot2 as d
import ghep as G
from dot1_lai import SET, SET_VIEN, set_nhanh

# toạ độ khung 06; hai cánh hai dáng tia, cùng chéo từ trên phải xuống dưới trái theo người xem
TIA = (([(157, -226), (136, -198), (144, -190), (113, -160), (120, -151), (88, -122), (94, -113), (64, -82)],
        [[(144, -190), (152, -174), (146, -168), (153, -146)], [(113, -160), (95, -160), (92, -167), (70, -160)]],
        [(130, -130), (117, -118), (120, -111), (104, -92)]),
       ([(-46, -174), (-70, -160), (-65, -151), (-99, -136), (-94, -126), (-122, -114), (-118, -105), (-148, -88)],
        [[(-99, -136), (-108, -150), (-116, -148), (-130, -168)], [(-94, -126), (-91, -110), (-83, -108), (-85, -88)]],
        [(-94, -186), (-108, -180), (-109, -188), (-128, -192)]))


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
