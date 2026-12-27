"""Đợt 4 linh thú (B9) theo ke-hoach-dot4.md. Số trong docstring là seq chương gốc (file data/chapters/NNNN.txt); "tự chọn" là chi tiết truyện không tả.
  python3 -B dot4.py [lô...]                     -> dot4-<lô>.png
  python3 -B dot4.py soi <thư mục> <lô> [số...]  -> chụp riêng từng con gấp đôi"""
import math
import random
import re
import sys

import dot1 as D1
import dot2 as d
import ghep as G
import khung as K
import ve_lua_chon as t

V = d.VIEN
p, e, n_ = d.p, d.e, d.n_


# ---------- tiện ích ----------
def thuon(goc, doan, day, mau, vien=3.4, ngon=.12):
    """Dải thuôn dần từ gốc tới ngọn (xúc tua, đuôi mảnh): goc (x, y), doan = [(c1x, c1y, c2x, c2y, x, y)...] các đoạn bezier bậc ba; day: bề ngang ở gốc."""
    return G.p(thuon_d(goc, doan, day, ngon), mau, vien)


def thuon_d(goc, doan, day, ngon=.12):
    """d của dải thuôn (xem thuon)."""
    x0, y0 = goc
    diem = []
    for a, b, c, d_, e_, g in doan:
        for i in range(14):
            u, w = i / 14, 1 - i / 14
            diem.append((w ** 3 * x0 + 3 * w * w * u * a + 3 * w * u * u * c + u ** 3 * e_, w ** 3 * y0 + 3 * w * w * u * b + 3 * w * u * u * d_ + u ** 3 * g))
        x0, y0 = e_, g
    diem.append((x0, y0))
    n, tren, duoi = len(diem) - 1, [], []
    for i, (x, y) in enumerate(diem):
        (xa, ya), (xb, yb) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
        L = ((xb - xa) ** 2 + (yb - ya) ** 2) ** .5 or 1
        r = day / 2 * (1 - (1 - ngon) * i / n)
        tren.append((x + (yb - ya) / L * r, y - (xb - xa) / L * r))
        duoi.append((x - (yb - ya) / L * r, y + (xb - xa) / L * r))
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in tren + duoi[::-1]) + 'Z'


def thuon_pts(pts, day, ngon=.25):
    """d của dải thuôn dần chạy theo đường gấp khúc pts (nhiều điểm dày, nên mượt); day: bề ngang ở gốc."""
    n = len(pts) - 1
    tren, duoi = [], []
    for i, (x, y) in enumerate(pts):
        (xa, ya), (xb, yb) = pts[max(i - 1, 0)], pts[min(i + 1, n)]
        L = ((xb - xa) ** 2 + (yb - ya) ** 2) ** .5 or 1
        r = day / 2 * (1 - (1 - ngon) * i / n)
        tren.append((x + (yb - ya) / L * r, y - (xb - xa) / L * r))
        duoi.append((x - (yb - ya) / L * r, y + (xb - xa) / L * r))
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in tren + duoi[::-1]) + 'Z'


def sosi(x0, y0, L, a0, dau, rng, uon=26, bien=11):
    """Một sợi đuôi dáng xúc tu (user 2026-12-26): gốc (x0, y0) hướng a0 (độ, -90 thẳng lên) giữ nguyên; thân là MỘT đường cong liền mềm
    (đà chếch dần uon độ về phía dau, một nhịp uốn chậm biên độ bien, tần số và pha ngẫu nhiên), độ cong tăng liên tục về ngọn thành vòng cuộn lỏng;
    thuôn dần từ gốc tới ngọn rất mảnh. dau = -1 chếch/cuộn sang trái, +1 sang phải. Trả về d."""
    f1, p1 = rng.uniform(1.35, 1.6), rng.uniform(-.25, .25)    # cả chùm uốn cùng nhịp chữ S, mỗi sợi lệch nhẹ: chảy xuôi, không bắt chéo
    b1 = bien * rng.uniform(.8, 1.15)
    chieu = dau                                                  # ngọn cuộn ra ngoài
    cuon = rng.uniform(230, 280)
    n = 90
    ds = L / n
    pts, x, y = [(x0, y0)], x0, y0
    for k in range(1, n + 1):
        t = k / n
        a = (a0 + dau * uon * t ** 1.6 + b1 * math.sin(math.pi * f1 * t + p1) * min(1, t * 2.5)
             + chieu * cuon * max(0, (t - .68) / .32) ** 1.7)
        buoc = ds * (1 - .6 * max(0, (t - .68) / .32))      # bước ngắn dần ở ngọn: vòng cuộn thu nhỏ tự nhiên
        x += buoc * math.cos(math.radians(a))
        y += buoc * math.sin(math.radians(a))
        pts.append((x, y))
    return thuon_pts(pts, 7.4, .14)


def sm(t, a, b):
    """Chuyển mượt 0 -> 1 khi t đi từ a tới b."""
    u = min(1, max(0, (t - a) / (b - a)))
    return u * u * (3 - 2 * u)


def lien_khoi(ds, mau, net, vien='#17191F'):
    """Vẽ nhiều mảnh thành MỘT khối liền: kẻ viền mọi mảnh trước (nét dày gấp đôi), rồi tô ruột mọi mảnh đè lên; chỗ chồng nhau không còn nét ngăn."""
    return ''.join(f'<path d="{d}" fill="none" stroke="{vien}" stroke-width="{2 * net}" stroke-linejoin="round"/>' for d in ds) + ''.join(f'<path d="{d}" fill="{mau}"/>' for d in ds)


NGON_LUA = 'M-62,2 C-122,-22 -152,-84 -132,-148 C-126,-126 -116,-116 -104,-118 C-118,-178 -104,-232 -68,-276 C-70,-246 -62,-230 -48,-228 C-52,-286 -30,-338 14,-384 C8,-344 22,-316 42,-292 C54,-302 60,-318 60,-334 C96,-292 112,-240 104,-188 C118,-194 126,-208 128,-224 C156,-160 146,-64 62,2Z'      # dáng lửa của tu_mau


def aura_ngon(ma, x=0, y=0, kx=1, ky=1, ngoai='#FFB070', trong='#FFD89A'):
    """Aura lửa: MỘT ngọn lửa lớn màu nhạt phía sau, bao lấy thân, mép nhòe, không viền, không rải từng lưỡi lửa (user 2026-12-25, theo mẫu tu_mau)."""
    lop = lambda o, k, m: f'<g opacity="{o}" filter="url(#{ma})"><g transform="translate({x},{y}) scale({kx * k},{ky * k})">{G.p(NGON_LUA, m, 0)}</g></g>'
    return f'<filter id="{ma}" x="-15%" y="-15%" width="130%" height="130%"><feGaussianBlur stdDeviation="6"/></filter>' + lop(.5, 1, ngoai) + lop(.6, .8, trong)


# ---------- rồng theo hình mẫu d.rong() (khung 11) ----------
THAN11 = 'M-34.5 -202.1'      # đường thân khung 11 (trong nhóm scale .7)


def tho_long():
    """687: "hai con hoàng long hoàn toàn do thổ thạch hình thành, trông rất sống động"; "đạn hoàn nằm trên trán thổ long, sáng lên lập lờ, phát ra yêu dị hoàng mang".
    Rồng mẫu màu vàng đất, thân có khe nứt như đá; ngọc trán thành đạn hoàn vàng sáng có quầng. Bờm nâu đất tự chọn. Không phải khôi lỗi kim loại: truyện tả làm bằng đất đá."""
    s = d.rong({'#4F7DAE': '#C9A04E', '#3E6893': '#9C7634', '#EFE3C2': '#E6D3A0', '#F0E3BC': '#E9D6A2', '#CBB98A': '#B08D52',
                '#E2B24A': '#8A6638', '#F2D27A': '#FFE14A', '#F0C24A': '#F6C43A'}, '#7A5A2A')
    nut = d.nut([(10, -78), (26, -90), (20, -104), (34, -116)], 6.5, '#5A3E18') + d.nut([(76, -112), (90, -126), (84, -142)], 6.5, '#5A3E18') \
        + d.nut([(118, -176), (132, -190), (128, -204)], 5.5, '#5A3E18') + d.nut([(-44, -96), (-30, -108), (-36, -122)], 6, '#5A3E18') + d.nut([(150, -222), (160, -238)], 4.6, '#5A3E18')
    # trên cả mảng bụng (đá nứt khắp thân); chỉ cắt theo thân, không kẻ lại viền (viền thân sẽ đè lên bụng)
    s = G.sau(s, 'M-70.3 -217.6', f'<clipPath id="tho-long"><path d="{G.duong(s, THAN11)}"/></clipPath><g clip-path="url(#tho-long)">{nut}</g>')
    # đạn hoàn phát hoàng mang: quầng vàng mờ quanh ngọc trán (ngọc trán khung 11 tâm (0,315) trong đầu)
    i = s.index('<path d="M0 255C18 275')
    s = s[:i] + f'<g opacity=".55"><circle cx="0" cy="315" r="92" fill="#FFE77A"/></g><g opacity=".5"><circle cx="0" cy="315" r="62" fill="#FFF3B0"/></g>' + s[i:]
    return s


