"""Vẽ lại 5 con đợt 1 theo mẫu user đã chốt ở đợt 2 (G-135): lang() cho Minh Lôi Thú, Toan Lang Thú, Ám thú vương; lan() cho Mặc kỳ lân, Báo Lân Thú.
Số trong docstring là seq chương gốc. Bản cũ vẫn ở dot1.py, bao_lan_b.py cho tới khi user duyệt.
  python3 -B dot1_lai.py                 -> dot1-lai.svg/png (5 con)
  python3 -B dot1_lai.py soi <thư mục>   -> chụp riêng từng con gấp đôi"""
import math
import re
import sys

import dot2 as d
import ghep as G

THAN = d.THAN01
SAU_THAN = 'M116,-114'      # nếp đùi: phần tử ngay sau thân; chèn sau nó để phủ lên viền cat() kẻ lại


# thân mập, chân thô: cùng đường thân khung 01, nới bề ngang chân và hạ bụng
THAN_THO = ('M-40,-128C-62,-122 -74,-106 -73,-88C-72,-60 -71,-36 -69,-14C-69,-4 -61,0 -52,0L-30,0C-20,0 -16,-4 -16,-12C-15,-28 -15,-36 -13,-43C-6,-39 6,-39 13,-43C15,-36 16,-28 16,-12C16,-4 20,0 30,0L52,0C61,0 69,-4 69,-14'
            'C70,-30 70,-38 71,-46C84,-44 94,-46 102,-54C106,-59 108,-56 108,-50C108,-42 108,-36 108,-28C108,-21 112,-18 120,-18L142,-18C150,-18 155,-21 156,-28C159,-56 165,-82 166,-102C167,-130 158,-152 140,-166'
            'C144,-172 149,-180 152,-192C158,-212 152,-236 142,-250C138,-240 134,-230 133,-220C133,-198 128,-180 118,-168C100,-166 72,-160 48,-140L-40,-128Z')


def soi_nen(than, toi, yem, mat, tai='#2B2729', con=.8):
    s = G.to(G.doc('01'), {'#F0B72F': than, '#B9822A': toi, '#FFE08A': yem, '#D3DBE6': mat, '#2B2729': tai})
    return d.mat_tron(d.dau_soi(s, yem, tai), mat, con)


def tren_dau(s, x):
    """Chèn lên trên cùng của đầu (sừng không bị nét mặt đè)."""
    i = s.rindex('</g></g>')
    return s[:i] + x + s[i:]


# ---------- Minh Lôi Thú ----------
SET, SET_VIEN = '#F6F9FF', '#4F74C8'


def dai_set(diem, w, goc_day=False):
    """Đường bao một tia gấp khúc thon nhọn; goc_day: đầu gốc giữ bề dày (nhánh mọc ra từ tia lớn)."""
    n = len(diem) - 1
    ph = []
    for (x0, y0), (x1, y1) in zip(diem, diem[1:]):
        l = math.hypot(x1 - x0, y1 - y0)
        ph.append((-(y1 - y0) / l, (x1 - x0) / l))
    a, b = [], []
    for i, (x, y) in enumerate(diem):
        r = w / 2 * ((1 - i / n) if goc_day else min(1, 2.2 * i / n, 2.2 * (1 - i / n)))
        (ax, ay), (bx, by) = ph[max(i - 1, 0)], ph[min(i, n - 1)]
        mx, my = ax + bx, ay + by
        l = math.hypot(mx, my) or 1
        mx, my = mx / l, my / l
        r *= min(1.7, 1 / max(.3, mx * ax + my * ay))      # giữ đều bề dày ở chỗ gấp
        a.append(f'{x + mx * r:.1f},{y + my * r:.1f}')
        b.append(f'{x - mx * r:.1f},{y - my * r:.1f}')
    return 'M' + ' L'.join(a + b[::-1]) + 'Z'


def set_nhanh(than_, nhanh, soi, w=6.4, ruot=SET, vien=SET_VIEN):
    """Tia lớn quấn chéo quanh chân có nhánh rẽ, thêm một sợi mảnh. Viền vẽ trước, ruột vẽ sau để nhánh liền khối với tia."""
    v = [dai_set(than_, w)] + [dai_set(q, 4.6, True) for q in nhanh] + ([dai_set(soi, 3.2)] if soi else [])
    return ''.join(f'<path d="{q}" fill="{vien}" stroke="{vien}" stroke-width="4.4" stroke-linejoin="round"/>' for q in v) + ''.join(f'<path d="{q}" fill="{ruot}"/>' for q in v)


