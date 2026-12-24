"""Báo Lân Thú vòng 2: nét tròn liền như Mặc Giao A (đầu tròn, không góc gãy, chân thuôn liền bàn) -> bao-lan.svg/png."""
import subprocess

import ve_lua_chon as t
from bo_thu import kin
from net import But, cong, doi

VANG, SAM, KEM, NAU, BAC, BAC2 = '#F2BC38', '#D59A28', '#FBE7B2', '#6B4A24', '#DDE3EA', '#A9B4C2'


def dom(b, *ds):
    return ''.join(f'<g transform="translate({x},{y}) rotate({g})">' + b.e(0, 0, 8.5 * k, 6 * k, NAU, 0) + '</g>' for x, y, g, k in ds)


def dau(b, sung=1, lim=False):
    """Đầu tròn cùng khuôn Mặc Giao, tâm (0,0), rộng ~156."""
    if sung == 1:       # cong vút, ngọn tròn
        s = doi(b.p('M24-52C20-78 30-104 56-118C62-121 67-116 65-110C59-92 60-74 60-50Z', BAC) + b.n_('M33-76Q45-72 57-76M43-96Q51-92 60-95', 2.8, BAC2))
    elif sung == 2:     # có nhánh như sừng giao
        s = doi(b.p('M22-52C20-76 24-98 40-116C45-121 51-118 50-111C48-102 47-94 49-88C54-90 60-96 66-102C71-106 76-102 75-96C72-80 62-68 60-48Z', BAC) + b.n_('M36-62C34-78 36-92 42-104', 2.8, BAC2))
    else:               # sừng non
        s = doi(b.p('M26-52C24-68 28-82 40-90C45-93 50-90 51-85C54-72 55-62 55-48Z', BAC))
    s += doi(b.e(66, -42, 24, 25, VANG) + b.e(67, -43, 13, 14, KEM, 0))
    s += b.p(kin(-66, [(46, -66, 79, -40, 80, 2), (81, 50, 50, 72, 0, 72)]), VANG)
    s += b.p(kin(20, [(18, 12, 46, 20, 46, 42), (46, 60, 24, 69.5, 0, 69.5)]), KEM, 0)
    s += b.p('M0-59C7-59 8-52 6-43C4-34 2-29 0-26C-2-29-4-34-6-43C-8-52-7-59 0-59Z', NAU, 0) + doi(b.p('M24-56C30-55 31-49 28-43C25-37 21-34 18-33C17-38 17-43 18-48C19-53 20-57 24-56Z', NAU, 0) + b.n_('M72 14Q64 13 58 15M69 30Q62 28 56 29', 5, NAU))
    if lim:
        s += doi(b.p('M17 1C28-7 46-7 59-1C54 14 27 16 17 1Z', BAC, 3) + b.e(38, 3, 4.6, 7.5, '#17191F', 0) + b.e(42, 0, 2.6, 2.6, '#FFF', 0) + b.n_('M13 0Q38-13 63-3', 5))
    else:
        s += doi(b.p('M17 1C22-21 48-25 61-10C57 12 31 18 17 1Z', BAC, 3)) + ''.join(b.e(x, -5, 4.8, 12.5, '#17191F', 0) + b.e(x + 4, -11, 3.8, 3.8, '#FFF', 0) for x in (-39, 39)) + doi(b.n_('M14-6C22-26 48-32 64-15', 5))
    s += b.p('M0 25C7 25 11 28 10 32C9 37 4 40 0 40C-4 40-9 37-10 32C-11 28-7 25 0 25Z', '#7A3B36', 3)
    return s + doi(b.p('M10 52l4 10l5-12z', '#FFF', 2.2)) + b.n_('M0 40V48M-19 49Q-9 56 0 48Q9 56 19 49', 3.2)


def duoi(b, P, x, y, g, k=1):
    """Đuôi thuôn đều, chỏm tròn mềm một nét."""
    return b.p(t.dai(cong(P), 1, -1), VANG) + f'<g transform="translate({x},{y}) rotate({g}) scale({k})">' + b.p('M-11 6C-24-8-24-32-4-54C-1-57 3-56 4-52C8-40 24-30 20-8C18 6 4 14-11 6Z', NAU) + '</g>'


def chan(b, x, y, f=VANG, r=18, nga=0):
    """Chân thuôn liền bàn: phình ở vai, thon cổ chân, bàn tròn, không chia ngón."""
    return b.p(f'M{x - r - 5 + nga} {y}C{x - r - 1} {y * .55:.0f} {x - r + 3} -40 {x - r + 1} -24C{x - r - 9} -18 {x - r - 7} 6 {x - 6} 6L{x + 5} 6C{x + r + 5} 6 {x + r + 6} -14 {x + r - 1} -24C{x + r - 2} -40 {x + r + 1} {y * .55:.0f} {x + r + 5 + nga} {y}', f)


