"""Tô màu file vector user vẽ (mau-user/rong_ran_net_den.svg: dị thú đầu cá, một path nét đen 29 mảnh) và vẽ thêm chi tiết còn thiếu.
Giữ NGUYÊN nét đen của user; chỉ thêm lớp màu và chi tiết bên dưới nét. Mảnh con (file 2026-12-26 16:36): 0 đường bao, 18 đầu, 32 mào, 22/23 vây, 26/27 mắt, 19 môi, 10 cổ, 5 và 1 hai vòng thân,
3 đuôi và xúc tu, 11 13 14 16 17 gai cạnh cổ, 4 6 7 8 9 gai trên đuôi, 12 15 vân xúc tu.   python3 -B to_di_thu.py -> di-thu-dau-ca-mau.svg/png"""
import math, pathlib, re, subprocess
import khung as K

D = pathlib.Path(__file__).parent
src = (D / 'mau-user' / 'rong_ran_net_den.svg').read_text(encoding='utf8')
d_all = re.search(r' d="([^"]*)"', src).group(1)
S = ['M' + x for x in d_all.split('M')[1:]]
VANG, DAM, SANG, KEM, VAN, NET, XANH = '#F0BE3A', '#D09A1E', '#F6D27A', '#FFF0B8', '#D8A848', '#17191F', '#3A9AD8'


def co_hinh(sub, k, bx, by):
    """Thu cả mảnh con theo hệ số k quanh gốc (bx, by)."""
    out = []
    for m in re.finditer(r'([MCLZ])([^MCLZ]*)', sub):
        cmd, nums = m.group(1), [float(v) for v in re.findall(r'-?\d+\.?\d*', m.group(2))]
        out.append(cmd + ' '.join(f'{bx + (a - bx) * k:.2f},{by + (b - by) * k:.2f}' for a, b in zip(nums[0::2], nums[1::2])))
    return ''.join(out)


