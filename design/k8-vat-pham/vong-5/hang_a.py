"""14 món hạng A còn lại (Bước 1 ke-hoach.md), vẽ trên khung K8. ch. = số file data/chapters. Chạy: python3 hang_a.py -> hang-a.png
Màu phẳng, không vệt bóng trên thân, aura rõ. Chỗ truyện không tả ghi "suy luận" ở docstring."""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from mau_han_lap import hao, lua_quat, PHU, CPL
from khung_moi import cat, tron, guong

def phu(ds, mau, w=2):   # ds: (số nét PHU, x, y, cỡ)
    return ''.join(G(L(PHU[i], mau, w), f'translate({x} {y}) scale({k})') for i, x, y, k in ds)
def nho(s, k=.88): return G(s, f'translate({80*(1-k):.1f} {80*(1-k):.1f}) scale({k})')   # chừa chỗ cho aura
def dien(ds, hat=7, quang='#8FB2FF'):
    """Điện hồ: ds = (x0, y0, x1, y1, độ dày). Tia thon dần, rẽ nhánh, lõi trắng, quầng quanh tia (kiểu sét Phong Lôi Sí đã duyệt)."""
    r, tia = random.Random(hat), []
    for x0, y0, x1, y1, w in ds:
        pts = CPL.set_(x0, y0, x1, y1, r, 5, 7); g = math.atan2(y1 - y0, x1 - x0); dai = math.hypot(x1 - x0, y1 - y0)
        tia += [(CPL.D(pts[k:k+2]), w * (1.15 - .75 * k / (len(pts) - 1))) for k in range(len(pts) - 1)]
        for i, dau in ((2, 1), (4, -1)):
            if i < len(pts) - 1:
                px, py = pts[i]; tia.append((CPL.D(CPL.set_(px, py, px + dai*.3*math.cos(g + dau*.8), py + dai*.3*math.sin(g + dau*.8), r, 3, 2.5)), w * .5))
    ve = lambda c, them: ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w+them:.1f}" stroke-linecap="round" stroke-linejoin="round"/>' for d, w in tia)
    ten = f'dh{hat}'
    return f'<filter id="{ten}" filterUnits="userSpaceOnUse" x="-20" y="-20" width="200" height="200"><feGaussianBlur stdDeviation="3"/></filter><g filter="url(#{ten})">{ve(quang, 7)}</g>' + ve('#4F6FC0', 2.4) + ve('#FFFFFF', 0)

TN_TIM = ('#9A6BD6', '#6D43AB', '#4B3A63', '#D9BEFF', '#A45CFF', '#D9B8FF')
TN_KIM = ('#F0C04A', '#C48E22', '#7A5418', '#FFF3C4', '#FFC21F', '#FFEBA8')   # user chọn 2026-12-30
def tan_nhan(mau=TN_KIM):
    """Khung 03, cụt nửa trên. ch.1562: dài nửa thước, tử quang, không thấy nửa trên, thân nửa trong suốt, bên trong có gì đó du động.
    ch.1569: nguyên hình màu tím. Đỏ máu (ch.1567), đen (ch.1574); trong tay kim thân Hàn Lập thì vàng kim (ch.1623, 1652, 1662): dùng TN_KIM. Chuôi: suy luận."""
    s = K.nhan(Mau(*mau[:3]))
    gay = 'M52 62 L66 52 L74 62 L83 48 L92 58 L106 46'
    than = quay(cat(gay + ' V160 H52 Z', quay(s, -30)), 30)
    trong = quay(L('M70 74 Q80 80 76 88 T82 100', mau[3], 2.6), 30)
    # nét gãy chỉ vẽ trong phạm vi lưỡi
    luoi = 'M74 104 Q52 62 66 40 Q80 18 112 16 Q90 34 90 56 Q90 82 94 104 Z'
    vet = quay(cat(luoi, L(gay, NET, 4.4)), 30)
    return G(hao(than + trong + vet, (mau[4], 9, 6, .7), (mau[5], 3, 2.5, 1)), 'translate(-2 -14)')
def ma_tuy():
    """Khung 03. ch.986: dài mấy tấc, trong suốt, đen như mực; ch.1061: hào quang đen yếu ớt. Luyện từ Ma Tủy Toản (ch.987)."""
    return nho(hao(K.nhan(Mau('#4C5063', '#33364A', '#7C8098')), ('#3A3F55', 6, 5, .6)), .94)
