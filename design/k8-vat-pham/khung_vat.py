"""Khung dáng bảo vật (K8). Mỗi khung vẽ trong ô 160x160, tâm (80,80).
Ba lớp tuỳ biến: DÁNG (hàm khung) · MÔ TẢ (m=Mau: màu, hoa văn, số món) · CHỦ NHÂN (hiệu ứng, màu nhấn).
Quy tắc mảng tối (user 2026-12-30): chỉ dùng cho vật có khối cong hoặc mặt gấp; vật phẳng (kỳ, quạt, thước, gương, thuẫn, áo, tranh) tô một màu.
Chạy: python3 khung_vat.py -> khung.png, thu-bien-the.png
"""
import math, subprocess, shutil, pathlib
from dataclasses import dataclass

D = pathlib.Path(__file__).parent
NET = '#2A2E33'

@dataclass
class Mau:
    c: str = '#C9D1D8'   # thân chính
    t: str = '#98A4AF'   # mảng tối
    p: str = '#D9B45B'   # phụ kiện / nhấn

def P(d, f, w=3.6, s=NET):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def L(d, s=NET, w=2.4):
    return P(d, 'none', w, s)
def C(x, y, r, f, w=3.6, s=NET):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def E(x, y, rx, ry, f, w=3.6, s=NET):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}"/>'
def R(x, y, w_, h, f, r=4, w=3.6):
    return f'<rect x="{x}" y="{y}" width="{w_}" height="{h}" rx="{r}" fill="{f}" stroke="{NET}" stroke-width="{w}"/>'
def G(s, tf):
    return f'<g transform="{tf}">{s}</g>'
def quay(s, a=45):
    return G(s, f'rotate({a} 80 80)')

# ---------- BINH KHÍ ----------
def kiem(m):   # chắn kiếm là thanh thẳng, hai đầu mút bầu cong nhẹ, không hất (user 2026-12-30)
    return quay(P('M80 8 L91 28 L89 108 L71 108 L69 28 Z', m.c) + P('M80 12 L89 29 L87 106 L80 106 Z', m.t, 0)
        + L('M80 26 L80 102') + P('M61 107.5 H99 Q101.5 113 99 118.5 H61 Q58.5 113 61 107.5 Z', m.p)
        + R(74, 118, 12, 25, m.t) + C(80, 148, 7, m.p))
def dao(m):
    return quay(P('M70 108 L70 34 Q74 14 104 8 Q96 30 98 56 Q100 88 90 108 Z', m.c)
        + P('M84 106 Q94 78 91 46 Q91 26 100 12 Q92 30 98 56 Q100 88 90 106 Z', m.t, 0)
        + R(62, 108, 38, 9, m.p) + R(72, 117, 14, 28, m.t) + C(79, 150, 6, m.p), 35)
def nhan(m):   # phi đao / đoản nhận cong
    return quay(P('M74 104 Q52 62 66 40 Q80 18 112 16 Q90 34 90 56 Q90 82 94 104 Z', m.c)
        + P('M90 102 Q84 72 86 54 Q88 36 108 19 Q92 38 92 56 Q92 82 94 102 Z', m.t, 0)
        + R(68, 104, 34, 9, m.p) + R(77, 113, 14, 24, m.t) + C(84, 143, 7, 'none'), 30)
def thuong(m):  # một mũi lá nhọn, có tua
    return quay(R(76, 52, 8, 102, m.t) + P('M80 2 Q102 30 86 52 L74 52 Q58 30 80 2 Z', m.c)
        + P('M80 6 Q100 30 86 50 L80 50 Z', m.t, 0) + L('M80 12 V48')
        + P('M72 60 Q56 72 60 90 L70 80 L74 92 L80 78 L86 92 L90 80 L100 90 Q104 72 88 60 Z', m.p, 3) + R(70, 50, 20, 12, m.p))
