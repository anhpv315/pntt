"""Bảng thử (user 2026-12-25): Tử Văn mới và Phệ Kim Trùng Vương = tiểu đồng Kim Đồng thêm aura vàng pha tím. Chạy: python3 -B thu_trung_vuong.py"""
import re
from pathlib import Path

import dot2 as d
import dot_bu as b
import ghep as G
import thu_tu_van as tv
import ve_lua_chon as t


def kim_dong():
    """2189: đứa bé tí hon, da nửa vàng nửa tím, toả kim quang; 2282: đứa trẻ vàng tím rực rỡ. Lấy đúng hình nhân vật c00180, thêm aura."""
    s = Path(__file__).resolve().parents[2].joinpath('web/static/nhanvat/c00180.svg').read_text(encoding='utf8')
    s = s[s.index('</defs>') + 7:s.rindex('</svg>')].replace(' filter="url(#hao)"', '')
    vang = b.mo('kd-v', G.e(0, -205, 165, 235, '#FFD24A', 0), .55, 24)
    tim = b.mo('kd-t', G.e(0, -200, 122, 188, '#A866E8', 0), .42, 18)
    loi = b.mo('kd-l', G.e(0, -215, 100, 150, '#FFF3B0', 0), .7, 16)
    return G.dat(0, 0, .72, vang + tim + loi + s)


G.bang(t.D, 'thu-trung-vuong', [('Tử Văn Phệ Kim Trùng', tv.tu_van), ('Phệ Kim Trùng Vương (Kim Đồng)', kim_dong)], 2)
