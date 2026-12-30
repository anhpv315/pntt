"""Hạng B, lô 2a: 18 món binh khí, châu, hoàn, kính trên khung K8. ch. = số file data/chapters, đã mở chương gốc. Chạy: python3 hang_b1.py -> hang-b1.png"""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, dien, hao, PHU, quang_lua
from khung_moi import cat, tron

LUOI = 'M80 8 L91 28 L89 108 L71 108 L69 28 Z'      # lưỡi khung 01, chưa xoay
def nhieu(ds, s): return ''.join(G(s, f'translate({x} {y}) rotate({a} {80*k} {80*k}) scale({k})') for x, y, a, k in ds)
def vien(x, y, r, c, t):      # viên châu nhỏ rời, không đế
    return C(x, y, r, c, 0) + cat(tron(x, y, r), P(f'M{x+r*.62:.1f} {y-r:.1f} Q{x+r*.75:.1f} {y+r*.6:.1f} {x-r*.7:.1f} {y+r*.8:.1f} L{x+r} {y+r*1.3:.1f} L{x+r*1.3:.1f} {y-r} Z', t, 0)) + C(x, y, r, 'none', 3.2)
def chau(m):                  # khung 12 bỏ vệt bóng
    b = E(62, 52, 11, 8, '#fff', 0); s = K.chau(m); assert b in s
    return s.replace(b, '')

