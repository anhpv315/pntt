"""Đợt 2, 3 linh thú trên 25 khung mới (B6, B7). Chạy `python3 -B dot2.py [lô]` -> dot2-<lô>.svg/png.
Mỗi con = khung đổi màu (bảng map hex cũ->mới) + lớp chi tiết riêng (sừng, cánh, mắt, aura) theo mô tả DB."""
import math
import re
import subprocess
import sys

import khung as K
import ve_lua_chon as t
from khung import dat, bong
from net import NET, But
import ghep as G

R = t.D / 'mau-user' / 'khung-roi'
VIEN = '#2A2E33'


def khung(ma, mau=None, tren='', duoi='', k=1):
    """Lấy thân khung user chốt, đổi màu tô (không đổi viền), chèn lớp dưới/trên."""
    f = next(R.glob(f'{ma}-*.svg'))
    x = f.read_text(encoding='utf8')
    i = x.index('>', x.index('<g id="khung-')) + 1
    body = x[i:x.rindex('</g></g></svg>')]
    for a, b_ in (mau or {}).items():
        body = body.replace(f'fill="{a}"', f'fill="{b_}"')
    return lambda: f'<g transform="scale({.96 * k})">{duoi}{body}{tren}</g>'


B = But('d2', VIEN, NET)
p, e, n_ = B.p, B.e, B.n_


def sung(x, y, h=40, w=10, f='#EDE6D2', r=0):
    return dat(x, y, 1, p(f'M{-w} 0Q{-w * .4:.0f} {-h * .6:.0f} 0 {-h}Q{w * .4:.0f} {-h * .6:.0f} {w} 0Z', f, 3.2), r)


def lua(x, y, k=1, f='#F2662B', g='#FFD05A', r=0):
    s = p('M0 0C-22-8-20-34-6-50C-8-34 2-30 6-44C20-26 24-8 0 0Z', f, 3) + p('M0-2C-10-8-8-22 0-30C8-20 8-8 0-2Z', g, 0)
    return dat(x, y, k, s, r)


def canh(x, y, f, d, k=1, tr=False):
    s = p('M0 0C30-40 90-60 140-48C132-28 112-18 120-6C96 0 70 10 40 14Z', f) + p('M22-6C54-30 90-40 118-36C100-20 84-12 70-4Z', d, 0)
    return dat(x, y, k, s if not tr else f'<g transform="scale(-1,1)">{s}</g>')


def mat3(x, y, c='#FFE24A', k=1):
    return dat(x, y, k, e(0, 0, 11, 9, c, 3) + e(0, 0, 3, 7, '#17191F', 0))


# ---------- lô 1: thú, vượn (vẽ lại 2026-12-25 theo ra-soat-dot2.md, skill pntt-linh-thu) ----------
# Khung 01: thân trong nhóm translate(-30,0), đầu trong nhóm con translate(0,-6); mọi toạ độ dưới đây là toạ độ trong các nhóm đó.
DAU01 = '<g transform="translate(0,-6)">'       # mở nhóm đầu khung 01 (chèn ngay sau = nằm sau đầu)
THAN01 = 'M-40,-128'                              # thân + chân khung 01
VIEN01 = 'M0,-232 C46'                            # viền đầu khung 01
TAI01 = ('M34,-222', 'M50,-224')                  # tai ngoài, tai trong
MAT01 = ('M-11,-232', 'M9,-117', 'M0,-131', 'cy="-128"', 'cy="-124"')   # thoi trán, nanh, miệng, ria


def T(s, k=1):
    return f'<g transform="scale({.96 * k})">{s}</g>'


def chen_dau(s, x):
    """Chèn vào đầu nhóm đầu khung 01 (lớp dưới cùng của đầu: bờm, lửa sau đầu)."""
    return s.replace(DAU01, DAU01 + x, 1)