def ngoi():
    b = But('p', '#2A2E33', 3.6)
    s = duoi(b, [(40, -24, 14), (110, -20, 14), (156, -52, 13.5), (154, -104, 13), (140, -146, 12)], 140, -146, 4)
    s += b.p(kin(-180, [(44, -180, 52, -150, 62, -122), (78, -96, 100, -70, 100, -36), (100, -8, 70, 0, 0, 0)]), VANG)
    s += doi(dom(b, (70, -92, 40, .9), (84, -66, 60, 1.05), (64, -58, 20, .8)) + b.e(72, -10, 33, 17, VANG))
    s += b.p('M-46-110C-44-70-42-50-42-28C-52-20-50 6-28 6L-18 6C-6 6 0-2 0-12C0-2 6 6 18 6L28 6C50 6 52-20 42-28C42-50 44-70 46-110Z', VANG, 0)
    s += b.n_('M-46-104C-44-70-42-50-42-28C-52-20-50 6-28 6L-18 6C-6 6 0-2 0-12L0-66M0-12C0-2 6 6 18 6L28 6C50 6 52-20 42-28C42-50 44-70 46-104', 3.6)
    s += b.p(kin(-170, [(30, -170, 46, -160, 45, -130), (44, -100, 22, -78, 0, -78)]), KEM, 0)
    return t.bong(122) + t.dat(-14, 0, 1, s + t.dat(0, -222, 1.06, dau(b, 1)))


def dung():
    b = But('q', '#2A2E33', 3.6)
    s = duoi(b, [(118, -128, 14), (164, -132, 14), (184, -172, 13.5), (166, -214, 13), (168, -252, 12)], 168, -252, 6)
    s += chan(b, -22, -90, SAM, 17) + chan(b, 84, -90, SAM, 17)
    # thân và hai chân gần liền một nét
    s += b.p('M-98-150C-100-112-86-90-84-60C-83-46-82-34-84-24C-94-16-92 6-74 6L-56 6C-38 6-38-14-46-24C-47-40-44-56-36-70C0-60 50-58 94-66C102-52 106-40 104-24C94-14 96 6 114 6L132 6C152 6 152-16 142-24C142-50 154-80 154-114C152-166 96-170 40-174C-10-178-72-188-98-150Z', VANG)
    s += b.n_('M94-66C80-86 84-110 104-118', 3.6)
    s += dom(b, (30, -148, 10, 1.1), (62, -148, 0, 1), (96, -146, 10, 1.1), (44, -118, 0, 1.1), (76, -120, 0, .9), (14, -108, 0, .9), (128, -122, 40, 1), (118, -92, 20, 1))
    s += b.p('M-94-140C-92-106-76-92-54-92C-32-92-14-108-10-140Z', KEM, 0)
    return t.bong(140, 24) + s + t.dat(-60, -208, 1.02, dau(b, 2))


def nam():
    b = But('r', '#2A2E33', 3.6)
    s = b.p('M-110-30C-116-90-70-128 0-130C80-134 162-108 164-52C165-14 140 2 100 2L-80 2C-100 2-108-10-110-30Z', VANG)
    s += b.p('M70 2C40-20 48-80 100-84C146-86 160-40 146-8C142 0 134 2 124 2Z', VANG, 0) + b.n_('M58-22C52-56 72-84 102-84C126-84 142-70 148-50', 3.6)
    s += dom(b, (62, -112, 10, 1.1), (96, -108, 15, 1.1), (130, -90, 40, 1), (92, -62, 10, 1), (118, -58, 20, 1), (104, -38, 0, .9))
    # đuôi vòng ra trước thân
    s += b.p('M164-52C168-6 146 10 106 12L34 9L34-19C70-13 108-12 134-24Z', VANG, 0) + b.n_('M164-52C168-6 146 10 106 12L34 9M34-19C70-13 108-12 134-24', 3.6)
    s += '<g transform="translate(38,-5) rotate(-94)">' + b.p('M-14 6C-24-8-24-32-4-54C-1-57 3-56 4-52C8-40 24-30 20-8C18 6 4 14-14 6Z', NAU) + '</g>'
    s += ''.join(b.p(f'M{x - 25}-20C{x - 25}-44 {x - 14}-56 {x}-56C{x + 14}-56 {x + 25}-44 {x + 25}-20C{x + 25} 0 {x + 14} 6 {x} 6C{x - 14} 6 {x - 25} 0 {x - 25}-20Z', VANG) for x in (-96, -40))
    return t.bong(150, 18) + t.dat(-12, 0, 1, s + t.dat(-64, -112, 1.1, dau(b, 0, True)))


def main():
    W, H, o = 440, 480, ''
    for i, (nhan, ve) in enumerate((('Báo Lân Thú A. Ngồi', ngoi), ('Báo Lân Thú B. Đứng', dung), ('Báo Lân Thú C. Nằm lười', nam), ('Mặc Giao A (đã chọn)', t.giao_cuon))):
        o += f'<rect x="{W * i + 8}" y="8" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * i + W / 2},402)">{ve()}</g><text x="{W * i + W / 2}" y="454" font-size="22" font-weight="700" fill="#15302A">{nhan}</text>'
    svg = t.D / 'bao-lan.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * 4}" height="{H}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1.15', '--timeout=4000', f'--window-size={W * 4},{H}', f'--screenshot={t.D / "bao-lan.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == '__main__':
    main()
