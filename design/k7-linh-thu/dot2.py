"""Đợt 2, 3 linh thú trên 25 khung mới (B6, B7). Chạy `python3 -B dot2.py [lô]` -> dot2-<lô>.svg/png.
Mỗi con = khung đổi màu (bảng map hex cũ->mới) + lớp chi tiết riêng (sừng, cánh, mắt, aura) theo mô tả DB."""
import random
import math
import re
import subprocess
import sys

import khung as K
import ve_lua_chon as t
from khung import dat, bong
from net import NET, But
import ghep as G
import hoa_van_co as HV
from bo_thu import kin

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


def lan(than, toi, sang, bom, bom2, sung, mat_, vay, co_lua=True):
    """Lân (user chốt 2026-12-25, theo ảnh mẫu): 2 sừng, 2 nanh, ngực sáng ngấn cong, lông mày, 2 tai nhỏ ngang, bờm lửa + râu."""
    s = G.to(G.doc('01'), {'#F0B72F': than, '#B9822A': toi, '#FFE08A': sang, '#D3DBE6': mat_})
    s = vay_than(f'vay-{than[1:]}', s, vay)
    s = G.bo(s, *TAI01, 'M-11,-232', 'M9,-117', 'M-9,-141', 'cy="-128"', 'cy="-124"', 'M20,-184', 'M-28,-100')
    doi = lambda x: x + G.lat(x)
    # chân sau bị khuất: lùi sang trái, hở một khoảng nhỏ với chân sau phía trước
    s = G.bo(s, 'M101,-37')
    s = re.sub(r'<path d="M90,-92[^>]*/>', lambda m: G.dat(-20, 0, 1, m[0]), s, count=1)
    # đã có bờm khác màu hai bên má: viền mặt trơn, không gai lông
    s = s.replace(G.duong(s, VIEN01), 'M0,-232 C46,-232 84,-206 87,-170 C89,-122 48,-90 0,-90 C-48,-90 -89,-122 -87,-170 C-84,-206 -46,-232 0,-232Z', 1)
    # sau đầu: bờm lửa, tai, sừng
    b = G.p('M0,-226 C-30,-236 -56,-232 -68,-220 C-84,-228 -100,-224 -112,-212 C-98,-208 -92,-198 -92,-190 C-108,-186 -118,-172 -122,-158 C-108,-160 -98,-154 -94,-148 C-106,-134 -108,-118 -102,-104 C-94,-116 -84,-118 -76,-116 C-80,-100 -72,-86 -58,-78 C-58,-92 -50,-98 -40,-98 L40,-98 C50,-98 58,-92 58,-78 C72,-86 80,-100 76,-116 C84,-118 94,-116 102,-104 C108,-118 106,-134 94,-148 C98,-154 108,-160 122,-158 C118,-172 108,-186 92,-190 C92,-198 98,-208 112,-212 C100,-224 84,-228 68,-220 C56,-232 30,-236 0,-226Z', bom)
    if co_lua:   # lân hệ hỏa: bờm là lửa bốc lên, các lưỡi đều hướng lên trên
        ngon = kin(-304, [(2, -284, 8, -266, 20, -254), (40, -246, 56, -242, 62, -250), (70, -260, 74, -274, 70, -294), (90, -276, 96, -252, 90, -230),
                          (98, -232, 105, -240, 107, -254), (120, -232, 118, -204, 106, -188), (114, -188, 121, -194, 124, -206), (132, -180, 122, -154, 108, -142),
                          (115, -141, 121, -145, 126, -153), (122, -122, 96, -92, 62, -86), (40, -83, 18, -86, 0, -92)])
        ngon += '' if ngon.rstrip().endswith('Z') else 'Z'
        b = G.p(ngon, bom) + f'<g transform="translate(0,-160) scale(.82) translate(0,160)">{G.p(ngon, bom2, 0)}</g>'
    b += doi(G.p('M22,-218 C24,-248 34,-274 54,-288 C62,-268 60,-240 52,-214Z', sung) + G.n_('M29,-244 L55,-250 M36,-262 L57,-267', 2.6, toi))
    b += doi(G.p('M68,-196 C82,-218 102,-228 120,-222 C114,-204 98,-186 78,-176Z', than) + G.p('M82,-196 C90,-208 100,-214 109,-213 C105,-202 96,-194 86,-188Z', sang, 2.4))
    s = chen_dau(s, b)
    # mặt: thoi trán, lông mày, mũi, nanh, râu
    m = G.p('M0,-226 L10,-210 L0,-194 L-10,-210Z', sung, 3)
    m += doi(G.p('M14,-181 C26,-198 46,-202 62,-190 C48,-190 30,-186 16,-176Z', bom, 3))
    m += G.p('M-13,-142 C-13,-150 13,-150 13,-142 C12,-132 4,-128 0,-128 C-4,-128 -12,-132 -13,-142Z', bom, 3.2)
    m += doi(G.p('M8,-117 L15,-98 L22,-119Z', '#fff', 2.4))
    m += doi(G.n_('M30,-126 C52,-116 64,-130 80,-122 C88,-118 86,-108 79,-111', 3.4))
    s = G.sau(s, 'M0,-123', m)
    # ngực sáng có ngấn cong
    nguc = G.p('M-34,-106 C-34,-80 -20,-56 0,-42 C20,-56 34,-80 34,-106Z', sang, 3.4) + G.n_('M-30,-84 Q0,-72 30,-84 M-22,-68 Q0,-58 22,-68 M-12,-55 Q0,-49 12,-55', 2.8, toi)
    s = G.truoc(s, '<g transform="translate(0,-6)">', nguc)
    # móng guốc, chóp đuôi lửa, túm lửa sau chân
    mong = ''.join(G.p(f'M{x - w},{y - 14} L{x + w},{y - 14} C{x + w + 4},{y - 6} {x + w + 2},{y} {x + w - 5},{y} L{x - w + 5},{y} C{x - w - 2},{y} {x - w - 4},{y - 6} {x - w},{y - 14}Z', '#3A3E48', 3.2) for x, y, w in ((-41.5, 0, 19), (41.5, 0, 19), (131.5, -18, 16), (86.5, -28, 15)))
    # lửa ở chân: ngọn nhỏ, gốc bám mép chân, chĩa chếch ra ngoài và lên trên
    tum = G.lua(0, 0, .5, bom, bom2, 52)
    lua_ = G.lua(142, -240, 1.15, bom, bom2, -6) + G.dat(146, -40, 1, tum) + G.dat(-59, -22, 1, G.lat(tum)) + G.dat(59, -22, 1, tum)
    if not co_lua:   # không lửa: chỉ chỏm lông ở chóp đuôi
        lua_ = G.p('M133,-232 C122,-246 124,-264 140,-286 C142,-274 148,-270 154,-272 C152,-264 158,-258 164,-256 C160,-240 152,-228 142,-226Z', bom)
    return T(s + G.dat(-30, 0, 1, mong + lua_))   # móng, lửa theo cùng độ lệch -30 của nhóm thân


def lang(s, than, yem):
    """Lang, sói (user chốt 2026-12-25): lông má nhọn xuống gần cằm, chóp đuôi cùng màu yếm."""
    # một đường viền mặt duy nhất: chùm lông má chĩa xuống gần cằm, mảng má màu yếm cắt theo mặt
    mat_ = ('M0,-232 C46,-232 84,-206 87,-170 L104,-150 L88,-147 L91,-124 L74,-126 L72,-104 L55,-109 L48,-90 L33,-97 C24,-89 12,-85 0,-85 '
            'C-12,-85 -24,-89 -33,-97 L-48,-90 L-55,-109 L-72,-104 L-74,-126 L-91,-124 L-88,-147 L-104,-150 L-87,-170 C-84,-206 -46,-232 0,-232Z')
    # mõm không viền, hoà vào mảng má
    s = re.sub(r'(<path d="M-15,-184[^"]*" fill="[^"]*") stroke="[^"]*" stroke-width="[^"]*"', r'\1 stroke="none"', s, count=1)
    # sống mũi thon, chừa khoảng hở với mắt (mép trong mắt x = 21)
    s = s.replace(G.duong(s, 'M-15,-184'), 'M-8,-180 C-10,-166 -11,-154 -17,-143 C-26,-133 -33,-124 -32,-114 C-30,-98 -14,-94 0,-94 C14,-94 30,-98 32,-114 C33,-124 26,-133 17,-143 C11,-154 10,-166 8,-180 C4,-184 -4,-184 -8,-180Z', 1)
    # đầu gọn bề ngang: co x của viền mặt và tai (mắt, mũi, miệng giữ nguyên)
    hep = lambda d: re.sub(r'(-?[\d.]+),(-?[\d.]+)', lambda m: f'{float(m[1]) * .89:.1f},{m[2]}', d)
    mat_ = hep(mat_)
    for t_ in TAI01:
        d = G.duong(s, t_)
        s = s.replace(d, hep(d))
    s = s.replace(G.duong(s, VIEN01), mat_, 1)
    ma = G.p('M110,-152 L90,-150 L74,-156 L66,-138 L50,-139 C40,-130 28,-116 -3,-112 L-3,-80 L110,-80Z', yem, 0)
    s = G.sau(s, mat_, G.cat(f'ma-{than[1:]}', mat_, ma + G.lat(ma)))
    chop = G.p('M138,-272 C146,-262 156,-250 158,-236 L149,-243 L147,-228 L139,-241 L127,-230 C128,-247 133,-261 138,-272Z', yem)
    return s + G.dat(-30, 0, 1, chop)


def hoa_lan():
    """565: lân giáp đỏ hồng, răng nhọn. Dáng lân theo quy tắc user chốt."""
    return lan('#E0574A', '#A2302A', '#FBE3C4', '#F59A2E', '#FFD85A', '#F6EBD2', '#FFD25A', '#9E2A24')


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
    # yên: một chữ U treo từ đúng đường viền lưng của khung (cắt theo thân), hai cạnh cong nhẹ
    u = G.p('M42,-185 C47,-160 44,-136 48,-118 C52,-98 102,-98 107,-118 C112,-136 110,-160 115,-185Z', '#6A3A8A', 3.4)
    u += G.n_('M50,-185 C54,-160 52,-138 55,-122 C59,-106 95,-106 100,-122 C104,-138 102,-160 107,-185', 3, '#E2B24A')
    yen = G.cat('yen-culang', G.duong(s, THAN01), u)
    s = G.sau(s, 'M116,-114', yen + duoi_bong('#8C929C', '#5A5F68'))   # đuôi sau cùng: cat() kẻ lại viền thân có cả đuôi mảnh cũ
    return T(lang(s, '#8C929C', '#D8DCE2'))


def ky_lan():
    """1573: chỉ nhắc bản nguyên Chân linh kỳ lân; dáng và màu theo ảnh mẫu user gửi."""
    return lan('#3E8F88', '#2A6660', '#F4E6B8', '#E07830', '#FFC050', '#E2B24A', '#F2C24A', '#6FC0B4', co_lua=False)


def am_thu():
    """1616: giống cự lang phóng to ba bốn lần, lông đen thui, đuôi dài, móng vuốt, răng sắc. Đầu sói, đuôi dài xù; mắt tím tự chọn."""
    s = G.to(G.doc('01'), {'#F0B72F': '#3A3646', '#B9822A': '#221F2A', '#FFE08A': '#5A5468', '#D3DBE6': '#C28CFF', '#2B2729': '#17151D'})
    s = mat_tron(dau_soi(s, '#5A5468', '#17151D'), '#C28CFF', .7)
    s = G.sau(s, 'M116,-114', duoi_bong('#3A3646', '#221F2A'))
    return T(lang(s, '#3A3646', '#5A5468'))


def canh_buom(vien='#17301A', c1='#2FBF2A', c2='#8CFF3A', c3='#1F9A34', c4='#5CF04A', dom='#F2FF8A'):
    """Hai đôi cánh bướm (dáng theo khung 21), không thân, không râu: mọc thẳng từ đuôi. Gốc (0,0) ở giữa đuôi."""
    c = G.p('M4,4 C30,-6 62,0 76,16 C88,36 76,56 60,62 C62,74 66,84 74,92 C58,92 46,80 42,64 C22,54 8,30 4,4Z', vien)
    c += G.p('M12,8 C32,2 56,6 68,18 C56,24 32,20 12,8Z', c4, 0) + G.p('M14,14 C32,27 54,31 71,27 C76,40 68,51 56,54 C38,49 22,34 14,14Z', c3, 0)
    c += G.p('M4,-2 C12,-50 54,-90 102,-86 C116,-60 106,-24 78,-8 C52,4 22,6 4,-2Z', vien)
    c += G.p('M11,-14 C22,-46 52,-72 88,-76 C72,-52 42,-28 11,-14Z', c1, 0) + G.p('M16,-9 C46,-22 76,-44 94,-70 C99,-50 92,-32 78,-22 C58,-10 36,-6 16,-9Z', c2, 0)
    c += G.e(78, -42, 8.5, 8.5, vien, 0) + G.e(78, -42, 5, 5, dom, 0) + G.e(55, 40, 8, 8, vien, 0) + G.e(55, 40, 4.6, 4.6, dom, 0)
    c += ''.join(G.e(x, y, 2.3, 2.3, '#D8FFB0', 0) for x, y in ((101, -66), (101, -50), (95, -34), (84, -20), (78, 32), (74, 46), (64, 56)))
    return c + G.lat(c)


def diep_vi():
    """1955: độc thú, tên = đuôi bướm. User chốt hướng: lông tối đen xám, mắt xanh dáng mắt rắn, cánh bướm xanh lá neon mọc liền từ đuôi."""
    s = G.to(G.doc('01'), {'#F0B72F': '#4C505A', '#B9822A': '#30333B', '#FFE08A': '#8B919C', '#2B2729': '#1B1D22'})
    s = G.bo(s, 'M-11,-232', 'cx="36" cy="-164"', 'cx="32.6"')
    s = re.sub(r'<path d="M(?:90,-92|101,-37)[^>]*/>', lambda m: G.dat(-20, 0, 1, m[0]), s)   # chân sau khuất tách khỏi chân kia
    m = G.p('M17,-156 C22,-174 42,-184 59,-177 C58,-158 36,-146 17,-156Z', '#7DFF3A', 3.2) + G.e(39, -166, 3, 10.5, '#10181A', 0) + G.e(34, -171, 2.8, 3.2, '#fff', 0)
    m += G.n_('M16,-156 C21,-175 42,-186 61,-178', 4.6, '#1B1D22')
    s = G.sau(s, VIEN01, m + G.lat(m))
    # đuôi dài thêm, chính nó là thân bướm: cánh mọc hai bên, gốc cánh khuất sau đuôi
    s = s.replace('C144,-172 149,-180 152,-192C158,-212 152,-236 142,-250C138,-240 134,-230 133,-220C133,-198 128,-180 118,-168',
                  'C146,-174 153,-186 155,-200C159,-226 159,-266 150,-298C142,-276 138,-250 136,-226C134,-202 128,-182 118,-168')
    s = G.truoc(s, '<path d="' + THAN01, G.dat(148, -258, .8, canh_buom(), 6))
    s = G.sau(s, 'M116,-114', G.n_('M145,-274 Q150,-270 155,-275 M142,-258 Q149,-253 156,-259 M140,-241 Q148,-236 156,-242 M139,-224 Q147,-219 155,-225', 3, '#8CFF3A'))
    return T(s)


def han_thuy_te():
    """2013/2076: da dày thịt béo, phun hàn khí, lam quang phủ thân, dáng như bò biển; tên "tê" = tê giác.
    Thân lam xám, đầu tê giác (một sừng trên mõm, mắt nhỏ, tai ống), nếp da dày, đuôi ngắn; không phát quang (user chốt)."""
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
    s = G.sau(s, 'cy="-126"', mom + '<!--sung-->')
    s = s.replace('cx="0" cy="-126" rx="36" ry="26"', 'cx="0" cy="-118" rx="50" ry="32"')
    sung = G.p('M4,-222 C-6,-200 -15,-174 -19,-148 L0,-126 L19,-148 C15,-172 9,-200 4,-222Z', '#ECE4D0', 3.4) + G.n_('M-13,-158 Q0,-148 14,-158 M-8,-176 Q1,-168 11,-176', 2.4, '#B9AC8E')   # chân sừng hình thoi
    sung += G.e(-17, -112, 5, 4, '#3A4A5C', 0) + G.e(17, -112, 5, 4, '#3A4A5C', 0) + G.n_('M-24,-100 C-8,-94 8,-94 24,-100', 3.2)
    s = s.replace('<!--sung-->', sung)   # sừng nằm trên cùng, nếp nhăn mặt khuất sau sừng
    nep = G.n_('M58,-150 C70,-120 70,-90 62,-56 M98,-162 C104,-146 104,-132 98,-118 M-60,-44 C-50,-38 -36,-38 -26,-44 M26,-44 C36,-38 50,-38 60,-44 M112,-56 C122,-50 136,-50 146,-56', 3, '#4E6680')
    s = G.sau(s, THAN01, G.cat('nep-te', G.duong(s, THAN01), nep))
    s = re.sub(r'<path d="M(?:90,-92|101,-37)[^>]*/>', lambda m: G.dat(-20, 0, 1, m[0]), s)   # chân sau khuất tách khỏi chân kia
    return T(s)


def tu_quang():
    """2123-2125: quái vật vàng sẫm khổng lồ, hơn mười mắt lồi trên đỉnh đầu phun quang năm màu, sỏi đá trên thân, mặt dữ tợn.
    User chốt: giữ tai; tổng 10 mắt kể cả 2 mắt chính, xếp ba hàng 2-4-4, nhỏ dần từ dưới lên, tất cả nằm gọn trong mặt; đá cắt theo thân."""
    s = G.to(G.doc('01'), {'#F0B72F': '#B38A2A', '#B9822A': '#765614', '#FFE08A': '#D9B866', '#D3DBE6': '#FFF6D2'})
    s = G.bo(s, 'M-11,-232', 'M20,-184', 'cx="32.6"', 'rx="2.6" ry="13"', 'cy="-128"', 'cy="-124"')
    nam = ('#E8453A', '#F2C230', '#4FBF6A', '#3E8EE0', '#A86AE0')

    def m(x, y, r, i):
        return G.e(x, y, r, r * 1.05, '#FFF6D2', 3.2) + G.e(x, y + r * .1, r * .56, r * .6, nam[i % 5], 0) + G.e(x, y + r * .1, r * .24, r * .28, '#2A2E33', 0)
    s = s.replace('rx="13" ry="16"', 'rx="15" ry="15"')
    ms = ''.join(m(x, y, r, i) for i, (x, y, r) in enumerate(((-62, -186, 9.5), (-16, -188, 9.5), (16, -188, 9.5), (62, -186, 9.5), (-45, -205, 6.4), (-15, -211, 6.4), (15, -211, 6.4), (45, -205, 6.4))))
    ms += ''.join(G.e(x, -163, 7.5, 8, nam[i], 0) + G.e(x, -163, 3.4, 3.8, '#2A2E33', 0) for i, x in ((3, -36), (0, 36)))
    s = s[:s.rindex('</g></g>')] + ms + s[s.rindex('</g></g>'):]      # mắt nằm trên cùng của đầu
    s = s.replace('M9,-117 L13,-106 L17,-116Z', 'M8,-118 L13,-102 L19,-117Z')
    da = ''
    for j, (x, y, r) in enumerate(((36, -150, 18), (80, -160, 20), (122, -150, 15), (8, -92, 14), (66, -112, 16), (138, -90, 12), (-50, -60, 12), (40, -40, 11))):
        q = [(x + r * (1 + .22 * math.sin(3 * k + j)) * math.cos(k * math.pi / 3 + j * .4), y + r * .8 * (1 + .22 * math.cos(2 * k + j)) * math.sin(k * math.pi / 3 + j * .4)) for k in range(6)]
        da += G.p('M' + ' L'.join(f'{a:.0f},{b:.0f}' for a, b in q) + 'Z', '#8E7B58' if j % 2 else '#7A6A4E', 3) + G.n_(f'M{x - r * .4:.0f},{y - r * .2:.0f} L{x:.0f},{y + r * .1:.0f} L{x + r * .2:.0f},{y + r * .4:.0f}', 2, '#4E4232')
    s = G.sau(s, THAN01, G.cat('da-tuquang', G.duong(s, THAN01), da))
    s = re.sub(r'<path d="M(?:90,-92|101,-37)[^>]*/>', lambda m: G.dat(-20, 0, 1, m[0]), s)   # chân sau khuất tách khỏi chân kia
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


def thach_mau():
    """Thạch mâu: mũi đá ghè hình lá có mặt vát, dây da buộc cổ mâu, cán gỗ có đai, chuôi đá. Dựng đứng, chuôi ở (0,0), mũi ở y=-300."""
    mui = 'M0,-302 C11,-284 21,-264 23,-246 L17,-238 L21,-227 C17,-214 11,-206 7,-196 L-7,-196 C-11,-206 -17,-215 -21,-227 L-17,-238 L-23,-246 C-21,-264 -11,-284 0,-302Z'
    s = ''.join(f'<g transform="translate(0,-246) scale({k}) translate(0,246)">{G.p(mui, "#FFFFFF", 0, ex=f"opacity='{o}'")}</g>' for k, o in ((1.5, .35), (1.26, .6)))
    s += G.n_('M0,-4 L0,-200', 17.2, VIEN) + G.n_('M0,-4 L0,-200', 10, '#8A6A48') + G.n_('M-2,-20 L-2,-90 M2.5,-104 L2.5,-168', 2, '#6A4E32')
    s += G.p('M-8,-14 L8,-14 L6,2 L0,9 L-6,2Z', '#A9AEB2', 3.2)
    s += G.p(mui, '#D3D8DB', 0) + G.p('M0,-302 C11,-284 21,-264 23,-246 L17,-238 L21,-227 C17,-214 11,-206 7,-196 L0,-196 L3,-238Z', '#9CA5AC', 0)
    s += G.p('M-18,-250 L-5,-262 L-3,-240Z M-17,-228 L-4,-232 L-5,-212Z', '#EEF1F2', 0) + G.p('M18,-246 L6,-258 L6,-240Z M16,-226 L5,-230 L5,-212Z', '#848E96', 0)
    s += G.n_('M0,-298 L3,-238 L0,-200', 2.2, '#6E7880') + G.p(mui, 'none', 3.4)
    s += G.p('M8,-186 C16,-180 19,-168 15,-156 C11,-162 7,-168 5,-176Z M6,-184 C8,-172 7,-160 1,-150 C-1,-160 -1,-170 0,-178Z', '#A8452E', 2.6)
    s += G.p('M-10,-206 L10,-206 L9,-178 L-9,-178Z', '#C25A3A', 3.2) + G.n_('M-9,-198 L9,-203 M-9,-190 L9,-195 M-9,-182 L9,-187', 2.4, '#7A2E1C')
    return s


def oan_vien():
    """1377-1378: yêu hầu cao vài thước, đầu có bốn tai, cầm thạch mâu thô ráp tỏa bạch quang nhạt, lông vàng thẫm.
    Bốn tai mọc từ đầu, gốc nằm sau bộ lông nên bị che một phần (user chốt); mâu đá nắm tay phải, quầng sáng trắng ôm mũi mâu."""
    s = G.to(G.doc('04'), {'#53565F': '#A87A22', '#757983': '#D2AE62', '#6B6F79': '#8A6218', '#B3A299': '#D9B89A', '#CDBDB3': '#EED6C0', '#7FD26A': '#F0E04A'})
    s = s.replace('cx="82" cy="-170" rx="20" ry="23"', 'cx="89" cy="-164" rx="21" ry="23"').replace('cx="83" cy="-169" rx="11" ry="13"', 'cx="92" cy="-163" rx="11" ry="14"')
    h = '<g transform="translate(0,-66) scale(.86)" >'
    tai = G.dat(62, -222, 1, G.e(0, 0, 20, 29, '#A87A22', 3.6) + G.e(0, -3, 10.5, 18, '#D9B89A', 3), 38)
    s = s.replace(h, h + tai + G.lat(tai), 1)
    s = G.truoc(s, '<path d="M76,-68', G.dat(79, -4, 1, thach_mau(), 10))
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


def vuot_liem(f):
    """Vuốt liềm sáu ngón cho chân khung chim 06/07."""
    return ''.join(G.p(f'M{q - 2},-6 C{q + 18 * h},-4 {q + 22 * h},10 {q + 14 * h},20 C{q + 14 * h},10 {q + 8 * h},4 {q - 2},2Z', f, 2.6) for q, h in ((-34, -1), (-24, -.3), (-14, .4), (14, -.4), (24, .3), (34, 1)))


def song_thu_vu():
    """135, 244: quái ưng hai đầu bốn mắt, lớn chở hai người, lông xám dài, móng như liêm đao. Hai cổ từ ngực, vuốt liềm."""
    m = {'#A9BBCD': '#8E8E94', '#6F849B': '#55565E', '#EDF2F7': '#C9C9CE', '#E0A63A': '#E8C23A'}
    than, dau = tach_dau('06', m)
    s = nhieu_dau(than, dau, [(-56, -226, .68, -14), (56, -226, .68, 14)], '#8E8E94', '06')
    return T(s + vuot_liem('#3A3A40'))


def quang(s, mau, lop=((46, .16), (30, .26), (15, .5))):
    """Hào quang ôm sát dáng con vật: vẽ lại chính hình đó một màu, nét phồng ra, đặt sau thân (không phải bầu tròn)."""
    x = re.sub(r'<ellipse[^>]*fill="#D8D1BF"[^>]*/>', '', s)
    x = re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{6}"', lambda m: f'{m[1]}="{mau}"', x).replace('stroke="none"', f'stroke="{mau}"')
    q = ''.join(f'<g opacity="{o}">' + re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1]) + n:.1f}"', x) + '</g>' for n, o in lop)
    i = f'quang-{mau[1:]}'      # cắt ở mặt đất: quang không lọt xuống dưới chân
    return f'<clipPath id="{i}"><rect x="-300" y="-480" width="600" height="482"/></clipPath><g clip-path="url(#{i})">{q}</g>'


def thanh_cuc():
    """468: to bằng nắm tay, mỏ sắc, cánh cứng, hiện ra trong đám thanh quang. Chim đậu nhỏ xanh, mỏ nhọn sẫm dài hơn khung, hào quang xanh ôm thân."""
    s = G.to(G.doc('07'), {'#A9BBCD': '#3F9AA8', '#6F849B': '#246878', '#EDF2F7': '#D2EEEA', '#E0A63A': '#F2E25A', '#E2A448': '#3A3F48'})
    s = s.replace(G.duong(s, 'M-13,-186'), 'M-10,-188 C-4,-192 4,-192 10,-188 C8,-170 3,-156 0,-146 C-3,-156 -8,-170 -10,-188Z')
    return T(quang(s, '#4FE3C8') + s, .78)


