"""Hạng B, lô 2b: 14 món đỉnh, chung, bát, hồ lô, sơn, phiên, đồ trên khung K8. ch. = số file data/chapters, đã mở chương gốc. Chạy: python3 hang_b2.py -> hang-b2.png"""
import math, random
import khung_vat as K
from khung_vat import P, L, C, E, R, G, Mau, o, xuat, NET
from hang_a import phu, nho, hao
from khung_moi import cat

def doi(x): return x + G(x, 'matrix(-1 0 0 1 160 0)')
def bo(s, *ds):               # bỏ chi tiết của khung mà truyện không tả
    for d in ds: assert d in s, d; s = s.replace(d, '')
    return s
def suong(id_, ds, mau, dam=.7, nhoe=6):
    return f'<filter id="{id_}" filterUnits="userSpaceOnUse" x="-30" y="-30" width="220" height="220"><feGaussianBlur stdDeviation="{nhoe}"/></filter><g filter="url(#{id_})" opacity="{dam}">' + ''.join(E(x, y, a, b, mau, 0) for x, y, a, b in ds) + '</g>'

def cong(pts, n=14):          # đường cong mượt qua các điểm (Catmull-Rom)
    q, ra = [pts[0]] + list(pts) + [pts[-1]], []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i-1:i+3]
        for k in range(n):
            t = k / n; ra.append(tuple(.5*(2*b[z] + (c[z]-a[z])*t + (2*a[z]-5*b[z]+4*c[z]-d[z])*t*t + (3*b[z]-a[z]-3*c[z]+d[z])*t**3) for z in (0, 1)))
    return ra + [pts[-1]]
def day(ds): return 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in ds)
def hon(kieu, x, y, k, g=0, c='#8FA4B8', v='#33404F', mat='#1B222B'):
    """Hồn phách / quỷ: đầu tròn, thân thuôn liền xuống đuôi. A đuôi cuộn, B đuôi tách hai dải, C đuôi khói kéo dài. g: góc nghiêng, đuôi hướng xuống khi g = 0."""
    than = {'A': 'M-11 0 C-11 -15 11 -15 11 0 C11 12 9 20 3 27 C-2 33 1 39 7 37 C11 36 10 31 7 31 C15 28 17 39 9 43 C-2 47 -12 38 -9 27 C-7 19 -11 11 -11 0 Z',
            'B': 'M-11 0 C-11 -15 11 -15 11 0 C11 13 9 20 9 28 C9 35 13 40 18 43 C8 44 2 38 0 30 C-2 38 -8 47 -18 48 C-12 42 -10 36 -9 28 C-8 20 -11 12 -11 0 Z',
            'C': 'M-11 0 C-11 -15 11 -15 11 0 C11 14 5 20 5 30 C5 40 13 44 9 60 C6 50 -6 46 -6 32 C-6 20 -11 13 -11 0 Z'}[kieu]
    tay = P('M-10 6 Q-18 8 -19 1 Q-14 3 -10 -1 Z M10 6 Q18 8 19 1 Q14 3 10 -1 Z', c, 2, v)
    mt = P('M-7 -4 L-2 -1.5 L-6 2 Z M7 -4 L2 -1.5 L6 2 Z', mat, 0) + E(0, 7, 2.6, 3.8, mat, 0)
    return G(tay + P(than, c, 2.4, v) + mt, f'translate({x} {y}) rotate({g}) scale({k})')

def tu_ngon():
    """Khung 19. ch.1842, 1848: tiểu đỉnh màu tím, trên đỉnh có tử văn; ch.2032: ký hiệu vàng bạc bay ra, tầng ánh sáng tím. Nét chữ trên thân là nét giả."""
    m = Mau('#8D5CC4', '#64399B', '#C9A5EC')
    s = bo(K.dinh(m), P('M58 96 Q80 80 102 96 Q80 116 58 96 Z', m.p)) + phu(((0, 54, 96, 1.7), (2, 80, 101, 1.8), (3, 106, 96, 1.7)), '#EBD8FF', 1.9)
    return nho(hao(s, ('#9A4DFF', 10, 7, .7), ('#E6CCFF', 4, 3, 1)), .88)
