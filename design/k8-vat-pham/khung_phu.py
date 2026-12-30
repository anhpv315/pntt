"""Khung phụ cho hạng E: vật mà 55 khung K8 chưa có dáng. Cùng ô 160x160, nét và cách tô phẳng như khung K8. Mỗi hàm nhận Mau(c thân, t mảng tối, p màu phụ)."""
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, NET
from khung_moi import cat, tron, la, day
from hang_a import phu as net_phu
from hang_b1 import vien, chau as chau_tron
from hang_c2 import hach, gach

def kho(d, m, toi='', trong=''): return P(d, m.c) + (cat(d, (P(toi, m.t, 0) if toi else '') + trong) if toi or trong else '') + P(d, 'none')
# ---- đựng ----
def hop(m): return P('M10 70 L42 44 H150 L118 70 Z', m.p) + P('M118 70 L150 44 V104 L118 134 Z', m.t) + P('M10 70 H118 V134 H10 Z', m.c) + L('M10 88 H118 L150 62', NET, 3)
def binh_ngoc(m): return kho('M66 26 H94 V44 C94 58 120 70 120 102 C120 134 106 148 80 148 C54 148 40 134 40 102 C40 70 66 58 66 44 Z', m, 'M98 44 C120 94 108 128 62 150 H134 V44 Z') + R(60, 14, 40, 13, m.p, 5)
def vo(m):      # vò, chum, vại có nắp vải
    return kho('M54 40 H106 Q140 62 138 96 Q136 132 112 148 H48 Q24 132 22 96 Q20 62 54 40 Z', m, 'M104 36 Q128 96 84 150 H144 V36 Z') + P('M44 40 Q42 18 80 16 Q118 18 116 40 Q80 50 44 40 Z', m.p) + L('M46 40 Q80 50 114 40', NET, 4)
def chen(m):    # chén, ly nhỏ; phụ = nước trong chén
    return P('M60 122 H100 L106 140 H54 Z', m.t) + kho('M26 58 Q30 122 80 124 Q130 122 134 58 Z', m, 'M108 56 Q116 108 78 126 H140 V56 Z') + E(80, 58, 54, 15, m.c) + E(80, 60, 44, 10, m.p, 2.8)
def gio(m):
    d = 'M22 78 H138 L122 142 Q80 154 38 142 Z'; dn = ''.join(L(f'M16 {y} H144', m.t, 2.8) for y in (94, 110, 126)) + ''.join(L(f'M{x} 76 L{80+(x-80)*.72:.0f} 150', m.t, 2.8) for x in range(32, 136, 16))
    return L('M34 78 C34 6 126 6 126 78', NET, 12) + L('M34 78 C34 6 126 6 126 78', m.p, 5.4) + kho(d, m, '', dn) + R(16, 70, 128, 14, m.p, 6)
def quan(m):    # quan tài kiểu cổ
    return P('M122 92 L148 78 V120 L122 136 Z', m.t) + P('M14 78 L122 92 V136 L18 128 Z', m.c) + P('M4 58 Q10 38 34 36 L144 58 Q156 62 154 78 L126 96 L10 80 Z', m.p) + P('M126 96 L154 78 Q156 62 144 58 Q128 66 126 96 Z', m.t)
def lu(m):      # lư hương ba chân, que hương
    return R(76, 12, 8, 46, m.p, 2) + P('M34 74 Q10 70 16 48 L26 50 Q24 62 36 62 Z M126 74 Q150 70 144 48 L134 50 Q136 62 124 62 Z', m.c, 3) + kho('M34 62 H126 Q132 116 100 124 H60 Q28 116 34 62 Z', m, 'M104 60 H134 V126 H84 Q110 108 104 60 Z') + R(26, 54, 108, 13, m.p, 5) + ''.join(P(f'M{x} 120 L{x-5} 150 H{x+15} L{x+12} 120 Z', m.t) for x in (46, 74, 104))
def huong(m):   # nén hương trên đế nhỏ
    return R(76, 28, 8, 92, m.c, 2) + C(80, 25, 6, m.p, 3) + P('M50 120 H110 L118 142 H42 Z', m.t)
def bot(m):     # gói giấy mở, đống bột
    return P('M80 60 L146 92 L80 140 L14 92 Z', m.p) + L('M14 92 L80 104 L146 92 M80 104 V140', NET, 2.6) + kho('M42 90 Q58 48 80 42 Q102 48 118 90 Q80 106 42 90 Z', m, 'M86 40 Q104 70 84 102 H124 V40 Z')
# ---- đeo, mặc ----
def boi(m):     # ngọc bội khoét lỗ, dây tua
    v = 'M80 34 a42 42 0 1 0 .1 0 Z M80 62 a14 14 0 1 1 -.1 0 Z'
    return L('M80 34 V8', NET, 6) + L('M80 34 V8', m.p, 2.4) + C(80, 8, 5, m.p, 2.6) + P(v, m.c).replace('<path', '<path fill-rule="evenodd"') + L('M80 118 V128', NET, 4) + P('M73 127 H87 L91 156 H69 Z', m.p, 3)
def dai(m):     # dải lụa, đai, khăn quàng
    return P('M8 52 Q46 18 82 52 T150 44 L152 78 Q118 104 80 84 T10 88 Z', m.c) + P('M10 88 Q46 60 80 84 Q110 104 132 96 L126 142 L108 128 L94 146 Q92 116 72 108 Q44 98 24 118 Z', m.t) + L('M22 62 Q48 42 78 64 T142 62', m.p, 4)
def vai(m):     # tấm vải, khăn, sa trải phẳng gợn sóng
    return kho('M12 36 Q34 20 56 34 T100 32 T148 30 V126 Q128 140 106 126 T60 130 T12 128 Z', m, 'M56 30 Q46 80 60 132 H80 Q68 80 78 26 Z M112 24 Q104 80 116 134 H134 Q122 80 134 24 Z') + L('M18 118 Q38 130 60 120 T106 116 T142 116', m.p, 4)
def giap_sat(m):
    d = 'M50 20 L64 14 Q80 34 96 14 L110 20 Q110 48 124 62 L118 150 Q80 160 42 150 L36 62 Q50 48 50 20 Z'
    v = ''.join(L(f'M28 {y} Q80 {y+12} 132 {y}', NET, 2.6) for y in (110, 128)) + ''.join(L(f'M{x} {y0} V{y0+17}', NET, 2.4) for y0, ds in ((115, (58, 80, 102)), (133, (48, 69, 91, 112))) for x in ds)
    va = ''.join(P(f'M{80+k*28} 18 Q{80+k*62} 14 {80+k*70} 52 Q{80+k*56} 62 {80+k*42} 56 Q{80+k*40} 34 {80+k*28} 18 Z', m.t) for k in (-1, 1))
    return kho(d, m, '', v) + P('M54 46 Q80 58 106 46 L100 88 Q80 98 60 88 Z', m.p, 3) + R(36, 96, 88, 11, m.p, 4, 3) + va
def mat_na(m): return kho('M28 24 Q80 8 132 24 Q140 92 80 152 Q20 92 28 24 Z', m, 'M80 0 H150 V160 H80 Z') + P('M40 62 Q54 48 70 64 Q56 76 40 62 Z M120 62 Q106 48 90 64 Q104 76 120 62 Z', NET, 2.6) + L('M80 70 L74 94 H86 M62 114 Q80 124 98 114', NET, 3.4) + P('M80 20 L87 36 L80 50 L73 36 Z', m.p, 2.6)
def mu(m): return kho('M34 104 Q32 38 80 30 Q128 38 126 104 Z', m, 'M92 28 Q116 60 108 108 H134 V28 Z') + P('M80 6 Q92 18 80 34 Q68 18 80 6 Z', m.p, 3) + P('M22 104 Q80 84 138 104 L146 126 Q80 104 14 126 Z', m.p) + C(80, 98, 7, m.t, 3)
def giay(m):
    g = lambda: kho('M46 20 H84 V78 Q90 96 124 102 Q142 108 140 128 H44 Z', m, 'M72 16 V84 Q82 106 128 114 V130 H146 V16 Z') + R(42, 126, 100, 13, m.t, 4) + R(42, 18, 46, 13, m.p, 4)
    return G(g(), 'translate(30 -6) scale(.78)') + G(g(), 'translate(-14 30) scale(.86)')
def gang(m): return kho('M46 150 V96 L20 74 Q18 60 32 60 L48 74 V30 Q54 20 62 30 V62 V18 Q70 8 78 18 V60 V20 Q86 12 94 22 V64 V34 Q102 26 110 36 V108 L104 150 Z', m) + R(40, 128, 70, 18, m.p, 4)
def tram(m): return quay(P('M76 40 H84 L82 154 L80 158 L78 154 Z', m.t) + P('M80 2 C98 8 102 26 90 36 Q86 44 80 44 Q74 44 70 36 C58 26 62 8 80 2 Z', m.c) + C(80, 22, 7, m.p, 3), 40)
def _day_boi(m): return L('M80 40 V8', NET, 6) + L('M80 40 V8', m.p, 2.4) + C(80, 8, 5, m.p, 2.6) + L('M80 116 V130', NET, 4) + P('M73 129 H87 L91 157 H69 Z', m.p, 3)
def boi_vuong(m): return _day_boi(m) + R(42, 36, 76, 82, m.c, 8) + R(53, 47, 54, 60, 'none', 4, 2.8) + R(70, 66, 20, 22, '#FBF8F1', 3, 3)
def boi_trang(m): return _day_boi(m) + P('M96 34 C52 34 34 62 40 86 C46 112 74 122 106 112 C82 104 72 90 74 72 C76 54 84 42 96 34 Z', m.c) + P('M46 82 C50 104 72 116 96 113 C70 108 56 96 54 72 Z', m.t, 0)
def boi_diep(m):
    c = P('M78 74 C60 30 22 28 20 52 C20 74 48 84 76 80 Z', m.c) + P('M76 82 C48 84 32 98 42 114 C56 126 74 106 78 86 Z', m.t) + C(42, 54, 6.5, m.p, 2.8)
    return _day_boi(m) + c + G(c, 'matrix(-1 0 0 1 160 0)') + E(80, 80, 6, 30, m.t, 3)
