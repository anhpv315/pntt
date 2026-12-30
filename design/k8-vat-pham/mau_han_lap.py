"""Vẽ thử bảo vật của Hàn Lập TRÊN khung K8 đã duyệt (chờ user duyệt). Chạy: python3 mau_han_lap.py -> mau-han-lap.png
Quy tắc: gọi thẳng hàm khung trong khung_vat.py, chỉ đổi màu và thêm hoa văn theo chương gốc (seq); không dựng dáng mới.
Hạn chế đánh sáng trên thân vật (vệt bóng chỉ khi truyện tả), màu phẳng là chính; aura quanh vật vẫn giữ rõ; kiểm mô tả chương gốc trước, thiếu mới suy luận (user 2026-12-30).
Không tự thêm hoa văn khi truyện không tả và user chưa yêu cầu (user 2026-12-30).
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
from van_may import cuon as xoay   # nét cuộn vào tâm
from hoa_la_song import giot       # giọt cuộn: đầu tròn xoáy, đuôi thuôn

def trong_(d, s):
    """Cắt hoa văn s theo đường bao d."""
    _dem[0] += 1
    return f'<clipPath id="tr{_dem[0]}"><path d="{d}"/></clipPath><g clip-path="url(#tr{_dem[0]})">{s}</g>'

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
def chuong_thien_binh(nap=True):
    """Khung 22, nửa trên thuôn dài, thân hẹp ngang. Hoa văn học quy luật từ ảnh mẫu user gửi 2026-12-30: một thân dây giữa bình,
    các cặp lá cuộn xoáy mọc đối, to dần xuống bụng (khớp ch.11: hoa văn hình phiến lá). Tự dựng, không chép mẫu."""
    c, t, noi_ = '#5DB455', '#357F3C', '#CDF2B4'   # cùng tông Huyền Thiên Trảm Linh Kiếm (user 2026-12-30)
    than = 'M71 20 C71 52 65 68 55 80 C44 92 37 102 37 120 Q37 152 80 152 Q123 152 123 120 C123 102 116 92 105 80 C95 68 89 52 89 20 Z'
    doi = lambda x: x + G(x, 'matrix(-1 0 0 1 160 0)')
    la_xoay = P('M81 112 C86 108 88 104 88 97 C88 88 97 87 108 87 C115 99 108 111 95 110 C90 110 86 112 81 116 Z', noi_, 0) + P(xoay(100.5, 98.5, 7.8, 150, 1, 1.5), 'none', 2.6, c)   # cặp lá lớn, mắt xoáy
    van = (P('M80 36 Q82 44 82.4 60 L84 152 H76 L77.6 60 Q78 44 80 36 Z', noi_, 0)                                    # thân dây
           + doi(P('M80 56 C80 49 82 45 86 43 C87.5 50 86 55 80 60 Z', noi_, 0)                                         # chồi non ở cổ
                 + P('M80 82 C81 74 85 69 92 68 C93 77 89 82 80 87 Z', noi_, 0) + P('M83 82 Q87 79 88.5 74', 'none', 2.2, c)
                 + la_xoay
                 + giot(((95, 124), (90, 134), (86, 138), (81, 142)), 6.5, noi_, c, 2.2, -1)                          # tua cuộn dưới lá
                 + giot(((111, 130), (106, 143), (96, 147), (84, 152)), 7.5, noi_, c, 2.2, -1)))
    binh = (P(than, c) + P('M105 80 C116 92 123 102 123 120 Q123 152 82 152 Q113 142 112 114 Q111 96 105 80 Z', t, 0) + trong_(than, van) + P(than, 'none')
            + P('M67 19 H93 Q92 26 87 29 Q80 32 73 29 Q68 26 67 19 Z', c, 3.2)                                       # miệng bình loe, liền cổ
            + P('M65 18 Q62 11 68 8 Q80 1 92 8 Q98 11 95 18 Q80 23 65 18 Z', t)*nap)   # nắp tròn dẹt, rộng hơn miệng, cùng chất với thân (ch.11)
    return G(hao(binh, ('#7FE060', 11, 8, .75), ('#D9FFB5', 4, 3, 1)), 'translate(9.6 13) scale(.88)')   # thu nhỏ để aura không tràn ô

def thanh_truc_phong_van_kiem():
    """Khung 01 giữ nguyên dáng; sống giữa là cây trúc mảnh từng đốt phát sáng, aura xanh (user 2026-12-30, theo hình phim)."""
    m = Mau('#37A274', '#237858', '#D9B45B')
    kiem = K.kiem(m)
    song = quay(L('M80 26 L80 102')); assert 'M80 26 L80 102' in kiem
    kiem = kiem.replace(L('M80 26 L80 102'), '')
    dot = (104, 86, 68, 51, 36, 24)
    truc = ''
    for i, (y0, y1) in enumerate(zip(dot, dot[1:])):
        w = 4.6 - i * .55
        truc += P(f'M{80-w:.1f} {y0} Q{80-w*.5:.1f} {(y0+y1)/2} {80-w*.9:.1f} {y1} H{80+w*.9:.1f} Q{80+w*.5:.1f} {(y0+y1)/2} {80+w:.1f} {y0} Z', '#D3FDDC', 1.8, '#134838')
        truc += L(f'M{80-w-1.2:.1f} {y1} H{80+w+1.2:.1f}', '#134838', 2.2)
    truc += P('M78 24 L80 15 L82 24 Z', '#D3FDDC', 1.6, '#134838')
    mot = kiem + quay(truc)
    def dat_kiem(doc, ngang, k):   # doc: tiến theo mũi kiếm, ngang: lệch vuông góc; nét viền đậm bù khi thu nhỏ
        x, y = 80 + .707 * (doc + ngang), 80 + .707 * (ngang - doc)
        net = re.sub(r'stroke-width="([\d.]+)"', lambda m_: f'stroke-width="{float(m_[1]) * k ** -.55:.2f}"', mot)
        return G(net, f'translate({x:.1f} {y:.1f}) scale({k}) translate(-80 -80)')
    bo = ''.join(dat_kiem(*v) for v in ((-30, -57, .42), (-30, 57, .42), (-14, -33, .56), (-14, 33, .56), (12, 0, .8)))   # bộ kiếm bay hình mũi tên
    return G(hao(bo, ('#4ADA9C', 7, 5, .55), ('#B5FFD8', 2.5, 2, .95)), 'translate(10 0) scale(.92)')

def hu_thien_dinh():
    """Khung 19, đồng xỉn (user 2026-12-30). ch.478: hình cầu, nắp tròn, khí tức man hoang; ch.482: hai tai ba chân. Truyện tả thanh quang; user chọn aura cùng tông đồng.
    Hoa văn học quy luật từ ảnh mẫu user gửi 2026-12-30, tối giản và cân đối: sống giữa, một cặp móc vuông ở bụng, đai hoa bốn cánh xen núm tròn, cặp móc nhỏ trên nắp."""
    m = Mau('#94804F', '#6D5C38', '#AE9358')
    noi_, v = '#D3BE88', '#3B2E17'
    mat = P('M58 96 Q80 80 102 96 Q80 116 58 96 Z', m.p)
    khung = K.dinh(m); assert mat in khung
    doi = lambda x: x + G(x, 'matrix(-1 0 0 1 160 0)')
    moc = lambda d, w: L(d, v, w + 3) + L(d, noi_, w)
    bung = doi(moc('M92 86 H115 V111 H95 V98 H105', 4.8)) + P('M80 79 L86 89 L80 121 L74 89 Z', noi_, 2.2, v)
    canh = 'M0 -5 Q1 -1 5 0 Q1 1 0 5 Q-1 1 -5 0 Q-1 -1 0 -5 Z'
    dai = ''.join(G(P(canh, v, 0), f'translate({x} 66.5)') for x in (44, 80, 116)) + ''.join(C(x, 66.5, 2.6, v, 0) for x in (62, 98))
    nap = doi(moc('M89 53 H106 V46 H97', 3.2))
    return hao(khung.replace(mat, '') + nap + dai + bung, ('#D9A94E', 6, 6, .6), ('#F3DDA0', 2.5, 2.5, .9))

SI_CAM = ('#FB921A', '#35C6FF', '#B85A1E', '#8A4A0C', '#FF7A10', '#FFA51F', '#86E4FF')   # theo cánh Hàn Lập Lạc Vân Tông
def phong_loi_si(mau_si=SI_CAM):
    """Theo đôi cánh Hàn Lập Lạc Vân Tông (k6-nhan-vat/canh_phong_loi.py: màu, sét, quầng). User 2026-12-30: nhỏ lại, tách hai cánh,
    gốc cánh thu nhọn (không còn thân che), lông đuôi vuốt nhọn hất lên."""
    tren_, duoi_, trong__, gan_, q1, q2, q3 = mau_si
    w = 'stroke="#2A2E33" stroke-width="7" stroke-linejoin="round"'
    tren = f'<path d="M8,-136 C22,-160 40,-177 62,-186 C96,-202 126,-216 146,-256 C156,-232 150,-208 136,-194 C146,-194 154,-198 160,-204 C162,-178 150,-160 130,-152 C140,-149 148,-151 158,-160 C154,-130 134,-114 112,-112 C84,-100 40,-104 8,-136Z" fill="{tren_}" {w}/>'
    duoi = f'<path d="M8,-136 C30,-106 80,-98 112,-108 C134,-113 155,-124 168,-148 C169,-116 146,-93 118,-88 C133,-87 146,-94 155,-108 C151,-78 124,-64 94,-67 C107,-64 118,-69 127,-80 C112,-42 34,-44 8,-136Z" fill="{duoi_}" {w}/>'   # ba lông đuôi ngắn, vuốt nhọn hất lên
    trong = (f'<path d="M8,-136 C28,-160 58,-174 88,-184 C102,-190 111,-200 116,-214 C120,-192 112,-176 100,-168 C108,-167 114,-169 121,-177 C116,-150 102,-139 88,-135 C96,-131 102,-132 110,-139 C104,-112 92,-103 80,-101 C88,-97 95,-98 102,-104 C90,-70 34,-72 8,-136Z" fill="{trong__}" {w}/>'   # lớp nâu phủ xuống đè lên lông xanh
             f'<path d="M124,-206 C132,-214 138,-224 142,-234 M118,-164 C130,-170 142,-178 150,-187 M112,-126 C124,-128 137,-135 146,-145" fill="none" stroke="{gan_}" stroke-width="5"/>')
    qu = CPL.q(tren, q1) + CPL.q(tren, q2) + CPL.q(duoi, q3)
    r, r2, tia = random.Random(11), random.Random(4), []                   # sét: các tia chính cùng phóng từ mũi nhọn gốc cánh (8,-136)
    for x1, y1, day in ((140, -214, 1), (146, -160, .85), (122, -92, 1)):
        pts = CPL.set_(8, -136, x1, y1, r, 8, 6)
        tia.append((CPL.D(pts), day))
        g = math.atan2(y1 + 136, x1 - 8)
        for i, dau in ((4, 1), (6, -1)):             # nhánh nhỏ
            px, py = pts[i]
            tia.append((CPL.D(CPL.set_(px, py, px + 24 * math.cos(g + dau * .6), py + 24 * math.sin(g + dau * .6), r, 4, 3)), .55))
        for i, dau, dai in ((2, -1, 20), (3, 1, 30), (5, -1, 28), (7, 1, 18)):   # nhánh thêm, vài nhánh chẻ đôi tiếp (user 2026-12-30)
            px, py = pts[i]
            nh = CPL.set_(px, py, px + dai * math.cos(g + dau * .75), py + dai * math.sin(g + dau * .75), r2, 4, 3)
            tia.append((CPL.D(nh), .5))
            if dai >= 28:
                qx, qy = nh[2]
                tia.append((CPL.D(CPL.set_(qx, qy, qx + 14 * math.cos(g + dau * 1.5), qy + 14 * math.sin(g + dau * 1.5), r2, 3, 2)), .38))
    ve = lambda mau, day: ''.join(f'<path d="{d_}" fill="none" stroke="{mau}" stroke-width="{day * k_:.1f}" stroke-linecap="round" stroke-linejoin="miter"/>' for d_, k_ in tia)
    # sét phát quang trắng bạc: quầng nhoè quanh tia, lõi trắng (user 2026-12-30: giữ màu cánh gốc, chỉ sáng ở sét)
    _dem[0] += 1
    loc_set = lambda ten, nhoe: f'<filter id="{ten}{_dem[0]}" filterUnits="userSpaceOnUse" x="-80" y="-340" width="340" height="360"><feGaussianBlur stdDeviation="{nhoe}"/></filter>'
    quang_set = (loc_set('setr', 9) + loc_set('setg', 3.4)      # quầng rộng (hoà sáng color-dodge: rực màu lông, không bạc viền đen) + quầng sát tia
                 + f'<g filter="url(#setr{_dem[0]})" style="mix-blend-mode:color-dodge">' + ve('#43566F', 34) + '</g>'
                 + f'<g filter="url(#setg{_dem[0]})" opacity=".9">' + ve('#EAF3FD', 11.5) + '</g>')
    set3 = quang_set + ve('#5FAEE8', 5.2) + ve('#FFFFFF', 3)      # không vẽ chấm tròn ở gốc (user 2026-12-30)
    lop = (G(qu, 'translate(8 0)'), G(duoi + tren + trong, 'translate(8 0)'), G(set3, 'translate(8 0)'))   # quầng dưới, cánh giữa, sét trên
    return G(CPL.loc + ''.join(x + CPL.trai(x) for x in lop), 'translate(80 82) scale(.4) translate(0 150)')

def huyen_thien_tram_linh_kiem(chu='#FBE08A'):
    """Khung 01, dạng KIẾM. ch.1568, 1656: thân xanh, bóng như gương, giữa thân một hàng phù văn thúy sắc.
    Dạng gốc (ch.1341-1469) là mộc côn vàng nhạt hoa văn xanh: giữ màu gỗ vàng ở chuôi.
    Phù văn nét mảnh như Bát Linh Xích, đang thử màu vàng theo user 2026-12-30, bản trắng bạc là '#F7FBF8' (truyện tả phù văn thúy sắc, ch.1656; ngân văn ở ch.2357 là của tấm bia)."""
    kiem = K.kiem(Mau('#5DB455', '#357F3C', '#D9BC72')).replace(L('M80 26 L80 102'), '')
    van = ''.join(G(L(d, chu, 1.45 / k), f'translate(80 {y}) scale({k})') for d, y, k in zip(PHU, (95, 78, 61, 45, 31), (1.2, 1.2, 1.15, 1.1, .9)))
    return hao(kiem + quay(van), ('#8FE07A', 9, 7, .55), ('#F0E7A8', 3, 3, .9))

def lua_quat(lop, hat=3, x=80, y=134):
    """Từng lưỡi lửa liếm lên sau lưng quạt xoè (tâm x,y; bán kính quạt 116). lop: (màu, độ cao ngọn vượt mép quạt, nửa bề ngang), lớp đầu ngoài cùng.
    User 2026-12-30: "diễm" là lửa nên phần phát quang của quạt là lửa, không phải quầng tròn."""
    r = random.Random(hat)
    luoi = [(a, r.uniform(.85, 1.1) * (1.0 if i % 2 == 0 else .6), 1 if (a > 0) ^ (i % 3 == 1) else -1) for i, a in enumerate((-49, -38, -26, -13, 0, 13, 26, 38, 49))]
    s = ''
    for mau, cao, w in lop:
        for a, k, n in luoi:
            h = 34 + cao * k * (1 - .35 * abs(a) / 49)                # gốc lưỡi nằm khuất sau quạt, ở bán kính 84
            d = (f'M{-w} 0 C{-w*1.25:.1f} {-h*.42:.1f} {n*w*.55:.1f} {-h*.62:.1f} {n*w*.1:.1f} {-h:.1f}'
                 f' C{n*w*1.0:.1f} {-h*.78:.1f} {w*1.3:.1f} {-h*.45:.1f} {w} 0 Z') if n > 0 else (
                 f'M{w} 0 C{w*1.25:.1f} {-h*.42:.1f} {n*w*.55:.1f} {-h*.62:.1f} {n*w*.1:.1f} {-h:.1f}'
                 f' C{n*w*1.0:.1f} {-h*.78:.1f} {-w*1.3:.1f} {-h*.45:.1f} {-w} 0 Z')
            g = math.radians(a)
            s += G(f'<path d="{d}" fill="{mau}"/>', f'translate({x + 84*math.sin(g):.1f} {y - 84*math.cos(g):.1f}) rotate({a*.86:.1f})')
    return s
def quang_lua(lop, hat=3):
    """Phát quang có dáng lửa: khối lưỡi lửa làm nhoè thành quầng sáng, không có ngọn lửa vẽ nét (user 2026-12-30).
    lop: (màu, độ cao, nửa bề ngang, độ nhoè, độ đậm), lớp đầu ngoài cùng."""
    s = ''
    for mau, cao, w, nhoe, dam in lop:
        _dem[0] += 1
        s += (f'<filter id="ql{_dem[0]}" filterUnits="userSpaceOnUse" x="-60" y="-60" width="280" height="280"><feGaussianBlur stdDeviation="{nhoe}"/></filter>'
              f'<g filter="url(#ql{_dem[0]})" opacity="{dam}">{lua_quat(((mau, cao, w),), hat)}</g>')
    return s
QL = {'A': ((48, 15, 3.2, .75), (30, 12, 2.6, .9), (14, 10, 2.2, .95)),      # mềm vừa: còn đọc ra ngọn lửa
      'B': ((50, 14, 1.8, .7), (31, 11, 1.6, .85), (15, 9, 1.5, .95)),       # ngọn rõ hơn
      'C': ((56, 18, 5, .8), (36, 14, 4, .85), (18, 11, 3, .9))}             # toả rộng, nhoè nhiều
def tam_diem_phien(kieu='C'):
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
    mau = ('#FF7F9C', '#F3F3F7', '#FFD24A')      # ba màu của quạt (ch.956, 1000), phát quang dáng lửa như Thất Diễm Phiến
    vat = long_ + can
    return G(quang_lua([(c, *q) for c, q in zip(mau, QL[kieu])]) + hao(vat, ('#FF9DB0', 5, 5, .6)) + chu, 'translate(18 28) scale(.77)')

def bat_linh_xich():
    """Khung 08, bỏ vạch chia: thân gỗ xanh biếc, trơn như ngọc (ch.1029), dài nửa thước, dáng cổ (ch.991). User 2026-12-30: màu ngọc phẳng, không đánh sáng.
    ch.991, 998: hoa sen bạc nửa thật nửa ảo quanh thước; sen phía sau trong suốt dạng aura, bạc trắng, mép ánh tím lam, không viền.
    Màu sen, ngọc bích và nét vàng mảnh trên thân theo ảnh tham khảo user gửi 2026-12-30 (truyện không tả hoa văn thân thước); tự dựng, rút gọn."""
    _dem[0] += 1
    n = _dem[0]                                      # sen trong suốt dạng aura: cánh rỗng ở lòng, đậm dần ra mép, mép hơi nhoè, chồng nhau thì đậm lên
    dinh_ = (f'<radialGradient id="sen{n}" gradientUnits="userSpaceOnUse" cx="0" cy="-34" r="50"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".55"/><stop offset=".55" stop-color="#DCE1F4" stop-opacity=".5"/><stop offset="1" stop-color="#A5AEDB" stop-opacity=".72"/></radialGradient>'
             f'<filter id="nhoe{n}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation=".9"/></filter>')
    canh = lambda a, k: G(f'<path d="M0 0 C-30 -18 -26 -56 0 -82 C26 -56 30 -18 0 0 Z" fill="url(#sen{n})"/>', f'translate(80 128) rotate({a}) scale({k})')
    sen = dinh_ + f'<g filter="url(#nhoe{n})">' + ''.join(canh(a, k) for a, k in ((-88, .86), (88, .86), (-62, 1), (62, 1), (-34, 1.12), (34, 1.12), (0, 1.22))) + '</g>'
    vach = ''.join(L(f'M72 {y} h10') for y in (54, 66, 78, 90, 102))
    thuoc = K.thuoc(Mau('#45A680', '#2F8263', '#E9D9A0')); assert vach in thuoc
    van_ngoc = trong_('M70 14 H90 V144 H70 Z', ''.join(f'<path d="{d}" fill="{f}" opacity=".5"/>' for d, f in (
        ('M66 44 Q80 48 78 58 Q74 68 66 66 Z', '#6CC4A0'), ('M94 88 Q82 92 84 102 Q88 112 94 110 Z', '#6CC4A0'), ('M94 50 Q86 56 88 66 L94 70 Z', '#2F8263'), ('M66 92 Q74 98 72 108 L66 112 Z', '#2F8263'),
        ('M66 14 H82 Q78 24 66 26 Z', '#6CC4A0'), ('M94 130 Q82 132 80 145 H94 Z', '#2F8263'))))       # vân ngọc loang
    vang = lambda d, w=1.3: L(d, '#F6DC93', w)
    nua = vang('M80 67 V63 M80 63 C73 62 72 54 77 53 C80.5 52.6 81 57 78 57 M80 63 C87 62 88 54 83 53 C79.5 52.6 79 57 82 57 M71 47 H89 M71 49.5 H89')
    cham = quay(van_ngoc + C(80, 78, 9, 'none', 1.4, '#F6DC93') + C(80, 78, 5, 'none', 1.2, '#F6DC93') + C(80, 78, 1.6, '#F6DC93', 0) + vang('M80 69 V73 M80 83 V87 M71 78 H75 M85 78 H89') + nua + G(nua, 'matrix(1 0 0 -1 0 156)'))
    return sen + G(thuoc.replace(vach, '') + cham, 'translate(6 6) scale(.92)')

def nguyen_tu_than_son():
    """Khung 24. ch.1164: trên nhọn dưới thô, đen sẫm; ch.1633, 1641: phù văn bạc, ánh xám tuôn từ đáy núi.
    User 2026-12-30: ánh sáng dồn xuống đáy, chỏm tối, phù văn cỡ Tam Diễm Phiến."""
    phu = ''.join(G(L(d, '#DDE4EC', 2), f'translate({x} {y}) scale({k})') for d, x, y, k in ((PHU[0], 71, 70, .96), (PHU[1], 60, 92, .96), (PHU[2], 38, 112, .96), (PHU[3], 70, 116, .96), (PHU[1], 108, 94, .96), (PHU[0], 124, 118, .96)))
    tang = lambda y, rx, ry, f, op: f'<ellipse cx="80" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{op}"/>'
    _dem[0] += 1
    sang = (f'<filter id="day{_dem[0]}" filterUnits="userSpaceOnUse" x="-40" y="80" width="240" height="110"><feGaussianBlur stdDeviation="4"/></filter><g filter="url(#day{_dem[0]})">' + tang(134, 80, 22, '#A9B6CC', .8) + '</g>')
    sang += tang(133, 72, 17, '#D3DAE5', 1) + tang(130, 64, 13, '#EDF1F6', 1)      # aura và hai tầng sáng xám bạc từ đáy (ch.1633)
    return sang + G(K.son(Mau('#565C66', '#3A3F48', '#2C3037')) + phu, 'translate(11 2) scale(.86)')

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