def dan_hon():
    """Khung 20. ch.62: chuông nhỏ bằng đồng cầm vừa bàn tay, chế tác tinh xảo, họa tiết hài hòa, thành chuông ẩn hiện vết máu nhạt; ch.333: phát ánh sáng trắng nhàn nhạt."""
    m = Mau('#C08A4A', '#8F6230', '#E2B877')
    than = 'M80 24 Q114 26 116 60 Q118 94 140 110 Q80 126 20 110 Q42 94 44 60 Q46 26 80 24 Z'
    mau_ = cat(than, ''.join(P(d, '#A8322C', 0) for d in ('M52 62 Q62 58 66 68 Q64 80 58 84 Q50 76 52 62 Z', 'M60 82 Q64 92 60 100 Q55 92 60 82 Z', 'M94 70 Q104 66 106 78 Q100 88 94 84 Q90 76 94 70 Z', 'M78 88 Q84 92 80 99 Q74 95 78 88 Z')))
    s = K.chung(m) + f'<g opacity=".5">{mau_}</g>'
    return nho(hao(s, ('#CFCBBE', 8, 6, .8), ('#FFFFFF', 4, 3, 1)), .84)
def ngan_chung():
    """Khung 20. ch.718: tiểu chung màu bạc, phóng lớn thành cự chung, thả sóng âm màu bạc; ch.560: quanh thân phát ngân quang chói mắt. Bỏ tua vì là cự chung treo."""
    m = Mau('#DDE3EA', '#A9B3C0', '#F4F7FA')
    s = K.chung(m); s = s[:s.index(P('M76 126 Q74 142 66 154 L73 153 L76 158 L80 154 L84 158 L87 153 L94 154 Q86 142 84 126 Z', m.p, 3))] + P('M70 117 Q80 134 90 117 Z', m.t, 3)
    song = ''.join(doi(L(f'M{80-r*.9:.0f} {70-r*.42:.0f} Q{80-r*1.12:.0f} 72 {80-r*.9:.0f} {74+r*.42:.0f}', c, w)) for r, c, w in ((62, '#8E9DB2', 4), (73, '#A9B6C8', 3.4), (84, '#C6D0DD', 2.8)))
    return nho(song + G(hao(s, ('#A9BAD2', 9, 6, .75), ('#FFFFFF', 4, 3, 1)), 'translate(16 14) scale(.8)'), .94)
def hon_nguyen_bat(kieu='A'):
    """Không phải bát ăn. ch.377: "pháp bảo hình tròn màu vàng đất" đạp dưới chân để bay, bành trướng phủ hoàng quang như khôi giáp; ch.390: phi mang hình lưỡi liềm vàng chém ra, hóa vòng tròn mấy trượng.
    Vật tròn dẹt bay và chém được, hợp với cái chũm chọe (bạt): suy luận. A chũm chọe, B đĩa nông lòng chảo, C chũm chọe có quang nhận lưỡi liềm."""
    c, t, n, v = '#C79A48', '#96702C', '#E8C67E', '#6E501C'
    def vat(cy=84):
        s = E(80, cy + 6, 66, 31, t) + E(80, cy, 66, 31, c) + cat(f'M14 {cy} A66 31 0 0 1 146 {cy} A66 31 0 0 1 14 {cy} Z', P(f'M112 {cy-40} Q138 {cy+4} 84 {cy+40} H160 V{cy-40} Z', t, 0)) + E(80, cy, 66, 31, 'none')
        if kieu == 'B': return s + E(80, cy + 1, 50, 21, t, 3) + E(80, cy + 5, 42, 15, n, 0)
        return s + E(80, cy, 48, 21.5, 'none', 2.4, v) + P(f'M52 {cy} C54 {cy-30} 106 {cy-30} 108 {cy} A28 12 0 0 1 52 {cy} Z', n) + E(80, cy - 20, 7, 3.6, t, 2.6)
    s = hao(G(vat(), 'rotate(-16 80 84)'), ('#F2B632', 10, 7, .75), ('#FFF0BE', 4, 3, 1))
    if kieu == 'C':
        nh = P('M4 84 C2 28 74 -10 140 20 C86 14 32 36 4 84 Z', '#F7CE4E', 0) + P('M156 76 C158 132 86 170 20 140 C74 146 128 124 156 76 Z', '#F7CE4E', 0)
        return nho(hao(nh, ('#FFD75E', 3, 4, .7)) + G(s, 'translate(13 14) scale(.84)'), .94)
    return nho(s, .92)