# Hai gai cuối đuôi (8, 9) của user bị xóa khỏi nét đen; vẽ lại nhỏ dần trong ve(): gai 8 thu .78, gai 9 thu .58
_seg0 = re.findall(r'[MCLZ][^MCLZ]*', S[0])
def _cung_gai(p, q, h):
    """Cung phồng sang trái ảnh từ p (dưới) lên q (trên), độ phồng h: trả 2 điểm điều khiển của cubic."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    if nx > 0:
        nx, ny = -nx, -ny
    return ((p[0] + dx * .1 + nx * h * 1.33, p[1] + dy * .1 + ny * h * 1.33), (q[0] - dx * .1 + nx * h * 1.33, q[1] - dy * .1 + ny * h * 1.33))


# hai gai mới (đã chốt đường cong): gai 1 từ P0 lên P1 phồng 10, gai 2 từ P1 lên P2 phồng 6,5; nhỏ dần
_P0, _P1, _P2 = (1033.5, 850.0), (1045.0, 823.0), (1052.0, 807.0)
_c1 = _cung_gai(_P0, _P1, 10)
_c2 = _cung_gai(_P1, _P2, 6.5)
_cb = lambda c, q: f'C{c[0][0]:.2f},{c[0][1]:.2f} {c[1][0]:.2f},{c[1][1]:.2f} {q[0]:.2f},{q[1]:.2f}'
_seg0[347:356] = ['C1030.0,850.5 1035.5,850.0 1038.0,845.0 L1043.0,830.0 L1053.0,806.0 L1062.47,785.25']      # mép đuôi liền (đã chốt); gai mới vẽ chồng lên bằng gai_moi()
GAI_P = [(_P0, _c1, _P1), (_P1, _c2, _P2)]      # mép đuôi thẳng thay chỗ hai gai cũ
S[0] = ''.join(_seg0)
GAI_MOI = [co_hinh(S[8], .78, 1045, 836.5), co_hinh(S[9], .58, 1058, 805)]
S[8] = S[9] = ''
d_all = ''.join(S)


def fill(i, c, extra=''):
    return f'<path d="{S[i]}" fill="{c}" {extra}/>'


def clip(i, ten):
    return f'<clipPath id="{ten}"><path d="{S[i]}"/></clipPath>'


def cung(x, y, r=17, c=DAM, w=5):
    return f'<path d="M{x - r},{y} Q{x},{y + r * .75} {x + r},{y}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'


def vay(x0, x1, y0, y1, dx=40, dy=24, c=DAM):
    o = ''
    for k, y in enumerate(range(y0, y1, dy)):
        for x in range(x0 + (dx // 2 if k % 2 else 0), x1, dx):
            o += cung(x, y, dx * .3, c)
    return o


def vay_hang(y, xs, r=19.5, c='#B8860F', w=6.8):
    """Hàng vảy cung như con cũ (giao cuộn: M x-8 y Q x y+9 x+8 y, nét 2.8) phóng cùng tỉ lệ; r = nửa bề ngang vảy."""
    return ''.join(f'<path d="M{x - r:.1f},{y} Q{x},{y + 2.5 * r * .55:.1f} {x + r:.1f},{y}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>' for x in xs)


def ve():
    o = '<ellipse cx="590" cy="1092" rx="420" ry="20" fill="#000" opacity=".15"/>'
    o += f'<g filter="url(#nhoe)" opacity=".4"><path d="{S[0]}" fill="#FFD84A" stroke="#FFD84A" stroke-width="40" stroke-linejoin="round"/></g>'
    o += fill(0, VANG)                                              # đường bao cả con
    for i in (18, 10, 5, 1, 3):                                      # đầu, cổ, vòng trên, vòng dưới, đuôi
        o += fill(i, VANG)
    for i in (32, 11, 13, 14, 16, 17, 4, 6, 7, 8, 9):                # mào, gai cạnh cổ, gai trên đuôi: MUC2 như con cũ
        o += fill(i, DAM)
    o += fill(22, VANG) + fill(23, VANG)
    o += fill(26, XANH) + fill(27, XANH) + fill(19, '#F2A08A') + fill(20, '#F2A08A')
    o += fill(12, SANG) + fill(15, SANG)
    # vân mào và vây
    o += clip(32, 'c32') + '<g clip-path="url(#c32)"><path d="M575,260 C575,215 590,175 612,140 M605,270 C600,230 612,200 628,175" fill="none" stroke="#9A6E10" stroke-width="5" stroke-linecap="round"/></g>'
    o += clip(22, 'c22') + '<g clip-path="url(#c22)"><path d="M322,420 C345,432 362,452 372,490" fill="none" stroke="' + DAM + '" stroke-width="6" stroke-linecap="round"/></g>'
    o += clip(23, 'c23') + '<g clip-path="url(#c23)"><path d="M848,420 C825,432 808,452 798,490" fill="none" stroke="' + DAM + '" stroke-width="6" stroke-linecap="round"/></g>'
    # mắt: điểm sáng nằm đúng trong chỗ khuyết của con ngươi (nét user chừa sẵn), dưới nét đen
    o += '<circle cx="477.5" cy="402.5" r="6.8" fill="#fff"/><circle cx="696.5" cy="402.5" r="6.8" fill="#fff"/>'
    # cổ: dải bụng kem hẹp, lệch phải như con cũ (đo tỉ lệ trên ảnh con cũ: chừa dải vàng mảnh bên trái ~18%, mép phải ~75% bề ngang cổ), 3 vạch bụng là cung trũng giữa
    L = lambda y: 524 + (y - 610) * .378                       # mép trái cổ
    R = lambda y: 708 + (y - 592) * .51                        # mép phải cổ
    bl = lambda y, t: L(y) + t * (R(y) - L(y))
    band = 'M' + ' L'.join(f'{bl(y, .18):.1f},{y}' for y in range(580, 811, 10)) + ' L' + ' L'.join(f'{bl(y, .75):.1f},{y}' for y in range(810, 579, -10)) + 'Z'
    o += clip(10, 'c10') + f'<g clip-path="url(#c10)"><path d="{band}" fill="{KEM}"/>'
    for y in (645, 698, 752):
        x1, x2 = bl(y, .18) + 9, bl(y, .75) - 9
        o += f'<path d="M{x1:.0f},{y} Q{(x1 + x2) / 2:.0f},{y + 15} {x2:.0f},{y}" fill="none" stroke="{VAN}" stroke-width="6" stroke-linecap="round"/>'
    o += '</g>'
    # vảy hai vòng thân: đúng vị trí và độ thưa của con cũ (6+5 vảy vòng trên, 8+7 vảy vòng dưới)
    o += clip(5, 'c5') + '<g clip-path="url(#c5)">' + vay_hang(822, (386, 471, 550, 636, 715, 806)) + vay_hang(858, (428, 514, 593, 679, 764)) + '</g>'
    o += clip(1, 'c1') + '<g clip-path="url(#c1)">' + vay_hang(970, (286, 369, 452, 535, 618, 701, 784, 867), 19.5) + vay_hang(1015, (330, 413, 496, 579, 662, 745, 828), 19.5) + '</g>'
    # đuôi: dải bụng kem dọc mép phải + vạch bụng (như con cũ)
    # đuôi như con cũ: dải kem MẢNH, dày đều, uốn đúng theo cong của đuôi (user 2026-12-26: chê "thẳng đuột, chỗ dày chỗ nhọn")
    # Dải = vành trong sát chính đường viền ngoài đuôi (nét kem rộng 2*W bám S[3], cắt trong đuôi) nên luôn đều và cong đúng; chỉ giữ nửa phải/dưới bằng đa giác thô;
    # vạch bụng = nét đứt chạy dọc đường viền (luôn vuông góc dải); đầu dải bo tròn bằng elip.
    W = 19
    # đường dẫn thô dọc mép phải/dưới; vùng giữ lại = hợp các hình tròn bán kính 25 quanh đường dẫn (không gập ở chỗ cong, đầu dải tự bo tròn)
    kp = [(1100, 858), (1098, 880), (1080, 929), (1046, 977), (991, 1022), (936, 1050), (886, 1072), (846, 1086)]
    P = [kp[0]] + kp + [kp[-1]]
    dpl = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(10):
            u = k / 10
            dpl.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in (0, 1)))
    dpl.append(kp[-1])
    # mép trong dải = MỘT đường cong duy nhất từ A (góc nhọn đầu trên: dải chạm nét viền đuôi) tới B (dải chạm nét cong vòng thân bên trái); dải = vùng giữa đường cong và nét viền đuôi (user 2026-12-26)
    A, B = (1104, 812), (975, 1012)      # A, B luôn nằm trên tâm nét đen: A trên nét đuôi bên phải, B trên nét vòng thân (đo ở ảnh render)
    CONG = [A, (1094, 862), (1065, 935), (1014, 991), B]
    Pc = [CONG[0]] + CONG + [CONG[-1]]
    cong = []
    for i in range(1, len(Pc) - 2):
        p0, p1, p2, p3 = Pc[i - 1], Pc[i], Pc[i + 1], Pc[i + 2]
        for k in range(20):
            u = k / 20
            cong.append(tuple(.5 * (2 * p1[j] + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in (0, 1)))
    cong.append(B)
    # điểm C trên đường AB sao cho độ dài cung AC = 1/2 BC; giữ nguyên CB, thay AC bằng cung cong rất nhẹ sang trái
    _L = [0.0]
    for _i in range(1, len(cong)):
        _L.append(_L[-1] + math.hypot(cong[_i][0] - cong[_i - 1][0], cong[_i][1] - cong[_i - 1][1]))
    _ic = min(range(len(cong)), key=lambda i: abs(_L[i] - _L[-1] / 3))
    C = cong[_ic]
    _dx, _dy = C[0] - A[0], C[1] - A[1]
    _n = math.hypot(_dx, _dy)
    _nx, _ny = _dy / _n, -_dx / _n          # pháp tuyến
    if _nx > 0:
        _nx, _ny = -_nx, -_ny               # hướng sang trái ảnh
    _tx, _ty = cong[_ic + 3][0] - cong[_ic - 3][0], cong[_ic + 3][1] - cong[_ic - 3][1]      # tiếp tuyến tại C (theo CB) để nối trơn
    _tn = math.hypot(_tx, _ty); _tx, _ty = _tx / _tn, _ty / _tn
    _h = _n / 3
    _p1 = (A[0] + _dx / 3 + _nx * 12, A[1] + _dy / 3 + _ny * 12)       # lệch trái nhẹ
    _p2 = (C[0] - _tx * _h, C[1] - _ty * _h)
    _ac = [((1-t)**3*A[0] + 3*(1-t)**2*t*_p1[0] + 3*(1-t)*t*t*_p2[0] + t**3*C[0], (1-t)**3*A[1] + 3*(1-t)**2*t*_p1[1] + 3*(1-t)*t*t*_p2[1] + t**3*C[1]) for t in (i / 24 for i in range(24))]
    cong = _ac + cong[_ic:]
    globals()['ACB'] = (A, C, B, list(cong))
    vung = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in cong) + ' L930,1048 L930,1130 L1250,1130 L1250,812Z'      # phía ngoài đường cong, dừng tại B (không kéo vào khe giữa hai nét)
    # vạch bụng vuông góc đường dẫn mượt, cách đều, cắt đúng ở đường cong
    cum2 = [0]
    for (x1, y1), (x2, y2) in zip(dpl, dpl[1:]):
        cum2.append(cum2[-1] + ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5)
    vach = ''
    t = 52
    while t < cum2[-1] - 6:
        i = max(k for k in range(len(cum2) - 1) if cum2[k] <= t)
        j0, j1 = max(i - 3, 0), min(i + 4, len(dpl) - 1)
        dx, dy = dpl[j1][0] - dpl[j0][0], dpl[j1][1] - dpl[j0][1]
        n = (dx * dx + dy * dy) ** .5 or 1
        nx, ny = -dy / n, dx / n                                                         # hướng vào trong đuôi
        x, y = dpl[i]
        if x > 960:
            vach += f'<path d="M{x - nx * 16:.1f},{y - ny * 16:.1f} L{x + nx * 44:.1f},{y + ny * 44:.1f}" stroke="{VAN}" stroke-width="5" stroke-linecap="butt"/>'
        t += 34
    # thêm một vạch bụng nằm giữa A và C (đoạn đầu dải chưa có vạch)
    _ia = min(range(len(dpl)), key=lambda k: abs(dpl[k][1] - (A[1] + C[1]) / 2 - 8))
    _j0, _j1 = max(_ia - 3, 0), min(_ia + 4, len(dpl) - 1)
    _dx, _dy = dpl[_j1][0] - dpl[_j0][0], dpl[_j1][1] - dpl[_j0][1]
    _nn = (_dx * _dx + _dy * _dy) ** .5 or 1
    _x, _y = dpl[_ia]
    vach += f'<path d="M{_x + _dy / _nn * 16:.1f},{_y - _dx / _nn * 16:.1f} L{_x - _dy / _nn * 44:.1f},{_y + _dx / _nn * 44:.1f}" stroke="{VAN}" stroke-width="5" stroke-linecap="butt"/>'
    o += clip(3, 'c3') + f'<clipPath id="cdai"><path d="{vung}"/></clipPath>'
    o += f'<g clip-path="url(#c3)"><g clip-path="url(#cdai)"><path d="{S[3]}" fill="{KEM}"/>{vach}</g></g>'
    return o


def khe():
    return f'<path d="M888,1074 L919,1066" stroke="{NET}" stroke-width="3.4" stroke-linecap="round"/>'


def gai_moi():
    """Hai gai mới: đường cong đã chốt là biên NGOÀI cùng của gai (gồm cả viền đen); ruột tô màu nằm lùi vào trong biên đó.
    Vẽ TRƯỚC nét đen của user (nét đen đè lên chỗ giáp mép đuôi nên không lộ đường nối). Viền mỏng dần theo cỡ gai: 5,5 và 4."""
    o = ''
    for k, ((p, c, q), t) in enumerate(zip(GAI_P, (5.5, 4.0))):
        cung = f'M{p[0]:.2f},{p[1]:.2f} ' + _cb(c, q)
        kin = cung + f' L{q[0] + 6:.2f},{q[1]:.2f} L{p[0] + 6:.2f},{p[1]:.2f} Z'      # kéo phần tô sang phải, nằm dưới nét đen, để không hở khe ở mép đuôi
        o += f'<clipPath id="cg{k}"><path d="{kin}"/></clipPath><path d="{kin}" fill="{DAM}"/>'
        o += f'<g clip-path="url(#cg{k})"><path d="{cung}" fill="none" stroke="{NET}" stroke-width="{2 * t}"/></g>'
    return o


def xuat():
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1354 1148" width="1354" height="1148"><defs><filter id="nhoe" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter></defs>'
           f'{ve()}{gai_moi()}<path fill="{NET}" fill-rule="evenodd" d="{d_all}"/>{khe()}</svg>')
    p = D / 'di-thu-dau-ca-mau.svg'
    p.write_text(svg, encoding='utf8')
    subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--window-size=1354,1148', f'--screenshot={p.with_suffix(".png")}', f'file://{p}'], capture_output=True, timeout=60, check=True)
    return p


if __name__ == '__main__':
    print(xuat())
