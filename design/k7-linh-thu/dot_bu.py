"""Vẽ bù 19 mục linh thú (B7b, luật user 2026-12-25) và hình bóng không xác định. Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả.
  python3 -B dot_bu.py                          -> dot-bu-1.png, dot-bu-2.png
  python3 -B dot_bu.py soi <thư mục> [số...]    -> chụp riêng từng con gấp đôi"""
import math, pathlib
from types import SimpleNamespace as NS
import random
import re
import sys

import dot1_lai as dl
import dot2 as d
import ghep as G
import hoa_van_co as HV
import khung as K
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1] / 'k6-nhan-vat'))
import ve_nhan_vat as NV
import ve_lua_chon as t

V = d.VIEN


def sau_bong(s, x):
    """Chèn ngay sau bóng đất (lớp sau cùng của con vật)."""
    i = s.index('/>') + 2
    return s[:i] + x + s[i:]


def dong(s):
    """Đóng các nhóm còn hở sau khi cắt bỏ đầu khung."""
    return s + '</g>' * (len(re.findall(r'<g\b', s)) - s.count('</g>'))


def mo(ten, x, o=.5, n=7):
    return f'<filter id="{ten}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{n}"/></filter><g opacity="{o}" filter="url(#{ten})">{x}</g>'


# ---------- thú, chim ----------
def liet_phong():
    """531: "Phong huynh thân thể Linh Cầm", có đôi Phong Hỏa Sí; 524: loài phong, nổi tiếng tốc độ. Loài chim xanh gió, chót cánh màu lửa. Màu lông tự chọn theo thuộc tính phong."""
    s = G.to(G.doc('06'), {'#A9BBCD': '#6FC2B0', '#6F849B': '#2B7A74', '#EDF2F7': '#E6F6EC', '#E0A63A': '#FFC93A'})
    c = G.duong(s, 'M30,-140 C50,-200')
    lop = lambda k: G.cat(f'phong-hoa-{k}', c, G.p('M118,-290 L200,-290 L200,-100 L128,-100 C136,-130 112,-150 126,-176 C108,-196 124,-226 118,-290Z', '#F07A2C', 0) + G.p('M142,-290 L200,-290 L200,-100 L146,-100 C152,-140 134,-160 146,-186 C132,-210 146,-236 142,-290Z', '#FFC24A', 0))
    phan = s.split(f'd="{c}"')
    assert len(phan) == 3
    ra = phan[0]
    for k in (1, 2):
        j = phan[k].index('/>') + 2
        ra += f'd="{c}"' + phan[k][:j] + lop(k) + phan[k][j:]
    # user 2026-12-25: thêm chút gió quanh thân; luồng gió cuộn đầu, vòng sau và vòng trước chân, có dải mờ đi kèm
    def luong(P, w):
        """Một luồng gió: đi theo các đoạn bezier, thon nhọn hai đầu."""
        D = []
        for a, b, c_, e_ in P:
            for k in range(17):
                u = k / 16
                D.append(tuple((1 - u) ** 3 * a[q] + 3 * (1 - u) ** 2 * u * b[q] + 3 * (1 - u) * u * u * c_[q] + u ** 3 * e_[q] for q in (0, 1)))
        D = [p for k, p in enumerate(D) if not k or p != D[k - 1]]
        L, R = [], []
        for k, (x, y) in enumerate(D):
            (x0, y0), (x1, y1) = D[max(k - 1, 0)], D[min(k + 1, len(D) - 1)]
            n = math.hypot(x1 - x0, y1 - y0) or 1
            h = w / 2 * math.sin(math.pi * min(1, (k + .4) / len(D))) ** .7
            L.append(f'{x - (y1 - y0) / n * h:.1f},{y + (x1 - x0) / n * h:.1f}'); R.append(f'{x + (y1 - y0) / n * h:.1f},{y - (x1 - x0) / n * h:.1f}')
        return G.p('M' + ' L'.join(L + R[::-1]) + 'Z', '#F2FFFB', 1.8).replace(V, '#6DBFB2')
    guong = lambda P: [[(-x, y) for x, y in q] for q in P]
    tren = [[(-66, -286), (-96, -322), (-160, -326), (-184, -290)], [(-184, -290), (-198, -262), (-178, -240), (-166, -254)]]
    duoi = [[(-196, -118), (-170, -66), (-110, -46), (-58, -52)]]
    truoc_ = [[(-160, -22), (-100, 4), (-10, -2), (62, -20)], [(62, -20), (112, -32), (146, -34), (142, -54)], [(142, -54), (137, -70), (116, -64), (123, -50)]]
    phu = [[(-128, -38), (-96, -24), (-62, -22), (-32, -27)]]
    sau_ = luong(tren, 6) + luong(guong(tren), 6) + luong(duoi, 6) + luong(guong(duoi), 6)
    suong = mo('phong-mo', luong(tren, 30) + luong(guong(tren), 30) + luong(duoi, 34) + luong(guong(duoi), 34) + luong(truoc_, 34), .55, 8)
    return d.T(suong.replace('#F2FFFB', '#BDEBE1').replace('#6DBFB2', '#BDEBE1') + sau_ + ra + luong(truoc_, 7) + luong(phu, 5))


def la_mien():
    """1097: ma vật trong truyền thuyết, bán linh bán ma, xé rách không gian; 1121: yêu linh sinh từ thuở hỗn độn. Truyện không tả hình: nửa sáng (linh) nửa tối (ma), hai mắt hai màu là suy từ "bán linh bán ma"; dáng thú, sừng tự chọn."""
    sang, toi = '#DCE3F2', '#3C3358'
    s = G.to(G.doc('01'), {'#F0B72F': toi, '#B9822A': '#2A2340', '#FFE08A': '#7E74A6', '#D3DBE6': '#FFC94A', '#2B2729': '#221C33'})
    s = d.mat_tron(d.dau_soi(s, '#A79FC6', '#221C33'), '#FFC94A', .8)
    s = G.sau(s, 'M116,-114', d.duoi_bong(toi, '#2A2340'))
    s = d.lang(s, toi, '#A79FC6')
    dau = re.search(r'd="(M-?0(?:\.0)?,-232 C[^"]*)"', s).group(1)
    than = G.duong(s, d.THAN01)
    # nửa trái thân và mặt màu sáng, ranh giới uốn sóng
    s = G.sau(s, than, G.cat('mien-than', than, G.p('M-120,-190 L10,-190 C-6,-150 14,-120 -2,-90 C-14,-60 8,-40 0,10 L-120,10Z', sang, 0)))
    nua = G.p('M-120,-250 L2,-250 C-10,-226 10,-206 0,-186 L-8,-180 C-10,-166 -11,-154 -17,-143 C-26,-133 -33,-124 -32,-114 L-34,-60 L-120,-60Z', sang, 0)
    s = G.sau(s, dau, G.cat('mien-dau', dau, nua))
    sg = G.p('M22,-222 C30,-250 54,-262 62,-292 C78,-262 70,-230 48,-206Z', '#8B7BC8', 3.6)
    s = dl.tren_dau(s, sg + G.lat(sg.replace('#8B7BC8', '#F4F1E4')))
    s = s.replace('#FFC94A', '#7A4BE8', 1)      # mắt vẽ bên sáng hay bên tối đều được, chỉ cần hai màu khác nhau
    cum = ((-104, -150, 26), (52, -120, 26), (128, -120, 24), (-84, -60, 24), (118, -60, 22))
    dai = ((-88, -190, .8, -16), (128, -196, .7, 14), (-96, -90, .8, -24))
    return G.dat(0, 0, .96, d.aura_khoi(d.T(s), cum, dai, '#8E7CC9', 1.1) + d.T(s))


