"""Hàm chung đợt F (lô 4-32 đến 4-43): dáng người, quỷ, bộ xương, khôi lỗi thú. `from thu7 import *` có cả thu6 đến bo4 và HV."""
import hoa_van_co as HV
from thu6 import *

VD, K_ = d.VD, d.DAU_K
BAC = dict(sam='#3A3A36', dam='#66645A', vua='#858274', sang='#A8A493', vien='#C0A15C')      # đồng sỉn ngả bạc


# ---------- đầu người ma, quỷ (toạ độ bán kính 100) ----------
def toc_xoa(mau):
    """Tóc dài xõa: (lớp sau, mái)."""
    return (G.p('M-98,-20 C-116,60 -112,140 -92,190 L-74,166 L-58,196 L-46,150 L46,150 L58,196 L74,166 L92,190 C112,140 116,60 98,-20Z', mau, VD),
            G.p('M-94,46 C-112,10 -112,-20 -104,-44 C-94,-94 -52,-120 0,-120 C52,-120 94,-94 104,-44 C112,-20 112,10 94,46 C84,20 82,-6 72,-26 C46,-34 16,-52 0,-80 C-16,-52 -46,-34 -72,-26 C-82,-6 -84,20 -94,46Z', mau, VD))


def toc_ru(mau):
    """Tóc rối dựng: (lớp sau, mái)."""
    return (G.p('M-90,30 L-128,36 L-104,2 L-138,-18 L-108,-38 L-130,-72 L-94,-76 L-98,-116 L-60,-104 L-48,-142 L-18,-116 L6,-150 L24,-116 L58,-138 L64,-102 L102,-112 L96,-74 L132,-66 L108,-34 L138,-12 L104,6 L126,40 L90,30Z', mau, VD),
            G.p('M-92,10 C-106,-60 -58,-108 0,-108 C58,-108 106,-60 92,10 L78,-30 L58,-14 L42,-52 L18,-26 L0,-60 L-18,-26 L-42,-52 L-58,-14 L-78,-30Z', mau, VD))


def hai_sung(f, S='#8A7A5A', k=1.0):
    """Đôi sừng cong nhọn, chân tròn trên trán."""
    x = G.p('M30,-78 C32,-118 62,-132 72,-172 C94,-132 92,-88 66,-56 C54,-48 32,-58 30,-78Z', f, VD) + G.n_('M36,-94 Q54,-88 74,-96 M52,-122 Q66,-116 82,-124', 4, S)
    return G.dat(0, 0, k, x + G.lat(x))


def mot_sung(f, S='#8A7A5A', h=88):
    x = f'M-17,-82 C-16,-118 -6,-{100 + h * .5:.0f} 10,-{84 + h} C14,-{100 + h * .5:.0f} 22,-110 17,-82 C12,-70 -12,-70 -17,-82Z'
    return G.p(x, f, VD) + G.n_('M-14,-98 Q2,-90 17,-100 M-9,-120 Q5,-114 16,-121', 4, S)


def dau_quy(da, mat, *, toc=None, sung='', rang_='#F2EBD8', mieng=True, khau=None, them='', tai=True, sau='', y=-222, khau_o=(52, -44)):
    """Đầu quỷ khung mặt người: mắt xếch có tròng, miệng răng nhọn. toc: (sau, mái)."""
    m = d.mat_ng(mat, lom='#1C1620') + (d.rang(44, 46, 32, rang_) if mieng else G.n_('M-18,60 Q0,52 18,60', 5)) + G.n_('M-6,34 Q0,39 6,34', 4)
    if khau:
        m += d.vet_khau(*khau_o, .85, 42, khau)
    a, b = toc or ('', '')
    return d.dau_nguoi(da, m + them + b + sung, tai=tai, sau=sau + a, y=y)