def vay_than(ma, s, mau, y0=-178, y1=-62, x0=-70, x1=168, b=22):
    """Vảy cá chồng hàng, cắt theo thân khung 01, chèn ngay sau đường thân."""
    v = ''
    for i, y in enumerate(range(y0, y1, 15)):
        for x in range(x0 + (b // 2 if i % 2 else 0), x1, b):
            v += f'M{x - b / 2:.0f},{y} C{x - b / 2:.0f},{y + 13} {x + b / 2:.0f},{y + 13} {x + b / 2:.0f},{y} '
    return G.sau(s, THAN01, G.cat(ma, G.duong(s, THAN01), G.n_(v, 2.6, mau)))


def mat_tron(s, f, k=1):
    """Đổi mắt khe dọc (khung 01) sang mắt tròng tròn đơn màu f."""
    s = s.replace('fill="#D3DBE6"', f'fill="{f}"')
    return s.replace('rx="2.6" ry="13"', f'rx="{6 * k:.1f}" ry="{8 * k:.1f}"')


def duoi_bong(f, d):
    """Đuôi xù (sói) phủ lên đuôi mảnh của khung 01; viền hở ở gốc để liền với hông."""
    vo = 'M118,-170 C108,-196 114,-238 138,-272 C146,-262 156,-250 158,-236 C168,-222 170,-196 160,-178 C154,-170 148,-167 140,-166'
    return G.p(vo + 'Z', f, 0) + G.n_(vo, 3.6) + G.n_('M128,-200 C130,-220 136,-240 142,-256 M146,-196 C150,-210 152,-224 150,-236', 2.6, d)


def dau_soi(s, mom, mui='#2B2729'):
    """Đầu sói nhìn thẳng: bỏ mõm tròn, mũi, nanh, ria mèo; mõm dài thon từ giữa hai mắt xuống, mũi to, nanh sói."""
    s = G.bo(s, *MAT01, 'cy="-126"', 'M-9,-141')
    m = G.p('M-15,-184 C-22,-160 -34,-136 -32,-116 C-30,-98 -14,-94 0,-94 C14,-94 30,-98 32,-116 C34,-136 22,-160 15,-184 C8,-190 -8,-190 -15,-184Z', mom, 3.6)
    m += G.p('M-13,-132 C-13,-141 13,-141 13,-132 C13,-124 4,-120 0,-120 C-4,-120 -13,-124 -13,-132Z', mui, 3.2)
    m += G.n_('M0,-120 L0,-112 C-6,-104 -16,-104 -21,-110 M0,-112 C6,-104 16,-104 21,-110', 3.2)
    m += ''.join(G.p(f'M{q - 3},-107 L{q},-97 L{q + 3},-107Z', '#fff', 2.2) for q in (-13, 13))
    return G.sau(s, VIEN01, m)


def hoa_lan():
    """565: quái thú dữ tợn, lân giáp đỏ hồng, há miệng lộ hàm răng nhọn hoắt. Không sừng, không lửa (truyện không tả)."""
    s = G.to(G.doc('01'), {'#F0B72F': '#E0574A', '#B9822A': '#A2302A', '#FFE08A': '#F6B08E', '#D3DBE6': '#FFD25A'})
    s = vay_than('vay-hoalan', s, '#9E2A24')
    s = G.bo(s, 'M9,-117', 'M0,-131', 'cy="-128"', 'cy="-124"', 'M-11,-232')
    mieng = G.p('M-23,-124 C-14,-129 14,-129 23,-124 C21,-106 11,-95 0,-95 C-11,-95 -21,-106 -23,-124Z', '#5A1418', 3.2)
    mieng += ''.join(G.p(f'M{q - 4},-126 L{q},-114 L{q + 4},-126Z', '#fff', 2) for q in (-15, -5, 5, 15))
    mieng += ''.join(G.p(f'M{q - 4},-97 L{q},-108 L{q + 4},-97Z', '#fff', 2) for q in (-10, 0, 10))
    s = G.sau(s, 'cy="-126"', mieng)
    return T(s)


def thien_ho():
    """739: đầu hổ mình ưng, phủ lông vũ, hai cánh, thanh quang quanh mình. Khung 06 chim xòe + đầu hổ (đầu khung 01 thu nhỏ)."""
    s = G.to(G.doc('06'), {'#A9BBCD': '#C98A3A', '#6F849B': '#7A4E22', '#EDF2F7': '#F6EAD0'})
    s = s[:s.index('<g transform="translate(0,-246) rotate(-32)"')]        # bỏ đầu chim (mào, đầu, mắt, mỏ)
    h = G.doc('01')
    h = h[h.index(DAU01) + len(DAU01):h.rindex('</g></g>')]                 # chỉ phần đầu khung 01
    h = G.to(h, {'#F0B72F': '#EE9A2E', '#FFE08A': '#FFF4DE', '#D3DBE6': '#F2D24A'})
    h = G.bo(h, 'M-11,-232', *TAI01)
    h = ''.join(G.e(q, -214, 24, 22, '#EE9A2E', 3.6) + G.e(q, -212, 12, 11, '#2B2729', 0) for q in (-64, 64)) + h
    van = ''.join(G.p(d, '#2B2729', 0) for d in (
        'M-92,-176 L-52,-170 L-90,-160Z', 'M-88,-148 L-58,-146 L-86,-138Z', 'M92,-176 L52,-170 L90,-160Z', 'M88,-148 L58,-146 L86,-138Z',
        'M-14,-230 L14,-230 L10,-224 L-10,-224Z', 'M-12,-216 L12,-216 L9,-211 L-9,-211Z', 'M-30,-228 L-22,-206 L-36,-224Z', 'M30,-228 L22,-206 L36,-224Z'))
    h = G.sau(h, VIEN01, G.cat('van-thienho', G.duong(h, VIEN01), van))
    hao = G.e(0, -170, 196, 150, '#8FE0C0', 0, ex='opacity=".38"')
    # đầu hổ: tâm (0,-161) cỡ .76, đặt vào tâm đầu chim (0,-204); cằm che cổ chim
    return T(hao + s + f'<g transform="translate(0,-82) scale(.76)">{h}</g>')


def tuyet_hong():
    """1043: rất giống sư tử, sống ở hố huyền băng. Lông trắng lam, bờm sư tử ôm đầu, tai tròn, chùm lông chóp đuôi. Không băng rời."""
    s = G.to(G.doc('01'), {'#F0B72F': '#F2F6FA', '#B9822A': '#B5C8DC', '#FFE08A': '#FFFFFF', '#D3DBE6': '#5AB8E8', '#2B2729': '#46607A'})
    s = G.bo(s, *TAI01, 'M-11,-232')
    pts = []
    N = 16
    for i in range(N):
        a0, a1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        am = (a0 + a1) / 2
        x0, y0 = 104 * math.sin(a0), -158 - 98 * math.cos(a0)
        cx, cy = 132 * math.sin(am), -158 - 122 * math.cos(am)
        x1, y1 = 104 * math.sin(a1), -158 - 98 * math.cos(a1)
        pts.append((f'M{x0:.0f},{y0:.0f}' if not i else '') + f' Q{cx:.0f},{cy:.0f} {x1:.0f},{y1:.0f}')
    bom = G.p(''.join(pts) + 'Z', '#C9DCEE', 3.6)
    bom += G.n_(''.join(f'M{96 * math.sin(a):.0f},{-158 - 90 * math.cos(a):.0f} L{112 * math.sin(a):.0f},{-158 - 108 * math.cos(a):.0f} ' for a in (2 * math.pi * (i + .5) / N for i in range(N))), 2.6, '#8FB0CC')
    bom += G.e(-62, -226, 17, 15, '#F2F6FA', 3.6) + G.e(62, -226, 17, 15, '#F2F6FA', 3.6) + G.e(-62, -224, 8, 7, '#46607A', 0) + G.e(62, -224, 8, 7, '#46607A', 0)
    s = chen_dau(s, bom)
    chom = G.p('M133,-238 C122,-252 128,-272 142,-284 C156,-272 162,-252 151,-238 C146,-233 138,-233 133,-238Z', '#C9DCEE', 3.6) + G.n_('M142,-276 L142,-246 M134,-258 L138,-244 M150,-258 L146,-244', 2.4, '#8FB0CC')
    s = G.sau(s, THAN01, chom)
    return T(s)


def cu_lang():
    """1227: cự lang tọa kỵ của Triệu thành chủ (tử bào đại hán), giương nanh múa vuốt. Đầu sói, lông xám, đuôi xù, yên cưỡi."""
    s = G.to(G.doc('01'), {'#F0B72F': '#8C929C', '#B9822A': '#5A5F68', '#FFE08A': '#D8DCE2', '#D3DBE6': '#E8C83A'})
    s = mat_tron(dau_soi(s, '#D8DCE2'), '#E8C83A', .8)
    # chăn yên phủ lưng (cắt theo thân), mặt yên nằm trên sống lưng (lưng khung: (48,-140) -> (118,-168))
    chan = G.p('M60,-176 L126,-202 L128,-132 C110,-124 86,-114 66,-108Z', '#6A3A8A', 3.4) + G.n_('M66,-114 C86,-120 110,-130 128,-138', 5, '#E2B24A')
    yen = G.cat('yen-culang', G.duong(s, THAN01), chan)
    yen += G.p('M66,-147 C67,-158 71,-165 77,-165 C86,-160 100,-165 110,-175 C114,-184 120,-186 122,-180 C124,-174 123,-170 120,-168Z', '#7A4A2A', 3.4)
    s = G.sau(s, 'M116,-114', yen + duoi_bong('#8C929C', '#5A5F68'))   # đuôi sau cùng: cat() kẻ lại viền thân có cả đuôi mảnh cũ
    return T(s)


def ky_lan():
    """1573: chỉ nhắc bản nguyên Chân linh kỳ lân; tả theo dáng kỳ lân thường gặp: một sừng, vảy, bờm lửa, chóp đuôi lửa. Màu tự chọn."""
    s = G.to(G.doc('01'), {'#F0B72F': '#5FB8A0', '#B9822A': '#3A8070', '#FFE08A': '#F4E6B8', '#D3DBE6': '#F2C24A'})
    s = vay_than('vay-kylan', s, '#2F6E60')
    s = G.bo(s, *TAI01, 'M-11,-232', 'cy="-128"', 'cy="-124"')
    lua_ = ''
    for g in (-92, -62, -32, 32, 62, 92):
        a = math.radians(g)
        lua_ += G.lua(74 * math.sin(a), -161 - 60 * math.cos(a), .85, '#F2662B', '#FFD05A', g)
    s = chen_dau(s, lua_)
    sung = G.p('M-12,-226 C-12,-252 -6,-274 2,-292 C8,-272 12,-250 12,-226Z', '#F2C24A', 3.4) + G.n_('M-10,-240 L10,-243 M-7,-256 L8,-259 M-3,-272 L5,-274', 2.4, '#B8862A')
    s = G.sau(s, VIEN01, sung)
    s = G.sau(s, 'M116,-114', G.lua(143, -238, .85, '#F2662B', '#FFD05A', -8))
    return T(s)


def am_thu():
    """1616: giống cự lang phóng to ba bốn lần, lông đen thui, đuôi dài, móng vuốt, răng sắc. Đầu sói, đuôi dài xù; mắt tím tự chọn."""
    s = G.to(G.doc('01'), {'#F0B72F': '#3A3646', '#B9822A': '#221F2A', '#FFE08A': '#5A5468', '#D3DBE6': '#C28CFF', '#2B2729': '#17151D'})
    s = mat_tron(dau_soi(s, '#5A5468', '#17151D'), '#C28CFF', .7)
    s = G.sau(s, 'M116,-114', duoi_bong('#3A3646', '#221F2A'))
    return T(s)


def diep_vi():
    """1955: độc thú, tên = đuôi bướm. Chóp đuôi xòe đôi cánh bướm (hai cánh trên, hai cánh dưới mọc chung một gốc). Màu độc tự chọn."""
    s = G.to(G.doc('01'), {'#F0B72F': '#5E8A3E', '#B9822A': '#36562A', '#FFE08A': '#B8D27A', '#D3DBE6': '#E86AD0'})
    s = G.bo(s, 'M-11,-232')
    c = G.p('M0,0 C-20,4 -38,14 -44,28 C-47,38 -40,44 -32,41 L-30,58 C-23,52 -19,40 -15,30 C-9,20 -4,10 0,0Z', '#7A3EB0', 3.4)   # cánh dưới, có đuôi nhọn
    c += G.p('M0,0 C-6,-24 -26,-52 -54,-60 C-70,-62 -78,-48 -71,-34 C-62,-18 -36,-6 0,0Z', '#9A5AD0', 3.4)                 # cánh trên
    c += G.p('M-54,-60 C-70,-62 -78,-48 -71,-34 C-68,-42 -64,-50 -54,-60Z', '#4A2A78', 0) + G.e(-46, -38, 8, 8, '#F2D04A', 2.4) + G.n_('M-6,-6 L-30,-34 M-8,-4 L-40,-22', 2, '#5A2E8A')
    canh = G.dat(142, -254, .88, c + G.lat(c) + G.e(0, -2, 6, 12, '#36562A', 3))
    s = G.sau(s, 'M116,-114', canh)
    return T(s)


def han_thuy_te():
    """2013/2076: da dày thịt béo, phun hàn khí, lam quang phủ thân, dáng như bò biển; tên "tê" = tê giác.
    Thân lam xám, đầu tê giác (một sừng trên mõm, mắt nhỏ, tai ống), nếp da dày, đuôi ngắn, lam quang sau lưng."""
    s = G.to(G.doc('01'), {'#F0B72F': '#7E9AB2', '#B9822A': '#4E6680', '#FFE08A': '#AFC4D6', '#D3DBE6': '#1E2A36', '#2B2729': '#3A4A5C'})
    s = s.replace('C144,-172 149,-180 152,-192C158,-212 152,-236 142,-250C138,-240 134,-230 133,-220C133,-198 128,-180 118,-168',
                  'C146,-172 152,-178 160,-182C162,-174 156,-166 146,-162C136,-164 126,-166 118,-168')
    d = G.duong(s, VIEN01)
    s = s.replace(d, 'M0,-232 C52,-232 90,-200 90,-158 C90,-116 56,-90 0,-90 C-56,-90 -90,-116 -90,-158 C-90,-200 -52,-232 0,-232Z')
    s = G.bo(s, *TAI01, *MAT01, 'M-9,-141', 'cx="32.6"', 'M-28,-100')
    s = s.replace('rx="13" ry="16"', 'rx="9" ry="10"').replace('rx="2.6" ry="13"', 'rx="4.5" ry="5.5"').replace('M20,-184 L52,-190', 'M24,-178 L48,-182')
    tai = ''.join(G.e(q, -226, 13, 20, '#7E9AB2', 3.6, ex=f'transform="rotate({-24 if q < 0 else 24} {q} -226)"') + G.e(q, -224, 6, 12, '#3A4A5C', 0, ex=f'transform="rotate({-24 if q < 0 else 24} {q} -224)"') for q in (-58, 58))
    s = chen_dau(s, tai)
    mom = G.n_('M-26,-206 C-12,-200 12,-200 26,-206 M-40,-196 C-30,-190 -20,-190 -14,-194 M40,-196 C30,-190 20,-190 14,-194', 2.6, '#4E6680')
    s = G.sau(s, 'cy="-126"', mom)
    s = s.replace('cx="0" cy="-126" rx="36" ry="26"', 'cx="0" cy="-118" rx="50" ry="32"')
    sung = G.p('M-17,-138 C-15,-170 -6,-198 4,-218 C7,-196 13,-168 17,-138Z', '#ECE4D0', 3.4)
    sung += G.e(-17, -112, 5, 4, '#3A4A5C', 0) + G.e(17, -112, 5, 4, '#3A4A5C', 0) + G.n_('M-24,-100 C-8,-94 8,-94 24,-100', 3.2)
    s = G.sau(s, 'cy="-118"', sung)
    nep = G.n_('M58,-150 C70,-120 70,-90 62,-56 M98,-162 C104,-146 104,-132 98,-118 M-60,-44 C-50,-38 -36,-38 -26,-44 M26,-44 C36,-38 50,-38 60,-44 M112,-56 C122,-50 136,-50 146,-56', 3, '#4E6680')
    s = G.sau(s, THAN01, G.cat('nep-te', G.duong(s, THAN01), nep))
    hao = G.e(14, -128, 196, 150, '#9FD4F4', 0, ex='opacity=".4"')
    return T(hao + s)


def tu_quang():
    """2123-2125: quái vật vàng sẫm khổng lồ, hơn mười mắt lồi trên đỉnh đầu phun quang năm màu, sỏi đá trên thân, mặt dữ tợn.
    Bỏ tai; 11 mắt (2 mắt chính + 9 mắt trên đỉnh đầu, tròng năm màu); đá cắt theo thân."""
    s = G.to(G.doc('01'), {'#F0B72F': '#B38A2A', '#B9822A': '#765614', '#FFE08A': '#D9B866', '#D3DBE6': '#FFF6D2'})
    s = G.bo(s, *TAI01, 'M-11,-232', 'M20,-184', 'cx="32.6"', 'rx="2.6" ry="13"', 'cy="-128"', 'cy="-124"')
    nam = ('#E8453A', '#F2C230', '#4FBF6A', '#3E8EE0', '#A86AE0')

    def m(x, y, r, i):
        return G.e(x, y, r, r * 1.05, '#FFF6D2', 3.2) + G.e(x, y + r * .1, r * .56, r * .6, nam[i % 5], 0) + G.e(x, y + r * .1, r * .24, r * .28, '#2A2E33', 0)
    s = s.replace('rx="13" ry="16"', 'rx="15" ry="15"')
    ms = ''.join(m(x, y, r, i) for i, (x, y, r) in enumerate(((-52, -224, 12), (-18, -238, 12), (18, -238, 12), (52, -224, 12), (-34, -204, 10), (0, -212, 10), (34, -204, 10), (-72, -194, 9), (72, -194, 9))))
    ms += ''.join(G.e(x, -163, 7.5, 8, nam[i], 0) + G.e(x, -163, 3.4, 3.8, '#2A2E33', 0) for i, x in ((3, -36), (0, 36)))
    s = s[:s.rindex('</g></g>')] + ms + s[s.rindex('</g></g>'):]      # mắt nằm trên cùng của đầu
    s = s.replace('M9,-117 L13,-106 L17,-116Z', 'M8,-118 L13,-102 L19,-117Z')
    da = ''
    for j, (x, y, r) in enumerate(((36, -150, 18), (80, -160, 20), (122, -150, 15), (8, -92, 14), (66, -112, 16), (138, -90, 12), (-50, -60, 12), (40, -40, 11))):
        q = [(x + r * (1 + .22 * math.sin(3 * k + j)) * math.cos(k * math.pi / 3 + j * .4), y + r * .8 * (1 + .22 * math.cos(2 * k + j)) * math.sin(k * math.pi / 3 + j * .4)) for k in range(6)]
        da += G.p('M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in q) + 'Z', '#8E7B58' if j % 2 else '#7A6A4E', 3) + G.n_(f'M{x - r * .4:.0f},{y - r * .2:.0f} L{x:.0f},{y + r * .1:.0f} L{x + r * .2:.0f},{y + r * .4:.0f}', 2, '#4E4232')
    s = G.sau(s, THAN01, G.cat('da-tuquang', G.duong(s, THAN01), da))
    return T(s)


def gay(x1, y1, x2, y2, w, f, vong=()):
    """Cây gậy/cán: viền + lõi, đầu bo tròn; vong = các vị trí t (0..1) có đai."""
    d = f'M{x1},{y1} L{x2},{y2}'
    s = G.n_(d, w + 7.2, VIEN) + G.n_(d, w, f)
    for t_ in vong:
        x, y = x1 + (x2 - x1) * t_, y1 + (y2 - y1) * t_
        s += G.n_(f'M{x - w * .55:.1f},{y:.1f} L{x + w * .55:.1f},{y:.1f}', 3, VIEN)
    return s


def moc_vien():
    """1312: lông trắng bạch, cao bảy tám trượng, mỗi con cầm một cây hoàng sắc đại côn, ánh mắt rực sáng. Gậy vàng nắm tay phải."""
    s = G.to(G.doc('04'), {'#53565F': '#F1F0EA', '#757983': '#DCDAD0', '#6B6F79': '#CFCDC4', '#B3A299': '#E4C8B4', '#CDBDB3': '#F2DED0', '#7FD26A': '#9BE05A'})
    s = G.truoc(s, '<path d="M76,-68', gay(62, -296, 92, -2, 13, '#E8B83A', (.08, .5, .92)))
    return T(s)


def oan_vien():
    """1377-1378: yêu hầu cao vài thước, đầu có bốn tai, cầm thạch mâu thô ráp tỏa bạch quang nhạt, lông vàng thẫm.
    Bốn tai: đôi tai khung + đôi tai trên đỉnh đầu, cùng mọc từ đầu; mâu đá nắm tay phải, quầng sáng trắng ôm mũi mâu."""
    s = G.to(G.doc('04'), {'#53565F': '#A87A22', '#757983': '#D2AE62', '#6B6F79': '#8A6218', '#B3A299': '#D9B89A', '#CDBDB3': '#EED6C0', '#7FD26A': '#F0E04A'})
    h = '<g transform="translate(0,-66) scale(.86)" >'
    tai = ''.join(G.e(q, -246, 19, 23, '#A87A22', 3.6, ex=f'transform="rotate({-34 if q < 0 else 34} {q} -246)"') + G.e(q, -245, 9, 12, '#D9B89A', 3, ex=f'transform="rotate({-34 if q < 0 else 34} {q} -245)"') for q in (-70, 70))
    s = s.replace(h, h + tai, 1)
    mui = 'M104,-300 L90,-266 L102,-250 L118,-252 L124,-270Z'
    mau = G.p('M108,-314 C80,-300 74,-256 96,-236 C114,-226 136,-240 136,-266 C136,-290 126,-308 108,-314Z', '#FFFFFF', 0, ex='opacity=".55"')
    mau += gay(110, -252, 84, 0, 10, '#8A7A66', (.3, .7)) + G.p(mui, '#C9C4BA', 3.4) + G.n_('M100,-280 L110,-264 L106,-254', 2.2, '#8A8478')
    s = G.truoc(s, '<path d="M76,-68', mau)
    return T(s)


# ---------- lô 2: chim (vẽ lại 2026-12-25 theo ra-soat-dot2.md, skill pntt-linh-thu) ----------
# Khung 06/07: đầu = từ '<g transform="translate(0,-246) rotate(-32)"' tới hết, tâm (0,-201), rộng ±62; thân 06 ellipse cy -108, 07 ellipse cy -104.
DAU_CHIM = '<g transform="translate(0,-246) rotate(-32)"'
GUONG = '<g transform="scale(-1,1)" >'


def tach_dau(ma, mau_than=None, mau_dau=None):
    """Tách khung chim thành (thân, đầu); đầu dời về tâm (0,0) để đặt lại bằng G.dat."""
    s = G.doc(ma)
    i = s.index(DAU_CHIM)
    return G.to(s[:i], mau_than), f'<g transform="translate(0,201)">{G.to(s[i:], mau_dau or mau_than)}</g>'


def ong(d, w, f):
    """Ống liền (cổ, tay): viền + lõi, đầu bo tròn."""
    return G.n_(d, w + 7.2, VIEN) + G.n_(d, w, f)


def ben_phai(s, moc, mau):
    """Đổi màu riêng bản lật (bên trái người xem) của nhóm gương chứa mốc."""
    j = s.index(moc, s.index(moc) + 1)
    a = s.rindex(GUONG, 0, j)
    b = s.index('</g>', j) + 4
    return s[:a] + G.to(s[a:b], mau) + s[b:]


def cat2(s, moc, ten, nd):
    """Hoa văn cắt theo một path có ở cả hai bên (bản gốc và bản lật)."""
    d = G.duong(s, moc)
    el = re.search(r'<path d="' + re.escape(d) + r'"[^>]*/>', s).group(0)
    k = iter(range(1, 9))
    return re.sub(re.escape(el), lambda m: m.group(0) + G.cat(f'{ten}{next(k)}', d, nd), s)


def nhieu_dau(than, dau, cho, co, ma_than, w=30):
    """Nhiều đầu: mỗi đầu một cổ mọc từ ngực (gốc cổ chèn trước ellipse thân để thân che). cho: [(x, y, k, xoay)]."""
    goc = 'cy="-108"' if ma_than == '06' else 'cy="-104"'
    cs = ''.join(ong(f'M{x * .12:.0f},-150 Q{x * .5:.0f},{(y - 150) / 2 - 20:.0f} {x},{y}', w * k / .7, co) for x, y, k, r in cho)
    i = than.index('<ellipse cx="0" ' + goc)
    return than[:i] + cs + than[i:] + ''.join(G.dat(x, y, k, dau, r) for x, y, k, r in cho)


def song_thu_vu():
    """135, 244: quái ưng hai đầu bốn mắt, lớn chở hai người, lông xám dài, móng như liêm đao. Hai cổ từ ngực, vuốt liềm."""
    m = {'#A9BBCD': '#8E8E94', '#6F849B': '#55565E', '#EDF2F7': '#C9C9CE', '#E0A63A': '#E8C23A'}
    than, dau = tach_dau('06', m)
    s = nhieu_dau(than, dau, [(-56, -226, .68, -14), (56, -226, .68, 14)], '#8E8E94', '06')
    liem = ''.join(G.p(f'M{q - 2},-6 C{q + 18 * h},-4 {q + 22 * h},10 {q + 14 * h},20 C{q + 14 * h},10 {q + 8 * h},4 {q - 2},2Z', '#3A3A40', 2.6) for q, h in ((-34, -1), (-24, -.3), (-14, .4), (14, -.4), (24, .3), (34, 1)))
    return T(s + liem)


def thanh_cuc():
    """468: to bằng nắm tay, mỏ sắc, cánh cứng, thanh quang. Chim đậu nhỏ xanh, mỏ nhọn sẫm dài hơn khung."""
    s = G.to(G.doc('07'), {'#A9BBCD': '#3F9AA8', '#6F849B': '#246878', '#EDF2F7': '#D2EEEA', '#E0A63A': '#F2E25A', '#E2A448': '#3A3F48'})
    s = s.replace(G.duong(s, 'M-13,-186'), 'M-10,-188 C-4,-192 4,-192 10,-188 C8,-170 3,-156 0,-146 C-3,-156 -8,-170 -10,-188Z')
    return T(s, .78)


def loi_bang():
    """531: bằng thượng cổ, tốc độ top mười, lôi quang điện hỏa; di hài xương bạc. Chim bằng bạc tím, đường sét chạy trong lông cánh."""
    s = G.to(G.doc('06'), {'#A9BBCD': '#8C84C2', '#6F849B': '#4E4592', '#EDF2F7': '#E8E8F2', '#E0A63A': '#F6E04A'})
    set_ = G.n_('M104,-190 L122,-206 L120,-194 L142,-222 M104,-150 L124,-158 L122,-148 L146,-160 M90,-104 L108,-110 L106,-100 L128,-108', 4.4, '#FFE65A')
    s = cat2(s, 'M30,-140 C50,-200', 'set-loibang', set_)
    return T(s)


def ly():
    """776: linh điểu vàng kim dò sương. Chim đậu vàng kim."""
    return T(G.to(G.doc('07'), {'#A9BBCD': '#E8C23A', '#6F849B': '#B88E1A', '#EDF2F7': '#FFF1B0', '#E0A63A': '#C8502A'}))


def hao_duong():
    """897-898: dài một trượng, lông đuôi hơn nửa thân, giống khổng tước to lớn đỏ rực, cánh đỏ hồng. Khung khổng tước đổi toàn bộ sang đỏ."""
    return T(G.to(G.doc('08'), {'#3FA088': '#D8352A', '#EBBB45': '#F57A6E', '#2E86AB': '#C8201E', '#1C5575': '#7A1010', '#F0A92B': '#FFD04A', '#E2A448': '#F2B03A'}))


def vien_thuu():
    """850-851: đầu vượn thân chim, cánh dài hơn hai trượng, có cánh tay vượn, lợi trảo; bóng xám nâu.
    Thân chim xòe (06) + đầu vượn (đầu khung 04 đúng chỗ đầu chim) + hai tay vượn mọc từ vai (gốc tay sau thân)."""
    long_, da = '#7A6A58', '#C8A88A'
    than, _ = tach_dau('06', {'#A9BBCD': long_, '#6F849B': '#4E4234', '#EDF2F7': '#CDBBA4'})
    v = G.doc('04')
    dau = G.to(v[v.index('<g transform="translate(0,-66) scale(.86)" >'):], {'#53565F': long_, '#6B6F79': '#5E5040', '#B3A299': da, '#CDBDB3': '#DCC0A4', '#7FD26A': '#F0B83A'})
    tay = ''.join(ong(f'M{q * 30},-150 C{q * 54},-136 {q * 62},-110 {q * 60},-84', 22, long_) + G.e(q * 60, -76, 15, 14, da, 3.6) for q in (-1, 1))
    i = than.index('<ellipse cx="0" cy="-108"')
    return T(than[:i] + tay + than[i:] + dau)


def o_phung():
    """894: linh cầm hỏa thuộc tính, nhánh hỏa phượng. Khung chim lửa: lông đen, mào và đuôi lửa cam."""
    s = G.doc('05')
    a, b, c = s.index('M30,-140'), s.index('<g transform="translate(-22,-238)'), s.index('M-62,-198')
    a = s.rindex('<path', 0, a)
    c = s.rindex('<path', 0, c)
    lua_ = {'#BCC7D4': '#F2662B', '#FAFCFE': '#FFC94A', '#E3E9F0': '#F2662B'}
    s = G.to(s[:a], lua_) + G.to(s[a:b], {'#BCC7D4': '#2E2A33', '#FAFCFE': '#4A4452', '#8E9DAF': '#5E5668', '#E3E9F0': '#3A3540'}) + G.to(s[b:c], lua_) + G.to(s[c:], {'#E3E9F0': '#3A3540', '#FAFCFE': '#F2662B', '#8FA9C9': '#FF9A3A', '#7E8C9E': '#E8A43A'})
    return T(s)


def dau_meo_tron(mau, ten, van):
    """Đầu thú họ mèo (đầu khung 01, tâm (0,-161)) với tai tròn và hoa văn cắt theo viền đầu."""
    h = G.doc('01')
    h = h[h.index(DAU01) + len(DAU01):h.rindex('</g></g>')]
    h = G.bo(G.to(h, mau), 'M-11,-232', *TAI01)
    h = ''.join(G.e(q, -214, 24, 22, mau['#F0B72F'], 3.6) + G.e(q, -212, 12, 11, '#2B2729', 0) for q in (-64, 64)) + h
    return G.sau(h, VIEN01, G.cat(ten, G.duong(h, VIEN01), van))


def bao_cam():
    """1222: thân phủ lông lục, đầu báo dữ tợn, hai cánh, kịch độc; DB: cánh một vàng một trắng, mắt tử hồng.
    Thân chim xòe lục + đầu báo đốm; cánh trái của nó (bên phải người xem) vàng, cánh phải trắng."""
    than, _ = tach_dau('06', {'#A9BBCD': '#E8C23A', '#6F849B': '#3E6E34', '#EDF2F7': '#F6E08A'})
    than = ben_phai(than, 'M30,-140 C50,-200', {'#E8C23A': '#F4F4F0', '#F6E08A': '#E2E4DE', '#3E6E34': '#B8BCB4'})
    than = re.sub(r'(<ellipse cx="0" cy="-108"[^>]*fill=")#[0-9A-F]{6}', r'\g<1>#5E9E4A', than)
    dom = ''.join(G.e(x, y, 7, 5.5, '#4A3420', 0) for x, y in ((-56, -190), (-70, -160), (-40, -150), (56, -190), (70, -160), (40, -150), (-22, -218), (22, -218), (0, -228), (-40, -214), (40, -214)))
    h = dau_meo_tron({'#F0B72F': '#E8B84A', '#FFE08A': '#FFF4DE', '#D3DBE6': '#D04A9A'}, 'dom-baocam', dom)
    return T(than + f'<g transform="translate(0,-82) scale(.76)">{h}</g>')


def hai_dau():
    """1297: dài hơn trăm trượng, toàn thân óng ánh vàng, hai đầu. Hai cổ từ ngực."""
    m = {'#A9BBCD': '#F0C84A', '#6F849B': '#C79A1E', '#EDF2F7': '#FFF2B8', '#E0A63A': '#C8502A', '#E2A448': '#E8803A'}
    than, dau = tach_dau('06', m)
    return T(nhieu_dau(than, dau, [(-56, -226, .68, -14), (56, -226, .68, 14)], '#F0C84A', '06'))


def cuu_dau():
    """1466: hung điểu chín đầu (di hài xương trắng), sát khí. Chín cổ mọc từ ngực xòe hình quạt, hai lớp; lông sẫm, mắt đỏ (tự chọn)."""
    m = {'#A9BBCD': '#5A4A66', '#6F849B': '#33283D', '#EDF2F7': '#8E7AA0', '#E0A63A': '#F0504A'}
    than, dau = tach_dau('07', m)
    cho = []
    for i, g in enumerate(range(-72, 73, 18)):
        r = 128 if i % 2 == 0 else 96
        a = math.radians(g)
        cho.append((round(r * math.sin(a)), round(-150 - r * math.cos(a)), .4, g * .5))
    cho.sort(key=lambda c: -math.hypot(c[0], c[1] + 150))   # cổ dài vẽ trước, cổ ngắn đè lên
    return T(nhieu_dau(than, dau, cho, '#5A4A66', '07', 26))


def song_ung():
    """1496: ưng trắng hai đầu, to ba bốn trượng, mặc chiến giáp trắng, hai cự trảo bọc chỉ sáo kim loại sắc. Khung chim đậu, hai cổ, giáp ngực, bao vuốt."""
    m = {'#A9BBCD': '#E4E8EE', '#6F849B': '#A8B4C4', '#EDF2F7': '#FFFFFF', '#E0A63A': '#E8A93A', '#E2A448': '#E8B83A'}
    than, dau = tach_dau('07', m)
    giap = G.p('M-44,-150 C-22,-162 22,-162 44,-150 L40,-92 C22,-80 -22,-80 -40,-92Z', '#F4F6FA', 3.4) + G.n_('M-42,-130 C-20,-138 20,-138 42,-130 M0,-158 L0,-84', 3, '#B8C0CC') + G.e(0, -132, 7, 7, '#E2B24A', 2.6)
    than = G.sau(than, 'M-20,-118', giap)
    s = nhieu_dau(than, dau, [(-52, -222, .66, -14), (52, -222, .66, 14)], '#E4E8EE', '07')
    sao = ''.join(G.p(f'M{q - 7},-6 L{q + 7},-6 L{q + 4},6 L{q},12 L{q - 4},6Z', '#B8C0CC', 2.6) for q in (-37, -24, -11, 11, 24, 37))
    return T(s + sao)


def nhan_dien():
    """1555: ma cầm dáng đại bàng mặt nữ nhân, bốn mắt bích lục, lông đen trắng. Mặt người làm đầu, tóc đen ôm mặt, bốn mắt lục."""
    than, _ = tach_dau('07', {'#A9BBCD': '#33353C', '#6F849B': '#17191F', '#EDF2F7': '#F4F4F6'})
    toc = G.p('M-50,-196 C-56,-250 -24,-262 0,-262 C24,-262 56,-250 50,-196 C54,-170 58,-150 50,-132 C40,-140 34,-150 30,-160 L-30,-160 C-34,-150 -40,-140 -50,-132 C-58,-150 -54,-170 -50,-196Z', '#17191F', 3.6)
    mat_ = G.e(0, -200, 40, 46, '#F2D6C2', 3.4)
    mai = G.p('M-40,-206 C-40,-240 -16,-250 0,-250 C16,-250 40,-240 40,-206 C30,-224 14,-230 0,-226 C-14,-230 -30,-224 -40,-206Z', '#17191F', 3)
    mat4 = ''.join(G.e(q, y, 6.5, 7.5, '#3EBF8E', 2.6) + G.e(q, y + .5, 2.6, 3.4, '#17191F', 0) for q in (-17, 17) for y in (-206, -186))
    mieng = G.p('M-7,-168 C-3,-171 3,-171 7,-168 C4,-164 -4,-164 -7,-168Z', '#C8505A', 2.2)
    return T(than + toc + mat_ + mai + mat4 + mieng)


def ma_yen():
    """1559: chim nhỏ đậu vai, bay xuyên vách khí đen. Chim đậu nhỏ đen tím, mắt tím (tự chọn); không khói rời."""
    return T(G.to(G.doc('07'), {'#A9BBCD': '#4A4458', '#6F849B': '#28232F', '#EDF2F7': '#8B8296', '#E0A63A': '#D86AF0', '#E2A448': '#5E5468'}), .7)


def bach_hac():
    """1751: hạc trắng như tuyết, ngậm hộp gỗ (đen) trong mỏ. Dáng hạc: chân dài, cổ dài, đầu nhỏ mào đỏ, chót cánh đen, hộp ngậm ở mỏ."""
    than, _ = tach_dau('07', {'#A9BBCD': '#FFFFFF', '#6F849B': '#C8CED8', '#EDF2F7': '#F6F7F9'})
    i = than.index('<ellipse cx="0" cy="-104"')
    chan, than = than[:i], than[i:]
    den = G.p('M20,-64 L34,-80 L42,-62 L54,-84 L62,-64 L74,-90 L80,-66 L100,-80 L100,0 L20,0Z', '#2A2A30', 0)
    than = cat2(than, 'M36,-160', 'chot-hac', den)
    duoi = G.to(chan[chan.index('<g transform="translate(0,-72) rotate(-24)"'):chan.index('<path d="M24,-46')], {'#C8CED8': '#2A2A30'})
    chan_dai = ''.join(G.n_(f'M{q * 16},-104 L{q * 18},-4 M{q * 18 - 12},2 L{q * 18},-6 L{q * 18 + 12},2', 10, VIEN) + G.n_(f'M{q * 16},-104 L{q * 18},-4 M{q * 18 - 12},2 L{q * 18},-6 L{q * 18 + 12},2', 4, '#4A4A52') for q in (-1, 1))
    co = ong('M0,-150 C-16,-200 16,-236 0,-272', 24, '#FFFFFF')
    dau = G.e(0, -286, 36, 33, '#FFFFFF', 3.6)
    dau += G.cat('mao-hac', 'M-36,-286 A36,33 0 1 1 36,-286 A36,33 0 1 1 -36,-286Z', G.e(0, -318, 20, 14, '#D8322A', 0))
    dau += G.e(-15, -288, 5, 6, '#17191F', 0) + G.e(15, -288, 5, 6, '#17191F', 0)
    hop = G.p('M-26,-234 L26,-234 L26,-198 L-26,-198Z', '#3A2A22', 3.4) + G.n_('M-26,-224 L26,-224', 2.6, '#1E1612') + G.e(0, -214, 4, 4, '#C9A24A', 2)
    mo = G.p('M-9,-276 C-3,-280 3,-280 9,-276 L2,-230 L0,-224 L-2,-230Z', '#D8C89A', 3)
    body = f'<g transform="translate(0,-70) scale(.86)">{duoi}{co}{than}</g>'
    return T(chan_dai + body + f'<g transform="translate(0,-70) scale(.86)">{hop}{dau}{mo}</g>')


# ---------- lô 3: rắn, giao, rùa, cóc ----------
import dot1 as D1


def ran(f, k, d, mat='#F0B73C', tren='', v=None):
    return K.ran(K.M(f, k, d, v=v, mat=mat)) + tren


def giao(**mau):
    return D1.nhuom(t.giao_cuon, **mau)


def hoa_mang():
    """442, 472: hỏa mãng của Cực Âm, thân có hồng quang đẩy hàn khí. Rắn đỏ, vằn lửa cam (đổi đốm thoi của khung thành vệt lửa); không lửa rời."""
    s = ran('#C8402A', '#F6C25A', '#7A1E14', '#FFE04A', v='#F6922B')
    return re.sub(r'<path d="M(-?\d+) (-?\d+)L-?\d+ -?\d+L-?\d+ -?\d+L-?\d+ -?\d+Z" fill="#F6922B"',
                  lambda m: (lambda x, y: f'<path d="M{x - 12} {y + 8}C{x - 11} {y - 2} {x - 3} {y - 4} {x} {y - 12}C{x + 4} {y - 4} {x + 12} {y - 2} {x + 12} {y + 8}Z" fill="#F6922B"')(int(m.group(1)), int(m.group(2)) + 9), s)


def ngan_giap():
    """171: rắn lớn màu bạc, trên đầu có sừng (DB: sừng đen). Sừng cong mọc từ đỉnh đầu (đỉnh đầu khung rắn y -320)."""
    return G.p('M-10,-306 C-9,-330 -4,-348 3,-362 C7,-346 10,-328 10,-306Z', '#23262E', 3.4) + ran('#C9D2DC', '#F2F5F8', '#8794A4', '#E8D24A')   # sừng trước: đầu che chân sừng


def huyet_tuyen():
    """173: chỉ nhắc nội đan; giao đỏ máu, vằn tuyến máu."""
    return giao(MUC='#A82838', MUC2='#7A1A28', MUC3='#4A0E18', BUNG='#F2C2B0', VAN='#D8586A')


def han_giao():
    """465, 470: tiểu giao trắng dài mấy trượng, phun bạch quang hàn khí."""
    return giao(MUC='#EEF4F8', MUC2='#C8D6E2', MUC3='#98ABBE', BUNG='#FFFFFF', VAN='#B8CCE0', BOM='#BFE6FA')


def dia_giao():
    """1217: yêu thú cấp thấp, lấy gân; giao nâu đất."""
    return giao(MUC='#9A7A4A', MUC2='#6E5230', MUC3='#463018', BUNG='#E6D0A0', VAN='#B8985E', BOM='#6E5230')


def phi_xa():
    """1823: óng lam, dài ba thước, sau lưng một đôi cánh băng trong suốt. Hai cánh mọc hai bên cổ, gốc khuất sau cổ."""
    c = canh(34, -132, '#DDF4FF', '#9ED4EE', .82) + canh(26, -132, '#DDF4FF', '#9ED4EE', .82, True)
    return f'<g opacity=".92">{c}</g>' + ran('#3E7ED0', '#CFE6FA', '#234E92', '#F2F8FF')


def giao_long_trang():
    """2180: giao long màu trắng, dài mấy chục trượng."""
    return khung('11', {'#4F7DAE': '#F2F4F8', '#3E6893': '#B8C2D0', '#EFE3C2': '#E8F0F8'})()


# Khung 12 rùa: mai 'M-112,-50' đỉnh y -200; vân mai 'M-30,-180' và 'M48,-146'; viền mai 'M-112,-62'; đầu trong nhóm translate(0,-78) scale(1.36), đỉnh đầu y -141.
MAI = 'M-112,-50 C-116'
VIEN_MAI = '<path d="M-112,-62'
DAU_RUA = '<g transform="translate(0,-78) scale(1.36)" >'


def rua_(mau):
    return G.to(G.doc('12'), mau)


def thanh(c, mai, cua='#2A2420'):
    """Toà thành đặt trên đỉnh mai: chèn TRƯỚC mai để mai che chân thành (đáy thành y -186)."""
    s = G.p('M-54,-186 L-54,-228 L54,-228 L54,-186Z', c, 3.4)
    s += ''.join(G.p(f'M{x},-228 L{x},-238 L{x + 12},-238 L{x + 12},-228Z', c, 3) for x in (-54, -30, 18, 42))
    s += G.p('M-18,-186 L-18,-250 L18,-250 L18,-186Z', c, 3.4) + G.p('M-26,-248 L0,-272 L26,-248Z', mai, 3.4)
    s += G.p('M-8,-196 L-8,-212 C-8,-220 8,-220 8,-212 L8,-196Z', cua, 0) + ''.join(G.p(f'M{x},-216 L{x},-206 L{x + 7},-206 L{x + 7},-216Z', cua, 0) for x in (-44, -30, 24, 38))
    return s


def ly_quy():
    """465, 469: rùa lớn, mắt nhỏ xanh biếc; DB: trong suốt. Mai lam trong (hơi trong suốt), mắt xanh biếc."""
    s = rua_({'#8DAF8C': '#CDEBFA', '#7C9A78': '#9ACBE6', '#587A5E': '#7FB8DA', '#D9E6C6': '#EAF6FC', '#E3B23C': '#1FB89A'})
    return T(s.replace(f'fill="#7FB8DA"', 'fill="#7FB8DA" fill-opacity=".85"', 1))


def tham_linh():
    """1218: rùa khổng lồ viễn cổ, trên lưng xây cả toà cự thành (Huyền Vũ Thành) di động trên biển. Thành nằm trên đỉnh mai."""
    s = rua_({'#8DAF8C': '#6F8A72', '#7C9A78': '#4F6A56', '#587A5E': '#34503C'})
    return T(G.truoc(s, '<path d="' + MAI, thanh('#A89E8A', '#5A6A7A')))


def thach_nguyen():
    """1686: cự quy, trên lưng hơn mười xúc tu, phun cột sáng lam. 11 xúc tu mọc từ mặt mai (gốc có khoanh), cong lên."""
    s = rua_({'#8DAF8C': '#4F8A9A', '#7C9A78': '#34687A', '#587A5E': '#1F4A5A', '#D9E6C6': '#BFE0E6'})
    xt = ''
    for i in range(11):
        u = (i - 5) / 5
        x, y = 84 * u, -186 + 30 * u * u
        a = u * 1.0
        hx, hy = x + 54 * math.sin(a), y - 54 * math.cos(a)
        d = f'M{x:.0f},{y:.0f} C{x + 20 * math.sin(a) - 8:.0f},{y - 30:.0f} {hx - 16 * math.cos(a):.0f},{hy + 20:.0f} {hx:.0f},{hy:.0f} q{4 if u >= 0 else -4},-6 {9 if u >= 0 else -9},-3'
        xt += ong(d, 8, '#B08ADA') + G.e(x, y, 9, 6, '#5A3E8A', 3)
    return T(G.truoc(s, VIEN_MAI, xt))


def huyen_vu():
    """DB 1727: cự quy như lục địa, đầu hơn mười sừng cong, cổ vảy đen, mang thành đen trên lưng (dòng sau của Tham Linh).
    11 sừng cong mọc quanh đỉnh đầu (gốc khuất sau đầu), thành đen trên đỉnh mai; cổ khuất sau đầu nên không vẽ vảy cổ."""
    s = rua_({'#8DAF8C': '#4A5866', '#7C9A78': '#2E3844', '#587A5E': '#1E2630', '#D9E6C6': '#6A7684', '#E3B23C': '#E8C040'})
    s = G.truoc(s, '<path d="' + MAI, thanh('#3E4250', '#23252E', '#101114'))
    sg = ''
    for g in range(-75, 76, 15):
        a = math.radians(g)
        x, y = 40 * math.sin(a), -2 - 36 * math.cos(a)
        sg += G.dat(x, y, 1, G.p('M-6,0 C-6,-12 -2,-22 6,-28 C4,-20 5,-10 6,0Z', '#CFC6AE', 2.8), g)
    return T(s.replace(DAU_RUA, DAU_RUA + sg, 1))


def cu_quy():
    """Cự quy Linh giới: không có mô tả; rùa lớn vàng đất."""
    return T(rua_({'#8DAF8C': '#B89A4A', '#7C9A78': '#8A6E2E', '#587A5E': '#5E4818'}))


def quy_khoi_loi():
    """814: rùa khôi lỗi, phun băng trùy, quang trụ lam. Thân kim loại lam, đinh tán ở góc vân mai và viền mai, khớp nối ở chân, mắt sáng lam."""
    s = rua_({'#8DAF8C': '#9AB0C4', '#7C9A78': '#6E8CA8', '#587A5E': '#4E6A86', '#D9E6C6': '#C8D4E0', '#E3B23C': '#5AD0FF'})
    dinh = ''.join(G.e(x, y, 4, 4, '#DDE6EE', 2) for x, y in ((-30, -180), (30, -180), (48, -146), (-48, -146), (30, -112), (-30, -112), (88, -150), (-88, -150), (106, -82), (-106, -82)))
    dinh += ''.join(G.e(x, -56 + abs(x) * .04, 3.4, 3.4, '#6E8CA8', 1.8) for x in (-90, -54, -18, 18, 54, 90))
    s = G.truoc(s, DAU_RUA, dinh)
    s = cat2(s, 'M44,-50', 'khop-quy', G.n_('M40,-16 L110,-16', 3, '#4E6A86'))
    dd = G.duong(s, 'M-48,-2 C-50,-34')
    s = G.sau(s, 'M-48,-2 C-50,-34', G.cat('tam-dau-quy', dd, G.n_('M-34,-46 C-40,-20 -40,10 -30,40 M34,-46 C40,-20 40,10 30,40', 2.6, '#4E6A86') + ''.join(G.e(q, -30, 2.6, 2.6, '#DDE6EE', 1.6) for q in (-40, 40))))
    return T(s)


def thiem_co():
    """706: cổ thú dạng cóc lửa, một thân Thiên Lân Yêu Hỏa. Cóc đỏ (giữ màu khung), lửa bám lưng (gốc khuất sau đầu), mắt hổ phách; bỏ đá."""
    s = G.to(G.doc('13'), {'#54C779': '#FFC23A', '#F6A53C': '#FFB03A'})
    l = ''.join(G.lua(x, y, k, '#F2662B', '#FFD05A', r) for x, y, k, r in ((-92, -150, .9, -40), (-62, -186, 1.05, -20), (0, -196, 1.2, 0), (62, -186, 1.05, 20), (92, -150, .9, 40)))
    i = s.index('/>') + 2          # sau bóng đổ
    return T(s[:i] + l + s[i:])


# ---------- lô 4: giáp xác, trùng, hoa, cá (vẽ lại 2026-12-25 theo ra-soat-dot2.md, skill pntt-linh-thu) ----------
def canh_xoay(x, y, k, r, f, d, lat_=False, mo=1):
    """Cánh trùng trong mờ mọc từ (x, y), xoay r độ; lat_ = cánh bên trái người xem."""
    c = G.dat(0, 0, 1, canh(0, 0, f, d, k), r)
    c = G.lat(c) if lat_ else c
    return f'<g transform="translate({x},{y})" opacity="{mo}">{c}</g>'


def hai_canh(x, y, k, r, f, d, mo=.9):
    return canh_xoay(x, y, k, r, f, d, False, mo) + canh_xoay(-x, y, k, r, f, d, True, mo)


def hat():
    """1062: bọ cạp hai đuôi, bốn cánh, lưng có quái văn giống mặt người; ấu trùng.
    Hai đuôi (đuôi khung + bản lật, cùng gốc sau thân, xoè ra hai bên), bốn cánh trong mờ mọc sau lưng, văn mặt người sẫm trên mai phía trên mắt."""
    s = G.to(G.doc('17'), {'#D9B563': '#D98A3A', '#94702F': '#7A4418', '#F6E7B8': '#FFE0A8'})
    a = s.index('<g transform="translate(-33.3,-218.8)')
    m = re.search(r'<ellipse cx="24" cy="-96"[^>]*/>', s)
    duoi = s[a:m.end()]
    xoay = f'<g transform="rotate(58 24 -96)">{duoi}</g>'
    s = s[:a] + G.lat(xoay) + xoay + s[m.end():]
    c = hai_canh(16, -118, .8, -38, '#EEF6FA', '#B8D4E0') + hai_canh(16, -104, .62, 4, '#EEF6FA', '#B8D4E0')
    i = s.index('/>') + 2
    s = s[:i] + c + s[i:]
    van = G.n_('M-22,-112 C-16,-118 -8,-118 -4,-112 M4,-112 C8,-118 16,-118 22,-112 M-10,-100 C-4,-96 4,-96 10,-100', 3, '#7A4418') + G.e(0, -106, 2.4, 3, '#7A4418', 0)
    d = re.search(r'<ellipse cx="0" cy="-78" rx="61" ry="52"[^>]*/>', s).group(0)
    s = s.replace(d, d + van, 1)
    return T(s)


def tich_dich():
    """1297-1298: thằn lằn khổng lồ bích lục, đốm đen như đồng tiền, hai sừng đỏ như san hô, lưỡi dài trong suốt.
    Sừng san hô mọc từ đỉnh đầu (gốc sau đầu), đốm tròn đen có lỗ vuông như đồng tiền trên lưng, lưỡi trong mờ thè ra."""
    s = G.bo(G.to(G.doc('14'), {'#3F5732': '#2C9A5A', '#66864A': '#4FC07E', '#DCE3B0': '#E8F6C8'}), 'M-3.0,-6 C4.8')   # bỏ vảy cung khung, thay bằng đốm đồng tiền

    def san_ho(x, y, r):
        d = 'M0,0 L0,-34 M0,-14 L-12,-26 M0,-24 L12,-38 M-12,-26 L-14,-36'
        return G.dat(x, y, 1, ong(d, 7, '#E8503E'), r)
    sh = san_ho(-88, -86, -16) + san_ho(-66, -92, 12)
    i = s.index('<path d="M-150,-60')
    s = s[:i] + sh + s[i:]
    tien = ''.join(G.e(x, y, 8, 7, '#1A2418', 0) + G.p(f'M{x - 2.4},{y - 2.4} L{x + 2.4},{y - 2.4} L{x + 2.4},{y + 2.4} L{x - 2.4},{y + 2.4}Z', '#4FC07E', 0) for x, y in ((-28, -82), (4, -86), (34, -84), (64, -76), (90, -66), (-10, -64), (20, -66), (50, -60), (112, -58)))
    s = G.truoc(s, '<path d="M-48,-78', tien)        # đốm trên thân, dưới chân gần
    luoi = G.p('M-148,-50 C-170,-48 -186,-40 -192,-26 C-198,-14 -186,-8 -180,-18 C-178,-30 -166,-40 -148,-44Z', '#F4B8C8', 2.6, ex='fill-opacity=".55"')
    return T(luoi + s)


def cu_giai():
    """1472-1473: cua khổng lồ hai càng lớn, con ngươi màu xanh, giáp xanh cứng có gai, tám chân. Bỏ bọt rời."""
    return T(G.to(G.doc('16'), {'#D9B563': '#3E9A8A', '#94702F': '#1F5E56', '#F6E7B8': '#BFEDE0', '#C9503A': '#3EC86A'}))


def bo_ngua_():
    """337, 340: bọ ngựa rất lớn, xám đen, mắt lục quang, cánh xám dài vài thước, hai chi trước như khảm đao.
    Đôi cánh dài mọc từ ngực, khép dọc hai bên bụng (sau thân), mắt lục."""
    s = G.to(G.doc('22'), {'#466F2A': '#3A3C44', '#7FAA45': '#5E606A', '#DAE6A6': '#A8AAB4', '#F0A92B': '#56E070'})
    c = G.p('M6,-172 C54,-160 80,-98 70,-24 C60,-10 44,-24 34,-56 C22,-96 12,-138 6,-172Z', '#9A9CA6', 3.4) + G.n_('M10,-160 C32,-120 46,-80 52,-30 M22,-150 C44,-130 60,-96 64,-60', 2.4, '#6E7078')
    c = f'<g opacity=".95">{c}{G.lat(c)}</g>'
    i = s.index('/>') + 2
    return T(s[:i] + c + s[i:])


def kien(mau, cf, cd):
    s = G.to(G.doc('19'), mau)
    c = hai_canh(8, -136, .95, -52, cf, cd, .88) + hai_canh(8, -128, .72, -18, cf, cd, .88)
    i = s.index('/>') + 2
    return T(s[:i] + c + s[i:])


def thiet_hoa():
    """449: kiến có cánh bay thành đàn, sống nơi nóng có quặng đồng sắt, chưa tiến hóa thành hắc kim. Màu đồng đỏ sắt, hai đôi cánh từ ngực; bỏ lửa rời."""
    return kien({'#C65D33': '#B4532E', '#7D321B': '#5A2410', '#F3CB97': '#E0905A'}, '#F6DDB4', '#C7752E')


def tam_sac():
    """671-718: Tam Sắc Phệ Kim Trùng, dữ tợn, mắt lộ hung quang, đàn ánh vàng. Mai chia ba dải màu (bạc, vàng, đồng; tự chọn) cắt theo mai."""
    s = G.to(G.doc('18'), {'#B9822A': '#9A6A1E'})
    s = G.bo(s, 'M-88,-104 C-86')
    d = G.duong(s, 'M-104,-46 C-122')
    dai = G.p('M-140,-240 L140,-240 L140,-168 C60,-178 -60,-178 -140,-168Z', '#D6DAE2', 0) + G.p('M-140,-168 C-60,-178 60,-178 140,-168 L140,-116 C60,-126 -60,-126 -140,-116Z', '#E8B83A', 0) + G.p('M-140,-116 C-60,-126 60,-126 140,-116 L140,0 L-140,0Z', '#C8703A', 0)
    dai += G.n_('M-140,-168 C-60,-178 60,-178 140,-168 M-140,-116 C-60,-126 60,-126 140,-116', 3)
    return T(G.sau(s, 'M-104,-46 C-122', G.cat('tamsac', d, dai)))


def hac_nghi():
    """1328: kiến máu đen dài một thước, cánh xanh, sống thành đàn. Thân đen, bụng đỏ máu sẫm, hai đôi cánh xanh từ ngực."""
    return kien({'#C65D33': '#2A2630', '#7D321B': '#141218', '#F3CB97': '#7A1E2A'}, '#9AD6F2', '#3E88B8')


def ma_phong():
    """1554: chỉ nhắc đàn ong ma. Ong đen tím (giữ)."""
    return T(G.to(G.doc('20'), {'#EDB52F': '#4A2E6A', '#3D3430': '#17101F', '#EAF4F8': '#B8A8D8', '#C9503A': '#B66CFF'}))


def ong_do():
    """DB 2095: ong đỏ to bằng ngón tay, tanh nồng, bay thành mây, bắn tia máu. Ong đỏ, kim đuôi đỏ máu; bỏ vạch tia rời."""
    s = G.to(G.doc('20'), {'#EDB52F': '#D8352E', '#3D3430': '#5A1010', '#EAF4F8': '#F4D8D8'})
    return T(s.replace('d="M-8,-26 L0,-2 L8,-26Z" fill="#5A1010"', 'd="M-8,-26 L0,-2 L8,-26Z" fill="#B0101A"'))


def linh_hoa():
    """1377: cánh hoa to lớn dị thường màu xám bạc, nhụy, tâm đỏ máu, hai chân dài (DB). Không mặt; chân mọc từ đài hoa."""
    chan = ''.join(ong(f'M{q * 8},-126 C{q * 16},-90 {q * 30},-50 {q * 36},-8', 9, '#7A7F8A') + G.e(q * 40, -6, 13, 6, '#4A4F5A', 3) for q in (-1, 1))
    dai = G.p('M-32,-166 C-32,-136 -16,-120 0,-120 C16,-120 32,-136 32,-166Z', '#7A8A6A', 3.4)
    pet = ''.join(G.dat(0, -186, 1, G.p('M0,0 C-38,-30 -34,-92 0,-118 C34,-92 38,-30 0,0Z', '#C9CFD8', 3.4) + G.n_('M0,-14 L0,-96', 2.4, '#A4ACB8'), a) for a in (-100, -60, -20, 20, 60, 100))
    pet += ''.join(G.dat(0, -186, 1, G.p('M0,0 C-22,-20 -20,-58 0,-74 C20,-58 22,-20 0,0Z', '#E2E6EC', 3), a) for a in (-80, -40, 0, 40, 80))
    tam = G.e(0, -186, 36, 34, '#B0202E', 3.4) + G.e(0, -186, 20, 19, '#7A0E18', 0) + ''.join(G.e(26 * math.cos(math.radians(a)), -186 + 24 * math.sin(math.radians(a)), 3.4, 3.4, '#F06070', 0) for a in range(0, 360, 40))
    return bong(100) + chan + dai + pet + tam


def phi_hong():
    """1664: quái ngư dài nửa thước, toàn thân bích lục, lưng có hai cánh, đầu giống độc xà, bụng có đôi móng vuốt trong suốt.
    Khung cá đổi màu bích lục; bỏ vây lưng, thay bằng đôi cánh mọc từ lưng; mặt rắn (mắt khe dọc, vảy thoi trán, má bạnh, lưỡi chẻ); đôi móng trong mờ dưới bụng."""
    s = K.ca(K.M('#3FB070', '#D8F2DE', '#1F7048', mat='#F2E04A'))
    s = G.bo(s, 'M-66-228', 'M-24-240')
    s = s.replace('rx="7.5" ry="9.0"', 'rx="3.2" ry="11.0"')
    ma = G.p('M-150,-150 L-186,-116 L-146,-112Z', '#3FB070', 3.4) + G.p('M-10,-150 L26,-116 L-14,-112Z', '#3FB070', 3.4)
    canh2 = hai_canh(0, -236, .62, -40, '#C8F0D8', '#5AB884', .85)
    mong = ''.join(G.dat(x, -66, 1, G.p('M-6,0 C-8,18 -2,34 10,40 C4,30 4,20 8,14 C12,22 16,24 20,22 C14,16 10,6 8,0Z', '#E6FAF4', 2.6, ex='fill-opacity=".6"')) for x in (-104, -48))
    mat_ = G.p('M-86,-212 L-80,-200 L-86,-188 L-92,-200Z', '#1F7048', 0) + G.n_('M-80,-100 L-80,-84 M-80,-86 L-86,-76 M-80,-86 L-74,-76', 3.4, '#C8414B')
    return canh2 + mong + ma + s + mat_


# ---------- lô 5: dáng người, khôi lỗi, quỷ thi (khung vượn đứng làm dáng người tạm, ghi G-130) ----------
V4 = {'#53565F': '#53565F', '#B3A299': '#B3A299'}


def vuon4(thân, mat_, da, tren='', duoi='', k=1):
    return khung('04', {'#53565F': thân, '#B3A299': da, '#CDBDB3': da, '#7FD26A': mat_}, tren, duoi, k)()


def giap_nguc(c='#8A94A2'):
    return p('M-42-170C-30-180 30-180 42-170L38-110C20-100-20-100-38-110Z', c, 3.4) + n_('M0-176V-106', 3, '#4A5360')


def thi_lang():
    """949: sói lông xanh biến dị cao ba trượng, phun thi hỏa xanh."""
    return khung('01', {'#F0B72F': '#4C8A6A', '#B9822A': '#2A4A3A', '#FFE08A': '#8EC8A8', '#D3DBE6': '#7FFFB0'}, lua(150, -240, 1, '#3EE8A0', '#C8FFE8') + lua(-70, -216, .8, '#3EE8A0', '#C8FFE8'))()


def khoi_loi_vien():
    """440: mười con khỉ lớn khôi lỗi; thân gỗ, ốc kim loại."""
    oc = ''.join(e(x, y, 5, 5, '#B9B4A6', 2.4) for x, y in ((-44, -100), (44, -100), (-30, -230), (30, -230)))
    return vuon4('#8A5A32', '#E8403A', '#C99A62', oc)


def khoi_loi_thu():
    """308: cơ quan thú Hàn Lập dùng; thân gỗ kim, mắt đỏ."""
    oc = ''.join(e(x, y, 5, 5, '#B9B4A6', 2.4) for x, y in ((-50, -120), (50, -150), (90, -90)))
    return khung('01', {'#F0B72F': '#9A6A3A', '#B9822A': '#5E3E1E', '#FFE08A': '#B9B4A6', '#D3DBE6': '#E8403A'}, oc)()


def dong_giap():
    """737: thi binh luyện chế của Âm La Tông; mặt xám, giáp đồng."""
    return vuon4('#B9824A', '#E8D24A', '#9AA79A', giap_nguc('#C9893A'))


def huyet_khoi():
    """1388: huyết hồng tiểu nhân mặc hồng sắc chiến giáp."""
    return vuon4('#B02A34', '#FFE04A', '#E4504A', giap_nguc('#D8404A'))


def yeu_thi():
    """401: luyện thi xanh biếc mặc giáp sắt đen."""
    return vuon4('#2A2E36', '#FF5A4A', '#3EA878', giap_nguc('#3A3E48'))


def da_xoa():
    """430: cương thi lông xanh có sừng, cầm bạch cốt đoản xoa, phun quỷ hỏa."""
    xoa = n_('M110-20V-200', 7, '#EDE6D2') + p('M96-200L110-232L124-200Z', '#EDE6D2', 3) + p('M96-200C96-190 124-190 124-200', 'none', 3)
    return vuon4('#3E7A5A', '#FF5A4A', '#7FBF9A', sung(-30, -262, 36, 8, '#EDE6D2', -12) + sung(30, -262, 36, 8, '#EDE6D2', 12) + xoa + lua(-70, -150, .7, '#3EE8A0', '#C8FFE8'))


def xuong_no():
    """1334: bán quỷ bán yêu, hình sói tay vượn cánh dơi đỏ tươi."""
    return vuon4('#B02A34', '#FFE04A', '#D86A5A', '', canh(30, -190, '#C8202E', '#7A1018', .7) + canh(-30, -190, '#C8202E', '#7A1018', .7, True))


def am_giap():
    """1414: quỷ binh hắc giáp, da xám, đầu bao quỷ hỏa xanh."""
    return vuon4('#23262E', '#3EE8A0', '#8A8F96', giap_nguc('#17191F') + lua(0, -256, 1.3, '#3EC8E8', '#C8F4FF') + lua(-36, -250, .8, '#3EC8E8', '#C8F4FF') + lua(36, -250, .8, '#3EC8E8', '#C8F4FF'))


def thanh_dong():
    """1831: đồng nhân khôi lỗi, đồng giáp khôi lỗi."""
    return vuon4('#2F8A7A', '#E8D24A', '#5BB8A0', giap_nguc('#3EA890'))


def thien_quy():
    """1825: quỷ đỏ không lông như viên hầu, hai sừng đen, đuôi móc xanh, cánh tím khi xuất kích."""
    return vuon4('#C8302E', '#FFE04A', '#E8584A', sung(-34, -262, 40, 9, '#17191F', -14) + sung(34, -262, 40, 9, '#17191F', 14), canh(30, -190, '#8A4EC8', '#4A2288', .7) + canh(-30, -190, '#8A4EC8', '#4A2288', .7, True))


def cu_thu():
    """1578: cự thử nhân cao mấy trượng, cầm pháp bàn."""
    tai = e(-62, -250, 26, 28, '#B3A299', 3.4) + e(62, -250, 26, 28, '#B3A299', 3.4)
    ban = e(100, -60, 30, 30, '#C9A24A', 3.4) + e(100, -60, 12, 12, '#8A5A18', 2.6)
    return vuon4('#6E5A48', '#E8403A', '#C9B8A6', tai + ban)


def cu_nhan():
    """1231: người khổng lồ cao hơn mười trượng."""
    return vuon4('#8A6A4A', '#2A2E33', '#E4B88E', '', '', 1.0)


def tu_mau():
    """1825: hài cốt hóa ma nữ trắng cao hai trượng, ma diễm đen, phun độc khí."""
    d = ''.join(e(x, y, r, r * .8, '#2A2438', 0) for x, y, r in ((-60, -120, 20), (60, -110, 22), (0, -40, 18)))
    return vuon4('#E8E4DA', '#6A3AA8', '#F4F2EA', '', d)


LO = {'5': [('thi lang', thi_lang), ('khôi lỗi cự viên', khoi_loi_vien), ('khôi lỗi thú', khoi_loi_thu), ('đồng giáp luyện thi', dong_giap), ('huyết khôi lỗi', huyet_khoi), ('Yêu thi (Cực Âm)', yeu_thi), ('Quỷ Dạ Xoa', da_xoa), ('Xương Nô', xuong_no),
            ('Âm giáp huyền quỷ', am_giap), ('Thanh Đồng khôi lỗi', thanh_dong), ('Thiên Quỷ', thien_quy), ('Cự thử', cu_thu), ('Thượng Cổ Cự Nhân', cu_nhan), ('Tử Mẫu Chân Ma', tu_mau)],
      '4': [('Song vĩ nhân diện hạt', hat), ('Cự Tích Dịch', tich_dich), ('cự giải', cu_giai), ('Bọ ngựa', bo_ngua_), ('Thiết Hỏa Kiến', thiet_hoa), ('Tam Sắc Phệ Kim Trùng', tam_sac), ('Hắc Huyết Nghĩ', hac_nghi), ('ma phong', ma_phong), ('đàn ong đỏ', ong_do), ('cự linh hoa', linh_hoa), ('Phi Hồng Ngư', phi_hong)],
      '3': [('hỏa mãng', hoa_mang), ('Ngân giáp giác mãng', ngan_giap), ('Huyết Tuyến Giao', huyet_tuyen), ('Hàn Giao', han_giao), ('Địa Giao', dia_giao), ('phi xà lam sắc', phi_xa), ('Giao Long trắng', giao_long_trang),
            ('Ly Quy', ly_quy), ('Tham Linh', tham_linh), ('Thạch Nguyên Quy', thach_nguyen), ('Huyền Vũ', huyen_vu), ('cự quy Linh giới', cu_quy), ('cự quy khôi lỗi', quy_khoi_loi), ('Hỏa Thiềm cổ thú', thiem_co)],
      '2': [('Song thủ vụ', song_thu_vu), ('Thanh Cức Điểu', thanh_cuc), ('Lôi Bằng điểu', loi_bang), ('thiên lý ly', ly), ('Hạo Dương Điểu', hao_duong), ('viên thứu', vien_thuu), ('Ô phượng', o_phung), ('Báo Cầm Thú', bao_cam), ('quái điểu hai đầu', hai_dau), ('Cửu Đầu Điểu', cuu_dau), ('Song đầu ưng', song_ung), ('Nhân diện thứu', nhan_dien), ('Ma Yên Điểu', ma_yen), ('Bạch hạc', bach_hac)],
      '1': [('Hỏa Lân thú', hoa_lan), ('Thiên Hổ Thú', thien_ho), ('Tuyết Hống thú', tuyet_hong), ('cự lang', cu_lang), ('Chân linh Kỳ lân', ky_lan), ('ám thú', am_thu), ('Điệp Vĩ Thú', diep_vi),
            ('Hàn Thủy Tê', han_thuy_te), ('Từ Quang Thú', tu_quang), ('mộc viên thú', moc_vien), ('Oán viên thú', oan_vien)]}


def bang(ten, ds, N=4):
    W, H = 440, 480
    o = ''.join(f'<rect x="{W * (n % N) + 8}" y="{H * (n // N) + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * (n % N) + W / 2},{H * (n // N) + 406})">{ve()}</g><text x="{W * (n % N) + W / 2}" y="{H * (n // N) + 455}" font-size="24" font-weight="700" fill="#15302A">{nhan}</text>' for n, (nhan, ve) in enumerate(ds))
    TW, TH = W * min(N, len(ds)), H * -(-len(ds) // N)
    svg = t.D / f'{ten}.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={t.D / (ten + ".png")}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == '__main__':
    if sys.argv[1:2] == ['soi']:      # python3 -B dot2.py soi <thư mục> <lô> [số thứ tự...]
        G.soi(sys.argv[2], LO[sys.argv[3]], [int(x) for x in sys.argv[4:]] or None)
        sys.exit()
    for k in sys.argv[1:] or LO:
        bang(f'dot2-{k}', LO[k])
