"""Dựng 2 khung mới theo bộ khung user gửi (mau-user/khung-roi): 01 thú đứng, 11 rồng bay.
Đầu lấy nguyên từ 02-thu-ngoi.svg của user để đồng bộ nét. Ra file: mau-user/khung-roi/01-thu-dung.svg, 11-rong-bay.svg (+ xem-moi.png)."""
import pathlib
import subprocess

import khung as K
import ve_lua_chon as t
from net import NET, But

D = pathlib.Path(__file__).parent
R = D / 'mau-user' / 'khung-roi'
SRC = (R / '02-thu-ngoi.svg').read_text(encoding='utf8')
V = '#2A2E33'
CAT = '#F0B72F'
KEM = '#FFE08A'


def phong(ten, ruot, rong=316, cx=0, rx=100):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="316" height="372" viewBox="0 0 316 372"><g transform="translate(158,0)" text-anchor="middle" font-family="Noto Sans" stroke-linejoin="round" stroke-linecap="round"><g id="khung-{ten}" transform="translate(0,350) scale(0.96)"><ellipse cx="{cx}" cy="0" rx="{rx}" ry="12" fill="#D8D1BF" stroke="none" stroke-width="0" opacity="1"/>{ruot}</g></g></svg>'


def duoi_dau_ngoi():
    return SRC[SRC.index('<path d="M34,-222'):SRC.rindex('</g></g></svg>')]


def p(d, f, w=3.6):
    return f'<path d="{d}" fill="{f}" stroke="{V}" stroke-width="{w}" />'


def thu_dung():
    """Thú đứng: đầu thú ngồi, ngực nhìn thẳng, thân chạy ra xa chếch nhẹ bên phải.
    TOÀN THÂN LÀ MỘT ĐƯỜNG VIỀN LIỀN: vai xuôi khuất dưới cằm -> chân trước trái -> vòm ngực -> chân trước phải
    -> mép sau chân phải cong lên thành nách, chảy vào bụng -> bụng cong, thóp trước chân sau -> chân sau gần -> mông
    -> đuôi -> lưng về khuất dưới đầu. Không đoạn thẳng, không góc vuông. Phần xa nhỏ hơn (~0,9), lưng nhô dần về mông."""
    XA = '#B9822A'
    ve = lambda d, w=3.6: f'<path d="{d}" fill="none" stroke="{V}" stroke-width="{w}" />'
    ngon = lambda x1, x2, y: ve(f'M{x1},{y - 9}L{x1},{y - 1}M{x2},{y - 9}L{x2},{y - 1}', 2.4)
    # chân sau xa (khuất sau bụng, sát sau chân sau gần, đáy cao hơn)
    s = p('M90,-92C90,-66 91,-50 91,-40C91,-32 95,-28 103,-28L110,-28C118,-28 122,-32 122,-40C122,-56 121,-76 121,-92Z', XA) + ngon(101, 110, -28)
    s += p('M-40,-128'
           'C-58,-120 -66,-104 -64,-88'                        # vai trái xuôi, tròn
           'C-63,-60 -62,-36 -60,-14C-60,-4 -53,0 -44,0L-36,0C-27,0 -23,-4 -23,-12'    # chân trước trái (đầy)
           'C-23,-32 -22,-42 -19,-50C-8,-45 8,-45 19,-50'      # ngực giữa 2 chân: võng nhẹ ~4 (nhẹ hơn bụng)
           'C22,-42 23,-32 23,-12C23,-4 27,0 36,0L44,0C53,0 60,-4 60,-14'             # chân trước phải
           'C61,-36 62,-46 64,-54C78,-53 94,-56 104,-66'       # nách -> bụng chạy chéo lên về chân sau (xa hơn), võng ~6
           'C109,-72 113,-70 114,-62C115,-48 115,-36 115,-28'  # bụng tròn thóp, mép trước chân sau
           'C115,-21 119,-18 127,-18L135,-18C143,-18 148,-21 148,-28'                 # bàn chân sau
           'C150,-56 155,-82 157,-100C159,-126 154,-150 140,-166'                     # mép sau chân sau -> mông (chỗ phình nhất hạ thấp)
           'C144,-172 149,-180 152,-192C158,-212 152,-236 142,-250'                   # mép sau đuôi -> chóp
           'C138,-240 134,-230 133,-220C133,-198 128,-180 118,-168'                   # mép trước đuôi
           'C100,-166 72,-160 48,-140L-40,-128Z', CAT)         # lưng, khép dưới đầu
    s += ve('M116,-114C108,-106 103,-95 106,-82')             # nét đùi sau
    s += ngon(-47, -36, 0) + ngon(36, 47, 0) + ngon(126, 136, -18)
    s += '<g transform="translate(0,-21) scale(.8)">' + p('M-28,-100L-24,-76L-14,-84L-8,-58L0,-72L8,-58L14,-84L24,-76L28,-100Z', KEM, 3.2) + '</g>'
    s += '<g transform="translate(0,-6)">' + duoi_dau_ngoi_full() + '</g>'      # đầu hạ thấp, che một phần vai
    return s


def duoi_dau_ngoi_full():
    return SRC[SRC.index('<path d="M34,-222'):SRC.rindex('</g></g></svg>')]