def so_nguoi(x='#EDE9DC', mat='#FF2A38', toi='#2A1418', lo='#FFD0C8', them='', k=K_, y=-222):
    """Đầu lâu (bán kính 100)."""
    so = G.p('M-78,-20 C-78,-72 -44,-98 0,-98 C44,-98 78,-72 78,-20 C78,14 62,28 46,38 L38,72 Q0,88 -38,72 L-46,38 C-62,28 -78,14 -78,-20Z', x, VD)
    so += d.doi_(G.p('M10,4 C14,-22 52,-26 58,-2 C56,24 20,28 10,4Z', toi, 0) + G.e(35, 0, 9, 9, mat, 0) + G.e(35, 0, 3.4, 3.4, lo, 0)) + G.p('M0,20 L-7,36 L7,36Z', toi, 0) + G.n_('M-30,54 Q0,62 30,54 M-18,48 L-18,66 M-6,50 L-6,69 M6,50 L6,69 M18,48 L18,66', 3.8)
    return G.dat(0, y, k, so + them)


def than_xuong(x='#EDE9DC', vuot='#EDE9DC', cam=''):
    """Thân bộ xương người (đầu vẽ riêng); cam: vật cầm tay phải, tâm (84,-66)."""
    ong_ = lambda q, w: d.ong(q, w, x)
    s = d.doi_(ong_('M17,-64 L21,-38', 9) + ong_('M21,-34 L22,-8', 8) + G.e(21, -36, 8, 7, x, 3.4) + G.p('M14,-8 L34,-8 C42,-4 42,2 38,3 L14,3Z', x, 3.4))
    s += ong_('M0,-164 L0,-74', 9) + d.doi_(''.join(G.n_(q, 13) + G.n_(q, 6.6, x) for q in ('M4,-146 C26,-152 42,-142 40,-130', 'M4,-128 C24,-134 38,-124 34,-112', 'M4,-110 C18,-116 30,-108 26,-98')))
    s += G.p('M-32,-84 C-18,-78 18,-78 32,-84 C36,-66 22,-54 10,-58 Q0,-66 -10,-58 C-22,-54 -36,-66 -32,-84Z', x, 3.6)
    tay = ong_('M4,-152 C40,-154 62,-138 68,-112', 8) + ong_('M70,-104 C78,-94 80,-84 82,-74', 7) + G.e(69, -108, 7.4, 7.4, x, 3.4)
    ngon = ''.join(G.p(f'M{84 + q * 7 - 3.4},-66 L{84 + q * 11},-38 L{84 + q * 7 + 3.4},-66Z', vuot, 2.6) for q in (-1, 0, 1))
    ban = G.e(84, -68, 11, 9, x, 3.4)
    return d.bong(84) + s + G.lat(tay + ngon + ban) + tay + ((cam + G.e(84, -66, 12, 12, x, 3.4) + G.n_('M74,-70 L84,-70 M74,-64 L84,-64', 2.6)) if cam else ngon + ban)


def bo_xuong(x='#EDE9DC', mat='#FF2A38', *, cam='', vuot=None, them_dau='', toi='#2A1418', lo='#FFD0C8'):
    return d.T(than_xuong(x, vuot or x, cam) + so_nguoi(x, mat, toi, lo, them_dau))


# ---------- vật cầm tay phải (84,-66) ----------
def dinh_ba(can='#4A4038', sat='#AEB6C0'):
    return d.gay(84, -4, 84, -236, 7, can) + G.dat(84, -236, 1, lien_khoi(['M-6,8 L-5,-46 L0,-62 L5,-46 L6,8Z', 'M-28,-44 L-20,-16 L20,-16 L28,-44 C34,-18 26,2 0,2 C-26,2 -34,-18 -28,-44Z'], sat, 3.2))


def chuy_gai(can='#4A3426', sat='#6E727C'):
    """Lang nha bổng: cán gỗ, đầu bầu dài có răng sói."""
    gai = ''.join(p(f'M{x},{y - 5} L{x + k * 15},{y} L{x},{y + 5}Z', '#D8DCE2', 2.4) for k, x in ((-1, -13), (1, 13)) for y in (-44, -24, -4))
    return G.dat(84, -66, 1, d.gay(0, 26, 0, -46, 9, can) + G.dat(0, -76, 1, gai + p('M-10,24 L10,24 C20,-4 20,-44 10,-62 Q0,-70 -10,-62 C-20,-44 -20,-4 -10,24Z', sat, 3.4) + ''.join(p(f'M-5,{y} L0,{y - 10} L5,{y}Z', '#D8DCE2', 2) for y in (-34, -12, 10))), 14)