def hai_long():
    """1341: "hải long thú mới Hóa Hình"; không tả hình. Rồng mẫu màu biển tự chọn: thân xanh ngọc, bụng trắng xanh, bờm và đuôi lục lam, mắt vàng.
    User 2026-12-25: thêm aura nước (dòng nước mờ ôm thân, vài dải sóng cuộn), không bóng đất, nâng khỏi mặt đất."""
    s = d.rong({'#4F7DAE': '#2F8C96', '#3E6893': '#226C76', '#EFE3C2': '#E6F2EE', '#F0E3BC': '#E2F1EA', '#CBB98A': '#93C2B6',
                '#E2B24A': '#5CC6BC', '#F2D27A': '#BFEAF2', '#F0C24A': '#F2C23A'}, '#6E8F96')
    s = re.sub(r'^<ellipse[^>]*/>', '', s)
    cum = ((-72, -168, 34), (-112, -150, 26), (-34, -160, 26), (-66, -104, 26), (-40, -62, 26), (12, -50, 26), (54, -80, 26), (74, -124, 24), (100, -150, 22), (118, -186, 20),
           (-60, -24, 20), (40, -24, 20), (90, -40, 18))
    dai = ((-112, -214, .7, -14), (-30, -222, .6, 12), (130, -214, .6, 16), (-120, -60, .6, -24), (110, -70, .55, 22))
    song = ''.join(thuon(g, dd, 9, '#9FE0F0', 0, .1) for g, dd in (
        ((-132, -40), [(-150, -70, -138, -104, -112, -100), (-96, -98, -98, -82, -110, -84)]),
        ((136, -100), [(160, -122, 150, -152, 128, -150), (114, -148, 116, -134, 126, -136)]),
        ((-20, -12), [(10, -2, 40, -14, 46, -34), (48, -46, 36, -48, 34, -40)])))
    return G.dat(0, -26, 1, d.aura_khoi(s, cum, dai, '#4FB8E0', 1.6) + f'<g opacity=".75">{song}</g>' + s)


def nghiet_long():
    """2341: chỉ nhắc "một con Nghiệt Long" đánh trọng thương Vô Cấu lão tổ; không tả hình. Nghiệt = tà ác: rồng mẫu xám tím đen, bờm đỏ sẫm, mắt đỏ (tự chọn).
    Thân để xám tím thay vì đen tuyền để nét viền không chìm."""
    return d.rong({'#4F7DAE': '#4E4458', '#3E6893': '#372F40', '#EFE3C2': '#C9BCA8', '#F0E3BC': '#9C8E92', '#CBB98A': '#6E6068',
                   '#E2B24A': '#9A2430', '#F2D27A': '#C8323A', '#F0C24A': '#F0442E'}, '#8A8090')


# ---------- giao theo dáng giao chung (khung 10) ----------
DAU_GIAO = 'translate(0,-254) rotate(0) scale(1.06)'
SUNG_GIUA = 'M0 446L32 410C27 352'


def ngoai_dau(y):
    """Toạ độ y trong đầu giao (dau_giao, b2) -> toạ độ khung 10."""
    return -254 + 1.06 * (-205 + .42 * y)


def ngu_giao():
    """861: "yêu thú ngưu giao long, thân thể đỏ đậm ... chỉ có ba bốn trượng, nhưng toàn thân lại gắn vào trong một tầng ánh sáng xanh mênh mông, có chút mơ hồ không rõ".
    Giao chung đỏ đậm, bỏ tai; "ngưu": thay sừng giữa bằng đôi sừng trâu nhỏ, gần nhau trên trán, chân sừng tròn nằm trước mặt trán (user 2026-12-25); ánh sáng xanh là khói xanh mờ ôm thân."""
    s = d.giao_('#5E1A14', MUC='#8E2A20', MUC2='#6E1E16', MUC3='#4A120C', BUNG='#E8C29A', VAN='#B8765A', LUC='#F2C23A')
    for moc in (SUNG_GIUA, 'M-13 356Q0 364 13 356', 'M134 378C160', 'M211 357C190'):
        s = re.sub(r'<path d="' + re.escape(moc) + r'[^>]*/>', '', s)
    sung = p('M-7,1 C-9,-10 -4,-22 8,-29 C16,-33 20,-40 20,-48 C29,-37 26,-21 14,-11 C10,-7 8,-3 7,1Z', '#E9DCC0', 3.2) + n_('M10,-24 C14,-27 17,-31 18,-36', 2.2, '#B9A886') + e(0, 2, 9, 5.5, '#D8C8A6', 3)
    y = ngoai_dau(392)
    s = s.rstrip() + G.dat(-20, y, 1, G.lat(sung)) + G.dat(20, y, 1, sung)      # sau mặt: sừng nằm trên
    return G.dat(-17, 0, .92, d.aura_khoi(s, d.CUM_GIAO, d.DAI_GIAO, '#46C08A', 1.2) + s)


def luc_giao():
    """1160: "bốn yêu thú dài mấy trượng cũng đồng dạng xanh biếc"; thân giao long, tinh hồn Thâm hải Tinh mãng. Giao chung xanh biếc, bụng trắng lục, mắt vàng (tự chọn); không vẽ xe, dây cương."""
    return d.giao_('#1E6A4C', MUC='#2E9A6E', MUC2='#227A54', MUC3='#165238', BUNG='#DCF2E0', VAN='#7FBF96', LUC='#F2D04A')


def giao_bac():
    """2380: "một con Giao Long màu bạc"; "vảy bạc trên cơ thể"; hình thật của Nhân Diện Giao. Giao chung bạc xám, bụng trắng, mắt vàng (tự chọn).
    Vẽ lúc lành lặn: không vẽ chỗ mất đuôi, mất chân trước, mắt chảy máu, ngân hà (thần thông)."""
    s = d.giao_('#7E8A98', MUC='#B9C3CF', MUC2='#8E9AA8', MUC3='#6E7A88', BUNG='#F2F5F8', VAN='#A6B0BC', LUC='#F2C23A')
    return s.replace('#666D7E', '#E6EBF0').replace('#A6ABBE', '#9AA6B4')


def giao_ngu_trao():
    """2429: "một con Giao Long Ngũ Trảo lăng không hiện ra" rồi hóa nữ tử áo xanh, "trên đầu có một chiếc sừng ngắn" (Điền Phi Nhi, Chân Long tộc).
    Giao chung thân xanh lam theo màu áo, sừng giữa ngắn lại theo sừng ngắn của dạng người. Không chân như mọi con giao (tiền lệ Mặc Giao), dù tên có "ngũ trảo"."""
    s = d.giao_('#2C5E8E', MUC='#4A86C2', MUC2='#356AA0', MUC3='#244C76', BUNG='#E8F0F6', VAN='#9AB8D4', LUC='#F2C23A')
    s = s.replace('#666D7E', '#EDE3C6').replace('#A6ABBE', '#B9AC86')
    # sừng ngắn: co sừng giữa về gốc (gốc ở y 446 trong đầu)
    return re.sub(r'(<path d="' + SUNG_GIUA + r'[^>]*/>)', r'<g transform="translate(0,446) scale(1,.55) translate(0,-446)">\1</g>', s).replace('<path d="M-9 306Q0 313 9 306', '<path opacity="0" d="M-9 306Q0 313 9 306')


# ---------- ảnh gộp ----------
def chan_long_thien_phuong():
    """2389: chỉ nhắc "Thượng Cổ Chân Linh như Chân Long, Thiên Phượng" làm ví dụ. Gộp hai hình đã duyệt (dot1.chan_long, dot1.thien_phuong), mỗi con nhỏ lại, đặt so le chéo: rồng phía sau bên trái cao hơn, phượng phía trước bên phải thấp hơn (user 2026-12-25)."""
    return G.dat(-74, -150, .56, D1.chan_long()) + G.dat(84, 0, .58, D1.thien_phuong())


# ---------- trùng ----------
def hoa_long_trung():
    """446-447: Bặc Tự bỏ số tiền lớn mua "một con Hỏa Long trùng" để vượt Dung Nham lộ đoạt Hư Thiên đỉnh; không tả hình.
    Theo tên: sâu (khung 24 tằm) màu đỏ lửa, đốm cam, giữ đôi râu sâu, thêm một sừng rồng giữa đỉnh đầu; aura là một ngọn lửa lớn màu nhạt phía sau bao lấy thân (user 2026-12-25)."""
    s = K.tam(K.M('#E0482A', '#F28A5A', '#9A2414', v='#FFA23A', mat='#FFD23A'))
    # một sừng rồng mọc giữa đỉnh đầu (đầu trong nhóm translate(-62,-186)), vẽ sau đầu để sừng nằm trên
    sung = p('M-9,6 C-11,-14 -5,-36 8,-56 C10,-44 15,-40 23,-40 C17,-31 14,-19 11,4Z', '#F6D27A', 3.2) + n_('M-2,-18 L11,-24', 2.4, '#C89A3A')
    s += G.dat(-62, -186, 1, G.dat(-1, -54, 1, sung))
    return aura_ngon('lua-hlt', 6, 4, -1.5, .9) + s