def hon_nguyen(kieu='A'):
    """Khung 08, bỏ vạch chia. ch.1660: đoản thước bạc, đằng chuôi có một đám ngân khoa văn, phóng từng đạo ngân sắc điện hồ; ch.1667: mặt ngoài thước ảnh có lôi quang."""
    vach = ''.join(L(f'M72 {y} h10') for y in (54, 66, 78, 90, 102))
    t = K.thuoc(Mau('#DCE3EC', '#AEB9C8', '#8D9BB0')); assert vach in t
    s = hao(t.replace(vach, '') + quay(phu(((0, 80, 104, .9), (1, 80, 91, .9), (2, 80, 78, .9)), '#5B6C8C', 1.9)), ('#9FB6E8', 7, 6, .6))
    if kieu == 'A':      # điện hồ phóng ra từ hai cạnh thước
        return nho(dien(((70, 74, 28, 30, 3.4), (58, 88, 10, 82, 3), (96, 88, 134, 126, 3.4), (84, 104, 86, 150, 3), (112, 62, 152, 70, 2.8), (88, 50, 82, 8, 2.8)), 7) + s, .9)
    if kieu == 'B':      # một tia lớn chạy dọc, quấn qua thân thước
        sau, truoc = ((22, 104, 62, 62, 3.4), (74, 118, 122, 84, 3.4)), ((62, 62, 92, 100, 3.6), (100, 40, 128, 78, 3.4))
        return nho(dien(sau + ((92, 26, 100, 40, 2.6), (122, 84, 150, 98, 2.6), (22, 104, 10, 128, 2.4)), 5) + s + dien(truoc, 12), .9)
    return nho(s + dien(((112, 48, 146, 14, 3.4), (110, 46, 104, 4, 2.6), (116, 52, 156, 56, 2.6)), 21), .84)   # C: phóng từ đầu thước
def dau_soi(c, t, tai, mat):   # sói: tai ngắn dựng, má xù, mõm dài và rộng
    nua = P('M0 -24 L-13 -27 L-22 -42 Q-31 -26 -29 -10 L-38 0 L-29 3 L-35 13 L-24 13 L-26 22 L-15 20 L-11 34 L0 40 Z', c, 3.4)
    nua += P('M-21 -33 Q-25 -24 -24 -17 L-16 -21 Z', tai, 0) + P('M-21 -5 L-7 3 L-11 -5 Z', mat, 2) + L('M-23 -11 L-8 -5', NET, 3.2)
    return nua + G(nua, 'scale(-1 1)') + P('M0 -22 L-9 -20 L-7 4 L-13 20 L-9 32 L0 38 L9 32 L13 20 L7 4 L9 -20 Z', c, 0) + P('M-6 4 L-13 20 L-9 33 L0 39 L9 33 L13 20 L6 4 L0 0 Z', t, 0) + P('M-7 15 Q0 11 7 15 L3 22 H-3 Z', NET, 1.6) + L('M0 22 V28 M-9 29 Q-4 33 0 28 Q4 33 9 29', NET, 2.4)
NY_BACH = ('#F2F4EC', '#D5DDCF', '#FFFFFF', '#AEBFAE', '#7FA58C', '#CFE6D2', '#FFFFFF')      # bạch ngọc
NY_HAI = ('#F6E3B4', '#EFB9A8', '#FFF6DE', '#D98E7C', '#C46A55', '#FFD2B0', '#FFF0C8')       # ngọc vàng nhạt và hồng nhạt
NY_XANH = ('#F2F4EC', '#A9D3BC', '#FFFFFF', '#7FB89A', '#3F8F6C', '#BFE8CF', '#FFFFFF')      # đầu bạch ngọc, cán ngọc xanh
def nhu_y(mau=NY_BACH):
    """Khung 09, đầu trượng đổi thành đầu sói. ch.471: khắc con sói sống động; ch.842: lang thủ ngọc như ý.
    ch.471, 545 tả hai màu hoàng hồng; user 2026-12-30: đã là ngọc thì phải ra màu ngọc, có thể bạch ngọc. Nét mặt sói: suy luận."""
    dau, can, mom, tai, mat, q1, q2 = mau
    than = P('M74 50 L72 148 Q80 156 88 148 L86 50 Z', can) + R(68, 66, 24, 10, dau) + R(70, 112, 20, 8, dau) + P('M58 34 H102 L92 62 H68 Z', can)
    return nho(hao(G(than + G(dau_soi(dau, mom, tai, mat), 'translate(80 42) scale(.86)'), 'rotate(20 80 80)'), (q1, 9, 6, .9), (q2, 4, 3, 1)), .9)