def gay_lon(f='#8A6238', D_='#5E4022'):
    """Đại bổng, mộc côn: to dần về ngọn."""
    return G.dat(84, -66, 1, p('M-6,40 L6,40 L15,-120 C16,-134 -16,-134 -15,-120Z', f, 3.6) + n_('M-3,20 L-6,-60 M4,-10 L7,-90 M-6,-84 L-7,-112', 3, D_), 16)


# ---------- đầu thú lấy từ khung 01, tâm (0,0) ----------
def dau01(mau, mat, soi_=False):
    """Đầu hổ (khung 01) hoặc đầu sói đã chốt, tâm (0,0), rộng khoảng 180."""
    s = soi(*mau, mat) if soi_ else thu_goc(mau, mat)
    i = s.index(d.DAU01) + len(d.DAU01)
    j = s.rindex('</g></g>', 0, s.rindex('<path d="M138,-272')) if soi_ else s.rindex('</g></g>')
    return G.dat(0, 167, 1, s[i:j])


VAN_HO = 'M-17,-212 L17,-212 M-13,-201 L13,-201 M-17,-190 L17,-190 M0,-212 L0,-190'


def vien_ho(mau='#2B2729'):
    """Vằn hổ trên đầu khung 01 (tâm 0,0)."""
    return G.dat(0, 167, 1, d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z', mau, 0)))


def nguoi_dau_thu(da, dau, y=-226, k=.8, **kw):
    """Mình người đầu thú; dau tâm (0,0)."""
    v = dict(tay=da, quan=da, giay=da); v.update(kw)
    return d.nguoi(da, v.pop('tay'), v.pop('quan'), v.pop('giay'), G.dat(0, y, k, dau), **v)


# ---------- khôi lỗi thú bốn chân ----------
def kl_than(b, s, canh=False):
    """Khớp, tấm ghép, đinh neon cho thân khung 01 đã đổi sang màu đồng. canh: có cánh che lưng thì bỏ hai đinh trên lưng."""
    than = G.duong(s, 'M-40,-128')
    x = G.p('M48,-190 L170,-190 L170,-112 L48,-112Z', b['vua'], 0) + G.n_('M40,-112 L170,-112 M92,-190 L92,-40', 3, b['sam'])
    x += ''.join(G.p(f'M{q},-44 L{q + 56},-44 L{q + 56},-33 L{q},-33Z', b['vien'], 2.8) for q in (-69, 13, 104)) + G.n_('M126,-186 L160,-178 M130,-206 L162,-202 M130,-226 L160,-228', 2.8, b['sam'])
    s = G.sau(s, 'M-40,-128', G.cat(ma('kl'), than, x))
    neon = ''.join(d.cham_neon(a, c, 3.6) for a, c in ((-41, -38), (41, -38), (132, -38), (70, -126), (112, -126))[:3 if canh else 5])
    return s.replace(d.DAU01, neon + d.DAU01, 1)


def kl_ho(b=None, van=True):
    """Khôi lỗi hổ: đầu hổ ghép tấm, mắt neon."""
    b = b or d.DONG
    s = G.to(G.doc('01'), {'#F0B72F': b['sang'], '#B9822A': b['dam'], '#FFE08A': b['vien'], '#D3DBE6': d.NEON})
    s = kl_than(b, G.bo(d.mat_neon(s), 'M-11,-232', 'cy="-128"', 'cy="-124"', 'M-28,-100'))
    v = n_(VAN_HO, 5, b['sam']) + G.n_('M0,-232 L0,-214 M-84,-150 L-60,-142 M84,-150 L60,-142', 2.8, b['sam']) + d.doi_(e(62, -200, 4, 4, b['vien'], 2.2) + e(72, -128, 4, 4, b['vien'], 2.2))
    return d.T(trong_dau(s, v if van else ''))


def kl_soi(b=None, sau='', tren=''):
    """Khôi lỗi sói: form sói, tấm trán, đinh neon."""
    b = b or d.DONG
    s = G.to(G.doc('01'), {'#F0B72F': b['sang'], '#B9822A': b['dam'], '#FFE08A': b['vien'], '#D3DBE6': d.NEON})
    s = d.mat_neon(d.dau_soi(s, b['vien'], b['sam']))
    s = kl_than(b, G.sau(s, 'M116,-114', d.duoi_bong(b['sang'], b['dam'])), canh=bool(tren))
    tam = G.p('M-15,-230 L15,-230 L12,-206 L0,-194 L-12,-206Z', b['vien'], 3) + d.cham_neon(0, -214, 4.2) + d.doi_(e(60, -198, 4, 4, b['vien'], 2.2)) + G.n_('M-86,-164 L-66,-158 M86,-164 L66,-158', 2.8, b['sam'])
    s = trong_dau(d.lang(s, b['sang'], b['vien']), tam)
    s = G.bo(s, 'M-28,-100')
    if sau:
        s = G.truoc(s, '<path d="M-40,-128', sau)
    if tren:
        s = s.replace(d.DAU01, tren + d.DAU01, 1)
    return d.T(s)


def kl_nguoi(b, mat_them='', *, mu='', cam='', nam=None, vuot=None, them='', giap=True, to_tay=1, sau='', dau=None, cam_truoc=False):
    """Khôi lỗi dáng người vàng đồng sỉn: mắt neon, đường khớp hàm, khớp tay chân."""
    m = d.mat_neon_nguoi(False) + G.p('M-6,20 L6,20 L10,42 L-10,42Z', b['vua'], 3.6) + G.n_('M-22,60 L22,60 M-22,60 L-24,87 M22,60 L24,87', 4.4, b['sam']) + mat_them + mu
    s = d.nguoi(b['sang'], b['sang'], b['vua'], b['dam'], dau or d.dau_nguoi(b['sang'], m, tai=False), b['vua'] if giap else None, b['dam'], cam=cam, nam=nam, vuot=vuot, to_tay=to_tay, sau=sau, them=them, cam_truoc=cam_truoc)
    return d.khop_nguoi(s, b)


# ---------- hồn ma bay ----------
def hon_ma(ma_, F, DM, mat, x=0, y=0, k=1, lat_=1, tay=True):
    """Quỷ hồn: đầu tròn liền thân khói thuôn đuôi nhọn uốn cong, không chân, không bóng đất."""
    than = 'M-52,-196 C-54,-246 -30,-272 0,-272 C30,-272 54,-246 52,-196 C56,-150 48,-110 22,-78 C4,-56 6,-34 34,-22 C2,-14 -30,-30 -34,-62 C-38,-96 -50,-150 -52,-196Z'
    s = nhoe(ma(ma_), G.p(than, DM, 18), .3, 7)
    if tay:
        s += d.ong('M-40,-170 C-66,-164 -80,-150 -88,-128', 15, F) + d.ong('M42,-170 C68,-166 82,-154 88,-132', 15, F) + ''.join(p(f'M{a - 5},{b} L{a + c},{b + 24} L{a + 5},{b}Z', '#D9DDE6', 2.2) for a, b, c in ((-97, -126, -7), (-88, -122, -1), (-79, -125, 6), (79, -129, -6), (88, -126, 1), (97, -130, 7)))
    s += p(than, F) + G.cat(ma(ma_), than, G.p('M20,-272 C40,-200 30,-120 -10,-60 L30,-10 L80,-60 L80,-272Z', DM, 0).replace('/>', ' fill-opacity=".45"/>'), 3.6)
    s += d.doi_(p('M8,-206 C14,-226 34,-230 42,-218 C40,-200 20,-194 8,-206Z', '#17151D', 2.6) + e(25, -211, 4.6, 4.6, mat, 0)) + p('M-20,-180 Q0,-188 20,-180 C18,-158 8,-150 0,-150 C-8,-150 -18,-158 -20,-180Z', '#17151D', 2.6) + p('M-13,-182 L-9,-170 L-4,-184Z M4,-184 L9,-170 L13,-182Z', '#F4F1E6', 0)
    return f'<g transform="translate({x},{y}) scale({k * lat_},{k})">{s}</g>'