def thien_long_thu():
    """2260: chỉ nhắc "chân linh thời thượng cổ ... Hắc Giáp Thiên Long Thù" (huyết thống của Hắc Lân). Theo tên: nhện (khung 15) giáp đen.
    Thân xám đen có tấm giáp ghép, chân xám đen, mắt đỏ; "Thiên Long" nên thêm đôi sừng rồng vàng nhỏ trên đầu (tự chọn). Bỏ sợi tơ treo của khung."""
    s = G.to(G.doc('15'), {'#FAFAF8': '#4A505C', '#DEE0E3': '#2E323A', '#C3C7CC': '#2E323A', '#35B377': '#E8402E', '#FFF6E4': '#E6E0D2'})
    s = G.bo(s, 'M0,-335 L0,-190')
    giap = n_('M-80,-176 Q0,-150 80,-176 M-76,-134 Q0,-110 76,-134 M0,-236 L0,-86', 3, '#22252B') + ''.join(e(x, y, 4, 4, '#8A93A3', 0) for x, y in ((-40, -196), (40, -196), (-42, -152), (42, -152)))
    s = G.sau(s, 'cy="-160" rx="80"', G.cat('thu-giap', 'M-80,-160 A80,76 0 1 0 80,-160 A80,76 0 1 0 -80,-160Z', giap))
    sung = p('M-4,0 C-6,-14 0,-28 12,-38 C12,-28 16,-24 22,-24 C16,-18 12,-10 10,0Z', '#E8C24A', 3.2)
    return s.replace('<path d="M-70,-90', G.dat(30, -142, 1, sung, 10) + G.lat(G.dat(30, -142, 1, sung, 10)) + '<path d="M-70,-90', 1)


# ---------- thú bốn chân khung 01 mang đầu rồng ----------
def nhom(s, i):
    """Chuỗi nhóm <g> mở tại vị trí i, tới thẻ đóng tương ứng."""
    k = 0
    for m in re.finditer(r'<g\b|</g>', s[i:]):
        k += 1 if m.group() == '<g' else -1
        if k == 0:
            return s[i:i + m.end()]


def dau_rong(mau, mong='#93A1B5'):
    """Đầu rồng của hình mẫu d.rong() (mặt má vuốt nhọn, mắt nhỏ, mày lửa, sừng, bờm, râu), tâm mặt ở (0,0), cỡ như đầu khung 01."""
    s = d.rong(mau, mong)
    return f'<g transform="scale(.7)">{nhom(s, s.index("<g transform=\"translate(0,-205) rotate(0) scale(0.42)\">"))}</g>'


def tach01(mau):
    """Khung 01 tách (thân không đầu, đầu); cả hai trong toạ độ nhóm thân translate(-30,0); thân chưa đóng nhóm."""
    s = G.to(G.doc('01'), mau)
    s = G.bo(s, 'M101,-37', 'M-28,-100')      # như lân: chân sau khuất lùi sang trái, hở một khoảng nhỏ; bỏ túm lông ngực (râu, bờm đầu rồng che)
    s = re.sub(r'<path d="M90,-92[^>]*/>', lambda m: G.dat(-20, 0, 1, m[0]), s, count=1)
    i = s.index(d.DAU01)
    return s[:i], s[i:-4]


def mong_guoc(f='#3A3E48'):
    """Móng guốc bốn chân như lân (toạ độ nhóm thân)."""
    return ''.join(G.p(f'M{x - w},{y - 14} L{x + w},{y - 14} C{x + w + 4},{y - 6} {x + w + 2},{y} {x + w - 5},{y} L{x - w + 5},{y} C{x - w - 2},{y} {x - w - 4},{y - 6} {x - w},{y - 14}Z', f, 3.2)
                   for x, y, w in ((-41.5, 0, 19), (41.5, 0, 19), (131.5, -18, 16), (86.5, -28, 15)))


CHOP_DUOI = 'M133,-232 C122,-246 124,-264 140,-286 C142,-274 148,-270 154,-272 C152,-264 158,-258 164,-256 C160,-240 152,-228 142,-226Z'
BOM_CO = 'M-52,-150 C-60,-120 -56,-96 -40,-80 L40,-80 C56,-96 60,-120 52,-150Z'


def thu_dau_rong(than, dau, ma, *, vay=None, guoc=True, chop=None, them=''):
    """Thân khung 01 + đầu rồng (dau_rong) đặt đúng tâm đầu khung (0,-167). vay: màu vảy cá trên thân; chop: màu chỏm lông chóp đuôi."""
    s = than
    if vay:
        s = d.vay_than(f'vay-{ma}', s, vay)
    s += (mong_guoc() if guoc else '') + (G.p(CHOP_DUOI, chop) if chop else '') + them + G.dat(0, -172, 1.3, dau) + '</g>'
    return s


MA_RONG = lambda than, toi, sang, bom, sung, mat, ngoc: {'#4F7DAE': than, '#3E6893': toi, '#EFE3C2': sung, '#F0E3BC': sang, '#CBB98A': toi, '#E2B24A': bom, '#F2D27A': ngoc, '#F0C24A': mat}


def long_ma_thu():
    """739: "Một đầu sinh long giác, thân phi giáp lân, bạch quang lập lòe, là loại long mã thú hiếm thấy". Thân ngựa (khung 01, móng guốc) + đầu rồng mẫu, vảy giáp phủ thân, quầng bạch quang ôm dáng.
    Màu thân trắng bạc, bờm xám lam, mắt vàng tự chọn (truyện chỉ tả ánh sáng trắng)."""
    than, _ = tach01({'#F0B72F': '#E6EAF0', '#B9822A': '#B9C3D0', '#FFE08A': '#F6F8FB'})
    dau = dau_rong(MA_RONG('#E6EAF0', '#B9C3D0', '#F6F8FB', '#9DB2CC', '#F2E6C4', '#F2C23A', '#BFE3F6'), '#8A96A6')
    s = thu_dau_rong(than, dau, 'lmt', vay='#9AA8BA', chop='#9DB2CC')
    return d.T(d.quang(s, '#FFFFFF', ((40, .3), (22, .5))) + s)


def nanh_ma(thuan=True):
    """2430: kéo Phi Xa "là bốn đầu quái thú, từ thân sinh ra bốn vó, trên đầu mọc ra Long Giác, toàn thân là Lân Phiến màu đỏ thẫm, phảng phất như là bị một tầng hỏa diễm bao phủ lập lòe bên ngoài, đúng là bộ dáng nửa ngựa nửa rồng"; khi thúc thì "trong miệng mọc ra vài cái răng nanh thô to, hai mắt cũng thoáng cái biến thành màu vàng ròng".
    Thân khung 01, móng guốc, vảy đỏ thẫm, đầu rồng mẫu bờm đỏ cam; một ngọn lửa lớn màu nhạt phía sau bao lấy thân (user 2026-12-25); răng nanh to, mắt vàng ròng (dạng khi thúc, để nhận ra tên Nanh Mã)."""
    than, _ = tach01({'#F0B72F': '#A82A22', '#B9822A': '#7A1C16', '#FFE08A': '#E07A4A'})
    dau = dau_rong(MA_RONG('#A82A22', '#7A1C16', '#E8A07A', '#E0562A', '#F2D69A', '#FFC21A', '#FFB02E'), '#5A2A1E')
    nanh = ''.join(G.p(f'M{x},-128 L{x + 3 * h},-104 L{x + 9 * h},-127Z', '#FFFFFF', 2.6) for x, h in ((10, 1), (-10, -1)))
    s = thu_dau_rong(than, dau, 'nm', vay='#5E140F', chop='#E0562A', them='')
    s = s[:-4] + nanh + '</g>'
    return d.T(aura_ngon('lua-nm', 14, 4, 1.18, .86, '#FF9A6A', '#FFC890') + s)


