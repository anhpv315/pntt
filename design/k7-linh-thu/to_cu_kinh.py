"""Cự kình hải thú: tô màu trên vector user vẽ (mau-user/ky_lan_bien_net_den.svg, thân cá voi một sừng), thay mặt bằng mặt cự kình cũ.
Giữ nguyên nét đen của user; bỏ nét mặt cũ (má hồng, miệng cười, mắt tròn: mảnh 5-15), vẽ mắt vàng chanh có mày, miệng nhỏ, vảy phủ nửa trên đầu như bản cũ.
Mảnh con: 0 đường bao, 2 thân+đuôi+xúc tu phải, 1 xúc tu trái, 3 vây, 4 bụng, 5 miệng, 6-9 má hồng, 10-15 mắt, 16-19 sừng (chân, ba đốt).
python3 -B to_cu_kinh.py -> cu-kinh-mau.svg/png"""
import pathlib, re, subprocess
import khung as K

D = pathlib.Path(__file__).parent
src = (D / 'mau-user' / 'ky_lan_bien_net_den.svg').read_text(encoding='utf8')
d_all = re.search(r' d="([^"]*)"', src).group(1)
S = ['M' + x for x in d_all.split('M')[1:]]
TH, BU, DA, LUC, NET = '#5E7F96', '#DDE6EA', '#3E5A70', '#D8E84A', '#17191F'
VANG, VANG2, VANG3 = '#F2C23A', '#E0AE2E', '#C08A1E'
BO = set(range(5, 16))          # mảnh nét mặt cũ của ảnh mẫu (miệng, má, mắt) bị bỏ
d_ink = ''.join(p for i, p in enumerate(S) if i not in BO)


def fill(i, c):
    return f'<path d="{S[i]}" fill="{c}"/>'


def mat(cx, cy, k=1):
    """Mắt cự kình như bản cũ: hạnh nhân vàng chanh, con ngươi đen, điểm sáng, mày dày phía trên."""
    t = f'translate({cx},{cy}) scale({k})'
    return (f'<g transform="{t}"><path d="M-36,4 C-24,-20 14,-24 38,-6 C30,16 -2,28 -22,22 C-32,18 -36,10 -36,4Z" fill="{LUC}" stroke="{NET}" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="-3" cy="2" rx="10" ry="14" fill="{NET}"/><circle cx="1" cy="-4" r="4.2" fill="#fff"/>'
            f'<path d="M-48,0 C-40,-30 8,-42 46,-16" fill="none" stroke="{NET}" stroke-width="9" stroke-linecap="round"/></g>')


def ve():
    o = fill(2, TH) + fill(1, DA) + fill(3, DA) + fill(4, BU)
    # phần bụng dưới gần đuôi: dải dưới nét cong (từ vây đuôi xuống xúc tu phải) cùng màu bụng, nằm trong thân
    o += f'<clipPath id="cb"><path d="{S[2]}"/></clipPath><g clip-path="url(#cb)"><path d="M772,444 L740,470 L700,496 L666,516 L630,532 L600,560 L780,640 L800,430Z" fill="{BU}"/></g>'
    o += fill(16, VANG2) + fill(17, VANG) + fill(18, VANG) + fill(19, VANG)
    # xúc tua phải: phần dưới bụng tô sẫm như xúc tua trái
    o += f'<clipPath id="cx"><path d="{S[2]}"/></clipPath><g clip-path="url(#cx)"><path d="M567,519 C600,519 642,543 672,580 L792,620 L792,760 L600,760 L634,589 C612,574 590,562 568,559 C561,548 561,530 567,519Z" fill="{DA}"/></g>'
    o += f'<path d="M567,519 C561,530 561,548 568,559" fill="none" stroke="{NET}" stroke-width="6" stroke-linecap="round"/>'      # bịt đầu hở của xúc tua phải (nét gốc để hở)
    o += f'<path d="M631,532 L624,535.5" fill="none" stroke="{NET}" stroke-width="3" stroke-linecap="round"/>'      # nối đầu nét bụng vào xúc tua
    # vảy phủ nửa trên đầu (như bản cũ), cắt trong thân
    v = ''.join(f'M{x - 14},{y} Q{x},{y + 15} {x + 14},{y} ' for i, y in enumerate(range(292, 404, 19)) for x in range(140 + (14 if i % 2 else 0), 520, 28))
    o += f'<clipPath id="cv"><path d="{S[2]} M0,0H1024V420H0Z" clip-rule="evenodd"/></clipPath>'
    o += f'<g clip-path="url(#cx)"><g clip-path="url(#cv2)"><path d="{v}" fill="none" stroke="{DA}" stroke-width="3.4" stroke-linecap="round"/></g></g>'
    o += mat(197, 441) + mat(406, 441)
    o += f'<path d="M262,500 Q290,516 318,500" fill="none" stroke="{NET}" stroke-width="5.5" stroke-linecap="round"/>'
    return o


def xuat():
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">'
           f'<defs><clipPath id="cv2"><rect x="0" y="0" width="1024" height="400"/></clipPath></defs>'
           f'{ve()}<path fill="{NET}" fill-rule="evenodd" d="{d_ink}"/></svg>')
    o = D / 'cu-kinh-mau.svg'
    o.write_text(svg, encoding='utf8')
    subprocess.run([K.CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--default-background-color=FFFFFFFF',
                    '--window-size=1024,1024', f'--screenshot={o.with_suffix(".png")}', f'file://{o}'], capture_output=True, timeout=60, check=True)
    return o


if __name__ == '__main__':
    print(xuat())
