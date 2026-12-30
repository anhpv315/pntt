"""Vẽ thử bảo vật của Hàn Lập TRÊN khung K8 đã duyệt (chờ user duyệt). Chạy: python3 mau_han_lap.py -> mau-han-lap.png
Quy tắc: gọi thẳng hàm khung trong khung_vat.py, chỉ đổi màu và thêm hoa văn theo chương gốc (seq); không dựng dáng mới.
Ngoại lệ: Phong Lôi Sí (đôi cánh) chưa có khung."""
import math
import pathlib
import random
import re
import sys
import khung_vat as K
from khung_vat import P, L, C, R, G, Mau, quay, o, xuat, NET

def soi(d, s, w=3, vien=2.6):
    """nét màu có viền đen"""
    return L(d, NET, w + vien) + L(d, s, w)
for _t in ('k6-nhan-vat', 'k7-linh-thu'):
    sys.path.append(str(pathlib.Path(__file__).parent.parent / _t))
import canh_phong_loi as CPL   # đôi cánh user chốt ở hình Hàn Lập Lạc Vân Tông
import hoa_van_co as HV        # hoa văn cổ user chốt ở bộ linh thú

_dem = [0]
def hao(s, *lop):
    """Aura ôm theo dáng vật s: mỗi lớp (màu, độ nở, độ nhoè, độ đậm), lớp đầu nằm ngoài cùng. Trả về aura + vật."""
    ra = ''
    for mau, no, nhoe, dam in lop:
        _dem[0] += 1
        i = f'hao{_dem[0]}'
        ra += (f'<filter id="{i}" filterUnits="userSpaceOnUse" x="-40" y="-40" width="240" height="240" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="{no}"/>'
               f'<feGaussianBlur stdDeviation="{nhoe}" result="b"/><feFlood flood-color="{mau}" flood-opacity="{dam}"/><feComposite in2="b" operator="in"/></filter><g filter="url(#{i})">{s}</g>')
    return ra + s
def set_(x, y, k=1, a=0, s='#F4C93B'):
    return G(P('M4 -20 L-10 3 L-1 3 L-6 20 L11 -5 L2 -5 Z', s, 2.6), f'translate({x} {y}) rotate({a}) scale({k})')

def cuon(noi_, sang, vien):
    """Cặp hoa văn cuộn đối xứng qua trục x=80: cuon(...)(x, y, góc, cỡ)."""
    moc = HV.moc(0, 0, 0, 1, 34, 8, 11, 8.4, f=noi_, sang=sang, vien=vien)
    def ve(x, y, a, k, lat=False):
        m1 = G(moc, f'translate({x} {y}) rotate({a}) scale({-k if lat else k} {k})')
        return m1 + G(m1, 'matrix(-1 0 0 1 160 0)')
    return ve
PHU = ('M-4 -3 Q0 -6 4 -3 M0 -4 V5 M-4 1 Q-3 4 0 2 Q3 4 4 1', 'M-4 4 Q-5 -4 0 -5 Q5 -4 3 1 Q0 4 -1 0', 'M0 -5 Q5 -2 0 0 Q-5 2 0 5 M-4 -3 L-5 -5 M4 3 L5 5', 'M-4 -4 Q0 0 4 -4 M-4 1 Q0 5 4 1 M0 -1 V0', 'M0 -5 L3 0 L0 5 L-3 0 Z')   # nét phù cong, tránh giống chữ cái
def chuong_thien_binh():
    """Khung 22, nửa trên thuôn dài, thân hẹp ngang; hoa văn cổ cuộn nổi phủ thân (user 2026-12-30: không dùng lá)."""
    c, t, noi_, sang, vien = '#3DB28A', '#23876A', '#7FDDB4', '#D2F7E3', '#0F4F3E'
    than = 'M71 20 C71 52 65 68 55 80 C44 92 37 102 37 120 Q37 152 80 152 Q123 152 123 120 C123 102 116 92 105 80 C95 68 89 52 89 20 Z'
    ve = cuon(noi_, sang, vien)
    van = (ve(67, 134, -78, .72) + ve(54, 112, 14, .6, True) + ve(71, 108, 0, .6) + ve(74, 58, 0, .44)
           + P('M80 142 L84 147 L80 151 L76 147 Z', noi_, 1.6, vien))
    binh = (P(than, c) + P('M105 80 C116 92 123 102 123 120 Q123 152 82 152 Q113 142 112 114 Q111 96 105 80 Z', t, 0) + P(than, 'none') + van
            + P('M62 71 Q80 80 98 71 L102 78 Q80 89 58 78 Z', noi_, 2.6) + P('M68 22 L70 8 Q80 2 90 8 L92 22 Q80 27 68 22 Z', t))
    return hao(binh, ('#7FE3BC', 5, 6, .6))