def tu_hon_bat(kieu='A'):
    """Khung 21. ch.326: bát đen nhánh như mực, chuyên chứa hồn phách nguyên thần tu sĩ; ch.334: chứa hơn trăm hồn phách, tiếng quỷ khóc, hắc vụ vờn quanh. Hồn phách bay lên từ miệng bát (user 2026-12-30)."""
    mau_ = dict(c='#B9C9D8', v='#3B4A5C')
    ho = hon(kieu, 80, 22, .92, 4, **mau_) + hon(kieu, 44, 38, .68, -16, **mau_) + hon(kieu, 117, 36, .72, 16, **mau_)
    vu = suong('th1', ((80, 62, 58, 22),), '#3A3D4C', .7, 7)
    b = G(K.bat(Mau('#363944', '#1F2129', '#666C80')), 'translate(16 38) scale(.8)')
    truoc = P('M62 91 A36 8 0 0 0 98 91 L104 86 A48 13.6 0 0 1 56 86 Z', 'none', 0)
    return nho(vu + hao(b, ('#2B2E3C', 7, 6, .65)) + hao(ho, ('#8FB4DA', 4, 4, .6)) + truoc + suong('th2', ((34, 142, 24, 10), (126, 142, 24, 10)), '#3A3D4C', .5, 7), .94)
def ho_lo_sa():
    """Khung 22. ch.2245, 2304, 2411: hồ lô vàng nhạt cao cỡ một tấc, hoa văn trong suốt bên ngoài, đảo ngược thì hạt cát óng ánh chui ra; ch.2251: cát hóa đám mây vàng nhạt. DB: nắp dính chặt thân."""
    m = Mau('#F0DDA0', '#D3B768', '#C79A3E')
    s = bo(K.binh(m), L('M96 90 Q114 100 108 120', m.p, 5)) + phu(((1, 56, 122, 1.7), (3, 80, 128, 1.7), (0, 102, 118, 1.6), (2, 80, 64, 1.3)), '#FFF9E2', 2)
    r = random.Random(5); cat_ = ''
    for i in range(46):       # cát xoáy quanh bụng bình
        g = i / 46 * 2.05 * math.pi - .4; a, b = 64 + r.uniform(-7, 7), 26 + r.uniform(-5, 5)
        cat_ += C(round(80 + a*math.cos(g), 1), round(112 + b*math.sin(g) - 10*math.cos(g), 1), round(r.uniform(1.3, 2.7), 1), r.choice(('#E9C34E', '#C9962B', '#F7DF8E')), .9, '#8A6418')
    return nho(suong('hl', ((80, 114, 70, 24),), '#F3D98A', .7, 5) + hao(s, ('#F2CF6B', 7, 6, .75), ('#FFF8DC', 3, 2.5, 1)) + cat_, .9)
def nui(m): return K.son(m)
def cuc_son():
    """Khung 24, hai tòa. ch.2086: hai tòa Cực Sơn; ch.2124: Nguyên Từ Cực Sơn đen nhánh, dải sáng màu tro. Hai tòa cùng màu đen: suy luận, truyện chỉ tả rõ một."""
    m = Mau('#4B4F59', '#2F323A', '#24262D'); t = lambda x, y, k: G(hao(K.son(m), ('#A3A9B4', 9, 6, .8), ('#E3E6EB', 3, 3, .9)), f'translate({x} {y}) scale({k})')
    return t(56, 14, .6) + t(2, 44, .68)