# user 2026-12-25: kiểu 1 (quấn chéo), tia lớn rẽ nhánh một chút; mỗi chân một dáng; chân khuất không có sét
SET_CHAN = (
    ([(-80, -33), (-64, -21), (-56, -31), (-39, -17), (-33, -25), (-19, -11), (-4, -18)],
     [[(-56, -31), (-53, -41), (-47, -40), (-44, -52)], [(-33, -25), (-26, -33), (-21, -31), (-11, -41)]],
     [(-75, -9), (-61, -6), (-57, -11), (-43, -5)]),
    ([(5, -13), (20, -20), (25, -12), (41, -26), (47, -18), (62, -36), (67, -30), (83, -46)],
     [[(41, -26), (36, -35), (41, -38), (34, -50)], [(67, -30), (75, -24), (74, -19), (86, -13)]],
     [(28, -5), (42, -9), (46, -4), (61, -8)]),
    ([(106, -57), (120, -45), (126, -54), (139, -37), (144, -45), (155, -33), (171, -39)],
     [[(144, -45), (151, -53), (156, -52), (166, -65)]],
     [(124, -24), (138, -28), (142, -23), (159, -27)]))


def minh_loi():
    """1427:121 giống sói lớn, lưng trải vảy, một sừng bạc, mắt vàng óng, tứ chi thô to có hồ quang bạc quấn quanh.
    User 2026-12-25: một tia lớn quấn chéo quanh chân, có nhánh rẽ nhỏ; mỗi chân một dáng; chân khuất không cần sét."""
    than, toi, yem = '#6C7894', '#47506A', '#C9D1E0'
    s = soi_nen(than, toi, yem, '#F5C22F')
    s = s.replace(G.duong(s, THAN), THAN_THO)      # tứ chi thô to
    # vảy chỉ ở lưng: mảng sẫm mép răng vảy, cắt theo thân
    v, mang = '', ''
    for i, y in enumerate(range(-172, -104, 14)):
        for x in range(30 + (11 if i % 2 else 0), 176, 22):
            q = f'M{x - 11},{y} C{x - 11},{y + 14} {x + 11},{y + 14} {x + 11},{y}'
            mang += G.p(q + f' L{x + 11},{y - 16} L{x - 11},{y - 16}Z', toi, 0)
            v += q + ' '
    s = G.sau(s, THAN, G.cat('vay-minhloi', G.duong(s, THAN), mang + G.n_(v, 2.6, '#A9B6D2')))
    tren = ''.join(set_nhanh(*q) for q in SET_CHAN)
    s = G.sau(s, SAU_THAN, d.duoi_bong(than, toi))
    s = G.truoc(s, d.DAU01, tren)
    s = d.lang(s, than, yem)
    sung = G.p('M-14,-212 C-13,-244 -7,-274 3,-300 C11,-274 14,-244 14,-212 C8,-204 -8,-204 -14,-212Z', '#E6EBF2') + G.n_('M-9,-232 Q1,-227 10,-235 M-6,-254 Q2,-250 8,-256 M-2,-274 Q2,-271 6,-275', 2.6, '#8E9BB0')
    return d.T(tren_dau(s, sung), 1.04)