# Tia chớp (user chốt 2026-12-25 cho Lôi Bằng): cạnh thẳng, góc sắc, bề dày đều, chỉ nhọn ở đầu mút. Trộn tia khối và tia mảnh có nhánh.
TIA_KHOI = [(24, -48), (-15, 3), (-1, 1), (-22, 46), (17, -9), (3, -7)]
TIA_MANH = [(30, -48), (0, -14), (13, -10), (-12, 16), (-1, 20), (-30, 50)]
TIA_NHANH = [(1, -15), (-30, 3)]


def dat_tia(q, x, y, k, r):
    c, n = math.cos(math.radians(r)), math.sin(math.radians(r))
    return [(x + (a * c - b * n) * k, y + (a * n + b * c) * k) for a, b in q]


def da_giac(q):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in q) + 'Z'


def ve_tia(v, ruot='#FFE24A', vien='#4E4592', day=4.2):
    """Viền trước, ruột sau, góc sắc (miter)."""
    return ''.join(f'<path d="{q}" fill="{vien}" stroke="{vien}" stroke-width="{day}" stroke-linejoin="miter" stroke-miterlimit="5"/>' for q in v) + ''.join(f'<path d="{q}" fill="{ruot}"/>' for q in v)


def dai_tia(diem, w, goc_day=False):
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


def loi_bang():
    """531: bằng thượng cổ, tốc độ trong mười loại nhanh nhất, lôi điện lực mạnh; di hài xương bạc. Bạc tím.
    User chốt 2026-12-25: mỗi cánh một tia khối, một tia mảnh có nhánh, một tia nhỏ, chéo từ trên phải xuống dưới trái, không chạm thân; vệt gió dưới cánh."""
    s = G.to(G.doc('06'), {'#A9BBCD': '#8C84C2', '#6F849B': '#4E4592', '#EDF2F7': '#E8E8F2', '#E0A63A': '#F6E04A'})
    manh = ((-112, -112, .74, -4), (136, -196, .82, -2))
    khoi = ((-110, -186, .82, 6), (84, -107, .68, 8), (124, -118, .42, 4))
    tia = ve_tia([dai_tia(dat_tia(TIA_MANH, *q), 5) for q in manh] + [dai_tia(dat_tia(TIA_NHANH, *q), 4, True) for q in manh]
                 + [dai_tia(dat_tia(TIA_MANH, -143, -208, .4, 0), 3)] + [da_giac(dat_tia(TIA_KHOI, *q)) for q in khoi])
    s = G.truoc(s, '<ellipse cx="0" cy="-108" rx="51"', tia)      # trên cánh, dưới thân
    gio = G.p('M44,-60 C84,-42 136,-54 178,-104 C146,-34 86,-22 44,-60Z', '#A9C4EA', 0) + G.p('M52,-34 C88,-14 128,-20 164,-54 C134,-4 86,2 52,-34Z', '#C4D8F2', 0)
    gio += G.n_('M150,-22 C166,-28 180,-42 186,-58 M60,-6 C84,4 108,4 128,-6', 4.4, '#A9C4EA')
    return T(gio + G.lat(gio) + s)


def ly():
    """776: linh điểu vàng kim dò sương. Chim đậu vàng kim."""
    return T(G.to(G.doc('07'), {'#A9BBCD': '#E8C23A', '#6F849B': '#B88E1A', '#EDF2F7': '#FFF1B0', '#E0A63A': '#C8502A'}))


def hao_duong():
    """897-898: dài một trượng, lông đuôi hơn nửa thân, giống khổng tước to lớn đỏ rực, cánh đỏ hồng. Khung khổng tước đổi sang đỏ hơi cam nhẹ (user chốt màu đỏ cho chim đỏ)."""
    return T(G.to(G.doc('08'), {'#3FA088': '#E8492A', '#EBBB45': '#FA8E70', '#2E86AB': '#DC3C20', '#1C5575': '#8A2410', '#F0A92B': '#FFD04A', '#E2A448': '#F2B03A'}))


def vien_thuu():
    """850-851: đầu vượn thân chim, trên đôi cánh dài hơn hai trượng mọc đôi tay vượn đầy lông; lợi trảo đen thui (móng sắc) vỡ đá tan vàng; bóng xám nâu.
    Thân chim xòe (06) + đầu vượn (đầu khung 04 đúng chỗ đầu chim) + hai tay vượn mọc từ gốc cánh, đè trước cánh, bàn tay đen móng nhọn (user chốt)."""
    long_, dam, da, den = '#7A6A58', '#5E5040', '#C8A88A', '#2E2A2B'
    than, _ = tach_dau('06', {'#A9BBCD': long_, '#6F849B': '#4E4234', '#EDF2F7': '#CDBBA4'})
    v = G.doc('04')
    dau = G.to(v[v.index('<g transform="translate(0,-66) scale(.86)" >'):], {'#53565F': long_, '#6B6F79': dam, '#B3A299': da, '#CDBDB3': '#DCC0A4', '#7FD26A': '#F0B83A'})
    mong = ''.join(G.dat(x, y, 1, G.p('M-5,0 C-6,12 -3,22 3,30 C6,20 7,10 5,0Z', '#4A4446', 2.6), r) for x, y, r in ((-13, 6, 26), (-4, 11, 8), (6, 11, -10), (14, 5, -28)))
    tay = G.p('M34,-150 C60,-164 90,-154 98,-130 L108,-122 L101,-116 L110,-106 L101,-102 L106,-90 L78,-88 L72,-96 L77,-104 L68,-110 C62,-120 46,-120 36,-116Z', long_)
    tay += G.n_('M62,-142 C70,-140 76,-136 80,-130 M84,-122 C88,-116 90,-110 90,-104', 3.2, dam)
    tay += G.dat(92, -80, 1, mong + G.p('M-19,-10 C-12,-18 12,-18 19,-10 C22,2 16,14 0,15 C-16,14 -22,2 -19,-10Z', den) + G.n_('M-7,2 L-6,10 M4,2 L4,10', 2.2, '#6A6264'))
    i = than.index('<ellipse cx="0" cy="-108"')
    return T(than[:i] + tay + G.lat(tay) + than[i:] + vuot_liem(den) + dau)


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
        r = 112 if i % 2 == 0 else 82
        a = math.radians(g)
        cho.append((round(r * math.sin(a)), round(-150 - r * math.cos(a)), .4, g * .5))
    cho.sort(key=lambda c: -math.hypot(c[0], c[1] + 150))   # cổ dài vẽ trước, cổ ngắn đè lên
    return T(nhieu_dau(than, dau, cho, '#5A4A66', '07', 26))


def dau_ung(dau):
    """MẪU ĐẦU ƯNG CHUẨN (user chốt 2026-12-25 ở Song đầu ưng), nhận đầu từ tach_dau('07'): mày lá dày xếch lên, nối vào gốc mỏ, đè mất phần trên của mắt;
    mắt viền đậm; mỏ trên vàng có lỗ mũi, nửa dưới đen nhọn; cằm thuôn trơn; ba chóp lông mỗi bên ngang đuôi mày, hất lên, liền viền mặt."""
    dau = G.bo(dau, 'M15,-211', 'cx="28"', 'cx="24.6"', 'M-13,-186', 'M-10,-180')
    dau = dau.replace(G.duong(dau, 'M-62,-198'), 'M0,-256 C24.8,-256.0 46.4,-246.9 56.3,-229.2 C62.3,-230.2 65.3,-237.2 69.3,-241.2 C69.3,-230.2 68.3,-218.5 61.3,-214.5 C67.3,-215.5 72.3,-220.5 76.3,-224.5 C76.3,-213.5 67.7,-200.8 60.7,-196.8 C66.7,-197.8 69.7,-199.8 73.7,-203.8 C73.7,-192.8 62.1,-185.0 55.1,-181.0 C43.5,-156.9 19.5,-137.0 0.0,-134.0 C-19.5,-137.0 -43.5,-156.9 -55.1,-181.0 C-62.1,-185.0 -73.7,-192.8 -73.7,-203.8 C-69.7,-199.8 -66.7,-197.8 -60.7,-196.8 C-67.7,-200.8 -76.3,-213.5 -76.3,-224.5 C-72.3,-220.5 -67.3,-215.5 -61.3,-214.5 C-68.3,-218.5 -69.3,-230.2 -69.3,-241.2 C-65.3,-237.2 -62.3,-230.2 -56.3,-229.2 C-46.4,-246.9 -24.8,-256.0 0.0,-256.0Z')
    den = '#2A2E33'
    mat_ung = G.e(29, -190, 14, 14, '#F0A02A', 4.6) + G.e(27, -190, 7.5, 8, den, 0) + G.e(23, -193, 3, 3, '#fff', 0)
    mat_ung += G.p('M6,-184 C16,-204 34,-214 59,-214 C57,-204 48,-198 40,-197 C30,-197 22,-194 14,-184Z', den, 1)
    mo = G.p('M-16,-179 C-15,-193 15,-193 16,-179 C15,-165 6,-155 0,-145 C-6,-155 -15,-165 -16,-179Z', '#E8B83A') + G.p('M-15.5,-175 C-6,-178 6,-178 15.5,-175 C13,-164 6,-155 0,-147 C-6,-155 -13,-164 -15.5,-175Z', '#3A3D47', 0)
    mo += G.e(-6, -183, 2, 2.4, den, 0) + G.e(6, -183, 2, 2.4, den, 0)
    dau = dau[:dau.rindex('</g>')] + mat_ung + G.lat(mat_ung) + mo + '</g>'
    return dau


def song_ung():
    """1496: ưng trắng hai đầu, to ba bốn trượng, mặc chiến giáp trắng, hai cự trảo bọc chỉ sáo kim loại sắc. Khung chim đậu, hai cổ.
    Giáp tấm trắng bạc (cổ, ngực, váy giáp xếp lớp; cánh và cẳng chân để trần), vuốt liềm bạc, mày lá rậm đè mắt, nửa mỏ dưới đen, cằm thuôn (theo ý user)."""
    m = {'#A9BBCD': '#FAFAF8', '#6F849B': '#B4BCC8', '#EDF2F7': '#FFFFFF', '#E0A63A': '#F0A02A', '#E2A448': '#E8B83A'}
    bac, sang, toi, vien_ = '#CBD3DE', '#EEF2F7', '#9AA6B7', '#7F8CA0'
    than, dau = tach_dau('07', m)
    dau = dau_ung(dau)
    dinh = lambda *P: ''.join(G.e(x, y, 2.6, 2.6, sang, 1.8) for x, y in P)
    vay = ''.join(G.p(f'M-62,{y - 26} L62,{y - 26} L62,{y - 8} C36,{y + 4} 14,{y + 5} 0,{y + 8} C-14,{y + 5} -36,{y + 4} -62,{y - 8}Z', f, 3.2) for y, f in ((-58, toi), (-74, bac), (-90, toi)))
    nguc = G.p('M-62,-166 L62,-166 L62,-116 C38,-104 16,-102 0,-94 C-16,-102 -38,-104 -62,-116Z', bac, 3.4)
    nguc += G.p('M-3,-150 L-3,-104 C-14,-110 -28,-112 -36,-118 C-36,-134 -30,-146 -20,-150Z', sang, 0) + G.n_('M0,-152 L0,-96', 3.2, vien_)
    nguc += G.n_('M-60,-123 C-38,-111 -16,-109 0,-101 C16,-109 38,-111 60,-123', 2.4, vien_)
    co = G.p('M-40,-172 C-20,-182 20,-182 40,-172 L34,-152 C16,-142 -16,-142 -34,-152Z', toi, 3.4) + G.n_('M-31,-157 C-14,-149 14,-149 31,-157', 2.4, sang) + dinh((-22, -163), (0, -160), (22, -163))
    giap = G.cat('giap-song-ung', 'M-60,-104 A60,68 0 1 1 60,-104 A60,68 0 1 1 -60,-104Z', vay + nguc) + co
    than = G.bo(G.sau(than, 'M-20,-118', giap), 'M-20,-118')
    s = nhieu_dau(than, dau, [(-56, -222, .66, -14), (56, -222, .66, 14)], '#FAFAF8', '07')
    return T(s + vuot_liem('#C3CCD8'))


def nhan_dien():
    """1555: ma cầm dáng đại bàng mặt nữ nhân, bốn mắt bích lục cao thấp song song, lông đen trắng.
    Mặt lấy đúng khung mặt nữ của bộ nhân vật (k6-nhan-vat/ve_nhan_vat.py, hàm head): cằm tròn đầy, không mũi, môi nhỏ, má hồng. Mắt người có mí (user chốt: không mắt tròn), cặp phụ nhỏ trên trán; không lông mày."""
    than, _ = tach_dau('07', {'#A9BBCD': '#33353C', '#6F849B': '#17191F', '#EDF2F7': '#F4F4F6'})
    toc, da, vien = '#26262E', '#FBE3D3', 5.8       # toạ độ trong khung mặt bán kính 100, thu .6
    mat_ = G.p('M-92,-10 C-92,58 -52,92 0,92 C52,92 92,58 92,-10 C92,-70 50,-100 0,-100 C-50,-100 -92,-70 -92,-10Z', da, vien)
    mai = G.p('M0,-116 C64,-116 106,-72 104,0 C105,50 100,96 84,134 C76,104 78,60 80,22 C72,-14 42,-52 0,-86 C-42,-52 -72,-14 -80,22 C-78,60 -76,104 -84,134 C-100,96 -105,50 -104,0 C-106,-72 -64,-116 0,-116Z', toc, vien)
    # mắt theo kiểu mắt nữ của bộ nhân vật (mat='lanh'): mí trên đè tròng, đuôi mi hất
    mat1 = G.e(36, 23, 10, 12, VIEN, 0) + G.e(36, 25, 7.4, 9, '#2FBF8A', 0) + G.e(39, 19, 3, 4, '#fff', 0) + G.p('M20,17 Q34,8 52,14 L50,8 L24,6Z', da, 0) + G.n_('M20,17 Q34,8 52,14 L61,6', 5.4, VIEN)
    doi = mat1 + G.lat(mat1)
    ma = G.e(60, 47, 12, 7, '#F2A9A0', 0)
    mieng = G.p('M-11,55 Q-4,51 0,54 Q4,51 11,55 Q0,65 -11,55Z', '#C8384A', 0)
    mat = mat_ + ma + G.lat(ma) + doi + G.dat(0, -34, .66, doi) + mieng + mai
    return T(than + G.dat(0, -200, .6, mat))


def ma_yen():
    """1520, 1559: chim nhỏ đậu vai, bay xuyên vách khí đen. Toàn thân đen thui, miệng màu hỏa hồng, hai mắt ánh vàng rực rỡ (ch.1520); chân xám đen, không khói rời."""
    s = G.to(G.doc('07'), {'#A9BBCD': '#3D3D46', '#6F849B': '#1D1D22', '#EDF2F7': '#565660', '#E0A63A': '#FFD02E', '#E2A448': '#F03A1C'})
    return T(re.sub(r'(<path d="M24,-46[^>]*stroke=")#F03A1C', r'\1#6A6A74', s), .7)


def bach_hac():
    """1751: hạc trắng như tuyết, ngậm hộp gỗ (đen) trong mỏ. Dáng hạc: chân dài, cổ dài, đầu nhỏ mào đỏ, chót cánh đen, mỏ kẹp cạnh hộp."""
    than, _ = tach_dau('07', {'#A9BBCD': '#FFFFFF', '#6F849B': '#C8CED8', '#EDF2F7': '#F6F7F9'})
    i = than.index('<ellipse cx="0" cy="-104"')
    chan, than = than[:i], than[i:]
    den = G.p('M20,-62 L38,-62 Q56,-42 82,-64 L100,-64 L100,0 L20,0Z', '#2A2A30', 0)      # mép cong song song nét lông, nằm hẳn dưới nét lông thứ hai
    than = cat2(than, 'M36,-160', 'chot-hac', den)
    duoi = G.to(chan[chan.index('<g transform="translate(0,-72) rotate(-24)"'):chan.index('<path d="M24,-46')], {'#C8CED8': '#2A2A30'})
    chan_dai = ''.join(G.n_(f'M{q * 16},-104 L{q * 18},-4 M{q * 18 - 12},2 L{q * 18},-6 L{q * 18 + 12},2', 10, VIEN) + G.n_(f'M{q * 16},-104 L{q * 18},-4 M{q * 18 - 12},2 L{q * 18},-6 L{q * 18 + 12},2', 4, '#4A4A52') for q in (-1, 1))
    co = ong('M0,-150 C-16,-200 16,-236 0,-272', 24, '#FFFFFF')
    dau = G.e(0, -286, 36, 33, '#FFFFFF', 3.6)
    dau += G.cat('mao-hac', 'M-36,-286 A36,33 0 1 1 36,-286 A36,33 0 1 1 -36,-286Z', G.e(0, -318, 20, 14, '#D8322A', 0))
    dau += G.e(-24, -291, 4.6, 6, '#17191F', 0) + G.e(8, -291, 5, 6, '#17191F', 0)
    # đầu hơi quay sang trái, mỏ chĩa chéo ra ngoài cổ: nửa mỏ dưới sau hộp, nửa mỏ trên trước hộp nên thấy rõ là đang kẹp
    mo_duoi = G.p('M-14,-272 L0,-268 C-18,-250 -40,-236 -60,-230Z', '#B8A676', 3)
    hop = G.dat(-66, -228, 1, G.p('M-21,-14 L21,-14 L21,15 L-21,15Z', '#1F1C20', 3.4) + G.n_('M-19,-4 L19,-4', 2.4, '#5A5058') + G.e(0, 2, 3.4, 3.4, '#C9A24A', 1.6), 6)
    mo = G.p('M-20,-283 C-14,-288 -2,-282 1,-272 C-20,-256 -42,-240 -66,-232 C-56,-250 -38,-270 -20,-283Z', '#D8C89A', 3)
    body = f'<g transform="translate(0,-70) scale(.86)">{duoi}{co}{than}</g>'
    return T(chan_dai + body + f'<g transform="translate(0,-70) scale(.86)">{dau}{mo_duoi}{hop}{mo}</g>')


# ---------- lô 3: rắn, giao, rùa, cóc ----------
import dot1 as D1


def ran(f, k, d, mat='#F0B73C', tren='', v=None):
    return K.ran(K.M(f, k, d, v=v, mat=mat)) + tren


def giao(**mau):
    return D1.nhuom(t.giao_cuon, **mau)


def thoi(s, mau, ve):
    """Thay từng đốm thoi trên hai khoanh rắn bằng hoa văn ve(x, y); y là tâm đốm."""
    return re.sub(r'<path d="M(-?\d+) (-?\d+)L-?\d+ -?\d+L-?\d+ -?\d+L-?\d+ -?\d+Z" fill="' + mau + r'"[^>]*/>', lambda m: ve(int(m[1]), int(m[2]) + 9), s)


def lua_cuon(x, y, r, f='#C4260F', g='#FFC247'):
    """Hoa văn lửa cuộn tròn: sáu lưỡi lửa cùng cuốn một chiều quanh tâm, giữa là vòng xoáy (user góp ý hỏa mãng: không vẽ vòng có nan, trông như bánh xe)."""
    q = lambda b, a: f'{b * r * math.cos(math.radians(a)):.1f},{b * r * math.sin(math.radians(a)):.1f}'
    d = f'M{q(.56, 0)} '
    for a in range(0, 360, 72):         # mỗi lưỡi: lưng cong phình ra rồi móc nhọn theo chiều xoáy
        d += f'C{q(.8, a + 2)} {q(1.12, a + 34)} {q(1.12, a + 92)} C{q(.92, a + 66)} {q(.74, a + 58)} {q(.56, a + 72)} '
    xoay = 'M' + ' L'.join(q(.04 + .42 * t / 40, 160 + t * 12) for t in range(41))
    return G.dat(x, y, 1, p(d + 'Z', f, 0) + n_(xoay, r * .15, g))


AURA_RAN = ((0, -318, 1.05, 0), (-46, -308, 1, -10), (46, -308, 1, 10), (-78, -276, .9, -20), (78, -276, .9, 20), (-88, -232, .7, -28), (88, -232, .7, 28),
            (-72, -120, .8, -6), (-112, -112, .95, -16), (-148, -70, .85, -26), (104, -118, .8, 10), (138, -86, .7, 6), (174, -138, .75, 0), (200, -92, .75, 20), (-160, -30, .6, -36), (200, -48, .6, 32))


def aura_lua(s, cho, mau=('#FF9A5C', '#FFC98A')):
    """Aura lửa nhạt ôm dáng: bóng phồng của con vật cộng các lưỡi lửa mọc ra từ mép, mỗi lớp một màu trong mờ nên không thấy chỗ chồng. cho = (x, y, cỡ, góc)."""
    luoi = 'M-17,12 C-24,-8 -20,-24 -8,-38 C-6,-28 -1,-27 1,-36 C4,-46 3,-56 -2,-66 C14,-56 24,-34 21,-14 C20,-2 18,6 15,12Z'
    kq = ''
    for m, phong, k, mo in ((mau[0], 30, 1, .34), (mau[1], 15, .66, .6)):
        l = ''.join(G.dat(x, y, c * k, p(luoi, m, 0) if x >= 0 else G.lat(p(luoi, m, 0)), r) for x, y, c, r in cho)
        kq += f'<g opacity="{mo}">{quang(s, m, ((phong, 1),))}<g>{l}</g></g>'.replace('id="quang-', f'id="aura{phong}-').replace('url(#quang-', f'url(#aura{phong}-')
    return kq


def hoa_mang():
    """467:71-73: cự mãng đỏ như lửa dài bốn năm trượng, toàn thân lân phiến đỏ như lửa, dưới đầu bảy tấc có một vòng hoa văn quái dị hình tròn, mắt loé hồng quang như có lửa cháy bên trong."""
    s = thoi(ran('#D23E26', '#F3A56A', '#7A1E14', '#F22A14', v='#8E2214'), '#8E2214',
             lambda x, y: n_(f'M{x - 9} {y - 9}Q{x} {y + 1} {x + 9} {y - 9}M{x + 10} {y + 9}Q{x + 19} {y + 19} {x + 28} {y + 9}', 3, '#8E2214') if x < (114 if y > -60 else 76) else n_(f'M{x - 9} {y - 9}Q{x} {y + 1} {x + 9} {y - 9}', 3, '#8E2214'))
    lua_mat = ''.join(e(q, -4, 9, 13, '#FF9A2E', 0) for q in (-41, 41))      # lửa cháy trong tròng, dưới con ngươi
    s = re.sub(r'(<ellipse cx="-39)', lambda m: lua_mat + m[1], s, count=1)
    s = re.sub(r'<path [^>]*stroke="#7A1E14"[^>]*/>', '', s)      # bỏ vạch bụng ở cổ, nhường chỗ cho hoa văn
    return G.dat(-19, 0, .92, aura_lua(s, AURA_RAN) + s + lua_cuon(36, -138, 21))


def sao4(x, y, r, f='#FFFFFF'):
    """Sao bốn cạnh lấp lánh: bốn mũi nhọn, cạnh lõm, cao hơn rộng một chút."""
    w, c = r * .8, r * .13
    return p(f'M{x} {y - r:.1f}Q{x + c:.1f} {y - c:.1f} {x + w:.1f} {y}Q{x + c:.1f} {y + c:.1f} {x} {y + r:.1f}Q{x - c:.1f} {y + c:.1f} {x - w:.1f} {y}Q{x - c:.1f} {y - c:.1f} {x} {y - r:.1f}Z', f, 0)


def ngan_giap():
    """171:53-55: rắn cực lớn dài hơn hai mươi trượng, vằn bạc lấp lánh, trên đỉnh đầu một cái sừng lớn màu đen, dữ tợn. Vằn bạc là sao bốn cạnh lấp lánh (user góp ý 2026-12-25)."""
    s = thoi(ran('#A9B5C3', '#EEF2F6', '#7C8998', '#E8D24A', v='#F6F9FC'), '#F6F9FC', lambda x, y: '').replace('<path d="M0-62L9-46L0-30L-9-46Z"', '<path opacity="0" d="M0-62L9-46L0-30L-9-46Z"')
    # thưa và nhỏ (user góp ý 2026-12-25)
    s += ''.join(sao4(*q) for q in ((-74, -84, 10), (-6, -78, 8), (66, -86, 10), (-118, -34, 8), (-54, -26, 11), (20, -34, 8), (92, -26, 11), (184, -74, 9), (164, -36, 6)))
    return s + p('M-20 -296C-20 -322 -10 -346 14 -366C10 -342 20 -322 20 -296Q0 -286 -20 -296Z', '#23262E', 3.6) + n_('M-15 -314Q0 -306 16 -314M-9 -332Q2 -326 12 -332', 2.8, '#5E6675')


def giao_(vay, **mau):
    """Giao cuộn đổi màu; nét vảy trên khoanh (#6A768E của Mặc Giao) đổi theo màu thân."""
    return giao(**mau).replace('#6A768E', vay)


def mac_giao_trang():
    """203: hoá xà thành giao, "thân hình đen đúa trở nên trắng như tuyết không có vảy", một sừng đen trên đầu (user chốt 2026-12-25, G-129).
    Khoanh không vẽ vảy (nét vảy cùng màu thân); bụng cổ giữ vạch nhạt cho có khối. Dáng giao chung không chân, dù truyện có nhắc một đôi vuốt trắng."""
    s = giao_('#F4F6F9', MUC='#F4F6F9', MUC2='#D6DCE5', MUC3='#B4BDCA', BUNG='#E2E7EE', VAN='#C3CBD6')
    return s.replace('#666D7E', '#23262E').replace('#A6ABBE', '#5E6675')