def thien_trong():
    """Khung 24. ch.674: ngọn núi nhỏ màu đen nằm gọn lòng tay, dưới đáy khắc ba chữ vàng kim nhạt; ch.739: hắc quang. Nghiêng để thấy đáy; ba chữ là nét giả."""
    than = K.son(Mau('#444751', '#292B33', '#5C606C'))
    day = E(80, 136, 70, 15, '#33363F', 3.6) + phu(((0, 48, 137, 1.35), (2, 80, 139, 1.45), (3, 112, 137, 1.35)), '#F0D27A', 2.4)
    return nho(hao(G(than, 'translate(0 -2)') + day, ('#3C404E', 9, 6, .75)), .88)
def am_la(kieu='A'):
    """Khung 25. ch.989: phiên kỳ xanh nhạt (đạm lục sắc); ch.986: hắc vụ, một đám quỷ đầu vặn vẹo bay ra từ phiên. Cả bộ 18 cây, vẽ một. Đuôi quỷ thuôn, hướng về mặt phiên."""
    m = dict(c='#6FA58E', v='#2F5548', mat='#17352B')
    q = hon(kieu, 22, 44, .82, -38, **m) + hon(kieu, 138, 52, .86, 40, **m) + hon(kieu, 26, 104, .66, -62, **m)
    return nho(suong('al', ((28, 74, 24, 38), (132, 80, 24, 38), (80, 138, 44, 14)), '#4E7F6C', .5) + q
        + hao(K.phien(Mau('#A9D9B4', '#5E8F6E', '#4F8A66')), ('#6FCB92', 6, 5, .7), ('#EAFFF0', 3, 2.5, 1)), .92)
def van_yeu():
    """Khung 25. ch.1053: phiên kỳ u tối, u quang bao phủ, trong mặt phiên yêu ảnh tràn ngập như vô số yêu xà, quỷ quái. Sắc tím lam của yêu ảnh: suy luận."""
    m = Mau('#33364A', '#22242F', '#6C7196'); vai = 'M42 36 H118 L114 92 L80 128 L46 92 Z'
    ran = lambda d, w, c: L(d, c, w)
    anh = cat(vai, ''.join(ran(d, w, c) for d, w, c in (('M50 60 C64 48 68 72 82 60 C92 50 102 58 108 52', 7.5, '#7F86BE'), ('M54 84 C62 72 74 94 86 80 C96 70 100 86 110 76', 7.5, '#666CA0'), ('M64 104 C72 94 80 110 94 98', 6.5, '#7F86BE')))
        + ''.join(E(x, y, 7, 5.5, c, 0) + C(x + 1.5, y - 1, 1.7, '#FFD86B', 0) for x, y, c in ((103, 53, '#7F86BE'), (103, 77, '#666CA0'), (94, 98, '#7F86BE'))))
    s = bo(K.phien(m), L('M53 50 H107 L104 88 L80 113 L56 88 Z', m.p, 4)) + anh + P(vai, 'none') + R(36, 31, 88, 11, m.p, 5) + C(80, 16, 5, m.p, 2.4)
    return nho(hao(s, ('#3E4270', 11, 7, .75), ('#A7ACDA', 3, 3, .7)), .88)
