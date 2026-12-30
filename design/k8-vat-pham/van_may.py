"""Vân mây cổ (tường vân), học quy luật từ ảnh mẫu user gửi 2026-12-30, tự dựng hình, không chép mẫu.
Quy luật: khối liền MỘT màu gồm vài cụm tròn; mỗi cụm một nét khoét chạy theo mép rồi cuộn vào tâm; hai đuôi vuốt nhọn uốn sóng.
Gốc (0,0) ở giữa đáy, y âm lên trên. Chạy: python3 van_may.py -> van-may.png"""
import math
from khung_vat import P, G, Mau, o, xuat, NET
import khung_vat as K

def cuon(x, y, r, goc=90, chieu=1, vong=1.45):
    """Nét khoét: bắt đầu ở góc `goc` (độ, 0 phải, 90 đáy, 180 trái) phía GIÁP cụm khác, men mép qua đáy rồi cuộn vào trước khi ra mép ngoài, để khối không bị mẻ. chieu 1 = thuận kim đồng hồ."""
    ds, n = [], 60
    for i in range(n + 1):
        u = i / n
        a = math.radians(goc) + chieu * u * vong * 2 * math.pi
        k = 1 if u < .16 else 1 - .82 * ((u - .16) / .84) ** 1.05
        ds.append(f'{x + r * k * math.cos(a):.1f} {y + r * k * math.sin(a):.1f}')
    return 'M' + ' L'.join(ds)

def duoi(w, len_=0):
    """Đuôi vuốt nhọn uốn sóng dài w (âm = bên trái); len_ > 0: chót hất lên."""
    return (f'M0 -14 C{.3*w:.1f} -16 {.44*w:.1f} -2 {.62*w:.1f} -6 C{.76*w:.1f} -10 {.88*w:.1f} {-3-len_*.5:.1f} {w:.1f} {4-len_:.1f} '
            f'C{.88*w:.1f} {1-len_*.2:.1f} {.8*w:.1f} 0 {.7*w:.1f} 4 C{.58*w:.1f} 10 {.46*w:.1f} 7 {.34*w:.1f} 8 C{.2*w:.1f} 10 {.1*w:.1f} 8 0 8 Z')

# (cụm: x, y, r, góc bắt đầu, chiều | None = cụm trơn), (đuôi trái, phải), (hất trái, phải)
MAY = {   # thứ tự = lớp dưới tới lớp trên
    'don':   ([(-18, -4, 10, None, 1), (19, -5, 10, None, 1), (0, -13, 17, 175, -1)], (-52, 50), (0, 0)),
    'doi':   ([(1, -22, 15, None, 1), (15, -9, 13, 240, -1), (-13, -10, 15, -60, 1)], (-54, 54), (0, 5)),
    'ba':    ([(0, -7, 14, None, 1), (2, -27, 17, 175, -1), (22, -10, 13, 240, -1), (-20, -11, 14, -60, 1)], (-62, 62), (4, 0)),
    'nghieng': ([(28, -7, 11, None, 1), (7, -18, 17, 185, -1), (-17, -8, 13, -60, 1)], (-54, 60), (0, 6)),
    'nui':   ([(-15, -24, 12, None, 1), (29, -6, 10, None, 1), (0, -38, 13, 175, -1), (17, -21, 14, 240, -1), (-24, -8, 12, -60, 1), (2, -9, 14, -60, 1)], (-66, 66), (0, 0)),
    'dai':   ([(-14, -18, 13, None, 1), (46, -6, 10, None, 1), (27, -21, 13, 215, -1), (-33, -8, 12, -60, 1), (6, -12, 16, -60, 1)], (-78, 80), (0, 5)),
}
def may(ten, f, khoet, vien=None, net=2.4, lat=False):
    """Một đám mây: f màu khối, khoet màu nét khoét (thường = màu nền bên dưới), vien = màu viền ngoài nếu cần nổi."""
    cum, (t, p), (ht, hp) = MAY[ten]
    hinh = lambda **kw: ''.join('<path d="{}" {}/>'.format(d, ' '.join(f'{k}="{v}"' for k, v in kw.items())) for d in (duoi(t, ht), duoi(p, hp))) + ''.join(
        '<circle cx="{}" cy="{}" r="{}" {}/>'.format(x, y, r, ' '.join(f'{k}="{v}"' for k, v in kw.items())) for x, y, r, *_ in cum)
    s = hinh(**{'fill': vien, 'stroke': vien, 'stroke-width': 4.4, 'stroke-linejoin': 'round'}) if vien else ''
    s += ''.join(P(d, f, 0) for d in (duoi(t, ht), duoi(p, hp)))
    for x, y, r, g, c in cum:                        # từng cụm: khối rồi nét khoét, cụm sau đè cụm trước
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>' + (P(cuon(x, y, r, g, c), 'none', net, khoet) if g is not None else '')
    return G(s, 'scale(-1,1)') if lat else s
def dat(s, x, y, k=1, a=0):
    return G(s, f'translate({x} {y}) rotate({a}) scale({k})')

if __name__ == '__main__':
    from mau_han_lap import hao, chuong_thien_binh, hu_thien_dinh
    s = ''.join(dat(may(t, '#C8302E', '#EFE9DC'), 105 + (i % 3) * 190, 62 + (i // 3) * 74, 1.05) for i, t in enumerate(MAY))
    # thử lên bình: mây ba tầng, cắt theo thân
    than = 'M71 20 C71 52 65 68 55 80 C44 92 37 102 37 120 Q37 152 80 152 Q123 152 123 120 C123 102 116 92 105 80 C95 68 89 52 89 20 Z'
    c, t, f = '#3DB28A', '#23876A', '#8FE3BF'
    m1 = (dat(may('nghieng', f, c, None, 2.8, True), 46, 104, .5) + dat(may('nghieng', f, c, None, 2.8), 114, 106, .5)
          + dat(may('ba', f, c, None, 2.6), 80, 140, .8) + dat(may('don', f, c, None, 3), 80, 58, .42))
    binh = (P(than, c) + P('M105 80 C116 92 123 102 123 120 Q123 152 82 152 Q113 142 112 114 Q111 96 105 80 Z', t, 0)
            + f'<clipPath id="tb"><path d="{than}"/></clipPath><g clip-path="url(#tb)">{m1}</g>' + P(than, 'none')
            + P('M62 71 Q80 80 98 71 L102 78 Q80 89 58 78 Z', f, 2.6) + P('M68 22 L70 8 Q80 2 90 8 L92 22 Q80 27 68 22 Z', t))
    ky = K.phien(Mau('#B8413C', '#7C2A2A', '#E3B84A')) + dat(may('ba', '#F0CF7A', '#B8413C', None, 2.6), 80, 84, .4)
    ds = (('Bình: hoa văn cuộn đang dùng', chuong_thien_binh()), ('Bình: vân mây', hao(binh, ('#7FE3BC', 5, 6, .6))), ('Kỳ (thử)', ky))
    s += ''.join(o(10 + i * 192, 190, a, b).replace('font-size="14"', 'font-size="12.5"') for i, (a, b) in enumerate(ds))
    xuat('van-may', G(s, 'scale(2)'), 1180, 800)
