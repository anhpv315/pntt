"""Phệ Kim Trùng theo dáng mới (Tam Sắc) cho Tử Văn và Ngụy trùng vương (user duyệt 2026-12-25). Xem thử: python3 -B trung_moi.py <thư mục>"""
import re
import sys

import dot2 as d
import ghep as G
from thu_tu_van import tu_van  # noqa: F401  (Tử Văn: trùng vàng, văn tự tím)


def nguy_vuong():
    """2120: ba con bán trùng vương to lớn, hình dáng hung tợn, lưng có vằn tím sậm giống tia sét; 2140: trùng vàng."""
    vang, dam, tim = '#E3A326', '#9A6418', '#4E1F7A'
    s = G.to(d.tam_sac(), {'#DDA93F': vang, '#D5D9E0': vang, '#878D98': vang, '#F6E9C6': '#FFE9A0', '#F2C75C': '#EFB53A', '#C8923A': dam, '#A9782E': '#7A4E12',
                           '#E3B23C': vang, '#F8D5DE': '#E6D3F8', '#E29DB2': '#9A6CC6', '#D8392F': '#D42A2A', '#C9503A': '#D42A2A'})
    s = s.replace('tamsac', 'nguyvuong')
    # tia sét tím sậm: mảng khối gấp khúc, nhọn đuôi
    set_ = (G.p('M58,-226 L80,-188 L68,-184 L90,-146 L78,-142 L102,-92 L66,-138 L77,-144 L55,-178 L68,-183Z', tim, 0)
            + G.p('M96,-178 L118,-148 L108,-146 L120,-112 L98,-142 L107,-145Z', tim, 0) + G.p('M44,-150 L58,-118 L49,-116 L60,-82 L38,-112 L47,-117Z', tim, 0))
    vien = re.findall(r'<path d="M45,-246 C50,-258[^>]*fill="none" stroke="#2A2E33"[^>]*/>', s)
    assert len(vien) == 2, len(vien)
    s = s.replace(vien[0], set_ + vien[0])
    sung = G.p('M28,-106 C52,-128 66,-154 60,-186 C82,-162 82,-124 54,-96Z', dam, 3.6)      # sừng hàm lớn
    return G.dat(0, 0, 1.08, s[:s.rindex('</g>')] + sung + G.lat(sung) + '</g>')


if __name__ == '__main__':
    G.soi(sys.argv[1], [('tu van', tu_van), ('nguy vuong', nguy_vuong)])