def am_thu_bon_mat():
    """567-568: cự thú đứng hai chân, tay cầm cự bổng, bốn mắt huyết quang, lông cứng dựng đứng màu đen, da dày; phun âm phong. Dáng vượn suy từ "cánh tay vung cự bổng".
    User 2026-12-25: lông chỉ gai gai như cự viên, Báo Lân Thú, không vẽ gai nhọn; bốn mắt vẽ đẹp hơn, thưa ra."""
    f = '#3B3A45'
    s = G.to(G.doc('04'), {'#53565F': f, '#757983': '#5A5966', '#6B6F79': '#26252E', '#B3A299': '#77727E', '#CDBDB3': '#94909A', '#7FD26A': '#F0303A'})
    a = s.index('<ellipse cx="82" cy="-170"'); b = s.index('</g>', a) + 4
    s = s[:a] + s[b:]                                            # bỏ tai vượn, chỗ đó là lông
    s = G.bo(s, 'M14,-194', 'M-14,-125', 'cx="28" cy="-174"', 'cx="28" cy="-173"', 'cx="24.6" cy="-179"')
    mat1 = G.p('M12,-170 C18,-186 34,-188 41,-176 C38,-161 20,-157 12,-170Z', '#F0303A', 3.2) + G.e(27, -172.5, 4, 7, V, 0) + G.e(30, -177, 2.4, 2.8, '#fff', 0)
    mat2 = G.p('M33,-196 C40,-206 53,-203 56,-192 C52,-183 39,-184 33,-196Z', '#F0303A', 3) + G.e(45.5, -194, 2.8, 5, V, 0) + G.e(47.6, -197, 1.7, 2, '#fff', 0)
    may = G.p('M8,-184 L31,-198 L30,-190 L10,-178Z', V, 0)
    mieng = G.p('M-26,-128 Q0,-134 26,-128 Q22,-112 0,-112 Q-22,-112 -26,-128Z', '#2A1518', 3.2) + ''.join(G.p(f'M{q - 4.5},-129 L{q},-144 L{q + 4.5},-129Z', '#fff', 2.2) for q in (-17, 17))
    i = s.rindex('</g>')
    m = G.dat(1, 4, 1, mat1) + G.dat(-3, 0, 1, mat2) + G.dat(-1, 2, 1, may)
    s = s[:i] + m + G.lat(m) + mieng + s[i:]
    # lông tay: mép ngoài răng cưa ngắn, cùng màu, liền với cánh tay
    rc = 'M80,-149 L95,-149 L93,-139 L107,-134 L102,-124 L114,-117 L106,-108 L115,-99 L106,-93 L111,-83 L101,-76'
    tay = G.p(rc + ' L88,-80 L88,-112 L80,-136Z', f, 0) + G.n_(rc, 3.6)
    s = G.truoc(s, '<path d="M76,-68', tay).replace('<g transform="translate(0,-66) scale(.86)"', G.lat(tay) + '<g transform="translate(0,-66) scale(.86)"', 1)
    phay = ''.join(G.n_(f'M{x - 5},{y - 5} Q{x + 1},{y - 1} {x},{y + 6}', 2.8, '#6B6A78') for x, y in ((-46, -142), (-52, -116), (-48, -92), (-24, -138), (0, -134), (24, -138), (46, -142), (52, -116), (48, -92), (-20, -58), (4, -53), (26, -60)))
    s = G.sau(s, 'cx="0" cy="-88" rx="31"', phay)
    bong_ = G.dat(88, -50, 1, G.p('M-7,40 L-9,-20 C-18,-70 -26,-120 -20,-150 C-10,-168 14,-168 22,-150 C28,-120 18,-70 9,-20 L7,40Z', '#7A5636', 3.6)
                  + G.n_('M-8,-40 L-12,-88 M8,-60 L12,-112 M-2,-92 L-4,-128', 3, '#54381F') + ''.join(G.e(x, y, 5, 5, '#54381F', 0) for x, y in ((4, -136), (-12, -112), (6, -30))), 20)
    s = G.truoc(s, '<path d="M76,-68', bong_)
    return d.T(s)


def la_hau():
    """1448: hình thể kinh người, nuốt được nhật nguyệt, trong người có không gian độc lập, thân chìm trong hắc vụ. Miệng khổng lồ như hố đen; dáng thú bốn chân tự chọn."""
    f, dam = '#4A4560', '#2E2A40'
    s = G.to(G.doc('01'), {'#F0B72F': f, '#B9822A': dam, '#FFE08A': '#6E6888', '#D3DBE6': '#FFD23A', '#2B2729': '#1D1A29'})
    s = s.replace(G.duong(s, d.THAN01), dl.THAN_THO, 1)
    s = G.sau(s, 'M116,-114', d.duoi_bong(f, dam))
    s = dong(s[:s.index(d.DAU01)])
    m = 'M-74,-150 C-40,-166 40,-166 74,-150 C82,-108 48,-66 0,-66 C-48,-66 -82,-108 -74,-150Z'
    # user 2026-12-25: bỏ trăng sao, miệng như hố đen: vành xoáy hút vào, giữa đen đặc
    xoay = lambda g, r0, r1, w, m_: G.n_('M' + ' L'.join(f'{(r0 + (r1 - r0) * u / 24) * 1.28 * math.cos(math.radians(g + u * 7)):.1f},{-112 + (r0 + (r1 - r0) * u / 24) * .86 * math.sin(math.radians(g + u * 7)):.1f}' for u in range(25)), w, m_)
    trong = G.p(m, '#3A2566', 0) + G.e(0, -112, 62, 41, '#2A1A4C', 0) + G.e(0, -112, 48, 32, '#1B1034', 0)
    trong += ''.join(xoay(g, 62, 33, 4.4, '#8A5CD6') for g in (0, 90, 180, 270)) + ''.join(xoay(g, 50, 31, 2.6, '#C9A8FF') for g in (45, 165, 285))
    trong += G.e(0, -112, 37, 25, '#B58CFF', 0) + G.e(0, -112, 34, 22.4, '#050409', 0)
    h = G.p('M0,-262 C64,-262 108,-226 108,-164 C108,-96 62,-52 0,-52 C-62,-52 -108,-96 -108,-164 C-108,-226 -64,-262 0,-262Z', f, 3.6)
    h += G.cat('hau-mieng', m, trong)
    rang = ''.join(G.p(f'M{x - 9},{-160.5 + abs(x) * .11:.1f} L{x},{-134 + abs(x) * .05:.1f} L{x + 9},{-160.5 + abs(x) * .11:.1f}Z', '#F4F0E2', 2.8) for x in (-56, -33, 33, 56))
    rang += ''.join(G.p(f'M{x - 7},{-69 - abs(x) * .28:.1f} L{x},{-90 - abs(x) * .2:.1f} L{x + 7},{-69 - abs(x) * .28:.1f}Z', '#F4F0E2', 2.8) for x in (-34, 34))
    mat_ = G.e(44, -196, 15, 12, '#FFD23A', 3.4) + G.e(43, -196, 4, 10, V, 0) + G.p('M20,-206 L66,-226 L68,-214 L24,-196Z', dam, 3)
    mui = G.e(9, -178, 4.6, 3.6, V, 0)
    sg = G.p('M48,-246 C58,-284 92,-290 98,-322 C122,-286 112,-240 84,-222Z', '#8D86A8', 3.6) + G.n_('M66,-258 Q80,-250 96,-252 M80,-278 Q94,-270 106,-274', 2.8, '#5F5978')
    s = d.T(G.dat(0, 0, .92, s + G.dat(-30, 0, 1, sg + G.lat(sg) + h + rang + mat_ + G.lat(mat_) + mui + G.lat(mui))))
    cum = ((-112, -150, 30), (60, -200, 28), (-100, -70, 30), (100, -80, 28), (96, -140, 26), (-88, -22, 26), (88, -30, 24), (20, -12, 26))
    dai = ((-104, -190, .9, -18), (100, -176, .8, 16))
    return d.aura_khoi(s, cum, dai, '#1B1728', 1.3) + s


def ngan_am():
    """1616: ám thú như cự lang, đuôi dài; 1617: Tam nhãn ám thú cao giai hơn, con mắt thứ ba phóng tia sáng; 1663: "Ngân sắc". Theo ám thú đã duyệt, đổi lông bạc; màu mắt tự chọn."""
    f, dam, yem = '#B4BCCB', '#7C8598', '#E6EAF1'
    s = G.to(G.doc('01'), {'#F0B72F': f, '#B9822A': dam, '#FFE08A': yem, '#D3DBE6': '#9A5CF0', '#2B2729': '#2A2A36'})
    s = d.mat_tron(d.dau_soi(s, yem, '#2A2A36'), '#9A5CF0', .7)
    s = G.sau(s, 'M116,-114', d.duoi_bong(f, dam))
    s = d.lang(s, f, yem)
    ba = G.p('M0,-222 C13,-212 13,-194 0,-184 C-13,-194 -13,-212 0,-222Z', '#D9B8FF', 3.4) + G.e(0, -203, 5.4, 9, '#7A2CE0', 0) + G.e(0, -203, 2.2, 6.4, V, 0) + G.e(2.4, -208, 1.9, 2.4, '#fff', 0)
    return d.T(dl.tren_dau(s, ba))


