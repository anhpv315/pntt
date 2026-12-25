"""Vẽ thử Tử Văn Phệ Kim Trùng theo dáng mới: trùng vàng, văn tự màu tím trên thân (user 2026-12-25). Chạy: python3 -B thu_tu_van.py <thư mục>"""
import re
import sys

import dot2 as d
import ghep as G

TIM, SANG = '#6E2FA8', '#C79BEA'
# chữ cổ kiểu triện, toạ độ quanh gốc, khung 22x22
CHU = ('M-9,-9 H9 M0,-9 V10 M-8,0 H8 M-9,10 Q0,4 9,10',
       'M-8,-10 V4 Q-8,10 -2,10 M-8,-4 H6 M8,-10 V10 M1,-1 L4,4',
       'M-10,-8 Q0,-13 10,-8 M-6,-2 H6 V8 H-6 Z M0,-2 V8',
       'M-9,-9 L-3,-4 M9,-9 L3,-4 M-9,1 H9 M0,1 V10 M-7,10 H7')


def chu(x, y, n, k=1, goc=0):
    return G.dat(x, y, k, G.n_(CHU[n], 8, '#FFE9A8') + G.n_(CHU[n], 4.4, TIM), goc)


def tu_van():
    vang, dam = '#E9B83C', '#B9822A'
    s = G.to(d.tam_sac(), {'#DDA93F': vang, '#D5D9E0': vang, '#878D98': vang, '#F6E9C6': '#FFF0B8', '#C8923A': dam, '#A9782E': '#9A6B20',
                           '#E3B23C': vang, '#F8D5DE': '#F1E4FB', '#E29DB2': '#B48AD8', '#D8392F': '#8A3BC0', '#C9503A': '#8A3BC0'})
    s = s.replace('tamsac', 'tuvan')
    canh = chu(58, -188, 0, .95, 8) + chu(82, -154, 1, 1.05, 12) + chu(96, -112, 2, 1, 16) + chu(56, -128, 3, .9, 4)
    vien = re.findall(r'<path d="M45,-246 C50,-258[^>]*fill="none" stroke="#2A2E33"[^>]*/>', s)
    assert len(vien) == 2, len(vien)
    s = s.replace(vien[0], canh + vien[0])
    return s[:s.rindex('</g>')] + chu(0, -96, 2, .9) + '</g>'


if __name__ == '__main__':
    G.soi(sys.argv[1], [('tu van', tu_van)])