def thanh_truc_phong_van_kiem():
    """Khung 01 giữ nguyên dáng; sống giữa là cây trúc mảnh từng đốt phát sáng, aura xanh (user 2026-12-30, theo hình phim)."""
    m = Mau('#2FA58E', '#1D7C70', '#D9B45B')
    kiem = K.kiem(m)
    song = quay(L('M80 26 L80 102')); assert 'M80 26 L80 102' in kiem
    kiem = kiem.replace(L('M80 26 L80 102'), '')
    dot = (104, 86, 68, 51, 36, 24)
    truc = ''
    for i, (y0, y1) in enumerate(zip(dot, dot[1:])):
        w = 4.6 - i * .55
        truc += P(f'M{80-w:.1f} {y0} Q{80-w*.5:.1f} {(y0+y1)/2} {80-w*.9:.1f} {y1} H{80+w*.9:.1f} Q{80+w*.5:.1f} {(y0+y1)/2} {80+w:.1f} {y0} Z', '#C9FFF0', 1.8, '#0E4A45')
        truc += L(f'M{80-w-1.2:.1f} {y1} H{80+w+1.2:.1f}', '#0E4A45', 2.2)
    truc += P('M78 24 L80 15 L82 24 Z', '#C9FFF0', 1.6, '#0E4A45')
    mot = kiem + quay(truc)
    def dat(doc, ngang, k):   # doc: tiến theo mũi kiếm, ngang: lệch vuông góc; nét viền đậm bù khi thu nhỏ
        x, y = 80 + .707 * (doc + ngang), 80 + .707 * (ngang - doc)
        net = re.sub(r'stroke-width="([\d.]+)"', lambda m_: f'stroke-width="{float(m_[1]) * k ** -.55:.2f}"', mot)
        return G(net, f'translate({x:.1f} {y:.1f}) scale({k}) translate(-80 -80)')
    bo = ''.join(dat(*v) for v in ((-30, -57, .42), (-30, 57, .42), (-14, -33, .56), (-14, 33, .56), (12, 0, .8)))   # bộ kiếm bay hình mũi tên
    return G(hao(bo, ('#3FE0C8', 7, 5, .5), ('#A6FFEC', 2.5, 2, .95)), 'translate(10 0) scale(.92)')