# ---- công cụ ----
def day_(m):    # dây, thừng, tác cuộn vòng
    d = 'M20 120 C10 60 70 20 104 44 C146 74 116 130 78 122 C44 112 52 66 84 70 C108 76 100 102 84 100'; x = 'M20 120 Q22 144 46 146'
    return L(d, NET, 15) + L(d, m.c, 8.5) + L(d, m.t, 2) + L(x, NET, 15) + L(x, m.c, 8.5) + C(48, 146, 7, m.p, 3)
def roi(m): 
    d = 'M44 116 C76 84 32 50 66 28 C102 8 144 30 126 62 C112 86 96 74 104 100 Q112 124 146 118'
    return L(d, NET, 10) + L(d, m.c, 4.6) + G(R(-8, -6, 16, 50, m.t, 6) + R(-11, -10, 22, 10, m.p, 3, 3), 'translate(42 118) rotate(42)')
def lien(m): return KM.xich(m, [(26, 34, 38, 18, 9.5), (50, 54, 40, 18, 9.5), (74, 74, 40, 18, 9.5), (98, 94, 40, 18, 9.5), (122, 114, 40, 18, 9.5)]).replace(m.t, m.c)
def keo(m):
    l = lambda: P('M72 88 L64 10 Q80 18 86 84 Z', m.c, 3.2) + P('M72 88 L86 84 L98 112 L88 116 Z', m.t, 3) + C(98, 130, 15, 'none', 10) + C(98, 130, 15, 'none', 4, m.p)
    return G(l() + G(l(), 'matrix(-1 0 0 1 160 0)') + C(80, 92, 5, m.p, 2.8), 'rotate(24 80 80)')
def moc(m):     # móc, câu
    d = 'M80 30 V92 C80 132 34 132 34 96'; return L(d, NET, 17) + L(d, m.c, 10) + P('M22 100 L34 72 L48 98 Z', m.c) + C(80, 20, 11, 'none', 10) + C(80, 20, 11, 'none', 4, m.p)
def trao(m):    # vuốt, trảo đeo tay
    n = lambda x, y, g: G(P('M-9 0 C-12 -34 -2 -60 16 -74 C12 -46 14 -20 9 0 Z', m.c, 3.2), f'translate({x} {y}) rotate({g})')
    return n(44, 92, -24) + n(68, 82, -8) + n(94, 82, 6) + n(116, 94, 20) + kho('M34 90 Q80 66 126 90 Q130 124 108 146 H52 Q30 124 34 90 Z', Mau(m.t, m.t, m.p)) + R(46, 118, 68, 14, m.p, 4)
def cuoc(m): return quay(R(75, 30, 10, 124, m.t) + P('M30 44 Q80 4 130 44 Q104 34 88 42 H72 Q56 34 30 44 Z', m.c) + R(70, 26, 20, 18, m.p, 4), 30)
def la_ban(m): return C(80, 80, 70, m.c) + C(80, 80, 52, 'none', 3) + C(80, 80, 33, m.p, 3) + ''.join(G(L('M80 14 V24', NET, 3), f'rotate({i*30} 80 80)') for i in range(12)) + G(P('M80 52 L87 80 H73 Z', m.t, 2.6) + P('M80 108 L87 80 H73 Z', '#F4F1E8', 2.6), 'rotate(28 80 80)') + C(80, 80, 4, NET, 0)
def tran_ban(m):  # trận bàn không cờ
    v = ''.join(G(L('M71 16 H89 M71 23 H77 M83 23 H89', NET, 3.4), f'rotate({a} 80 80)') for a in range(0, 360, 45))
    return K.bat_giac(78, 94, .62, m.t) + K.bat_giac(78, 80, .62, m.c) + G(v + C(80, 80, 24, m.p, 3), 'translate(0 30.4) scale(1 .62)')
def tru(m): return kho('M56 26 H104 L108 138 H52 Z', m, 'M88 20 H112 V140 H92 Z') + R(46, 12, 68, 16, m.p, 3) + R(40, 136, 80, 16, m.t, 3)
def bia(m): return kho('M36 34 Q80 4 124 34 V130 H36 Z', m, 'M108 14 H130 V134 H108 Z') + ''.join(L(f'M{x} 48 V{y}', m.p, 3.6) for x, y in ((58, 112), (76, 104), (94, 112))) + R(24, 128, 112, 20, m.t, 4)
def tuong(m):   # tượng người ngồi giản lược
    return kho('M80 14 a19 19 0 0 1 12 34 Q116 54 118 84 L138 118 Q136 130 118 130 H42 Q24 130 22 118 L42 84 Q44 54 68 48 A19 19 0 0 1 80 14 Z', m, 'M92 10 Q104 80 96 132 H146 V10 Z') + L('M54 112 Q80 124 106 112 M60 82 V104 M100 82 V104', NET, 3) + R(28, 130, 104, 20, m.p, 5)
def dai_da(m):  # đài, tế đàn, bệ
    return ''.join(P(f'M{80-w} {y} L{80-w+14} {y-14} H{80+w-14} L{80+w} {y} V{y+20} H{80-w} Z', f) for w, y, f in ((74, 128, m.t), (54, 98, m.c), (34, 68, m.c))) + E(80, 56, 20, 6, m.p, 3)
def cua(m): return R(14, 14, 132, 136, m.t, 4) + R(28, 28, 52, 122, m.c, 2) + R(80, 28, 52, 122, m.c, 2) + ''.join(C(x, y, 4, m.p, 2.4) for x in (42, 60, 100, 118) for y in (46, 66, 120)) + ''.join(C(x, 92, 7, 'none', 7) + C(x, 92, 7, 'none', 3, m.p) for x in (66, 94))
def giuong(m): return P('M10 92 L40 66 H152 L124 92 Z', m.c) + P('M124 92 L152 66 V86 L124 114 Z', m.t) + R(10, 92, 114, 22, m.c, 2) + ''.join(R(x, 114, 11, 28, m.t, 2) for x in (16, 106)) + R(140, 88, 9, 28, m.t, 2) + P('M40 66 V34 Q96 18 152 34 V66 Z', m.p)
def ghe(m): return P('M44 20 Q80 6 116 20 V84 H44 Z', m.p) + P('M28 84 H132 L142 104 H18 Z', m.c) + R(18, 104, 124, 12, m.t, 3) + ''.join(R(x, 116, 11, 34, m.t, 2) for x in (28, 121)) + L('M58 32 V74 M80 28 V74 M102 32 V74', NET, 3)
def bo_doan(m): return E(80, 104, 70, 32, m.t) + E(80, 90, 70, 32, m.c) + ''.join(E(80, 90, 70*k, 32*k, 'none', 2.6, m.t) for k in (.78, .55, .32)) + E(80, 90, 12, 5.6, m.p, 2.6)
def xe(m):      # xe, kiệu, liễn có bánh
    return R(40, 44, 80, 62, m.c, 3) + P('M26 46 Q54 38 66 16 H94 Q106 38 134 46 Z', m.p) + R(62, 58, 36, 48, m.t, 3, 3) + L('M118 104 H156', NET, 9) + L('M118 104 H156', m.t, 4) + ''.join(C(x, 122, 26, m.p) + C(x, 122, 17, '#FBF8F1', 3) + ''.join(G(L('M0 -17 V17', NET, 3), f'translate({x} 122) rotate({g})') for g in (0, 60, 120)) + C(x, 122, 5, m.t, 3) for x in (50, 108))
def du(m):      # dù, lọng, tán che
    d = 'M10 78 Q18 14 80 12 Q142 14 150 78 Q138 66 126 78 Q114 66 103 78 Q92 66 80 78 Q68 66 57 78 Q46 66 34 78 Q22 66 10 78 Z'
    return R(76, 70, 8, 80, m.p, 2) + C(80, 152, 5, m.p, 3) + kho(d, m, 'M100 6 Q124 40 126 84 H156 V6 Z') + L('M80 12 Q56 40 57 76 M80 12 Q104 40 103 76', NET, 2.8) + C(80, 9, 5, m.p, 3)