def xoa(m):     # đinh ba: ba mũi song song
    return quay(R(76, 68, 8, 86, m.t)
        + P('M46 4 Q60 20 57 34 L57 52 L74 52 L74 28 L80 2 L86 28 L86 52 L103 52 L103 34 Q100 20 114 4 Q122 22 117 40 L117 60 Q115 70 104 70 H56 Q45 70 43 60 L43 40 Q38 22 46 4 Z', m.c)
        + R(68, 66, 24, 11, m.p) + C(80, 154, 5, m.p))
def kich(m):    # mũi thương + lưỡi trăng khuyết một bên
    return quay(R(70, 40, 8, 114, m.t) + P('M74 2 Q92 22 80 44 L68 44 Q56 22 74 2 Z', m.c)
        + R(76, 52, 22, 10, m.p, 2, 3) + P('M88 20 Q132 56 88 96 Q106 58 88 20 Z', m.c)
        + P('M70 52 L46 46 Q52 56 70 64 Z', m.c) + R(62, 42, 24, 10, m.p) + C(74, 154, 5, m.p))
def chuy(m):   # chùy, phủ
    return quay(R(75, 62, 10, 82, m.t) + P('M80 8 L104 18 L114 42 L104 66 L80 74 L56 66 L46 42 L56 18 Z', m.c)
        + P('M104 18 L114 42 L104 66 L80 74 Q104 54 104 18 Z', m.t, 0) + C(80, 42, 11, m.p) + C(80, 148, 7, m.p), 35)
def thuoc(m):  # thước = xích
    return quay(R(68, 12, 24, 134, m.c, 7) + R(64, 34, 32, 8, m.p)
        + R(64, 114, 32, 8, m.p) + ''.join(L(f'M72 {y} h10') for y in (54, 66, 78, 90, 102)))
def truong(m):  # trượng: gậy dài, đầu chạm ngậm châu
    return G(P('M74 46 L72 148 Q80 156 88 148 L86 46 Z', m.t)
        + P('M74 58 Q40 46 46 22 Q54 0 84 4 Q112 8 110 30 Q108 46 92 46 Q100 36 96 26 Q90 16 78 18 Q62 22 66 36 Q70 46 86 46 L86 60 Z', m.c)
        + C(81, 31, 11, m.p) + R(68, 58, 24, 10, m.p) + R(70, 112, 20, 8, m.p), 'rotate(20 80 80)')
def cham(m):   # châm, đinh, toản: cả bộ
    one = P('M80 10 L86 40 L82 128 L78 128 L74 40 Z', m.c, 3) + C(80, 136, 7, m.p, 3)
    return quay(G(one, 'translate(-32 12) rotate(-12 80 80)') + one + G(one, 'translate(32 12) rotate(12 80 80)'), 20)
def cung(m):   # cung mảnh dài và hai mũi tên, cùng đặt chéo
    canh = 'M50 -6 Q84 24 84 80 Q84 136 50 166'
    cg = (L('M51 -4 V164', NET, 2.2) + L(canh, NET, 11) + L(canh, m.c, 5) + R(77, 64, 13, 32, m.p, 5, 3)
        + P('M46 -12 Q56 -12 60 0 Q52 3 47 -2 Z', m.p, 2.6) + P('M46 172 Q56 172 60 160 Q52 157 47 162 Z', m.p, 2.6))
    ten = lambda x: (L(f'M{x} 12 V158', NET, 4) + P(f'M{x} -8 L{x+7} 16 L{x} 12 L{x-7} 16 Z', m.c, 2.8)
        + P(f'M{x} 142 L{x+5} 148 V163 L{x} 158 L{x-5} 163 V148 Z', m.p, 2.4))
    return G(quay(cg + ten(104) + ten(123)), 'translate(5 4) scale(.9)')
# ---------- VẬT TRÒN / KHỐI ----------
def chau(m):
    return (C(80, 72, 46, m.c) + P('M112 40 Q132 84 96 110 Q76 122 54 110 Q100 110 112 40 Z', m.t, 0)
        + E(62, 52, 11, 8, '#fff', 0) + P('M46 124 Q80 108 114 124 L104 144 H56 Z', m.p))
