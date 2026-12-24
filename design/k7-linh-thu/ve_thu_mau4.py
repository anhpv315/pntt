"""B2 lần 4: theo 3 hình mẫu user gửi (mau-user/), chỉnh nhẹ -> thu-mau4.svg/png. Hàng trên: mẫu, hàng dưới: bản chỉnh.
Toạ độ trùng ảnh mẫu 864x1152, trục x lấy giữa ảnh làm 0."""
import math
import pathlib
import subprocess

from net import But, doi

D = pathlib.Path(__file__).parent


def kin(y0, S):
    """Hình đối xứng từ nửa phải: S = [(c1x,c1y,c2x,c2y,x,y)...] đi từ (0,y0) xuống trục giữa."""
    d, P = f'M0 {y0}', [(0, y0)] + [s[4:] for s in S]
    for s in S:
        d += 'C{} {} {} {} {} {}'.format(*s)
    for n in range(len(S) - 1, -1, -1):
        a, b, c, e = S[n][:4]
        d += f'C{-c} {e} {-a} {b} {-P[n][0]} {P[n][1]}'
    return d + 'Z'


def ong_(b, d, r, f, vien):
    return b.n_(d, r + 16, vien) + b.n_(d, r, f)


def mat(b, x, y, f, khe=False):
    """Mắt hạt đậu như nhân vật: một màu + con ngươi + đốm sáng nhỏ."""
    m = lambda s: b.e(s * x, y, 19, 27, f, 7) + b.e(s * x, y, 7 if khe else 10, 20 if khe else 16, '#17191F', 0) + b.e(s * x + 5, y - 10, 5, 6, '#FFF', 0)
    return m(-1) + m(1)


def may(b, x, y):
    return doi(b.n_(f'M{x - 28} {y + 10}Q{x} {y - 8} {x + 30} {y - 8}', 8))


def ban_chan(b, x, f, rx=48):
    """Bàn chân tròn trơn, không chia ngón."""
    return doi(b.e(x, 1000, rx, 25, f))


def tay(b, f, y=792):
    """Hai tay chắp trước bụng, bàn tay là một hình tròn như nhân vật."""
    return doi(b.p(f'M104 {y - 100}C146 {y - 74} 168 {y - 14} 150 {y + 20}C128 {y + 44} 60 {y + 38} 0 {y + 30}L0 {y - 22}C40 {y - 22} 78 {y - 28} 94 {y - 50}', f)) + b.e(0, y + 4, 34, 28, f)


def mac_giao():
    b = But('g', '#17191F', 8)
    den, bung, van, vang = '#434E62', '#C6D3CD', '#8FA5A0', '#D9AE62'
    # đuôi đúng theo ảnh mẫu; gai và đuôi chung một viền ngoài, không có đường ngăn
    D_ = 'M110 823L156 823C166 823 169 828 170 836L173 856L192 844Q198 840 204 845L217 859L223 840Q226 832 234 832L244 832C239 812 241 802 256 801L253 782C252 772 260 770 266 777C284 802 292 832 287 866C278 930 220 974 142 974Q90 974 40 940Z'
    s = '<g transform="translate(5,0)">' + b.p(D_, den, 0) + b.p('M110 840C150 878 210 880 240 846C254 830 258 812 256 801L253 782C252 772 260 770 266 777C284 802 292 832 287 866C278 930 220 974 142 974Q90 974 40 940Z', den, 0)
    s += b.p('M40 930L110 940C190 944 250 920 280 878C268 936 214 974 142 974Q90 974 40 940Z', bung, 0) + b.n_('M191 938Q190 954 180 970M229 926Q230 942 221 957', 6, van) + b.n_('M118 847C156 878 212 878 240 846C252 831 257 818 257 806', 5, '#2B3342') + b.p(D_, 'none') + '</g>'
    s += ban_chan(b, 92, den, 54)
    # vai, tay, hông theo ảnh mẫu: vai xuôi phồng ở khuỷu, thắt nhẹ rồi tới hông; riêng bàn tay là hình tròn
    T = kin(630, [(50, 630, 80, 630, 89, 642), (90, 654, 91, 660, 94, 667), (134, 702, 162, 752, 151, 788), (146, 804, 138, 815, 128, 822), (158, 846, 170, 878, 166, 908), (160, 966, 90, 990, 0, 990)])
    s += b.p(T, den) + b.p(kin(630, [(30, 630, 54, 640, 57, 657), (62, 720, 98, 790, 97, 850), (97, 920, 70, 976, 0, 976)]), bung, 0)
    s += b.n_('M-60 690Q0 708 60 690M-73 740Q0 758 73 740M-93 872Q0 902 93 872M-80 925Q0 952 80 925', 6, van)
    s += doi(b.p('M104 752C84 756 74 768 54 771L0 773L0 830C50 838 104 836 130 820L146 790L130 740Z', den, 0) + b.n_('M92 728L95 751M103 752C84 756 74 768 54 771L0 773M0 830C50 838 104 836 129 821', 8))
    s += b.e(0, 802, 35, 32, den)
    s += doi(b.p('M134 378C160 346 186 346 212 334C231 330 233 352 224 374C212 406 192 426 164 428Z', den) + b.n_('M211 357C190 370 176 384 171 406', 7)
             + b.p('M170 466C196 450 214 446 227 443C239 442 237 453 229 463C218 477 214 490 221 495C227 499 233 502 238 506C225 512 214 523 208 534C205 543 211 549 216 557C200 560 186 567 164 576Z', den) + b.n_('M222 506Q208 502 195 509', 6, '#2B3342'))
    s += doi(b.p('M92 335L142 362C152 330 186 290 188 230C188 205 172 196 164 208C156 230 156 262 140 280C134 268 136 254 124 252C108 252 114 280 112 292Z', '#666D7E'))
    s += b.p(kin(304, [(104, 304, 180, 362, 184, 462), (188, 580, 120, 657, 0, 657)]), den)
    s += b.p('M0 255C18 275 28 300 28 315C28 335 12 362 0 375C-12 362-28 335-28 315C-28 300-18 275 0 255Z', vang)
    s += mat(b, 90, 500, '#4FD08A', True) + may(b, 92, 452) + doi(b.n_('M24 562C27 552 40 552 43 561', 7) + b.p('M19 603L26 621L35 599Z', '#FFF', 4.5)
             + b.n_('M80 580C116 572 140 592 158 606C180 622 206 618 202 600C200 592 191 593 190 600', 7))
    return s + b.n_('M-40 594Q0 622 40 594', 7.5)