def dong_tien(m): return C(80, 80, 60, m.c) + C(80, 80, 48, 'none', 3, m.p) + R(66, 66, 28, 28, '#FBF8F1', 2) + L('M80 42 V56 M72 49 H88 M80 104 V118 M72 111 H88 M42 80 H56 M49 73 V87 M104 80 H118 M111 73 V87', NET, 3)
def chieng(m):  # chiêng, cồng, la treo dây, dùi bên cạnh
    return L('M38 44 Q80 -14 122 44', NET, 7) + L('M38 44 Q80 -14 122 44', m.p, 3) + C(80, 86, 58, m.c) + C(80, 86, 44, 'none', 3, m.t) + C(80, 86, 17, m.t, 3) + G(R(-4, -34, 8, 60, m.p, 3, 3) + C(0, -38, 11, m.t, 3), 'translate(136 128) rotate(-32)')
def ong(m):     # ống, đồng: hình trụ rỗng có nắp
    return quay(kho('M54 24 V140 Q80 154 106 140 V24 Z', m, 'M88 16 H110 V156 H88 Z') + E(80, 24, 26, 10, m.t) + R(50, 46, 60, 10, m.p, 4, 3) + R(50, 120, 60, 10, m.p, 4, 3), 28)
def vo_kiem(m): return quay(kho('M66 14 H94 V138 L80 156 L66 138 Z', m, 'M82 8 H98 V160 H82 Z') + R(61, 10, 38, 13, m.p, 4) + R(63, 48, 34, 9, m.p, 3, 3) + P('M65 128 H95 V138 L80 157 L65 138 Z', m.p) + L('M97 52 Q116 58 110 76', NET, 6) + L('M97 52 Q116 58 110 76', m.p, 2.4), 45)
def con_quay(m): return R(74, 14, 12, 40, m.p, 4) + kho('M22 66 Q80 40 138 66 Q128 112 80 152 Q32 112 22 66 Z', m, 'M108 48 Q112 100 78 156 H142 V48 Z') + L('M27 82 Q80 104 133 82', m.p, 5)
def chia(m): return G(C(80, 40, 22, 'none', 15) + C(80, 40, 22, 'none', 8, m.c) + R(75, 60, 10, 84, m.c, 2) + R(85, 116, 20, 9, m.c, 1) + R(85, 132, 15, 9, m.c, 1) + R(70, 62, 20, 9, m.p, 3, 3), 'rotate(-28 80 80)')
def long_nhot(m): return C(80, 12, 8, 'none', 7) + C(80, 12, 8, 'none', 3, m.p) + ''.join(L(f'M80 22 C{80+k*1.2:.0f} 26 {80+k} 44 {80+k} 64 V130', NET, 8) + L(f'M80 22 C{80+k*1.2:.0f} 26 {80+k} 44 {80+k} 64 V130', m.c, 3.4) for k in (-50, -30, -10, 10, 30, 50)) + R(22, 66, 116, 9, m.p, 3, 3) + R(18, 128, 124, 18, m.t, 5)
def ten(m): return quay(L('M80 30 V142', NET, 9) + L('M80 30 V142', m.t, 4) + P('M80 -4 L94 34 L80 27 L66 34 Z', m.c) + P('M80 112 L94 122 V152 L80 142 L66 152 V122 Z', m.p, 3), 45)
def mot_cham(m): return quay(P('M80 4 L87 46 L83 128 H77 L73 46 Z', m.c, 3.2) + C(80, 138, 9, m.p, 3.2), 40)
def riu(m):     # phủ, việt, búa có lưỡi
    return quay(R(75, 8, 10, 146, m.t) + kho('M84 22 Q104 26 128 6 Q146 44 128 86 Q104 62 84 66 Z', m, 'M118 0 Q132 44 118 92 H150 V0 Z') + P('M76 26 L54 34 V54 L76 62 Z', m.c) + R(70, 20, 20, 48, m.p, 4) + C(80, 152, 6, m.p, 3), 35)
def con(m): return quay(R(73, -4, 14, 168, m.c, 6) + P('M81 0 H86 V160 H81 Z', m.t, 0) + R(73, -4, 14, 168, 'none', 6) + R(70, -4, 20, 26, m.p, 5) + R(70, 138, 20, 26, m.p, 5), 45)
def no_(m): return quay(L('M18 74 L80 118 L142 74', NET, 2.4) + L('M18 74 Q46 34 80 40 Q114 34 142 74', NET, 13) + L('M18 74 Q46 34 80 40 Q114 34 142 74', m.c, 6.5) + R(72, 26, 16, 122, m.t, 4) + L('M80 16 V112', NET, 6) + P('M80 -8 L90 18 L80 13 L70 18 Z', m.c, 3) + R(69, 104, 22, 15, m.p, 3, 3), 25)
def phien_det(m): return P('M30 34 L112 14 L134 122 L50 146 Z', m.c) + P('M30 34 L22 42 L42 154 L50 146 Z M50 146 L42 154 L126 130 L134 122 Z', m.t, 3) + L('M44 44 L104 30 L120 112 L60 130 Z', m.p, 3)
def phat_tran(m):  # phất trần: cán dựng, túm lông dài vắt qua đầu cán rồi rủ xuống
    d = 'M108 20 C84 2 44 14 32 60 C24 92 26 122 18 152 L30 142 L38 156 L46 142 L56 152 C60 120 58 92 70 66 C78 50 92 44 106 42 Z'
    return quay(R(75, 34, 10, 122, m.t, 5), -8) + P(d, m.c) + L('M98 28 C70 22 48 44 42 78 C38 104 38 124 34 138 M100 35 C78 36 60 54 54 84 C50 108 52 126 50 138', m.t, 3) + G(R(-14, -9, 28, 18, m.p, 5), 'translate(103 32) rotate(-12)') + C(97, 152, 6, m.p, 3)
def cheo(m): return quay(R(75, -2, 10, 100, m.t, 4) + kho('M70 88 H90 Q102 110 98 150 Q80 164 62 150 Q58 110 70 88 Z', m, 'M84 84 H106 V164 H84 Z') + R(70, -4, 20, 12, m.p, 4), 40)
def yen(m): return kho('M18 44 Q22 24 40 34 Q56 60 84 60 Q112 58 124 30 Q142 22 144 44 Q140 78 112 88 L118 132 Q92 142 70 132 L62 90 Q26 84 18 44 Z', m, 'M100 50 Q124 90 112 140 H150 V20 Z') + L('M34 54 Q56 78 88 76 Q116 74 132 52', m.p, 4) + C(94, 118, 6, m.p, 3)
def non(m): return kho('M80 10 L136 126 Q80 156 24 126 Z', m, 'M80 10 L136 126 Q116 142 92 146 Z') + L('M54 66 Q80 78 107 66 M39 96 Q80 114 121 96', m.p, 4)
def mai_rua(m):
    d = 'M80 8 C116 8 136 40 134 82 C132 124 112 150 80 150 C48 150 28 124 26 82 C24 40 44 8 80 8 Z'
    tam = ''.join(P(f'M62 {y} H98 L108 {y+17} L98 {y+34} H62 L52 {y+17} Z', m.p, 2.8) for y in (24, 60, 96))
    return kho(d, m, 'M108 4 C126 56 118 116 72 156 H150 V4 Z', L('M52 41 L30 30 M52 77 H20 M52 113 L30 126 M108 41 L130 30 M108 77 H140 M108 113 L130 126 M62 58 L30 58 M98 58 H132 M62 96 L28 98 M98 96 L132 98', NET, 2.8)) + tam
def bat_(m):    # chũm chọe, phi bạt: cặp
    v = lambda x, y, g: G(E(0, 0, 44, 50, m.c) + E(0, 0, 32, 37, 'none', 2.8, m.t) + E(0, 0, 13, 15, m.t, 3) + L('M0 0 Q14 6 22 20', NET, 6) + L('M0 0 Q14 6 22 20', m.p, 2.6), f'translate({x} {y}) rotate({g})')
    return v(54, 62, -18) + v(108, 100, 14)
def chuoi_hat(m):  # phật châu, chuỗi hạt
    import math
    h = ''.join(vien(80 + 54*math.cos(math.radians(g)), 66 + 50*math.sin(math.radians(g)), 11.5, m.c, m.t) for g in range(112, 429, 24))
    return h + vien(80, 118, 14, m.p, m.t) + L('M80 132 V140', NET, 4) + P('M73 139 H87 L91 160 H69 Z', m.p, 3)
def ban_co(m):
    q = ''.join(E(x, y, 7, 4.6, f, 2.4) for x, y, f in ((56, 84, '#F4F1E8'), (78, 72, '#3E3E4A'), (98, 86, '#F4F1E8'), (92, 58, '#3E3E4A'), (66, 60, '#F4F1E8'), (118, 72, '#3E3E4A')))
    return P('M10 102 L36 42 H124 L150 102 Z', m.c) + cat('M10 102 L36 42 H124 L150 102 Z', ''.join(L(f'M{10+140*i/7:.0f} 102 L{36+88*i/7:.0f} 42', m.p, 2.4) for i in range(1, 7)) + ''.join(L(f'M0 {y} H160', m.p, 2.4) for y in (52, 63, 75, 88))) + P('M10 102 L36 42 H124 L150 102 Z', 'none') + q + R(10, 102, 140, 24, m.t, 3) + ''.join(R(x, 126, 16, 14, m.t, 2) for x in (20, 124))