def aura_khoi(s, cum, dai, mau='#C22638', dam=1):
    """Aura khói mờ ôm dáng, mép nhòe (khói nên được làm mờ, khác lửa): bóng phồng, cụm khói dính vào mép thân, dải khói uốn chữ S thuôn dần lên trên. cum = (x, y, bán kính); dai = (x, y, cỡ, góc), x < 0 thì lật."""
    dk = 'M-24,16 C-34,-14 6,-24 -8,-54 C-15,-72 -4,-90 12,-104 C6,-84 20,-74 19,-52 C18,-26 8,-16 26,16Z'
    kq = ''
    for phong, k, mo, nhoe in ((30, 1, .2 * dam, 8), (12, .72, .2 * dam, 6)):
        l = ''.join(G.e(x, y, r * k, r * k, mau, 0) for x, y, r in cum)
        l += ''.join(G.dat(x, y, c * k, p(dk, mau, 0) if x >= 0 else G.lat(p(dk, mau, 0)), g) for x, y, c, g in dai)
        kq += (f'<filter id="nhoe{phong}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{nhoe}"/></filter><g opacity="{mo}" filter="url(#nhoe{phong})">{quang(s, mau, ((phong, 1),))}<g>{l}</g></g>'
               .replace('id="quang-', f'id="khoi{phong}-').replace('url(#quang-', f'url(#khoi{phong}-'))
    return kq


# cụm khói và dải khói quanh dáng giao cuộn
CUM_GIAO = ((-98, -196, 30), (-116, -238, 24), (98, -200, 28), (114, -246, 24), (-62, -132, 26), (-104, -116, 26), (-140, -72, 28), (-156, -30, 26), (86, -130, 28), (126, -92, 28), (150, -60, 24), (198, -78, 24), (190, -34, 26))
DAI_GIAO = ((-50, -306, .95, -8), (52, -304, .85, 10), (-98, -262, .8, -18), (104, -262, .7, 20), (-108, -122, 1.05, -8), (-150, -66, .9, -20), (112, -118, .95, 6), (184, -124, .8, 4), (202, -72, .7, 20))


def huyet_tuyen():
    """173: chỉ nhắc nội đan, không tả hình; giao đỏ máu theo tên."""
    s = giao_('#6A1420', MUC='#A82838', MUC2='#7A1A28', MUC3='#4A0E18', BUNG='#F2C2B0', VAN='#D8586A', LUC='#F2C23A')
    return G.dat(-17, 0, .92, aura_khoi(s, CUM_GIAO, DAI_GIAO) + s)          # user 2026-12-25: aura khói đỏ mờ


def han_khi(ngoai='#C3D0D6', trong='#FFFFFF', net='#B7C6CE', sao='#A9BBC5'):
    """Hàn khí phà ra trước miệng: luồng hơi trắng sương mờ (user: mờ thôi, không xanh nước biển), hẹp ở miệng, nở dần sang trái xuống dưới; trong luồng có vài tinh thể băng."""
    hoi = ((-4, -203, 6), (-18, -198, 9), (-36, -191, 13), (-58, -184, 17), (-84, -177, 22), (-114, -172, 26), (-146, -170, 24), (-128, -194, 19), (-100, -154, 18), (-134, -148, 18), (-166, -154, 15), (-168, -182, 14))
    ve = lambda k, m: ''.join(G.e(x, y, r * k, r * k, m, 0) for x, y, r in hoi)
    nh = lambda i, d, o, nd: f'<filter id="{i}" x="-30%" y="-40%" width="160%" height="180%"><feGaussianBlur stdDeviation="{d}"/></filter><g opacity="{o}" filter="url(#{i})">{nd}</g>'
    xoay = n_('M-30 -193C-56 -190 -72 -196 -92 -188M-62 -174C-90 -160 -112 -178 -140 -166C-156 -158 -148 -144 -138 -150', 2.6, net)
    return nh('hk1', 7, .5, ve(1.12, ngoai)) + nh('hk2', 6, .75, ve(.8, trong)) + xoay + ''.join(sao4(x, y, r, sao) for x, y, r in ((-110, -192, 6), (-156, -172, 7), (-118, -146, 5)))


def han_giao():
    """465:121, 470: tiểu giao màu trắng lớn chừng mấy trượng, phun bạch quang hàn khí."""
    return giao_('#A9C2D8', MUC='#EEF4F8', MUC2='#C8D6E2', MUC3='#98ABBE', BUNG='#FFFFFF', VAN='#B8CCE0', BOM='#BFE6FA', LUC='#5CC4F0') + han_khi()          # user 2026-12-25: hơi băng trước miệng


def dia_giao():
    """1217: yêu thú cấp thấp, gân màu vàng; không tả hình. Giao nâu đất theo tên."""
    return giao_('#5E4424', MUC='#9A7A4A', MUC2='#6E5230', MUC3='#463018', BUNG='#E6D0A0', VAN='#B8985E', BOM='#6E5230', LUC='#F0A92B')


def canh_ret(goc=-40, k=1.42, rong=1.28):
    """Đôi cánh trong của khung 23 rết (user chọn 2026-12-25): phiến thon dài có vân, mỗi bên một cánh lớn mọc từ lưng. Cổ rắn lệch phải nên gốc cánh trái dời vào khuất sau cổ."""
    s = G.doc('23')
    phien, van = (re.search(r'd="(' + m + '[^"]*)"', s)[1] for m in ('M0,0 C37.5,-33', 'M8,-1 C60.0'))
    phien, van = (re.sub(r'(-?[\d.]+),(-?[\d.]+)', lambda m: f'{m[1]},{float(m[2]) * rong:.1f}', d) for d in (phien, van))      # bản cánh rộng hơn khung rết một chút (user 2026-12-25)
    c = G.p(phien, '#FBFDFF', 4 / k) + n_(van, 2, '#A9CFE0')
    return dat(30, -130, k * 1.04, c, goc) + G.lat(dat(-12, -122, k * 1.16, c, goc + 5))          # hạ 18 (user 2026-12-25)


def phi_xa():
    """1815:413-415, 1816:41: dài ba thước, toàn thân lam óng ánh, sau lưng một đôi cánh bằng băng trong suốt, miệng phun hàn khí. Thân một màu, điểm sao và chấm lấp lánh thưa (user 2026-12-25: màu đơn giản thôi)."""
    s = thoi(ran('#3E7ED0', '#CFE6FA', '#2C5FA8', '#F2F8FF', v='#234E92'), '#234E92', lambda x, y: '')
    s += ''.join(sao4(x, y, r, '#E2F6FF') for x, y, r in ((-70, -86, 9), (4, -77, 11), (74, -88, 8), (-112, -30, 11), (-34, -33, 8), (46, -24, 11), (112, -36, 8), (184, -76, 8)))
    s += ''.join(e(x, y, r, r, '#A9DCF7', 0) for x, y, r in ((-36, -74, 3), (40, -88, 3), (-78, -18, 3), (8, -14, 3), (82, -40, 3.4), (-128, -52, 2.6), (170, -44, 3)))
    return canh_ret() + s + dat(0, -196, 1, dat(0, 203, 1, han_khi()), -5)


def tran_ung(da, f, vuot=((-14, 5, 11), (-6, 12.5, 0), (4, 14.5, -11)), nguoc=False):
    """Bàn chân chim ưng (ngón rẽ từ cổ chân, đầu ngón là vuốt liềm lớn như vuot_liem ở lô 2-2), gốc (0,0) ở cổ chân, hướng xuống; cả ba vuốt móc cùng chiều về phía trái, không xòe. vuot: (x, y, góc xoay quanh gốc) của ba vuốt; vuốt cuối là vuốt ngoài cùng, vẽ sau cùng để nằm trên (user 2026-12-25); nguoc=True đảo thứ tự lớp. Trả về (viền ngón, thịt ngón, ba vuốt)."""
    lech = ((3, 1), (3, -1.5), (2, -3.5))      # đầu ngón so với gốc vuốt
    ngon = ' '.join(f'M0,0 L{x + a:g},{y + b:g}' for (x, y, _), (a, b) in zip(vuot, lech))
    v = lambda x, y, k: G.p(f'M{x + 2},{y - 6} C{x - 17 * k:.1f},{y - 8} {x - 27 * k:.1f},{y + 5} {x - 19 * k:.1f},{y + 24 * k:.1f} C{x - 17 * k:.1f},{y + 12 * k:.1f} {x - 10 * k:.1f},{y + 6} {x + 2},{y + 5}Z', f, 3.4)
    xoe = lambda x, y, k, g: f'<g transform="rotate({g} {x} {y})">{v(x, y, k)}</g>'      # gốc vuốt giữ nguyên, chỉ mũi hơi giãn ra (user 2026-12-25)
    return n_(ngon, 21, '#17191F'), n_(ngon, 12, da), ''.join([xoe(x, y, k, g) for (x, y, g), k in zip(vuot, (.84, .77, .72))][::-1 if nguoc else 1])


# Chân sau: vuốt trên giữ như chân trước, thứ tự lớp đảo lại (vuốt dưới cùng nằm ngoài cùng); gốc vuốt giữa, vuốt dưới dồn sát lại, cách đều; góc xoay bù để mũi vẫn xòe (user 2026-12-25)
BAN_CHAN_SAU = -101
VUOT_SAU = ((-4.6, 1.9, 26), (-.3, 8.2, 8), (4, 14.5, -11))


def vuot_giao(s, f, truoc=30, sau=0, k=1, co_sau=.92):
    """Đổi móng bẹt của khung 11 thành nguyên bàn chân ưng (user 2026-12-25). Chân trước nghiêng truoc độ về phía trước, chân sau dùng đúng bộ móng chân trước, lật theo bàn chân, cỡ co_sau, xoay sau độ; mép dưới móng dưới cùng liền với lòng bàn chân."""
    chan = iter(((truoc + 16, '#3E6893', False), (sau + 14, '#3E6893', True), (truoc + 14, '#4F7DAE', False), (sau + 16, '#4F7DAE', True)))      # trước xa, sau xa, trước gần, sau gần; cộng bù góc xoay của chân
    ba = r'(?:<path d="M-96 (?:23|30|37)\.5Q[^>]*/>\s*){3}(<path d="M-4-24[^>]*/>\s*<path d="M-26-17[^>]*/>)'

    def thay(m):
        goc, da, la_sau = next(chan)
        bo_phan = tran_ung(da, f, VUOT_SAU, nguoc=True) if la_sau else tran_ung(da, f)
        # cổ chân to ra, mặt dưới gần phẳng từ thân tới bàn chân, chỉ khấc nhẹ trước gót cho tự nhiên; khấc lùi về phía thân để gót to (user 2026-12-25)
        # cẳng chân thon lại từ cổ chân, bàn chân giữ nguyên cỡ (user 2026-12-25)
        ong_ = '-57 11C-67 18-80 21.5-92 23C-96 23.5-99 24-101 26L-102 43C-102 47-99 48.6-93 47.6C-79 46-64 42-50 35'
        got = n_('M-92 34L-105 36', 27.5, '#17191F') + n_('M-94 45.5L-104 46', 21, '#17191F')
        thit = n_('M-88 34.5L-95 35L-105 36', 17, da) + n_('M-94 45L-104 46', 12.4, da)
        if la_sau:      # chân sau: lật trên dưới cẳng chân và bàn chân quanh trục cẳng chân, gót lên trên, móng giữ nguyên (user 2026-12-25)
            ux, uy, x0, y0 = -.9725, .233, -101.5, 34.5
            a_, b_ = 2 * ux * ux - 1, 2 * ux * uy
            e_, f_ = x0 - a_ * x0 - b_ * y0, y0 - b_ * x0 + a_ * y0
            r = lambda x, y: f'{a_ * x + b_ * y + e_:.1f} {b_ * x - a_ * y + f_:.1f}'
            so = [float(v) for v in re.findall(r'-?\d+(?:\.\d+)?', ong_)]
            q = [r(*so[i:i + 2]) for i in range(0, len(so), 2)][::-1]
            q[0], q[1], q[12] = '-54.5 8', '-62 13.5', '-64 38'      # nắn hai bên gối cho liền với đùi
            ong_ = f'{q[0]}C{q[1]} {q[2]} {q[3]}C{q[4]} {q[5]} {q[6]}L{q[7]}C{q[8]} {q[9]} {q[10]}C{q[11]} {q[12]} {q[13]}'
            lat = f'<g transform="matrix({a_:.4f} {b_:.4f} {b_:.4f} {-a_:.4f} {e_:.2f} {f_:.2f})">'
            m_ = BAN_CHAN_SAU      # mép trước bàn chân; càng gần -92 bàn chân càng ngắn, móng lộ càng nhiều (user 2026-12-25)
            got = n_(f'M-92 34L{m_} 35.5', 26.5, '#17191F') + n_(f'M-94 45L{m_ + 1} 47', 20, '#17191F')
            thit = n_(f'M-88 34.5L-95 35L{m_} 35.5', 17, da) + n_(f'M-94 44.5L{m_ + 1} 46.5L{m_ - 2.5} 39L{m_ - 2} 33', 12, da)
            got, thit = lat + got + '</g>', lat + thit + '</g>'
        dui, sau_goi = ('-26-20-44-4', '-42 33.2') if la_sau else ('-26-20-45-5', '-32 27')
        dui_v, sau_v = ('-36-10-45 1', '-43 33.4') if la_sau else ('-38-8-47 1', '-41 31')
        noi = 'C-17 23.5-8 18 0 12' if la_sau and da == '#3E6893' else ''      # chân sau xa: kéo nét dưới vào khuất sau thân, không để hở (user 2026-12-25)
        chan_, n2 = re.subn(r'd="M-4-24[^"]*"', f'd="M-4-24C{dui} {ong_}C{sau_goi}-10 24 14 12C24-2 12-26-4-24Z"', m[1])
        chan_, n3 = re.subn(r'd="M-26-17[^"]*"', f'd="M-26-15C{dui_v} {ong_}C{sau_v}-33 28-25 26{noi}"', chan_)
        assert n2 == n3 == 1
        vien, ngon, vuot = (dat(-104.6 if la_sau else -101, 36.3 if la_sau else 34, k * (co_sau if la_sau else 1), x, goc) for x in bo_phan)
        if la_sau:      # chân sau dùng đúng bộ móng chân trước, lật theo bàn chân (user 2026-12-25)
            return lat + vuot + '</g>' + got + chan_ + thit      # bàn chân đè lên, che gốc móng (user 2026-12-25)
        return vien + got + chan_ + thit + ngon + vuot
    s, n = re.subn(ba, thay, s)
    assert n == 4
    return s


RAU_CU = '<path d="M80 584C120 572 146 594 164 610C190 630 224 622 216 600C212 592 202 594 202 602" fill="none" stroke="#17191F" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" />'
RAU_RONG = ((78, 586), (109, 577, 140, 595, 173, 615), (210, 641, 272, 658, 281, 619), (285, 597, 259, 596, 260, 615), (261, 626, 273, 626, 272, 617))      # đường giữa râu, toạ độ đầu khung 11; đi giữa hai chóp bờm