def suong_cong():
    V = '#23425A'
    b = But('g', V, 8)
    bang, bung, chan, canh_ = '#B9E0EF', '#E9F6FA', '#6FAED1', '#D6EFF9'
    s = doi(''.join(b.p(d, canh_) + b.n_(n, 5, '#8CC3DC') for d, n in (
        ('M130 520L250 383L340 330C355 326 358 334 354 344L300 455L150 575Z', 'M344 346L255 455L140 548M255 455L252 396M255 455L292 455'),
        ('M80 632L275 552L375 552C388 554 388 562 378 567L255 662L80 662Z', 'M364 562L245 606L90 645M245 606L272 562M245 606L253 652'),
        ('M80 676L200 688L300 765C314 778 312 787 298 787L195 780L80 715Z', 'M292 774L190 735L80 694M190 735L199 698M190 735L194 770'))))
    # đuôi: ống thuôn liền, cong lên
    s += b.p('M20 1004C124 1012 206 966 210 896C211 862 200 836 184 816C166 840 168 868 150 890C130 914 90 912 40 900Z', bang)
    s += b.n_('M90 912Q112 950 106 996M136 902Q164 926 168 962M160 874Q188 884 206 910', 6, chan)
    # thân: một khối liền uốn cong nhẹ, bề ngang gần như không đổi; chân là mẩu tròn đều nhau
    cx = lambda y: -34 * math.sin(math.pi * (y - 610) / 330)
    rong = lambda y: (72 + 14 * min(1, (y - 570) / 200)) * (math.sqrt(max(0, 1 - ((y - 915) / 93) ** 2)) if y > 915 else 1)

    def khoi(k, y2):
        Y = [570 + (y2 - 570) * math.sin(math.pi / 2 * n / 60) for n in range(61)]
        T = [(cx(y) + k * rong(570 + (y - 570) * 438 / (y2 - 570)), y) for y in Y] + [(cx(y) - k * rong(570 + (y - 570) * 438 / (y2 - 570)), y) for y in Y[::-1]]
        return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in T) + 'Z'
    for y in (766, 828, 890):
        for h in (1, -1):
            s += f'<g transform="translate({cx(y):.1f},{y}) scale({h},1)">' + ong_(b, 'M66 0Q100-4 108 20', 18, chan, V) + '</g>'
    s += b.p(khoi(1, 1008), bang) + b.p(khoi(.7, 984), bung, 0)
    s += b.n_(''.join(f'M{cx(y) - rong(y) + 5:.0f} {y}Q{cx(y):.0f} {y + 26} {cx(y) + rong(y) - 5:.0f} {y}' for y in (618, 658, 738, 796, 854, 912)), 6, chan) + b.p(khoi(1, 1008), 'none')
    s += doi(ong_(b, 'M70 652C104 684 84 706 0 704', 27, bang, V)) + b.e(0, 704, 28, 24, bang)
    s += doi(ong_(b, 'M56 372C60 330 100 300 126 268C152 232 142 204 134 178', 13, chan, V) + b.e(132, 158, 14, 20, chan))
    s += b.p(kin(324, [(95, 324, 156, 388, 156, 468), (156, 556, 95, 604, 0, 604)]), bang)
    s += doi(b.p('M100 530C110 502 166 508 170 554C170 588 148 606 128 620C134 594 128 578 114 570C98 562 94 546 100 530Z', chan))
    return s + mat(b, 68, 484, '#D8394C') + may(b, 70, 436) + b.n_('M-28 540Q0 558 28 540', 7.5)