def minh_hon():
    """Khung 12. ch.451: viên châu màu xám; ch.481: hạt châu đen (sau khi luyện hóa); ch.452: khí tức âm hồn. Vẽ xám đen, aura khói xám. Đế là của khung."""
    s = K.chau(Mau('#6E7480', '#474C57', '#5A4A3A')); bong = E(62, 52, 11, 8, '#fff', 0); assert bong in s
    return nho(hao(s.replace(bong, ''), ('#5E6675', 10, 7, .6), ('#B9C0CE', 4, 3, .9)), .88)
def loi_chau():
    """Khung 46 Lôi cầu. ch.1430, 1432: lôi châu Hàn Lập tự luyện màu xanh; ch.739: ném ra hóa đạo thanh quang; ch.1319 có loại màu bạc."""
    return nho(hao(KM.loi_cau(Mau('#2F9C8C', '#1F7F73', '#CFFFF0')), ('#35D6B4', 6, 5, .65)), .92)
def kim_cuong(kieu='A'):
    """User 2026-12-30: hình chiếc bát như chiếc chảo không đế (khung 21 bỏ đế), úp ngược ra phía trước để phòng ngự, phát quang vàng.
    ch.1160: xá lợi lóe lên hóa thành tầng hào quang vàng; ch.1187: quang tráo vàng kim bao quanh người."""
    V, T, S = '#F6CB4E', '#D09A26', '#FFE9A3'
    if kieu == 'A':      # úp thẳng, miệng xuống dưới, thấy lòng bát
        v = 'M16 104 C18 48 44 24 80 24 C116 24 142 48 144 104 Z'
        s = E(80, 104, 64, 18, '#8E6414') + P(v + ' M16 104 A64 18 0 0 0 144 104', V, 0) + cat('M16 104 C18 48 44 24 80 24 C116 24 142 48 144 104 A64 18 0 0 1 16 104 Z', P('M108 20 Q140 70 112 130 H160 V20 Z', T, 0))
        s = P('M16 104 C18 48 44 24 80 24 C116 24 142 48 144 104 A64 18 0 0 1 16 104 Z', V, 0) + s[s.index('<clipPath'):] + P('M16 104 C18 48 44 24 80 24 C116 24 142 48 144 104 A64 18 0 0 1 16 104 Z', 'none') + P('M16 104 A64 18 0 0 0 144 104 L147 110 A67 20 0 0 1 13 110 Z', S, 3.2)
    elif kieu == 'B':    # nghiêng, lưng bát hướng ra trước như tấm chắn, thấy mép miệng phía sau
        s = G(E(80, 92, 66, 26, '#8E6414') + E(80, 92, 66, 26, 'none', 8, S) + E(80, 92, 70, 30, 'none', 3) + P('M18 88 C20 40 48 18 80 18 C112 18 140 40 142 88 Q112 112 80 112 Q48 112 18 88 Z', V) + cat('M18 88 C20 40 48 18 80 18 C112 18 140 40 142 88 Q112 112 80 112 Q48 112 18 88 Z', P('M18 88 Q48 112 80 112 Q112 112 142 88 L140 66 Q110 92 80 92 Q50 92 20 66 Z', T, 0)) + P('M18 88 C20 40 48 18 80 18 C112 18 140 40 142 88 Q112 112 80 112 Q48 112 18 88 Z', 'none'), 'rotate(-48 80 80)')
    else:                # nhìn chính diện: lưng chảo tròn, vành miệng bao ngoài
        s = C(80, 80, 62, S) + C(80, 80, 53, V, 3.2) + cat(tron(80, 80, 51.4), P('M100 20 Q134 92 60 136 H140 V20 Z', T, 0)) + C(80, 80, 53, 'none', 3.2) + C(80, 80, 20, 'none', 2.6)
    return nho(hao(s, ('#FFB800', 11, 7, .8), ('#FFE27A', 4, 3, 1)), .86)