def truyen_tong(m):  # truyền tống trận: đài tròn khắc trận văn, trụ đá quanh đài
    tr = lambda x, y, h: R(x - 6, y - h, 12, h, m.t, 2, 3) + P(f'M{x-6} {y-h} L{x} {y-h-11} L{x+6} {y-h} Z', m.p, 2.8)
    return tr(44, 74, 30) + tr(116, 74, 30) + E(80, 108, 74, 36, m.t) + E(80, 98, 74, 36, m.c) + E(80, 98, 56, 26, 'none', 3, m.p) + E(80, 98, 24, 11, m.p, 3) + ''.join(L(d, NET, 3) for d in ('M80 74 V86 M80 110 V122 M26 98 H50 M110 98 H134 M46 82 L62 90 M114 82 L98 90 M46 114 L62 106 M114 114 L98 106',)) + tr(18, 106, 34) + tr(142, 106, 34)
# ---- nhạc khí ----
def cam(m): return quay(kho('M50 6 Q80 -4 110 6 L104 60 L110 70 L102 154 H58 L50 70 L56 60 Z', m, 'M94 0 H114 V160 H94 Z') + ''.join(L(f'M{x} 14 V146', m.p, 2) for x in (62, 69, 76, 83, 90)) + R(54, 18, 52, 8, m.t, 2, 3) + R(58, 134, 44, 8, m.t, 2, 3), 40)
def sao(m): return quay(R(70, 2, 20, 156, m.c, 7) + R(68, 12, 24, 9, m.p, 3, 3) + R(68, 138, 24, 9, m.p, 3, 3) + ''.join(E(80, y, 4, 5, NET, 0) for y in (44, 66, 84, 102, 120)), 45)
def trong(m): return kho('M26 52 Q14 90 26 122 Q80 152 134 122 Q146 90 134 52 Z', m, 'M108 50 Q126 96 104 140 H150 V50 Z') + E(80, 50, 56, 22, m.p) + ''.join(C(x, y, 3.8, NET, 0) for x, y in ((34, 72), (56, 80), (80, 83), (104, 80), (126, 72), (32, 114), (56, 124), (80, 128), (104, 124), (128, 114)))
def oc(m): return kho('M14 96 Q40 60 78 42 Q120 28 142 58 Q156 92 128 122 Q100 146 78 124 Q48 122 14 96 Z', m) + P('M92 72 Q126 66 128 92 Q124 118 96 118 Q80 100 92 72 Z', m.t, 3) + L('M40 74 Q46 96 58 116 M62 54 Q62 88 80 118 M92 36 Q82 54 90 72', m.p, 4)
# ---- vật liệu ----
def da(m, d='M20 104 C18 74 40 58 58 48 C84 34 116 44 132 66 C150 90 144 122 118 130 C84 140 24 142 20 104 Z'): return kho(d, m, 'M108 34 C122 70 116 112 60 142 H160 V34 Z', L('M46 82 L62 74 M78 100 L96 94 M58 114 L70 118', m.p, 4))
def tang_bang(m):
    v = 'M20 116 L28 58 L62 28 L104 24 L138 60 L146 112 L112 142 L50 146 Z'
    return P(v, m.c) + P('M104 24 L138 60 L146 112 L112 142 L104 78 Z', m.t, 2.8) + P('M28 58 L62 28 L104 24 L104 78 L58 82 Z', m.p, 2.8) + L('M58 82 L50 146 M104 78 L112 142 M58 82 L104 78', NET, 2.8) + P(v, 'none')
def vien_da(m): return hach(80, 80, 2.1, m)      # tinh thạch, linh thạch, mảnh khoáng một viên
def dong_da(m): return hach(62, 66, 1.3, m) + hach(112, 98, 1.05, m, 30) + hach(52, 122, .85, m, -20) + hach(118, 44, .6, m, 50)
def thoi(m): return gach(16, -4, m.c, m.t, m.p).replace('translate(16 -4)', 'translate(4 -16) scale(1.18)')
def cat_(m):    # đống cát, phấn hạt
    d = 'M10 132 Q44 92 80 44 Q116 92 150 132 Q80 152 10 132 Z'; h = ''.join(C(x, y, 2.6, m.p, 0) for x, y in ((78, 66), (66, 86), (92, 88), (52, 108), (78, 104), (104, 112), (40, 126), (66, 126), (94, 130), (120, 128)))
    return kho(d, m, 'M80 44 Q96 96 90 146 H156 V44 Z', h)
def go(m): return quay(kho('M58 14 H102 V140 H58 Z', m, 'M88 0 H106 V150 H88 Z') + E(80, 14, 22, 9, m.p) + E(80, 14, 11, 4.4, 'none', 2.4) + L('M68 40 V88 M78 70 V124', m.t, 3), 40)
def xuong(m): return quay(kho('M70 38 C48 40 46 12 64 10 C72 -4 88 -4 96 10 C114 12 112 40 90 38 L92 122 C114 120 112 148 96 150 C88 164 72 164 64 150 C46 148 48 120 70 122 Z', m, 'M84 0 V160 H120 V0 Z'), 40)
def so(m): return kho('M80 14 C122 14 140 44 134 80 Q132 98 114 104 V130 Q80 144 46 130 V104 Q28 98 26 80 C20 44 38 14 80 14 Z', m, 'M104 10 Q122 60 104 140 H150 V10 Z') + E(56, 76, 15, 17, NET, 0) + E(104, 76, 15, 17, NET, 0) + C(56, 78, 4.5, m.p, 0) + C(104, 78, 4.5, m.p, 0) + P('M80 88 L73 104 H87 Z', NET, 0) + L('M64 116 V134 M80 118 V137 M96 116 V134', NET, 3)
def sung(m):
    d = 'M34 142 C24 88 60 30 134 14 C98 52 96 104 88 142 Q60 152 34 142 Z'
    return kho(d, m, 'M134 14 C82 56 80 104 72 150 H130 Z', L('M34 118 Q60 128 90 118 M40 94 Q64 104 92 94 M52 70 Q74 78 98 68', NET, 2.8)) + P('M30 132 Q60 146 92 132 L90 150 Q60 158 34 150 Z', m.p)
def nanh(m): return kho('M44 26 Q80 10 116 26 C122 74 104 122 66 152 C74 112 54 72 44 26 Z', m, 'M96 14 C96 70 88 116 62 156 H130 V14 Z') + P('M40 22 Q80 4 120 22 L117 42 Q80 26 45 42 Z', m.p)
def vay(m):     # mấy phiến vảy
    v = lambda x, y, k: G(kho('M0 -44 C30 -40 42 -10 36 14 Q22 40 0 48 Q-22 40 -36 14 C-42 -10 -30 -40 0 -44 Z', m, 'M10 -50 Q26 0 4 52 H46 V-50 Z') + L('M-20 10 Q0 28 20 10 M-22 -8 Q0 10 22 -8', m.p, 3), f'translate({x} {y}) scale({k})')
    return v(56, 58, .86) + v(110, 72, .8) + v(76, 112, .84)
def long(m):    # lông vũ
    d = 'M80 4 C116 36 116 96 86 126 H74 C44 96 44 36 80 4 Z'
    return quay(L('M80 120 V158', NET, 7) + L('M80 120 V158', m.p, 2.6) + kho(d, m, 'M80 0 H124 V130 H80 Z') + L('M80 18 V122', m.p, 3.4) + L('M80 58 L58 44 M80 84 L56 70 M80 70 L104 56 M80 98 L104 82', NET, 2.4), 30)
def bo_long(m): return ''.join(quay(L(f'M{80+k*9} 20 Q{80+k*3} 90 80 150', NET, 6.4) + L(f'M{80+k*9} 20 Q{80+k*3} 90 80 150', m.c if k % 2 else m.p, 2.8), 14) for k in range(-4, 5)) + G(R(68, 104, 26, 14, m.t, 4), 'rotate(14 80 80)')
def da_thu(m): return kho('M30 20 Q46 30 62 18 Q84 28 104 18 Q120 28 132 22 Q124 44 134 62 Q126 86 134 106 Q126 126 132 142 Q112 134 98 144 Q78 134 60 144 Q44 134 28 140 Q36 118 26 98 Q36 76 26 56 Q36 38 30 20 Z', m, 'M116 10 Q106 80 120 150 H146 V10 Z', L('M52 48 l10 6 M80 66 l12 4 M56 88 l10 5 M88 104 l12 4 M62 120 l10 3', m.p, 4))
def trung(m): return kho('M80 12 C120 26 138 110 114 134 Q80 158 46 134 C22 110 40 26 80 12 Z', m, 'M98 10 C120 70 112 126 66 152 H144 V10 Z', ''.join(E(x, y, a, a*.8, m.p, 0) for x, y, a in ((60, 60, 7), (84, 86, 9), (54, 104, 6), (90, 48, 5), (82, 122, 6))))
def thit(m): return kho('M24 84 C22 44 62 24 96 32 C136 40 150 84 128 114 C104 142 28 138 24 84 Z', m, 'M112 30 C126 70 112 116 60 140 H156 V30 Z') + E(74, 80, 22, 17, m.p, 3) + E(74, 80, 9, 7, m.t, 2.6)
def mat(m): return vien(80, 80, 56, '#FAF7EF', '#DDD6C6') + C(80, 80, 30, m.c, 3) + C(80, 80, 14, NET, 0) + C(80, 80, 21, 'none', 2.6, m.p)
def giot(m): return KM.giot_dich(Mau(p=m.c), 80, 92, 1.5)
def vai_giot(m): return KM.giot_dich(Mau(p=m.c), 56, 66, .92) + KM.giot_dich(Mau(p=m.c), 112, 78, .72) + KM.giot_dich(Mau(p=m.c), 82, 124, .62)
def nuoc(m):    # vũng, trì, suối
    return E(80, 96, 72, 40, m.t) + E(80, 90, 72, 38, m.c) + L('M34 84 Q46 76 58 84 T82 84 M78 104 Q90 96 102 104 T126 104 M52 116 Q62 110 72 116', m.p, 4)
