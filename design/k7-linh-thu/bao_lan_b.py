"""Báo Lân Thú dáng B (user chọn 2026-12-24): đẹp bằng khối, tỉ lệ, đường nét; không thêm chi tiết, không sáng tối.
-> bao-lan-b.svg/png, đặt cạnh Mặc Giao A để so."""
import subprocess

import ve_lua_chon as t
from bo_thu import kin
from net import NET, But, doi

VANG, KEM, NAU, BAC, DOM = '#F2BC38', '#FBE7B2', '#5E4224', '#DDE3EA', '#A87A38'


def dau(b):
    """Cùng khuôn đầu, mắt, sừng với Mặc Giao A. Tâm (0,0)."""
    b = But(b.ten + 'h', b.vien, round(NET / .42, 2))
    s = doi(b.p('M92 335L142 362C152 330 186 290 188 230C188 205 172 196 164 208C156 230 156 262 140 280C134 268 136 254 124 252C108 252 114 280 112 292Z', BAC)
            + b.p('M118 366C140 322 182 304 210 314C238 326 236 396 184 444Z', VANG) + b.p('M150 372C164 348 184 338 198 342C212 350 208 384 182 414Z', KEM, 0))
    s += b.p(kin(304, [(104, 304, 178, 356, 184, 446), (190, 458, 206, 466, 232, 468), (216, 480, 204, 490, 198, 502), (208, 514, 220, 522, 238, 526), (216, 540, 194, 546, 176, 556), (146, 622, 84, 657, 0, 657)]), VANG)
    s += b.p(kin(540, [(44, 528, 90, 556, 88, 598), (84, 636, 40, 652.5, 0, 652.5)]), KEM, 0)
    s += b.p('M0 322C13 322 16 336 13 354C10 372 5 384 0 392C-5 384-10 372-13 354C-16 336-13 322 0 322Z', NAU, 0) + doi(b.p('M50 330C63 332 64 346 57 360C51 371 43 378 35 382C33 370 34 358 37 347C40 336 43 329 50 330Z', NAU, 0))
    s += doi(b.p('M42 508C54 456 116 446 146 482C136 534 74 548 42 508Z', BAC, 7)) + ''.join(b.e(x, 494, 11, 30, '#17191F', 0) + b.e(x + 10, 480, 9, 9, '#FFF', 0) for x in (-94, 94)) + doi(b.n_('M34 492C54 444 116 430 154 470', 12))
    s += b.p('M0 552C16 552 25 557 23 567C20 580 8 587 0 587C-8 587-20 580-23 567C-25 557-16 552 0 552Z', NAU, 0)
    s += doi(b.p('M19 612L27 634L38 607Z', '#FFF', 5)) + b.n_('M0 587L0 606M-46 602Q-22 624 0 606Q22 624 46 602', 8)
    s += doi(b.n_('M104 580Q166 562 234 560M102 602Q160 598 226 612', 6))
    return t.dat(0, -205, .42, s)


def bao_b():
    """Khối: thân bầu dài 250, dày ~120; chân rộng ~34, lộ ~65. Nhìn chếch từ phía trước, đầu bên trái:
    hai chân bên kia cùng lệch về phía đầu (trái) và cao hơn 8."""
    b = But('u', '#2A2E33', NET)
    van = lambda *ds: ''.join(b.p(q, DOM, 0) for q in ds)
    d = 'M130-136C178-118 210-146 196-194C184-232 152-248 168-290C172-300 179-307 187-312'
    # đuôi: một đường cong lớn, ngọn nâu liền thân đuôi
    s = b.n_(d, 32) + b.n_(d, 24.8, VANG) + b.n_(d, 24.8, NAU, 'pathLength="100" stroke-dasharray="0 80 20 0"')
    # chân bên kia: cùng một hình, dời ngang
    xa = b.p('M-14-96C-17-74-18-54-18-38C-18-28-23-22-23-13C-23-5-18-2-12-2L11-2C17-2 21-6 21-13C21-22 17-28 17-38C17-54 20-70 26-96Z', VANG) + van('M-16-54Q-4-54 4-48Q-5-45-16-45Z', 'M-16-38Q-5-38 2-33Q-6-30-17-29Z')
    s += t.dat(-78, 0, 1, xa) + t.dat(83, 0, 1, xa)
    # thân bầu + hai chân gần: một nét liền
    s += b.p('M-96-160C-118-136-116-98-99-78C-91-69-81-64-71-60C-68-50-66-40-66-30C-66-20-71-14-71-5C-71 3-66 6-60 6L-37 6C-31 6-26 2-26-6C-26-15-31-20-31-30C-31-41-29-51-24-60C10-51 52-53 88-66C93-54 96-42 96-30C96-20 90-14 90-5C90 3 95 6 101 6L124 6C130 6 135 2 135-6C135-15 130-20 130-30C130-46 145-62 152-86C161-128 141-176 92-181C52-185 20-175-16-179C-50-186-82-186-96-160Z', VANG)
    s += b.p('M-108-165C-112-145-114-128-124-112C-115-109-108-109-102-111C-102-101-104-93-108-83C-97-86-88-91-82-98C-78-84-70-74-60-65C-50-74-43-84-39-98C-33-91-24-86-13-83C-17-93-19-101-19-111C-13-109-6-109 3-112C-7-128-9-145-12-165Z', KEM)
    s += b.n_('M88-66C72-86 78-118 106-126M-24-60C-20-67-19-72-20-78', NET)
    # đốm nhạt rải khắp thân, chân, đuôi (user chốt 2026-12-24)
    s += ''.join(f'<g transform="translate({x},{y}) rotate({g})">' + b.e(0, 0, r * 1.05, r * .58, DOM, 0) + '</g>' for x, y, r, g in ((x, y, r, 65 if x > 160 else 12 + (x + 100) * .12 if y < -60 else 50) for x, y, r in (
        (52, -160, 8), (106, -156, 7.5), (24, -135, 7.5), (78, -137, 8), (136, -127, 7), (48, -110, 8), (116, -104, 7.5), (16, -87, 7), (60, -84, 7),
        (180, -132, 6), (197, -170, 6), (180, -218, 6))))
    s += van('M-67-52Q-52-52-43-46Q-54-43-65-43Z', 'M-64-36Q-52-36-44-31Q-53-28-64-27Z', 'M148-84Q130-84 119-77Q132-73 143-73Z', 'M137-60Q122-60 112-54Q123-50 132-50Z', 'M129-40Q116-40 108-35Q117-31 128-31Z')
    return t.bong(142, 10) + t.dat(-26, 0, 1, s + t.dat(-56, -222, 1.02, dau(b)))


def main():
    W, H, o = 440, 480, ''
    for i, (nhan, ve) in enumerate((('Báo Lân Thú', bao_b), ('Mặc Giao', t.giao_cuon))):
        o += f'<rect x="{W * i + 8}" y="8" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * i + W / 2},402)">{ve()}</g><text x="{W * i + W / 2}" y="454" font-size="22" font-weight="700" fill="#15302A">{nhan}</text>'
    svg = t.D / 'bao-lan-b.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W * 2}" height="{H}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2', '--timeout=4000', f'--window-size={W * 2},{H}', f'--screenshot={t.D / "bao-lan-b.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == '__main__':
    main()