def ngu_cuc():
    """Khung 24 nhân năm, chung một chân. ch.2174: năm ngọn núi dung hợp thành một thể. Truyện nêu Nguyên Từ (đen, phù văn bạc),
    Thái Ất Thanh Quang (thanh quang, ch.1632), Hạo Âm Hàn Phách, Ngũ Hành. Ba màu trắng lam, vàng, đỏ nâu: suy luận từ tên."""
    n = lambda x, y, k, kc, c, t, p: G(K.son(Mau(c, t, p)), f'translate({x} {y}) scale({k} {kc})')
    s = (n(-8, 22, .6, .74, '#CFE6F2', '#9CC3D8', '#F4FBFF') + n(72, 22, .6, .74, '#E2B65A', '#B8892F', '#F7E0A0') + n(33, -4, .6, .92, '#6B7079', '#474C56', '#33373F')
         + n(0, 82, .52, .46, '#4FAE86', '#32805F', '#A8E6C6') + n(77, 82, .52, .46, '#B5694F', '#8A4936', '#E3A58C'))
    ph = phu(((0, 76, 58, .85), (1, 70, 80, .85), (2, 64, 100, .8)), '#E3E9F0', 1.8)
    sang = hao(E(80, 143, 66, 8, '#E8EDF5', 0), ('#A9B6CC', 6, 6, .9))
    return sang + G(s + ph, 'translate(5 -1) scale(.94)')
def quy_la():
    """Khung 25. ch.848: phiên đen nhẻm; ch.754: vừa phun ra dài một tấc, xanh biếc, lục quang lấp lóe. Mặt phiên truyện không tả nên để trơn; viền xanh lục lấy theo lục quang."""
    return nho(hao(K.phien(Mau('#33363F', '#23252C', '#3FA66B')), ('#2FBF6E', 9, 6, .7), ('#A6F0C0', 3, 2.5, .9)), .88)
def hac_phong():
    """Khung 25. ch.1005: lá cờ đen thui, hắc mang bùng lên; ch.1023: cờ nhỏ đen nhánh; ch.1022: hóa thành vô số lốc xoáy đen. Lốc xoáy vẽ sau cờ."""
    xoay = ''.join(L(d, c, w) for d, c, w in (('M4 62 C28 18 128 14 152 56', '#6E7484', 6), ('M12 84 C34 52 130 48 150 84 C142 96 128 98 116 94', '#4A4F5E', 8), ('M10 108 C34 134 126 136 148 106', '#6E7484', 6), ('M34 132 C56 150 108 150 128 130', '#4A4F5E', 6)))
    return nho(xoay + hao(K.phien(Mau('#2B2D35', '#1D1F26', '#8A90A0')), ('#4A4F5E', 7, 5, .7)), .9)
def that_diem():
    """Khung 26, dáng quạt lông như Tam Diễm Phiến. ch.1991: quạt luyện từ thất sắc linh vũ, hồng quang mờ mờ; ch.1992: phù văn đỏ sậm tuôn ra từ mặt quạt."""
    pt = lambda a, r: f'{80+r*math.sin(math.radians(a)):.1f} {134-r*math.cos(math.radians(a)):.1f}'
    s = ch = ''
    for i, (a, m) in enumerate(zip((-51, -34, -17, 0, 17, 34, 51), ('#E4574C', '#F08B3C', '#F3C845', '#6DBB5A', '#46B5B0', '#4E7FD0', '#9562C4'))):
        s += P(f'M80 134 L{pt(a-8.5, 88)} Q{pt(a-8.5, 108)} {pt(a, 116)} Q{pt(a+8.5, 108)} {pt(a+8.5, 88)} Z', m, 3)
        for j, r in enumerate((72, 96)):
            ch += G(L(PHU[(i + 2*j) % 4], '#6E1420', 2), f'translate({pt(a, r)}) rotate({a}) scale({(.88, 1.02)[j]})')
    can = P(f'M80 134 L{pt(-59.5, 42)} A42 42 0 0 1 {pt(59.5, 42)} Z', '#8E3B3B') + L('M80 140 q-6 8 2 14', '#D8475F', 5) + C(80, 134, 8, '#F2C14A')
    lua = lua_quat((('#E8443C', 44, 13), ('#F7913A', 29, 10.5), ('#FFD85E', 15, 8)), 8)      # hỏa diễm trong hồng quang (user 2026-12-30)
    return G(hao(lua + s + can, ('#FF6A60', 6, 6, .7)) + ch, 'translate(18 28) scale(.77)')