# ---------- Toan Lang Thú ----------
def toan_lang():
    """1208:103 cự lang màu xanh, một sừng dài đen nhánh dựng đứng trên đỉnh đầu, giáp dày từ eo lưng đến tứ chi, cao chừng hai trượng, dữ tợn.
    User 2026-12-25: giáp kín toàn thân, chỉ chừa mặt, râu, bàn chân và đuôi; sừng ngắn hơn chút."""
    than, toi, yem = '#3E93A0', '#285F6B', '#CDE7E4'
    thep, ria, sam = '#8D97A5', '#C6CED8', '#5C6674'
    s = soi_nen(than, toi, yem, '#E8D24A')
    dt = G.duong(s, THAN)

    def tam(ten, duong_, dai=11, f=thep, r=ria):      # tấm giáp có nẹp viền phẳng ôm mép
        return G.cat(f'tl-{ten}', duong_, f'<path d="{duong_}" fill="{f}" stroke="{r}" stroke-width="{dai}"/>')

    def dinh(*q):
        return ''.join(G.e(x, y, 2.6, 2.6, sam, 0) for x, y in q)

    def vong_co(x, y, w, f=thep, r=ria):      # vành cổ chân: dày, nhô ra khỏi chân, mép dưới sát bàn chân
        d_ = f'M{x - w},{y - 11} Q{x},{y - 6} {x + w},{y - 11} Q{x + w + 4},{y - 5} {x + w + 1},{y + 1} Q{x},{y + 6} {x - w - 1},{y + 1} Q{x - w - 4},{y - 5} {x - w},{y - 11}Z'
        return G.p(d_, r, 3.4)
    doi = lambda a: a + G.lat(a)
    # nền thép, rồi các phiến sườn xếp chồng: phiến trước đè phiến sau
    g = f'<path d="{dt}" fill="{thep}"/>'
    for n, x in enumerate((134, 112, 90)):
        g += tam(f'suon{n}', f'M-90,-210 L{x - 6},-210 C{x + 3},-150 {x + 2},-100 {x - 8},-30 L{x - 8},20 L-90,20Z')
    # đùi sau: tấm đùi tròn đè lên ống chân
    g += G.p('M114.5,-76 L176,-76 L176,-20 L114.5,-20Z', thep, 0) + G.n_('M112,-46 Q132,-39 152,-46', 3.2, sam)
    g += tam('dui', 'M108,-62 C98,-90 102,-124 130,-135 C148,-140 168,-132 184,-118 L184,-64 C160,-52 130,-50 108,-62Z')
    g += dinh((122, -80), (122, -104), (138, -119))
    # giáp ngực có gân giữa, tấm bụng dưới, hai tấm vai phủ đầu chân trước
    g += tam('nguc', 'M-60,-130 L60,-130 C58,-92 40,-66 0,-55 C-40,-66 -58,-92 -60,-130Z') + G.n_('M0,-100 L0,-61', 3.2, sam)
    # ống chân trước: hai đốt chồng nhau
    chan = G.n_('M16,-31 Q42,-24 68,-31', 3.2, sam)
    vai = tam('vai', 'M36,-128 C24,-108 18,-78 22,-58 C36,-46 56,-46 74,-58 C82,-84 80,-112 70,-128Z')
    g += doi(chan + vai + dinh((36, -66), (56, -66)))
    # bàn chân để lộ lông, dưới vành cổ chân
    g += doi(G.p('M10,-16 L80,-16 L80,4 L10,4Z', than, 0)) + G.p('M112,-32 L156,-32 L156,-10 L112,-10Z', than, 0)
    s = G.sau(s, THAN, G.cat('giap-toanlang', dt, g) + doi(vong_co(41.5, -18, 20)) + vong_co(131.8, -33, 18.5))
    # chân sau phía xa: cùng giáp, sắc tối hơn
    xa = G.duong(s, 'M90,-92')
    s = G.sau(s, 'M90,-92', G.cat('giap-toanlang-xa', xa, G.p('M80,-100 L130,-100 L130,-40 L80,-40Z', sam, 0)) + vong_co(106.5, -41, 16.5, r='#8D97A5'))
    # nếp đùi của khung nằm dưới tấm giáp đùi; mép giáp ôm gốc đuôi
    s = G.sau(s, SAU_THAN, d.duoi_bong(than, toi) + G.n_('M118,-169 C126,-163 134,-163 141,-166', 3.6))
    s = G.bo(s, SAU_THAN)
    s = d.lang(s, than, yem)
    sung = G.p('M-14,-212 C-14,-244 -8,-276 2,-306 C11,-276 15,-244 14,-212 C8,-204 -8,-204 -14,-212Z', '#23262E') + G.n_('M-8,-233 Q1,-228 9,-236 M-6,-255 Q2,-251 8,-258 M-2,-276 Q2,-273 6,-278', 2.6, '#5A6070')
    return d.T(tren_dau(s, sung), 1.08)


# ---------- Ám thú vương ----------
def am_vuong():
    """1619:81, 1664:11, 1676:55 kim sắc cự lang, lông vàng, cả người kim quang chói mắt, hai mắt đen như mực. Lớn hơn ám thú thường."""
    than, toi, yem = '#DE8F36', '#9A581C', '#FBE2B4'      # vàng cam, vàng bò (user 2026-12-25)
    s = soi_nen(than, toi, yem, '#1B1D22', '#4A3312', .01)
    s = G.sau(s, SAU_THAN, d.duoi_bong(than, toi))
    s = d.T(d.lang(s, than, yem), 1.08)
    return '<g stroke-linejoin="round">' + d.quang(s, '#FFD84A', ((46, .2), (28, .32), (13, .55))) + '</g>' + s


# ---------- Mặc kỳ lân ----------
def mac_lan():
    """1560:81 tối đen như mực; 1561:3 toàn thân ô quang; 1573:95 bốn chân to thô, thân mập mạp cao lớn; 1275 có lân phiến, thủy thuộc tính."""
    s = d.lan('#3C404C', '#25272F', '#A3ACBC', '#566A8C', '#7F95B8', '#B4BCCA', '#F0A21E', '#626A7E', co_lua=False)
    cu = G.duong(s, THAN)
    s = s.replace(cu, THAN_THO)
    s = re.sub(r'<path d="[^"]*" fill="#3A3E48"[^>]*/>', '', s)
    mong = ''.join(G.p(f'M{x - w},{y - 15} L{x + w},{y - 15} C{x + w + 4},{y - 6} {x + w + 2},{y} {x + w - 5},{y} L{x - w + 5},{y} C{x - w - 2},{y} {x - w - 4},{y - 6} {x - w},{y - 15}Z', '#7D8799', 3.2) for x, y, w in ((86.5, -28, 15), (-42.5, 0, 26), (42.5, 0, 26), (132, -18, 23)))
    s = G.truoc(s, d.DAU01, mong)
    return f'<g transform="scale(1.08)">{s}</g>'