def rau_rong(s, mau='#EFE3C2', duong=RAU_RONG, day=6.5, vien=3.6):
    """Râu rồng khung 11: thân sáng màu có viền, mảnh, thuôn hai đầu, dáng gần như râu cũ: võng nhẹ xuống rồi cuộn lên ở ngoài mép bờm, để không lẫn vào viền bờm (user 2026-12-25)."""
    assert s.count(RAU_CU) == 2
    x0, y0 = duong[0]
    diem = []
    for a, b, c, d, e, g in duong[1:]:
        for i in range(12):
            u, w = i / 12, 1 - i / 12
            diem.append((w ** 3 * x0 + 3 * w * w * u * a + 3 * w * u * u * c + u ** 3 * e, w ** 3 * y0 + 3 * w * w * u * b + 3 * w * u * u * d + u ** 3 * g))
        x0, y0 = e, g
    diem.append((x0, y0))
    n, tren, duoi = len(diem) - 1, [], []
    for i, (x, y) in enumerate(diem):
        (xa, ya), (xb, yb) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
        d = ((xb - xa) ** 2 + (yb - ya) ** 2) ** .5
        r = day / 2 * min(1, .35 + 2.6 * i / n) * (1 - .8 * max(0, i / n - .35) / .65)
        tren.append((x + (yb - ya) / d * r, y - (xb - xa) / d * r))
        duoi.append((x - (yb - ya) / d * r, y + (xb - xa) / d * r))
    return s.replace(RAU_CU, G.p('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in tren + duoi[::-1]) + 'Z', mau, vien).replace('#2A2E33', '#17191F'))


MAT_CU = 'M0 304C104 304 180 362 184 462C188 580 120 657 0 657C-120 657 -188 580 -184 462C-180 362 -104 304 0 304Z'
MAT_RONG = 'M0 302C82 302 158 332 172 404C178 434 192 452 216 462C206 492 186 512 160 522C150 580 84 672 0 672C-84 672 -150 580 -160 522C-186 512 -206 492 -216 462C-192 452 -178 434 -172 404C-158 332 -82 302 0 302Z'      # má vuốt nhọn, cằm thon (phương án 3 trong mat-rong.png)
DUOI_CU = 'M178-282C156-300 160-330 190-348C188-330 212-322 206-296C200-278 190-274 178-282Z'
DUOI_RONG = 'M178-282C156-299 161-329 194.5-348C192.5-337 198-327 202.5-314C206.5-316.5 209.3-321.5 209.3-328.5C215.3-322 216.8-311 211-300C205-286 192-274 178-282Z'      # ngọn lửa hai lọn: lọn chính ngọn ở giữa chùm, lọn phụ bên phải thấp hơn hẳn


MAY_CU = '<path d="M34 492C54 444 116 430 154 470" fill="none" stroke="#17191F" stroke-width="12" stroke-linejoin="round" stroke-linecap="round" />'
MAY_RONG = '<path d="M28 470C34 447 58 430 88 426C105 424 117 415 124 401C129 413 127 422 122 429C133 427 141 422 148 413C147 434 130 449 102 450C74 451 49 456 28 470Z" fill="#E2B24A" stroke="#17191F" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" />'


def mat_nho(s, k=.68, gan=16):
    """Thu nhỏ mắt khung 11 quanh tâm mỗi mắt (mắt, con ngươi, đốm sáng), bề dày nét viền giữ nguyên; thay nét mày dính mắt bằng lông mày rồng dáng lửa, cùng màu bờm, cách hẳn mắt. gan: dời mỗi mắt vào giữa, để khe giữa hai mắt bằng khung gốc (thu nhỏ quanh tâm làm khe rộng ra). User 2026-12-25."""
    assert s.count(MAY_CU) == 2
    s = s.replace(MAY_CU, MAY_RONG)
    X, Y = 94, 496
    t = lambda x, y: (round(X - gan + (x - X) * k, 1), round(Y + (y - Y) * k, 1))
    d = 'M42 508C54 456 116 446 146 482C136 534 74 548 42 508Z'
    assert s.count(d) == 2
    s = s.replace(d, re.sub(r'([\d.]+) ([\d.]+)', lambda m: '%s %s' % t(float(m[1]), float(m[2])), d))

    def tron(m):
        # đốm sáng lệch phải ở cả hai mắt, nên dời theo tâm mắt chứ không lấy đối xứng
        x, y, rx, ry = map(float, m.groups())
        c = X if x > 0 else -X
        return '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"' % (c * (1 - gan / X) + (x - c) * k, Y + (y - Y) * k, rx * k, ry * k)
    s, n = re.subn(r'<ellipse cx="(-?(?:94|84|104)\.0)" cy="(4(?:94|80)\.0)" rx="([\d.]+)" ry="([\d.]+)"', tron, s)
    assert n == 4, n
    return s


# đỉnh bờm hạ khuất sau trán, không lòi vệt đen giữa trán và gốc sừng (user 2026-12-25)
BOM_DINH = (('M-60 312C-150 300-226 352-236 430C', 'M-60 335C-135 300-226 352-236 430C'), ('C226 352 150 300 60 312Z', 'C226 352 135 300 60 335Z'))


def rong(mau, mong='#93A1B5', may=False):
    """HÌNH MẪU RỒNG user chốt 2026-12-25: khung 11 + mặt má vuốt nhọn, râu mảnh cuộn, chân trảo ưng, lông đuôi ngọn lửa.
    mau: bảng đổi màu khung 11 (4F7DAE thân, 3E6893 gai lưng và chân xa, EFE3C2 sừng và râu, F0E3BC bụng, CBB98A vạch bụng, E2B24A bờm và đuôi, F2D27A ngọc trán, F0C24A mắt); mong: màu móng; may: giữ hai đám mây."""
    s = G.doc('11')
    if not may:
        s = re.sub(r'<g transform="translate\((?:128,-8|-122,-4)\)[^>]*><path[^>]*/><path[^>]*/></g>', '', s)
    s = mat_nho(rau_rong(vuot_giao(s, mong)))
    for cu, moi in ((MAT_CU, MAT_RONG), (DUOI_CU, DUOI_RONG)) + BOM_DINH:
        assert s.count(cu) == 1
        s = s.replace(cu, moi)
    return G.to(s, mau)


def cuon_ba():
    """Dáng giao cuộn chung (khung 10) thêm khoanh thứ ba ở dưới cho con giao thân rất dài; chạy trong D1.nhuom như t.giao_cuon."""
    b = t.But('d', '#17191F', t.NET)
    duoi = t.cong([(80, -36, 27), (150, -34, 25), (202, -56, 19), (216, -104, 11), (198, -150, 1)])
    s = t.gai(b, duoi[:-12], 1, .5) + t.than_giao(b, duoi)
    vay = lambda y, X: ''.join(b.n_(f'M{x - 8} {y}Q{x} {y + 9} {x + 8} {y}', 2.8, '#6A768E') for x in X)
    tren = t.giao_cuon()
    tren = tren[len(t.bong(150)):]                                              # bỏ bóng, bóng vẽ lại theo khoanh dưới
    cu = t.cong([(60, -28, 27), (124, -26, 24), (172, -52, 18), (184, -102, 10), (166, -144, 1)])
    bo = t.gai(b, cu[:-12], 1, .5) + t.than_giao(b, cu)
    assert tren.startswith(bo)                                                  # bỏ đuôi cũ, đuôi mọc từ khoanh dưới
    s += t.dat(0, -60, 1, tren[len(bo):])
    s += b.p('M-150-84C-76-60 76-60 150-84C196-82 202-16 154-6C76 9-76 9-154-6C-202-16-196-82-150-84Z', t.MUC) + vay(-46, range(-153, 160, 34)) + vay(-25, range(-136, 140, 34))
    return t.bong(184) + s


def giao_long_trang():
    """2242:105: giao long màu trắng dài đến mấy chục trượng; đánh nhau trong đám khí trắng xóa. User 2026-12-25: dùng dáng giao chung, không dùng dáng rồng. Thân ba khoanh cho dài, khí trắng mờ ôm quanh; sừng, mắt tự chọn; không vẽ vết thương."""
    s = D1.nhuom(cuon_ba, MUC='#FAFBFD', MUC2='#CDD4DE', MUC3='#A7B1BF', BUNG='#E6EBF2', VAN='#B4BECC', BOM='#CDD4DE', LUC='#F2B93A').replace('#6A768E', '#BCC6D3').replace('#666D7E', '#BAC6D6').replace('#A6ABBE', '#8390A5')
    cum = ((-104, -250, 28), (106, -250, 28), (-70, -180, 26), (-118, -160, 28), (-158, -112, 28), (-190, -50, 28), (104, -178, 28), (142, -138, 26), (176, -96, 26), (222, -70, 26), (212, -30, 26))
    dai = ((-54, -352, .9, -8), (56, -350, .8, 10), (-104, -306, .8, -18), (108, -306, .7, 20), (-120, -168, 1, -10), (-172, -104, .95, -22), (120, -168, .95, 8), (222, -120, .8, 12))
    return G.dat(-10, 0, .83, aura_khoi(s, cum, dai, '#FFFFFF', 1.9) + s)


# Khung 12 rùa: mai 'M-112,-50' đỉnh y -200; vân mai 'M-30,-180' và 'M48,-146'; viền mai 'M-112,-62'; đầu trong nhóm translate(0,-78) scale(1.36), đỉnh đầu y -141.
MAI = 'M-112,-50 C-116'
VIEN_MAI = '<path d="M-112,-62'
DAU_RUA = '<g transform="translate(0,-78) scale(1.36)" >'
CHAN_RUA = 'M44,-50 C74,-60'


def rua_(mau):
    return G.to(G.doc('12'), mau)


def tren_mai(g):
    """Điểm trên viền mai theo góc g (độ, 0 = đỉnh, dương = phải): (x, y, góc pháp tuyến hướng ra)."""
    ds = []
    for i in range(101):
        u = i / 100
        x = 3 * (1 - u) ** 2 * u * 62 + 3 * (1 - u) * u * u * 116 + u ** 3 * 112
        y = -(200 * (1 - u) ** 3 + 600 * (1 - u) ** 2 * u + 420 * (1 - u) * u * u + 50 * u ** 3)
        ds.append((x, y))
    x, y = min(ds, key=lambda q: abs(math.degrees(math.atan2(q[0], -q[1] - 60)) - abs(g)))
    return (x if g >= 0 else -x), y, g


def mat_mai(g, lui=.82):
    """Gốc cho vật mọc TRƯỚC mai (vòi, gai): điểm viền mai theo góc g lùi vào mặt mai (lui .78 gần đỉnh, .88 gần mép dưới). Trả về (x, y, góc)."""
    x, y, r = tren_mai(g)
    return x * lui, -60 + (y + 60) * lui, r


def mai_cong(y, w, h, f):
    """Mái cong đầu đao: mép dưới ở y, nửa rộng w, cao h."""
    return G.p(f'M{-w},{y - 5} C{-w * .72:.0f},{y - 3} {-w * .58:.0f},{y - h * .5:.0f} {-w * .46:.0f},{y - h} L{w * .46:.0f},{y - h} C{w * .58:.0f},{y - h * .5:.0f} {w * .72:.0f},{y - 3} {w},{y - 5} C{w * .8:.0f},{y + 5} {-w * .8:.0f},{y + 5} {-w},{y - 5}Z', f, 3.2)


def thanh(c, mai, cua='#2A2420', k=1, thap=0, chan=None, rong=1):
    """Toà thành kiểu thành lâu trên đỉnh mai: tường có lỗ châu mai, cổng vòm, lầu hai tầng mái cong, hai vọng lâu. Chèn TRƯỚC mai để mai che chân thành. k: cỡ cả tòa (thu quanh đỉnh mai); thap: hạ chiều cao tường. chan: thành đứng TRƯỚC mai (chèn trước viền mai), chân tường ở y = chan, mép chân cong theo mai, cổng sát chân tường, cao theo tường. rong: giãn bề ngang tường và khoảng cách hai vọng lâu."""
    X = round(58 * rong, 1)
    s = ''.join(G.p(f'M{q * X - 12},-222 L{q * X - 12},-246 L{q * X + 12},-246 L{q * X + 12},-222Z', c, 3.2) + f'<g transform="translate({q * X},0)">{mai_cong(-246, 21, 15, mai)}</g>' for q in (-1, 1))
    s += G.p('M-20,-222 L-20,-250 L20,-250 L20,-222Z', c, 3.2) + G.p('M-13,-262 L-13,-280 L13,-280 L13,-262Z', c, 3.2)
    s += mai_cong(-248, 38, 18, mai) + mai_cong(-278, 27, 18, mai)
    s = f'<g transform="translate(0,{thap})">{s}</g>' if thap else s
    tuong = 'M-76,-146 L-76,-234 L-64,-234 L-64,-226 L-50,-226 L-50,-234 L-36,-234 L-36,-226 L-22,-226 L-22,-234 L-8,-234 L-8,-226 L8,-226 L8,-234 L22,-234 L22,-226 L36,-226 L36,-234 L50,-234 L50,-226 L64,-226 L64,-234 L76,-234 L76,-146Z'
    s += G.p(re.sub(r'-(234|226)\b', lambda m: str(thap - int(m[1])), tuong), c, 3.4)
    if chan is not None:
        h = 1 + (16 - thap) / 46          # cổng cao theo tường (tường cao 46 khi thap = 16)
        g = lambda y: f'{-168.5 - y * h:g}'
        d = re.sub(r'-(234|226)\b', lambda m: str(thap - int(m[1])), tuong).replace('M-76,-146', 'M-76,-172').replace('L76,-146Z', 'L76,-172 Q0,-162 -76,-172Z')
        d = re.sub(r'(-?\d+(?:\.\d+)?),', lambda m: f'{float(m[1]) * rong:g},', d).replace(' -76,-172Z', f' {-76 * rong:g},-172Z')
        s = s[:s.rindex('<path ')] + G.p(d, c, 3.4) + G.p(f'M-12,-168.5 L-12,{g(14.5)} C-12,{g(29.5)} 12,{g(29.5)} 12,{g(14.5)} L12,-168.5 Q0,-167 -12,-168.5Z', cua, 0)
        return f'<g transform="translate(0,{chan + 172 * k:g}) scale({k})">{s}</g>'
    h, r = 1 - thap / 40, 11 - thap / 7          # cổng thấp và hẹp theo tường
    s += G.p(f'M{-r:g},-184 L{-r:g},{-184 - 19 * h:g} C{-r:g},{-184 - 19 * h - 1.2 * r:g} {r:g},{-184 - 19 * h - 1.2 * r:g} {r:g},{-184 - 19 * h:g} L{r:g},-184Z', cua, 0)
    return f'<g transform="translate(0,{-200 + 185 * k:g}) scale({k})">{s}</g>'


def ly_quy():
    """465:121, 469:93: rùa lớn trong suốt kỳ dị, đôi mắt nhỏ xanh biếc, phun hàn khí. Mai trong: nhìn xuyên thấy thân bên trong."""
    s = rua_({'#8DAF8C': '#CDEBFA', '#7C9A78': '#BFE3F5', '#587A5E': '#A5D5EE', '#D9E6C6': '#EAF6FC', '#E3B23C': '#12A88C'})
    s = s.replace('fill="#A5D5EE"', 'fill="#A5D5EE" fill-opacity=".42"', 1).replace('fill="#BFE3F5"', 'fill="#BFE3F5" fill-opacity=".35"', 1)
    trong = '<g opacity=".62">' + G.p('M-84,-50 C-90,-116 -50,-158 0,-158 C50,-158 90,-116 84,-50Z', '#8CC4E4', 2.4) + G.n_('M0,-156 L0,-120 M-26,-152 C-34,-136 -38,-120 -40,-100 M26,-152 C34,-136 38,-120 40,-100 M-52,-138 C-62,-120 -66,-100 -68,-80 M52,-138 C62,-120 66,-100 68,-80', 2.6, '#5E9CC4') + '</g>'
    s = G.truoc(s, '<path d="' + MAI, trong)
    s = G.truoc(s, VIEN_MAI, G.n_('M-94,-96 C-90,-134 -68,-164 -40,-178', 6, '#FFFFFF'))
    s = s.replace('rx="11" ry="13"', 'rx="7.6" ry="8.6"').replace('rx="2.6" ry="10"', 'rx="2.2" ry="6.4"').replace('<ellipse cx="25.6" cy="-9" rx="3" ry="3.8"', '<ellipse cx="27" cy="-7.4" rx="2.2" ry="2.6"')
    return T(s + dat(-10, -35, 1.1, dat(4, 203, 1, han_khi()), 25))          # user 2026-12-25: hàn khí như Hàn Giao


def tham_linh():
    """1218: viễn cổ cự quy, trên lưng là cả toà cự thành (Huyền Vũ Thành) chậm rãi di động trên biển."""
    s = rua_({'#8DAF8C': '#6F8A72', '#7C9A78': '#4F6A56', '#587A5E': '#34503C'})
    return T(G.truoc(s, VIEN_MAI, thanh('#B5AA94', '#5A6A7A', k=.8, thap=-2.4, chan=-165, rong=1.1)))          # user 2026-12-25: thành nhỏ, đứng trước mai, tường cao 1,4 lần bản thap=16


def voi(x, y, r, dai, cong_, w=8.5, f='#9A78C8', g='#E6D6F4', tron=False, vang=False, cuon=1):
    """Xúc tu kiểu vòi bạch tuộc: gốc to thon dần, đầu cuộn, giác mút ở mặt trong. r = hướng mọc (độ), cong_ = chiều cuộn (+1 phải, -1 trái). tron: gốc loe nhẹ và bo tròn, cho vòi mọc lộ gốc trên mặt mai. vang: đai vàng ôm quanh chân vòi. cuon: độ cuộn ở đầu vòi."""
    P, a, q = [(0, 0)], 0, 26
    for i in range(q):
        u = i / q
        a += cong_ * (-.055 if u < .35 else .02 + .42 * cuon * max(0, u - .45))
        P.append((P[-1][0] + dai / q * math.sin(a), P[-1][1] - dai / q * math.cos(a)))
    R_ = [w * (1 - i / q) ** .8 + 1.4 + (1.8 * max(0, 1 - i / 5) ** 2 if tron else 0) for i in range(q + 1)]
    N = []
    for i in range(q + 1):
        A, C = P[max(0, i - 1)], P[min(q, i + 1)]
        d = math.hypot(C[0] - A[0], C[1] - A[1])
        N.append((-(C[1] - A[1]) / d, (C[0] - A[0]) / d))
    ben = lambda k: [(P[i][0] + k * N[i][0] * R_[i], P[i][1] + k * N[i][1] * R_[i]) for i in range(q + 1)]
    d = 'M' + 'L'.join(f'{a_:.1f},{b_:.1f} ' for a_, b_ in ben(1) + ben(-1)[::-1]) + ('A{0:.1f},{1:.1f} 0 0 0 {2:.1f},{3:.1f}Z'.format(R_[0], R_[0], *ben(1)[0]) if tron else 'Z')
    s = G.p(d, f, 3.2) + ''.join(G.e(P[i][0] + cong_ * N[i][0] * R_[i] * .35, P[i][1] + cong_ * N[i][1] * R_[i] * .35, R_[i] * .36, R_[i] * .36, g, 0) for i in range(5, 20, 3))
    if vang:
        b_ = R_[0] + 2.6          # vòng khép kín quanh gốc, đoạn trên khuất sau vòi (không để hở thành chữ U)
        d = f'M0,{-b_:.1f} A{b_:.1f},{b_:.1f} 0 1 0 .1,{-b_:.1f}Z'
        s = G.n_(d, 9, HV.VIEN_CO) + G.n_(d, 5.4, HV.VANG_CO) + G.n_(d, 1.2, HV.VANG_SANG) + s
    return G.dat(x, y, 1, s, r)


def thach_nguyen():
    """1685:33: cự thú như rùa biển thật lớn, trên lưng mọc hơn mười xúc tu như vòi bạch tuộc; 1686: phun cột sáng lam. 11 vòi mọc từ sống mai; chân là vây bơi."""
    s = rua_({'#8DAF8C': '#4F8A9A', '#7C9A78': '#34687A', '#587A5E': '#1F4A5A', '#D9E6C6': '#BFE0E6'})
    s = G.bo(s, 'M72,1 L72,-6')
    vay_ = 'M46,-50 C86,-62 134,-44 158,-8 C162,2 150,6 138,2 C112,-8 86,-10 62,-8 C54,-20 50,-30 46,-50Z'
    s = s.replace(G.duong(s, CHAN_RUA), vay_)
    # user 2026-12-25: vòi trước mai và sau mai đan xen; vòi trước mọc ngay trên mặt mai, lộ gốc tròn; vòi sau ở xa nên ngắn hơn vòi trước, độ dài không đều
    sau = ''.join(voi(*tren_mai(g), d, c, w=7.4) for g, d, c in ((-69, 74, -1), (67, 66, 1), (-41, 82, -1), (38, 90, 1), (2, 86, 1)))
    def truoc(g, d, c, lui):
        return voi(*mat_mai(g, lui), d, c, tron=True, vang=True)          # user 2026-12-25: chân xúc tu viền vàng
    tr = ''.join(truoc(*q) for q in ((-82, 92, -1, .85), (81, 99, 1, .86), (-54, 124, -1, .82), (52, 113, 1, .84), (-22, 134, -1, .8), (20, 146, 1, .78)))
    s = G.truoc(G.truoc(s, '<path d="' + MAI, sau), VIEN_MAI, tr)
    # cổ thú (user 2026-12-25): bỏ hoa văn trên trán, mai, vây; chính viền mai là dải sóng cuộn kiểu cổ
    vien = re.search(r'<path d="' + re.escape(VIEN_MAI[9:]) + r'[^>]*/>', s)[0]
    # user 2026-12-25: dải sóng cổ mạ vàng làm viền chân mai, cỡ vừa bề dày viền, cắt theo đúng hình viền mai
    # viền đứt một đoạn trống ở giữa, dưới cằm: vẽ nửa phải từ x = HO rồi lật
    HO = 37
    mep = lambda giua: [(x, y) for x, y in ((112 * (u ** 3 - (1 - u) ** 3) + 240 * (u * u * (1 - u) - u * (1 - u) ** 2), -(giua[0] * (u ** 3 + (1 - u) ** 3) + 3 * giua[1] * u * (1 - u))) for u in (i / 60 for i in range(30, 61))) if x > HO + 3]
    noi = lambda ds: ' L'.join(f'{x:.1f},{y:.1f}' for x, y in ds)
    dv = f'M{HO},-45 L{noi(mep((62, 42)))} C120,-54 120,-42 112,-36 L{noi(mep((36, 18))[::-1])} Q{HO},-23 {HO},-28Z'
    song = HV.dai_song(lambda x: -24.6 - 13.5 * (x / 112) ** 2, 114, .56, 7, x_mut=130)
    s = s.replace(vien, HV.doi(G.cat('vien-song', dv, G.p(dv, '#1F4A5A', 0) + song)))
    # hoa văn mũi: đầu cuộn ôm lỗ mũi, đuôi vuốt sang hai bên (như Hỏa Thiềm)
    s += HV.doi(HV.moc(9.4, -55, 90, .62, 56, -8, 10, 8.4, 1.1) + G.e(9.4, -55, 2.4, 2.9, VIEN, 0))
    return T(aura_khoi(s, (), (), '#96D4FF', 2) + s)          # user 2026-12-25: aura sáng lam nhạt


def nut(diem, w=5, f='#1B1613'):
    """Khe nứt gấp khúc: mảng thon, rộng nhất ở giữa, nhọn hai đầu."""
    n, tr, ph = len(diem) - 1, [], []
    for i, (x, y) in enumerate(diem):
        (x0, y0), (x1, y1) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
        d = math.hypot(x1 - x0, y1 - y0)
        r = w / 2 * (0 if i in (0, n) else 1 - .35 * (i == n - 1))
        tr.append((x - (y1 - y0) / d * r, y + (x1 - x0) / d * r))
        ph.append((x + (y1 - y0) / d * r, y - (x1 - x0) / d * r))
    return G.p('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in tr + ph[-2:0:-1]) + 'Z', f, 0)


NUT_MAI = (((-111, -100), (-99, -108), (-92, -101), (-81, -111), (-70, -105)), ((-92, -103), (-91, -89), (-83, -81), (-85, -70)), ((-90, -160), (-81, -148), (-88, -136), (-78, -126), (-81, -113)), ((-87, -137), (-98, -133), (-104, -123)),
           ((-56, -178), (-62, -163), (-52, -153), (-58, -141), (-52, -134)), ((-27, -172), (-21, -161), (-28, -152), (-16, -144), (-18, -138)), ((-107, -76), (-98, -80), (-94, -70)),
           ((113, -90), (101, -97), (94, -88), (82, -95), (72, -88)), ((94, -90), (97, -77), (89, -68), (91, -56)), ((94, -152), (83, -143), (87, -130), (76, -121), (80, -108)), ((86, -131), (99, -125), (103, -113)),
           ((62, -178), (55, -164), (65, -152), (57, -143), (60, -130)), ((20, -172), (27, -160), (19, -152), (28, -143), (24, -138)), ((62, -153), (72, -157), (77, -150)), ((-54, -153), (-42, -156), (-38, -148)))


def huyen_vu():
    """1727:62-68, 136: mảng lưng như đại địa sẫm màu khô hạn dị thường, vô số lỗ hổng thành rãnh rất sâu đan xen; toà thành đen ở giữa; đầu dữ tợn mọc mười mấy sừng cong nhọn, cổ có vảy đen.
    User 2026-12-25: tư thế này không thấy cổ nên không vẽ; mai không đen mà nâu xám tối, khô nứt nẻ; da vảy đen; thành như Tham Linh. 12 sừng: hàng sau 8 chiếc dài, hàng trước 4 chiếc ngắn."""
    s = rua_({'#8DAF8C': '#434B57', '#7C9A78': '#6E645B', '#587A5E': '#5A514A', '#D9E6C6': '#857A6F', '#E3B23C': '#E8C040'})
    vay_ = lambda ds: ''.join(G.n_(f'M{x - 4.5},{y} Q{x},{y + 6} {x + 4.5},{y}', 2, '#76818F') for x, y in ds)
    s = cat2(s, CHAN_RUA, 'vay-chan', vay_((x + 5.5 * (k % 2), y) for k, y in enumerate((-40, -32, -24, -16)) for x in (56, 67, 78, 89, 100)))
    mai = G.duong(s, MAI)
    s = G.truoc(s, VIEN_MAI, G.cat('mai-nut', mai, ''.join(nut(d, 7.4 if len(d) > 4 else 5.4) for d in NUT_MAI)) + thanh('#3E4250', '#23252E', '#101114', k=.8, thap=-2.4, chan=-166, rong=1.1))
    sg = lambda x, y, k, r: ''.join(G.dat(q * x, y, 1, G.dat(0, 0, 1, f'<g transform="scale({q * k},{k})">' + G.p('M-7,2 C-7,-14 0,-30 16,-42 C11,-28 9,-14 7,2Z', '#D6CDB4', 2.8 / k) + '</g>'), q * r) for q in (-1, 1))
    s = s.replace(DAU_RUA, DAU_RUA + sg(9, -42, .45, 0) + sg(24, -38, .6, 16) + sg(38, -27, .72, 30) + sg(47, -12, .6, 50), 1)
    dau = 'M-48,-2 C-50,-34'
    i = s.index(dau)
    s = s[:i] + G.sau(s[i:], dau, G.cat('vay-mat', G.duong(s, dau), vay_((q * x, y) for q in (-1, 1) for x, y in ((42, 6), (34, 12), (42.5, 16), (34, 21), (4.8, -22))) + vay_(((0, -15),))) + sg(7, -34, .4, 0) + sg(21, -32, .36, 10))
    return T(s)


def cu_quy():
    """1210:45-47: cự quy kéo hàng của thương đội, cao bốn năm trượng, bề ngang bảy tám trượng; trên lưng có thùng xe bằng gỗ xanh (bên trong chứa được hơn mười người), phía trước là chỗ ngồi của phu xe; 1213: mai rụt lại như tảng đá xanh khổng lồ.
    User 2026-12-25: mai xanh đá; thùng xe như xe ngựa cổ trang (ảnh mẫu: mui vòm có nẹp viền, thân hộp có cột góc, ô chấn song), đứng trước mai; bệ ngồi chỉ là một thanh ngang với hai thanh chống xuống mai."""
    s = rua_({'#8DAF8C': '#B89A4A', '#7C9A78': '#80979B', '#587A5E': '#5F777D', '#D9E6C6': '#B4C5C6'})
    go, dam, sang = '#5E9E86', '#3C7562', '#8CC4AC'
    xe = G.p('M-64,-170 L-64,-250 C-54,-284 54,-284 64,-250 L64,-170 Q0,-163 -64,-170Z', go, 3.6)          # mặt trước thùng, đầu hồi vòm
    xe += G.p('M-28,-167 L-28,-240 L28,-240 L28,-167 Q0,-165 -28,-167Z', dam, 3.2) + G.n_('M0,-240 L0,-166', 2.6)          # cửa hai cánh
    xe += ''.join(G.p(f'M{x},-234 L{x + 16},-234 L{x + 16},-206 L{x},-206Z', '#24483D', 2.2) + G.n_(f'M{x + 5.3},-233 L{x + 5.3},-207 M{x + 10.7},-233 L{x + 10.7},-207 M{x + 1},-220 L{x + 15},-220', 1.8, sang) for x in (-22, 6))          # chấn song
    xe += ''.join(G.p(f'M{x},-169 L{x},-250 L{x + 9},-250 L{x + 9},-168Z', dam, 3) for x in (-67, 58)) + G.p('M-67,-252 L67,-252 L67,-243 L-67,-243Z', dam, 3)          # cột góc, xà ngang
    xe += G.p('M-78,-248 C-62,-292 62,-292 78,-248 L67,-248 C52,-278 -52,-278 -67,-248Z', sang, 3.4)          # nẹp mui vòm
    be = ''.join(G.p(f'M{q * 38},-162 L{q * 46},-162 L{q * 51},-141 L{q * 43},-141Z', sang, 3) for q in (-1, 1)) + G.p('M-60,-171 L60,-171 L60,-160 L-60,-160Z', sang, 3.4)
    return T(G.truoc(s, VIEN_MAI, dat(0, 5, 1, xe + be)))


# Màu khôi lỗi nói chung (user 2026-12-25, theo ảnh mẫu): kim loại sỉn vàng đồng, điểm nhấn xanh cyan neon ở mắt, khớp, lõi
DONG = dict(sam='#43351C', dam='#70592A', vua='#8E7438', sang='#A88B4B', vien='#C0A15C')
NEON, NEON_SANG = '#25E6DC', '#D9FFFB'


def cham_neon(x, y, r=4):
    """Chấm cyan neon có quầng sáng, dùng cho khớp, đinh, lõi của khôi lỗi."""
    return G.e(x, y, r * 2.1, r * 2.1, NEON, 0).replace('/>', ' fill-opacity=".28"/>') + G.e(x, y, r, r, NEON, 2) + G.e(x, y, r * .42, r * .42, NEON_SANG, 0)


def quang_tru(x, y, dai, goc, w0=9, w1=25):
    """Quang trụ lam phun từ miệng (x, y) sang trái: chùm sáng nở dần, lõi trắng, tan ở cuối. goc: xoay chùm, -90 là phả thẳng xuống."""
    lop = lambda k, m, o: f'<path d="M0,{-w0 * k} L{-dai},{-w1 * k} L{-dai},{w1 * k} L0,{w0 * k} Z" fill="url(#{m})" opacity="{o}"/>'
    mau = lambda i, c: f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{-dai}" y2="0"><stop offset="0" stop-color="{c}"/><stop offset=".6" stop-color="{c}" stop-opacity=".85"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>'
    nhoe = '<filter id="qt-nhoe" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>'
    return dat(x, y, 1, mau('qt-lam', '#3E9BFF') + mau('qt-nhat', '#8FD3FF') + mau('qt-trang', '#FFFFFF') + nhoe + f'<g filter="url(#qt-nhoe)">{lop(1.35, "qt-lam", .75)}</g>' + lop(.8, 'qt-nhat', .95) + lop(.36, 'qt-trang', 1), goc)


def quy_khoi_loi():
    """784:107-109: rùa lớn cao ba trượng, linh quang toàn thân lấp lóe; trên mai mọc băng trùy dài sắc nhọn tỏa hàn khí; 814, 816: há miệng phun lam sắc quang trụ.
    User 2026-12-25: kim loại vàng đồng sỉn, mắt và chấm cyan neon, miệng phun quang lam, aura xanh nhạt, gai xếp trước sau mai như vòi Thạch Nguyên Quy."""
    s = rua_({'#8DAF8C': DONG['sang'], '#7C9A78': DONG['vua'], '#587A5E': DONG['dam'], '#D9E6C6': DONG['vien'], '#E3B23C': NEON})
    s = s.replace('rx="2.6" ry="10" fill="#2A2E33"', f'rx="5" ry="6.4" fill="{NEON_SANG}"').replace('<ellipse cx="25.6" cy="-9" rx="3" ry="3.8" fill="#fff"', '<ellipse cx="29" cy="-4" rx="0" ry="0" fill="#fff"')
    s = re.sub(r'<path d="M-24,28 C-10,35 10,35 24,28"[^>]*/>', G.p('M-19,24 C-10,20 10,20 19,24 C19,36 10,39 0,39 C-10,39 -19,36 -19,24Z', '#1E3A5C', 3.2) + G.e(0, 30, 11, 5.6, '#BFEBFF', 0), s)
    bang = lambda x, y, r, h, w: G.dat(x, y, 1, G.p(f'M{-w},6 L0,{-h} L{w},6Z', '#D6F2FF', 3) + G.p(f'M{w * .1:.1f},4 L0,{-h + 10} L{w * .8:.1f},4Z', '#8CCFF0', 0), r)
    sau = ''.join(bang(*tren_mai(g), h, 8) for g, h in ((-69, 38), (67, 33), (-41, 42), (38, 46), (2, 44)))
    def truoc(g, h, lui):
        x, y, r = mat_mai(g, lui)
        return bang(x, y, r, h, 9.5) + G.dat(x, y, 1, G.p('M-14,2 C-14,-3 14,-3 14,2 C14,12 -14,12 -14,2Z', DONG['vien'], 3), r)          # đế đồng tròn ôm gốc băng trùy
    tr = ''.join(truoc(*q) for q in ((-83, 58, .88), (81, 63, .86), (-54, 74, .82), (52, 67, .84), (-22, 80, .8), (20, 88, .78)))
    khop = ''.join(cham_neon(x, y) for x, y in ((88, -150), (-88, -150), (48, -146), (-48, -146)))
    vien = ''.join(cham_neon(x, -50 + 14 * (1 - (x / 112) ** 2), 3.2) for x in (-98, -78, 78, 98))
    s = G.truoc(s, '<path d="' + MAI, sau)
    s = G.truoc(s, VIEN_MAI, khop + tr)
    s = G.truoc(s, DAU_RUA, vien)
    s = cat2(s, 'M44,-50', 'khop-quy', G.n_('M40,-22 L110,-22', 3, DONG['sam']) + G.e(80, -14, 3.6, 3.6, NEON, 1.8))
    dd = G.duong(s, 'M-48,-2 C-50,-34')
    s = G.sau(s, 'M-48,-2 C-50,-34', G.cat('tam-dau-quy', dd, G.n_('M-34,-46 C-42,-20 -42,10 -32,40 M34,-46 C42,-20 42,10 32,40', 2.6, DONG['sam']) + G.p('M-9,-50 L9,-50 L6,-28 L0,-22 L-6,-28Z', DONG['vien'], 2.6) + G.e(0, -36, 3.4, 3.4, NEON, 1.6)))
    # user 2026-12-25: lam quang phả xuống phía dưới, loang thành vũng sáng trên đất trước mặt
    vung = '<filter id="vung-nhoe" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="5"/></filter><g filter="url(#vung-nhoe)">' + G.e(0, 26, 84, 15, '#4FA6FF', 0).replace('/>', ' fill-opacity=".6"/>') + G.e(0, 26, 50, 8, '#D6F0FF', 0).replace('/>', ' fill-opacity=".9"/>') + '</g>'
    return T(dat(0, -20, 1, aura_khoi(s, (), (), '#9FEBF2', 1.7) + s + vung + quang_tru(0, -43, 78, -90, 10, 44)))


def thiem_co():
    """784:19-21, 113: như cóc khổng lồ, da toàn thân đỏ như lửa, đôi mắt xanh lục; mỗi khi hít thở trên thân hiện một đám mây màu hồng: vẽ thành khói hồng mờ thở ra từ miệng (user 2026-12-25).
    Cổ thú (user 2026-12-25): hoa văn cổ vàng ở bốn chân và dáng ria mép cuộn vào lỗ mũi, thay các đốm vàng của khung."""
    s = re.sub(r'<ellipse [^>]*fill="#F6A53C"[^>]*/>', '', G.doc('13'))
    # user 2026-12-25: hoa văn nhỏ ở bốn chân, nghiêng xuôi theo chiều chân; cặp ria: đầu cuộn vào lỗ mũi, đuôi vuốt sang hai bên; trán, má bỏ
    def chan(x, y, k, r):
        return G.dat(x, y, k, G.dat(-3, 0, 1, HV.moc_s()), r)          # một khối liền
    s = s.replace('stroke-width="3.6" /><path d="M78,-6 C92', 'stroke-width="3.6" />' + chan(107, -33, .74, -24) + '<path d="M78,-6 C92')
    s = re.sub(r'<ellipse cx="9" cy="-140"[^>]*/>', '', s)
    ria = HV.moc(14, -140, 90, .86, 62, -10, 10, 8.4, 1.1) + G.e(14, -140, 3, 3.6, G.VIEN, 0)
    s += HV.doi(ria + chan(55, -26, .66, -7))
    # user 2026-12-25: hơi thở hồng phả thẳng ra phía trước (không kiềng), aura lửa đỏ mờ
    cho = ((-62, -190, 1, -34), (0, -204, 1.15, 0), (62, -190, 1, 34), (-102, -156, .95, -52), (102, -156, .95, 52), (-90, -112, .9, -44), (90, -112, .9, 44), (-106, -70, .85, -52), (106, -70, .85, 52), (-112, -34, .75, -66), (112, -34, .75, 66))
    # user 2026-12-25: một làn khói phả thẳng ra trước, gốc ở hai lỗ mũi; không kẻ nét hồng đậm
    hoi = ((-14, -137, 4), (14, -137, 4), (-12, -126, 6), (12, -126, 6), (-8, -114, 8), (8, -114, 8), (0, -101, 11), (-7, -90, 10), (7, -89, 10), (0, -76, 15), (-17, -64, 16), (17, -63, 16), (0, -52, 21), (-30, -40, 19), (30, -39, 19), (-12, -28, 22), (14, -26, 22), (-42, -20, 15), (42, -19, 15))
    ve = lambda k, m: ''.join(G.e(x, y, r * k, r * k, m, 0) for x, y, r in hoi)
    nhoe = lambda i, d, o, nd: f'<filter id="{i}" x="-30%" y="-40%" width="160%" height="180%"><feGaussianBlur stdDeviation="{d}"/></filter><g opacity="{o}" filter="url(#{i})">{nd}</g>'
    khoi = nhoe('tho1', 7, .55, ve(1.12, '#F29BB4')) + nhoe('tho2', 6, .7, ve(.78, '#FFD3DF')) + ''.join(sao4(x, y, r, '#FFFFFF') for x, y, r in ((-22, -36, 7), (26, -56, 6), (8, -20, 5)))
    return T(aura_lua(s, cho, ('#E8392A', '#FF7A55')) + s + khoi)


# ---------- lô 4: giáp xác, trùng, hoa, cá (vẽ lại 2026-12-25 theo ra-soat-dot2.md, skill pntt-linh-thu) ----------
def canh_xoay(x, y, k, r, f, d, lat_=False, mo=1):
    """Cánh trùng trong mờ mọc từ (x, y), xoay r độ; lat_ = cánh bên trái người xem."""
    c = G.dat(0, 0, 1, canh(0, 0, f, d, k), r)
    c = G.lat(c) if lat_ else c
    return f'<g transform="translate({x},{y})" opacity="{mo}">{c}</g>'


def hai_canh(x, y, k, r, f, d, mo=.9):
    return canh_xoay(x, y, k, r, f, d, False, mo) + canh_xoay(-x, y, k, r, f, d, True, mo)


def hat():
    """1062:67-75: cự hạt toàn thân xanh biếc, hai độc vĩ đen thui, bốn cánh, lưng có quái văn giống mặt người còn mờ (ấu trùng).
    Hai đuôi (đuôi khung + bản lật, cùng gốc sau thân, xoè ra hai bên), bốn cánh trong mờ mọc sau lưng, văn mặt người sẫm trên mai phía trên mắt."""
    s = G.to(G.doc('17'), {'#D9B563': '#8C705A', '#94702F': '#54433A', '#F6E7B8': '#E9DCC6', '#C9503A': '#FFD23A'})   # user 2026-12-25 chọn nâu đất ngả xám, dù truyện tả xanh biếc
    a = s.index('<g transform="translate(-33.3,-218.8)')
    m = re.search(r'<ellipse cx="24" cy="-96"[^>]*/>', s)
    # user 2026-12-25: hai đuôi nâng cao, chếch lên, nằm sau cánh (cánh che lên đuôi); cỡ đốt, ngòi giữ như khung
    dot = ((74, -254, 14.5), (97, -236, 16), (107, -209, 17.5), (102, -180, 19), (86, -155, 20.5), (65, -133, 22), (43, -113, 23.5), (24, -96, 25))
    ngoi = '<g transform="translate(74,-254) rotate(-152) scale(1,-1)">' + G.p('M-4,-13 C22,-18 42,-8 50,22 C36,8 18,8 -4,13Z', '#1D1F26', 3.6) + '</g>'
    duoi = ngoi + ''.join(G.e(x, y, r, r, '#3A3D46', 3.6) for x, y, r in dot)
    c = hai_canh(14, -97, .8, -38, '#F3EDE2', '#CDBDA8') + hai_canh(16, -104, .62, 4, '#F3EDE2', '#CDBDA8')      # gốc cánh trên chìm trong thân
    s = s[:a] + G.lat(duoi) + duoi + c + s[m.end():]
    # user 2026-12-25: hai càng quay xuống; tay vòng ra ngoài rồi gập xuống, chui vào gốc càng
    s = s.replace('M50,-86 Q104,-78 112,-112', 'M50,-88 Q112,-112 119,-68').replace('translate(114,-130) rotate(10)', 'translate(120,-58) rotate(174)')
    van = G.n_('M-22,-112 C-16,-118 -8,-118 -4,-112 M4,-112 C8,-118 16,-118 22,-112 M-10,-100 C-4,-96 4,-96 10,-100', 3.6, '#3A2C24') + G.e(0, -106, 2.8, 3.4, '#3A2C24', 0)
    d = re.search(r'<ellipse cx="0" cy="-78" rx="61" ry="52"[^>]*/>', s).group(0)
    s = s.replace(d, d + van, 1)
    return T(s)


def sung_cong(b, rong, khac, f='#E8503E', toi='#A92F26'):
    """Một sừng nhìn ngang: thon dần theo đường tâm Bezier b (4 điểm, gốc ở điểm đầu), chân bo tròn, khac = vị trí các ngấn (0..1)."""
    def diem(u):
        v = 1 - u
        x, y = (sum(c * q[i] for c, q in zip((v ** 3, 3 * v * v * u, 3 * v * u * u, u ** 3), b)) for i in (0, 1))
        dx, dy = (3 * (v * v * (b[1][i] - b[0][i]) + 2 * v * u * (b[2][i] - b[1][i]) + u * u * (b[3][i] - b[2][i])) for i in (0, 1))
        d = (dx * dx + dy * dy) ** .5 or 1
        w = rong / 2 * (1 - u) ** .75
        return x, y, -dy / d * w, dx / d * w, dx / d, dy / d
    ds = [diem(i / 24) for i in range(25)]
    tr, ph = [f'{x + a:.1f},{y + c:.1f}' for x, y, a, c, *_ in ds], [f'{x - a:.1f},{y - c:.1f}' for x, y, a, c, *_ in ds[:-1]]
    h = rong * .5
    o = G.p(f'M{tr[0]} L' + ' L'.join(tr[1:] + ph[::-1]) + f' A{h:.1f},{h * .55:.1f} 0 0 0 {tr[0]}Z', f, 3.4)
    for u in khac:
        x, y, a, c, tx, ty = diem(u)
        o += G.n_(f'M{x + a * .72:.1f},{y + c * .72:.1f} Q{x - tx * 3:.1f},{y - ty * 3:.1f} {x - a * .72:.1f},{y - c * .72:.1f}', 2, toi)
    return o


SUNG_TD = {'A': (((0, 0), (-3, -20), (4, -40), (24, -52)), 16, (.2, .38, .56)),      # cong một nhịp, như Ngân giáp giác mãng
           'B': (((0, 0), (3, -16), (9, -34), (20, -52)), 15, (.25, .45)),            # gần thẳng, ngả sau, như sừng lân
           'C': (((0, 0), (4, -32), (34, -22), (58, -46)), 14, (.18, .32, .46))}      # dài, uốn chữ S vuốt ra sau, kiểu rồng


def tich_dich(kieu='C'):      # user chọn sừng C 2026-12-25
    """1297-1298: thằn lằn khổng lồ bích lục, đốm đen như đồng tiền, hai sừng đỏ như san hô, lưỡi dài trong suốt.
    Sừng cong màu đỏ san hô mọc từ đỉnh đầu (gốc sau đầu), đốm tròn đen có lỗ vuông như đồng tiền trên lưng, lưỡi trong mờ thè ra."""
    s = G.bo(G.to(G.doc('14'), {'#3F5732': '#2C9A5A', '#66864A': '#4FC07E', '#DCE3B0': '#E8F6C8'}), 'M-3.0,-6 C4.8')   # bỏ vảy cung khung, thay bằng đốm đồng tiền

    # user 2026-12-25: sừng dáng bình thường, chỉ lấy MÀU đỏ san hô; nhìn ngang nên hai sừng gần trùng nhau, chiếc xa chỉ lệch nhẹ và khuất sau đầu
    mot = sung_cong(*SUNG_TD[kieu])
    sh = G.dat(-62, -89, .96, mot)
    gan = G.dat(-52, -75, 1, mot)
    i = s.index('<path d="M-150,-60')
    s = s[:i] + sh + s[i:]
    tien = ''.join(G.e(x, y, 8, 7, '#1A2418', 0) + G.p(f'M{x - 2.4},{y - 2.4} L{x + 2.4},{y - 2.4} L{x + 2.4},{y + 2.4} L{x - 2.4},{y + 2.4}Z', '#4FC07E', 0) for x, y in ((-28, -82), (4, -86), (34, -84), (64, -76), (90, -66), (-10, -64), (20, -66), (50, -60), (112, -58)))
    s = G.truoc(s, '<path d="M-48,-78', tien)        # đốm trên thân, dưới chân gần
    luoi = G.p('M-146,-50 C-164,-49 -174,-38 -175,-22 C-176,-6 -160,-2 -156,-14 C-160,-12 -165,-16 -164,-24 C-163,-36 -156,-42 -146,-43Z', '#F4B8C8', 2.6, ex='fill-opacity=".55"')
    # cổ thú (1298, 1300 "biến dị Cổ Thú"): hoa văn cổ ở hai đùi, mũi; giữ đốm đồng tiền truyện tả
    hv = HV.moc(-37, -34, -10, .62, 27, -5, 10.5) + HV.moc(51, -35, -10, .62, 27, -5, 10.5) + HV.moc(-139, -53, 88, .46, 38, -5, 10) + G.e(-139, -53, 1.8, 2, G.VIEN, 0)      # chân: thấp; mũi: cuộn ôm lỗ mũi, đuôi vuốt ra sau
    return T(luoi + s + gan + hv)


def cu_giai():
    """1472:115-119: cua lớn cao hơn mười trượng, cả người phát thanh sắc u quang như mặc chiến giáp xanh, trên giáp có gai nhọn; hai càng lớn; con ngươi xanh. Tám chân (thêm đôi thứ tư), gai nhọn trên mép mai.
    User 2026-12-25: mặc dải giáp xanh chạy ngang, khoét hở miệng và cằm, khoét nhẹ dưới mắt; càng, chân, cuống mắt, phần da hở màu cua tự nhiên (nâu cam đất)."""
    GIAP, GDAM, GSANG, DA, DA_DAM, DA_SANG = '#3E9A8A', '#1F5E56', '#A9DED1', '#C88A5C', '#8C5838', '#DDAC80'
    s = G.to(G.doc('16'), {'#D9B563': DA, '#94702F': DA_DAM, '#F6E7B8': '#BFEDE0', '#C9503A': '#3EC86A'})
    chan = 'M80,-72 L140,-120 L158,-8 L161,-8 L152,-142 L72,-84Z'
    i = s.index('/>') + 2
    s = s[:i] + G.lat(G.p(chan, DA_DAM, 3.6)) + G.p(chan, DA_DAM, 3.6) + s[i:]
    gai_ = ''.join(G.p(f'M{x - 8},{y + 5} L{x + x * .1:.0f},{y - 19} L{x + 8},{y + 5}Z', GIAP, 3.4) for x, y in ((0, -132), (-52, -126), (52, -126)))
    s = s.replace('Q112,-92 112,-130', 'Q112,-92 112,-142')      # tay kéo dài chui vào gốc càng, khung hở một khe
    s, n = re.subn(r'translate\(112,-154\) rotate\(8\) scale\(0\.95\)(.*?)stroke-width="3\.78\d*"', r'translate(113,-157) rotate(8) scale(1.12)\1stroke-width="3.2"', s)      # user 2026-12-25: hai càng lớn lên một chút
    assert n == 2
    s = re.sub(r'<path d="M34,-108 Q50[^>]*/>', '', s)            # bỏ vệt sáng khung, trùng chỗ giáp hở
    than = G.duong(s, 'M0,-132 C34')
    # user 2026-12-25: một dải giáp chạy ngang; dưới khoét hở hẳn miệng và cằm, mép trên khoét nhẹ ngay dưới từng mắt
    dai = 'M-130,-160 L-46,-160 L-46,-128 C-45,-107 -11,-107 -10,-128 L-10,-160 L10,-160 L10,-128 C11,-107 45,-107 46,-128 L46,-160 L130,-160 L130,-56 L88,-54 C74,-46 62,-42 50,-40 C50,-66 36,-79 0,-79 C-36,-79 -50,-66 -50,-40 C-62,-42 -74,-46 -88,-54 L-130,-56Z'
    nua = G.n_('M54,-90 L96,-82', 3, GDAM) + ''.join(G.e(x, y, 2.8, 2.8, GSANG, 1.6) for x, y in ((64, -103), (68, -64)))
    vien = f'<path d="{dai}" fill="none" stroke="{GSANG}" stroke-width="13" stroke-linejoin="round"/>'
    giap = f'<path d="{than}" fill="{DA_SANG}"/>' + G.cat('dai-cu-giai', dai, f'<path d="{dai}" fill="{GIAP}"/>' + nua + G.lat(nua) + vien)
    s = G.sau(s, 'M0,-132 C34', G.cat('giap-cu-giai', than, giap))
    return T(G.truoc(s, '<path d="M0,-132 C34', gai_))


def bo_ngua_():
    """Kim Bối Yêu Lang (x00114, DB ghi "Bọ ngựa"; tên ở 340:111). 337, 340: bọ ngựa rất lớn, xám đen, mắt lục quang, cánh xám dài vài thước, hai chi trước như khảm đao.
    Đôi cánh dài mọc từ ngực, khép dọc hai bên bụng (sau thân), mắt lục."""
    s = G.to(G.doc('22'), {'#466F2A': '#3A3C44', '#7FAA45': '#5E606A', '#DAE6A6': '#A8AAB4', '#F0A92B': '#56E070'})
    c = G.p('M6,-172 C54,-160 80,-98 70,-24 C60,-10 44,-24 34,-56 C22,-96 12,-138 6,-172Z', '#9A9CA6', 3.4) + G.n_('M10,-160 C32,-120 46,-80 52,-30 M22,-150 C44,-130 60,-96 64,-60', 2.4, '#6E7078')
    c = f'<g opacity=".95">{c}{G.lat(c)}</g>'
    # hai chi trước là hai lưỡi khảm đao lớn, sáng màu thép
    d = 'M-12,0 C-12,-17 12,-17 12,0 C14,30 0,60 -14,80 L-14,64 L-23,60 L-14,48 L-22,43 L-13,32 L-20,26 L-12,16Z'
    el = re.search(re.escape(f'<path d="{d}"') + r'[^>]*/>', s).group(0)
    s = s.replace(el, G.p('M-9,2 C-9,-14 10,-14 11,2 L13,16 C26,42 24,84 2,122 C-2,98 -10,72 -20,58 C-14,44 -10,26 -9,2Z', '#B4B9C6', 3.6) + G.n_('M3,14 C14,42 14,74 4,102', 2.8, '#6E7078'))
    i = s.index('/>') + 2
    return T(s[:i] + c + s[i:])


def kien(mau, cf, cd):
    s = G.to(G.doc('19'), mau)
    # user 2026-12-25: cánh to hơn một chút, nằm lớp sau cùng (sau râu, đầu, chân)
    c = hai_canh(8, -136, 1.15, -44, cf, cd, .88) + hai_canh(8, -128, .9, -14, cf, cd, .88)
    i = s.index('/>') + 2
    return T(s[:i] + c + s[i:])


def thiet_hoa():
    """449: kiến có cánh bay thành đàn, sống nơi nóng có quặng đồng sắt, chưa tiến hóa thành hắc kim. Màu đồng đỏ sắt, hai đôi cánh từ ngực; bỏ lửa rời."""
    return kien({'#C65D33': '#B4532E', '#7D321B': '#5A2410', '#F3CB97': '#E0905A'}, '#F6DDB4', '#C7752E')


def loang(cx, cy, rx, ry, hat_, f, n=9):
    """Một vệt loang mép mềm, méo tự nhiên (hat_ = hạt ngẫu nhiên cố định, vẽ lại vẫn y nguyên)."""
    r = random.Random(hat_)
    q = [(cx + rx * k * math.cos(2 * math.pi * i / n), cy + ry * k * math.sin(2 * math.pi * i / n)) for i, k in ((i, r.uniform(.62, 1.15)) for i in range(n))]
    giua = [((q[i][0] + q[(i + 1) % n][0]) / 2, (q[i][1] + q[(i + 1) % n][1]) / 2) for i in range(n)]
    d = f'M{giua[-1][0]:.1f},{giua[-1][1]:.1f} ' + ' '.join(f'Q{q[i][0]:.1f},{q[i][1]:.1f} {giua[i][0]:.1f},{giua[i][1]:.1f}' for i in range(n))
    return G.p(d + 'Z', f, 0)


def canh_mo(BAC, XAM, VANG, NGA, chan_sau=''):
    """Dáng mở cánh của Phệ Kim Trùng (ảnh mẫu user 2026-12-25, từ thu-mau2.png): hai cánh cứng to dựng chếch, cánh mỏng nhỏ xoè sau, lộ lưng có đốt."""
    # cánh mỏng: hai lá mỗi bên, gốc khuất sau cánh cứng
    def la(x, y, L, w, goc):
        g = G.p(f'M0,0 C{L * .3:.0f},{-w} {L * .7:.0f},{-w} {L},0 C{L * .7:.0f},{w} {L * .3:.0f},{w} 0,0Z', '#F8D5DE', 3.2)
        gan = f'M{L * .3:.0f},0 L{L * .9:.0f},0 ' + ' '.join(f'M{L * t:.0f},0 L{L * (t + .12):.0f},{q * w * .5:.0f}' for t in (.5, .68) for q in (-1, 1))
        return G.dat(x, y, 1, g + G.n_(gan, 2.2, '#E29DB2'), goc)
    mong = f'<g opacity=".92">{la(52, -96, 172, 27, -45)}{la(58, -84, 130, 22, -17)}</g>'
    lung = G.p('M-26,-90 L-24,-160 C-22,-186 22,-186 24,-160 L26,-90Z', '#4A4E57', 3.6) + G.n_('M-23,-156 Q0,-150 23,-156 M-24,-136 Q0,-130 24,-136', 3, '#7B818C')
    nguc = G.e(0, -44, 58, 32, '#A9782E', 3.6)
    # cánh cứng bên phải: hai mặt cùng màu, không phủ tối (user 2026-12-25), sống múi viền ngà ở giữa, chót nhọn
    d = 'M45,-246 C50,-258 62,-256 69,-242 C92,-226 114,-202 127,-172 C130,-128 112,-82 74,-44 C48,-52 28,-74 24,-96 C22,-146 30,-200 45,-246Z'
    nd = f'<path d="{d}" fill="{VANG}"/>'
    for k, (x, y, c) in enumerate(((50, -196, .75), (58, -146, .95), (50, -96, .9), (100, -190, .8), (108, -138, .85), (92, -86, .75))):
        h = 1 if k % 2 else -1
        nd += loang(x, y, 24 * c, 25 * c, 60 + k, BAC, 11) + loang(x + h * 11 * c, y + 11 * c, 16 * c, 16 * c, 80 + k, XAM, 10)
        nd += loang(x + h * 4 * c, y - 3 * c, 9 * c, 7 * c, 100 + k, VANG, 8) + loang(x - h * 14 * c, y - 15 * c, 7 * c, 7 * c, 120 + k, XAM, 7)
    nd += f'<path d="{d}" fill="none" stroke="{NGA}" stroke-width="10" stroke-linejoin="round"/>'
    nd += G.p('M45,-246 C81,-190 96,-116 74,-44 C108,-116 92,-190 45,-246Z', NGA, 2.6)
    day = G.p('M45,-246 C28,-200 18,-146 17,-92 L30,-84 C22,-146 30,-200 45,-246Z', '#33363D', 3.4)      # bề dày mép trong
    cung = day + G.cat('tamsac-canh', d, nd)
    cung = G.dat(18, -62, 1, G.dat(-35, 62, 1, cung), 9)      # user 2026-12-25: hai cánh cứng sát nhau ở gốc, ngả ra thêm 9 độ, góc dưới khuất sau đầu
    return G.lat(mong) + mong + chan_sau + lung + nguc + G.lat(cung) + cung


def tam_sac(mo=True):
    """511-558, 671-718: Tam Sắc Phệ Kim Trùng, giáp trùng ba màu, dữ tợn, mắt lộ hung quang, đàn ánh vàng.
    User 2026-12-25: loang ba màu xám, bạc, vàng; bỏ mảng vai; chia múi cau từ trước ra sau. Theo ảnh mẫu user gửi: múi nổi, sống múi viền sáng,
    chót sau nhọn; mặt vàng trơn; vàng là màu chủ đạo, ba màu loang đan vào nhau; mắt đỏ đặc; ngàm dài như lưỡi dao; chân vàng vuốt đen; không râu."""
    BAC, XAM, VANG, NGA, DEN = '#D5D9E0', '#878D98', '#DDA93F', '#F6E9C6', '#23262B'
    s = G.to(G.doc('18'), {'#B9822A': '#C8923A', '#F3D06A': '#F2C75C'})
    s = G.bo(s, 'M-88,-104 C-86', 'M0,-216 L0', 'M-84,-66 C-84', 'M20,-112 C30', 'cx="75" cy="-154"', 'M44,-44 C70', 'cx="30" cy="-71"')
    s = re.sub(r'<ellipse [^>]*rx="3\.4" ry="3\.4"[^>]*/>', '', s)
    # mai: năm sống múi cong theo khối từ sau đầu ra sau, múi giữa hai sống phồng, mỗi sống nhô một chót nhọn ngắn
    diem = lambda g, k: (112 * k * math.sin(math.radians(g)), -72 - 144 * k * math.cos(math.radians(g)))
    goc = (-80, -39, 0, 39, 80)
    q = lambda g, k: '{:.1f},{:.1f}'.format(*diem(g, k))
    dinh = [diem(g, 1.12) for g in goc]
    d = f'M-78,-22 Q-108,-30 {q(-86, .98)} L{q(-80, 1.12)} L{q(-74, .99)}'
    for g0, g1 in zip(goc, goc[1:]):
        d += f' Q{q((g0 + g1) / 2, 1.07)} {q(g1 - 6, .99)} L{q(g1, 1.12)} L{q(g1 + 6, .99)}'
    d += ' Q108,-30 78,-22 C40,-12 -40,-12 -78,-22Z'
    nd = f'<path d="{d}" fill="{VANG}"/>'
    # vàng làm nền chủ đạo; mỗi cụm: vệt bạc, vệt xám gối lên mép bạc, đốm vàng ăn ngược vào trong, nên ba màu đan nhau
    for k, (x, y, c) in enumerate(((-30, -170, 1), (34, -182, .95), (78, -140, 1), (-78, -132, 1), (24, -128, .8), (-94, -76, .95), (96, -82, .95), (-84, -34, .85), (88, -30, .8), (-34, -126, .7))):
        h = 1 if k % 2 else -1
        nd += loang(x, y, 27 * c, 23 * c, 60 + k, BAC, 11) + loang(x + h * 15 * c, y + 10 * c, 19 * c, 15 * c, 80 + k, XAM, 10)
        nd += loang(x + h * 5 * c, y - 3 * c, 10 * c, 7 * c, 100 + k, VANG, 8) + loang(x - h * 17 * c, y - 14 * c, 8 * c, 7 * c, 120 + k, XAM, 7)
    nd += f'<path d="{d}" fill="none" stroke="{NGA}" stroke-width="10" stroke-linejoin="round"/>'
    for g, (x, y) in zip(goc, dinh):
        x0, y0 = diem(g, .25)
        cx, cy = diem(g * 1.42, .74)
        nx, ny = math.cos(math.radians(g)), math.sin(math.radians(g))
        h = 1 if g >= 0 else -1                                   # mảng tối nằm phía ngoài sống, tạo khối
        nd += f'<path d="M{x0:.1f},{y0:.1f} Q{cx:.1f},{cy:.1f} {x:.1f},{y:.1f} Q{cx + h * nx * 40:.1f},{cy + h * ny * 40:.1f} {x0 + h * nx * 14:.1f},{y0 + h * ny * 14:.1f}Z" fill="#2A2E33" opacity=".2"/>'
        nd += G.p(f'M{x0 - nx * 3:.1f},{y0 - ny * 3:.1f} Q{cx - nx * 7:.1f},{cy - ny * 7:.1f} {x:.1f},{y:.1f} Q{cx + nx * 7:.1f},{cy + ny * 7:.1f} {x0 + nx * 3:.1f},{y0 + ny * 3:.1f}Z', NGA, 2.6)
    cu = re.search(r'<path d="M-104,-46 C-122[^>]*/>', s)[0]
    vuot = ''.join(G.p(v, DEN, 2.4) for v in ('M127,-27 L141,-27 L141,-4Z', 'M109,-9 L123,-9 L123,11Z', 'M75,-3 L89,-3 L86,14Z'))
    than = '' if mo else G.cat('tamsac', d, nd)
    if mo:      # user 2026-12-25: chọn dáng mở cánh; thân dưới gọn, chân đưa ra trước (đè trên thân và cánh cứng, gốc khuất sau đầu)
        i = s.index('/>') + 2
        ds = re.findall(r'<path [^>]*/>', s[i:s.index('<g transform="scale(-1,1)"', i)])      # 3 chân, mỗi chân 2 nét
        vt = re.findall(r'<path [^>]*/>', vuot)
        hai = lambda x: G.lat(x) + x
        chan = [hai(G.dat(-22, 0, 1, ds[2 * k] + ds[2 * k + 1] + vt[k])) for k in range(3)]
        # đôi chân ngoài cùng nằm sau cánh cứng và thân, hai đôi trong nằm trước
        s = s[:i] + canh_mo(BAC, XAM, VANG, NGA, chan[0]) + chan[1] + chan[2] + s[s.index(cu) + len(cu):]
    else:
        s = s.replace(cu, G.lat(vuot) + vuot + than, 1)
    s = re.sub(r'<ellipse cx="30" cy="-72" rx="11" ry="13"', '<ellipse cx="30" cy="-72" rx="13.5" ry="14.5"', s)
    if mo:      # user 2026-12-25: hai răng ngàm chĩa về phía trước, mũi quặp vào giữa, không choãi ra ngoài
        ngam = G.p('M22,-34 C44,-42 54,-10 15,14 C23,-2 23,-12 13,-20Z', '#C8923A', 3.6) + G.n_('M32,-30 C41,-22 38,-8 27,3', 2.6, NGA)
        return T(s + G.lat(ngam) + ngam)
    ngam = G.p('M30,-42 C50,-42 62,-20 46,14 C42,-4 32,-14 22,-24Z', '#C8923A', 3.6) + G.n_('M36,-33 C46,-28 50,-14 46,0', 2.6, NGA)
    return T(s + G.lat(ngam) + ngam)


def hac_nghi():
    """1329:125-127: phi nghĩ dài khoảng một thước, răng nanh lộ ra ngoài, lưng có một đôi cánh lục sắc thật lớn như phi điểu; máu đen cực độc. Thân xám đen để rõ nét, mắt độc."""
    s = G.to(G.doc('19'), {'#C65D33': '#454350', '#7D321B': '#24232B', '#F3CB97': '#6B6878', '#F0A92B': '#8CFF3A'})
    i = s.index('/>') + 2
    # cổ thú (1328 "hai loại cổ thú khác, một là hắc huyết nghĩ"): hoa văn cổ trên cánh và hai bên hông; giữ hai đường ngấn bụng của khung
    # user 2026-12-25: cánh dùng xoáy ba nhánh nhỏ, giữa bụng chỉ có đường ngấn, bỏ răng nanh trắng (hai càng ngàm bọc vàng thay răng nanh truyện tả), hai bên bụng có chữ S cuộn hai đầu (một to một nhỏ, như dấu ngã) áp sát viền thân, vàng xỉn hơn
    xin = {'f': '#A5864C', 'sang': '#C6AC76'}
    s = s[:i] + hai_canh(8, -132, 1.22, -26, '#A6E8B4', '#3FA860', .95) + HV.doi(HV.ba_nhanh(88, -199, .46, 20, **xin)) + s[i:]
    s = G.sau(s, 'M0,-108 C18', HV.doi(G.dat(38, -68, .52, HV.moc_s(**xin), -14)))
    # hai càng ngàm to dưới đầu: bọc mũi nhọn vàng xỉn, mép bọc là đường cong nghiêng từ mé ngoài xuống mé trong (user 2026-12-25)
    cang = re.search(r'<path d="(M8,26 C34,20[^"]*)"[^>]*/>', s)
    boc = G.cat('nghi-cang', cang[1], G.p('M25,18 C29,34 24,46 11,51 L-6,80 L44,80 L44,18Z', xin['f'], 2.6), 2.8)
    assert s.count(cang[0]) == 2
    s = s.replace(cang[0], cang[0] + boc)
    return T(s)


def ma_phong():
    """1554:61 "vượt qua đám ma phong"; 1587:47 ma phong màu đen xoay tròn, bành trướng thành cơn lốc cuồng bạo; 1582:61 đen kịt, gào thét.
    User 2026-12-25: là cơn gió lốc xám đen kèm không khí u ám, KHÔNG phải linh thú (không mặt, không thân)."""
    H = 232      # user 2026-12-25: lùn hơn
    ha = f'<g transform="translate(0,{318 - H})">'
    tam = lambda t: 15 * math.sin(t * 4.4 + .5) - 6                    # trục lốc uốn nhẹ
    rong = lambda t: 13 + 26 * t + 92 * t ** 2.3                       # nửa bề rộng, loe dần lên trên
    y_ = lambda t: -8 - H * t
    nh = lambda i, d, o, nd: f'<filter id="{i}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{d}"/></filter><g opacity="{o}" filter="url(#{i})">{nd}</g>'
    # không khí u ám: mây tối nhoè phía trên, khí xám quanh thân, bụi dưới chân
    may = ''.join(G.e(x, y, rx, ry, m, 0) for x, y, rx, ry, m in ((-120, -318, 66, 30, '#4A4E58'), (118, -322, 70, 32, '#4A4E58'), (0, -342, 120, 32, '#383B44'), (-60, -290, 80, 34, '#5A5F6A'), (72, -286, 80, 34, '#5A5F6A')))
    khi = ''.join(G.e(x, y, rx, ry, '#6A6F7B', 0) for x, y, rx, ry in ((-6, -180, 140, 74), (4, -110, 96, 66), (0, -36, 118, 34)))
    # bầu trời u ám trải rộng phía sau, đậm ở trên, nhạt dần xuống dưới
    troi = ''.join(G.e(x, y, rx, ry, m, 0) for x, y, rx, ry, m in ((-82, -262, 92, 62, '#4E535E'), (82, -266, 92, 64, '#4E535E'), (0, -300, 128, 56, '#3E424C'), (-96, -196, 78, 52, '#747986'), (98, -194, 76, 52, '#747986')))
    vet = ''.join(G.e(x, y, rx, ry, '#2E3139', 0) for x, y, rx, ry in ((-112, -300, 62, 13), (108, -308, 64, 13), (-20, -334, 84, 12), (-128, -252, 46, 9), (132, -250, 44, 9)))
    nen = nh('mp-troi', 17, .62, troi) + nh('mp-vet', 9, .55, vet) + nh('mp-khi', 20, .5, khi) + ha + nh('mp-may', 13, .85, may) + '</g>'
    ts = [i / 40 for i in range(41)]
    vien = [(tam(t) + q * (rong(t) + 3.2 * math.sin(t * 46 + q)), y_(t)) for q, dd in ((-1, ts), (1, ts[::-1])) for t in dd]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in vien) + 'Z'

    def dai(t, day, mau, lech=0, dau=-1.0, cuoi=1.0, doc=.06):
        """Một luồng gió vắt ngang mặt trước lốc: thon hai đầu, võng xuống, hơi dốc theo chiều xoáy; |dau|, |cuoi| > 1 thì vuốt ra ngoài thân."""
        tr, du = [], []
        for i in range(25):
            u = dau + (cuoi - dau) * i / 24
            r = rong(t)
            x = tam(t) + r * u
            y = y_(t) + r * .3 * math.sqrt(max(0, 1 - min(1, abs(u)) ** 2)) - r * doc * u * 2 + lech
            w = day * math.sin(math.pi * i / 24) ** .7 / 2
            tr.append((x, y - w)); du.append((x, y + w))
        return G.p('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in tr + du[::-1]) + 'Z', mau, 0)
    trong = ''.join(dai(t, w, m, 0, a, z) for t, w, m, a, z in (
        (.05, 8, '#6D727E', -.9, 1), (.13, 9, '#25272D', -1, .8), (.2, 9, '#7C818D', -.8, 1), (.29, 12, '#24262C', -1, .9), (.37, 9, '#8A8F9B', -1, .7), (.45, 14, '#26282F', -.8, 1),
        (.54, 11, '#777C88', -.9, 1), (.62, 16, '#23252B', -1, .75), (.7, 11, '#8E93A0', -.75, 1), (.78, 18, '#26282F', -1, .9), (.86, 11, '#70757F', -.95, .6)))
    than = f'<path d="{d}" fill="#474B55"/>' + G.cat('ma-phong', d, trong)
    # đỉnh lốc tan vào mây đen (đã thử miệng lốc nằm trước mây, user bảo quay lại bản này)
    dinh = ha + nh('mp-dinh1', 9, .95, ''.join(G.e(x, y, rx, ry, m, 0) for x, y, rx, ry, m in ((-104, -318, 62, 26, '#3E424C'), (98, -322, 68, 27, '#3E424C'), (-30, -326, 90, 30, '#2E3139'), (44, -312, 80, 25, '#363A43'), (0, -350, 90, 24, '#4A4E58'), (-146, -326, 40, 27, '#3E424C'), (114, -324, 44, 28, '#363A43')))) + '</g>'
    dinh += nh('mp-dinh2', 5, .6, ''.join(dai(t, w, m, dy, a_, z_, .04) for t, w, m, dy, a_, z_ in ((.97, 13, '#7C818D', -6, -1.15, .5), (1, 12, '#6D727E', -22, -.5, 1.2), (.95, 12, '#1F2126', 4, -.6, 1.1))))

    def vong(t, no, day, mau, g0, g1):
        """Vòng gió cuốn quanh thân (nửa trước), rộng hơn thân, thon hai đầu."""
        R = rong(t) * no + 14
        tr, du = [], []
        for i in range(33):
            g = math.radians(g0 + (g1 - g0) * i / 32)
            w = day * math.sin(math.pi * i / 32) ** .8 / 2
            x, y = tam(t) + R * math.cos(g), y_(t) + R * .26 * math.sin(g) - R * .1 * math.cos(g)
            tr.append((x + w * .3 * math.cos(g), y - w)); du.append((x + w * .3 * math.cos(g), y + w))
        return G.p('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in tr + du[::-1]) + 'Z', mau, 0)
    ngoai = ''.join(vong(*v) for v in ((.1, 1.9, 7, '#5B606B', -25, 175), (.27, 1.5, 7, '#3B3E47', 5, 205), (.45, 1.35, 8, '#6D727E', -28, 165), (.62, 1.25, 8, '#3B3E47', 10, 208), (.8, 1.12, 9, '#6D727E', -25, 160)))
    bui = nh('mp-bui', 5, .8, ''.join(G.e(x, y, rx, ry, '#565A64', 0) for x, y, rx, ry in ((-52, -8, 38, 13), (50, -7, 42, 13), (0, -4, 56, 13), (-20, -18, 26, 11), (26, -18, 26, 11))))
    return T(nen + G.e(0, 0, 100, 12, '#C9C3B4', 0) + than + ngoai + dinh + bui)


def ong_do():
    """DB 2095: ong đỏ to bằng ngón tay, tanh nồng, bay thành mây, bắn tia máu. Một con lớn phía trước, ba con nhỏ phía sau, khói đỏ mờ; kim đuôi đỏ máu; bỏ vạch tia rời."""
    s = G.to(G.doc('20'), {'#EDB52F': '#D8352E', '#3D3430': '#5A1010', '#EAF4F8': '#F4D8D8'})
    s = s.replace('d="M-8,-26 L0,-2 L8,-26Z" fill="#5A1010"', 'd="M-8,-26 L0,-2 L8,-26Z" fill="#B0101A"')
    # user 2026-12-25: ba con nhỏ phía sau, xa và bé hẳn so với con chính, khói đỏ mờ bao quanh cả đàn
    dan = ''.join(G.dat(x, y, k, s, g) for x, y, k, g in ((-138, -262, .22, -12), (92, -312, .18, 8), (160, -226, .145, 12)))
    cum = ((-128, -276, 62), (128, -284, 62), (0, -310, 74), (-70, -304, 60), (70, -308, 60), (-138, -190, 58), (138, -190, 58), (-138, -108, 56), (138, -106, 56), (-84, -60, 52), (84, -60, 52), (0, -40, 48), (0, -190, 120), (0, -110, 100))
    nh = lambda i, d, o, k, m: f'<filter id="{i}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="{d}"/></filter><g opacity="{o}" filter="url(#{i})">{"".join(G.e(x, y, r * k, r * k, m, 0) for x, y, r in cum)}</g>'
    return T(nh('od-khoi1', 20, .36, 1, '#D8404A') + nh('od-khoi2', 20, .26, .72, '#A81824') + dan + G.dat(0, -36, .75, aura_khoi(s, (), (), '#C8202C', .8) + s))      # con chính còn 3/4


def linh_hoa():
    """1377:51: đóa hoa vô cùng lớn, tinh tế dị thường, cánh màu xám bạc giống cát sa mạc, tâm hoa màu máu tươi đỏ đậm (truyện còn tả hai chân to dài ở dưới).
    User 2026-12-25: theo ảnh mẫu user gửi, chỉ vẽ một đóa hoa tâm đỏ máu (không chân, không vượn): hoa nở rộng nhìn chếch, cánh to mép lượn nhiều lớp, cánh trước cuộn lên, nhụy toả."""
    TRONG, TRONG2, NGOAI, GAN, SANG = '#C9CBD3', '#B7BAC6', '#8D90A0', '#A06474', '#ECEDF2'
    dem = [0]

    def canh_hoa(d, f, dich, goc=(0, -132), do=.34):
        """Cánh hoa: gân toả từ gốc tới các điểm dich, sắc đỏ loang từ tâm, tất cả cắt theo đường bao."""
        dem[0] += 1
        gan = ''.join(G.n_(f'M{goc[0]},{goc[1]} Q{(goc[0] + x) / 2 + (y - goc[1]) * .12:.0f},{(goc[1] + y) / 2 - (x - goc[0]) * .12:.0f} {x},{y}', 2, GAN) for x, y in dich)
        lo = f'<ellipse cx="0" cy="-138" rx="124" ry="84" fill="url(#lh-loang)" opacity="{do * 2:.2f}"/>' if do else ''
        return f'<path d="{d}" fill="{f}"/>' + G.cat(f'lh{dem[0]}', d, lo + f'<g opacity=".7">{gan}</g>' + f'<path d="{d}" fill="none" stroke="{SANG}" stroke-width="9" stroke-linejoin="round"/>')
    la = ''.join(G.p(d, '#4F6B52', 3.4) + G.n_(g, 2.4, '#7E9A7C') for d, g in (
        ('M-60,-50 C-110,-58 -160,-40 -192,-12 C-150,2 -96,0 -50,-20Z', 'M-60,-36 C-100,-38 -140,-28 -176,-14'),
        ('M60,-46 C104,-44 146,-30 176,-4 C136,6 88,4 44,-14Z', 'M58,-30 C92,-28 126,-20 160,-7')))
    sau = canh_hoa('M-46,-140 C-68,-194 -58,-236 -32,-250 C-20,-262 -8,-252 4,-260 C20,-266 32,-250 44,-242 C62,-222 60,-184 44,-140Z', TRONG2, ((-34, -236), (-8, -246), (18, -248), (40, -228)))
    ben = lambda k: G.lat(k)
    dung = 'M10,-136 C22,-198 60,-238 102,-254 C120,-262 128,-280 148,-278 C140,-262 147,-246 140,-226 C131,-184 104,-148 58,-120Z'
    ngang = 'M36,-126 C82,-178 124,-208 158,-204 C180,-206 192,-194 209,-192 C194,-180 189,-158 170,-136 C144,-102 96,-82 46,-90Z'
    duoi = 'M16,-100 C70,-114 132,-112 170,-88 C190,-78 192,-58 205,-46 C186,-46 176,-28 154,-31 C132,-20 114,-32 92,-34 C58,-40 26,-62 16,-100Z'
    than = sau + ben(canh_hoa(dung, TRONG, ((70, -226), (104, -240), (132, -236), (120, -190)))) + G.dat(6, 4, .96, canh_hoa(dung, TRONG, ((70, -226), (104, -240), (132, -236), (120, -190))), 5)
    than += ben(G.dat(4, 6, .97, canh_hoa(ngang, TRONG2, ((120, -194), (164, -190), (172, -156), (130, -112))), -3)) + canh_hoa(ngang, TRONG2, ((120, -194), (164, -190), (172, -156), (130, -112)))
    than += ben(canh_hoa(duoi, TRONG, ((110, -104), (164, -80), (176, -48), (112, -44)), (0, -108))) + G.dat(0, 3, .98, canh_hoa(duoi, TRONG, ((110, -104), (164, -80), (176, -48), (112, -44)), (0, -108)), 4)
    than += canh_hoa('M-42,-92 C-70,-64 -86,-40 -80,-18 C-62,-14 -50,0 -30,-5 C-10,3 6,-8 26,-5 C46,-12 56,-34 44,-62 L26,-96Z', TRONG, ((-62, -28), (-28, -14), (6, -14), (34, -30)), (-6, -100), .26)
    # tâm hoa đỏ máu, nhụy toả
    long_ = G.e(0, -146, 66, 40, '#6E0B14', 3.4) + G.e(0, -150, 48, 28, '#A81622', 0) + G.e(0, -154, 28, 16, '#D42C38', 0) + G.e(0, -157, 13, 7, '#F26A6E', 0)
    nhuy = []
    for i in range(26):
        g = math.radians(i * 360 / 26 + (5 if i % 2 else 0))
        r = 1.0 if i % 2 else .74
        x0, y0 = 30 * r * math.cos(g), -148 + 16 * r * math.sin(g)
        x1, y1 = 66 * r * math.cos(g), -166 + 32 * r * math.sin(g) - (12 if i % 2 else 22)
        d = f'M{x0:.1f},{y0:.1f} Q{x1 * .9:.1f},{(y0 + y1) / 2 + 6:.1f} {x1:.1f},{y1:.1f}'
        nhuy.append((y0, G.n_(d, 4.6, '#4A070E') + G.n_(d, 2.4, '#E2525C') + G.e(round(x1, 1), round(y1, 1), 4.6, 5.2, '#F48A8C', 2)))
    tam = long_ + ''.join(n for _, n in sorted(nhuy))
    # hai cánh trước cuộn lên, thấy mặt ngoài sẫm hơn; mép cuộn sáng
    truoc = canh_hoa('M12,-78 C-6,-60 -42,-54 -72,-76 C-100,-98 -108,-128 -122,-148 C-131,-160 -140,-158 -150,-152 C-148,-170 -130,-184 -112,-178 C-96,-172 -86,-154 -70,-142 C-44,-124 -8,-112 12,-78Z', NGOAI, ((-128, -168), (-100, -132), (-70, -108), (-40, -92)), (0, -64), .0)
    truoc += canh_hoa('M-6,-74 C10,-100 34,-116 62,-118 C90,-122 104,-140 130,-146 C124,-130 130,-116 119,-100 C101,-66 66,-48 34,-52 C14,-56 0,-64 -6,-74Z', NGOAI, ((116, -132), (100, -96), (70, -76), (58, -108)), (0, -64), .0)
    loang_ = '<radialGradient id="lh-loang"><stop offset=".3" stop-color="#B0202E"/><stop offset="1" stop-color="#B0202E" stop-opacity="0"/></radialGradient>'
    day = G.p('M-60,-140 L60,-140 L30,-84 L0,-68 L-30,-84Z', '#6E0B14', 0)      # lòng hoa, che khe hở dưới nhuỵ
    return bong(138) + G.dat(0, 0, .88, loang_ + la + than + day + G.dat(0, 14, 1, tam) + truoc)      # user 2026-12-25: tâm đỏ lùi xuống, lọt sâu sau hai cánh trước


def phi_hong():
    """1664: quái ngư dài nửa thước, toàn thân bích lục, lưng có hai cánh, đầu giống độc xà, bụng có đôi móng vuốt trong suốt.
    Khung cá đổi màu bích lục; bỏ vây lưng, thay bằng đôi cánh mọc từ lưng; đầu độc xà lấy từ khung rắn (mắt khe dọc; user bỏ lưỡi), má bạnh hình tam giác; user bỏ đôi móng, thay bằng hai vây nhọn dưới bụng."""
    # user 2026-12-25: lưng không gù, bụng và ngực một đường cong mượt, vây mọc liền từ thân -> vẽ lại thân
    THAN, DAM, BUNG = '#3FB070', '#1F7048', '#D8F2DE'
    # đuôi vẽ đối xứng quanh trục thân đuôi (đuôi khung cá bị lệch trục)
    duoi = G.dat(121, -244, 1.02, G.p('M-14,-12 C8,-16 30,-40 68,-56 C58,-32 50,-14 45,0 C50,14 58,32 68,56 C30,40 8,16 -14,12Z', DAM, 4.6) + G.n_('M8,-6 C24,-14 36,-26 48,-36 M8,6 C24,14 36,26 48,36', 3.2, THAN), -60)
    # user 2026-12-25: đầu rắn nâng cao hơn, cổ dài ra một chút
    # user 2026-12-25: mặt nhìn thẳng thì thân phải chéo, nhìn từ phía trước nên ngắn lại: ngực rộng ở trước, thân thon nhanh về đuôi ở xa
    d = 'M-20,-226 C14,-212 58,-210 88,-232 C96,-238 102,-244 108,-250 C116,-256 132,-248 129,-238 C122,-188 100,-130 56,-92 C24,-64 -20,-50 -56,-56 C-94,-62 -116,-88 -108,-116 C-102,-136 -98,-150 -98,-176 C-96,-214 -60,-236 -20,-226Z'
    bung = G.p('M-88,-170 C-88,-140 -100,-116 -96,-92 C-94,-74 -84,-60 -70,-40 L70,-40 L140,-236 L124,-232 C104,-180 72,-134 30,-114 C0,-102 -24,-126 -28,-160Z', BUNG, 0)
    # user 2026-12-25: bỏ móng vuốt; hai vây lùi xuống bụng, dáng lưỡi dao nhọn; gốc nằm trong thân cho liền
    vay_xa = G.p('M-106,-112 L-66,-70 C-90,-50 -122,-34 -156,-28 C-148,-60 -132,-90 -106,-112Z', DAM, 4) + G.n_('M-104,-82 C-114,-66 -126,-52 -138,-43', 2.8, THAN)
    vay_gan = G.p('M-8,-104 C-4,-124 34,-132 46,-114 C52,-76 70,-42 100,-12 C50,-16 2,-48 -8,-104Z', DAM, 4) + G.n_('M18,-84 C28,-60 46,-40 68,-27', 3, THAN)   # gốc bo tròn, nằm trước bụng
    vay_duoi = G.p('M74,-118 C80,-98 92,-84 114,-76 C104,-94 100,-116 98,-150Z', DAM, 4)
    vay = ''.join(G.n_(f'M{x},{y - 10} Q{x + 12},{y} {x},{y + 10}', 3.2, DAM) for x, y in ((46, -166), (40, -142), (66, -158)))
    s = duoi + f'<path d="{d}" fill="{THAN}"/>' + G.cat('phi-hong', d, bung, 4) + vay
    ran_ = ran('#3FB070', '#D8F2DE', '#1F7048', '#F2E04A')          # đầu độc xà lấy từ khung rắn, thêm má bạnh hình tam giác
    dau = ran_[ran_.rindex('<g transform="translate(0,-252)'):]
    dau = dau.replace(G.duong(dau, 'M'), 'M0,-72 C40,-72 62,-58 78,-26 C92,0 100,14 96,26 C88,44 48,72 0,72 C-48,72 -88,44 -96,26 C-100,14 -92,0 -78,-26 C-62,-58 -40,-72 0,-72Z', 1).replace('translate(0,-252)', 'translate(-62,-200) scale(.94)', 1)
    dau, n = re.subn(r'<path d="M0 56V82[^>]*/>', '', dau)      # user 2026-12-25: bỏ lưỡi
    assert n == 1
    # user 2026-12-25: cánh gắn cao lên lưng; một cánh trước thân, một cánh sau thân
    canh_sau = canh_xoay(-64, -178, 1.25, -53, '#A9DDC0', '#489E70', True, 1)   # cánh trái xòe sang trái, ngược với cánh phải
    canh_truoc = canh_xoay(12, -178, 1.25, -53, '#C8F0D8', '#5AB884', False, 1) + G.p('M12,-172 C20,-194 46,-206 68,-194 C64,-174 34,-160 12,-172Z', THAN, 0) + G.n_('M12,-172 C20,-194 46,-206 68,-194', 4)   # gờ vai ôm gốc cánh
    return bong(110) + G.dat(2, 0, .9, canh_sau + vay_duoi + vay_xa + s + canh_truoc + vay_gan + dau)      # con dài nửa thước, thu nhỏ cho khỏi sát mép


# ---------- lô 5: khôi lỗi, quỷ thi, dáng người (vẽ lại 2026-12-25; khung người dùng khung mặt k6-nhan-vat, tạm chờ user chốt G-132) ----------
MAT_NGUOI = 'M-92,-10 C-92,58 -52,92 0,92 C52,92 92,58 92,-10 C92,-70 50,-100 0,-100 C-50,-100 -92,-70 -92,-10Z'
DAU_K = .66        # khung mặt bán kính 100 thu về cỡ đầu linh thú; nét chia lại cho đúng 3.6
VD = 3.6 / DAU_K


def doi_(s):
    return s + G.lat(s)


def dau_nguoi(da, trong, tai=True, sau='', y=-222):
    """Đầu người theo khung mặt bộ nhân vật: cằm tròn, tai; trong = nét mặt, tóc (toạ độ bán kính 100); sau = lớp sau đầu."""
    t_ = doi_(G.e(93, 16, 13, 17, da, VD)) if tai else ''
    return G.dat(0, y, DAU_K, sau + t_ + G.p(MAT_NGUOI, da, VD) + trong)


def mat_ng(tr, du=True, lom='#FFFFFF'):
    """Mắt người có mí, tròng màu tr; du = mày xếch dữ."""
    s = G.e(36, 20, 14, 13, lom, 4) + G.e(36, 20, 8, 10, tr, 0) + G.e(36, 20, 3.4, 6.5, VIEN, 0) + G.e(39, 15, 2.8, 3.4, '#fff', 0) + G.n_('M18,14 Q34,2 56,12', 6)
    return doi_(s + (G.p('M14,2 L60,-18 L56,-6 L18,11Z', VIEN, 0) if du else G.n_('M20,-9 L52,-9', 5)))


def rang(y, w, h, f='#FFFFFF', lung='#4A1F22', n=6):
    """Miệng rộng răng nhọn lởm chởm."""
    b = 2 * w / n
    tren = ' '.join(f'L{-w + b * (i + .5):.1f},{y + h * .5:.1f} L{-w + b * (i + 1):.1f},{y}' for i in range(n))
    duoi = ' '.join(f'L{w - b * (i + .5):.1f},{y + h * .42:.1f} L{w - b * (i + 1):.1f},{y + h * .86:.1f}' for i in range(1, n - 1))
    d = f'M{-w},{y} Q0,{y - 6} {w},{y} Q{w * .8:.0f},{y + h} 0,{y + h} Q{-w * .8:.0f},{y + h} {-w},{y}Z'
    return G.p(d, lung, VD) + G.p(f'M{-w + 2},{y} {tren}Z', f, 2) + G.p(f'M{w - b},{y + h * .86:.1f} {duoi}Z', f, 2)


def nguoi(da, tay, quan, giay, dau, giap=None, dam=None, cam='', sau='', vuot=None, to_tay=1, ao=None, them='', nam=None, cam_truoc=False):
    """Dáng người đứng: chân, thân, giáp ngực + giáp vai + váy giáp, tay buông; cam = vật cầm (vẽ dưới bàn tay phải, tâm (84,-66))."""
    s = bong(92) + sau
    s += doi_(G.p('M7,-74 L9,-12 L43,-12 L48,-74Z', quan, 3.6) + G.p('M6,-16 L46,-16 C58,-12 62,-4 58,2 L8,2Z', giay, 3.6))
    w = 20 * to_tay
    canh_tay = ong(f'M{50 if giap else 40},-146 C{74 + 6 * to_tay:.0f},-136 86,-108 84,-78', w, tay)
    if not giap:
        s += doi_(canh_tay)          # không giáp vai: tay nằm sau thân cho liền vai
        canh_tay = ''
    s += G.p('M-44,-164 C-58,-134 -54,-94 -52,-62 C-30,-54 30,-54 52,-62 C54,-94 58,-134 44,-164Z', ao or tay, 3.6) + them
    if giap:
        s += ''.join(G.p(f'M{x},-90 L{x + 21},-90 L{x + 21 + (x + 10) * .14:.0f},-52 Q{x + 10 + (x + 10) * .14:.0f},-44 {x + (x + 10) * .14:.0f},-52Z', giap, 3.2) for x in (-53, 32, -32, 11, -10.5))
        s += G.p('M-46,-164 L-20,-164 Q0,-148 20,-164 L46,-164 C56,-142 56,-118 52,-98 Q0,-88 -52,-98 C-56,-118 -56,-142 -46,-164Z', giap, 3.6)
        s += G.n_('M0,-154 L0,-96 M-40,-130 Q-20,-114 0,-122 Q20,-114 40,-130', 3, dam) + G.p('M-54,-100 Q0,-90 54,-100 L54,-86 Q0,-76 -54,-86Z', dam, 3.4) + G.p('M-9,-97 L9,-97 L9,-79 L-9,-79Z', giap, 3)
    ban = G.e(84, -66, 13 * to_tay, 14 * to_tay, da, 3.6) + G.n_(f'M80,{-66 + 3 * to_tay:.0f} L80,{-66 + 11 * to_tay:.0f} M88,{-66 + 3 * to_tay:.0f} L88,{-66 + 11 * to_tay:.0f}', 2.8)
    if vuot:
        ban = ''.join(G.p(f'M{84 + q * 8 - 4},-58 L{84 + q * 11},-34 L{84 + q * 8 + 4},-58Z', vuot, 2.6) for q in (-1, 0, 1)) + ban
    vai = (G.p('M36,-168 C62,-178 88,-160 92,-128 C76,-118 58,-122 44,-134 C38,-144 36,-156 36,-168Z', giap, 3.6) + G.n_('M46,-150 Q66,-138 88,-142', 3, dam)) if giap else ''
    ban_p = ban
    if nam is not None:      # tay nắm cán nghiêng nam độ: nét ngón nằm ngang so với cán, quay vào trong (user 2026-12-25)
        ban_p = G.dat(84, -66, 1, G.e(0, 0, 13, 14, da, 3.6) + G.n_('M-12,-5 L-1,-5 M-13,0.5 L-1,0.5 M-12,6 L-1,6', 2.6), nam)
    if cam_truoc:      # vũ khí đè lên giáp vai, đầu, lửa; chỉ bàn tay che cán (user 2026-12-25)
        return T(s + G.lat(canh_tay + ban + vai) + canh_tay + vai + dau + cam + ban_p)
    s += G.lat(canh_tay + ban + vai) + canh_tay + cam + ban_p + vai
    return T(s + dau)


def giao_dai(can, luoi):
    """Cây giáo cắm đất: cán qua tâm bàn tay phải (84,-66), mũi hình lá."""
    return gay(84, -4, 84, -238, 7, can) + G.p('M84,-300 C98,-276 98,-254 90,-236 L78,-236 C70,-254 70,-276 84,-300Z', luoi, 3.4) + G.n_('M84,-286 L84,-242', 2.4)


def dao_dai(luoi, can):
    """Trường đao cầm tay phải, lưỡi (cạnh cong lồi) quay ra ngoài, sống đao phía người (user 2026-12-25)."""
    d = gay(0, 24, 0, -14, 8, can) + G.p('M-14,-14 L14,-14 L14,-21 L-14,-21Z', can, 3) + G.p('M-7,-21 L-7,-120 C-6,-138 8,-150 20,-156 C18,-140 12,-124 10,-110 L9,-21Z', luoi, 3.4) + G.n_('M-1,-30 L-1,-122', 2.4)
    return G.dat(84, -66, 1, G.lat(d), 16)


def dau_lang(than, dam, yem, mat_):
    """Đầu sói theo form lang() đã chốt, tách khỏi thân khung 01 (tâm (0,-161))."""
    s = mat_tron(dau_soi(G.to(G.doc('01'), {'#F0B72F': than, '#B9822A': dam, '#FFE08A': yem, '#D3DBE6': mat_}), yem), mat_, .7)
    s = lang(s, than, yem)
    return s[s.index(DAU01) + len(DAU01):s.rindex('</g></g>')]


def vet_khau(x, y, k=1, r=-35, mau='#1F3A2C'):
    """Dấu nhận diện mọi con "thi" (user 2026-12-25): một đường cong dài, ba gạch khâu vuông góc với đường cong. Dài 54, tâm (x,y), nghiêng r độ."""
    d = 'M-27,4 Q0,-12 27,4 M-16.9,-11.4 L-11.1,7.8 M0,-14 L0,6 M16.9,-11.4 L11.1,7.8'
    return G.dat(x, y, k, G.n_(d, 3.4, mau), r)


def phun_lua(k=1, goc=-26, f='#8FD3F2', g='#C9EDFB', loi='#F4FCFF'):
    """Luồng lửa phun từ miệng: gốc (0,0) ở miệng, phun sang trái và chếch xuống, nở dần, các lưỡi nhọn xuôi chiều phun. Màu mặc định xanh lam nhạt (thi hỏa, user 2026-12-25)."""
    d = ('M0,-9 C30,-12 52,-20 78,-36 C92,-46 108,-51 128,-50 C117,-43 113,-36 115,-30 C130,-35 147,-33 162,-24 C147,-21 139,-15 137,-8 '
         'C151,-7 163,0 173,11 C158,8 146,10 137,16 C142,24 144,33 142,45 C131,33 119,28 106,28 C105,36 99,44 87,49 C90,39 85,31 74,26 C50,14 28,9 0,9 C-11,8 -11,-8 0,-9Z')
    lop = lambda kx, ky, m: f'<g transform="scale({kx},{ky})">{G.p(d, m, 0)}</g>'
    # user: "lửa mờ thôi": không viền, mép nhòe, trong mờ
    nhoe = '<filter id="phun-nhoe" x="-15%" y="-25%" width="130%" height="150%"><feGaussianBlur stdDeviation="2.2"/></filter>'
    mo = lambda o, x: f'<g opacity="{o}" filter="url(#phun-nhoe)">{x}</g>'
    return G.dat(0, 0, k, nhoe + G.lat(mo(.6, G.p(d, f, 0)) + mo(.6, lop(.82, .56, g)) + mo(.65, lop(.56, .32, loi))), goc)


def thi_lang():
    """949:37-41: cự lang cả người mọc đầy lông xanh, cao ba trượng, mắt đỏ như máu, bốn móng vuốt đen thui sắc bén, phun thi hỏa. Form lang() đã chốt; miệng há phun thi hỏa xanh lam nhạt (user 2026-12-25; truyện ghi xanh biếc)."""
    s = G.to(G.doc('01'), {'#F0B72F': '#3C7A5A', '#B9822A': '#24503C', '#FFE08A': '#8CC4A0', '#D3DBE6': '#E8281E'})
    s = mat_tron(dau_soi(s, '#8CC4A0'), '#E8281E', .7)
    s = G.sau(s, 'M116,-114', duoi_bong('#3C7A5A', '#24503C'))
    vuot = ''.join(G.p(f'M{x - 4.5},{y - 8} L{x},{y + 6} L{x + 4.5},{y - 8}Z', '#17191F', 2) for x, y in ((-82, 0), (-71, 1), (-60, 0), (-1, 0), (10, 1), (21, 0), (90, -18), (100, -17), (110, -18)))
    s = lang(s, '#3C7A5A', '#8CC4A0')
    s = G.bo(s, 'M0,-120 L0,-112', 'M-16,-107', 'M10,-107')     # miệng ngậm và nanh cũ
    mieng = G.p('M-23,-113 Q-11,-108 0,-114 Q11,-108 23,-113 C22,-98 13,-88 0,-88 C-13,-88 -22,-98 -23,-113Z', '#2B1518', 3.2)
    mieng += G.dat(0, -103, 1, phun_lua(.95)) + ''.join(G.p(f'M{q - 4},-111 L{q},-98 L{q + 4},-111Z', '#fff', 2.2) for q in (-15, 15))
    i = s.rindex('</g></g>')         # cuối nhóm đầu
    return T(s[:i] + mieng + vet_khau(38, -207, .6, 32, '#17352A') + s[i:] + vuot)


# Khôi lỗi lô 5 (user 2026-12-25: theo nét cự quy khôi lỗi): kim loại sỉn, đường khớp, đinh tán, mắt và chấm cyan neon.
# User: nền cơ bản theo vàng đồng của cự quy, chỉ ngả nhẹ theo màu truyện tả: thanh (ngả rêu đồng), huyết (ngả đồng đỏ).
XANH_DONG = dict(sam='#3A371C', dam='#625C34', vua='#7F7A43', sang='#A29453', vien='#C6A75F')
HUYET = dict(sam='#3F1B14', dam='#6A2F20', vua='#93452D', sang='#B2643F', vien='#C9A05C')


def mat_neon(s):
    """Mắt khung 01, 04 thành mắt neon không con ngươi, không đốm trắng."""
    s = s.replace('rx="2.6" ry="13" fill="#2A2E33"', f'rx="6" ry="8" fill="{NEON_SANG}"').replace('rx="5.5" ry="7.15" fill="#2A2E33"', f'rx="5" ry="6.4" fill="{NEON_SANG}"')
    return re.sub(r'<ellipse [^>]*rx="3" ry="3.8" fill="#fff"[^>]*/>', '', s)


def mat_neon_nguoi(du=True):
    """Mắt neon trên khung mặt người (bán kính 100)."""
    return doi_(G.e(35, 20, 15, 13, NEON, 4.6) + G.e(35, 20, 6.5, 7, NEON_SANG, 0) + (G.p('M14,2 L60,-16 L57,-4 L18,11Z', VIEN, 0) if du else G.n_('M20,-8 L52,-8', 5.4)))


def khop_nguoi(s, b):
    """Khớp máy cho dáng nguoi(): vòng khớp cẳng tay, gối; đinh vai, lõi ngực neon."""
    k = doi_(G.n_('M11,-37 L43,-37 M11,-28 L42,-28', 2.8, b['sam']) + cham_neon(68, -153, 3.8) + cham_neon(27, -32.5, 3))
    k += G.lat(G.n_('M73,-108 L91,-104 M71,-101 L90,-97', 2.8, b['sam'])) + G.n_('M73,-108 L83,-106 M71,-101 L82,-99', 2.8, b['sam'])     # tay phải cầm đao: vạch dừng trước lưỡi đao
    k += G.p('M0,-141 L12,-131 L8,-116 L-8,-116 L-12,-131Z', b['vien'], 3) + cham_neon(0, -127, 4.4)
    return G.truoc(s, '<g transform="translate(0,-222)', k)


def khoi_loi_vien():
    """401:189, 420:107: thanh sắc cự hầu, thân cao hai trượng, miệng rộng răng to, ánh mắt lạnh như băng. Đồng xanh sỉn; đầu là vỏ kim loại ghép tấm, không lông."""
    b = XANH_DONG
    s = G.to(G.doc('04'), {'#53565F': b['vua'], '#757983': b['sang'], '#B3A299': b['sang'], '#CDBDB3': '#B8A867', '#7FD26A': NEON})
    s = G.bo(mat_neon(s), 'M-14,-125', 'M0.0,-226.0', 'M-10,-236', 'cy="-238"', 'cy="-237"')
    vo = 'M0,-248 C52,-248 86,-216 86,-170 C86,-126 54,-96 0,-96 C-54,-96 -86,-126 -86,-170 C-86,-216 -52,-248 0,-248Z'
    s = s.replace(G.duong(s, 'M0.0,-236.0'), vo, 1)
    s = G.sau(s, vo, G.cat('vo-vien', vo, G.n_('M-17,-250 L-13,-206 M17,-250 L13,-206 M58,-196 L90,-206 M-58,-196 L-90,-206 M52,-132 L76,-112 M-52,-132 L-76,-112', 3, b['sam'])) + G.p('M-12,-252 L-9,-222 L0,-212 L9,-222 L12,-252 Q0,-262 -12,-252Z', b['vien'], 3.2) + cham_neon(0, -236, 4.6) + doi_(G.e(45, -219, 3.8, 3.8, b['vien'], 2.2) + G.e(70, -150, 3.8, 3.8, b['vien'], 2.2)))
    s = G.sau(s, 'cx="0" cy="-88"', G.p('M-32,-124 L32,-124 L40,-66 L0,-50 L-40,-66Z', b['sang'], 3.4) + G.n_('M0,-124 L0,-50 M-35,-94 L35,-94', 2.8, b['sam']) + ''.join(G.e(x, y, 4, 4, b['vien'], 2.2) for x, y in ((-24, -115), (24, -115), (-30, -72), (30, -72))) + G.e(0, -94, 13, 13, b['vien'], 3) + cham_neon(0, -94, 5.6))
    khop = doi_(G.e(61, -148, 15, 15, b['vien'], 3.4) + cham_neon(61, -148, 4.6) + G.n_('M80,-106 L103,-108 M80,-98 L103,-99', 2.8, b['sam']) + G.n_('M10,-34 L45,-34 M10,-26 L45,-26', 2.8, b['sam']))
    s = G.truoc(s, '<g transform="translate(0,-66) scale(.86)"', khop)
    i = s.rindex('</g>')
    mieng = G.p('M-30,-134 Q0,-128 30,-134 L27,-119 Q0,-111 -27,-119Z', b['sam'], 3.2) + ''.join(G.p(f'M{x},-130 L{x + 9},-130 L{x + 9},-122 L{x},-122Z', '#E4DFC8', 2) for x in (-23, -13.6, -4.5, 4.6, 14))
    return T(s[:i] + mieng + s[i:])


def khoi_loi_thu():
    """302:103, 305:81: khôi lỗi thú há miệng bắn cột sáng rất lớn to như miệng bát; phiếu DB: cao một trượng, dáng ngưu. Vàng đồng sỉn theo cự quy khôi lỗi; quang trụ phả xuống trước mặt."""
    b = DONG
    s = G.to(G.doc('01'), {'#F0B72F': b['sang'], '#B9822A': b['dam'], '#FFE08A': b['vien'], '#D3DBE6': NEON})
    s = G.bo(mat_neon(s), 'M-11,-232', 'cy="-126"', 'M-9,-141', 'M0,-131', 'M9,-117', 'cy="-128"', 'cy="-124"', 'M-28,-100', *TAI01)
    than = G.duong(s, 'M-40,-128')
    s = G.sau(s, 'M-40,-128', G.cat('khop-nguu', than, G.p('M48,-190 L170,-190 L170,-112 L48,-112Z', b['vua'], 0) + G.n_('M40,-112 L170,-112 M92,-190 L92,-40', 3, b['sam'])
              + ''.join(G.p(f'M{x},-44 L{x + 56},-44 L{x + 56},-33 L{x},-33Z', b['vien'], 2.8) for x in (-69, 13, 104)) + G.n_('M126,-186 L160,-178 M130,-206 L162,-202 M130,-226 L160,-228', 2.8, b['sam'])))
    sr = doi_(G.p('M52,-206 C84,-208 110,-226 112,-262 C126,-232 112,-190 66,-180Z', '#D9C48C', 3.6) + G.n_('M78,-209 L84,-189 M92,-218 L102,-202', 2.8, b['sam']) + G.p('M80,-178 C104,-190 126,-184 134,-170 C118,-156 96,-156 80,-162Z', b['vua'], 3.6) + G.p('M92,-174 C104,-180 116,-178 122,-171 C112,-164 100,-164 92,-168Z', b['dam'], 0))
    s = chen_dau(s, sr)
    vm = 'M0,-232 C46,-232 82,-206 84,-168 C84,-142 66,-122 58,-108 C46,-88 24,-80 0,-80 C-24,-80 -46,-88 -58,-108 C-66,-122 -84,-142 -84,-168 C-82,-206 -46,-232 0,-232Z'
    s = s.replace(G.duong(s, VIEN01), vm, 1)
    tam = G.cat('tam-nguu', vm, G.n_('M-13,-236 L-9,-150 M13,-236 L9,-150 M62,-206 C68,-180 66,-150 52,-120 M-62,-206 C-68,-180 -66,-150 -52,-120', 2.8, b['sam'])) + G.p('M-14,-233 L14,-233 L10,-206 L0,-196 L-10,-206Z', b['vien'], 3) + cham_neon(0, -217, 4.6)
    tam += doi_(G.e(40, -211, 3.8, 3.8, b['vien'], 2.2) + G.e(74, -164, 3.6, 3.6, b['vien'], 2.2))
    mom = G.p('M-52,-128 C-52,-150 52,-150 52,-128 C54,-104 34,-88 0,-88 C-34,-88 -54,-104 -52,-128Z', b['vien'], 3.6) + doi_(G.e(24, -131, 6, 5, VIEN, 0)) + G.p('M-32,-117 Q0,-111 32,-117 Q28,-94 0,-94 Q-28,-94 -32,-117Z', '#1E3A5C', 3.4) + G.e(0, -105, 13, 6.5, '#BFEBFF', 0)
    s = G.sau(s, vm, tam + mom)
    cham = ''.join(cham_neon(x, y, 3.4) for x, y in ((92, -124), (62, -124), (102, -38.5), (-72, -38.5), (11, -38.5)))
    vung = '<filter id="vung-nguu" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="5"/></filter><g filter="url(#vung-nguu)">' + G.e(-30, 2, 66, 12, '#4FA6FF', 0).replace('/>', ' fill-opacity=".6"/>') + G.e(-30, 2, 40, 6.5, '#D6F0FF', 0).replace('/>', ' fill-opacity=".9"/>') + '</g>'
    s = G.truoc(s, DAU01, G.dat(30, 0, 1, cham))
    return T(s + vung + quang_tru(-30, -110, 116, -90, 11, 34))


def khoi_loi_mang():
    """659:103, 777:99, 143: khôi lỗi thú dáng thanh mãng; DB: mắt lạnh như băng, miệng khổng lồ. Vàng đồng sỉn ngả rêu (thanh), thân ghép đốt kim loại, đinh tán, mắt và chấm neon."""
    b = XANH_DONG
    s = ran(b['sang'], b['vien'], b['sam'], NEON, v=b['vien'])
    s = re.sub(rf'<path d="M[^"]*Z" fill="{b["vien"]}"  />', lambda m: m[0] if len(m[0]) > 160 else '', s)      # bỏ hoa văn thoi, thay bằng đốt ghép
    s = re.sub(r'<ellipse [^>]*rx="3.8" ry="3.8" fill="#FFF"[^>]*/>', '', s).replace('rx="4.8" ry="12.0" fill="#17191F"', f'rx="5" ry="6.6" fill="{NEON_SANG}"')
    s = G.bo(s, 'M-46 44Q0', 'M0 56V82')
    for moc, ten, y0, y1, X in (('M-84-122', 'dot-tren', -126, -44, (-84, -50, -16, 18, 52, 86)), ('M-120-74', 'dot-duoi', -78, 12, (-126, -90, -54, -18, 18, 54, 90, 126))):
        ym = (y0 + y1) / 2
        nd = G.p(f'M-170,{ym + 16} Q0,{ym + 34} 170,{ym + 16} L170,{y1 + 10} L-170,{y1 + 10}Z', b['vua'], 0) + ''.join(G.n_(f'M{x},{y0} Q{x + (9 if x > 0 else -9)},{ym} {x},{y1}', 3, b['sam']) for x in X)
        d = G.duong(s, moc)
        s = G.sau(s, moc, G.cat(ten, d, nd, 4) + ''.join(cham_neon((p1 + p2) / 2, ym - 2, 3.4) if n % 2 else G.e((p1 + p2) / 2, ym - 2, 3.8, 3.8, b['vien'], 2.2) for n, (p1, p2) in enumerate(zip(X, X[1:]))))
    dd = G.duong(s, 'M0 -68C46')
    mat_n = G.n_('M-32,-66 C-26,-44 -22,-30 -14,-14 M32,-66 C26,-44 22,-30 14,-14 M-86,16 L-54,28 M86,16 L54,28', 2.8, b['sam']) + G.p('M-13,-70 L13,-70 L10,-42 L0,-32 L-10,-42Z', b['vien'], 3)
    s = G.sau(s, 'M0 -68C46', G.cat('tam-mang', dd, mat_n, 4) + cham_neon(0, -52, 4.4))
    i = s.rindex('</g>')
    mieng = G.p('M-50,38 Q0,48 50,38 C48,62 26,76 0,76 C-26,76 -48,62 -50,38Z', '#1E3A5C', 3.6) + G.e(0, 63, 21, 8, '#BFEBFF', 0) + doi_(G.p('M25,42 L31,61 L38,40Z', '#E4DFC8', 2.6))
    return s[:i] + mieng + s[i:]


def khoi_loi_thu_gop():
    """HÌNH ĐẠI DIỆN của khôi lỗi thú (user 2026-12-25): gộp cả trâu và rắn vào một ảnh, từng con nhỏ đi. Hai hình riêng vẫn giữ: khoi_loi_thu(), khoi_loi_mang(). Rắn lùi sau bên phải, trâu phía trước bên trái."""
    return G.dat(76, -66, .66, khoi_loi_mang()) + G.dat(-100, -8, .68, khoi_loi_thu())


def dong_giap():
    """743:91-93: luyện thi thân hình bao phủ đồng giáp, không thấy chút xương thịt nào; mắt lộ hung quang, răng nanh mọc lộ ra ngoài."""
    g, d = '#C98A3E', '#7E4E1C'
    mu = G.p('M-104,20 C-112,-70 -60,-118 0,-118 C60,-118 112,-70 104,20 L96,66 L70,58 L62,2 L-62,2 L-70,58 L-96,66Z', g, VD) + G.n_('M0,-118 L0,-22', 4, d) + G.p('M-14,-112 C-12,-146 0,-160 14,-168 C12,-144 16,-126 14,-112Z', d, VD) + ''.join(G.e(x, y, 6, 6, '#F0C98A', 3) for x, y in ((-82, 44), (82, 44)))
    m = G.p('M-70,-2 L70,-2 L62,38 L-62,38Z', '#2B1C10', VD) + doi_(G.e(32, 18, 13, 10, '#FF4A2A', 0) + G.e(32, 18, 5, 6, '#FFE08A', 0))
    m += G.p('M-40,56 Q0,50 40,56 L34,70 Q0,76 -34,70Z', '#2B1C10', 4) + ''.join(G.p(f'M{x - 6},56 L{x},{y} L{x + 6},56Z', '#FFFFFF', 3) for x, y in ((-24, 82), (24, 82), (-9, 68), (9, 68)))
    return nguoi(g, d, d, g, dau_nguoi(g, m + mu + vet_khau(50, -52, .88, 38, '#4E2E10'), tai=False), g, d)


def huyet_khoi():
    """1388:13-17, 37: huyết hồng tiểu nhân, mặt sáng sủa không lớn tuổi, không chút cảm tình; hồng sắc chiến giáp ẩn hiện phù văn dày đặc, da đỏ tươi; sau lưng hiện đôi cánh đỏ. DB: huyết sắc trường đao.
    Khôi lỗi: đỏ máu làm sỉn, đường khớp hàm, mắt và chấm neon."""
    b = HUYET
    toc = G.p('M-90,40 C-104,20 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,20 90,40 C82,24 82,4 74,-14 C48,-20 10,-36 -16,-66 C-26,-40 -50,-20 -74,-12 C-82,4 -82,24 -90,40Z', '#4A2018', VD)
    m = mat_neon_nguoi(False) + G.n_('M-15,56 L15,56', 5) + G.n_('M-20,54 L-22,88 M20,54 L22,88', 3.8, b['dam']) + toc
    c1 = G.dat(16, -128, 1, canh(0, 0, b['sang'], b['dam'], 1.02), -14)      # user: hai cánh gần nhau, hơi chếch lên
    c = c1 + G.lat(c1)
    s = nguoi('#C0704A', b['dam'], b['dam'], '#4A2018', dau_nguoi('#C0704A', m), b['vua'], b['dam'], cam=dao_dai('#B8503C', '#3F1B14'), nam=16, sau=c)
    phu_ = doi_(G.n_('M34,-150 l-8,6 l8,6 M26,-109 l6,-5 l6,5', 2.4, b['vien']))
    return khop_nguoi(G.truoc(s, '<g transform="translate(0,-222)', phu_), b)


def yeu_thi():
    """401:143, 171: toàn thân bích lục, khoác giáp sắt đen bóng, tay không, móng tay sắc nhọn vô cùng, miệng đầy răng vàng lởm chởm, cười dữ tợn, mắt lục quang."""
    m = mat_ng('#5CFF6A', lom='#14301E') + rang(42, 40, 30, '#E8C040') + G.n_('M-22,-52 Q0,-60 22,-52 M-16,-38 Q0,-44 16,-38', 4, '#1F7048') + vet_khau(55, -46, .85, 42, '#14402A')
    return nguoi('#3FB070', '#3FB070', '#2B2F37', '#1D2026', dau_nguoi('#3FB070', m), '#3C414C', '#1D2026', vuot='#17191F')


def da_xoa():
    """430:157-159: quái vật hình người, toàn thân phủ lớp lông dài màu xanh của cương thi, trên đầu có cái sừng, tay nắm bạch cốt đoản xoa. Dùng thân lông khung 04, mặt cương thi."""
    x = '#3E7A5A'
    s = G.to(G.doc('04'), {'#53565F': x, '#757983': '#5A9A76', '#6B6F79': '#2C5A42', '#B3A299': '#8FC4A4'})
    xoa = gay(125, -150, 75, -14, 8, '#EFE8D6') + G.dat(125, -150, 1, G.p('M-24,-44 L-15,-14 L-5,-12 L-4,-52 L0,-62 L4,-52 L5,-12 L15,-14 L24,-44 C28,-20 22,0 0,2 C-22,0 -28,-20 -24,-44Z', '#EFE8D6', 3.4), 20)     # user: xoa chĩa ra ngoài
    s = G.truoc(s, '<path d="M76,-68', xoa)
    # bàn tay phải xoay theo cán, nét ngón nằm ngang so với cán và quay vào trong
    a = s.index('<path d="M76,-68'); b = s.index('/>', s.index('<path d="M82,-36', a)) + 2
    ban = s[a:s.index('<path d="M82,-36', a)] + G.n_('M75,-57 L87,-57 M74,-50 L87,-50 M76,-43 L87,-43', 2.6)
    s = s[:a] + f'<g transform="rotate(20 88 -50)">{ban}</g>' + s[b:]
    a = s.index('<ellipse cx="82" cy="-170"'); b = s.index('</g>', a) + 4
    s = s[:a] + s[b:]                                       # bỏ tai vượn
    s = G.bo(s, 'M-10,-236')                                # bỏ chỏm tóc vượn, chỗ đó là sừng
    i = s.index('<path d="M0,-204 C18')
    mat_ = G.dat(0, -166, .72, G.p(MAT_NGUOI, '#8FC4A4', 5) + mat_ng('#FF4A2A', lom='#1D3A2A') + G.n_('M-6,40 Q0,44 6,40', 4) + G.p('M-28,54 Q0,48 28,54 Q22,66 0,66 Q-22,66 -28,54Z', '#2B1A1A', 4) + ''.join(G.p(f'M{q - 5},54 L{q},76 L{q + 5},54Z', '#fff', 3) for q in (-17, 17)) + vet_khau(54, -42, .8, 42, '#1D4A36'))
    sg = G.dat(0, 11, 1, G.p('M-15,-226 C-15,-250 -8,-272 8,-288 C8,-268 16,-246 15,-226 C15,-213 -15,-213 -15,-226Z', '#EFE8D6', 4) + G.n_('M-12,-236 Q0,-228 13,-236 M-7,-253 Q2,-247 11,-253', 2.8, '#A89B7C'))     # user: sừng lùi xuống, chân tròn
    return T(s[:i] + mat_ + sg + '</g>')


def xuong_no():
    """1335:49-65, 1336:55: huyết hồng quái vật thân sói, cánh dơi đỏ tươi, thân ướt át, răng nanh dài, mắt hồng; phun xúc tu huyết hồng dài mà mảnh.
    User 2026-12-25: vẽ hình dáng lang/sói, miệng há, xúc tu thò ra. Form lang() đã chốt; bỏ thân và tay vượn."""
    f, d, y_ = '#C2303A', '#7E1420', '#E88A80'
    s = G.to(G.doc('01'), {'#F0B72F': f, '#B9822A': d, '#FFE08A': y_, '#D3DBE6': '#FFB0D0'})
    s = mat_tron(dau_soi(s, y_), '#FFB0D0', .7)
    s = G.sau(s, 'M116,-114', duoi_bong(f, d))
    s = lang(s, f, y_)
    s = G.bo(s, 'M0,-120 L0,-112', 'M-16,-107', 'M10,-107', 'M-28,-100')     # miệng ngậm, nanh cũ, túm lông ngực (lẫn vào xúc tu)
    # user: hai cánh dơi xòe hai bên; cánh mọc từ giữa lưng nên cánh phải nằm TRƯỚC cả thân và đuôi, cánh trái sau thân
    s = G.truoc(s, '<path d="M90,-92', G.dat(18, -14, 1, G.lat(mot_canh(d, '#E0404A'))))
    q = s.rindex('<g transform="translate(-30,0) rotate(0) scale(1)">')         # chóp đuôi do lang() vẽ sau cùng: đưa xuống dưới cánh
    chop, s = s[q:], s[:q]
    canh_phai = G.dat(18, -14, 1, mot_canh(d, '#E0404A'))
    s = G.truoc(s, DAU01, G.dat(30, 0, 1, chop) + canh_phai)
    mieng = G.p('M-27,-114 Q-13,-108 0,-115 Q13,-108 27,-114 C27,-94 16,-82 0,-82 C-16,-82 -27,-94 -27,-114Z', '#2B0D12', 3.2)
    # user: chỉ một xúc tu thò ra từ miệng
    xt = voi(0, -98, -164, 112, 1, 7.5, '#9E0B18', '#EE7A7C', tron=True, cuon=2.5)
    nanh = ''.join(G.p(f'M{q - 4.5},-112 L{q},-92 L{q + 4.5},-112Z', '#fff', 2.4) for q in (-19, 19))
    i = s.rindex('</g></g>')         # cuối nhóm đầu
    vuot = ''.join(G.p(f'M{x - 4.5},{y - 8} L{x},{y + 6} L{x + 4.5},{y - 8}Z', '#3A0A12', 2) for x, y in ((-82, 0), (-71, 1), (-60, 0), (-1, 0), (10, 1), (21, 0), (90, -18), (100, -17), (110, -18)))
    return T(s[:i] + mieng + xt + nanh + s[i:] + vuot)


def mot_canh(xuong, mang):
    """Một cánh dơi xòe sang phải, gốc quanh (57,-124): màng, gân và vuốt ở khớp."""
    c = G.p('M40,-140 C64,-186 96,-222 134,-240 C158,-214 180,-172 186,-128 C170,-138 156,-138 146,-124 C136,-136 120,-134 112,-118 C100,-128 84,-124 74,-108Z', mang, 3.6)
    c += G.n_('M134,-240 C140,-200 144,-160 146,-124 M134,-240 C126,-200 118,-156 112,-118 M134,-240 C108,-196 88,-150 74,-108', 3, xuong) + G.p('M126,-236 L130,-262 L144,-238Z', xuong, 3)
    return c


def canh_doi(xuong, mang, k=1):
    """Đôi cánh dơi mọc từ lưng (vai khung 04)."""
    return doi_(G.dat(0, 0, k, mot_canh(xuong, mang)))


def am_giap():
    """1414:91: hắc giáp, tay cầm binh khí, da xám xịt như xác khô; đầu bị một đoàn quỷ hỏa xanh bao phủ, trong lửa ẩn hiện đầu lâu dữ tợn."""
    lua_ = 'M-104,40 C-146,4 -138,-52 -110,-84 C-110,-64 -100,-56 -92,-58 C-98,-104 -70,-138 -40,-160 C-44,-138 -34,-126 -22,-124 C-20,-158 0,-184 26,-202 C20,-176 32,-158 42,-142 C52,-150 56,-160 58,-170 C82,-142 98,-104 96,-66 C108,-70 114,-82 114,-92 C140,-58 142,4 104,40 C80,86 40,104 0,104 C-40,104 -80,86 -104,40Z'
    # user 2026-12-25: ngọn lửa mờ, nằm TRƯỚC đầu lâu: không viền, mép nhòe, đầu lâu ẩn hiện bên trong
    nhoe = '<filter id="quy-hoa" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="3"/></filter>'
    lop = lambda o, x: f'<g opacity="{o}" filter="url(#quy-hoa)">{x}</g>'
    sau_ = nhoe + lop(.4, G.p(lua_, '#35B8E0', 0))          # quầng nhạt phía sau để ngọn lửa ngoài đầu lâu không bị nhợt
    s = lop(.3, G.p(lua_, '#35B8E0', 0)) + lop(.2, G.dat(0, 14, .74, G.p(lua_, '#C8F6FF', 0)))
    so = G.p('M-68,-18 C-68,-66 -38,-88 0,-88 C38,-88 68,-66 68,-18 C68,8 58,22 44,30 L42,66 Q0,80 -42,66 L-44,30 C-58,22 -68,8 -68,-18Z', '#D9DCD4', VD)
    so += doi_(G.p('M10,4 C16,-22 48,-26 54,-6 C54,16 22,24 10,4Z', '#17222C', 0) + G.e(33, 0, 6, 6, '#7DF0FF', 0)) + G.p('M0,18 L-8,34 L8,34Z', '#17222C', 0)
    so += G.n_('M-36,48 L36,48 M-24,40 L-24,62 M-12,40 L-12,66 M0,40 L0,68 M12,40 L12,66 M24,40 L24,62', 3.6)
    return nguoi('#8E9398', '#2C3038', '#2C3038', '#1B1D23', G.dat(0, -218, DAU_K, sau_ + so + s), '#434853', '#1B1D23', cam=giao_dai('#4A4038', '#AEB6C0'), cam_truoc=True)


def thanh_dong():
    """1833:107, 1894:127-129: thanh sắc đồng nhân cao chừng hai trượng, mặc giáp dày, tay cầm binh khí, mặt không biểu tình. Đồng xanh sỉn, nẹp vàng đồng, mắt và chấm neon, đường khớp hàm."""
    b = XANH_DONG
    mu = G.p('M-102,6 C-108,-72 -58,-116 0,-116 C58,-116 108,-72 102,6 L70,-10 Q0,-32 -70,-10Z', b['vua'], VD) + G.n_('M-34,-108 C-42,-80 -44,-50 -42,-20 M34,-108 C42,-80 44,-50 42,-20', 4, b['sam']) + G.p('M-13,-108 L-9,-146 L0,-158 L9,-146 L13,-108Z', b['vien'], VD)
    mu += G.p('M-17,-66 L17,-66 L13,-36 L0,-24 L-13,-36Z', b['vien'], 4.4) + G.dat(0, -48, 1.5, cham_neon(0, 0, 4)) + doi_(G.e(76, -22, 5.6, 5.6, b['vien'], 3.2))
    m = mat_neon_nguoi() + G.p('M-6,20 L6,20 L10,42 L-10,42Z', b['sang'], 3.6) + G.n_('M-22,60 L22,60', 5) + G.n_('M-22,60 L-24,87 M22,60 L24,87 M70,36 L60,70 M-70,36 L-60,70', 4, b['sam'])
    return khop_nguoi(nguoi(b['sang'], b['sang'], b['vua'], b['dam'], dau_nguoi(b['sang'], m + mu, tai=False), b['vua'], b['dam'], cam=dao_dai('#B5B58C', b['vien']), nam=16), b)


def thien_quy():
    """1817:37, 47: quỷ lệ toàn thân đỏ, không lông, như viên hầu phóng đại, song giác đen nhánh, đuôi móc câu bích lục, đôi cánh dơi cự đại màu tím."""
    f = '#A3213C'      # user 2026-12-25: đỏ đậm hơn, ngả nhẹ sang tím cho hòa với cánh
    s = G.to(G.doc('04'), {'#53565F': f, '#757983': '#C9566E', '#B3A299': '#C64C62', '#CDBDB3': '#DB7F90', '#7FD26A': '#FFE04A'})
    s = G.bo(s, 'M0.0,-236.0', 'M0.0,-226.0', 'cx="0" cy="-238"', 'M-10,-236', 'cx="0" cy="-237"', 'M-14,-125')
    i = s.index('<path d="M0,-204 C18')
    so = G.p('M0,-238 C52,-238 82,-208 80,-166 C78,-124 42,-98 0,-98 C-42,-98 -78,-124 -80,-166 C-82,-208 -52,-238 0,-238Z', f, 4)
    sg = doi_(G.p('M22,-226 C26,-256 46,-276 74,-284 C68,-262 66,-236 54,-212Z', '#1B1D23', 4))
    nanh = G.p('M-26,-128 Q0,-120 26,-128 Q20,-110 0,-110 Q-20,-110 -26,-128Z', '#3A1216', 3.4) + ''.join(G.p(f'M{q - 4},-127 L{q},-113 L{q + 4},-127Z', '#fff', 2.4) for q in (-14, 14))
    j = s.rindex('</g>')
    s = s[:i] + so + s[i:j] + nanh + sg + s[j:]
    k = s.index('/>') + 2
    # user: đuôi xanh màu độc, chóp như mũi tên nhọn chỉ có một ngạnh móc ngược lại
    xanh, dd = '#3FD42F', 'M34,-54 C70,-36 118,-22 135,-42 C142,-51 142,-62 138,-72'      # ngắn, hơi cong lại vào trong, nằm gọn dưới cánh
    mui = G.dat(138, -71, 1, G.p('M-6.8,6 C-7,-10 -5,-24 0,-38 C6,-24 20,-12 28,11 C21,0 15,-5 6.8,-5 L6.8,6Z', xanh, 3.6), -18)
    duoi = G.n_(dd, 17.2) + mui + G.n_(dd, 10, xanh)
    return T(s[:k] + canh_doi('#4A2288', '#8A4EC8') + duoi + s[k:])


def phap_ban(x, y, r):
    """Pháp bàn: đĩa đồng cổ, mặt bát giác ngọc sẫm khắc tám quẻ, giữa là linh châu phát sáng (đang dò, có phản ứng). Không vẽ vạch giờ, kim: trông như đồng hồ (user chê 2026-12-25)."""
    bat = lambda k: 'M' + ' L'.join(f'{k * math.cos(math.radians(a)):.1f},{k * math.sin(math.radians(a)):.1f}' for a in range(22, 382, 45)) + 'Z'
    que = ''
    for n, a in enumerate(range(0, 360, 45)):      # mỗi quẻ hai vạch, liền hoặc đứt xen kẽ
        v = [f'M-4.6,{-q} L4.6,{-q}' if (n >> b) & 1 else f'M-4.6,{-q} L-1.6,{-q} M1.6,{-q} L4.6,{-q}' for b, q in ((0, r * .67), (1, r * .54))]
        que += f'<g transform="rotate({a})">{G.n_(" ".join(v), 2.3, "#F0CF7A")}</g>'
    quang_ = G.e(0, 0, r * .42, r * .42, '#7DF5C0', 0).replace('/>', ' fill-opacity=".35"/>')
    return G.dat(x, y, 1, G.e(0, 0, r, r, '#B08A3E', 3.6) + G.p(bat(r * .86), '#28524C', 2.8) + que + quang_ + G.e(0, 0, r * .25, r * .25, '#7DF5C0', 2.6) + G.e(-2, -2.5, r * .09, r * .09, '#FFFFFF', 0))


def cu_thu():
    """1578:45: cự thử nhân thân (chuột thân người) cao mấy trượng, tay cầm pháp bàn; 1558: bộ mặt dữ tợn. Màu lông tự chọn."""
    f, d, h = '#8A7868', '#5E4E42', '#E0B0A4'
    tai = doi_(G.e(76, -84, 40, 42, f, VD) + G.e(77, -82, 25, 27, h, 0))
    m = G.p('M0,-100 C50,-100 90,-66 86,-14 C82,24 48,40 34,66 C26,86 12,94 0,94 C-12,94 -26,86 -34,66 C-48,40 -82,24 -86,-14 C-90,-66 -50,-100 0,-100Z', f, VD)
    m += G.p('M0,8 C20,8 34,34 32,58 C28,80 12,90 0,90 C-12,90 -28,80 -32,58 C-34,34 -20,8 0,8Z', '#C9B8A6', 0)
    m += doi_(G.e(40, -12, 13, 14, '#E8403A', 4.6) + G.e(40, -11, 5, 9, VIEN, 0) + G.e(44, -17, 3, 4, '#fff', 0) + G.p('M16,-26 L62,-44 L58,-32 L20,-16Z', VIEN, 0) + G.n_('M36,56 L84,44 M36,64 L86,66', 3.4))
    m += G.p('M-12,38 Q0,30 12,38 Q8,52 0,54 Q-8,52 -12,38Z', h, 4.4) + G.n_('M0,54 L0,64 M-20,64 Q-10,74 0,64 Q10,74 20,64', 4.4) + G.p('M-10,70 L-9,90 L0,90 L0,70Z M0,70 L0,90 L9,90 L10,70Z', '#FFFBEA', 3.4)
    # user: pháp bàn quay vào trong: nằm phía trong bàn tay, trước bụng, mặt đĩa ngửa nghiêng về phía mặt chuột
    ban = G.dat(52, -84, 1, G.dat(2, 7, 1, '<g transform="scale(1,.66)">' + G.e(0, 0, 38, 38, '#7A5C26', 3.6) + '</g>') + '<g transform="scale(1,.66)">' + phap_ban(0, 0, 38) + '</g>', -18)
    khan = G.p('M-54,-84 Q0,-72 54,-84 L62,-36 Q30,-26 0,-32 Q-30,-26 -62,-36Z', '#6A3A2E', 3.6) + G.n_('M-54,-74 Q0,-62 54,-74', 3, '#C9A24A')
    duoi = ong('M30,-40 C80,-20 130,-14 150,-40 C160,-58 150,-72 140,-66', 7, h)
    return nguoi(h, f, f, h, G.dat(0, -201, DAU_K, tai + m), cam=ban, nam=25, sau=duoi, them=G.e(0, -118, 28, 34, '#C9B8A6', 0) + khan)


def cu_nhan():
    """1245:35-43: độc nhãn cự nhân cao mấy trăm trượng, nửa thân trên bám đầy bùn vàng, hai cánh tay khổng lồ, quấn da thú quanh hông, một mắt giữa trán, mũi tẹt xấu xí, miệng rộng tới hai má, răng trắng sắc bén."""
    da, bun = '#C99A72', '#A8782E'
    m = G.p('M-34,-16 Q0,-50 34,-16 Q0,16 -34,-16Z', '#FFFFFF', VD) + G.e(0, -17, 13, 15, '#4A7A9A', 0) + G.e(0, -17, 6, 9, VIEN, 0) + G.e(5, -23, 3.6, 4.4, '#fff', 0) + G.n_('M-42,-34 Q0,-66 42,-34', 9)
    m += G.p('M-22,24 C-22,10 22,10 22,24 C24,36 -24,36 -22,24Z', '#B5835C', 4.4) + doi_(G.e(9, 27, 4, 3.4, VIEN, 0)) + rang(48, 58, 28)
    than = 'M-44,-164 C-58,-134 -54,-94 -52,-62 C-30,-54 30,-54 52,-62 C54,-94 58,-134 44,-164Z'
    b_ = G.cat('bun-cu-nhan', than, G.p('M-70,-170 L70,-170 L70,-122 Q54,-104 42,-120 Q28,-138 16,-116 Q4,-96 -10,-116 Q-24,-134 -36,-112 Q-52,-96 -70,-122Z', bun, 0))
    da_thu = G.p('M-54,-86 Q0,-74 54,-86 L64,-44 L48,-50 L38,-34 L22,-46 L6,-30 L-10,-46 L-26,-34 L-40,-50 L-62,-42Z', '#7A5230', 3.6) + ''.join(G.p(f'M{x},{y} l7,-3 l3,7 l-7,4Z', '#4E3218', 0) for x, y in ((-40, -62), (-16, -58), (12, -62), (36, -60)))
    return nguoi(da, da, da, da, dau_nguoi(da, m), to_tay=1.42, them=b_ + da_thu)


def tu_mau():
    """1816:45: hài cốt trắng hếu cao như người thường, hai mắt huyết quang lành lạnh, tiếng cười nữ tử; 1816:75: tay sinh tiêm giáp dài. DB: ma diễm đen. Bộ xương nữ, tóc dài, hắc khí ôm thân."""
    x = '#F2EFE6'
    toc = G.p('M-98,-20 C-116,60 -112,140 -92,190 L-74,166 L-58,196 L-46,150 L46,150 L58,196 L74,166 L92,190 C112,140 116,60 98,-20Z', '#2A2430', VD)
    so = G.p('M-78,-20 C-78,-72 -44,-98 0,-98 C44,-98 78,-72 78,-20 C78,14 62,28 46,38 L38,72 Q0,88 -38,72 L-46,38 C-62,28 -78,14 -78,-20Z', x, VD)
    so += doi_(G.p('M10,4 C14,-22 52,-26 58,-2 C56,24 20,28 10,4Z', '#2A1418', 0) + G.e(35, 0, 9, 9, '#FF2A38', 0) + G.e(35, 0, 3.4, 3.4, '#FFD0C8', 0)) + G.p('M0,20 L-7,36 L7,36Z', '#2A1418', 0) + G.n_('M-30,54 Q0,62 30,54 M-18,48 L-18,66 M-6,50 L-6,69 M6,50 L6,69 M18,48 L18,66', 3.8)
    mai = G.p('M-94,46 C-112,10 -112,-20 -104,-44 C-94,-94 -52,-120 0,-120 C52,-120 94,-94 104,-44 C112,-20 112,10 94,46 C84,20 82,-6 72,-26 C46,-34 16,-52 0,-80 C-16,-52 -46,-34 -72,-26 C-82,-6 -84,20 -94,46Z', '#2A2430', VD)
    ong_ = lambda d, w: ong(d, w, x)
    s = doi_(ong_('M17,-64 L21,-38', 9) + ong_('M21,-34 L22,-8', 8) + G.e(21, -36, 8, 7, x, 3.4) + G.p('M14,-8 L34,-8 C42,-4 42,2 38,3 L14,3Z', x, 3.4))
    s += ong_('M0,-160 L0,-74', 9) + doi_(''.join(G.n_(d, 13, VIEN) + G.n_(d, 6.6, x) for d in ('M4,-146 C26,-152 42,-142 40,-130', 'M4,-128 C24,-134 38,-124 34,-112', 'M4,-110 C18,-116 30,-108 26,-98')))
    s += G.p('M-32,-84 C-18,-78 18,-78 32,-84 C36,-66 22,-54 10,-58 Q0,-66 -10,-58 C-22,-54 -36,-66 -32,-84Z', x, 3.6)
    s += doi_(ong_('M44,-150 C60,-140 66,-124 68,-112', 8) + ong_('M70,-104 C78,-94 80,-84 82,-74', 7) + G.e(69, -108, 7.4, 7.4, x, 3.4) + ''.join(G.p(f'M{84 + q * 7 - 3.4},-66 L{84 + q * 11},-36 L{84 + q * 7 + 3.4},-66Z', '#C8303A', 2.6) for q in (-1, 0, 1)) + G.e(84, -68, 11, 9, x, 3.4))
    con = G.dat(0, -222, DAU_K, toc) + s + G.dat(0, -222, DAU_K, so + mai)
    # user 2026-12-25: MỘT ngọn lửa đen lớn, mờ, mở rộng phía sau người; không viền lửa bám theo chi tiết cơ thể (1817:107 Hắc Sắc Ma Diễm)
    lua_ = 'M-62,2 C-122,-22 -152,-84 -132,-148 C-126,-126 -116,-116 -104,-118 C-118,-178 -104,-232 -68,-276 C-70,-246 -62,-230 -48,-228 C-52,-286 -30,-338 14,-384 C8,-344 22,-316 42,-292 C54,-302 60,-318 60,-334 C96,-292 112,-240 104,-188 C118,-194 126,-208 128,-224 C156,-160 146,-64 62,2Z'
    lop = lambda o, k, m: f'<g opacity="{o}" filter="url(#ma-diem)"><g transform="scale({k})">{G.p(lua_, m, 0)}</g></g>'
    nhoe = '<filter id="ma-diem" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="5"/></filter>'
    return T(nhoe + lop(.3, 1, '#1A1422') + lop(.32, .84, '#07050A') + bong(84) + con)


LO = {'5': [('thi lang', thi_lang), ('khôi lỗi cự viên', khoi_loi_vien), ('khôi lỗi thú (ngưu)', khoi_loi_thu), ('đồng giáp luyện thi', dong_giap), ('huyết khôi lỗi', huyet_khoi), ('Yêu thi (Cực Âm)', yeu_thi), ('Quỷ Dạ Xoa', da_xoa), ('Xương Nô', xuong_no),
            ('Âm giáp huyền quỷ', am_giap), ('Thanh Đồng khôi lỗi', thanh_dong), ('Thiên Quỷ', thien_quy), ('Cự thử', cu_thu), ('Thượng Cổ Cự Nhân', cu_nhan), ('Tử Mẫu Chân Ma', tu_mau), ('khôi lỗi thú (mãng)', khoi_loi_mang), ('khôi lỗi thú (đại diện)', khoi_loi_thu_gop)],
      '4': [('Song vĩ nhân diện hạt', hat), ('Cự Tích Dịch', tich_dich), ('cự giải', cu_giai), ('Kim Bối Yêu Lang', bo_ngua_), ('Thiết Hỏa Kiến', thiet_hoa), ('Tam Sắc Phệ Kim Trùng', tam_sac), ('Hắc Huyết Nghĩ', hac_nghi), ('ma phong', ma_phong), ('đàn ong đỏ', ong_do), ('cự linh hoa', linh_hoa), ('Phi Hồng Ngư', phi_hong)],
      '3': [('hỏa mãng', hoa_mang), ('Ngân giáp giác mãng', ngan_giap), ('Huyết Tuyến Giao', huyet_tuyen), ('Hàn Giao', han_giao), ('Địa Giao', dia_giao), ('phi xà lam sắc', phi_xa), ('Giao Long trắng', giao_long_trang),
            ('Ly Quy', ly_quy), ('Tham Linh', tham_linh), ('Thạch Nguyên Quy', thach_nguyen), ('Huyền Vũ', huyen_vu), ('cự quy Linh giới', cu_quy), ('cự quy khôi lỗi', quy_khoi_loi), ('Hỏa Thiềm cổ thú', thiem_co)],
      '2': [('Song thủ vụ', song_thu_vu), ('Thanh Cức Điểu', thanh_cuc), ('Lôi Bằng điểu', loi_bang), ('thiên lý ly', ly), ('Hạo Dương Điểu', hao_duong), ('viên thứu', vien_thuu), ('Ô phượng', o_phung), ('Báo Cầm Thú', bao_cam), ('quái điểu hai đầu', hai_dau), ('Cửu Đầu Điểu', cuu_dau), ('Song đầu ưng', song_ung), ('Nhân diện thứu', nhan_dien), ('Ma Yên Điểu', ma_yen), ('Bạch hạc', bach_hac)],
      '1': [('Hỏa Lân thú', hoa_lan), ('Thiên Hổ Thú', thien_ho), ('Tuyết Hống thú', tuyet_hong), ('cự lang', cu_lang), ('Chân linh Kỳ lân', ky_lan), ('ám thú', am_thu), ('Điệp Vĩ Thú', diep_vi),
            ('Hàn Thủy Tê', han_thuy_te), ('Từ Quang Thú', tu_quang), ('mộc viên thú', moc_vien), ('Oán viên thú', oan_vien)]}


# Cỡ: con truyện tả to hơn bình thường thì tăng nhẹ (user chốt 2026-12-25); 1.08 = to, 1.13 = khổng lồ (trăm trượng, mang thành...)
TO = {**dict.fromkeys(('Hỏa Lân thú', 'cự lang', 'ám thú', 'Hàn Thủy Tê', 'mộc viên thú', 'Song thủ vụ', 'viên thứu', 'Song đầu ưng', 'Kim Bối Yêu Lang', 'cự quy Linh giới', 'cự linh hoa'), 1.08),
      **dict.fromkeys(('Từ Quang Thú', 'quái điểu hai đầu', 'Tham Linh', 'Huyền Vũ', 'cự giải'), 1.13), 'Thạch Nguyên Quy': 1.07, 'Cự Tích Dịch': 1.16, **dict.fromkeys(('thi lang', 'Thiên Quỷ', 'Cự thử'), 1.06), 'Thượng Cổ Cự Nhân': 1.13, 'Ngân giáp giác mãng': 1.03}


def phong(f, k):
    return f if k == 1 else (lambda: f'<g transform="scale({k})">{f()}</g>')


LO = {a: [(n, phong(f, TO.get(n, 1))) for n, f in ds] for a, ds in LO.items()}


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