# ---------- giao, nhện, trùng ----------
def huyet_giao():
    """1392: "một yêu vật đầu giao, toàn thân màu đỏ", hiện ra từ huyết vụ. User 2026-12-25: vẽ con giao màu đỏ. Dáng giao chung; đỏ tươi cả bụng và sừng để khác Huyết Tuyến Giao (đỏ sẫm, bụng hồng, có khói)."""
    s = d.giao_('#9E1420', MUC='#DE2F35', MUC2='#A81C28', MUC3='#6E0F1A', BUNG='#F27A62', VAN='#B8242E', LUC='#FFD23A')
    return G.dat(-17, 0, .92, s.replace('#666D7E', '#8E1622').replace('#A6ABBE', '#E0605E'))


def tu_la():
    """2213: nhện toàn thân xanh như ngọc, quanh người mọc đầy lông cứng như cương châm. Mắt đỏ tự chọn. User 2026-12-25: lông vẽ bằng nét phẩy trên lưng và chân, không vẽ gai."""
    s = G.to(G.doc('15'), {'#FAFAF8': '#4DB992', '#35B377': '#E0363C', '#DEE0E3': '#2E8567'})
    s = G.bo(s, 'M0,-335', 'M14,-222 C26')                        # bỏ sợi tơ treo và vệt bóng xám của khung
    toi = '#1F6A52'
    # nét phẩy trên lưng: thon nhọn, tỏa từ giữa lưng ra, thưa, lệch hàng
    r = random.Random(3)
    phay = ''
    for (R, so, le) in ((34, 7, 0), (50, 9, 10), (66, 13, 0)):
        for i in range(so):
            a = math.radians(-8 + le / 2 + (196 - le) * i / (so - 1) + r.uniform(-3, 3))
            x, y = R * math.cos(a), -158 - R * .95 * math.sin(a)
            if abs(x) < 13 and y < -188:
                continue                                          # chừa hoa văn thoi giữa lưng
            phay += G.dat(round(x, 1), round(y, 1), 1, G.p('M-2.2,5 C-1.6,-1 0,-6 4,-10 C3.4,-4 2.6,1 2,5.4Z', toi, 0), round(90 - math.degrees(a) + (10 if x > 0 else -30), 1))
    s = G.sau(s, 'cx="0" cy="-160" rx="80"', phay)
    # nét phẩy trên chân: mọc từ mép chân, ngắn, xuôi xuống
    ch = ''
    for (x0, y0), (x1, y1), T_ in (((108, -205), (150, -84), (.2, .36, .52, .68)), ((112, -138), (140, -10), (.2, .36, .52, .68)), ((88, -90), (106, -2), (.25, .45, .65)), ((62, -60), (72, -2), (.35, .6)),
                                   ((56, -124), (104, -196), (.45, .68)), ((60, -96), (108, -138), (.45, .7))):
        for u in T_:
            x, y = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
            ch += G.n_(f'M{x:.1f},{y:.1f} q6,0 9,6', 2.8, toi)
    i = s.index('<ellipse cx="0" cy="-160"')                       # sau khi vẽ xong chân, trước thân
    return d.T(s[:i] + ch + G.lat(ch) + s[i:])


def trung_vuong():
    """2033-2036: hơn mười đầu Phệ Kim Trùng Vương hậu tuyển, răng nanh cắn được màn sáng. User 2026-12-25: trùng màu bạc, có gờ dọc cánh, hoa văn cổ màu bạc trên đỉnh đầu và trên cánh, theo dáng Tam Sắc Phệ Kim Trùng."""
    bac, dam, gio = '#C6CDD8', '#8791A2', '#F6F9FD'
    s = G.to(d.tam_sac(), {'#DDA93F': bac, '#D5D9E0': bac, '#878D98': bac, '#F6E9C6': gio, '#F2C75C': '#DCE1E9', '#C8923A': dam, '#A9782E': '#6C7586', '#E3B23C': bac,
                           '#F8D5DE': '#E3EEF8', '#E29DB2': '#9DB6CF'})
    s = s.replace('tamsac', 'trungvuong')
    xin = {'f': '#9AA5B8', 'sang': '#FFFFFF', 'vien': '#3E4656'}
    hv = G.dat(102, -142, .92, HV.moc_s(**xin), 8) + G.dat(50, -128, .8, HV.moc_s(**xin), -4) + G.dat(62, -200, .62, HV.moc_s(**xin), -20)
    vien = re.findall(r'<path d="M45,-246 C50,-258[^>]*fill="none" stroke="#2A2E33"[^>]*/>', s)
    assert len(vien) == 2, len(vien)
    s = s.replace(vien[0], hv + vien[0])
    return s[:s.rindex('</g>')] + HV.ba_nhanh(0, -98, .4, 0, **xin) + '</g>'


def anh_trung():
    """1327-1328: cổ thú, trùng thú sống thành đàn hơn trăm con, sợ công pháp lôi. Truyện không tả hình: bọ cánh cứng màu bóng tối, mép tan thành bóng mờ (suy từ chữ "ảnh"); hoa văn cổ theo quy tắc cổ thú."""
    s = G.to(G.doc('18'), {'#E3B23C': '#4B4468', '#F3D06A': '#6A6190', '#B9822A': '#322C49', '#D8392F': '#E9E4FF', '#F4F6FA': '#4B4468', '#5A1F1C': '#1D1830'})
    s = G.bo(s, 'rx="3.4" ry="3.4"')
    xin = {'f': '#A5864C', 'sang': '#C6AC76'}
    s = G.truoc(s, '<path d="M-84,-66', HV.doi(G.dat(78, -122, .6, HV.moc_s(**xin), 68)))
    s = d.T(s)
    cum = ((-112, -80, 26), (112, -80, 26), (-90, -160, 26), (90, -160, 26), (-108, -22, 26), (108, -22, 26), (0, -6, 26), (-56, -4, 24), (56, -4, 24))
    dai = ((-72, -196, .95, -14), (76, -198, .95, 14), (6, -214, .9, 2), (-118, -120, .8, -22), (120, -120, .8, 22))
    # user 2026-12-25: bóng tối tỏa rộng hơn: quầng lớn nhạt dần ra ngoài, dải bóng vươn dài, vũng bóng loang trên đất
    xa = G.e(0, -112, 158, 132, '#2B2342', 0) + G.e(0, -6, 184, 20, '#2B2342', 0)
    xa += ''.join(G.dat(x, y, c, G.p('M-26,20 C-34,-20 8,-34 -6,-72 C-10,-88 0,-104 12,-114 C10,-90 24,-76 20,-50 C18,-24 12,-10 28,20Z', '#2B2342', 0), g) for x, y, c, g in
                  ((-104, -178, 1.05, -38), (-48, -214, 1.1, -14), (52, -212, 1.15, 16), (108, -174, 1, 40), (-126, -92, .66, -62), (128, -88, .7, 60)))
    gan = G.e(0, -104, 128, 112, '#1D1830', 0)
    return mo('at-1', xa, .42, 15) + mo('at-2', gan, .4, 13) + d.aura_khoi(s, cum, dai, '#2B2342', 1.4) + s.replace('#D8D1BF', '#3A3350')


def canh_trung(x, y, k, goc, sang, dam, gan):
    """Cánh côn trùng: gốc thon ở (x, y), đầu cánh tròn, gân tỏa từ gốc; goc âm = hất lên."""
    phien = 'M0,0 C22,-30 74,-50 122,-42 C152,-36 160,-12 142,6 C116,30 46,24 0,0Z'
    c = G.p(phien, sang, 3.6 / k) + G.p('M14,-3 C40,-24 80,-36 116,-31 C136,-27 140,-11 128,0 C102,17 50,14 14,-3Z', dam, 0)
    c += G.n_('M4,-1 C46,-16 92,-24 138,-22 M4,0 C48,-2 94,-4 140,-5 M4,1 C44,9 80,12 114,12 M74,-21 L88,-40 M96,-4 L112,-23 M84,-3 L98,13', 2.4, gan)
    return G.dat(x, y, k, c, goc)


