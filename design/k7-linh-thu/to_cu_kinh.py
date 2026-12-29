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

ID = [0]
# thân trơn (không xúc tu, không sừng) dò theo nét user
THAN = 'M118,470 C112,340 190,250 320,250 C430,250 520,272 590,312 C650,332 740,312 806,276 C778,232 770,180 774,138 C822,158 862,196 884,238 C930,252 980,272 1016,292 C966,322 900,330 852,322 C820,384 780,452 742,506 C712,548 682,574 655,588 C590,612 520,640 440,652 C380,658 310,660 262,646 C180,620 122,550 118,470Z'
BUNG_NET = f'<path d="M186,606 C214,556 268,552 300,552 C360,552 420,578 480,573 C540,568 640,530 774,446" fill="none" stroke="{NET}" stroke-width="4.5"/>'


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

def _id():
    ID[0] += 1
    return f'kinh{ID[0]}'


def kinh(th, bu, da, mat_, *, sung=None, vay=True, mat_rieng=None, mieng=None, hoa='', sau='', tren='', tron=False, kx=1.0, ky=1.0, dy=0):
    """Cá voi mẫu (nét user vẽ, đã chốt ở cự kình x00715), đổi màu. User 2026-12-29: mọi con cá voi, cá lớn đợt 4 dùng mẫu này.
    Lớp thêm (hoa cắt trong thân, sau, tren, mat_rieng, mieng) ghi theo toạ độ gốc 1024: mặt quanh (300,460), lưng y~255, bụng y~650; dùng tai() để đặt hình cỡ thường.
    sung: (màu, sẫm) giữ sừng; tron: bản không hai xúc tu, không sừng (con có chân)."""
    i = _id()
    if tron:
        o = f'<path d="{THAN}" fill="{th}"/><clipPath id="{i}t"><path d="{THAN}"/></clipPath><g clip-path="url(#{i}t)">{fill(4, bu)}<path d="M772,444 L740,470 L700,496 L666,516 L618,540 L560,575 L560,640 L780,640 L800,430Z" fill="{bu}"/>{BUNG_NET}'
    else:
        o = fill(2, th) + fill(1, da) + fill(3, da) + fill(4, bu)
        o += f'<clipPath id="{i}b"><path d="{S[2]}"/></clipPath><g clip-path="url(#{i}b)"><path d="M772,444 L740,470 L700,496 L666,516 L630,532 L600,560 L780,640 L800,430Z" fill="{bu}"/><path d="M567,519 C600,519 642,543 672,580 L792,620 L792,760 L600,760 L634,589 C612,574 590,562 568,559 C561,548 561,530 567,519Z" fill="{da}"/></g>'
        o += f'<clipPath id="{i}t"><path d="{THAN}"/></clipPath><clipPath id="{i}x"><path clip-rule="evenodd" d="M0,0H1024V1024H0Z M567,519 C600,519 642,543 672,580 L792,620 L792,760 L600,760 L634,589 C612,574 590,562 568,559 C561,548 561,530 567,519Z"/></clipPath><g clip-path="url(#{i}x)"><g clip-path="url(#{i}t)">'
    v = ''
    if vay:
        v = ''.join(f'M{x - 14},{y} Q{x},{y + 15} {x + 14},{y} ' for k, y in enumerate(range(292, 404, 19)) for x in range(140 + (14 if k % 2 else 0), 520, 28))
        v = f'<path d="{v}" fill="none" stroke="{da}" stroke-width="3.4" stroke-linecap="round"/>'
    o += v + hoa + ('</g>' if tron else '</g></g>')
    if tron:
        o += f'<path d="{THAN}" fill="none" stroke="{NET}" stroke-width="9.5" stroke-linejoin="round"/>'
    else:
        o += f'<path d="M567,519 C561,530 561,548 568,559" fill="none" stroke="{NET}" stroke-width="6" stroke-linecap="round"/><path d="M631,532 L624,535.5" fill="none" stroke="{NET}" stroke-width="3" stroke-linecap="round"/>'
        if sung:
            o += fill(16, sung[1]) + ''.join(fill(k, sung[0]) for k in (17, 18, 19)) + f'<path fill="{NET}" fill-rule="evenodd" d="{d_ink}"/>'
        else:
            o += f'<clipPath id="{i}s"><path clip-rule="evenodd" d="M0,0H1024V1024H0Z M262,0H342V290H262Z"/></clipPath><path fill="{NET}" fill-rule="evenodd" clip-path="url(#{i}s)" d="{d_ink}"/>'
            o += f'<path d="M256,257 C284,249 316,247 346,249 L346,292 L256,292Z" fill="{th}"/><path d="M256,257 C284,249 316,247 346,249" fill="none" stroke="{NET}" stroke-width="9.5"/>'
    o += (mat(197, 441 + dy) + mat(406, 441 + dy)).replace(LUC, mat_) if mat_rieng is None else mat_rieng
    o += f'<path d="M262,500 Q290,516 318,500" fill="none" stroke="{NET}" stroke-width="5.5" stroke-linecap="round"/>' if mieng is None else mieng
    return f'<g transform="translate({-199.5 * kx},{-298 * ky}) scale({.38 * kx},{.38 * ky})">{sau}{o}{tren}</g>'


def tai(x, y, s, k=1.0, g=0):
    """Đặt hình vẽ cỡ thường (toạ độ khung 440) vào toạ độ gốc 1024 của kinh()."""
    return f'<g transform="translate({x},{y}) rotate({g}) scale({k / .38:.3f})">{s}</g>'


def vay_lung(da, x=0):
    """Vây lưng cá mập, đưa vào sau=."""
    return f'<path d="M{398 + x},290 C{410 + x},206 {470 + x},140 {566 + x},122 C{542 + x},176 {552 + x},236 {600 + x},330Z" fill="{da}" stroke="{NET}" stroke-width="9.5" stroke-linejoin="round"/>'


def ham_rang(m='#4A1016', y=500, w=74):
    """Miệng há đầy răng."""
    d_ = f'M{290 - w},{y} C{290 - w * .5:.0f},{y - 14} {290 + w * .5:.0f},{y - 14} {290 + w},{y} C{290 + w * .8:.0f},{y + 52} {290 + w * .4:.0f},{y + 66} 290,{y + 66} C{290 - w * .4:.0f},{y + 66} {290 - w * .8:.0f},{y + 52} {290 - w},{y}Z'
    i = _id(); n = 7; b = 2 * w / n
    r = ''.join(f'M{290 - w + b * k:.0f},{y - 14} L{290 - w + b * (k + .5):.0f},{y + 24} L{290 - w + b * (k + 1):.0f},{y - 14}Z M{290 - w + b * (k + .5):.0f},{y + 70} L{290 - w + b * (k + 1):.0f},{y + 36} L{290 - w + b * (k + 1.5):.0f},{y + 70}Z' for k in range(n))
    return f'<clipPath id="{i}"><path d="{d_}"/></clipPath><g clip-path="url(#{i})"><path d="{d_}" fill="{m}"/><path d="{r}" fill="#FAF6EA" stroke="{NET}" stroke-width="4"/></g><path d="{d_}" fill="none" stroke="{NET}" stroke-width="8" stroke-linejoin="round"/>'