def tron_(m): return vien(80, 80, 46, m.c, m.t)      # viên cầu trơn: nội đan, yêu đan, tinh hạch tròn
# ---- cây ----
def nam(m): return P('M72 82 C74 110 60 128 66 150 H94 C90 128 92 108 92 82 Z', m.p) + kho('M12 74 C12 36 48 22 80 24 C116 24 148 40 148 74 C140 92 112 84 80 86 C48 84 20 92 12 74 Z', m, 'M118 20 C128 50 120 80 100 92 H156 V20 Z') + L('M28 66 Q44 42 80 42 Q114 42 130 64 M48 70 Q60 58 80 58 Q98 58 110 70', m.t, 3.4)
def truc(m): 
    t = lambda x, y0, w: ''.join(R(x, y, w, 34, m.c, 5) for y in range(y0, 150, 34)) + ''.join(R(x-3, y-3, w+6, 6, m.t, 3, 2.6) for y in range(y0+34, 150, 34))
    return t(52, 14, 20) + t(92, 30, 17) + la(72, 44, 62, 40, 9, m.p) + la(52, 82, -64, 38, 9, m.p) + la(110, 62, 58, 40, 9, m.p) + la(92, 102, -50, 32, 8, m.p)
def sen(m): 
    c = lambda g, f: G(P('M0 0 C-22 -16 -20 -58 0 -78 C20 -58 22 -16 0 0 Z', f, 3.2), f'translate(80 112) rotate({g})')
    return c(-76, m.t) + c(76, m.t) + c(-50, m.c) + c(50, m.c) + c(-25, m.c) + c(25, m.c) + c(0, m.c) + E(80, 118, 40, 12, m.p)
def la_cay(m): return la(80, 150, 0, 140, 46, m.c, False) + L('M80 156 V30 M80 116 L54 96 M80 116 L106 96 M80 88 L56 68 M80 88 L104 68 M80 62 L64 48 M80 62 L96 48', m.t, 3.4)
def canh(m): return day('M30 146 C56 120 78 92 118 22', m.c, 6) + day('M76 98 C92 96 112 92 134 74', m.c, 4) + la(116, 26, 10, 26, 8, m.p) + la(104, 48, -64, 38, 10, m.p) + la(132, 76, 54, 26, 9, m.p) + la(78, 94, -56, 42, 11, m.p) + la(56, 122, 84, 34, 9, m.p)
def re(m):
    d = lambda p, w: L(p, NET, w+6) + L(p, m.c, w)
    return d('M80 30 C76 70 96 84 84 150', 9) + d('M80 62 C60 84 46 88 24 124', 5) + d('M86 74 C104 90 118 92 138 126', 5) + d('M84 104 C72 120 62 126 52 150', 3.6) + d('M88 106 C98 122 104 128 114 150', 3.6) + la(76, 34, -38, 32, 10, m.p) + la(82, 34, 34, 34, 10, m.p)
def hat(m): return ''.join(G(kho('M0 -26 C20 -14 20 16 0 26 C-20 16 -20 -14 0 -26 Z', m, 'M6 -30 Q14 0 0 30 H24 V-30 Z'), f'translate({x} {y}) rotate({g})') for x, y, g in ((52, 56, -28), (106, 52, 24), (80, 96, 8), (38, 112, 40), (124, 112, -30)))
def san_ho(m):  # san hô: nhánh tù đầu, không lá
    ds = ('M80 140 V84', 'M80 112 C56 104 44 84 40 50', 'M80 104 C104 98 118 80 122 44', 'M80 84 C74 60 70 44 72 16', 'M46 84 C32 78 24 68 20 54', 'M114 80 C128 76 138 66 142 52', 'M78 60 C90 52 94 42 96 28')
    return ''.join(L(d, NET, 19) for d in ds) + ''.join(L(d, m.c, 12) for d in ds) + E(80, 144, 44, 12, m.p)
def vay1(m): return G(kho('M0 -44 C30 -40 42 -10 36 14 Q22 40 0 48 Q-22 40 -36 14 C-42 -10 -30 -40 0 -44 Z', m, 'M10 -50 Q26 0 4 52 H46 V-50 Z') + L('M-20 10 Q0 28 20 10 M-22 -8 Q0 10 22 -8', m.p, 3), 'translate(80 78) scale(1.45)')
def xac_trung(m):  # xác, vỏ côn trùng: nằm nghiêng, chân co
    ch = ''.join(L(f'M{80+k*26} {y} Q{80+k*56} {y-10} {80+k*46} {y+16}', NET, 6) for k in (-1, 1) for y in (66, 90, 112))
    return G(ch + L('M70 28 Q56 10 44 16 M90 28 Q104 10 116 16', NET, 4) + C(80, 38, 17, m.t) + kho('M80 50 C112 50 118 84 110 116 Q98 146 80 150 Q62 146 50 116 C42 84 48 50 80 50 Z', m, 'M80 44 H124 V156 H80 Z') + L('M80 52 V148', NET, 3) + L('M56 76 Q80 86 104 76 M54 102 Q80 112 106 102', m.p, 4), 'rotate(18 80 80)')
def co_la(m):   # cỏ chỉ có lá, không hoa: dáng khung 35 bỏ cành bông
    l = lambda d, f: P(d, f, 3.4)
    return (l('M76 146 C70 104 44 72 8 84 C44 56 82 86 86 146 Z', m.t) + l('M78 146 C86 98 116 78 154 98 C122 62 78 82 72 146 Z', m.t) + l('M74 146 C74 96 72 52 88 14 C94 56 92 104 86 146 Z', m.t)
        + l('M74 146 C74 92 52 40 20 22 C64 32 88 88 86 146 Z', m.c) + l('M78 146 C88 104 112 58 142 46 C122 74 98 108 90 146 Z', m.c) + P('M46 150 Q56 136 68 142 Q80 132 92 142 Q106 136 114 150 Z', m.p))
def nghien(m):  # nghiên mực
    return P('M16 74 L46 40 H150 L122 74 Z', m.c) + P('M122 74 L150 40 V88 L122 124 Z', m.t) + R(16, 74, 106, 50, m.c, 2) + P('M40 68 L58 48 H128 L112 68 Z', m.p, 3) + L('M16 92 H122', NET, 2.6)
def xac(m):     # thi thể: nằm phủ vải, không lộ hình
    d = 'M10 124 C10 96 24 86 40 88 C50 66 84 62 104 74 C116 76 124 84 130 82 C146 78 154 96 150 124 Z'
    return E(80, 128, 74, 14, m.t) + kho(d, m, 'M112 70 C120 96 90 118 40 128 H156 V70 Z') + L('M40 88 C44 100 40 112 34 122 M74 70 C80 88 74 106 66 122 M104 76 C110 92 106 108 100 122', NET, 2.8) + L('M12 120 Q80 132 148 120', m.p, 4)
# ---- giấy ----
def to_giay(m): return G(kho('M36 14 H118 L132 30 V146 H36 Z', m) + P('M118 14 V30 H132 Z', m.t, 3) + ''.join(L(f'M{x} 34 V{y}', NET, 2.8) for x, y in ((112, 120), (98, 128), (84, 112), (70, 128), (56, 96))) + R(46, 112, 17, 17, m.p, 2, 2.6), 'rotate(-5 80 80)')
def tranh(m): return R(38, 20, 84, 120, m.c, 1) + R(28, 8, 104, 14, m.p, 6) + R(28, 138, 104, 14, m.p, 6) + L('M58 8 L80 -4 L102 8', NET, 3) + P('M62 128 Q58 98 68 78 Q80 70 92 78 Q102 98 98 128 Z', m.t, 2.8) + C(80, 58, 11, m.t, 2.8)
def ban_do(m): return K.do(m).replace(L('M42 106 L64 72 L78 90 L98 58 L118 106', NET, 3), L('M42 112 Q58 84 74 94 T112 52', m.t, 4.4) + L('M106 46 l12 12 M118 46 l-12 12', NET, 3.4)).replace(C(60, 54, 8, m.p, 3), P('M44 62 L56 44 L68 62 Z', m.t, 2.6))
def lenh_tron(m): return C(80, 80, 60, m.c) + C(80, 80, 46, 'none', 3, m.p) + P('M80 52 L104 80 L80 108 L56 80 Z', m.p, 3)
def lenh_tam_giac(m): return kho('M80 8 Q90 8 96 20 L146 126 Q150 142 134 142 H26 Q10 142 14 126 L64 20 Q70 8 80 8 Z', m) + P('M80 40 L120 124 H40 Z', 'none', 3, m.p) + P('M80 72 L94 94 L80 114 L66 94 Z', m.p, 3) + C(80, 26, 5, m.p, 2.8)
def lenh_vuong(m): return R(42, 22, 76, 116, m.c, 8) + P('M52 46 H108 V128 H52 Z', 'none', 3, m.p) + C(80, 34, 5, m.p, 2.8) + L('M80 22 V6', NET, 5) + ''.join(L(d, NET, 3.4) for d in ('M66 62 H94 M80 56 V80 M68 72 L64 82 M92 72 L96 82', 'M68 94 H92 V106 H68 Z M80 88 V118 M62 118 H98'))
# ---- khí, quang ----
def quang(m):   # quang cầu, đoàn khí: ba lớp phẳng, không viền
    return C(80, 80, 58, m.t, 0).replace('/>', ' opacity=".45"/>') + C(80, 80, 44, m.c, 0) + C(80, 80, 24, m.p, 0)
