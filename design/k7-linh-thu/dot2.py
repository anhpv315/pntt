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


def loi_bang():
    """531: bằng thượng cổ, tốc độ trong mười loại nhanh nhất, lôi điện lực mạnh; di hài xương bạc. Bạc tím.
    Mỗi cánh một tia sét mảnh loang ra, chỗ ẩn chỗ hiện, chéo từ trên phải xuống dưới trái; vệt gió dưới cánh."""
    s = G.to(G.doc('06'), {'#A9BBCD': '#8C84C2', '#6F849B': '#4E4592', '#EDF2F7': '#E8E8F2', '#E0A63A': '#F6E04A'})
    # mỗi cánh là MỘT tia sét mảnh loang ra: thân đứt quãng chỗ ẩn chỗ hiện, nhánh mờ hơn; mọi đoạn thon nhọn hai đầu, không chồng nhau (theo góp ý user; TẠM, không bắt chước sang con khác)
    def tia(diem, w, mo):
        tr, ph, n = [], [], len(diem) - 1
        for i, (x, y) in enumerate(diem):
            (x0, y0), (x1, y1) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
            dai = math.hypot(x1 - x0, y1 - y0)
            r = 0 if i in (0, n) else w / 2
            nx, ny = -(y1 - y0) / dai * r, (x1 - x0) / dai * r
            tr.append(f'{x + nx:.1f},{y + ny:.1f}')
            ph.append(f'{x - nx:.1f},{y - ny:.1f}')
        v = 'M' + ' L'.join(tr + ph[-2:0:-1]) + 'Z'
        return f'<g opacity="{mo}"><path d="{v}" fill="#4E4592" stroke="#4E4592" stroke-width="2" stroke-linejoin="miter" stroke-miterlimit="8"/><path d="{v}" fill="#FFE24A" stroke="none"/></g>'
    # chéo từ trên phải xuống dưới trái theo người xem; bộ thứ hai nằm ở cánh lật nên x chạy ngược
    # các đoạn cách nhau xa cho thoáng, mỗi cánh chỉ một thân và hai nhánh (theo góp ý user; TẠM, chưa phải mẫu sét chuẩn)
    bo_tia = ((([(132, -230), (116, -204), (124, -201), (113, -185)], 3.8, 1),
               ([(104, -171), (91, -152), (98, -149), (84, -128)], 4, 1),
               ([(76, -115), (67, -101), (73, -99), (63, -84)], 3.2, 1),
               ([(82, -182), (70, -173), (73, -168), (54, -155)], 2.8, .9),
               ([(139, -180), (131, -163), (137, -160), (127, -139)], 2.8, .9)),
              (([(60, -192), (76, -176), (70, -171), (83, -158)], 3.8, 1),
               ([(93, -147), (106, -134), (100, -129), (115, -114)], 3.8, 1),
               ([(102, -192), (117, -181), (113, -176), (134, -163)], 2.8, .9),
               ([(62, -138), (70, -123), (65, -120), (75, -100)], 2.8, .9)))
    d, trong = G.duong(s, 'M30,-140 C50,-200'), G.duong(s, 'M30,-140 C50,-184')
    el = re.search(r'<path d="' + re.escape(trong) + r'"[^>]*/>', s).group(0)
    k = iter(range(2))        # hai cánh hai bộ tia khác nhau cho hỗn loạn

    def gan(m):
        i = next(k)
        return m.group(0) + G.cat(f'set-loibang{i}', d, ''.join(tia(*q) for q in bo_tia[i]))
    s = re.sub(re.escape(el), gan, s)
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
    mieng = G.p('M-11,55 Q-4,51 0,54 Q4,51 11,55 Q0,65 -11,55Z', '#C8384A', 0)
    ma = G.e(60, 47, 12, 7, '#F2A9A0', 0)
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