def long_ma():
    """2430: Hàn Lập "từng chứng kiến một ít gọi là Long Mã", kém thần tuấn hơn Nanh Mã; Nanh Mã ra ngoài Long Đảo thì huyết mạch nhạt dần, "so với Long Mã ở các địa phương khác cũng chẳng khác nhau là mấy".
    Không tả riêng: cùng dáng Nanh Mã (thân ngựa, móng guốc, đầu rồng, vảy) nhưng kém thuần: thân nâu đỏ sẫm, bờm nâu, không lửa, không nanh to (tự chọn)."""
    than, _ = tach01({'#F0B72F': '#8E5A3A', '#B9822A': '#64402A', '#FFE08A': '#D8B48A'})
    dau = dau_rong(MA_RONG('#8E5A3A', '#64402A', '#E0C49E', '#5A3A26', '#E6D4AE', '#F0C24A', '#D8A04A'), '#4A3020')
    return d.T(thu_dau_rong(than, dau, 'lm', vay='#64402A', chop='#5A3A26'))


def hac_nghe():
    """2407: "Bốn con thú này giống hệt nhau, thân chúng dài vài chục trượng, đầu rồng mình sư", "vươn cổ gầm vang như hổ"; Hắc = đen. 2411-2416 hóa thanh niên giáp đen, phun cầu lửa đen.
    Thân sư tử khung 01 (vuốt, đuôi có chỏm lông) + đầu rồng mẫu; bờm sư phủ cổ nối với bờm rồng; xám đen để nét không chìm, mắt vàng tự chọn. Dùng chung cho Hắc Nghê và Hắc Nghê Thú (cùng loài, cùng bốn con)."""
    than, _ = tach01({'#F0B72F': '#5A5F6B', '#B9822A': '#41454E', '#FFE08A': '#8A8F9A'})
    dau = dau_rong(MA_RONG('#5A5F6B', '#41454E', '#9A9EA8', '#3A3D46', '#D8D0BC', '#F2B42A', '#E04A3A'), '#C8C0AC')
    s = thu_dau_rong(than, dau, 'hn', guoc=False, chop='#3A3D46')
    return d.T(s, 1.08)


def thu_liet():
    """1136: "Thử Liệt hung thú ba mắt ... sinh ra có ba đầu, năm đuôi, đầu ở giữa chỉ có một con mắt, chính là Phá Diệt Pháp Mục"; tử địch trời sinh của chân long, ở Linh Giới.
    Thân thú khung 01, ba đầu mọc sát vai, không cổ (user 2026-12-25), năm đuôi sói xù mọc từ hông. Đầu giữa một mắt to giữa mặt (vẽ đang mở để nhận ra); hai đầu bên hai mắt. Màu xám tím, mắt đỏ tự chọn."""
    mau = {'#F0B72F': '#6E5C80', '#B9822A': '#4E405E', '#FFE08A': '#B8A8C8', '#D3DBE6': '#F05A3A'}
    than, dau = tach01(mau)
    dau = dau.replace(d.DAU01, '<g transform="translate(0,167)">', 1)      # tâm đầu về (0,0)
    mot_mat = e(0, -164, 17, 20, '#FFD23A', 3.4) + e(0, -164, 4, 15, '#2A2E33', 0) + e(-4, -171, 3.6, 4.4, '#fff', 0) + G.p('M-26,-192 C-14,-198 14,-198 26,-192', 'none', 4.6)
    giua = G.bo(dau, 'cx="36" cy="-164"', 'cx="32.6" cy="-169"', 'M20,-184')
    giua = giua[:-4] + mot_mat + '</g>'      # mắt giữa nằm trong nhóm đầu
    # năm đuôi sói xù (d.duoi_bong) mọc từ hông: bốn đuôi xoay quanh gốc, nằm sau thân; đuôi giữa phủ lên đuôi mảnh của khung (user 2026-12-25)
    bong_ = d.duoi_bong('#6E5C80', '#4E405E')
    xoe = lambda g, k: f'<g transform="rotate({g} 122 -166) translate(122,-166) scale({k}) translate(-122,166)">{bong_}</g>'
    duoi = ''.join(xoe(g, k) for g, k in ((86, .95), (62, 1), (40, 1.04), (18, 1.08)))      # xòe sang phải, không bị đầu phải che
    s = than[:than.index('<path d="M-40,-128')] + duoi + than[than.index('<path d="M-40,-128'):]
    s += xoe(-6, 1.08) + G.dat(-86, -136, .66, dau, -16) + G.dat(86, -136, .66, dau, 16) + G.dat(0, -190, .86, giua) + '</g>'
    return d.T(s, .96)


def cu_kinh():
    """1492: "hình thể của nó giống cá voi ... thân hình cùng cái đuôi đều giống như cự kình bình thường, cái khác duy nhất là trên đầu Hải thú này có rất nhiều vảy, phía trên đầu lại có một cái sừng màu vàng cùng một đôi xúc tua thật dài, dĩ nhiên có bảy tám phần giống như đầu rồng"; "một đôi mắt quái dị".
    Khung 25 cá màu cá voi xám lam (tự chọn), bỏ vây lưng trên đầu; vảy chồng phủ nửa trên đầu. User 2026-12-25: đuôi cá voi nằm ngang liền thân; sừng vàng thấy chân tròn, hơi nghiêng về trước; đôi vây hai bên thành đôi xúc tua cuộn ngọn; không râu."""
    TH, BU, DA = '#5E7F96', '#DDE6EA', '#3E5A70'
    s = K.ca(K.M(TH, BU, DA, mat='#D8E84A'))
    # mép bụng sáng: chạy từ đuôi dọc thân xuống, tới dưới cằm thì uốn ngược lại (vòng chữ U quay về phía đuôi) rồi mới cắt mép dưới thân: đầu mảng bụng tròn hướng về mặt; không cắt ngang mặt (user 2026-12-26)
    s = s.replace('M-170-112C-110-88-40-86 14-92C52-97 90-116 124-150L124-30H-170Z', 'M124,-150 C96,-125 50,-102 0,-95 C-40,-90 -85,-91 -110,-89 C-134,-87 -138,-70 -122,-64 C-110,-60 -98,-58 -88,-44 L124,-30Z')
    s = G.bo(s, 'M-66-228C-50-282', 'M-24-240C-14-264', 'M146-216C140-262', 'M160-226C160-250', 'M-146-110C-176', 'M8-134C42-140', 'M24-120C38-114')
    T = re.search(r'd="(M[^"]*C-128-56-166-96-166-148[^"]*)"', s)[1]
    # đuôi cá voi: hai thùy nằm ngang, vuông góc với cuống đuôi; chèn trước thân để thân che gốc, cùng màu thân nên liền một khối
    duoi = p('M150,-214 C138,-238 126,-266 128,-292 C150,-282 168,-264 178,-246 C196,-240 218,-234 236,-222 C214,-206 184,-204 158,-210Z', TH, 3.6) + n_('M178,-246 C170,-236 164,-226 158,-216', 2.8, DA)
    i = s.index(f'<path d="{T}"')
    s = s[:i] + duoi + s[i:]
    v = ''.join(f'M{x - 11},{y} Q{x},{y + 12} {x + 11},{y} ' for i, y in enumerate(range(-238, -176, 13)) for x in range(-160 + (11 if i % 2 else 0), 10, 22))
    s = G.sau(s, f'<path d="{T}" fill="none"', G.cat('kinh-vay', T, G.n_(v, 2.6, DA)))
    sung = e(0, 0, 13, 6, '#E0AE2E', 3.2) + p('M-10,-2 C-9,-24 -4,-44 0,-62 C4,-44 9,-24 10,-2Z', '#F2C23A', 3.4) + n_('M-7,-16 Q0,-12 7,-16 M-5,-32 Q0,-29 5,-32', 2.4, '#C08A1E')
    # xúc tua mọc ở chỗ hai vây cũ: bên xa (trái) chèn sau thân, bên gần (phải) đè lên thân; ngọn cuộn
    xa = thuon((-136, -92), [(-170, -84, -196, -60, -196, -32), (-196, -10, -178, -4, -172, -18), (-168, -28, -178, -32, -182, -24)], 15, DA, 3.4, .2)
    gan = thuon((30, -112), [(66, -110, 90, -84, 86, -52), (82, -26, 104, -12, 118, -26), (126, -36, 116, -46, 108, -38)], 17, DA, 3.4, .2)
    i = s.index('<path d="M20-78C24-46')
    s = s[:i] + xa + s[i:]
    goc = e(34, -110, 11, 10, DA, 3.4)      # gốc xúc tua gần bo tròn, bám trên mặt thân; lớp phủ không viền che mép cắt của xúc tua
    phu = e(34, -110, 9.2, 8.2, DA, 0)
    noi = e(161, -224, 9, 9, TH, 0)      # xoá góc viền ở chót cuống đuôi để đuôi liền thân
    return G.dat(-6, 0, .88, s + noi + goc + gan + phu + G.dat(-82, -234, 1, sung, -12))