def loi(ds, hat, quang, vien_):
    """Sét mảnh: ds = (x0, y0, x1, y1, bề rộng gốc). Mỗi tia là dải gấp khúc sắc cạnh thon về ngọn, có nhánh nhỏ; lõi trắng, viền mảnh màu vien_, quầng quang."""
    r, dai_ = random.Random(hat), []
    def tia(x0, y0, x1, y1, w, nhanh=True):
        dai, g = math.hypot(x1 - x0, y1 - y0), math.atan2(y1 - y0, x1 - x0); n = max(4, round(dai / 8)); nx, ny = -math.sin(g), math.cos(g)
        q = [(x0, y0)]
        for i in range(1, n):
            k, l = (i + r.uniform(-.22, .22)) / n, (1 if i % 2 else -1) * r.uniform(.45, 1) * min(5.5, dai * .11)
            q.append((x0 + (x1-x0)*k + nx*l, y0 + (y1-y0)*k + ny*l))
        q.append((x1, y1)); rong = lambda i: w/2 * (1 - i/n)
        tr = [(a + nx*rong(i), b + ny*rong(i)) for i, (a, b) in enumerate(q)]; ph = [(a - nx*rong(i), b - ny*rong(i)) for i, (a, b) in enumerate(q)][::-1]
        dai_.append('M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in tr + ph) + ' Z')
        if nhanh and dai > 16:
            for i, dau in ((max(1, n//3), 1), (max(2, 2*n//3), -1)):
                h = g + dau*.75; tia(*q[i], q[i][0] + dai*.32*math.cos(h), q[i][1] + dai*.32*math.sin(h), w*.6, False)
    for d in ds: tia(*d)
    K_ = f'lm{hat}'; d = ' '.join(dai_)
    return (f'<filter id="{K_}" filterUnits="userSpaceOnUse" x="-30" y="-30" width="220" height="220"><feGaussianBlur stdDeviation="2.6"/></filter><path d="{d}" fill="{quang}" stroke="{quang}" stroke-width="5" filter="url(#{K_})"/>'
            f'<path d="{d}" fill="{vien_}" stroke="{vien_}" stroke-width="2.2" stroke-linejoin="miter"/><path d="{d}" fill="#fff" stroke="#fff" stroke-width=".7"/>')

def huyet_ma():
    """Khung 01. ch.815: dài vài tấc, toàn thân đỏ như máu, trong thân kiếm có một tia hắc khí không ngừng di chuyển; ch.697: huyết quang chói mắt."""
    khi = quay(cat(LUOI, L('M80 20 Q72 32 80 44 T80 66 T80 88 T80 108', '#2A0A10', 5)))
    s = K.kiem(Mau('#E03A3F', '#B01E2C', '#5B1A24')).replace(L('M80 26 L80 102'), '')
    return nho(hao(s + khi, ('#E0202C', 10, 6, .7), ('#FF9A94', 3, 2.5, .9)), .9)
def luc_hoang():
    """Khung 01. ch.339: tiểu kiếm dài một tấc màu xanh, lưu quang lấp lánh, tỏa hàn khí, khắc hai chữ cổ nhỏ "Lục hoàng". Hai ký tự vẽ nét giả."""
    s = K.kiem(Mau('#58BE8A', '#2F9467', '#CFE9D8')).replace(L('M80 26 L80 102'), '') + quay(phu(((0, 80, 78, 1.15), (3, 80, 94, 1.15)), '#F1FFF6', 2))
    return nho(hao(s, ('#7FE3C0', 10, 7, .7), ('#E2FFF5', 4, 3, 1)), .9)
def kim_kiem(kieu='A'):
    """Khung 01, bộ ba. ch.1248, 1306: từng thanh vàng dài hơn một thước; thường phóng ra cả bộ, tới 36 khẩu (ch.1120). Vẽ ba thanh, thanh giữa ở trước và lớn hơn (user 2026-12-30)."""
    k = K.kiem(Mau('#F6CB4E', '#D39C28', '#A8701C'))
    au = lambda s: hao(s, ('#FFC21F', 7, 5, .7), ('#FFF0B8', 3, 2, 1))
    ben, giua = {'A': (((-4, 14, 0, .54), (62, 80, 0, .54)), (30, 22, 0, .72)), 'B': (((-2, 22, -24, .54), (54, 78, 24, .54)), (29, 23, 0, .74)), 'C': (((6, 6, 0, .56), (64, 64, 0, .56)), (12, 12, 0, .85))}[kieu]
    return au(nhieu(ben, k)) + au(nhieu((giua,), k))
def thien_a():
    """Khung 01. ch.1021: phát đạo đạo kiếm quang vàng đậm; DB ch.1015: trùng trùng kiếm ảnh. Là cổ kiếm, chuyên khắc yêu ma (ch.994). Màu thân đồng cổ: suy luận."""
    bong = lambda a, d: f'<g opacity="{d}">' + G(quay(P(LUOI, '#F2B632', 0)), f'rotate({a} 46 114)') + '</g>'
    s = K.kiem(Mau('#D9C08A', '#A98B4E', '#7A5A2C'))
    return nho(bong(-34, .35) + bong(34, .35) + bong(-17, .6) + bong(17, .6) + hao(s, ('#E8A317', 8, 6, .75), ('#FFE9A6', 3, 2.5, 1)), .9)
def kim_nhan(kieu='A'):
    """Khung 03, cả bộ một mẫu bảy tử. ch.183, 198: tử nhận bay ra thành kim quang, kim mang. Kiểu A, C: tử nhận tím theo ý user 2026-12-30; kiểu B: vàng theo truyện."""
    k = K.nhan(Mau('#F3C64A', '#CC9526', '#8A5A1E')); kt = k if kieu == 'B' else K.nhan(Mau('#9A6BD6', '#6D43AB', '#4B3A63'))
    tu = ''.join(G(G(kt, 'scale(.26)'), f'translate({80+64*math.sin(math.radians(a))-20.8:.1f} {88-64*math.cos(math.radians(a))-20.8:.1f}) rotate({0 if kieu == "C" else a-30} 20.8 20.8)') for a in range(-105, 106, 35))
    return hao(tu, ('#FFC21F' if kieu == 'B' else '#A45CFF', 5, 4, .6), ('#FFF6DC', 2, 2, 1)) + hao(G(k, 'translate(44 66) scale(.45)'), ('#FFC21F', 5, 4, .75), ('#FFF0B8', 2, 2, 1))
def ma_long():
    """Khung 03. ch.1006: đoản nhận đỏ tươi như máu, dài chừng nửa thước, bao quanh là một đoàn huyết vụ nhàn nhạt."""
    vu = '<filter id="hv" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="11"/></filter><g filter="url(#hv)" opacity=".7">' + ''.join(C(x, y, r, '#D8323C', 0) for x, y, r in ((52, 104, 26), (104, 100, 26), (62, 60, 26), (108, 52, 26), (82, 80, 38))) + '</g>'
    return nho(vu + hao(K.nhan(Mau('#E8323A', '#A91626', '#3A1218')), ('#FF6A66', 3, 3, .8)), .92)
BAY = ('#EE4F4A', '#F78F3A', '#F7CF3C', '#5FC46B', '#3FBCC4', '#4F82E0', '#9A66D6')
def hang_ma(kieu='A'):
    """Khung 09. DB ch.1033, 1036: trượng màu thổ hoàng, dài một thước; DB ch.1066: hoàng quang chói mắt, phủ Phật quang bảy màu. Bảy màu là tia xen kẽ tỏa ra (user 2026-12-30)."""
    x, y, so, day, nhoe = 88, 50, {'A': 21, 'B': 28, 'C': 14}[kieu], {'A': .92, 'B': .5, 'C': 1.15}[kieu], {'A': .9, 'B': .5, 'C': 3.2}[kieu]
    d = lambda g, r: f'{x + r*math.sin(g):.1f} {y - r*math.cos(g):.1f}'
    b = 2*math.pi/so; tia = ''.join(P(f'M{x} {y} L{d(i*b - b*day/2, rr)} L{d(i*b + b*day/2, rr)} Z', BAY[i % 7], 0) for i in range(so) for rr in ((66 if kieu != 'B' or i % 2 else 54),))
    quang = (f'<radialGradient id="pqg{kieu}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="64"><stop offset=".45" stop-color="#fff"/><stop offset=".72" stop-color="#fff" stop-opacity=".42"/><stop offset=".88" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
             f'<mask id="pqm{kieu}" maskUnits="userSpaceOnUse" x="-20" y="-40" width="220" height="220"><rect x="-20" y="-40" width="220" height="220" fill="url(#pqg{kieu})"/></mask><filter id="pq{kieu}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{nhoe}"/></filter>'
             f'<g mask="url(#pqm{kieu})"><g filter="url(#pq{kieu})">{tia}</g></g>')
    return nho(quang + hao(K.truong(Mau('#D9A441', '#B07C2A', '#F7DE96')), ('#FFE08A', 4, 3, 1)), .82)
def ma_tuy_toan(kieu='A'):
    """Tinh thạch, không phải cái dùi. ch.843: đen như mực, như tinh thạch, lớn bằng ngón cái, long lanh, đen trong suốt; ch.920: hai khỏa, tản hắc khí nhàn nhạt. Khối tròn theo ý user 2026-12-30."""
    def giac(x, y, r):   # viên tròn cắt giác, nhìn từ trên
        q = lambda n, rr, lech=0: [(x + rr*math.sin(math.radians(360/n*i + lech)), y - rr*math.cos(math.radians(360/n*i + lech))) for i in range(n)]
        ng, tr = q(16, r), q(8, r*.55, 22.5); ds = lambda *v: 'M' + ' L'.join(f'{a:.1f} {b:.1f}' for a, b in v) + ' Z'
        s = C(x, y, r, '#343748', 0)
        for i in range(8):
            sang = math.cos(math.radians(45*i + 45)); s += P(ds(ng[2*i], ng[2*i+1], ng[(2*i+2) % 16], tr[i]), '#6A6F8C' if sang > .5 else '#4A4E64' if sang > -.3 else '#262936', 1.4)
            s += P(ds(ng[2*i], tr[i], tr[i-1]), '#565B75' if sang > .3 else '#2F3242', 1.4)
        return s + P(ds(*tr), '#7A80A0', 1.8) + P(ds(tr[1], tr[2], tr[3], tr[4], tr[5]), '#5A5F7A', 0) + P(ds(*tr), 'none', 1.8) + C(x, y, r, 'none', 3.4)
    def cau(x, y, r):    # viên tròn trong, tối dần ra mép
        i = f'mt{int(x)}'
        return (f'<radialGradient id="{i}" cx=".4" cy=".36" r=".7"><stop offset="0" stop-color="#8D93B4"/><stop offset=".45" stop-color="#4A4E66"/><stop offset="1" stop-color="#171922"/></radialGradient>' + C(x, y, r, f'url(#{i})', 3.4))
    def soi(x, y, r):    # viên tròn, vài mặt vỡ lớn
        t = lambda *v: 'M' + ' L'.join(f'{x+a*r:.1f} {y+b*r:.1f}' for a, b in v) + ' Z'
        return C(x, y, r, '#474B5E', 0) + cat(tron(x, y, r), P(t((-1.1, -.2), (-.3, -.35), (.15, -1.1), (-1.1, -1.1)), '#6E7490', 1.6) + P(t((-.3, -.35), (.45, .05), (1.1, -.5), (.15, -1.1)), '#5A5F78', 1.6) + P(t((.45, .05), (.1, .6), (.3, 1.1), (1.1, 1.1), (1.1, -.5)), '#262936', 1.6) + P(t((-1.1, -.2), (-.3, -.35), (.45, .05), (.1, .6)), '#3B3F51', 1.6)) + C(x, y, r, 'none', 3.4)
    f = {'A': giac, 'B': cau, 'C': soi}[kieu]
    return hao(f(60, 66, 40), ('#3A3F55', 8, 6, .7)) + hao(f(116, 112, 29), ('#3A3F55', 7, 5, .7))
def loi_hoa_cung(kieu='A'):
    """Khung 11. DB ch.1063: tiểu cung có xích diễm bao quanh; ch.1011: hồng quang đại thịnh, gắn tiễn kim lôi trúc, thân tiễn ánh chớp lóe. Luyện từ gân cốt Xích Hỏa Giao."""
    s = K.cung(Mau('#E2483B', '#B02A28', '#F2C14A'))
    ds = {'A': ((66, 108, 104, 70, 2.6), (84, 124, 118, 88, 2.6), (126, 64, 140, 34, 2.2)), 'B': ((112, 62, 88, 40, 2.4), (134, 78, 152, 100, 2.4), (100, 112, 126, 126, 2.4), (74, 100, 52, 88, 2.2)), 'C': ((60, 112, 84, 88, 2.4), (104, 104, 128, 80, 2.4), (112, 46, 134, 28, 2.2))}[kieu]
    return nho(hao(s, ('#FF3B30', 10, 6, .65), ('#FFB057', 4, 3, 1)) + loi(ds, 31, '#FFD84A', '#A86A00'), .86)
def tuyet_tinh():
    """Khung 12. ch.858: viên châu trong suốt như tuyết; hàn vụ trắng; ch.930 (DB): trắng bạch."""
    mu = '<filter id="tt" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter><g filter="url(#tt)" opacity=".6">' + ''.join(E(x, y, a, b, '#CFE8F7', 0) for x, y, a, b in ((38, 112, 34, 14), (122, 116, 34, 14), (80, 138, 58, 13))) + '</g>'
    return nho(mu + hao(chau(Mau('#F4FAFE', '#CFE3F1', '#A9C6DB')), ('#9FD4F5', 10, 7, .8), ('#FFFFFF', 4, 3, 1)), .9)
def diet_tien(kieu='A'):
    """ch.1180: viên cầu đỏ đậm; ch.1228: hai khối cầu một đỏ một đen, mặt ngoài ẩn hiện tia quang mang chớp động. Khung 12 bỏ đế vì là viên ném, hai viên."""
    def cau(x, y, r, c, t, sang, vien_, hat):
        d = lambda g, k: (x + r*k*math.sin(g), y - r*k*math.cos(g))
        s = hao(vien(x, y, r, c, t), (sang, 7, 5, .7))
        trong = [(*d(g, .82), *d(g + 1.5, .5), 2.3) for g in (.3, 2.4, 4.5)]
        ngoai = [(*d(g, 1.14), *d(g + .12, 1.5), 2.3) for g in ((5.2, 0, 3.9, 3.0) if x < 80 else (1.0, 1.9, 2.8, 3.7))]
        return s + loi({'A': trong, 'B': ngoai, 'C': trong[:2] + ngoai[::2]}[kieu], hat, sang, vien_)
    return nho(cau(58, 62, 35, '#B8232F', '#861523', '#FF5A4E', '#7A0E1C', 5) + cau(110, 110, 30, '#3B3D49', '#22232C', '#7A82B8', '#2B2F55', 9), .94)
def thien_loi_tu(kieu='A'):
    """ch.162: hạt châu màu lam bé như viên thuốc, ngưng luyện từ lôi điện. Vẽ ba hạt rời; sét mảnh, cách hạt một khoảng (user 2026-12-30)."""
    ds = ((56, 90, 24), (112, 50, 17), (114, 116, 19))
    if kieu == 'A': t = [(x + (r+6)*math.sin(g), y - (r+6)*math.cos(g), x + (r+k)*math.sin(g+.1), y - (r+k)*math.cos(g+.1), 2.2) for (x, y, r), gs, k in zip(ds, ((5.6, 4.5, 3.5, .1), (.2, 1.5), (1.4, 2.6)), (27, 23, 23)) for g in gs]
    elif kieu == 'B': t = [(80, 73, 96, 58, 2.4), (83, 98, 93, 108, 2.4), (113, 72, 114, 92, 2.4), (30, 74, 18, 54, 2.2), (34, 114, 22, 134, 2.2)]
    else: t = [(x + (r+7)*math.sin(g), y - (r+7)*math.cos(g), x + (r+7)*math.sin(g+1.3), y - (r+7)*math.cos(g+1.3), 2.2) for (x, y, r), gs in zip(ds, ((3.6, 5.6), (.1, 5.0), (1.2, 3.0))) for g in gs]
    return hao(''.join(vien(*d, '#3F86E0', '#2A60B4') for d in ds), ('#4C9BFF', 4, 4, .55)) + loi(t, 17, '#4C9BFF', '#2456C8')
def van_lung():
    """ch.1278: vô số tiểu ngọc châu nhiều màu, bề mặt mang ngân khoa văn (phù văn bạc)."""
    ds = ((80, 82, 25, '#5DBB8C', '#3A926A'), (36, 58, 17, '#E58B8B', '#BE6266'), (76, 32, 16, '#EBC25A', '#C2952F'), (122, 54, 18, '#6C9EDC', '#4676B4'), (126, 108, 17, '#A983D0', '#7F5BA8'), (84, 134, 15, '#E79A56', '#BC7232'), (36, 110, 18, '#66C3C9', '#3F969D'))
    return hao(''.join(vien(*d) for d in ds) + ''.join(phu(((i % 4, x, y, r/11),), '#F2F6FC', 2) for i, (x, y, r, _, _) in enumerate(ds)), ('#D9E2EE', 7, 5, .9))
def thien_thi():
    """Khung 12. ch.884, 885: kim châu, viên châu vàng; thoạt nhìn tầm thường (DB ch.885) nên aura rất nhẹ."""
    return nho(hao(chau(Mau('#E3B645', '#B98A26', '#6B5638')), ('#E9D08A', 5, 5, .6)), .92)
def nguy_ma():
    """Khung 12. Truyện không tả hình; ch.1768: luyện từ ma hạch Cổ Ma, chứa chân ma khí. Màu tím đen và hắc khí: suy luận."""
    return nho(hao(chau(Mau('#54446E', '#372A4C', '#2B2733')), ('#2E2440', 10, 7, .7), ('#8C6CC0', 3, 3, .8)), .9)
def ngu_hanh(kieu='A'):
    """Khung 14, năm vòng. ch.479: năm vòng đồng khóa cổ và tay chân; ch.491: hiện trong ánh sáng ngũ sắc; ch.545: hợp thành cự hoàn nhiều màu. Mỗi vòng một màu ngũ hành (user 2026-12-30)."""
    r1, r2, ban = (24, 15.5, 43) if kieu != 'C' else (29, 21, 37)
    ring = f'M0 -{r1} a{r1} {r1} 0 1 1 -.1 0 Z M0 -{r2} a{r2} {r2} 0 1 0 .1 0 Z'
    mau, s = (('#F2C53D', '#C4921E'), ('#4FB35A', '#2F8540'), ('#4585DE', '#2A5CAE'), ('#E24B38', '#AE2B22'), ('#A87642', '#7B5228')), ''   # kim, mộc, thủy, hỏa, thổ
    ve = lambda c, t: f'<path d="{ring}" fill="{c}" fill-rule="evenodd"/>' + (f'<path d="M0 {r1} A{r1} {r1} 0 0 0 {r1*.87:.1f} -{r1/2} L{r2*.87:.1f} -{r2/2} A{r2} {r2} 0 0 1 0 {r2} Z" fill="{t}"/>' if kieu != 'B' else '') + f'<path d="{ring}" fill="none" stroke="{NET}" stroke-width="3.2"/>'
    vt = [(80 + ban*math.sin(math.radians(72*i)), 84 - ban*math.cos(math.radians(72*i))) for i in range(5)]
    dat = lambda i: G(ve(*mau[i]), f'translate({vt[i][0]:.1f} {vt[i][1]:.1f})')
    if kieu != 'C': s = ''.join(hao(dat(i), (mau[i][0], 6, 4, .75)) for i in range(5)) + ''.join(dat(i) for i in range(5))   # aura nằm dưới mọi vòng
    if kieu == 'C':      # năm vòng móc nhau: vẽ lại nửa vòng đầu đè lên vòng cuối
        s = ''.join(hao(dat(i), (mau[i][0], 5, 4, .5)) for i in range(5)) + ''.join(dat(i) for i in range(5))
        x, y = [(vt[0][k] + vt[4][k])/2 for k in (0, 1)]; ux, uy = x - 80, y - 84; n = math.hypot(ux, uy); x, y = x + ux/n*14, y + uy/n*14
        s += cat(tron(x, y, 14), dat(0))
    return s
def luong_nghi(kieu='A'):
    """Khung 13, một cặp. ch.443, 705: Âm Dương hoàn do Huyền Cốt luyện, Hàn Lập giữ chiếc nhẫn đen; ch.978: trên nhẫn có ký hiệu chớp động. Dương hoàn trắng theo user 2026-12-30."""
    import re
    def nhan(c, t, chu, s1, s2):
        s = K.hoan(Mau(c, t, '#ZZZZZZ')); s = re.sub(r'<path d="[^"]*" fill="none" stroke="#ZZZZZZ"[^>]*/>', '', s); assert 'ZZ' not in s
        ph = phu(((0, 34, 104, 1.5), (2, 57, 115, 1.6), (1, 81, 118, 1.6), (3, 105, 115, 1.5)), chu, 2.6)
        return s.replace('#EFE9DC', '#FBF8F1') + ph, ((s1, 11, 7, .8), (s2, 4, 4, .9))
    den, trang = nhan('#4A4D59', '#2C2E38', '#D3D9EA', '#3C4054', '#A9B1CC'), nhan('#F7F5EE', '#D5D3CC', '#6B6E7A', '#E8D9A0', '#FFFFFF')
    vt = {'A': ('translate(-4 2) scale(.62)', 'translate(66 58) scale(.62)'), 'B': ('translate(-2 40) rotate(-14 40 40) scale(.52)', 'translate(80 40) rotate(14 40 40) scale(.52)'), 'C': ('translate(32 -2) scale(.6)', 'translate(32 66) scale(.6)')}[kieu]
    return ''.join(G(hao(s, *a), t) for (s, a), t in zip((den, trang), vt))
def thanh_ngung():
    """Khung 16. ch.266: tấm gương nhỏ, hào quang mênh mông; ch.200: thanh quang của kính vây khốn ngân kiếm. Vành bát quái là của khung."""
    s = K.kinh(Mau('#BFEDE2', '#6FBFB0', '#4E9C8C')).replace(L('M54 72 Q60 54 78 48', '#fff', 6), '')
    return nho(hao(s, ('#3FD0B8', 10, 7, .7), ('#D6FFF6', 4, 3, 1)), .84)

DS = [('01 Phi kiếm', K.kiem, 'Huyết Ma Kiếm', huyet_ma), ('01 Phi kiếm', K.kiem, 'Lục Hoàng Kiếm', luc_hoang), ('01 Phi kiếm', K.kiem, 'Kim Sắc Tiểu Kiếm', kim_kiem), ('01 Phi kiếm', K.kiem, 'Thiên A thần kiếm', thien_a),
      ('03 Phi đao / nhận', K.nhan, 'Kim nhận', kim_nhan), ('03 Phi đao / nhận', K.nhan, 'Ma Long Nhận (phỏng chế)', ma_long), ('09 Trượng', K.truong, 'Hàng Ma Trượng', hang_ma), ('41 Khối ngọc / kim', KM.khoi, 'Ma Tủy Toản', ma_tuy_toan),
      ('11 Cung tiễn', K.cung, 'Lôi Hỏa Cung', loi_hoa_cung), ('12 Châu', K.chau, 'Tuyết Tinh Châu', tuyet_tinh), ('12 Châu', K.chau, 'Diệt Tiên Châu', diet_tien), ('12 Châu', K.chau, 'Thiên lôi tử', thien_loi_tu),
      ('12 Châu', K.chau, 'Vạn Lung Châu', van_lung), ('12 Châu', K.chau, 'Thiên Thi Châu', thien_thi), ('12 Châu', K.chau, 'Ngụy Ma Châu', nguy_ma), ('14 Vòng / trạc', K.vong_tay, 'Ngũ Hành Hoàn', ngu_hanh),
      ('13 Hoàn (nhẫn)', K.hoan, 'Lưỡng Nghi Hoàn', luong_nghi), ('16 Kính', K.kinh, 'Thanh Ngưng Kính', thanh_ngung)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-b1', G(''.join(o(10 + i % 6 * 192, 10 + i // 6 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(1170*k), round(634*k))