def hoa_mang():
    """467:71-73: cự mãng đỏ như lửa dài bốn năm trượng, toàn thân lân phiến đỏ như lửa, dưới đầu bảy tấc có một vòng hoa văn quái dị hình tròn, mắt loé hồng quang như có lửa cháy bên trong."""
    s = thoi(ran('#D23E26', '#F3A56A', '#7A1E14', '#F22A14', v='#8E2214'), '#8E2214',
             lambda x, y: n_(f'M{x - 9} {y - 9}Q{x} {y + 1} {x + 9} {y - 9}M{x + 10} {y + 9}Q{x + 19} {y + 19} {x + 28} {y + 9}', 3, '#8E2214') if x < (114 if y > -60 else 76) else n_(f'M{x - 9} {y - 9}Q{x} {y + 1} {x + 9} {y - 9}', 3, '#8E2214'))
    lua_mat = ''.join(e(q, -4, 9, 13, '#FF9A2E', 0) for q in (-41, 41))      # lửa cháy trong tròng, dưới con ngươi
    s = re.sub(r'(<ellipse cx="-39)', lambda m: lua_mat + m[1], s, count=1)
    vong = e(29, -141, 14, 14, '#8E2214', 0) + e(29, -141, 9.5, 9.5, '#F3A56A', 0) + n_('M29 -150V-132M20 -141H38', 3, '#8E2214') + e(29, -141, 3.6, 3.6, '#8E2214', 0)
    return s + vong


def ngan_giap():
    """171:53-55: rắn cực lớn dài hơn hai mươi trượng, vằn bạc lấp lánh, trên đỉnh đầu một cái sừng lớn màu đen, dữ tợn."""
    s = thoi(ran('#A9B5C3', '#EEF2F6', '#7C8998', '#E8D24A', v='#F6F9FC'), '#F6F9FC',
             lambda x, y: p(f'M{x - 8} {y - 21}Q{x + 20} {y} {x - 8} {y + 21}Q{x + 2} {y} {x - 8} {y - 21}Z', '#F6F9FC', 0)).replace('<path d="M0-62L9-46L0-30L-9-46Z"', '<path opacity="0" d="M0-62L9-46L0-30L-9-46Z"')
    return s + p('M-20 -296C-20 -322 -10 -346 14 -366C10 -342 20 -322 20 -296Q0 -286 -20 -296Z', '#23262E', 3.6) + n_('M-15 -314Q0 -306 16 -314M-9 -332Q2 -326 12 -332', 2.8, '#5E6675')


def giao_(vay, **mau):
    """Giao cuộn đổi màu; nét vảy trên khoanh (#6A768E của Mặc Giao) đổi theo màu thân."""
    return giao(**mau).replace('#6A768E', vay)


def huyet_tuyen():
    """173: chỉ nhắc nội đan, không tả hình; giao đỏ máu theo tên."""
    return giao_('#6A1420', MUC='#A82838', MUC2='#7A1A28', MUC3='#4A0E18', BUNG='#F2C2B0', VAN='#D8586A', LUC='#F2C23A')


def han_giao():
    """465:121, 470: tiểu giao màu trắng lớn chừng mấy trượng, phun bạch quang hàn khí."""
    return giao_('#A9C2D8', MUC='#EEF4F8', MUC2='#C8D6E2', MUC3='#98ABBE', BUNG='#FFFFFF', VAN='#B8CCE0', BOM='#BFE6FA', LUC='#5CC4F0')


def dia_giao():
    """1217: yêu thú cấp thấp, gân màu vàng; không tả hình. Giao nâu đất theo tên."""
    return giao_('#5E4424', MUC='#9A7A4A', MUC2='#6E5230', MUC3='#463018', BUNG='#E6D0A0', VAN='#B8985E', BOM='#6E5230', LUC='#F0A92B')


def phi_xa():
    """1815:413-415: dài ba thước, toàn thân lam óng ánh, sau lưng mọc một đôi cánh bằng băng trong suốt. Gốc cánh khuất sau cổ."""
    c = canh(30, -134, '#DDF4FF', '#9ED4EE', 1.12) + canh(24, -134, '#DDF4FF', '#9ED4EE', 1.12, True)
    return f'<g opacity=".92">{c}</g>' + ran('#3E7ED0', '#CFE6FA', '#234E92', '#F2F8FF')