def vong_tay(m):   # vòng, trạc
    ring = 'M80 24 a56 56 0 1 1 -.1 0 Z M80 46 a34 34 0 1 0 .1 0 Z'
    return (f'<path d="{ring}" fill="{m.c}" fill-rule="evenodd" stroke="{NET}" stroke-width="3.6"/>'
        + ''.join(G(C(80, 35, 6, m.p, 3), f'rotate({a} 80 80)') for a in range(0, 360, 60)))
def luan(m):   # luân: vành lưỡi, tay cầm chữ S nằm gọn trong vành
    rang = ''.join(G(P('M70 18 Q86 0 108 10 Q92 12 92 22 Z', m.c, 3), f'rotate({a} 80 80)') for a in range(0, 360, 60))
    ring = 'M80 18 a62 62 0 1 1 -.1 0 Z M80 34 a46 46 0 1 0 .1 0 Z'
    S = 'M80 30 C46 44 54 76 80 80 C106 84 114 116 80 130'
    return (rang + L(S, NET, 16) + L(S, m.p, 9)
        + f'<path d="{ring}" fill="{m.c}" fill-rule="evenodd" stroke="{NET}" stroke-width="3.6"/>')
def hoan(m):   # hoàn: nhẫn bản to, hai đường lượn sóng quanh thân
    def song(t):   # sóng đều chạy theo độ cong thân nhẫn, t: 0 mép trên, 1 mép dưới
        ds = []
        for i in range(0, 121):
            g = math.pi * i / 120
            y0, y1 = 62 + 27 * math.sin(g), 100 + 36 * math.sin(g)
            ds.append(f'{80 - 59 * math.cos(g):.1f} {y0 + (y1 - y0) * t + 4 * math.sin(g * 12):.1f}')
        return L('M' + ' L'.join(ds), m.p, 4)
    than = 'M20 62 C20 28 140 28 140 62 L140 100 C140 148 20 148 20 100 Z'
    return (P(than, m.c) + P('M112 84 Q130 78 140 62 L140 100 C140 122 116 134 96 136 Q118 116 112 84 Z', m.t, 0)
        + song(.34) + song(.7) + P(than, 'none')
        + E(80, 62, 60, 27, m.c) + E(80, 63, 44, 17, m.t, 3) + P('M38 68 C50 52 110 52 122 68 C108 84 52 84 38 68 Z', '#EFE9DC', 2.4))
def kinh(m):   # gương bát quái, không tay cầm
    vach = ''.join(G(L('M70 15 H90 M70 22 H77 M83 22 H90', NET, 3), f'rotate({a} 80 80)') for a in range(0, 360, 45))
    return (bat_giac(78, 80, 1, m.p) + vach + C(80, 80, 45, m.c)
        + L('M54 72 Q60 54 78 48', '#fff', 6) + C(80, 80, 45, 'none'))