def linh_van(x, y, r, goc, mau='#F6D27A'):
    """Linh văn trên một đốt: vòng cung ôm theo khối đốt, hai đầu vuốt nhọn rồi cuộn vào, giữa có một hạt thoi; goc = hướng phần đốt lộ ra."""
    c = G.p('M12,-34 C32,-24 36,22 12,34 C24,18 24,-16 12,-34Z', mau, 0)
    c += G.n_('M13,-33 C4,-38 -4,-30 1,-23 C4,-19 10,-22 8,-26 M13,33 C4,38 -4,30 1,23 C4,19 10,22 8,26', 2.6, mau)
    c += G.p('M7,0 L12,-8 L17,0 L12,8Z', mau, 0)
    return G.dat(x, y, r / 43, c, goc)


def minh_trung_no():
    """2146: toàn thân đỏ rực; 2153: sâu quái dị đỏ thẫm như lửa, khắp người phủ linh văn vàng kim nhạt, hai mắt xanh biếc, có cánh (rung đôi cánh rồi biến mất), ánh lửa trên thân bùng lên khi tự bạo.
    User 2026-12-25: cánh mọc ở đốt ngực sát đầu, một cánh trước thân, một cánh sau thân; linh văn vẽ lại, ôm theo từng đốt."""
    b = K.M('#C8242C', '#F0604A', '#7E1018', '#7E1018', '#2FD0B0', V)
    s = K.tam(b)
    s = re.sub(r'<ellipse [^>]*rx="5\.5" ry="5\.5"[^>]*/>', '', s)      # bỏ đốm của khung, nhường chỗ linh văn
    dot = [(168, -62, 22), (140, -38, 30), (98, -34, 36), (48, -38, 40), (-4, -46, 43), (-46, -78, 45), (-56, -130, 45)]
    ke = dot[1:] + [(-62, -186, 60)]
    for (x, y, r), (x1, y1, _) in zip(dot, ke):                  # chèn ngay sau đốt, đốt kế tiếp sẽ che phần khuất
        m = re.search(rf'<ellipse cx="{x}(?:\.0)?" cy="{y}(?:\.0)?" rx="{r}(?:\.0)?"[^>]*/>', s)
        s = s[:m.end()] + linh_van(x, y, r, math.degrees(math.atan2(y - y1, x - x1))) + s[m.end():]
    sau_ = canh_trung(-16, -104, 1.36, -54, '#F7C98C', '#DE7434', '#A8481E')
    truoc_ = canh_trung(-30, -88, 1.34, -21, '#FFDDA6', '#F0914A', '#B9531F')
    i = s.index('<g transform="translate(-62,-186)')
    s = s[:i] + truoc_ + s[i:]
    s = G.bo(s, 'M-13 30Q')                                       # bỏ nụ cười của khung tằm
    s += G.dat(-62, -160, 1, G.p('M-20,-4 Q0,2 20,-4 Q16,14 0,14 Q-16,14 -20,-4Z', '#4A0E14', 3.2) + ''.join(G.p(f'M{q - 4},-2 L{q},9 L{q + 4},-2Z', '#fff', 2) for q in (-11, 0, 11)))
    s = sau_bong(s, sau_)
    lua_ = ''.join(G.e(x, y, r, r, '#FF8A3A', 0) for x, y, r in ((-62, -186, 92), (-50, -100, 62), (10, -52, 56), (70, -46, 54), (130, -48, 52)))
    return d.T(G.dat(-14, 0, 1, mo('no-1', lua_, .34, 12) + s))


# ---------- quỷ vật, ma khí ----------
def am_quy():
    """945: quỷ vật nhỏ do âm khí ngưng kết, độc giác, giơ nanh múa vuốt, bị chém thì hóa hắc vụ; 1415: bóng đen, mồm đầy răng nhọn. Thân dưới tan thành khói, mắt xanh nhạt tự chọn."""
    f = '#3A3D4C'
    khoi_ = 'M-46,-150 C-60,-110 -48,-80 -34,-58 C-24,-40 -34,-26 -52,-20 C-30,-8 2,-14 8,-34 C10,-22 22,-12 42,-12 C30,-24 36,-46 44,-66 C56,-96 58,-120 46,-150Z'
    tay = d.ong('M42,-138 C76,-146 92,-164 100,-190', 17, f) + ''.join(G.p(f'M{x - 5},{y + 4} L{x + a},{y - 30} L{x + 6},{y + 2}Z', '#D9DDE6', 2.6) for x, y, a in ((90, -200, -12), (102, -204, 2), (113, -199, 14))) + G.e(101, -194, 15, 13, f, 3.6)
    s = d.bong(66) + mo('aq-1', G.p(khoi_, '#23252F', 26), .4, 9) + tay + G.lat(tay) + G.p(khoi_, f, 3.6) + G.n_('M-20,-104 Q-8,-88 -18,-68 M18,-112 Q28,-92 18,-70', 3, '#5C6074')
    sg = G.p('M-17,-88 C-16,-124 -6,-152 14,-176 C16,-144 24,-114 17,-88 C12,-78 -12,-78 -17,-88Z', '#D9DDE6', d.VD) + G.n_('M-13,-104 Q2,-96 18,-106 M-7,-126 Q6,-120 17,-127', 4, '#9AA0AE')
    mat_ = G.p('M14,8 C26,-22 54,-24 64,-10 C58,20 30,30 14,8Z', '#BFF5D8', 4.4) + G.e(40, 2, 5, 9, V, 0)
    dau = G.dat(0, -192, .74, G.p(d.MAT_NGUOI, f, d.VD) + mat_ + G.lat(mat_) + d.rang(36, 50, 34, n=7) + sg)
    return d.T(s + dau)


def bang_sat():
    """1385: từ băng tuôn hắc khí, ngưng thành hắc sắc vụ cầu mười trượng; cơ thể vươn ra hắc sắc xúc tu, băng đen dưới đất bay lên. Mắt xanh băng tự chọn."""
    f = '#33374A'
    r = random.Random(4)
    vien = [(108 + r.uniform(-9, 9), a) for a in range(0, 360, 30)]
    P = [(k * math.cos(math.radians(a)), -186 + k * .96 * math.sin(math.radians(a))) for k, a in vien]
    dc = f'M{(P[-1][0] + P[0][0]) / 2:.0f},{(P[-1][1] + P[0][1]) / 2:.0f}' + ''.join(f' Q{x * 1.1:.0f},{-186 + (y + 186) * 1.1:.0f} {(x + X) / 2:.0f},{(y + Y) / 2:.0f}' for (x, y), (X, Y) in zip(P, P[1:] + P[:1])) + 'Z'
    vt = ''.join(d.voi(x, y, g, L, c, 12, f, '#565C78', cuon=1.6) for x, y, g, L, c in ((-92, -150, -118, 96, 1), (92, -140, 112, 104, -1), (-84, -232, -58, 92, -1), (88, -236, 60, 86, 1)))
    bang_ = lambda x, k, g: G.dat(x, 0, k, G.p('M-20,4 L-26,-34 L-8,-84 L14,-60 L24,-24 L18,4Z', '#4C5570', 3.6) + G.p('M-8,-84 L-4,-36 L-26,-34Z', '#8E9CC0', 0) + G.p('M-8,-84 L14,-60 L-4,-36Z', '#6C789C', 0) + G.n_('M-26,-34 L-4,-36 L24,-24 M-4,-36 L-8,-84 M-4,-36 L0,4', 2.6), g)
    s = d.bong(110) + bang_(-84, .78, -14) + bang_(88, .84, 14) + bang_(-30, .96, -5) + bang_(38, .9, 6)
    s += mo('bs-1', G.e(0, -186, 134, 128, '#1E2130', 0), .42, 12) + vt + G.p(dc, f, 3.6)
    s += ''.join(G.n_(q, 4, '#565C78') for q in ('M-70,-236 C-40,-262 6,-262 30,-244 C44,-232 30,-220 18,-230', 'M-78,-140 C-52,-112 -10,-108 6,-124', 'M44,-116 C72,-126 86,-150 80,-176'))
    mat_ = G.p('M18,-184 C32,-210 62,-214 78,-202 C70,-176 38,-166 18,-184Z', '#A8E6FF', 3.6) + G.e(49, -191, 5, 10, '#14324A', 0)
    # user 2026-12-25: thêm một xúc tu vươn về phía trước, to hơn, gốc tròn bám trên mặt khối
    truoc_ = d.voi(-24, -108, -168, 98, 1, 17, f, '#565C78', cuon=1.6, tron=True)
    return d.T(G.dat(0, 0, .96, s + mat_ + G.lat(mat_) + G.dat(0, -166, .9, d.rang(0, 34, 26)) + truoc_))