def hu_thien_dinh():
    """Khung 19, đồng xỉn (user 2026-12-30). ch.478: hình cầu, nắp tròn, khắc cây, cá, thú, khí tức man hoang; ch.482: hai tai ba chân. Truyện tả thanh quang; user chọn aura cùng tông đồng.
    Hoa văn kiểu đỉnh cổ: mặt thú đối xứng ở bụng, dải hồi văn ở miệng, móc cuộn trên nắp."""
    m = Mau('#94804F', '#6D5C38', '#AE9358')
    noi_, sang, v = '#C6B07A', '#E3D3A4', '#3B2E17'
    mat = P('M58 96 Q80 80 102 96 Q80 116 58 96 Z', m.p)
    khung = K.dinh(m); assert mat in khung
    ve = cuon(noi_, sang, v)
    doi = lambda x: x + G(x, 'matrix(-1 0 0 1 160 0)')
    thu = (ve(56, 88, 78, .62, True) + ve(47, 107, 20, .5, True)                      # sừng cuộn trên mắt, thân cuộn hai bên
           + doi(C(66, 98, 7, sang, 2.4, v) + C(67, 98, 3, v, 0))                      # mắt tròn lồi
           + P('M80 79 L85 85 L82 92 L83 103 Q93 101 94 108 Q93 114 86 112 Q80 116 74 112 Q67 114 66 108 Q67 101 77 103 L78 92 L75 85 Z', noi_, 2.2, v)   # sống mũi, mũi rộng
           + C(73, 108, 1.5, v, 0) + C(87, 108, 1.5, v, 0)
           + doi(P('M66 113 L69 122 L74 115 Z', '#EFE6C8', 1.8, v)))                   # nanh
    hoi = ''.join(L(f'M{x} 70 V63.5 H{x+9} V68 H{x+4.5}', v, 1.8) for x in range(37, 118, 13))
    nap = ve(62, 49, 60, .42)
    return hao(khung.replace(mat, '') + nap + hoi + thu, ('#D9A94E', 6, 6, .6), ('#F3DDA0', 2.5, 2.5, .9))

def phong_loi_si():
    """Theo đôi cánh Hàn Lập Lạc Vân Tông (k6-nhan-vat/canh_phong_loi.py: màu, sét, quầng). User 2026-12-30: nhỏ lại, tách hai cánh,
    gốc cánh thu nhọn (không còn thân che), lông đuôi vuốt nhọn hất lên."""
    w = 'stroke="#2A2E33" stroke-width="7" stroke-linejoin="round"'
    tren = f'<path d="M8,-136 C22,-160 40,-177 62,-186 C96,-202 126,-216 146,-256 C156,-232 150,-208 136,-194 C146,-194 154,-198 160,-204 C162,-178 150,-160 130,-152 C140,-149 148,-151 158,-160 C154,-130 134,-114 112,-112 C84,-100 40,-104 8,-136Z" fill="#FB921A" {w}/>'
    duoi = f'<path d="M8,-136 C30,-106 80,-98 112,-108 C134,-113 155,-124 168,-148 C169,-116 146,-93 118,-88 C133,-87 146,-94 155,-108 C151,-78 124,-64 94,-67 C107,-64 118,-69 127,-80 C112,-42 34,-44 8,-136Z" fill="#35C6FF" {w}/>'   # ba lông đuôi ngắn, vuốt nhọn hất lên
    trong = (f'<path d="M8,-136 C28,-160 58,-174 88,-184 C102,-190 111,-200 116,-214 C120,-192 112,-176 100,-168 C108,-167 114,-169 121,-177 C116,-150 102,-139 88,-135 C96,-131 102,-132 110,-139 C104,-112 92,-103 80,-101 C88,-97 95,-98 102,-104 C90,-70 34,-72 8,-136Z" fill="#B85A1E" {w}/>'   # lớp nâu phủ xuống đè lên lông xanh
             '<path d="M124,-206 C132,-214 138,-224 142,-234 M118,-164 C130,-170 142,-178 150,-187 M112,-126 C124,-128 137,-135 146,-145" fill="none" stroke="#8A4A0C" stroke-width="5"/>')
    qu = CPL.q(tren, '#FF7A10') + CPL.q(tren, '#FFA51F') + CPL.q(duoi, '#86E4FF')
    r, tia = random.Random(11), []                   # sét: các tia chính cùng phóng từ mũi nhọn gốc cánh (8,-136)
    for x1, y1, day in ((140, -214, 1), (146, -160, .85), (122, -92, 1)):
        pts = CPL.set_(8, -136, x1, y1, r, 8, 6)
        tia.append((CPL.D(pts), day))
        g = math.atan2(y1 + 136, x1 - 8)
        for i, dau in ((4, 1), (6, -1)):             # nhánh nhỏ
            px, py = pts[i]
            tia.append((CPL.D(CPL.set_(px, py, px + 24 * math.cos(g + dau * .6), py + 24 * math.sin(g + dau * .6), r, 4, 3)), .55))
    ve = lambda mau, day: ''.join(f'<path d="{d_}" fill="none" stroke="{mau}" stroke-width="{day * k_:.1f}" stroke-linecap="round" stroke-linejoin="miter"/>' for d_, k_ in tia)
    set3 = ve('#1F8FE0', 5.4) + ve('#EAFBFF', 2.4) + '<circle cx="8" cy="-136" r="5" fill="#EAFBFF" stroke="#1F8FE0" stroke-width="2"/>'
    lop = (G(qu, 'translate(8 0)'), G(duoi + tren + trong, 'translate(8 0)'), G(set3, 'translate(8 0)'))   # quầng dưới, cánh giữa, sét trên
    return G(CPL.loc + ''.join(x + CPL.trai(x) for x in lop), 'translate(80 82) scale(.4) translate(0 150)')