def giao_long_trang():
    """2242:105: giao long màu trắng dài đến mấy chục trượng. Khung rồng bay, bỏ mây; bờm, bụng cùng tông trắng bạc."""
    s = re.sub(r'<g transform="translate\((?:128,-8|-122,-4)\)[^>]*><path[^>]*/><path[^>]*/></g>', '', G.doc('11'))
    return T(G.to(s, {'#4F7DAE': '#F4F6FA', '#3E6893': '#B8C2D0', '#EFE3C2': '#DCE7F1', '#F0E3BC': '#DCE7F1', '#CBB98A': '#A3B5C8', '#E2B24A': '#AFC1D6', '#F2D27A': '#8FBBE0', '#F0C24A': '#F0C24A'}))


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


def mai_cong(y, w, h, f):
    """Mái cong đầu đao: mép dưới ở y, nửa rộng w, cao h."""
    return G.p(f'M{-w},{y - 5} C{-w * .72:.0f},{y - 3} {-w * .58:.0f},{y - h * .5:.0f} {-w * .46:.0f},{y - h} L{w * .46:.0f},{y - h} C{w * .58:.0f},{y - h * .5:.0f} {w * .72:.0f},{y - 3} {w},{y - 5} C{w * .8:.0f},{y + 5} {-w * .8:.0f},{y + 5} {-w},{y - 5}Z', f, 3.2)


def thanh(c, mai, cua='#2A2420'):
    """Toà thành kiểu thành lâu trên đỉnh mai: tường có lỗ châu mai, cổng vòm, lầu hai tầng mái cong, hai vọng lâu. Chèn TRƯỚC mai để mai che chân thành."""
    s = ''.join(G.p(f'M{q * 58 - 12},-222 L{q * 58 - 12},-246 L{q * 58 + 12},-246 L{q * 58 + 12},-222Z', c, 3.2) + f'<g transform="translate({q * 58},0)">{mai_cong(-246, 21, 15, mai)}</g>' for q in (-1, 1))
    s += G.p('M-20,-222 L-20,-250 L20,-250 L20,-222Z', c, 3.2) + G.p('M-13,-262 L-13,-280 L13,-280 L13,-262Z', c, 3.2)
    s += mai_cong(-248, 38, 18, mai) + mai_cong(-278, 27, 18, mai)
    s += G.p('M-76,-146 L-76,-234 L-64,-234 L-64,-226 L-50,-226 L-50,-234 L-36,-234 L-36,-226 L-22,-226 L-22,-234 L-8,-234 L-8,-226 L8,-226 L8,-234 L22,-234 L22,-226 L36,-226 L36,-234 L50,-234 L50,-226 L64,-226 L64,-234 L76,-234 L76,-146Z', c, 3.4)
    s += G.p('M-11,-184 L-11,-203 C-11,-216 11,-216 11,-203 L11,-184Z', cua, 0)
    return f'<g transform="translate(0,-15)">{s}</g>'


def ly_quy():
    """465:121, 469:93: rùa lớn trong suốt kỳ dị, đôi mắt nhỏ xanh biếc, phun hàn khí. Mai trong: nhìn xuyên thấy thân bên trong."""
    s = rua_({'#8DAF8C': '#CDEBFA', '#7C9A78': '#BFE3F5', '#587A5E': '#A5D5EE', '#D9E6C6': '#EAF6FC', '#E3B23C': '#12A88C'})
    s = s.replace('fill="#A5D5EE"', 'fill="#A5D5EE" fill-opacity=".42"', 1).replace('fill="#BFE3F5"', 'fill="#BFE3F5" fill-opacity=".35"', 1)
    trong = '<g opacity=".62">' + G.p('M-84,-50 C-90,-116 -50,-158 0,-158 C50,-158 90,-116 84,-50Z', '#8CC4E4', 2.4) + G.n_('M0,-156 L0,-120 M-26,-152 C-34,-136 -38,-120 -40,-100 M26,-152 C34,-136 38,-120 40,-100 M-52,-138 C-62,-120 -66,-100 -68,-80 M52,-138 C62,-120 66,-100 68,-80', 2.6, '#5E9CC4') + '</g>'
    s = G.truoc(s, '<path d="' + MAI, trong)
    s = G.truoc(s, VIEN_MAI, G.n_('M-94,-96 C-90,-134 -68,-164 -40,-178', 6, '#FFFFFF'))
    s = s.replace('rx="11" ry="13"', 'rx="7.6" ry="8.6"').replace('rx="2.6" ry="10"', 'rx="2.2" ry="6.4"').replace('<ellipse cx="25.6" cy="-9" rx="3" ry="3.8"', '<ellipse cx="27" cy="-7.4" rx="2.2" ry="2.6"')
    return T(s)