def dau_nghe(m, cx, cy, k=.43):
    """Đầu Lân user đã chốt (k7-linh-thu/dot2.py, lan(co_lua=False)), giữ nguyên đường nét; bỏ ria, lòng tai; nét đậm bù thu nhỏ."""
    w, w2 = 3.5 / k, 2.7 / k
    d2 = lambda x: x + G(x, 'scale(-1,1)')
    bom = P('M0,-226 C-30,-236 -56,-232 -68,-220 C-84,-228 -100,-224 -112,-212 C-98,-208 -92,-198 -92,-190 C-108,-186 -118,-172 -122,-158 C-108,-160 -98,-154 -94,-148 C-106,-134 -108,-118 -102,-104 C-94,-116 -84,-118 -76,-116 C-80,-100 -72,-86 -58,-78 C-58,-92 -50,-98 -40,-98 L40,-98 C50,-98 58,-92 58,-78 C72,-86 80,-100 76,-116 C84,-118 94,-116 102,-104 C108,-118 106,-134 94,-148 C98,-154 108,-160 122,-158 C118,-172 108,-186 92,-190 C92,-198 98,-208 112,-212 C100,-224 84,-228 68,-220 C56,-232 30,-236 0,-226Z', m.p, w)
    sung = d2(P('M22,-218 C24,-248 34,-274 54,-288 C62,-268 60,-240 52,-214Z', '#EEF1F3', w) + L('M27,-240 L54,-246 M35,-260 L59,-265', NET, w2))
    tai = d2(P('M68,-196 C82,-218 102,-228 120,-222 C114,-204 98,-186 78,-176Z', m.c, w))
    mat_ = P('M0,-232 C46,-232 84,-206 87,-170 C89,-122 48,-90 0,-90 C-48,-90 -89,-122 -87,-170 C-84,-206 -46,-232 0,-232Z', m.c, w)
    # mõm rộng, viền trên gồ lên hai bên thành cánh mũi, giữa võng xuống
    mom = P('M0,-131 C10,-131 14,-144 30,-144 C46,-144 48,-133 54,-128 C61,-124 63,-119 61,-113 C57,-97 34,-90 0,-90 C-34,-90 -57,-97 -61,-113 C-63,-119 -61,-124 -54,-128 C-48,-133 -46,-144 -30,-144 C-14,-144 -10,-131 0,-131Z', '#EEF1F3', w2)
    mat2 = d2(E(36, -162, 14, 16, '#fff', w2) + E(35, -161, 5.5, 10, NET, 0))
    may = d2(P('M12,-180 C26,-202 48,-206 66,-190 C48,-188 30,-184 16,-174Z', m.p, w2))
    mui = d2(L('M25,-127 C28,-134 37,-134 40,-128', NET, w2))   # lỗ mũi: một nét cong, không tô
    mieng = L('M-48,-119 C-44,-107 -20,-106 0,-114 C20,-106 44,-107 48,-119', NET, w2)
    nanh = d2(P('M20,-111 L29,-91 L38,-111Z', '#fff', 2.2/k))
    mat2, may = G(mat2, 'translate(0 -9)'), G(may, 'translate(0 -8)')   # chừa khoảng cho hai cánh mũi
    return G(bom + sung + tai + mat_ + mom + mat2 + may + mui + nanh + mieng, f'translate({cx} {cy}) scale({k}) translate(0 165)')
def an(m):     # ấn núm nghê: thân, chân, đế liền một khối; đầu Lân, thân quay thẳng
    duoi = P('M112 104 Q140 104 140 84 Q132 84 129 77 Q145 72 142 46 Q159 62 155 80 Q158 79 160 76 Q160 112 122 114 Z', m.p)
    khoi = P('M50 74 Q50 84 44 90 Q36 98 38 108 Q37 112 31 114 Q24 116 24 123 V146 Q24 152 30 152 H130 Q136 152 136 146 V123 Q136 116 129 114 Q123 112 122 108 Q124 98 116 90 Q110 84 110 74 Z', m.c)
    nua = L('M66 90 V106 M50 116 Q50 106 58 107 Q66 104 72 109 Q76 111 75 116 M38 108 Q42 106 46 109', NET, 3.4)
    mat_an = P('M24 132 H136 V146 Q136 152 130 152 H30 Q24 152 24 146 Z', m.p)
    return duoi + khoi + nua + G(nua, 'matrix(-1 0 0 1 160 0)') + mat_an + dau_nghe(m, 80, 56)
def chuyen(m):  # chuyên: viên gạch nằm ngang, chữ khắc ở mặt trên
    chu_ = R(12, 7, 84, 30, m.p, 2, 3) + L('M24 14 H42 M24 22 H42 M24 30 H42 M33 14 V30 M48 14 V30 M60 14 V30 M48 22 H60 M66 14 H84 M75 14 V30 M66 30 H84', NET, 2.4)
    return (P('M8 84 L44 40 H152 L116 84 Z', m.c) + P('M116 84 L152 40 V76 L116 120 Z', m.t) + P('M8 84 H116 V120 H8 Z', m.c)
        + G(chu_, 'matrix(1 0 -.818 1 44 40)'))
def nap_vong(m, y):  # núm khuyên tròn trên nắp, đỉnh nắp ở y
    return C(80, y-9, 10, 'none', 9) + C(80, y-9, 10, 'none', 3.6, m.p) + R(71, y-3, 18, 8, m.p, 3, 3)