def giao(pts, w, chan, dau, V='#143A2A', X='#239063', B='#C9F0C4', S='#0F6B48'):
    """Giao long: thân là dải thon hai đầu dọc đường cong pts (đuôi -> cổ), vây lưng, bụng sáng, chân ba móng; dau = (góc, cỡ, lật)."""
    q = cong(pts); n = len(q) - 1; ph = []
    for i in range(n + 1):
        a, b = q[max(0, i-1)], q[min(n, i+1)]; d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; ph.append((-(b[1]-a[1])/d, (b[0]-a[0])/d))
    rong = lambda i: w * min(1, .12 + 1.5 * i/n) * (1 - .22 * max(0, i/n - .7)/.3)
    le = lambda k: [(q[i][0] + ph[i][0]*rong(i)*k, q[i][1] + ph[i][1]*rong(i)*k) for i in range(n + 1)]
    vay = ''.join(P(day([le(-.85)[i-3], (le(-1.95)[i-4]), le(-.85)[i+2]]) + ' Z', S, 1.6, V) for i in range(8, n - 5, 6))
    than = P(day(le(-1) + le(1)[::-1]) + ' Z', X, 2.6, V) + P(day(le(.25) + le(.8)[::-1]) + ' Z', B, 0)
    duoi = P(f'M0 0 Q-4 -8 -12 -9 Q-8 -4 -10 0 Q-8 4 -12 9 Q-4 8 0 0 Z', S, 1.8, V); g0 = math.degrees(math.atan2(q[4][1]-q[0][1], q[4][0]-q[0][0]))
    ch = ''.join(G(L('M0 0 Q5 4 4 10', V, 6) + L('M0 0 Q5 4 4 10', X, 3) + L('M4 10 L-1 15 M4 10 L5 16 M4 10 L10 14', V, 2.4), f'translate({x} {y}) rotate({g}) scale({k})') for x, y, g, k in chan)
    g, k, lat = dau; x, y = q[-1]
    # đầu nhìn nghiêng, mõm hướng +x: bờm, sừng, hàm há, nanh, râu
    d = (P('M-4 -8 Q-16 -12 -20 -6 Q-14 -4 -19 1 Q-13 1 -17 8 Q-8 8 -3 8 Z', S, 2, V) + L('M-1 -8 Q-6 -18 -16 -19 M-9 -16.5 L-9 -22', V, 3.4) + L('M-1 -8 Q-6 -18 -16 -19', B, 1.2)
         + P('M-6 5 Q4 12 15 13 L19 9 L12 7 L4 3 Z', X, 2.2, V) + P('M3 2 L18 3 L15 8 L6 5 Z', '#B9342F', 0)
         + P('M-6 6 Q-9 -7 1 -9 Q8 -10 11 -6 L20 -5 Q25 -3 23 2 L19 3 L16 1 L8 3 L3 5 Z', X, 2.2, V) + P('M18 2.5 L17 7 L15 2 Z M12 2.4 L11 6 L9 3 Z', '#fff', 0)
         + E(5, -3.6, 2.6, 2.2, '#FFE27A', 1.2, V) + C(5.8, -3.4, 1, V, 0) + C(20, -2.2, .9, V, 0) + L('M20 1 Q28 3 28 11', V, 1.6))
    return vay + ch + than + G(duoi, f'translate({q[0][0]} {q[0][1]}) rotate({g0:.0f}) scale({w/8:.2f})') + G(d, f'translate({x:.1f} {y:.1f}) rotate({g}) scale({k} {-k if lat else k})')
def thanh_giao(kieu='A'):
    """Khung 25. ch.166: lá cờ lớn màu xanh lục dài chừng một trượng, ánh sáng xanh mênh mang, thêu giao long xanh hung ác nhe nanh múa vuốt."""
    m = Mau('#8FD69C', '#3E7F56', '#E9D79A')
    s = bo(K.phien(m), L('M53 50 H107 L104 88 L80 113 L56 88 Z', m.p, 4))
    g = {'A': ([(74, 114), (92, 103), (94, 91), (72, 86), (58, 77), (64, 64), (80, 63)], 5.6, ((90, 96, -40, .85), (62, 74, 60, .85)), (-6, .92, 0)),
         'B': ([(98, 76), (100, 92), (84, 103), (66, 98), (57, 82), (60, 66), (74, 59)], 6, ((92, 98, -20, .9), (59, 88, 70, .8)), (2, 1, 0)),
         'C': ([(62, 54), (84, 52), (103, 60), (98, 75), (78, 78), (63, 86), (70, 97)], 5.6, ((102, 66, -30, .8), (68, 82, 80, .8)), (22, .9, 0))}[kieu]
    return nho(hao(s + giao(*g), ('#37C26B', 11, 7, .75), ('#D5FFE0', 4, 3, 1)), .92)