# User chọn bản tím 2026-12-30
def ma_giap(mau=('#7A56AE', '#553A82', '#2B2140', '#C9BEDD', '#4B2E78', '#B08CE8')):
    """Khung 31 là áo bào, giữ tỉ lệ nhưng đổi thành chiến giáp. ch.1519: tử sắc chiến giáp, dữ tợn, đầu vai và đầu gối có gai nhọn, hắc sắc hoa văn, ma khí ngút trời.
    Về sau hiện màu đen (ch.1652, 1827). Các mảnh ghép giáp: suy luận."""
    c, t, d, x = mau[:4]
    gai = lambda a, b, g, k=1: G(P('M-6 2 L0 -26 L6 2 Z', x, 3/k), f'translate({a} {b}) rotate({g}) scale({k})')
    dui = P('M60 92 H79 L77 122 H60 Z', t, 3.2)
    ong = P('M61 124 H77 L75 150 L79 157 H56 L60 150 Z', c, 3.2) + gai(58, 124, -70, .7) + P('M56 114 Q68 108 79 114 L76 130 L68 135 L59 130 Z', c, 3.2) + gai(68, 121, 0, .55)
    tay = P('M31 50 L46 54 L43 76 L30 74 Z', t, 3.2) + P('M27 74 L45 77 L42 102 L32 106 L27 100 Z', c, 3.2) + L('M30 86 L42 88', d, 2.6)
    vai = gai(28, 34, -62, .95) + gai(38, 24, -30, 1.05) + P('M20 52 Q22 24 56 22 L62 42 Q48 44 44 58 Z', c) + L('M30 46 Q34 34 52 32', d, 2.8)
    nguc = P('M56 22 Q80 34 104 22 L112 44 L104 78 H56 L48 44 Z', c) + L('M80 30 V78 M50 48 L80 62 L110 48', NET, 3)
    van = L('M60 32 Q62 42 72 44 M72 38 Q66 38 66 43 M58 58 L70 66 M60 66 L70 72', d, 2.6)      # hắc sắc hoa văn
    vay = P('M54 84 H106 L112 106 L96 101 L80 114 L64 101 L48 106 Z', t) + R(52, 77, 56, 10, d, 4, 3)
    co = P('M64 23 Q80 10 96 23 Q80 33 64 23 Z', d, 3.2)
    return nho(hao(guong(tay + dui + ong) + nguc + guong(van) + vay + co + guong(vai), (mau[4], 8, 6, .7), (mau[5], 3, 2.5, .8)), .92)
MG_DEN = ('#4B4F5C', '#343742', '#17181D', '#C4C9D4', '#33363F', '#8E94A6')
def than_phong(kieu='A'):
    """Khung 32, bỏ khoang lầu. ch.225: thuyền nhỏ màu trắng xinh xắn, phóng lớn thành thuyền độc mộc chở mấy người; ch.291: trắng sáng như ngọc; luyện từ vảy và da Mặc Giao.
    User 2026-12-30: thêm nét nan gỗ chạy dọc thân."""
    than = 'M8 74 Q24 88 40 86 H126 Q140 80 154 50 Q156 110 118 126 H52 Q18 118 8 74 Z'
    s = P('M8 74 Q24 88 40 86 H126 Q140 80 154 50 Q132 66 116 70 H44 Q24 72 8 74 Z', '#C3CFDB')
    if kieu != 'A': s += P('M58 70 L54 86 H64 L67 70 Z M96 70 L97 86 H107 L105 70 Z', '#EEF3F7', 2.8)     # hai thanh ngang làm chỗ ngồi
    nan = L('M13 90 Q28 99 44 98 H126 Q144 92 154 72 M24 106 Q36 111 48 110 H124 Q140 105 149 92', '#8FA3B8', 2.6)
    if kieu == 'C': nan += L('M62 87 V97 M104 87 V97 M46 99 V109 M84 99 V109 M120 99 V109 M66 111 V124 M102 111 V124', '#8FA3B8', 2.2)
    s += P(than, '#F7FAFC') + cat(than, P('M14 110 H150 V130 H20 Z', '#DCE5ED', 0) + nan) + P(than, 'none')
    gio = L('M22 140 h54 M92 146 h40 M4 122 h18', '#9FC6E6', 5)
    return nho(gio + hao(s, ('#BFE0FF', 9, 6, .9), ('#FFFFFF', 3, 2.5, 1)), .92)