# ---------- Báo Lân Thú ----------
def bao_lan():
    """1690:17-23 như con báo, lông vàng rực rỡ; khi lớn: nanh lộ, hoa văn đen tuyền trên người, đôi sừng bạc dài vài tấc.
    User chốt 2026-12-24 (giữ): đốm và vằn chân nâu nhạt, dẹt, nghiêng theo chiều lông. Có lông nên không vảy, chân báo không guốc."""
    VANG, KEM, NAU, BAC, DOM = '#F2BC38', '#FBE7B2', '#4A3420', '#DDE3EA', '#A87A38'
    s = d.lan(VANG, '#B9822A', KEM, KEM, '#FFF4D6', BAC, BAC, DOM, co_lua=False)
    dom = ''.join(f'<g transform="translate({x},{y}) rotate({g})">{G.e(0, 0, r, r * .58, DOM, 0)}</g>' for x, y, r, g in (
        (108, -150, 7.5, 24), (134, -146, 7, 38), (92, -128, 7.5, 20), (120, -128, 7, 30), (146, -122, 6.5, 50), (100, -104, 7.5, 18), (132, -100, 7, 34), (80, -84, 7, 14), (108, -80, 7, 18),
        (138, -178, 5.5, -60), (145, -202, 5.5, -80), (-52, -80, 6, 60), (-44, -60, 6, 40), (52, -78, 6.5, 20)))
    van = ''.join(G.p(q, DOM, 0) for q in ('M-68,-42 Q-50,-42 -40,-36 Q-50,-32 -68,-32Z', 'M-68,-25 Q-52,-25 -43,-20 Q-52,-16 -68,-16Z', 'M68,-42 Q50,-42 40,-36 Q50,-32 68,-32Z', 'M68,-25 Q52,-25 43,-20 Q52,-16 68,-16Z',
                                           'M162,-76 Q144,-76 133,-70 Q144,-66 162,-65Z', 'M162,-56 Q142,-56 131,-50 Q142,-46 162,-45Z'))
    s = re.sub(r'(<g clip-path="url\(#vay-F2BC38\)">).*?</g>', lambda m: m[1] + dom + van + '</g>', s, count=1, flags=re.S)
    s = re.sub(r'<path d="[^"]*" fill="#3A3E48"[^>]*/>', '', s)                                     # bỏ guốc
    # trán: ba vệt đen thay hình thoi; lông mày, mũi, chóp đuôi nâu sẫm
    vet = G.p('M0,-227 C6,-227 7,-218 5,-209 C4,-202 2,-197 0,-194 C-2,-197 -4,-202 -5,-209 C-7,-218 -6,-227 0,-227Z', NAU, 0)
    ben = G.p('M19,-224 C25,-223 25,-215 22,-209 C19,-203 15,-200 12,-198 C11,-204 12,-210 13,-215 C14,-220 16,-224 19,-224Z', NAU, 0)
    s = G.sau(s, 'M0,-226 L10', vet + ben + G.lat(ben))
    s = G.bo(s, 'M0,-226 L10')
    for moc in ('M14,-181', 'M-13,-142', 'M133,-232'):
        s = re.sub(r'(d="' + re.escape(moc) + r'[^"]*" fill=")[^"]*', lambda m: m[1] + NAU, s)
    # sừng ngắn (vài tấc) hơn mẫu lân, thu quanh chân sừng; vạch sừng xám bạc
    sung = G.p('M22,-218 C24,-248 34,-274 54,-288 C62,-268 60,-240 52,-214Z', BAC)
    sung_day = sung.replace('stroke-width="3.6"', 'stroke-width="4.7"')      # bù nét vì thu nhỏ
    vach = lambda f: G.n_('M29,-244 L55,-250 M36,-262 L57,-267', 2.6, f)
    s = s.replace(sung + vach('#B9822A'), f'<g transform="translate(37,-212) scale(.76) translate(-37,212)">{sung_day}{vach("#9AA6B8")}</g>')
    assert s.count('scale(.76)') == 2
    return s


DS = [('Minh Lôi Thú', minh_loi), ('Toan Lang Thú', toan_lang), ('Ám thú vương', am_vuong), ('Mặc kỳ lân', mac_lan), ('Báo Lân Thú', bao_lan)]

if __name__ == '__main__':
    if sys.argv[1:2] == ['soi']:
        G.soi(sys.argv[2], DS)
        sys.exit()
    G.bang(d.t.D, 'dot1-lai', DS, 3)