def giao_duoi(P):
    """Như t.giao_cuon nhưng đuôi đi theo các điểm P (x, y, bán kính): gai lưng, dải bụng, vạch bụng, viền của đuôi liền một mạch, không cắt vá.
    Viền đuôi bỏ cạnh đầu (đầu đuôi để hở cho gắn bộ phận khác). Dùng trong D1.nhuom như t.giao_cuon."""
    b = t.But('d', '#17191F', t.NET)
    duoi = t.cong(P)
    s = t.gai(b, duoi[:-12], 1, .5) + t.than_giao(b, duoi)
    vien_kin = t.dai(duoi, 1, -1)
    moc_ = f'd="{vien_kin}" fill="none"'
    assert s.count(moc_) == 1, s.count(moc_)
    s = s.replace(moc_, f'd="{t.L(t.ong(duoi, 1))} {t.L(t.ong(duoi, -1))}" fill="none"')      # chỉ hai mép, không kẻ cạnh đầu đuôi
    co = t.cong([(34, -70, 40), (40, -120, 40), (16, -168, 37), (0, -214, 34)])
    s += t.gai(b, co, 1, .45, .9) + t.gai(b, co, -1, .45, .9)
    s += b.p(t.dai(co, 1, -1), t.MUC, 0) + b.p(t.dai(co, .6, -.6), t.BUNG, 0) + ''.join(b.n_(f'M{x - r * .56:.0f} {y:.0f}Q{x:.0f} {y + 9:.0f} {x + r * .56:.0f} {y:.0f}', 3, t.VAN) for x, y, r, a in t.deu(co, .5)[2:]) + b.n_(t.L(t.ong(co, 1))) + b.n_(t.L(t.ong(co, -1)))
    vay = lambda y, X: ''.join(b.n_(f'M{x - 8} {y}Q{x} {y + 9} {x + 8} {y}', 2.8, '#6A768E') for x in X)
    s += b.p('M-84-122C-40-104 50-104 92-122C124-122 130-72 100-62C50-44-50-44-98-62C-124-74-116-122-84-122Z', t.MUC) + vay(-94, (-84, -50, -16, 18, 52, 86)) + vay(-78, (-67, -33, 1, 35, 69))
    s += b.p('M-120-74C-60-52 60-52 120-74C158-72 162-16 124-6C60 8-60 8-124-6C-162-16-158-72-120-74Z', t.MUC) + vay(-42, (-122, -88, -54, -20, 14, 48, 82, 116)) + vay(-24, (-105, -71, -37, -3, 31, 65, 99))
    return t.bong(150) + s + t.dat(0, -254, 1.06, t.dau_giao(b, sung_giua=True)), duoi


def di_thu_dau_ca():
    """1699: dưới kén có mười hai dị thú khổng lồ khô quắt: "có con có hai đầu, sáu mắt, bốn cánh, ba trảo, thậm chí trong đó còn có một con đầu cá mình giao long, toàn thân kim quang chói mắt thế nhưng lại có tới chín cái đuôi mảnh khảnh, bộ dáng xinh đẹp cực kỳ".
    Hình đại diện: con đầu cá mình giao long (con duy nhất tả đủ). Thân giao cuộn vàng kim, quầng kim quang; đầu bỏ sừng, tai, nanh, râu; miệng cá chu; vây cá mọc giữa đầu phía trước.
    Chín đuôi mảnh như chín xúc tu cùng mọc từ chót đuôi, chụm lại, chồng lên nhau (user 2026-12-25). Vẽ lúc sống, không vẽ khô quắt."""
    s = d.giao_('#B8860F', MUC='#F0BE3A', MUC2='#D09A1E', MUC3='#9A6E10', BUNG='#FFF0B8', VAN='#D8A848', LUC='#3A9AD8')
    for moc in (SUNG_GIUA, 'M-13 356Q0 364 13 356', 'M19 605L27 630L38 600Z', 'M-46 594Q0 626 46 594', 'M134 378C160', 'M211 357C190', 'M80 584C120 572'):
        s = re.sub(r'<path d="' + re.escape(moc) + r'[^>]*/>', '', s)
    vay_ca = p('M-12,6 C-16,-20 -6,-46 16,-60 C12,-42 18,-26 28,-16 C22,-4 10,4 -2,8Z', '#D09A1E', 3.4) + n_('M-4,0 C-4,-18 4,-34 12,-46 M8,0 C10,-10 14,-18 20,-22', 2.4, '#9A6E10')
    mieng = G.dat(0, ngoai_dau(600), 1, p('M-14,-4 C-14,-12 14,-12 14,-4 C14,6 -14,6 -14,-4Z', '#F2A08A', 3) + n_('M-10,-3 L10,-3', 2.4))
    s = s.rstrip() + G.dat(0, ngoai_dau(372), 1, vay_ca) + mieng      # vây gốc giữa trán, nằm trên mặt
    import math
    # cắt chóp đuôi gốc theo đường L_CAT; khúc cổ thuôn tiếp từ chỗ cắt; chùm xúc tu (file user) gắn vào đầu khúc cổ (user 2026-12-26)
    L_CAT = 'M150 -86L300 -80'

    def duong(x, y, goc, L, f, n=140, thu=0):
        """Đường cong liền: đi từ (x, y) theo hướng goc + f(t) độ, dài L; thu: bước ngắn dần ở cuối."""
        pts = [(x, y)]
        for k in range(1, n + 1):
            t_ = k / n
            a_ = math.radians(goc + f(t_))
            buoc = L / n * (1 - thu * sm(t_, .6, 1))
            x += buoc * math.cos(a_)
            y += buoc * math.sin(a_)
            pts.append((x, y))
        return pts

    # khúc cổ: bắt đầu trùng đường giữa và bề ngang đuôi gốc (t.ong của đường đuôi, y -72 tới -84), rồi thuôn tiếp bằng đường cong liền, hơi uốn ra ngoài
    than_ = [(181.2, -72.2), (182.1, -76.0), (182.8, -79.9), (183.4, -83.7)] + duong(183.4, -83.7, -81, 30, lambda t_: 22 * t_ * t_, 60)[1:]
    # chia lại điểm đều theo chiều dài: độ thon đi đúng nhịp đuôi gốc (thuon_pts thon theo số thứ tự điểm)
    dai_ = [0]
    for (x1_, y1_), (x2_, y2_) in zip(than_, than_[1:]):
        dai_.append(dai_[-1] + math.hypot(x2_ - x1_, y2_ - y1_))
    deu_, j_ = [], 0
    for k_ in range(81):
        L_ = dai_[-1] * k_ / 80
        while dai_[j_ + 1] < L_ and j_ < len(dai_) - 2:
            j_ += 1
        u_ = (L_ - dai_[j_]) / ((dai_[j_ + 1] - dai_[j_]) or 1)
        deu_.append((than_[j_][0] + (than_[j_ + 1][0] - than_[j_][0]) * u_, than_[j_][1] + (than_[j_ + 1][1] - than_[j_][1]) * u_))
    than_ = deu_
    NUA_CUOI = 8.7      # nửa bề ngang cuối khúc cổ (tới tâm viền); chùm xúc tu gắn theo
    # mép khúc cổ = tâm viền, viền dày 4 kẻ giữa mép như đuôi gốc: tại y -72 nửa ngang 14.8 trùng đuôi gốc, thon đều tới NUA_CUOI
    khuc_ = thuon_pts(than_, 29.6, 2 * NUA_CUOI / 29.6)
    xc, yc = than_[-1]
    # chùm đuôi chín xúc tu lấy NGUYÊN từ file user vẽ (mau-user/ran_net_den.svg, cắt tới cổ đuôi), chỉ xoay + thu nhỏ + dời (phép đồng dạng)
    # sao cho tâm hai vệt viền đen ở cổ đuôi trùng hai đường viền ở cuối khúc cổ
    nguon = (t.D / 'mau-user' / 'ran_net_den.svg').read_text(encoding='utf8')
    d_muc = re.search(r' d="([^"]*)"', nguon).group(1)
    manh = ['M' + x_ for x_ in d_muc.split('M')[1:]]
    khung_bao = lambda s_: (lambda n: (max(n[0::2]) - min(n[0::2])) * (max(n[1::2]) - min(n[1::2])))([float(v) for v in re.findall(r'-?\d+\.?\d*', s_)])
    bao_ngoai = max(manh, key=khung_bao)                       # đường bao ngoài cả con: dùng làm mảng tô
    CAT_DUOI = 'M612,380 L612,566 C626,588 640,601 655.8,612.0 L900,648.9 L900,380Z'      # cắt vuông góc trục cổ đuôi (0.15, -0.989), lùi 1.5 qua tâm hai vệt viền để nét chồng lên nét khúc cổ
    A_, B_ = complex(704.87, 617.93), complex(751.39, 624.96)    # tâm vệt viền trái, phải trên đường cắt (đo lặp trên file tới khi hội tụ)
    g_ = math.radians(-81 + 22)                                  # hướng cuối khúc cổ
    r_ = NUA_CUOI                                                # tâm viền ở cuối khúc cổ
    huong_ = complex(math.cos(g_), math.sin(g_))
    trai_ = huong_ * complex(0, -1)                              # bên trái khi đi dọc đuôi về phía chóp
    E_ = complex(xc, yc)
    A2, B2 = E_ + trai_ * r_, E_ - trai_ * r_
    a_ = (A2 - B2) / (A_ - B_)
    b_ = A2 - a_ * A_
    mt = f'matrix({a_.real:.5f} {a_.imag:.5f} {-a_.imag:.5f} {a_.real:.5f} {b_.real:.3f} {b_.imag:.3f})'
    nhom = lambda nd: f'<g transform="{mt}"><g clip-path="url(#dtc-nguon)">{nd}</g></g>'
    # lớp ở chỗ nối: tô chùm -> tô khúc cổ -> viền khúc cổ (chỉ hai mép, giữa mép, dày 4) -> nét chùm (chồng 1.5 qua đường nối): đen đè đen, vàng đè vàng
    dd_ = re.findall(r'(-?[\d.]+) (-?[\d.]+)', khuc_)
    nn_ = len(dd_) // 2
    mep = lambda q_: 'M' + ' L'.join(f'{x_} {y_}' for x_, y_ in q_)
    hai_mep = f'<path d="{mep(dd_[:nn_])} {mep(dd_[nn_:][::-1])}" fill="none" stroke="#17191F" stroke-width="4" stroke-linejoin="round" data-kq="1"/>'      # data-kq: không tính vào quầng sáng
    to_duoi = f'<g transform="{mt}"><clipPath id="dtc-nguon"><path d="{CAT_DUOI}"/></clipPath></g>' + nhom(f'<path d="{bao_ngoai}" fill="#F0BE3A"/>')
    net_duoi = nhom(f'<path d="{d_muc}" fill="#17191F" fill-rule="evenodd" stroke="#17191F" stroke-width="{4 / abs(a_) - 6.2:.2f}" stroke-linejoin="round"/>')      # nét gốc ~6.2 đơn vị file; thêm cho tổng đúng 4 sau thu nhỏ, dáng giữ nguyên
    BUNG_ = '<path d="M186.2,-68 L186.2,-78 C187.2,-88 188.6,-96 191,-101 C193,-99 194.6,-93 195.2,-86 L195.3,-77.7 L194.5,-68.5Z" fill="#FFF0B8"/>'
    # hai gai nối tiếp dải gai đuôi gốc dọc mép trái khúc cổ (user 2026-12-26), cùng hàm t.gai, nằm dưới lớp tô khúc cổ
    tong_ = sum(math.hypot(b2[0] - a2[0], b2[1] - a2[1]) for a2, b2 in zip(than_, than_[1:]))
    C_gai, s_ = [], 0
    for i_, (x_, y_) in enumerate(than_):
        if i_:
            s_ += math.hypot(x_ - than_[i_ - 1][0], y_ - than_[i_ - 1][1])
        xa_, ya_ = than_[max(i_ - 1, 0)]; xb_, yb_ = than_[min(i_ + 1, len(than_) - 1)]
        if -108 < y_ < -80:
            C_gai.append((x_, y_, 14.8 - (14.8 - NUA_CUOI) * s_ / tong_, math.atan2(yb_ - ya_, xb_ - xa_)))
    gai_them = D1.nhuom(lambda: t.gai(t.But('d', '#17191F', t.NET), C_gai, 1, .5), MUC2='#D09A1E')
    sau_lop = to_duoi + gai_them + f'<path d="{khuc_}" fill="#F0BE3A"/>' + BUNG_ + hai_mep + net_duoi      # bụng vẽ trước nét viền: nét không bị đè mỏng
    quang_them = f'<path d="{khuc_}" fill="#F0BE3A" stroke="#17191F" stroke-width="4" stroke-linejoin="round"/>'      # chỉ dùng tính quầng sáng cho khúc cổ
    duoi = '<clipPath id="dtc-tren"><path d="M-400 -600L700 -600L700 -79.5L205 -80.2L150 -82.4L-400 -82.4Z"/></clipPath><g clip-path="url(#dtc-tren)">' + sau_lop + '</g>'
    # che vạch mờ 1 px ở chỗ cắt đuôi gốc (user 2026-12-26): hai dải mảnh cùng màu nằm hẳn trong lòng đuôi (vàng ở thân, kem ở dải bụng), không chạm nét đen
    dai_ = lambda x1_, x2_: f'M{x1_},{-82.4 + (x1_ - 150) * .04 - .9:.2f} L{x2_},{-82.4 + (x2_ - 150) * .04 - .9:.2f} L{x2_},{-82.4 + (x2_ - 150) * .04 + .9:.2f} L{x1_},{-82.4 + (x1_ - 150) * .04 + .9:.2f}Z'
    duoi += f'<path d="{dai_(177.0, 187.0)}" fill="#F0BE3A"/><path d="{dai_(186.9, 193.0)}" fill="#FFF0B8"/>'

    s = f'<clipPath id="dtc-cat"><path clip-rule="evenodd" d="M-400 -600H400V400H-400Z {L_CAT}V-300H150Z"/></clipPath>' + f'<g clip-path="url(#dtc-cat)">{s}</g>' + duoi
    duoi = ''
    return G.dat(-36, 0, .88, d.quang(re.sub(r'<path [^>]*data-kq="1"[^>]*/>', '', duoi + s) + quang_them, '#FFD84A', ((34, .18), (18, .3))).replace('x="-300" y="-480" width="600"', 'x="-400" y="-480" width="800"') + duoi + s)      # quầng không bị cắt ở mép phải