def pham_thanh(kieu='A'):
    """Không phải quạt: ch.532, 679: "đồng phiến" là mảnh đồng ghi công pháp; khắc yêu thần ba đầu sáu tay, mắt trợn tròn, sáu tay giơ lên trời. Mảnh elip dài, cạnh nham nhở nhẹ, ba đầu liền thân (user 2026-12-30)."""
    V, S = '#4E3516', ('#E9C98C' if kieu != 'C' else '#A87B3E'); r = random.Random(8); a, b = (51, 76) if kieu != 'B' else (78, 57)
    vien_ = [((a + z)*math.cos(g), (b + z)*math.sin(g)) for i in range(44) for g, z in ((2*math.pi*i/44, r.choice((0, -1, 1, -2.6, .6))),)]
    manh = day([(80 + x, 80 + y) for x, y in vien_]) + ' Z'
    nen = P(manh, '#B98B4D') + cat(manh, P('M116 -10 H170 V170 H56 Q116 130 116 -10 Z', '#976C36', 0)) + P(manh, 'none')
    tay = doi(''.join(L(d, V, 8.4) + L(d, S, 4.2) + C(x, y, 4.6, S, 2.2, V) for d, x, y in (('M66 88 Q44 96 37 78 L38 64', 38, 62), ('M66 84 Q50 82 46 62 L49 46', 49, 44), ('M68 80 Q60 68 60 48 L63 34', 63, 32))))
    than = P('M60 80 Q66 76 72 76 L72 68 H88 L88 76 Q94 76 100 80 L96 104 L104 136 H89 L80 118 L71 136 H56 L64 104 Z', S, 2.6, V) + L('M68 92 Q80 98 92 92 M80 80 V96 M65 106 H95', V, 2)
    mat_ = lambda x, y, k: C(x, y, 2.7*k, '#fff', 1.5, V) + C(x, y, .9*k, V, 0)
    ben = doi(P('M72 72 Q62 76 57 70 L54 66 L57 63 Q55 52 66 50 L74 54 Z', S, 2.6, V) + mat_(62.5, 60, 1) + L('M57 68.5 L62 68', V, 1.8))     # hai mặt nghiêng, áp liền đầu giữa
    giua = P('M69 58 Q69 45 80 45 Q91 45 91 58 Q91 71 80 74 Q69 71 69 58 Z', S, 2.6, V) + P('M78 46 L80 36 L82 46 Z', S, 2, V) + mat_(75.5, 57, 1.05) + mat_(84.5, 57, 1.05) + L('M71.5 52 L78 54 M88.5 52 L82 54', V, 1.8) + P('M75.5 66 Q80 63 84.5 66 Q80 70 75.5 66 Z', V, 0)
    hinh = tay + than + ben + giua
    hinh = G(hinh, 'translate(8 9) scale(.9)' if kieu == 'B' else 'translate(5 4) scale(.94)')
    return nho(hao(nen + hinh, ('#D9A85C', 6, 5, .6)), .94)
def hu_thien_do():
    """Không phải quyển trục: ch.422: khăn gấm cũ kỹ ố vàng, rất giống tàn đồ của Hàn Lập; ch.484: rót linh lực rồi dán lên cửa đá; ch.462: mỗi tấm mở được một phòng. Nét bản đồ trên khăn: suy luận từ tên."""
    vai = 'M22 34 Q50 22 82 30 T138 26 Q132 56 138 82 T136 126 L126 130 L120 124 L110 134 L100 127 L88 136 L76 128 L62 137 L50 129 L36 136 L24 130 Q30 104 23 80 T22 34 Z'
    o_ = cat(vai, ''.join(E(x, y, a, b, c, 0) for x, y, a, b, c in ((34, 40, 26, 16, '#D3B26A'), (126, 112, 28, 22, '#CFAC62'), (62, 120, 20, 12, '#DABB78'), (118, 38, 16, 10, '#DABB78'))) + P('M108 20 Q100 80 112 140 L118 140 Q108 80 116 20 Z', '#C9A65D', 0))
    ban = L('M40 104 L56 76 L66 90 L82 58 L102 100', '#7A5A2C', 3) + L('M36 114 Q60 106 78 114 T122 108', '#7A5A2C', 2.4) + '<path d="M46 56 Q64 40 90 48 T124 70" fill="none" stroke="#7A5A2C" stroke-width="2.4" stroke-dasharray="5 5" stroke-linecap="round"/>' + C(46, 56, 3, '#A8322C', 0)
    return nho(hao(P(vai, '#EAD39A') + o_ + ban + P(vai, 'none'), ('#E9DDB8', 8, 6, .9), ('#FFFFFF', 3, 3, 1)), .92)