def dinh(m):   # đỉnh, lô: ba chân choãi, quai cong lên, nắp trùm miệng
    return (P('M36 108 Q22 130 30 150 L48 150 Q46 132 60 122 Z', m.t) + P('M124 108 Q138 130 130 150 L112 150 Q114 132 100 122 Z', m.t)
        + P('M70 118 H90 L88 154 H72 Z', m.c)
        + P('M36 66 Q8 56 14 34 L32 34 Q28 50 40 56 Z', m.p) + P('M124 66 Q152 56 146 34 L128 34 Q132 50 120 56 Z', m.p)
        + P('M34 68 Q10 126 80 128 Q150 126 126 68 Z', m.c) + P('M108 72 H126 Q146 120 86 126 Q120 108 108 72 Z', m.t, 0)
        + P('M34 64 Q40 34 80 34 Q120 34 126 64 Z', m.c) + R(30, 60, 100, 13, m.p, 6) + nap_vong(m, 34)
        + P('M58 96 Q80 80 102 96 Q80 116 58 96 Z', m.p))
def chung(m):  # chuông, tua lông phía dưới
    return (C(80, 16, 11, 'none', 7) + P('M80 24 Q114 26 116 60 Q118 94 140 110 Q80 126 20 110 Q42 94 44 60 Q46 26 80 24 Z', m.c)
        + P('M94 27 Q116 36 116 60 Q118 94 140 110 Q120 115 100 117 Q112 70 94 27 Z', m.t, 0)
        + L('M46 54 Q80 64 114 54', NET, 3) + L('M36 92 Q80 104 124 92', NET, 3)
        + P('M76 126 Q74 142 66 154 L73 153 L76 158 L80 154 L84 158 L87 153 L94 154 Q86 142 84 126 Z', m.p, 3) + L('M78 136 L76 146 M82 136 L84 146', NET, 1.8) + R(73, 118, 14, 9, m.t, 4, 3))
def bat(m):    # bát, tráo úp chụp
    return (P('M20 66 Q26 138 80 138 Q134 138 140 66 Z', m.c) + P('M112 72 H140 Q134 134 86 138 Q120 118 112 72 Z', m.t, 0)
        + E(80, 66, 60, 17, m.p) + E(80, 67, 46, 10, m.t, 3) + P('M56 133 Q80 141 104 133 Q106 142 112 148 Q80 158 48 148 Q54 142 56 133 Z', m.p)
        + L('M36 96 Q80 112 124 96', NET, 3))
def binh(m):   # bình, hồ lô
    return (P('M70 26 Q68 38 72 44 Q48 52 52 72 Q54 82 64 86 Q32 96 36 120 Q42 148 80 148 Q118 148 124 120 Q128 96 96 86 Q106 82 108 72 Q112 52 88 44 Q92 38 90 26 Z', m.c)
        + P('M104 92 Q130 114 112 138 Q100 148 82 148 Q122 130 104 92 Z', m.t, 0) + R(68, 12, 24, 18, m.p)
        + P('M62 82 Q80 92 98 82 L96 90 Q80 98 64 90 Z', m.p, 3) + L('M96 90 Q114 100 108 120', m.p, 5))
def thap(m):   # hẹp, cao, ngọn nhọn
    s = P('M80 -2 L84 22 H76 Z', m.p, 3) + C(80, 14, 4, m.p, 2.4)
    for y, w_ in ((24, 16), (52, 22), (80, 28), (108, 34)):
        s += R(80 - w_ + 6, y + 12, 2 * w_ - 12, 18, m.c, 2) + R(75, y + 15, 10, 15, m.t, 5, 2.4)
        s += P(f'M{80-w_-9} {y+10} Q{80-w_+6} {y+11} {80-w_+9} {y} H{80+w_-9} Q{80+w_-6} {y+11} {80+w_+9} {y+10} Q80 {y+17} {80-w_-9} {y+10} Z', m.p, 3)
    return s + R(40, 138, 80, 16, m.t, 4)