def _doi_id(x, tt):
    x = re.sub(r'\bid="([^"]+)"', lambda g: f'id="{tt}{g[1]}"', x)
    return re.sub(r'url\(#([^)]+)\)', lambda g: f'url(#{tt}{g[1]})', x)


def cu_kinh_mau():
    """Cự kình: hình user vẽ nét đen, tô màu ở to_cu_kinh.py (đã chốt 2026-12-26); thu .38 đặt chân thân chạm đất, thêm bóng đất."""
    import to_cu_kinh as T
    x = '<defs><clipPath id="cv2"><rect x="0" y="0" width="1024" height="400"/></clipPath></defs>' + T.ve() + f'<path fill="{T.NET}" fill-rule="evenodd" d="{T.d_ink}"/>'
    return '<ellipse cx="0" cy="-6" rx="150" ry="12" fill="#808080" opacity=".28"/>' + f'<g transform="translate(-199.5,-298) scale(.38)">{_doi_id(x, "ck-")}</g>'


def di_thu_mau():
    """Dị thú đầu cá: hình user vẽ nét đen, tô màu ở to_di_thu.py (đã chốt 2026-12-26); thu .34, bóng đất có sẵn trong hình."""
    import to_di_thu as T
    x = ('<defs><filter id="nhoe" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter></defs>'
         f'{T.ve()}{T.gai_moi()}<path fill="{T.NET}" fill-rule="evenodd" d="{T.d_all}"/>{T.khe()}')
    return f'<g transform="translate(-244,-376) scale(.34)">{_doi_id(x, "dt-")}</g>'



# ---------- lô 4-02: rắn, giao ----------
DAU_RAN = '<g transform="translate(0,-252) rotate(0) scale(1)">'


def tach_ran(s):
    """Khung rắn K.ran: (thân + đuôi, đầu) để thay đầu hoặc chèn bộ phận giữa thân và đầu."""
    i = s.index(DAU_RAN)
    return s[:i], s[i:]


def ran_mau(f, k, dm, mat, v=None, thoi=True):
    """Khung rắn đổi màu; thoi=False bỏ đốm thoi trên khoanh."""
    s = d.ran(f, k, dm, mat, v=v)
    return s if thoi else d.thoi(s, v or dm, lambda x, y: '')


def chen_sau_duoi(s, x):
    """Chèn x ngay sau đuôi (phần tử đầu tiên sau bóng) của khung rắn: nằm sau cổ và các khoanh."""
    i = s.index('<path', s.index('<path') + 1)      # path thứ 1 là đuôi; cổ bắt đầu từ path thứ 2
    return s[:i] + x + s[i:]


def canh_thit(mang, gan):
    """Cánh màng thịt (không xương, không vuốt) xòe sang phải, gốc quanh (57,-124) như d.mot_canh."""
    c = G.p('M40,-140 C64,-186 96,-222 134,-240 C158,-214 180,-172 186,-128 C170,-138 156,-138 146,-124 C136,-136 120,-134 112,-118 C100,-128 84,-124 74,-108Z', mang, 3.6)
    return c + G.n_('M60,-128 C90,-170 112,-206 134,-236 M66,-120 C100,-150 128,-160 146,-126 M70,-114 C90,-126 104,-128 112,-120', 2.4, gan)