def tham_linh():
    """1218: viễn cổ cự quy, trên lưng là cả toà cự thành (Huyền Vũ Thành) chậm rãi di động trên biển."""
    s = rua_({'#8DAF8C': '#6F8A72', '#7C9A78': '#4F6A56', '#587A5E': '#34503C'})
    return T(G.truoc(s, '<path d="' + MAI, thanh('#B5AA94', '#5A6A7A')))


def voi(x, y, r, dai, cong_, w=8.5, f='#9A78C8', g='#E6D6F4'):
    """Xúc tu kiểu vòi bạch tuộc: gốc to thon dần, đầu cuộn, giác mút ở mặt trong. r = hướng mọc (độ), cong_ = chiều cuộn (+1 phải, -1 trái)."""
    P, a, q = [(0, 0)], 0, 26
    for i in range(q):
        u = i / q
        a += cong_ * (-.055 if u < .35 else .02 + .42 * max(0, u - .45))
        P.append((P[-1][0] + dai / q * math.sin(a), P[-1][1] - dai / q * math.cos(a)))
    R_ = [w * (1 - i / q) ** .8 + 1.4 for i in range(q + 1)]
    N = []
    for i in range(q + 1):
        A, C = P[max(0, i - 1)], P[min(q, i + 1)]
        d = math.hypot(C[0] - A[0], C[1] - A[1])
        N.append((-(C[1] - A[1]) / d, (C[0] - A[0]) / d))
    ben = lambda k: [(P[i][0] + k * N[i][0] * R_[i], P[i][1] + k * N[i][1] * R_[i]) for i in range(q + 1)]
    d = 'M' + 'L'.join(f'{a_:.1f},{b_:.1f} ' for a_, b_ in ben(1) + ben(-1)[::-1]) + 'Z'
    s = G.p(d, f, 3.2) + ''.join(G.e(P[i][0] + cong_ * N[i][0] * R_[i] * .35, P[i][1] + cong_ * N[i][1] * R_[i] * .35, R_[i] * .36, R_[i] * .36, g, 0) for i in range(5, 20, 3))
    return G.dat(x, y, 1, s, r)


def thach_nguyen():
    """1685:33: cự thú như rùa biển thật lớn, trên lưng mọc hơn mười xúc tu như vòi bạch tuộc; 1686: phun cột sáng lam. 11 vòi mọc từ sống mai; chân là vây bơi."""
    s = rua_({'#8DAF8C': '#4F8A9A', '#7C9A78': '#34687A', '#587A5E': '#1F4A5A', '#D9E6C6': '#BFE0E6'})
    s = G.bo(s, 'M72,1 L72,-6')
    vay_ = 'M46,-50 C86,-62 134,-44 158,-8 C162,2 150,6 138,2 C112,-8 86,-10 62,-8 C54,-20 50,-30 46,-50Z'
    s = s.replace(G.duong(s, CHAN_RUA), vay_)
    s = cat2(s, 'M46,-50 C86', 'vay-boi', ''.join(G.e(x, y, a, b_, '#34687A', 0) for x, y, a, b_ in ((96, -26, 9, 6), (118, -18, 8, 5), (136, -8, 6, 4), (80, -20, 6, 4))))
    xt = ''.join(voi(*tren_mai(g), d, c) for g, d, c in ((-88, 74, -1), (88, 74, 1), (-52, 92, -1), (52, 92, 1), (-18, 104, -1), (18, 104, 1), (-70, 90, -1), (70, 90, 1), (-35, 122, -1), (35, 122, 1), (0, 134, 1)))
    return T(G.truoc(s, '<path d="' + MAI, xt))