def ma_dau():
    """2112: trong mây đen, vô số khối cầu sáng đen xì, mỗi khối chứa ảo ảnh một con quỷ, to nhỏ, trắng đen, cất tiếng kêu quái dị. User 2026-12-25: mây đen mờ, trong đó nhiều khối cầu nhỏ (quỷ trắng, quỷ đen xen kẽ)."""
    def cau(x, y, r, mau, ma, ten):
        q = 'M-52,10 C-60,-46 -30,-74 0,-74 C30,-74 60,-46 52,10 C48,40 40,52 44,78 L24,58 L10,84 L-6,58 L-24,82 L-30,54 L-46,70 C-40,48 -48,36 -52,10Z'
        mt = G.p('M10,-14 C18,-36 38,-38 44,-24 C42,-2 20,4 10,-14Z', ma, 0)
        quy = G.p(q, mau, 3.6 / (r / 100)) + mt + G.lat(mt) + G.e(0, 28, 15, 21, ma, 0)
        return G.dat(x, y, r / 100, mo(f'md-{ten}', G.e(0, 0, 112, 112, '#5A2C8A', 0), .5, 9) + G.e(0, 0, 100, 100, '#241B38', 3.6 / (r / 100)) + G.e(0, 0, 84, 84, '#3A2C5C', 0) + f'<g opacity=".92">{quy}</g>' + G.n_('M-78,-34 C-68,-62 -44,-78 -20,-84', 7, '#B79CE8'))
    # user 2026-12-25: đám mây đen mờ là chính, bên trong là nhiều khối cầu nhỏ; một làn mây mỏng phủ phía trước
    khoi_ = lambda ds: ''.join(G.e(x, y, r, r * .82, '#1C1828', 0) for x, y, r in ds)
    may = mo('md-may', khoi_(((-112, -84, 66), (-36, -60, 74), (52, -62, 78), (122, -90, 62), (-130, -168, 62), (128, -176, 64), (-78, -230, 70), (20, -250, 74), (94, -232, 60), (0, -154, 108))), .58, 13)
    may += mo('md-loi', khoi_(((-84, -110, 48), (10, -96, 60), (88, -124, 50), (-92, -196, 46), (58, -206, 54), (-14, -188, 62))), .5, 9)
    cum = ((-108, -200, 32, 0), (-20, -240, 26, 1), (78, -222, 36, 0), (-48, -160, 40, 1), (44, -148, 30, 0), (122, -140, 26, 1), (-122, -100, 26, 1), (-32, -72, 30, 0), (70, -70, 38, 1))
    khoi_cau = ''.join(cau(x, y, r, *(('#E9E6F2', '#241B38') if k == 0 else ('#4C4468', '#E4572E')), f'c{n}') for n, (x, y, r, k) in enumerate(cum))
    mong = mo('md-truoc', khoi_(((-86, -62, 52), (16, -48, 62), (108, -76, 46), (-130, -140, 34), (10, -196, 36))), .34, 12)
    return d.T(may + khoi_cau + mong)


# ---------- khôi lỗi ----------
def tu_huyet():
    """1411: khôi lỗi rất lớn, thân ánh hôi bạch, luyện chế thô sơ, lộ cả kim loại, sáu con mắt đỏ; 1423: tay cầm búa lớn. User 2026-12-25: kim loại xám trắng theo truyện (không ngả tím theo tên); chấm neon theo mẫu khôi lỗi, mắt đỏ theo truyện."""
    b = dict(sam='#3A3D42', dam='#7E838A', vua='#A9ADB2', sang='#CBCDCE', vien='#E8E9E6')
    mat_ = ''.join(G.e(x, y, a, a * .86, '#FF2E2E', 4) + G.e(x, y, a * .4, a * .4, '#FFD9C8', 0) for x, y, a in ((31, 22, 14), (45, -8, 11), (30, -34, 9)))
    m = d.doi_(mat_) + G.n_('M-30,60 L30,60 M-20,52 L-20,68 M-7,52 L-7,68 M7,52 L7,68 M20,52 L20,68', 5)
    va = G.p('M-92,-14 L-56,-22 L-52,30 L-84,38Z', '#90959C', 4.4) + ''.join(G.e(x, y, 3.6, 3.6, b['sam'], 0) for x, y in ((-82, -6), (-64, -10), (-62, 22), (-78, 28)))
    dinh = G.p('M-76,-56 L-46,-92 L46,-92 L76,-56 L60,-46 L-60,-46Z', b['vua'], d.VD) + ''.join(G.e(x, -70, 4.4, 4.4, b['vien'], 2.6) for x in (-44, 0, 44))
    bua = G.p('M-5,72 L-5,-118 L5,-118 L5,72Z', '#5A4030', 3.6) + G.p('M4,-116 C30,-124 48,-140 58,-154 C74,-118 74,-80 58,-46 C48,-60 30,-74 4,-80Z', '#B9BCC2', 3.6) + G.n_('M50,-138 C61,-112 61,-86 50,-62', 3, '#83878F') + G.p('M-20,-114 L10,-120 L10,-76 L-20,-82Z', b['vua'], 3.6)
    s = d.nguoi(b['sang'], b['sang'], b['vua'], b['dam'], d.dau_nguoi(b['sang'], va + m + dinh, tai=False), b['vua'], b['dam'], cam=G.dat(84, -66, .92, bua, 16), nam=16, to_tay=1.12)
    va2 = G.p('M-42,-138 L-20,-134 L-22,-108 L-44,-110Z', '#90959C', 3) + ''.join(G.e(x, y, 2, 2, b['sam'], 0) for x, y in ((-37, -132), (-25, -129), (-39, -114), (-27, -112)))
    s = d.khop_nguoi(s, b)
    s = G.truoc(s, '<g transform="translate(0,-222)', va2)
    return d.quang(s, '#D6D8DE') + s


def ac_quy():
    """770: hai thượng cổ khôi lỗi cao chừng hai trượng, mặt mũi hung dữ, mặt không biểu tình. Tên "ác quỷ": sừng, nanh; màu theo mẫu khôi lỗi vàng đồng sỉn."""
    b = d.DONG
    sg = G.p('M34,-82 C40,-122 74,-132 82,-168 C104,-124 98,-84 70,-54Z', b['vien'], d.VD) + G.n_('M46,-98 Q64,-92 84,-98 M62,-124 Q76,-118 92,-124', 4, b['dam'])
    may = G.p('M12,-4 C28,-30 52,-40 74,-36 L66,-16 C48,-20 30,-10 18,8Z', b['dam'], 4)
    m = d.mat_neon_nguoi(False) + may + G.lat(may) + G.p('M-14,40 Q0,24 14,40 Q8,48 0,46 Q-8,48 -14,40Z', b['vua'], 4)
    m += G.p('M-40,58 Q0,50 40,58 Q34,80 0,80 Q-34,80 -40,58Z', b['sam'], 4) + ''.join(G.p(f'M{q - 7},{58 if v > 0 else 78} L{q},{58 + v if v > 0 else 78 + v} L{q + 7},{58 if v > 0 else 78}Z', '#E4D9B8', 3) for q, v in ((-28, 24), (28, 24), (-12, -20), (12, -20)))
    m += G.n_('M-70,34 Q-58,50 -62,70 M70,34 Q58,50 62,70', 4, b['sam'])
    s = d.nguoi(b['sang'], b['sang'], b['vua'], b['dam'], d.dau_nguoi(b['sang'], m + sg + G.lat(sg)), b['vua'], b['dam'], vuot=b['vien'], to_tay=1.1)
    return d.khop_nguoi(s, b)