# ---- khung bù cuối hạng E ----
def quat_long(m):   # quạt lông: bảy lông vũ xòe, cán ngắn
    lg = ''.join(G(P('M80 112 C62 84 62 36 80 6 C98 36 98 84 80 112 Z', m.c, 3) + L('M80 104 V24 M80 50 L71 40 M80 50 L89 40 M80 72 L70 61 M80 72 L90 61', m.t, 2.6), f'rotate({a} 80 116)') for a in (-66, 66, -44, 44, -22, 22, 0))
    return lg + R(74, 114, 12, 42, m.p, 5) + P('M58 112 Q80 92 102 112 L94 126 H66 Z', m.p)
def quat_ba_tieu(m):   # quạt ba tiêu: một tàu lá, gân giữa và gân xiên
    d = 'M80 116 C40 118 14 92 20 58 C26 24 56 6 80 4 C104 6 134 24 140 58 C146 92 120 118 80 116 Z'
    return R(74, 108, 12, 48, m.p, 5) + kho(d, m, 'M80 0 H150 V124 H80 Z') + L('M80 116 V18 M80 100 L34 82 M80 100 L126 82 M80 76 L30 52 M80 76 L130 52 M80 50 L46 26 M80 50 L114 26', NET, 2.8) + R(66, 108, 28, 12, m.p, 4)
def binh_phong(m):   # bình phong ba cánh, tranh mây
    may = 'M62 74 q0 -10 10 -9 q8 -10 17 0 q11 -1 10 9 Z'
    return P('M10 34 L54 20 V136 L10 148 Z', m.p) + P('M150 34 L106 20 V136 L150 148 Z', m.p) + R(50, 14, 60, 124, m.p, 3) + P('M18 45 L46 36 V126 L18 134 Z', m.c, 2.8) + P('M142 45 L114 36 V126 L142 134 Z', m.t, 2.8) + R(58, 24, 44, 102, m.c, 1, 2.8) + P(may, m.t, 2.4) + G(P(may, m.t, 2.4), 'translate(0 30)')
def guong_tam_giac(m):   # gương tam giác: viền, mặt gương
    return P('M80 12 L148 134 H12 Z', m.p, 4) + P('M80 40 L125 121 H35 Z', m.c, 3) + P('M80 40 L125 121 H88 L66 65 Z', m.t, 0) + P('M80 40 L125 121 H35 Z', 'none', 3)
def thuan_tron(m):   # thuẫn tròn
    return kho_tron(m) + C(80, 80, 50, 'none', 3) + C(80, 80, 20, m.p) + ''.join(C(x, y, 4, m.p, 2.4) for x, y in ((80, 20), (80, 140), (20, 80), (140, 80)))
def kho_tron(m): return C(80, 80, 70, m.c, 0) + P('M80 10 A70 70 0 0 1 80 150 Z', m.t, 0) + C(80, 80, 70, 'none')
def tran_mau(m):   # trận kỳ nhiều màu: bàn khung 33, năm cờ ngũ sắc
    co = lambda x, y, h: R(x, y, 5, 52, NET, 2, 1) + P(f'M{x+5} {y+2} L{x+30} {y+12} L{x+5} {y+24} Z', h, 3)
    trong = K.tran(m); i = min(trong.index(q) for q in [R(14, 52, 5, 58, m.t, 2, 2.4)])
    return trong[:i] + ''.join(co(*v) for v in ((45, 14, '#5BA86A'), (108, 14, '#D4574A'), (10, 50, '#4E82C8'), (134, 50, '#B07A48'), (76, 62, '#E8BC4A')))
# ---- lấy lại hình user đã duyệt ở hạng A-D, chỉ đổi màu (góp ý hạng E 2026-12-30: có hình duyệt rồi thì không vẽ dáng khác) ----
def _manh(m, trong):   # mảnh đồng hạng B (Phạm Thánh Chân Phiến): elip hơi vuông, cạnh nham nhở
    import math, random
    r = random.Random(8); pt = lambda g, z: tuple((k + z) * math.copysign(abs(t)**(2/3.2), t) for k, t in ((49, math.cos(g)), (76, math.sin(g))))
    d = 'M' + ' L'.join(f'{80+x:.1f} {80+y:.1f}' for x, y in (pt(2*math.pi*i/46, r.choice((0, -.8, .8, -2, .4))) for i in range(46))) + ' Z'
    return P(d, m.c) + cat(d, P('M112 -10 H170 V170 H56 Q112 130 112 -10 Z', m.t, 0)) + P(d, 'none') + trong
def manh(m): return _manh(m, ''.join(net_phu(((i % 4, x, y, 1.15),), m.p, 3) for i, (x, y) in enumerate((x, y) for x in (62, 98) for y in (40, 66, 92, 118))))
def pham_thanh(m):
    import hang_b2, re
    return re.sub(r'<filter.*?</filter>', '', hang_b2.pham_thanh())
def truyen_tong(m):     # hạng B, Truyền Tống Trận
    import math
    dai = K.bat_giac(78, 122, .42, m.t) + K.bat_giac(78, 112, .42, m.c) + E(80, 112, 54, 22.5, 'none', 3, m.p) + E(80, 112, 34, 14, 'none', 2.6, m.p)
    ph = ''.join(G(net_phu(((i % 4, 0, 0, 1.15),), m.p, 2.4), f'translate({80+44*math.cos(math.radians(a)):.1f} {112+18.4*math.sin(math.radians(a)):.1f}) scale(1 .7)') for i, a in enumerate(range(0, 360, 45)))
    return dai + ph + P('M46 112 L40 8 H120 L114 112 A34 14 0 0 1 46 112 Z', m.p, 0).replace('/>', ' opacity=".3"/>') + ''.join(L(f'M{x} {a} V{b}', '#FFFFFF', 3) for x, a, b in ((60, 78, 52), (74, 60, 28), (90, 84, 50), (102, 66, 40)))
def binh_phong(m):      # hạng D, Bình phong Thiên Hà Tứ Bảo, không cửa đen
    return ''.join(P(f'M{x} {a} L{x+44} {b} V{b+112} L{x} {a+112} Z', c) for x, a, b, c in ((14, 18, 28, m.c), (58, 28, 18, m.c), (102, 18, 28, m.t))) + L('M24 62 q10 -14 22 0 M68 66 q12 -16 26 -2 M66 96 q12 -14 26 -2 M112 62 q10 -12 24 4', m.p, 4) + ''.join(L(f'M{x} {y} v12', NET, 5) for x, y in ((16, 131), (58, 141), (102, 131), (144, 141)))
def mai_rua(m):         # hạng B, Quy Xác Pháp Khí
    d = 'M80 10 C120 12 142 44 142 82 C142 122 114 150 80 150 C46 150 18 122 18 82 C18 44 40 12 80 10 Z'
    return kho(d, m, 'M112 0 C140 60 130 124 72 154 H150 V0 Z') + P('M80 30 L98 42 V62 L80 74 L62 62 V42 Z M80 74 L98 86 V108 L80 120 L62 108 V86 Z', m.p, 3) + L('M80 30 V11 M80 120 V149 M62 42 L38 26 M98 42 L122 26 M62 62 L44 74 L62 86 M98 62 L116 74 L98 86 M44 74 H19 M116 74 H141 M62 108 L38 130 M98 108 L122 130', NET, 3)
def ten(m):             # hạng B, Kim Lôi Trúc Tiểu Tiễn
    return quay(R(76, 34, 8, 104, m.t, 2) + ''.join(R(73.5, y, 13, 4.4, m.p, 2.2, 2.2) for y in (58, 82, 106)) + P('M80 4 L95 38 L80 31 L65 38 Z', m.c) + P('M76 116 L60 128 V154 L76 142 Z M84 116 L100 128 V154 L84 142 Z', m.p, 3), 45)
def vay1(m):            # hạng D, Lân phiến màu bạc
    return kho('M80 14 C112 22 136 40 138 66 C138 106 112 134 80 150 C48 134 22 106 22 66 C24 40 48 22 80 14 Z', m, 'M100 10 C116 60 108 110 70 152 H150 V10 Z') + L('M80 34 V126 M52 48 Q56 88 72 118 M108 48 Q104 88 88 118', m.p, 3.2)
def vay(m): return ''.join(G(vay1(m), f'translate({x} {y}) scale({k})') for x, y, k in ((-2, 2, .58), (66, 16, .56), (24, 66, .58)))
def nuoc(m):            # hạng B, Tẩy Linh Trì
    import math
    return E(80, 96, 72, 40, '#A8A294') + E(80, 90, 58, 28, m.c, 3) + L('M44 87 Q56 81 68 87 M84 99 Q98 93 112 99 M78 81 Q88 76 98 81', m.p, 3.8) + ''.join(L(f'M{80+59*math.cos(a):.0f} {93+29*math.sin(a):.0f} L{80+71*math.cos(a):.0f} {96+38*math.sin(a):.0f}', NET, 2.8) for a in (math.radians(x) for x in range(10, 370, 36)))