def phe_kim():
    V = '#3A2510'
    b = But('g', V, 8)
    vang, sang, dam, bung, nau = '#E9AE35', '#F7CB5C', '#C98A22', '#FBE3A0', '#8A5518'
    gan = '#CF9C48'
    # cánh mỏng chéo xuống, hai mai đậm màu giơ ngang phía trên
    s = doi('<g transform="translate(2,54) rotate(44 150 700)">' + b.p('M150 676C200 674 235 680 262 700C286 718 296 734 289 747C278 766 214 766 150 744Z', '#FFF0C2') + b.n_('M268 706Q230 688 190 692M281 742Q262 712 232 704Q212 700 190 706M246 758Q240 726 218 712', 5, gan) + b.p('M150 676C200 674 235 680 262 700C286 718 296 734 289 747C278 766 214 766 150 744Z', 'none') + '</g><g transform="translate(6,54) rotate(62 150 655)">'
            + b.p('M140 626C200 578 250 540 312 540C348 540 358 556 348 582C332 626 290 660 244 674C220 682 190 682 150 678Z', '#FFF0C2')
            + b.n_('M324 546Q290 574 258 582Q242 580 227 584M258 582Q258 600 240 610Q206 634 168 641M252 560Q206 592 164 628M332 608Q290 596 248 604M292 650Q256 628 208 630M242 670Q222 652 178 654', 5, gan)
            + b.p('M140 626C200 578 250 540 312 540C348 540 358 556 348 582C332 626 290 660 244 674C220 682 190 682 150 678Z', 'none') + '</g>')
    s += ban_chan(b, 72, vang, 44)
    s += doi(b.p('M84 664C126 592 236 548 306 568C352 582 380 616 394 672C330 688 210 722 104 730Z', vang) + b.e(230, 622, 17, 11, dam, 0) + b.e(304, 614, 14, 10, dam, 0) + b.e(268, 662, 13, 9, dam, 0))
    T = kin(610, [(80, 610, 116, 640, 132, 700), (170, 836, 144, 992, 0, 992)])
    s += b.p(T, bung) + b.n_('M-144 850Q0 892 144 850M-126 914Q0 954 126 914', 6, dam) + b.p(T, 'none') + tay(b, vang, 768)
    s += doi(ong_(b, 'M58 382C64 350 76 332 92 306', 13, vang, V) + b.p('M84 308C96 276 136 256 176 252C168 284 132 312 96 318Z', vang))
    s += b.p(kin(335, [(110, 335, 182, 400, 184, 500), (184, 592, 110, 650, 0, 650)]), vang)
    s += b.p(kin(442, [(40, 392, 144, 392, 148, 494), (150, 588, 90, 647, 0, 647)]), sang, 6)
    s += doi(b.e(34, 390, 10, 11, dam, 0))
    s += doi(b.p('M74 606C88 582 126 590 126 626C124 662 92 686 52 696C64 680 70 668 68 654C64 636 66 620 74 606Z', nau))
    return s + mat(b, 76, 516, '#D42F2F') + may(b, 78, 468) + b.n_('M-26 572Q0 590 26 572', 7.5)


THU = [('mac-giao', 'Mặc Giao', mac_giao), ('suong-cong', 'Lục Dực Sương Công', suong_cong), ('phe-kim', 'Phệ Kim Trùng', phe_kim)]


def main():
    W, H, k, o = 864, 1152, .56, ''
    w, h = W * k + 16, H * k + 16
    for n, (f, ten, ve) in enumerate(THU):
        x, s = 8 + n * w, ve()
        o += f'<image href="mau-user/{f}.png" x="{x}" y="8" width="{W * k}" height="{H * k}"/>'
        o += f'<g transform="translate({x},{8 + h}) scale({k})"><rect width="{W}" height="{H}" rx="30" fill="#E4E3DA"/><circle cx="432" cy="535" r="372" fill="none" stroke="#B9CDBD" stroke-width="7"/><circle cx="432" cy="535" r="316" fill="none" stroke="#C6D6C9" stroke-width="5"/><ellipse cx="432" cy="1022" rx="215" ry="28" fill="#000" opacity=".16"/><g transform="translate(432,0)"><g class="v">{s}</g>{s}</g><text x="432" y="1120" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="38" fill="#14302A">{ten}</text></g>'
    TW, TH = int(3 * w), int(2 * h)
    svg = D / 'thu-mau4.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}"><style>.v *{{stroke:#F7F1E6!important;stroke-width:40px!important;stroke-linejoin:round;stroke-linecap:round}}</style><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={D / "thu-mau4.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


main()