def huyen_vu():
    """1727:63-69, 137: như một mảnh lục địa đen khô hạn đầy rãnh sâu, trên lưng toà thành đen; đầu dữ tợn mọc mười mấy sừng cong nhọn, cổ phủ kín vảy đen.
    12 sừng mọc trên đỉnh đầu: hàng sau 8 chiếc dài, hàng trước 4 chiếc ngắn, không chạm lông mày; cổ vảy đen lộ quanh cằm."""
    s = rua_({'#8DAF8C': '#5A6876', '#7C9A78': '#2E3844', '#587A5E': '#1E2630', '#D9E6C6': '#6A7684', '#E3B23C': '#E8C040'})
    s = G.truoc(s, '<path d="' + MAI, thanh('#3E4250', '#23252E', '#101114'))
    sg = lambda x, y, k, r: ''.join(G.dat(q * x, y, 1, G.dat(0, 0, 1, f'<g transform="scale({q * k},{k})">' + G.p('M-7,2 C-7,-14 0,-30 16,-42 C11,-28 9,-14 7,2Z', '#D6CDB4', 2.8 / k) + '</g>'), q * r) for q in (-1, 1))
    co = 'M-60,-6 C-62,-34 62,-34 60,-6 C62,26 34,49 0,49 C-34,49 -62,26 -60,-6Z'
    vay_ = ''.join(G.n_(f'M{x - 7},{y} Q{x},{y + 9} {x + 7},{y}', 2.4, '#5C6878') for j, y in enumerate(range(-22, 50, 9)) for x in range(-63 + 7 * (j % 2), 70, 14))
    truoc_ = G.p(co, '#171C24', 3) + G.cat('co-huyen-vu', co, vay_, 3) + sg(9, -42, .95, -6) + sg(24, -38, .92, 8) + sg(38, -27, .8, 26) + sg(47, -12, .62, 48)
    s = s.replace(DAU_RUA, DAU_RUA + truoc_, 1)
    dau = 'M-48,-2 C-50,-34'
    i = s.index(dau)
    s = s[:i] + G.sau(s[i:], dau, sg(7, -34, .4, 0) + sg(21, -32, .36, 10))
    return T(s)


def cu_quy():
    """1210:45-47: cự quy kéo hàng của thương đội, cao bốn năm trượng, bề ngang bảy tám trượng; trên lưng có thùng xe bằng gỗ xanh, phía trước là chỗ ngồi của phu xe. Màu rùa tự chọn."""
    s = rua_({'#8DAF8C': '#B89A4A', '#7C9A78': '#8A6E2E', '#587A5E': '#5E4818'})
    go, dam = '#5E9E86', '#3C7562'
    xe = G.p('M-54,-168 L-54,-252 L54,-252 L54,-168Z', go, 3.4) + G.n_('M-54,-232 L54,-232 M-54,-212 L54,-212', 2.6, dam)
    xe += G.p('M-17,-168 L-17,-242 L17,-242 L17,-168Z', dam, 3) + G.e(10, -214, 2.6, 2.6, '#E8D08A', 0)
    xe += ''.join(G.p(f'M{x},-240 L{x},-220 L{x + 18},-220 L{x + 18},-240Z', '#F0E2B8', 3) for x in (-44, 26)) + mai_cong(-250, 74, 24, dam)
    ghe = G.p('M-30,-186 L-30,-204 L-22,-204 L-22,-186Z M22,-186 L22,-204 L30,-204 L30,-186Z', dam, 3) + G.p('M-38,-206 L38,-206 L38,-196 L-38,-196Z', go, 3.2)
    s = G.truoc(s, '<path d="' + MAI, xe)
    return T(G.truoc(s, VIEN_MAI, ghe))