def cat_(m):            # hạng C, Liệt Sát Kim Cương Sa: hạt cát xoáy
    import math, random
    r = random.Random(8); h = ''
    for i in range(110):
        t = i/109; g = t*4.3*math.pi; d = 6 + 64*t; h += C(round(80 + d*math.cos(g) + r.uniform(-5, 5), 1), round(82 + d*.8*math.sin(g) + r.uniform(-5, 5), 1), round(r.uniform(2.8, 5.4), 1), r.choice((m.c, m.c, m.t, m.p)), 1.7)
    return h
def mot_cham(m):        # hạng C, Tinh Hóa Phi Châm
    d = 'M80 2 L87 60 L83 156 H77 L73 60 Z'; return quay(P(d, m.c) + P('M80 2 L87 60 L83 156 H80 Z', m.t, 0) + P(d, 'none') + L('M78 34 V120', m.p, 2.4))
def du(m):              # hạng D, Ích Lôi Tán
    d = 'M10 78 C16 34 50 16 80 16 C110 16 144 34 150 78 Q134 68 122 80 Q108 68 94 80 Q80 68 66 80 Q52 68 38 80 Q26 68 10 78 Z'; c = 'M80 70 V138 Q80 150 92 148 Q100 146 98 136'
    return G(L(c, NET, 9) + L(c, m.p, 4) + kho(d, m, 'M100 10 Q124 40 122 86 H160 V10 Z') + L('M80 16 Q62 40 66 80 M80 16 Q98 40 94 80 M80 16 Q36 40 38 80 M80 16 Q124 40 122 80', NET, 2.6) + L('M80 16 V6', NET, 6), 'rotate(14 80 80)')
def trao_(m):           # hạng D, Tinh tráo
    d = 'M18 132 C18 50 48 18 80 18 C112 18 142 50 142 132 Z'
    return kho(d, m, 'M104 10 C124 50 128 100 120 140 H160 V10 Z', L('M18 98 H142 M26 64 H134 M80 18 V132 M50 26 Q40 80 44 132 M110 26 Q120 80 116 132', m.p, 2.6)) + E(80, 134, 66, 12, m.c)
def xac_ret(m):         # xác rết: thân nhiều đốt nằm cong, chân co, mắt nhắm
    import math
    q = [(22 + 112*t, 82 - 34*math.sin(t*2*math.pi)) for t in (i/400 for i in range(401))]; dai = [0]
    for (x, y), (u, v) in zip(q, q[1:]): dai.append(dai[-1] + math.hypot(u-x, v-y))
    N = 15; pt = [q[min(range(401), key=lambda j: abs(dai[j] - dai[-1]*i/(N-1)))] for i in range(N)]; ch = dot = ''
    for i, (x, y) in enumerate(pt):
        a, b = pt[max(0, i-1)], pt[min(N-1, i+1)]; g = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); k = min(1, .62 + .1*i)
        if 0 < i < N-1: ch += G(L('M0 -10 Q-4 -24 5 -27 M0 10 Q-4 24 5 27', NET, 4), f'translate({x:.1f} {y:.1f}) rotate({g:.0f}) scale({k:.2f})')
        dot += G(R(-8.5, -13, 17, 26, m.c if i % 2 else m.t, 6, 3), f'translate({x:.1f} {y:.1f}) rotate({g:.0f}) scale({k:.2f})')
    return ch + dot + L('M140 70 Q148 54 158 58 M146 92 Q158 100 160 88 M20 80 L6 70 M20 86 L5 92', NET, 3.4) + C(138, 82, 15, m.p) + L('M135 78 l7 7 M142 78 l-7 7', NET, 2.8)
def ty_ba(m):           # hạng D, Sá Linh Tỳ Bà
    d = 'M72 48 C70 68 34 84 34 116 C34 142 56 152 80 152 C104 152 126 142 126 116 C126 84 90 68 88 48 Z'
    s = P('M74 8 Q66 -2 78 -4 Q92 -4 88 10 L88 50 H72 Z', m.p) + kho(d, m, 'M96 50 C128 96 118 134 70 154 H134 V50 Z') + ''.join(L(f'M{x} 4 V126', '#FBF3D8', 1.8) for x in (75.5, 79, 82.5, 86)) + R(62, 124, 38, 8, m.p, 3, 3) + ''.join(L(f'M72 {y} H89', NET, 2.4) for y in (24, 34, 44)) + ''.join(L(f'M{x} {y} h12', NET, 5) for x, y in ((60, 6), (60, 16), (90, 6), (90, 16))) + E(56, 108, 4, 8, m.p, 2.4) + E(104, 108, 4, 8, m.p, 2.4)
    return G(s, 'rotate(22 80 80)')
def canh_trung(m):   # cánh côn trùng (chuồn chuồn, bọ): hai cặp cánh màng dài có gân, không lông
    tr = G(P('M0 0 C-14 -20 -52 -40 -68 -30 C-78 -20 -60 -2 0 6 Z', m.c) + L('M-4 0 C-24 -10 -46 -20 -66 -24 M-20 -8 L-30 -26 M-36 -15 L-48 -32 M-24 -8 L-40 -3 M-42 -16 L-58 -10', m.t, 2.6), 'translate(74 66)')
    du = G(P('M0 0 C-22 2 -52 20 -56 42 C-54 58 -34 52 0 12 Z', m.p) + L('M-4 6 C-20 14 -38 28 -50 44 M-18 13 L-34 14 M-32 25 L-48 26 M-22 17 L-24 32', m.t, 2.6), 'translate(74 76)')
    return tr + du + G(tr + du, 'matrix(-1 0 0 1 160 0)')
def ky_tu(m):        # phù văn, ký tự phát sáng: chỉ nét chữ, không giấy
    d = 'M80 18 V142 M44 44 H116 M34 78 Q80 62 126 78 M52 44 Q50 104 28 128 M108 44 Q110 104 132 128 M62 104 H98 M66 126 Q80 114 94 126'
    return L(d, NET, 17) + L(d, m.c, 9.5) + C(80, 78, 8, m.p, 3)
def te(m):           # tượng con tê giác nhỏ, đầu quay trái
    xa = P('M58 104 H76 V136 H56 Z M118 102 H134 V136 H116 Z', m.t)
    than = 'M30 74 C36 60 48 54 58 56 C76 40 116 40 134 58 C148 72 148 96 138 108 V140 H116 V116 Q96 122 76 116 V140 H54 V108 C46 106 44 100 40 98 C28 102 14 98 12 88 C12 80 22 78 30 74 Z'
    return (L('M142 74 Q156 82 152 100', NET, 9) + L('M142 74 Q156 82 152 100', m.c, 3.6) + xa + kho(than, m, 'M12 98 Q80 104 150 84 V150 H12 Z')
            + P('M14 84 C6 70 6 52 14 40 C18 54 24 66 32 74 Z', m.p) + P('M33 73 C31 66 33 60 37 56 C39 62 42 66 44 68 Z', m.p, 3)
            + P('M56 58 C50 44 56 36 64 34 C70 44 70 52 66 60 Z', m.c, 3.4) + C(40, 80, 3.6, NET, 0) + L('M72 58 Q82 78 74 102 M118 56 Q110 76 118 100 M16 92 Q24 94 30 90', NET, 3))
def lan_giap(m):     # dáng Hoàng Lân Giáp đã duyệt (hạng B), đổi màu theo món
    from hang_b3 import hoang_lan
    t = hoang_lan()
    for cu, moi in (('#2C2E37', m.t), ('#3A3D48', m.c), ('#F2F4F6', m.c), ('#8A90A0', m.p)): t = t.replace(cu, moi)
    return t