def gan_canh(canh, k=.9, phai=(38, -150), trai=(14, -150)):
    """Đặt đôi cánh với gốc nằm TRONG cổ rắn (cổ khung rắn quanh y -150 chạy từ x≈8 tới x≈46): gốc bị cổ che nên cánh liền thân (user 2026-12-26: cánh không được lơ lửng)."""
    r = G.dat(phai[0] - 57 * k, phai[1] + 124 * k, k, canh)
    l = G.lat(G.dat(-trai[0] - 57 * k, trai[1] + 124 * k, k, canh))
    return l + r


def ran_xanh_canh_tim():
    """181: "một con rắn màu xanh biếc có một đôi cánh thịt màu tím. Cặp rắn này vừa hiện, liền lập tức "Oa oa" kêu". Một cặp: hai con so le chéo (con sau cao, lệch trái, nhỏ hơn); cánh màng thịt tím mọc từ hai bên cổ."""
    mot = lambda: chen_sau_duoi(ran_mau('#2FB07A', '#D8F2DE', '#1A6E4C', '#F2E04A'), gan_canh(canh_thit('#9A5CC4', '#6A3A92'), .8))
    return G.dat(-74, -70, .62, mot()) + G.dat(54, 0, .7, mot())


def kim_quang_mang():
    """191: "Kim quang mãng đỉnh cấp" (chỉ nhắc tên). Mãng vàng kim; vảy ánh vàng là vài sao lấp lánh thưa (user 2026-12-25: óng ánh thì thân một màu phẳng)."""
    s = ran_mau('#E2B02E', '#FFEFB0', '#A87A12', '#E8461E', v='#C48E1C')
    return s + ''.join(d.sao4(x, y, r, '#FFF6CC') for x, y, r in ((-70, -86, 9), (6, -78, 8), (72, -88, 9), (-114, -32, 8), (-40, -28, 10), (46, -26, 8), (110, -36, 9), (182, -76, 8)))


def ke_quan_giao():
    """390: yêu thú cấp sáu hiếm "Kê quan giao" (chỉ nhắc tên, mào gà theo tên). Giao chung vàng nâu, bụng kem; sừng giữa đổi thành mào gà đỏ DỰNG ĐỨNG trên đỉnh đầu (user 2026-12-26: mào dọc, không nằm ngang)."""
    s = d.giao_('#B87A28', MUC='#D8A040', MUC2='#B87A28', MUC3='#8A5A1A', BUNG='#F6E6B8', VAN='#D6B070', LUC='#E8C23A')
    s = re.sub(r'<path d="' + re.escape(SUNG_GIUA) + r'[^>]*/>', '', s)
    y = ngoai_dau(392)
    mao = p('M-11,4 C-15,-10 -15,-22 -12,-32 C-21,-38 -20,-52 -10,-54 C-13,-64 -4,-74 4,-66 C11,-74 22,-66 18,-54 C27,-50 26,-36 16,-31 C19,-18 16,-4 11,4Z', '#D8322A', 3.2)
    mao += n_('M-4,-6 C-6,-22 -4,-36 -2,-50 M6,-8 C7,-20 8,-30 12,-40', 2.2, '#9C1E18') + e(0, 4, 13, 5, '#B8281F', 3)
    return G.dat(-17, 0, .92, s.rstrip() + G.dat(0, y + 2, 1.15, mao))


def si_ac():
    """411: quang mang bảy màu trong màn sáng "hóa thành vô số hỏa xà có cánh, bay lượn khắp nơi, không ngừng phun ra những ngọn lửa"; hỏa hệ yêu linh, hỏa linh trời sinh.
    Một con đại diện: thân rắn màu lửa (đỏ cam, bụng vàng), không đốm; đôi cánh là hai ngọn lửa mờ không viền mọc từ hai bên cổ; aura một ngọn lửa lớn; bay nên không bóng đất."""
    s = ran_mau('#F2662B', '#FFD36A', '#C4300F', '#FFF3B0', v='#E04A1C', thoi=False)
    s = re.sub(r'<ellipse[^>]*fill="#808080"[^>]*/>', '', s)
    # cánh lửa: dáng cánh màng (canh_thit) tô màu lửa, mép nhòe nhẹ, không viền; gốc nằm trong cổ như cánh thịt
    M = 'M40,-140 C64,-186 96,-222 134,-240 C158,-214 180,-172 186,-128 C170,-138 156,-138 146,-124 C136,-136 120,-134 112,-118 C100,-128 84,-124 74,-108Z'
    lua = (G.p(M, '#FF7A2A', 0) + G.dat(72, -150, .7, G.dat(-72, 150, 1, G.p(M, '#FFB23A', 0))) + G.dat(84, -158, .42, G.dat(-84, 158, 1, G.p(M, '#FFE27A', 0))))
    canh = f'<filter id="sia-cn" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.4"/></filter><g filter="url(#sia-cn)" opacity=".92">' + gan_canh(lua, 1.05) + '</g>'
    s = chen_sau_duoi(s, canh)
    return G.dat(0, -30, 1, aura_ngon('sia-nhoe', 6, -30, .92, .8) + s)


def yeu_quan_xa():
    """417: "một con quái xà màu đen có mào", thân dài ba bốn thước; "cái mào của nó được người khác đặc biệt luyện chế thành bộ dáng Thất Hà Liên".
    415: Thất Hà Liên là một nụ sen chưa nở cỡ miệng bát, "tản mát ra hào quang ba màu đỏ, vàng, xanh". Mào = nụ sen trên đỉnh đầu (đài xanh, cánh đỏ, búp vàng), quầng sáng ba màu mờ."""
    s = ran_mau('#34383F', '#585E6A', '#16181C', '#D8E04A', v='#454B56')
    t_, dau = tach_ran(s)
    hao = (f'<filter id="yqx-nhoe" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>'
           f'<g filter="url(#yqx-nhoe)" opacity=".55">{e(0, -44, 52, 56, "#7FD06A", 0)}{e(0, -46, 40, 44, "#FF8A6A", 0)}{e(0, -48, 26, 30, "#FFE27A", 0)}</g>')
    sen = p('M0,-6 C-26,-18 -32,-54 -4,-86 C-10,-56 -8,-30 0,-6Z', '#E0484A', 3) + G.lat(p('M0,-6 C-26,-18 -32,-54 -4,-86 C-10,-56 -8,-30 0,-6Z', '#E0484A', 3))
    sen += p('M0,-4 C-16,-22 -16,-58 0,-90 C16,-58 16,-22 0,-4Z', '#F6C84A', 3) + n_('M0,-14 L0,-74', 2, '#E09A2A')
    sen += p('M-26,2 C-30,-12 -22,-22 -10,-22 L0,-8 L10,-22 C22,-22 30,-12 26,2 Q0,10 -26,2Z', '#3F9A4A', 3)
    return G.dat(0, 0, .88, t_ + dau + G.dat(0, -306, 1, hao + sen))


def giao_ngan(can, luoi, x=84):
    """Giáo ngắn cầm tay (tâm bàn tay (x,-66)): cán ngắn, mũi lá."""
    return d.gay(x, -26, x, -168, 7, can) + G.p(f'M{x},-214 C{x + 13},-196 {x + 13},-180 {x + 6},-166 L{x - 6},-166 C{x - 13},-180 {x - 13},-196 {x},-214Z', luoi, 3.4) + G.n_(f'M{x},-204 L{x},-172', 2.2)


def roi_moc(x, y):
    """Nhuyễn tiên đen bóng đầy móc câu, tỏa khí xám trắng (463); gốc ở bàn tay (x, y), vung lên rồi cuộn."""
    d_ = f'M{x},{y - 10} C{x + 20},{y - 40} {x + 30},{y - 74} {x + 16},{y - 98} C{x + 6},{y - 114} {x + 16},{y - 132} {x + 38},{y - 128}'
    moc = ''.join(G.n_(f'M{a},{b_} l{dx},{dy} l{dx2},{dy2}', 2.6, '#17191F') for a, b_, dx, dy, dx2, dy2 in
                  ((x + 13, y - 30, 7, -2, 1, 5), (x + 24, y - 56, 7, 0, 0, 5), (x + 25, y - 82, 7, 2, -1, 5), (x + 11, y - 106, -7, 0, 0, -5), (x + 24, y - 129, 2, -7, 5, 0)))
    khi = f'<g opacity=".5" filter="url(#xv-khi)"><path d="{d_}" fill="none" stroke="#E2E2DA" stroke-width="18" stroke-linecap="round"/></g>'
    return khi + G.n_(d_, 5.6, '#17191F') + G.n_(d_, 1.6, '#5A5E68') + moc


def doi_n(b):
    return d.doi_(d.cham_neon(68, -153, 3.8) + d.cham_neon(27, -32.5, 3)) + d.cham_neon(0, -127, 4.4)