def mac_linh(kieu='A'):
    """Khung 32. ch.2332: thuyền đen lớn như tòa núi; ch.2333: phù văn đen tuôn quanh thân thuyền khi phá không (user 2026-12-30: chỉ vẽ trên thân, không vẽ bay ra ngoài). ch.2252, 2295: thuyền có nhiều tầng, nên khoang vẽ hai tầng."""
    m = Mau('#4A4E5A', '#31343E', '#7B8190')
    tang = R(66, 18, 34, 24, m.p, 3) + ''.join(R(x, 25, 8, 11, m.t, 2.5, 2.2) for x in (72, 86)) + P('M56 20 Q70 16 75 2 H91 Q96 16 110 20 Z', m.t)
    s = tang + K.chu(m); vet = L('M30 138 h50 M96 144 h40', '#7B8190', 5); assert vet in s
    if kieu == 'A':      # một hàng phù văn dọc thân
        ph = phu(((0, 38, 110, 1.15), (2, 59, 114, 1.15), (1, 80, 115, 1.15), (3, 101, 114, 1.15), (2, 122, 109, 1.1)), '#D5DBE8', 2)
    elif kieu == 'B':    # hai hàng so le, phủ kín thân
        ph = phu(((3, 34, 100, .8), (0, 52, 105, .8), (1, 70, 106, .8), (2, 88, 106, .8), (0, 106, 105, .8), (3, 124, 102, .8), (2, 48, 119, .8), (0, 66, 121, .8), (3, 84, 121, .8), (1, 102, 120, .8), (1, 140, 88, .8)), '#D5DBE8', 2.1)
    else:                # phù văn trên thân và men mép mái
        ph = phu(((0, 38, 110, 1.05), (2, 59, 114, 1.05), (1, 80, 115, 1.05), (3, 101, 114, 1.05), (2, 122, 109, 1.05), (1, 70, 53, .7), (0, 84, 53, .7), (3, 98, 53, .7)), '#D5DBE8', 2)
    return nho(hao(G(s.replace(vet, '') + ph, 'translate(0 10)'), ('#5A6072', 8, 6, .75)), .94)

DS = [('03 Phi đao / nhận', K.nhan, 'Huyền Thiên tàn nhận', tan_nhan), ('03 Phi đao / nhận', K.nhan, 'Ma Tủy Phi Đao', ma_tuy), ('08 Thước / xích', K.thuoc, 'Hỗn Nguyên Xích', hon_nguyen),
      ('09 Trượng', K.truong, 'Ngọc Như Ý', nhu_y), ('12 Châu', K.chau, 'Minh Hồn Châu', minh_hon), ('46 Lôi cầu', KM.loi_cau, 'Lôi châu', loi_chau),
      ('21 Bát / tráo', K.bat, 'Kim Cương Tráo', kim_cuong), ('24 Sơn', K.son, 'Nguyên Hợp Ngũ Cực Sơn', ngu_cuc), ('25 Phiên / kỳ', K.phien, 'Quỷ La Phiên', quy_la),
      ('25 Phiên / kỳ', K.phien, 'Hắc Phong Kỳ', hac_phong), ('26 Phiến', K.phienquat, 'Thất Diễm Phiến', that_diem), ('31 Áo bào', K.giap, 'Thiên ngoại ma giáp', ma_giap),
      ('32 Chu / xa', K.chu, 'Thần Phong Chu', than_phong), ('32 Chu / xa', K.chu, 'Mặc Linh Thánh Thuyền', mac_linh)]
if __name__ == '__main__':
    k, s = 1.25, ''
    for i, (tk, fk, t, f) in enumerate(DS):
        x, y = 10 + (i % 3) * 400, 10 + (i // 3) * 208
        s += o(x, y, tk, fk(Mau())) + o(x + 192, y, t, f()).replace('font-size="14"', 'font-size="12.5"')
    xuat('hang-a', G(s, f'scale({k})'), round(1196*k), round(1050*k))