def huyen_thien_tram_linh_kiem():
    """Khung 01, dạng KIẾM. ch.1568, 1656: thân xanh, bóng như gương, giữa thân một hàng phù văn thúy sắc; ch.2170, 2357: kiếm gỗ xanh sẫm, ngân văn.
    Dạng gốc (ch.1341-1469) là mộc côn vàng nhạt hoa văn xanh: giữ màu gỗ vàng ở chuôi."""
    kiem = K.kiem(Mau('#5DB455', '#357F3C', '#D9BC72')).replace(L('M80 26 L80 102'), '')
    van = ''.join(G(L(d, '#1D4F28', 4.4) + L(d, '#F1F6F2', 2.1), f'translate(80 {y}) scale({k})') for d, y, k in zip(PHU, (95, 78, 61, 45, 31), (1, 1, .95, .9, .75)))
    bong = L('M75 100 L74 34', '#CFF2C4', 2.2)
    return hao(kiem + quay(bong + van), ('#8FE07A', 9, 7, .55), ('#F0E7A8', 3, 3, .9))

def tam_diem_phien():
    """Khung 26. ch.956: vũ phiến cổ xưa, ba màu vàng, bạc, hồng luân chuyển, vô số phù chú ký tự; aura ba màu (user 2026-12-30).
    Ba màu xếp thành ba tầng từ gốc ra chóp; ký tự phù ngẫu nhiên trên từng lông."""
    V, B, H = '#F1C24B', '#E4E4E4', '#EE8295'
    goc = (-51, -34, -17, 0, 17, 34, 51)
    d = lambda a, r: (80 + r * math.sin(math.radians(a)), 134 - r * math.cos(math.radians(a)))
    pt = lambda a, r: '{:.1f} {:.1f}'.format(*d(a, r))
    long_ = ''
    for a in goc:                                    # bảy lông vũ, chóp tròn
        vien = f'M80 134 L{pt(a-8.5, 88)} Q{pt(a-8.5, 108)} {pt(a, 116)} Q{pt(a+8.5, 108)} {pt(a+8.5, 88)} Z'
        _dem[0] += 1
        long_ += (f'<clipPath id="lv{_dem[0]}"><path d="{vien}"/></clipPath><g clip-path="url(#lv{_dem[0]})">' + C(80, 134, 120, H, 0) + C(80, 134, 91, B, 0) + C(80, 134, 60, V, 0) + '</g>' + P(vien, 'none', 3))
    r = random.Random(5)                             # ký tự phù ngẫu nhiên, cùng bộ PHU với Trảm Linh Kiếm; không lặp liền nhau
    chu, truoc = '', None
    for ban, co in ((77, 1.02), (101, .84)):
        for a in goc:
            truoc = r.choice([p for p in PHU[:4] if p != truoc])
            chu += G(L(truoc, '#8C2F3A', 2), 'translate({:.1f} {:.1f}) rotate({}) scale({})'.format(*d(a, ban), a, co))
    can = P(f'M80 134 L{pt(-59.5, 42)} A42 42 0 0 1 {pt(59.5, 42)} Z', '#C98A2B') + L('M80 140 q-6 8 2 14', '#D8475F', 5) + C(80, 134, 8, '#A8553C')   # xoè bằng góc quạt
    return G(hao(long_ + chu + can, ('#FF6F8B', 12, 4.5, .6), ('#CBCBCB', 8, 2.5, 1), ('#FFD24A', 4, 2, 1)), 'translate(15 14) scale(.81)')