# ---------- tộc ----------
def gia_luan():
    """1830: nửa dưới là thú, nửa trên là người, khoác chiến giáp, ba đầu sáu tay; đầu giữa thanh tú, hai đầu bên dữ như ác quỷ; sáu tay cầm binh nhận khác nhau; mặt lạnh, thân tỏa hung sát khí. Màu lông, giáp tự chọn."""
    f, giap, dam = '#5B4A66', '#3E4254', '#23252F'
    s = G.to(G.doc('01'), {'#F0B72F': f, '#B9822A': '#3C3046', '#FFE08A': '#5B4A66', '#2B2729': '#23252F'})
    s = dong(G.bo(s[:s.index(d.DAU01)], 'M-28,-100'))
    than = G.duong(s, d.THAN01)
    ao_giap = G.p('M-90,-134 L170,-190 L176,-96 C120,-76 60,-84 40,-70 C10,-60 -40,-60 -90,-78Z', giap, 3.4) + G.n_('M-80,-92 C-30,-76 20,-78 48,-92 C90,-106 140,-100 172,-112', 4, '#C9A45A') + G.n_('M52,-150 L58,-84 M100,-168 L104,-88', 3, dam)
    s = G.sau(s, than, G.cat('gl-giap', than, ao_giap))
    da = '#E6CDBE'
    tay = lambda dd, x, y: d.ong(dd, 14, da) + G.e(x, y, 10, 10, da, 3.2)
    kiem = lambda x, y, g: G.dat(x, y, 1, G.p('M-4,12 L-4,-14 L4,-14 L4,12Z', '#5A4030', 2.8) + G.p('M-11,-20 L11,-20 L11,-13 L-11,-13Z', '#C9A45A', 2.8) + G.p('M-7,-20 L-6,-74 L0,-88 L6,-74 L7,-20Z', '#C4CCD8', 3), g)
    dao = lambda x, y, g: G.dat(x, y, 1, G.p('M-4,14 L-4,-20 L4,-20 L4,14Z', '#5A4030', 2.8) + G.p('M-6,-20 C-8,-50 -4,-76 14,-92 C22,-64 20,-40 8,-20Z', '#AEB6C4', 3), g)
    bua = lambda x, y, g: G.dat(x, y, 1, G.p('M-4,16 L-4,-66 L4,-66 L4,16Z', '#5A4030', 2.8) + G.p('M2,-64 C18,-68 28,-76 34,-84 C44,-62 44,-42 34,-24 C28,-32 18,-40 2,-44Z', '#AEB6C4', 3), g)
    # thân người đặt ở ức con thú, tâm (0,0) = eo
    hai = lambda x: G.lat(x) + x
    ng = kiem(-92, -128, -30) + bua(92, -126, 28) + hai(d.ong('M30,-84 C58,-92 76,-108 90,-124', 14, da) + G.e(92, -126, 10, 10, da, 3.2))
    ng += dao(104, -64, 58) + G.lat(kiem(104, -64, 62)) + hai(d.ong('M34,-70 C60,-66 82,-62 100,-64', 14, da) + G.e(104, -64, 10, 10, da, 3.2))
    quy = lambda ten: G.p(d.MAT_NGUOI, '#6C7A78', 6) + d.mat_ng('#FF5A2A', lom='#241A1E') + d.rang(42, 46, 30, n=6) + G.p('M36,-86 C40,-116 62,-124 66,-150 C86,-116 82,-84 62,-62Z', '#D9CDB4', 6)
    ng += hai(G.dat(66, -134, .41, quy('p'), 16))
    # user 2026-12-25: eo chưa hợp lý: thân người thắt eo, dưới đai là váy giáp xòe phủ lên ức thú để hai phần liền nhau
    ng += G.p('M-27,-12 C-30,-36 -44,-62 -36,-92 C-20,-100 20,-100 36,-92 C44,-62 30,-36 27,-12Z', giap, 3.6) + G.n_('M0,-92 L0,-18 M-32,-62 Q-16,-48 0,-56 Q16,-48 32,-62', 3, '#C9A45A')
    ta = lambda d: G.p(d, giap, 3.4)
    ben = ta('M-28,-12 C-46,0 -58,18 -62,40 L-44,36 L-34,50 L-14,-4Z') + G.n_('M-54,32 L-44,28 L-35,40', 2.6, '#C9A45A')
    ng += ben + G.lat(ben)
    ng += ta('M-22,-8 L22,-8 L28,34 L0,58 L-28,34Z') + G.n_('M-23,30 L0,50 L23,30 M0,-4 L0,30', 2.8, '#C9A45A')
    ng += G.p('M-30,-22 Q0,-12 30,-22 L31,-6 Q0,6 -31,-6Z', '#C9A45A', 3.2) + G.e(0, -9, 8, 8, '#9C3A3A', 3)
    ng += G.lat(dao(76, -10, 112)) + kiem(76, -10, 108) + hai(d.ong('M36,-78 C56,-58 66,-34 73,-14', 14, da) + G.e(76, -10, 10, 10, da, 3.2) + G.p('M26,-98 C46,-104 62,-92 62,-72 C50,-66 38,-68 30,-78Z', giap, 3.4))
    toc = 'M-98,30 C-112,-10 -104,-60 -78,-92 C-54,-122 54,-122 78,-92 C104,-60 112,-10 98,30 C90,14 86,-8 80,-28 C52,-34 20,-48 4,-72 C-14,-44 -48,-32 -78,-28 C-86,-8 -90,14 -98,30Z'
    giua = G.p('M-96,-10 C-108,50 -100,96 -84,120 L-60,90 L60,90 L84,120 C100,96 108,50 96,-10Z', '#2B2636', 6) + G.p(d.MAT_NGUOI, '#F1DCCF', 6) + d.mat_ng('#8FA8C8', False) + G.n_('M-12,56 L12,56', 5) + G.p(toc, '#2B2636', 6) + G.p('M-12,-74 L0,-104 L12,-74 L0,-58Z', '#C9A45A', 5)
    ng += G.dat(0, -138, .5, giua)
    s = G.dat(0, 0, .84, s) + G.dat(-25, -108, 1.16, ng)      # user 2026-12-25: thân thú nhỏ lại, thân người to lên cho liền lạc
    return d.T(G.dat(6, 0, .9, mo('gl-1', re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{6}"', r'\1="#6E6A7C"', re.sub(r'id="|url\(#', lambda m: m[0] + 'm', s)), .55, 11) + s))


def ma_ky():
    """1829: kỵ sĩ dữ tợn cưỡi ma thú; ma thú dưới chân bao quanh hắc vân, thân khoác thú giáp; 1831: chiến giáp, tay ngưng hắc sắc trường nhận. Giống ma thú, màu tự chọn."""
    f, giap, dam = '#6A3A44', '#3A3E4C', '#1F2129'
    s = dl.soi_nen(f, '#4A2630', '#8C5560', '#FF5A2A', dam, .75)
    s = G.sau(s, 'M116,-114', d.duoi_bong(f, '#4A2630'))
    s = d.lang(s, f, '#8C5560')
    than = G.duong(s, d.THAN01)
    s = G.sau(s, than, G.cat('mk-giap', than, G.p('M-90,-134 L170,-190 L176,-96 C130,-78 80,-92 44,-72 C10,-60 -40,-60 -90,-78Z', giap, 3.4) + G.n_('M-80,-88 C-30,-74 20,-76 48,-90 C90,-106 140,-98 172,-110', 4, '#9C3A3A') + G.n_('M92,-166 L96,-90 M132,-168 L134,-92', 3, dam)))
    dau = G.p('M-52,-206 C-40,-226 -20,-234 0,-234 C20,-234 40,-226 52,-206 L30,-196 L12,-186 L0,-158 L-12,-186 L-30,-196Z', giap, 3.4) + G.p('M-8,-226 L0,-262 L8,-226 L0,-206Z', '#9C3A3A', 3.2)
    s = dl.tren_dau(s, dau)
    # kỵ sĩ ngồi giữa lưng, đùi và chân bên này thả trước hông thú, đầu thú che phía trước
    da = '#7E8794'
    ks = G.p('M-26,-4 C-34,-36 -34,-64 -28,-86 C-10,-94 14,-94 30,-86 C36,-60 34,-30 28,-2Z', giap, 3.6) + G.n_('M0,-88 L0,-6 M-26,-58 Q0,-44 28,-58', 3, '#9C3A3A')
    # user 2026-12-25: trường đao vẽ lại: lưỡi cong đen, sống đao có ngạnh, bản sáng dọc lưỡi (quay ra ngoài), cán quấn dây, chuôi vòng
    nhan = G.dat(66, -56, .98, G.p('M-4.5,26 L-4.5,-20 L4.5,-20 L4.5,26Z', '#4A2A2C', 2.8) + G.n_('M-4,-10 L4,-4 M-4,2 L4,8 M-4,14 L4,20', 2.2, '#C9A45A')
                 + G.e(0, 33, 7.5, 7.5, '#C9A45A', 2.8) + G.e(0, 33, 2.6, 2.6, '#4A2A2C', 0)
                 + G.p('M-7,-26 C-9,-60 -10,-86 -6,-104 L-18,-112 L-5,-118 C-1,-138 12,-156 36,-168 C36,-146 34,-128 29,-108 C22,-76 16,-48 9,-26Z', '#2A2D38', 3.4)
                 + G.p('M9,-30 C16,-50 22,-76 29,-108 C33,-126 35,-144 35,-162 C27,-144 24,-128 20,-108 C15,-80 9,-54 2,-30Z', '#AEB8D6', 0)
                 + G.n_('M-1,-36 C-2,-68 0,-96 6,-118 C10,-132 16,-142 24,-152', 2.4, '#9C3A3A')
                 + G.p('M-17,-20 Q-14,-30 0,-28 Q14,-30 17,-20 Q8,-18 0,-14 Q-8,-18 -17,-20Z', '#C9A45A', 2.8), 34)
    ks += nhan + d.ong('M28,-76 C48,-74 58,-66 64,-58', 15, giap) + G.e(66, -56, 10.5, 10.5, da, 3.2) + G.p('M16,-92 C38,-100 52,-86 50,-68 C38,-62 26,-66 18,-76Z', giap, 3.4)
    mu = G.p('M-104,10 C-112,-70 -58,-116 0,-116 C58,-116 112,-70 104,10 L72,-8 Q0,-30 -72,-8Z', giap, 6) + G.lat(G.p('M60,-86 C72,-124 100,-132 104,-164 C130,-120 122,-76 92,-50Z', '#D9CDB4', 6)) + G.p('M60,-86 C72,-124 100,-132 104,-164 C130,-120 122,-76 92,-50Z', '#D9CDB4', 6) + G.p('M-12,-116 L12,-116 L10,-30 L0,-14 L-10,-30Z', '#9C3A3A', 5)
    ks += G.dat(0, -128, .47, G.p(d.MAT_NGUOI, da, 6) + d.mat_ng('#FF3A2A', lom='#241A1E') + d.rang(50, 38, 24, n=6) + mu)
    ks += d.ong('M12,-6 C34,-2 40,18 36,44', 21, giap) + G.p('M26,40 L50,40 C52,54 50,60 44,62 L18,62 C18,52 22,46 26,40Z', dam, 3.4)
    s = G.truoc(s, d.DAU01, G.dat(90, -156, 1, ks))
    may = lambda o, n, k, m, ten: mo(ten, ''.join(G.e(x, y, r * k, r * k * .72, m, 0) for x, y, r in ((-96, -4, 30), (-62, 0, 34), (-20, 2, 34), (24, 0, 34), (66, -4, 34), (106, -8, 34), (140, -12, 28))), o, n)
    # user 2026-12-25: cả thú và mây lơ lửng, không bóng đất
    return G.dat(-22, -20, .9, may(.45, 9, 1.15, '#1B1826', 'mk-1') + d.T(s) + may(.62, 5, .8, '#2A2438', 'mk-2'))


def linh_toc():
    """1237: thủy nhân óng ánh, nam nhân toàn thân ngân quang không rõ diện mục, hỏa nhân toàn thân hỏa diễm; 1242: Ngũ Hành Linh Tộc.
    User 2026-12-25: ba người theo dáng nhân vật cơ bản (khung A của bộ nhân vật), biến đổi theo hệ ngũ hành (thủy, kim, hỏa)."""
    def nguoi_(**k):
        c = NS(ten='', ta='', nu=False, ho=False, vai=(1, 1), tran=False, mat=None, rau=None, rau_kieu='ram', co_ao='cheo', phu=(), co=1, da2=None, may=None, lot=None, ngoai=None, tui=False, mong='#2A2E33', moi='#C9525C')
        c.__dict__.update(k)
        return NV.A(c)
    # Thủy: nữ, tóc và áo như nước, gợn sóng trên áo, giọt nước trên đầu
    thuy = nguoi_(nu=True, kieu='xoa', da='#CDEEFB', toc='#2F9FD8', ao='#63C4EC', ao_d='#3794C4', vien='#E6F8FF', dai='#2778AE', giay='#2778AE', co_ao='v')
    thuy += ''.join(G.n_(f'M{x},{y} q11,-10 22,0 t22,0 t22,0', 4, '#E6F8FF') for x, y in ((-42, -52), (-20, -30)))
    thuy += G.p('M-58,-97 Q0,-86 58,-97 L62,-72 Q0,-61 -62,-72Z', '#BDEBFB', 3.6) + G.p('M-8,-78 C-16,-52 -22,-40 -26,-22 L-10,-26 L-4,-48 L4,-24 L20,-24 C14,-44 8,-60 6,-78Z', '#BDEBFB', 3.2)   # dây lưng xanh nhạt
    tai = G.n_('M92,-252 L92,-240', 3) + G.p('M92,-242 C86,-230 80,-222 80,-214 C80,-206 86,-202 92,-202 C98,-202 104,-206 104,-214 C104,-222 98,-230 92,-242Z', '#CFF4FF', 3.4) + G.e(87, -214, 3, 4, '#fff', 0)
    thuy += tai + G.lat(tai)                                        # khuyên tai giọt nước
    # Kim: nam, tóc bạc, giáp vai và đai kim loại, ánh bạc quanh người
    kim = nguoi_(kieu='quan', da='#E4E8EF', toc='#9AA5B8', ao='#C3CBD8', ao_d='#8A95AA', vien='#F6F8FB', dai='#D9DFEA', giay='#6E788C', co_ao='dung')
    vai = G.p('M42,-212 C74,-218 98,-196 104,-164 C86,-160 66,-166 52,-180Z', '#EEF1F6', 3.6) + G.n_('M60,-200 Q82,-194 94,-174', 3, '#8A95AA')
    mao = G.p('M-50,-386 L-56,-430 L-32,-410 L-20,-446 L0,-418 L20,-446 L32,-410 L56,-430 L50,-386 Q0,-400 -50,-386Z', '#E4E9F2', 3.6) + G.p('M-50,-386 Q0,-400 50,-386 L48,-372 Q0,-386 -48,-372Z', '#C9A45A', 3.2)
    mao += G.e(0, -403, 8, 9, '#6FA8DC', 2.8) + ''.join(G.e(x, y, 4.5, 4.5, '#C9A45A', 2.4) for x, y in ((-56, -430), (-20, -446), (20, -446), (56, -430)))   # mão đầu
    dai_ = G.p('M-58,-97 Q0,-86 58,-97 L62,-72 Q0,-61 -62,-72Z', '#E4E9F2', 3.6) + G.n_('M-59,-91 Q0,-80 59,-91 M-61,-78 Q0,-67 61,-78', 2.6, '#C9A45A') + G.p('M-15,-92 L15,-92 L19,-78 L0,-62 L-19,-78Z', '#F6F8FB', 3.2) + G.e(0, -79, 6, 6, '#6FA8DC', 2.6)   # đai bạc kim
    kim += dai_ + mao
    kim = mo('lt-kim', G.e(0, -200, 118, 215, '#F4F7FF', 0), .8, 14) + kim + vai + G.lat(vai) + G.p('M-44,-62 L-36,-34 L-26,-58Z M30,-50 L40,-24 L48,-48Z', '#F6F8FB', 0)
    # Hỏa: nam, tóc là ngọn lửa, áo đỏ cam, gấu áo liếm lửa
    hoa = nguoi_(kieu='xu', da='#FFD9B0', toc='#F0602A', ao='#E8562A', ao_d='#B23A1C', vien='#FFC24A', dai='#FFC24A', giay='#8E2A18', co_ao='ho', mat='may_kiem')
    toc_lua = G.p('M-94,30 C-108,-10 -114,-36 -106,-58 C-126,-74 -130,-100 -118,-126 C-112,-104 -100,-96 -88,-96 C-96,-132 -82,-164 -54,-186 C-58,-156 -46,-140 -32,-134 '
                  'C-38,-176 -12,-208 12,-236 C6,-198 26,-178 40,-156 C52,-166 62,-180 62,-200 C88,-174 98,-138 88,-110 C102,-108 114,-118 122,-134 C132,-98 122,-70 104,-54 C114,-32 108,-4 94,30 '
                  'C86,10 84,-8 76,-26 L54,-40 L36,-28 L16,-48 L-6,-30 L-28,-48 L-48,-28 L-76,-26 C-84,-8 -86,10 -94,30Z', '#F0602A', 3.6)
    toc_lua += G.p('M-66,-52 C-76,-84 -68,-108 -52,-126 C-50,-104 -34,-92 -18,-94 C-26,-130 -10,-156 4,-176 C4,-142 28,-124 38,-100 C50,-108 60,-120 62,-134 C76,-108 76,-78 62,-54 L40,-62 L22,-50 L2,-70 L-20,-52 L-44,-66Z', '#FFC24A', 0)
    toc_lua = G.dat(0, -280, 1, toc_lua)                            # tóc là ngọn lửa, không thêm lửa sau lưng
    gau = G.p('M-98,-18 C-74,-30 -76,-52 -64,-70 C-60,-46 -42,-44 -36,-28 C-22,-46 -16,-66 0,-86 C4,-60 24,-52 34,-30 C44,-44 56,-52 62,-72 C74,-48 78,-30 98,-18 C40,-2 -40,-2 -98,-18Z', '#FFC24A', 0)
    hoa = hoa + toc_lua + gau
    dung = lambda x, y, k, n: G.dat(x, y, k, '<ellipse rx="100" ry="14" fill="#808080" opacity=".28"/>' + n)
    # khung nhân vật dùng nét không co giãn (đậm bết khi ảnh web thu nhỏ): đổi sang nét thường, giữ độ dày ở cỡ gốc
    def net_thuong(n, k):
        def doi(m):
            t = m[0].replace(' vector-effect="non-scaling-stroke"', '')
            return re.sub(r'stroke-width="([\d.]+)"', lambda w: f'stroke-width="{float(w[1]) / k:.1f}"', t)
        return re.sub(r'<[^>]*vector-effect="non-scaling-stroke"[^>]*>', doi, n)
    kim, hoa, thuy = net_thuong(kim, .52), net_thuong(hoa, .52), net_thuong(thuy, .62)
    return dung(-106, -14, .52, kim) + dung(106, -14, .52, hoa) + dung(0, 6, .62, thuy)


def thien_muc():
    """1297: cự nhân ba mươi trượng, đầu màu vàng, mặt lộ răng nanh, vai mang Hắc Mộc Bổng, cơ bắp cuồn cuộn, thân có vô số con mắt bạch kim lớn nhỏ không đều; 1298: mắt ngân bạch là đã thành niên. Khố da thú tự chọn theo cự nhân cùng giống (1245)."""
    da, sam = '#E0B04A', '#A87A26'
    con = lambda x, y, r, g=0: G.dat(x, y, r / 10, G.p('M-13,0 Q0,-14 13,0 Q0,14 -13,0Z', '#FFFFFF', 3 / (r / 10)) + G.e(0, 0, 5.4, 6, '#B9C6D6', 1.6 / (r / 10)) + G.e(0, 0, 2.2, 3, V, 0), g)
    m = d.mat_ng('#B9C6D6') + G.n_('M-7,40 Q0,45 7,40', 4.4) + G.p('M-34,58 Q0,50 34,58 Q28,76 0,76 Q-28,76 -34,58Z', '#4A1F22', 4.4) + ''.join(G.p(f'M{q - 7},72 L{q},42 L{q + 7},72Z', '#FFF8E6', 3.4) for q in (-22, 22))
    m += G.dat(0, -46, 1.5, con(0, 0, 13)) + G.p('M-20,-96 C-16,-124 -4,-134 8,-142 C8,-128 16,-116 20,-96Z', '#4A3420', 5)
    khoi = G.n_('M0,-146 L0,-108 M-38,-126 Q-20,-114 -2,-122 M38,-126 Q20,-114 2,-122', 3, sam)
    mat_than = con(-22, -140, 9, -8) + con(21, -143, 7, 10) + con(-2, -112, 10, 4) + con(-32, -108, 6.4, 12) + con(30, -112, 7.6, -10)
    kho = G.p('M-54,-88 Q0,-76 54,-88 L64,-46 L48,-52 L38,-36 L22,-48 L6,-32 L-10,-48 L-26,-36 L-40,-52 L-62,-44Z', '#6E5138', 3.6) + ''.join(G.p(f'M{x},{y} l7,-3 l3,7 l-7,4Z', '#46301C', 0) for x, y in ((-40, -64), (-16, -60), (12, -64), (36, -62)))
    bong_ = G.dat(84, -66, 1, G.p('M-7,34 L-8,-30 C-20,-90 -24,-140 -18,-168 C-8,-184 14,-184 22,-168 C28,-140 20,-90 9,-30 L7,34Z', '#2F2B33', 3.6) + G.n_('M-10,-60 L-13,-116 M8,-80 L12,-132 M0,-110 L-2,-150', 3, '#5A5462') + ''.join(G.e(x, y, 4.6, 4.6, '#5A5462', 0) for x, y in ((6, -154), (-12, -134), (4, -56))), 14)
    s = d.nguoi(da, da, da, da, d.dau_nguoi(da, m), to_tay=1.42, them=khoi + mat_than + kho, cam=bong_, nam=14)
    tay = con(-77, -122, 7, 58) + con(-84, -98, 5.6, 82) + con(73, -126, 6.6, -52) + con(-28, -30, 6.4) + con(30, -32, 7)
    return G.truoc(s, '<g transform="translate(0,-222)', tay)


def bong_khong_ro():
    """Hình bóng không xác định: khối sương xám không có đầu, chân, cánh để khỏi gợi loài nào; chỉ có hai đốm sáng nhạt."""
    m = '#6E7480'
    ngoai = 'M-86,-6 C-124,-26 -128,-82 -104,-116 C-116,-168 -76,-222 -26,-226 C10,-256 74,-236 88,-190 C124,-164 128,-108 108,-78 C126,-40 100,-8 64,-2 C20,8 -46,8 -86,-6Z'
    s = mo('bkr-1', G.dat(0, -4, 1.08, G.p(ngoai, m, 0)), .34, 12) + mo('bkr-2', G.p(ngoai, m, 0), .8, 5)
    s += mo('bkr-3', G.n_('M-70,-60 C-40,-30 20,-34 34,-64 C42,-84 16,-94 8,-76 M-62,-164 C-44,-196 2,-204 22,-186 M52,-40 C78,-52 86,-84 74,-104', 9, '#9298A4'), .7, 2.4)
    s += mo('bkr-4', G.e(-30, -138, 10, 8, '#F1ECE0', 0) + G.e(30, -138, 10, 8, '#F1ECE0', 0), .9, 2.6)
    return G.dat(0, -52, 1, s)                                      # user 2026-12-25: lơ lửng cao khỏi mặt đất, không bóng


DS = [('Liệt Phong Thú', liet_phong), ('Âm thú', am_thu_bon_mat), ('Ngân sắc Tam nhãn ám thú', ngan_am), ('La Miên Thú', la_mien), ('La Hầu Thú', la_hau),
      ('Tu La Thù', tu_la), ('huyết giao', huyet_giao), ('trùng vương (Phệ Kim Trùng)', trung_vuong), ('Ảnh trùng thú', anh_trung), ('minh trùng tự bạo', minh_trung_no),
      ('Âm Quỷ', am_quy), ('băng sát yêu vương', bang_sat), ('Thiên Ngoại Ma Đầu', ma_dau), ('tử huyết khôi lỗi', tu_huyet), ('Khôi lỗi ác quỷ', ac_quy),
      ('Già Luân Chiến Ma', gia_luan), ('Vạn Tượng Ma Kỵ', ma_ky), ('Linh tộc', linh_toc), ('Thiên Mục Cự Nhân', thien_muc), ('Hình bóng không xác định', bong_khong_ro)]

# user 2026-12-25: con lơ lửng (Ma Kỵ, Ma Đầu, hình bóng) không có bóng đất
khong_bong = lambda ve: lambda: re.sub(r'<ellipse[^>]*fill="#D8D1BF"[^>]*/>', '', ve())
DS = [(ten, khong_bong(ve) if ve in (ma_dau, ma_ky, bong_khong_ro) else ve) for ten, ve in DS]

if __name__ == '__main__':
    if sys.argv[1:2] == ['soi']:
        G.soi(sys.argv[2], DS, [int(x) for x in sys.argv[3:]] or None)
    else:
        G.bang(t.D, 'dot-bu-1', DS[:10], 5)
        G.bang(t.D, 'dot-bu-2', DS[10:], 5)