def son(m):    # núi nhỏ
    return (P('M10 136 L38 76 L50 88 L76 16 L104 76 L116 62 L150 136 Q80 156 10 136 Z', m.c)
        + P('M76 16 L104 76 L116 62 L150 136 Q120 144 96 146 L86 84 Z', m.t)
        + P('M62 54 L76 16 L90 46 L80 42 L74 56 Z', m.p, 3))
# ---------- VẬT MỀM / GIẤY ----------
def phien(m):  # kỳ đuôi con thoi treo giữa cán; một đường viền trong, không hoa văn, không đế
    return (R(76, 6, 8, 150, m.t) + C(80, 8, 7, m.p) + L('M80 16 L46 38 M80 16 L114 38', NET, 3.6)
        + P('M42 36 H118 L114 92 L80 128 L46 92 Z', m.c) + L('M53 50 H107 L104 88 L80 113 L56 88 Z', m.p, 4)
        + R(36, 31, 88, 11, m.p, 5) + C(80, 16, 5, m.p, 2.4))
def phienquat(m):  # quạt
    return (P('M80 134 L8 70 Q34 22 80 20 Q126 22 152 70 Z', m.c)
        + ''.join(L(f'M80 134 L{x} {y}') for x, y in ((28, 44), (52, 26), (80, 20), (108, 26), (132, 44)))
        + P('M80 134 L50 108 Q80 82 110 108 Z', m.p) + C(80, 134, 8, m.t) + L('M80 142 q-6 8 2 14', m.p, 5))
def do(m):     # đồ, quyển trục mở ngang: hai thanh cuộn ở hai bên
    return (R(26, 34, 108, 92, m.c, 2) + L('M42 106 L64 72 L78 90 L98 58 L118 106', NET, 3) + C(60, 54, 8, m.p, 3)
        + ''.join(R(x+4, y, 10, 14, m.t, 3) for x in (12, 130) for y in (11, 135)) + R(12, 22, 18, 116, m.p, 8) + R(130, 22, 18, 116, m.p, 8))
def vong(m):   # lưới thu miệng, rủ xuống
    than = 'M72 34 Q62 58 34 92 Q10 126 20 146 Q42 114 46 150 Q62 116 80 154 Q98 116 114 150 Q118 114 140 146 Q150 126 126 92 Q98 58 88 34 Z'
    mat = ''.join(L(f'M{x} 20 L{x+90} 160 M{x+90} 20 L{x} 160', m.t, 3) for x in range(-60, 160, 22))
    return (f'<clipPath id="luoi"><path d="{than}"/></clipPath>' + P(than, m.c, 0) + f'<g clip-path="url(#luoi)">{mat}</g>' + P(than, 'none')
        + C(80, 14, 10, 'none', 6) + R(68, 24, 24, 13, m.p, 5) + ''.join(C(x, y, 6, m.p, 3) for x, y in ((20, 146), (46, 150), (80, 154), (114, 150), (140, 146))))
def dang(m):   # đèn hoa sen
    canh = lambda x, y, a, d, f: G(P(f'M{x} {y} C{x-24} {y-18} {x-18} {y-d+16} {x} {y-d} C{x+18} {y-d+16} {x+24} {y-18} {x} {y} Z', f, 3), f'rotate({a} {x} {y})')
    lua_ = P('M80 70 Q104 42 80 8 Q56 42 80 70 Z', m.p) + P('M80 64 Q92 48 80 32 Q68 48 80 64 Z', '#FFF3C4', 0)
    hoa = ''.join(canh(80, 118, a, 58, m.c) for a in (-72, 72, -36, 36, 0))
    return lua_ + hoa + P('M62 116 H98 L94 134 H66 Z', m.t) + E(80, 142, 42, 11, m.p)

# ---------- HỘ THÂN / CÔNG CỤ ----------
def thuan(m):
    return (P('M80 10 Q110 28 140 28 Q144 110 80 152 Q16 110 20 28 Q50 28 80 10 Z', m.c)
        + L('M80 26 Q104 40 126 41 Q126 102 80 134 Q34 102 34 41 Q56 40 80 26 Z', NET, 3)
        + C(80, 74, 20, m.p) + ''.join(C(x, y, 4, m.p, 2.4) for x, y in ((46, 52), (114, 52), (80, 116))))