def quy_khoi_loi():
    """784:107-109: rùa lớn cao ba trượng, linh quang lấp lóe; trên mai mọc băng trùy dài sắc nhọn tỏa hàn khí; 814-816: phun quang trụ lam. Kim loại lam, đinh tán, khớp nối, mắt sáng lam."""
    s = rua_({'#8DAF8C': '#9AB0C4', '#7C9A78': '#6E8CA8', '#587A5E': '#4E6A86', '#D9E6C6': '#C8D4E0', '#E3B23C': '#5AD0FF'})
    dinh = ''.join(G.e(x, y, 4, 4, '#DDE6EE', 2) for x, y in ((-30, -180), (30, -180), (48, -146), (-48, -146), (30, -112), (-30, -112), (88, -150), (-88, -150), (106, -82), (-106, -82)))
    dinh += ''.join(G.e(x, -56 + abs(x) * .04, 3.4, 3.4, '#6E8CA8', 1.8) for x in (-90, -54, -18, 18, 54, 90))
    s = G.truoc(s, DAU_RUA, dinh)
    trui = lambda x, y, r, h: G.dat(x, y, 1, G.p(f'M-10,8 L0,{-h} L10,8Z', '#D6F2FF', 3.2) + G.p(f'M1,6 L0,{-h + 10} L8,6Z', '#8CCFF0', 0), r)
    s = G.truoc(s, '<path d="' + MAI, ''.join(trui(*tren_mai(g), h) for g, h in ((-84, 36), (84, 36), (-56, 46), (56, 46), (-28, 54), (28, 54), (0, 62))))
    s = cat2(s, 'M44,-50', 'khop-quy', G.n_('M40,-16 L110,-16', 3, '#4E6A86'))
    dd = G.duong(s, 'M-48,-2 C-50,-34')
    s = G.sau(s, 'M-48,-2 C-50,-34', G.cat('tam-dau-quy', dd, G.n_('M-34,-46 C-40,-20 -40,10 -30,40 M34,-46 C40,-20 40,10 30,40', 2.6, '#4E6A86') + ''.join(G.e(q, -30, 2.6, 2.6, '#DDE6EE', 1.6) for q in (-40, 40))))
    return T(s)


def thiem_co():
    """784:19-21, 113: như cóc khổng lồ, da toàn thân đỏ như lửa, đôi mắt xanh lục; mỗi khi hít thở trên thân hiện một đám mây màu hồng. Mây toả hai bên thân, gốc khuất sau lưng; đốm vàng của khung."""
    s = G.doc('13')
    m = ((-172, -28, 20), (-146, -58, 27), (-112, -84, 30), (-128, -22, 24), (-112, -48, 28), (112, -48, 28), (172, -26, 19), (150, -52, 25), (118, -84, 32), (128, -22, 24), (154, -88, 18))
    may = ''.join(G.e(x, y, r, r, '#F6A9BC', 3.6) for x, y, r in m) + ''.join(G.e(x, y, r - 1.8, r - 1.8, '#F6A9BC', 0) for x, y, r in m)
    may += G.n_('M-160,-62 C-156,-74 -140,-74 -136,-62 M-180,-26 C-178,-36 -166,-36 -162,-26 M134,-50 C138,-62 154,-62 158,-50 M160,-22 C162,-32 174,-32 176,-22', 3, '#DE7F98')
    i = s.index('/>') + 2          # sau bóng đổ
    return T(s[:i] + may + s[i:])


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


# Cỡ: con truyện tả to hơn bình thường thì tăng nhẹ (user chốt 2026-12-25); 1.08 = to, 1.13 = khổng lồ (trăm trượng, mang thành...)
TO = {**dict.fromkeys(('Hỏa Lân thú', 'cự lang', 'ám thú', 'Hàn Thủy Tê', 'mộc viên thú', 'Song thủ vụ', 'viên thứu', 'Song đầu ưng', 'Bọ ngựa', 'cự quy Linh giới', 'cự linh hoa'), 1.08),
      **dict.fromkeys(('Từ Quang Thú', 'quái điểu hai đầu', 'Tham Linh', 'Thạch Nguyên Quy', 'Huyền Vũ', 'cự giải'), 1.13), 'Cự Tích Dịch': 1.06, 'Giao Long trắng': 1.28, 'Ngân giáp giác mãng': 1.03}   # Tích Dịch: lưỡi đã sát mép khung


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