PHU = {k: v for k, v in dict(canh_trung=(canh_trung, 'cánh côn trùng', 'cặp cánh dưới'), ky_tu=(ky_tu, 'phù văn, ký tự phát sáng (không giấy)', 'chấm giữa'), te=(te, 'tượng tê giác', 'sừng'), lan_giap=(lan_giap, 'nội giáp phủ vảy, dáng Hoàng Lân Giáp', 'viền cổ, đai'),
 ty_ba=(ty_ba, 'đàn tỳ bà', 'cần đàn'),
 manh=(manh, 'mảnh, phiến đồng / đá / ngọc khắc chữ', 'chữ khắc'), pham_thanh=(pham_thanh, 'Phạm Thánh Chân Phiến', '(bỏ)'), long_trao=(trao_, 'tráo, lồng chắn', 'đường nối'), xac_ret=(xac_ret, 'xác rết', 'đầu'),
 thuan_tron=(thuan_tron, 'thuẫn tròn', 'núm, đinh'), tran_mau=(tran_mau, 'trận kỳ nhiều màu (năm cờ ngũ sắc cố định), than là màu bàn', 'âm dương'),
 quat_long=(quat_long, 'quạt lông vũ', 'cán'), quat_ba_tieu=(quat_ba_tieu, 'quạt ba tiêu', 'cán'), binh_phong=(binh_phong, 'bình phong', 'khung gỗ'), guong_tam_giac=(guong_tam_giac, 'gương tam giác', 'viền'),
 hop=(hop, 'hộp, hạp, rương', 'nắp'), binh_ngoc=(binh_ngoc, 'bình ngọc, lọ sứ cổ thon', 'nút, miệng'), vo=(vo, 'vò, chum, vại, hũ rượu', 'vải bịt'), chen=(chen, 'chén, ly, tách', 'nước trong chén'), gio=(gio, 'giỏ, lẵng', 'quai'), quan_tai=(quan, 'quan tài', 'nắp'), lu_huong=(lu, 'lư hương', 'vành, que hương'), huong=(huong, 'nén hương', 'đầu cháy'), bot=(bot, 'thuốc bột, phấn, tán', 'giấy gói'),
 boi=(boi, 'ngọc bội', 'dây tua'), boi_vuong=(boi_vuong, 'ngọc bội vuông', 'dây tua'), boi_trang=(boi_trang, 'ngọc bội hình trăng khuyết, ngọc quyết', 'dây tua'), boi_diep=(boi_diep, 'ngọc bội hình bướm', 'dây tua'), dai=(dai, 'dải lụa, đai, khăn quàng', 'đường viền'), vai=(vai, 'tấm vải, sa, khăn trải phẳng, cẩm mạt', 'viền'), giap_sat=(giap_sat, 'chiến giáp, giáp sắt (không phải áo vải)', 'đai, hộ tâm'), mat_na=(mat_na, 'mặt nạ', 'điểm trán'), mu=(mu, 'mũ, quan, khôi', 'vành'), giay=(giay, 'giày, ủng', 'cổ giày'), gang=(gang, 'găng tay, bao tay', 'cổ tay'), tram=(tram, 'trâm cài', 'hạt đầu trâm'),
 day=(day_, 'dây, thừng, tác', 'đầu dây'), roi=(roi, 'roi, tiên (鞭)', 'vành cán'), lien=(lien, 'xiềng xích, tỏa liên không khóa', '(bỏ)'), keo=(keo, 'kéo, tiễn đao', 'vòng tay cầm'), moc=(moc, 'móc, câu', 'khuyên treo'), trao=(trao, 'vuốt, trảo đeo tay', 'đai'), cuoc=(cuoc, 'cuốc, xẻng, cày', 'khớp cán'), la_ban=(la_ban, 'la bàn, pháp bàn dò tìm', 'lòng bàn'), tran_ban=(tran_ban, 'trận bàn, pháp bàn không cờ; trận pháp', 'tâm bàn'), tru=(tru, 'cột, trụ', 'đầu trụ'), bia=(bia, 'bia đá', 'chữ khắc'), tuong=(tuong, 'tượng', 'đế'), dai_da=(dai_da, 'tế đàn, đài, bệ', 'mặt đài'), cua=(cua, 'cửa, cổng, môn', 'đinh cửa'), giuong=(giuong, 'giường, tháp nằm', 'lưng giường'), ghe=(ghe, 'ghế, bàn, tọa ỷ', 'lưng ghế'), bo_doan=(bo_doan, 'bồ đoàn', 'tâm'), xe=(xe, 'xe, kiệu, liễn có bánh', 'mái, bánh'),
 vo_kiem=(vo_kiem, 'vỏ kiếm, bao đao', 'đai, bịt đầu'), con_quay=(con_quay, 'con quay', 'cán, đai'),
 chia=(chia, 'chìa khóa', 'đai'), long_nhot=(long_nhot, 'lồng', 'vòng đai'), ten=(ten, 'mũi tên rời, phi tiễn', 'đuôi tên'), mot_cham=(mot_cham, 'châm, đinh, dùi một cái', 'đầu châm'),
 riu=(riu, 'phủ, việt, rìu, búa có lưỡi', 'đai đầu rìu'),
 con=(con, 'côn, bổng, gậy thẳng', 'bịt hai đầu'), no=(no_, 'nỏ', 'lẫy nỏ'),
 phien_det=(phien_det, 'phiến mỏng dẹt: phiến đồng, phiến ngọc, thạch phiến, mảnh', 'đường viền trong'),
 phat_tran=(phat_tran, 'phất trần', 'cổ cán'), cheo=(cheo, 'mái chèo', 'đầu cán'), yen=(yen, 'yên ngồi, yên thú', 'viền'), non=(non, 'vật hình nón, chóp', 'vòng đai'), mai_rua=(mai_rua, 'mai rùa', 'ô giữa'), bat=(bat_, 'phi bạt, chũm chọe (cặp)', 'dây cầm'),
 chuoi_hat=(chuoi_hat, 'phật châu, chuỗi hạt', 'hạt cái, tua'), ban_co=(ban_co, 'bàn cờ', 'đường kẻ'), truyen_tong=(truyen_tong, 'truyền tống trận', 'trận văn, đầu trụ'),
 chieng=(chieng, 'chiêng, cồng, la', 'dây treo, cán dùi'), ong=(ong, 'ống trúc, ống đồng, ống đựng', 'đai'),
 du=(du, 'dù, lọng, tán che', 'cán, chóp'), dong_tien=(dong_tien, 'đồng tiền, tiền cổ', 'viền trong'),
 cam=(cam, 'đàn cầm, đàn tranh, đàn nói chung', 'dây đàn'), sao=(sao, 'sáo, tiêu, địch', 'đai'), trong=(trong, 'trống', 'mặt trống'), oc=(oc, 'tù và, ốc, vỏ sò', 'vân'),
 da=(da, 'đá thô, khoáng thạch đục', 'vân đá'), tang_bang=(tang_bang, 'khối băng, huyền băng, khối lớn nhiều mặt', 'mặt sáng'), vien_da=(vien_da, 'linh thạch, tinh thạch, ngọc: một viên', 'mặt sáng'), dong_da=(dong_da, 'linh thạch, tinh thạch: nhiều viên', 'mặt sáng'), thoi=(thoi, 'thỏi, nén kim loại, vàng bạc', 'mặt trên'), cat=(cat_, 'cát, sa, thổ', 'hạt'), go=(go, 'khúc gỗ, linh mộc làm vật liệu', 'mặt cắt'), xuong=(xuong, 'xương, cốt', '(bỏ)'), so=(so, 'đầu lâu, sọ', 'đốm mắt'), sung=(sung, 'sừng, giác', 'gốc sừng'), nanh=(nanh, 'nanh, răng, móng rời', 'gốc'), vay=(vay, 'vảy, lân phiến, mai', 'vân'), long=(long, 'lông vũ', 'sống lông'), bo_long=(bo_long, 'lông mao, gân, râu, tóc', 'sợi xen'), da_thu=(da_thu, 'da thú, da giao', 'đốm'), trung=(trung, 'trứng', 'đốm'), thit=(thit, 'thịt, nội tạng, thi thể lấy làm vật liệu', 'mỡ'), mat=(mat, 'mắt, nhãn châu', 'vành tròng'), giot=(giot, 'một giọt: tinh huyết, linh nhũ', '(bỏ)'), vai_giot=(vai_giot, 'vài giọt', '(bỏ)'), nuoc=(nuoc, 'ao, trì, suối', 'gợn sóng'), tron=(tron_, 'yêu đan, nội đan, tinh hạch tròn, viên cầu trơn', '(bỏ)'),
 nam=(nam, 'nấm, linh chi', 'cuống'), truc=(truc, 'trúc', 'lá'), sen=(sen, 'sen, liên', 'đài'), la=(la_cay, 'lá', '(bỏ)'), canh=(canh, 'cành', 'lá'), re=(re, 'rễ, căn', 'lá mầm'), hat=(hat, 'hạt giống, liên tử', '(bỏ)'),
 san_ho=(san_ho, 'san hô', 'đế đá'), vay1=(vay1, 'một phiến vảy', 'vân'),
 xac_trung=(xac_trung, 'xác trùng, vỏ trùng', 'vân lưng'),
 co_la=(co_la, 'cỏ, linh thảo chỉ có lá, không hoa', 'đất'),
 nghien=(nghien, 'nghiên mực', 'lòng mực'),
 xac=(xac, 'thi thể, xác thú phủ vải', 'viền vải'),
 to_giay=(to_giay, 'thư, khế ước, đơn thuốc, tờ giấy', 'dấu ấn'), tranh=(tranh, 'tranh treo, chân dung', 'trục'), ban_do=(ban_do, 'bản đồ, địa đồ', 'trục'), lenh_tron=(lenh_tron, 'huy hiệu, lệnh bài tròn', 'viền'), lenh_tam_giac=(lenh_tam_giac, 'lệnh bài tam giác', 'viền, tâm'), lenh_vuong=(lenh_vuong, 'thẻ bài chữ nhật: mộc bài, thiết bài, trúc bài, thẻ khắc chữ', 'viền'), quang=(quang, 'đoàn khí, quang cầu, ánh sáng', 'lõi sáng')).items()}
for _k in ['riu', 'lenh_vuong', 'lenh_tron', 'co_la', 'xe', 'thuan_tron', 'quat_long', 'quat_ba_tieu', 'phien_det', 'thoi']: PHU.pop(_k)   # trùng khung chính hoặc hình đã duyệt, bỏ theo góp ý user 2026-12-30