def rong_bay():
    """Dáng bay cũ (user duyệt thân). Đầu giao gọn có râu, sừng chia nhánh; bàn chân có 2 vạch ngón như các khung user gửi."""
    import math
    mau = dict(MUC='#4F7DAE', MUC2='#3E6893', MUC3='#2F5278', BUNG='#F0E3BC', VAN='#CBB98A', BOM='#E2B24A', BOM2='#B9862C', LUC='#F0C24A', TRAN='#F2D27A')

    def ve():
        b = But('k17', '#17191F', NET)
        C = K.cong([(-62, -214, 30), (-86, -150, 35), (-46, -88, 38), (24, -76, 38), (84, -116, 35), (112, -178, 29), (152, -214, 21), (174, -262, 10), (166, -296, 3)])
        may = b.p('M-60 14C-80 12-80-14-58-14C-56-36-24-40-14-24C0-44 34-34 32-14C56-18 66 12 44 14Z', '#D5DAE3', 3.2) + b.n_('M-34 0C-30-14-12-12-14 0M8 2C10-10 26-10 26 0', 3, '#A3ACBC')
        w = round(NET / .77, 2)

        def chan(f):
            """Chân thon đều từ gốc tới cổ chân (không phình từng khúc), bàn dẹt chĩa ra trước, 3 móng mọc ở mũi bàn."""
            fill = 'M-4-24C-26-20-44-8-58 6C-68 14-80 18-92 22C-97 23-100 24-101 28L-102 39C-102 42-99 44-94 44C-80 48-62 46-50 40C-30 32-10 24 14 12'
            d = 'M-26-17C-38-11-48-3-58 6C-68 14-80 18-92 22C-97 23-100 24-101 28L-102 39C-102 42-99 44-94 44C-80 48-62 46-50 40C-40 36-32 33-24 30'
            mong = ''
            for by in (28, 35, 42):       # móng tù mọc ở mũi bàn (mép vuông), chĩa ra trước
                x0 = -96
                mong += b.p(f'M{x0} {by - 4.5}Q-106 {by - 3.5} -110 {by - 0.5}L-110 {by + 1.8}Q-106 {by + 4.5} {x0} {by + 4.5}Z', t.SUNG, round(2.4 / .77, 2))
            return mong + b.p(fill + 'C24-2 12-26-4-24Z', f, 0) + b.n_(d, w)
        sau = lambda f: f'<g transform="scale(-1,1)">{chan(f)}</g>'
        D_ = K.dat
        s = D_(128, -8, 1, may) + D_(-122, -4, .95, may) + D_(-6, -70, .72, chan(t.MUC2), -16) + D_(94, -100, .7, sau(t.MUC2), 14)
        s += t.gai(b, C, 1, .55) + t.than_giao(b, C) + D_(-12, 0, 1, b.p('M178-282C156-300 160-330 190-348C188-330 212-322 206-296C200-278 190-274 178-282Z', t.BOM))
        s += D_(-50, -84, .8, chan(t.MUC), -14) + D_(56, -84, .78, sau(t.MUC), 16)
        return D_(8, 0, 1, s + D_(-94, -236, 1, t.dau_giao(b, True).replace('#666D7E', t.SUNG)))
    return nhuom(ve, mau)


def nhuom(ve, mau):
    cu = {k: getattr(t, k) for k in mau}
    try:
        for k, v in mau.items():
            setattr(t, k, v)
        return ve()
    finally:
        for k, v in cu.items():
            setattr(t, k, v)


def dau_rong():
    mat = SRC[SRC.index('<path d="M0,-232'):SRC.rindex('</g></g></svg>')]
    mat = mat.replace(CAT, '#3E8F86').replace('#D3DBE6', '#7FD26A')
    sung = lambda: p('M26-224C30-256 50-282 82-296C78-278 76-262 66-246C58-236 50-226 46-218Z', '#DCE3EC') + p('M62-262C72-266 84-262 96-252C86-250 78-250 72-244Z', '#DCE3EC', 3.2)
    sym = lambda x: x + f'<g transform="scale(-1,1)">{x}</g>'
    rau = lambda: f'<path d="M80-136C104-126 120-150 140-138C150-132 156-142 150-150" fill="none" stroke="{V}" stroke-width="3.4" />'
    return '<g transform="translate(0,170)">' + sym(sung()) + sym(rau()) + mat + '</g>'


def main():
    (R / '01-thu-dung.svg').write_text(phong('01-thu-dung', cx=14, rx=122, ruot='<g transform="translate(-30,0)">' + thu_dung() + '</g>'), encoding='utf8')
    (R / '11-rong-bay.svg').write_text(phong('11-rong-bay', '<g transform="translate(-6,0) scale(.7)">' + rong_bay() + '</g>'), encoding='utf8')
    h = f'<body style="margin:0;background:#F4EFE4;display:flex"><img src="file://{R}/01-thu-dung.svg" height="480"><img src="file://{R}/02-thu-ngoi.svg" height="480"><img src="file://{R}/11-rong-bay.svg" height="480"></body>'
    (D / 'xem-moi.html').write_text(h)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', '--window-size=1260,490', f'--screenshot={D / "xem-moi.png"}', f'file://{D / "xem-moi.html"}'], capture_output=True, timeout=60)


if __name__ == '__main__':
    main()