def giap(m):   # áo bào
    return (P('M58 8 L36 18 L6 94 L34 106 L48 70 L36 154 Q80 162 124 154 L112 70 L126 106 L154 94 L124 18 L102 8 L80 30 Z', m.c)
        + L('M58 8 L80 52 L102 8 M80 52 V157', NET, 3.6) + P('M46 80 H114 L115 94 H45 Z', m.p) + P('M72 94 L68 136 L78 128 L80 94 Z', m.p, 3))
def chu(m):    # phi chu, phi xa
    return (P('M8 82 Q24 92 40 90 H126 Q140 84 154 58 Q156 112 118 128 H52 Q18 120 8 82 Z', m.c)
        + P('M20 100 H148 Q140 120 118 128 H52 Q32 122 20 100 Z', m.t, 0) + R(54, 62, 58, 28, m.p, 3)
        + P('M44 62 Q62 58 70 40 H96 Q104 58 124 62 Z', m.t) + ''.join(R(x, 70, 11, 14, m.t, 3, 2.4) for x in (62, 78, 94))
        + L('M30 138 h50 M96 144 h40', m.p, 5))
def bat_giac(r, cy, sy, f, w=3.6):
    pts = [(80 + r*math.cos(math.radians(22.5+45*i)), cy + r*sy*math.sin(math.radians(22.5+45*i))) for i in range(8)]
    return P('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + ' Z', f, w)
def tran(m):   # trận kỳ cắm trên bàn bát quái
    co = lambda x, y: R(x, y, 5, 58, m.t, 2, 2.4) + P(f'M{x+5} {y+2} L{x+32} {y+12} L{x+5} {y+26} Z', m.p, 3)
    vach = ''.join(G(L('M71 16 H89 M71 23 H77 M83 23 H89', NET, 3.4), f'rotate({a} 80 80)') for a in range(0, 360, 45))
    am_duong = (C(80, 80, 24, m.p, 3) + P('M80 56 A12 12 0 0 1 80 80 A12 12 0 0 0 80 104 A24 24 0 0 1 80 56 Z', NET, 0)
        + C(80, 68, 3.5, NET, 0) + C(80, 92, 3.5, m.p, 0))
    return (bat_giac(78, 118, .5, m.t) + bat_giac(78, 108, .5, m.c) + G(vach + am_duong, 'translate(0 68) scale(1 .5)')
        + co(14, 52) + co(77, 6) + co(130, 52))
KHUNG = [
 ('Binh khí', [('Phi kiếm', kiem), ('Đao', dao), ('Phi đao / nhận', nhan), ('Thương', thuong), ('Xoa', xoa), ('Kích', kich), ('Chùy / phủ', chuy), ('Thước / xích', thuoc), ('Trượng', truong), ('Châm / đinh (bộ)', cham), ('Cung tiễn', cung)]),
 ('Khối, tròn', [('Châu', chau), ('Hoàn (nhẫn)', hoan), ('Vòng / trạc', vong_tay), ('Luân', luan), ('Kính', kinh), ('Ấn', an), ('Chuyên (gạch)', chuyen), ('Đỉnh / lô', dinh), ('Chung (chuông)', chung), ('Bát / tráo', bat), ('Bình / hồ lô', binh), ('Tháp', thap), ('Sơn (núi nhỏ)', son)]),
 ('Mềm, giấy, đèn', [('Phiên / kỳ', phien), ('Phiến (quạt)', phienquat), ('Đồ / quyển trục', do), ('Võng / sa / khăn', vong), ('Đăng (đèn sen)', dang)]),
 ('Hộ thân, công cụ', [('Thuẫn', thuan), ('Áo bào', giap), ('Chu / xa (phi hành)', chu), ('Trận kỳ bát quái', tran)]),
]

# ---------- LỚP CHỦ NHÂN: hiệu ứng quanh vật ----------
def loi(m=None, s='#E6B93C'):
    return ''.join(P(d, s, 2.4) for d in ('M22 30 L42 38 L34 46 L54 60 L24 50 L32 42 Z', 'M138 130 L118 122 L126 114 L106 100 L136 110 L128 118 Z', 'M128 22 L118 40 L128 40 L116 62 L144 34 L132 34 L142 22 Z'))
def lua(m=None, s='#E8672F'):
    return P('M80 2 Q96 26 112 26 Q108 40 128 34 Q122 62 146 68 Q134 82 148 108 Q132 150 80 154 Q28 150 12 108 Q26 82 14 68 Q38 62 32 34 Q52 40 48 26 Q64 26 80 2 Z', s, 0).replace('<path', '<path opacity=".45"')
def khi(m=None, s='#4B3A63'):
    return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{s}" opacity=".38"/>' for x, y, r in ((30,118,24),(56,138,20),(106,136,24),(132,112,20),(24,62,15),(136,54,17)))
def han(m=None, s='#9FD6EA'):
    return ''.join(P(f'M{x} {y-12} L{x+6} {y} L{x} {y+12} L{x-6} {y} Z', s, 2.4) for x, y in ((24,36),(136,42),(28,122),(134,120),(116,16)))

def o(x, y, ten, body):
    return (f'<g transform="translate({x} {y})"><rect width="184" height="200" rx="14" fill="#FBF8F1" stroke="#DDD5C4"/>'
            f'<g transform="translate(12 8)">{body}</g><text x="92" y="190" text-anchor="middle" font-size="14" fill="{NET}">{ten}</text></g>')

def xuat(ten, body, W, H):
    svg = D / f'{ten}.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif"><rect width="{W}" height="{H}" fill="#EFE9DC"/>{body}</svg>', encoding='utf-8')
    chrome = next(p for p in map(shutil.which, ('google-chrome', 'chromium', 'chromium-browser')) if p)
    subprocess.run([chrome, '--headless', '--disable-gpu', '--hide-scrollbars', f'--window-size={W},{H}', f'--screenshot={D / (ten + ".png")}', f'file://{svg.resolve()}'], capture_output=True, timeout=90, check=True)