def bat_linh_xich():
    """Khung 08. ch.1029: mộc thước xanh biếc trong đoàn sáng lục nhạt; ch.998: sen bạc hiện quanh thước.
    Sen là vầng sáng nhạt lớn phía sau, không viền đen (user 2026-12-30)."""
    canh = lambda a, k, f, op: G(f'<path d="M0 0 C-30 -18 -26 -56 0 -82 C26 -56 30 -18 0 0 Z" fill="{f}" stroke="#FFFFFF" stroke-width="2.4" opacity="{op}"/>', f'translate(80 128) rotate({a}) scale({k})')
    sen = ''.join(canh(a, k, '#BFD9EC', .75) for a, k in ((-88, .86), (88, .86), (-62, 1), (62, 1))) + ''.join(canh(a, k, '#CFE6F2', .85) for a, k in ((-34, 1.12), (34, 1.12), (0, 1.22)))
    thuoc = K.thuoc(Mau('#2E9C74', '#1E7355', '#E9D9A0'))
    return hao(sen, ('#BFE3EE', 3, 6, .7)) + G(hao(thuoc, ('#8FF0C4', 3, 4, .85)), 'translate(6 6) scale(.92)')

def nguyen_tu_than_son():
    """Khung 24. ch.1164: trên nhọn dưới thô, đen sẫm; ch.1633, 1641: phù văn bạc, quầng sáng xám."""
    phu = ''.join(G(L(d, '#DDE4EC', 2.4), f'translate({x} {y}) scale({k})') for d, x, y, k in ((PHU[0], 70, 72, 1.5), (PHU[1], 58, 98, 1.5), (PHU[2], 34, 120, 1.4), (PHU[3], 76, 120, 1.5), (PHU[1], 110, 98, 1.4), (PHU[0], 128, 124, 1.4)))
    return hao(K.son(Mau('#565C66', '#3A3F48', '#AEB6C0')) + phu, ('#8E949E', 6, 6, .6))

DS = [('22 Bình / hồ lô', K.binh, 'Chưởng Thiên Bình', chuong_thien_binh), ('01 Phi kiếm', K.kiem, 'Thanh Trúc Phong Vân Kiếm', thanh_truc_phong_van_kiem),
      ('19 Đỉnh / lô', K.dinh, 'Hư Thiên Đỉnh', hu_thien_dinh), ('01 Phi kiếm', K.kiem, 'Huyền Thiên Trảm Linh Kiếm', huyen_thien_tram_linh_kiem),
      ('26 Phiến (quạt)', K.phienquat, 'Tam Diễm Phiến', tam_diem_phien), ('08 Thước / xích', K.thuoc, 'Bát Linh Xích', bat_linh_xich),
      ('24 Sơn (núi nhỏ)', K.son, 'Nguyên Từ Thần Sơn', nguyen_tu_than_son), ('(cánh Lạc Vân Tông)', None, 'Phong Lôi Sí', phong_loi_si)]
if __name__ == '__main__':   # mỗi cặp: khung gốc bên trái, món vẽ bên phải
    k, s = 1.8, ''
    for i, (tk, fk, t, f) in enumerate(DS):
        x, y = 10 + (i % 2) * 400, 10 + (i // 2) * 208
        s += o(x, y, tk, fk(Mau()) if fk else '') + o(x + 192, y, t, f()).replace('font-size="14"', 'font-size="12.5"')
    xuat('mau-han-lap', G(s, f'scale({k})'), round(796*k), round(842*k))