def xa_ve():
    """463: "Không chỉ có hai cái đầu rắn màu đỏ, mà còn có bốn cánh tay, trên người bao trùm một phiến lân giáp đen thui. Hai cánh tay ở phía trước cầm hai ngọn giáo ngắn màu xanh,
    hai tay phía sau cầm hai cây nhuyễn tiên đen thui bóng loáng, mặt trên đầy những móc câu sắc bén, tản ra khí tức xám trắng".
    Khôi lỗi: tay chân đồng sỉn, giáp vảy đen, hai đầu rắn đỏ sỉn trên cổ ngắn ghép đốt (user 2026-12-26: cổ không dài), mắt và chấm neon; không lưỡi."""
    D = d.DONG
    r = d.ran('#A8432C', '#C98A5A', '#5A1E14', d.NEON, v='#6A2F20')
    dau = r[r.index(DAU_RAN):]
    dau = re.sub(r'<ellipse [^>]*rx="3.8" ry="3.8" fill="#FFF"[^>]*/>', '', dau).replace('rx="4.8" ry="12.0" fill="#17191F"', f'rx="5" ry="6.6" fill="{d.NEON_SANG}"')
    dau = G.bo(dau, 'M-46 44Q0', 'M0 56V82')
    cop = lambda x: G.dat(x, -192 + 252 * .36, .36, dau, 0)
    co = ''.join(d.ong(f'M{q * 20},-158 C{q * 26},-170 {q * 32},-176 {q * 38},-182', 20, '#8A3A26') + G.n_(f'M{q * 14},-168 L{q * 30},-162 M{q * 22},-178 L{q * 38},-172', 2.6, '#3F1B14') for q in (-1, 1))
    GIAP = 'M-46,-164 L-20,-164 Q0,-148 20,-164 L46,-164 C56,-142 56,-118 52,-98 Q0,-88 -52,-98 C-56,-118 -56,-142 -46,-164Z'
    vay = ''.join(f'M{x - 8},{y} Q{x},{y + 8} {x + 8},{y} ' for i, y in enumerate(range(-150, -96, 10)) for x in range(-52 + (8 if i % 2 else 0), 60, 16))
    giap = G.cat('xv-vay', GIAP, G.n_(vay, 2.2, '#4A505C'), 3.6) + d.cham_neon(0, -127, 4.4)
    heads = giap + co + cop(-38) + cop(38)
    tren = lambda: d.ong('M44,-152 C76,-166 104,-176 126,-176', 17, D['dam']) + G.e(130, -178, 12, 12, D['vua'], 3.6) + roi_moc(132, -180)
    sau = '<filter id="xv-khi" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>' + tren() + G.lat(tren()) + G.lat(giao_ngan('#43351C', '#3F8FC8'))
    s = d.nguoi(D['vua'], D['dam'], D['dam'], D['sam'], heads, '#2A2D33', '#14161A', cam=giao_ngan('#43351C', '#3F8FC8'), sau=sau, them=d.doi_(d.cham_neon(27, -32.5, 3)), ao='#2A2D33')
    return s


def song_vi_xa():
    """714: "Song vĩ phỉ thúy xà", "tiểu xà", màu xanh biếc, nọc cực độc. Rắn nhỏ xanh phỉ thúy; HAI ĐUÔI tõe từ cùng một chóp đuôi, chạy gần song song (không mọc hai phía cuộn thân).
    Hai đuôi vẽ liền khối bằng lien_khoi (kẻ viền trước, tô sau) để chỗ tõe không có nét ngăn."""
    f = '#22B58A'
    s = ran_mau(f, '#DDF6EA', '#12705A', '#F2E04A', v='#18866A')
    c1 = K.cong([(60, -28, 27), (124, -26, 24), (172, -52, 18), (184, -102, 10), (166, -144, 1)])
    c2 = K.cong([(60, -28, 27), (124, -26, 24), (168, -44, 18), (206, -62, 12), (226, -100, 6), (214, -136, 1)])
    d1 = t.dai(c1, 1, -1)
    m = re.search(r'<path d="' + re.escape(d1) + r'"[^>]*/>', s)
    assert m, 'không thấy đuôi khung'
    s = s[:m.start()] + lien_khoi([d1, t.dai(c2, 1, -1)], f, 3.6, '#22262C') + s[m.end():]
    return G.dat(0, 0, .8, s)


def pha_hon_xa():
    """804: "một con tiểu xà quái dị, cả người đen thui, cái đầu vô cùng nhọn sắc, phía trên có một cái sừng nhỏ, trắng như tuyết, sắc bén tựa đao kiếm, trên người một cái vảy cũng không có, tỏa ra màu xanh đen"; bay giữa không trung.
    Thân trơn một màu (bỏ đốm, dải bụng, vạch bụng), đầu hình mũi giáo, sừng nhỏ như lưỡi dao; quầng xanh đen ôm dáng; lơ lửng, không bóng đất."""
    f = '#1C2632'
    s = d.thoi(K.ran(K.M(f, f, f, v=f, mat='#BFE6F6', vien='#4A6A86')), f, lambda x, y: '')      # viền xanh xám để khoanh thân đen không dính thành khối
    s = re.sub(r'<ellipse[^>]*fill="#808080"[^>]*/>', '', s)
    t_, _ = tach_ran(s)
    b = K.But('phx', '#4A6A86', K.NET)
    nhon = 'M0,-124 C26,-80 72,-34 72,10 C72,50 40,72 0,76 C-40,72 -72,50 -72,10 C-72,-34 -26,-80 0,-124Z'
    dau = b.p(nhon, f) + K.mat(b, '#BFE6F6', 1.0, 0, -4) + b.n_('M-28,46 Q0,58 28,46', 3.2) + b.e(-8, 22, 2.4, 3, '#0A0E14', 0) + b.e(8, 22, 2.4, 3, '#0A0E14', 0)
    sung = p('M-6,-112 C-6,-126 -3,-138 2,-150 C6,-136 7,-124 6,-112 Q0,-108 -6,-112Z', '#FBFDFF', 3)
    x = t_ + G.dat(0, -252, 1, dau + sung)
    q = d.quang(x, '#183A52', ((22, .2), (11, .34))).replace('height="482"', 'height="600"')      # lơ lửng: không cắt quầng ở mặt đất
    return G.dat(0, -34, .78, q + x)


def linh_cam_trang():
    """770: "một con linh cầm trắng như tuyết", có nữ tử ngồi trên, "nhanh như chớp bay đến", thu cánh lao xuống.
    Khung 06 chim xòe cánh user vẽ (user 2026-12-26: vẽ theo mẫu khung, không dùng bản vẽ bằng mã K.chim_xoe): lông trắng tuyết, đuôi và lông cánh trong xám lam nhạt, bụng trắng, mắt hổ phách, mỏ chân vàng giữ màu khung; đang bay nên nâng lên, không bóng đất."""
    s = G.to(G.doc('06'), {'#A9BBCD': '#F7F9FC', '#6F849B': '#C3CEDA', '#EDF2F7': '#FFFFFF'})
    return G.dat(0, -30, 1, d.T(s))


DS = [('Hỏa Long trùng', hoa_long_trung), ('thổ long', tho_long), ('long mã thú', long_ma_thu), ('ngưu giao long', ngu_giao), ('Thử Liệt thú', thu_liet),
      ('Lục Giao (kéo xe)', luc_giao), ('hải long thú', hai_long), ('cự kình hải thú', cu_kinh_mau), ('dị thú đầu cá', di_thu_mau), ('Hắc Giáp Thiên Long Thù', thien_long_thu),
      ('Nghiệt Long', nghiet_long), ('Giao Long màu bạc', giao_bac), ('Chân Long, Thiên Phượng', chan_long_thien_phuong), ('Hắc Nghê', hac_nghe),
      ('Giao Long Ngũ Trảo', giao_ngu_trao), ('Nanh Mã', nanh_ma), ('Long Mã', long_ma)]
DS2 = [('rắn xanh cánh thịt tím', ran_xanh_canh_tim), ('Kim quang mãng', kim_quang_mang), ('Kê quan giao', ke_quan_giao), ('Sí Ác', si_ac), ('Yêu Quan Xà', yeu_quan_xa),
       ('khôi lỗi xà vệ', xa_ve), ('song vĩ phỉ thúy xà', song_vi_xa), ('linh cầm trắng', linh_cam_trang), ('Phá Hồn xà', pha_hon_xa)]
LO = {'4-01': DS, '4-02': DS2}

def lo_ds(k):
    """Danh sách hình của lô k: lô 4-01, 4-02 ở file này; từ 4-03 mỗi lô một file dot4_NN.py có biến DS."""
    import importlib
    return LO[k] if k in LO else importlib.import_module('dot4_' + k.split('-')[1]).DS


if __name__ == '__main__':
    if sys.argv[1:2] == ['soi']:
        G.soi(sys.argv[2], lo_ds(sys.argv[3]), [int(x) for x in sys.argv[4:]] or None)
    else:
        for k in sys.argv[1:] or LO:
            G.bang(t.D, f'dot4-{k}', lo_ds(k), 5)