def bang_khung(N=7):
    from khung_moi import KHUNG_MOI   # khung 34-56, nạp tại đây để tránh import vòng
    s, y, i = '', 10, 0
    for nhom, ds in KHUNG + KHUNG_MOI:
        s += f'<text x="14" y="{y+18}" font-size="19" font-weight="bold" fill="{NET}">{nhom}</text>'
        y += 28
        for k, (ten, f) in enumerate(ds):
            i += 1 + (i == 46)   # 47 đã bỏ
            s += o(10 + (k % N) * 192, y + (k // N) * 208, f'{i:02d} {ten}', f(Mau()))
        y += ((len(ds) - 1) // N + 1) * 208 + 8
    xuat('khung', s, 10 + N * 192, y)

def bang_bien_the():
    """Cùng một khung, đổi theo mô tả và chủ nhân. Màu/hiệu ứng ở đây là VÍ DỤ, chưa tra chương."""
    xanh, ma, bang, hoa = Mau('#8FCB7E','#5C9E55','#E3B84A'), Mau('#57525F','#35313C','#9C3B4E'), Mau('#D5EEF6','#9CC9DC','#8FA7C7'), Mau('#EE8A55','#C4522F','#F2CB55')
    ds = [('Kiếm: khung trơn', kiem(Mau())), ('Kiếm: xanh trúc + lôi', loi()+kiem(xanh)), ('Kiếm: ma đạo', khi()+kiem(ma)), ('Kiếm: hàn băng', han()+kiem(bang)),
          ('Phiên: khung trơn', phien(Mau())), ('Phiên: quỷ tu', khi()+phien(ma)), ('Đỉnh: xanh cổ', dinh(Mau('#7FA89A','#57806F','#C9A557'))), ('Đỉnh: hỏa', lua()+dinh(hoa))]
    xuat('thu-bien-the', ''.join(o(10 + (k % 4) * 192, 10 + (k // 4) * 208, t, b) for k, (t, b) in enumerate(ds)), 778, 426)

if __name__ == '__main__':
    bang_khung(); bang_bien_the()