def van_kiem(kieu='A'):
    """Khung 27. ch.1693, 1846: quyển trục, bên trong minh ấn vô số phi kiếm vàng kim giống hệt nhau, kiếm quang vàng chói tuôn ra. Kiếm bay ngang, vẽ thưa (user 2026-12-30)."""
    m = Mau('#FBF1D2', '#8A5F22', '#C9973B')
    s = bo(K.do(m), L('M42 106 L64 72 L78 90 L98 58 L118 106', NET, 3), C(60, 54, 8, m.p, 3))
    kg = lambda x, y, k: G(L('M-27 -5 H-38 M-27 5 H-34', '#E9B93A', 2.2) + G(P('M0 -22 L4.4 -13 V8 H-4.4 V-13 Z', '#F2BE36', 2, '#7A5210') + L('M0 -14 V5', '#B57A1C', 1.4) + R(-8.5, 8, 17, 4.4, '#B57A1C', 2, 1.8) + R(-2.2, 12.4, 4.4, 9, '#8A5F22', 1.5, 1.8), 'rotate(90)'), f'translate({x} {y}) scale({k})')
    ds = {'A': ((96, 52, .86), (74, 80, .86), (96, 108, .86)), 'B': ((92, 50, .72), (64, 68, .72), (100, 82, .72), (70, 97, .72), (98, 112, .72)), 'C': ((86, 60, 1.05), (86, 99, 1.05))}[kieu]
    return nho(hao(s + cat('M31 36 H129 V124 H31 Z', ''.join(kg(*d) for d in ds)), ('#FFC21F', 10, 7, .8), ('#FFF3C4', 4, 3, 1)), .88)
DS = [('19 Đỉnh / lô', K.dinh, 'Tử Ngôn Đỉnh', tu_ngon), ('20 Chung', K.chung, 'Dẫn Hồn Chung', dan_hon), ('20 Chung', K.chung, 'Ngân Chung', ngan_chung), ('21 Bát / tráo', K.bat, 'Hỗn Nguyên Bát', hon_nguyen_bat),
      ('21 Bát / tráo', K.bat, 'Tụ Hồn Bát', tu_hon_bat), ('22 Bình / hồ lô', K.binh, 'Hồ lô Liệt Sát Kim Cương Sa', ho_lo_sa), ('24 Sơn', K.son, 'Cực Sơn', cuc_son), ('24 Sơn', K.son, 'Thiên Trọng Phong', thien_trong),
      ('25 Phiên / kỳ', K.phien, 'Âm La Phiên', am_la), ('25 Phiên / kỳ', K.phien, 'Vạn Yêu Phiên', van_yeu), ('25 Phiên / kỳ', K.phien, 'Thanh Giao Kỳ', thanh_giao), ('Mảnh đồng', K.phienquat, 'Phạm Thánh Chân Phiến', pham_thanh),
      ('27 Đồ / quyển trục', K.do, 'Hư Thiên tàn đồ', hu_thien_do), ('27 Đồ / quyển trục', K.do, 'Vạn Kiếm Đồ', van_kiem)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-b2', G(''.join(o(10 + i % 5 * 192, 10 + i // 5 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(978*k), round(634*k))
