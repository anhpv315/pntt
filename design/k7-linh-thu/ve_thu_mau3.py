"""B2 lần 3: giữ dáng của lần 2, đơn giản hơn, dễ thương vừa phải (user 2026-12-24): mảng phẳng + 1 mảng tối, ít chi tiết -> thu-mau3.svg/png."""
import math
import pathlib
import subprocess
import tempfile
from net import But, cong, deu, doi, gap, long_

D = pathlib.Path(__file__).parent
V = '#2A2E33'


def bong(rx):
    return f'<ellipse rx="{rx}" ry="13" fill="#808080" opacity=".28"/>'


def mat(b, x, y, rx, ry, mau, ngoai='#1E2127'):
    """Mắt: tròng màu, con ngươi, 1 đốm sáng."""
    return b.e(x, y, rx, ry, mau, 3) + b.e(x, y + 1, rx * .42, ry * .55, ngoai, 0) + b.e(x + rx * .32, y - ry * .38, rx * .26, ry * .26, '#FFF', 0)


def phe_kim_trung():
    b = But('a', V, 3.6)
    canh = lambda g, L, h, m: f'<g transform="translate(66,-128) rotate({g})">' + b.p(f'M0 0C{L * .3:.0f} {-h} {L * .8:.0f} {-h} {L} {-h * .15:.0f}C{L * .8:.0f} {h * .5:.0f} {L * .35:.0f} {h * .6:.0f} 0 0Z', m) + b.n_(f'M{L * .4:.0f} -2L{L * .82:.0f} {-h * .2:.0f}', 3, '#FFFFFF') + '</g>'
    canh_ = doi(canh(-50, 184, 40, '#FFF1C2') + canh(-18, 142, 38, '#FFE59A'))
    bung = b.p('M-56-110C-66-190-38-228 0-228C38-228 66-190 56-110Z', '#8A5F1E')
    mai = doi(b.p('M22-104C10-190 22-262 52-296C66-304 78-296 82-284C116-262 134-236 138-204C134-150 108-112 72-94C52-88 34-94 22-104Z', '#F7C93F')
              + b.p('M82-284C116-262 134-236 138-204C134-150 108-112 72-94C102-150 106-220 82-284Z', '#D99A22', 0)
              + ''.join(b.p(d, '#B87A1A', 0) for d in ('M48-250q14-6 18 8q0 18-12 22q-12-10-6-30z', 'M44-190q16-4 20 12q-2 20-18 18q-10-12-2-30z', 'M112-204q12 0 12 16q-6 12-16 8z'))
              + b.p('M22-104C10-190 22-262 52-296C66-304 78-296 82-284C116-262 134-236 138-204C134-150 108-112 72-94C52-88 34-94 22-104Z', 'none'))
    def chan1(a, g, c, r, f):
        m = ((g[0] * .45 + c[0] * .55), (g[1] * .45 + c[1] * .55))
        return b.p(gap(a, g, c, r), f) + b.dot(m, c, r * .5, .6, '#6B4614', 0, 3)
    chan = doi(chan1((50, -92), (122, -88), (156, -22), 11, '#D99A22') + chan1((44, -72), (98, -56), (108, 4), 12, '#EDB533'))
    dau = b.p('M-70-104C-70-142-40-160 0-160C40-160 70-142 70-104C70-66 38-48 0-48C-38-48-70-66-70-104Z', '#FFDD6B') + b.p('M-16-158Q0-128 16-158Z', '#B87A1A', 0)
    m = doi(b.e(33, -98, 19, 21, '#D42A2A', 3) + b.e(39, -106, 6, 6, '#FFF', 0) + b.e(28, -88, 3, 3, '#FF9A8A', 0))
    cang = doi(b.p('M8-62C34-62 42-38 26-12C22-28 16-34 2-40Z', '#EDB533'))
    return bong(116) + f'<g transform="translate(0,-14)">{canh_}{bung}{mai}{chan}{cang}{dau}{m}</g>'


def suong_cong():
    """Thân liền một dải, toàn thân màu băng (user chốt 2026-12-24)."""
    b = But('b', '#26425A', 3.6)
    nhat, vua, dam = '#E6F5FC', '#A9D8F0', '#5FA6D0'
    P = [(176, -30, 2), (120, -24, 17), (30, -32, 27), (-70, -46, 33), (-122, -116, 37), (-96, -196, 40), (-20, -232, 43), (44, -196, 45), (48, -140, 45)]
    C = cong(P)
    # cánh màng rộng, gốc thon, có gân: 3 cánh trái trước thân, 3 cánh phải sau thân (user chốt)
    def canh1(x, y, g, L, w, lat, f):      # mép trước vút cong tới mũi nhọn, mép sau khía 2 bậc; gân toả từ gốc
        return f'<g transform="translate({x},{y}) rotate({g}) scale(1,{lat})">' + b.p(f'M0-7C{L * .3:.0f} {-w * .75:.0f} {L * .68:.0f} {-w * .7:.0f} {L} {w * .1:.0f}Q{L * .82:.0f} {w * .06:.0f} {L * .74:.0f} {w * .52:.0f}Q{L * .6:.0f} {w * .3:.0f} {L * .47:.0f} {w * .72:.0f}Q{L * .24:.0f} {w * .6:.0f} 0 7Z', f) \
            + b.n_(f'M10-3Q{L * .45:.0f} {-w * .4:.0f} {L * .84:.0f} {-w * .08:.0f}M10 0Q{L * .4:.0f} {-w * .08:.0f} {L * .7:.0f} {w * .34:.0f}', 2.6, dam) + '</g>'
    canh_sau = ''.join(canh1(x, y, g, L, 44, 1, vua) for x, y, g, L in ((46, -214, -26, 138), (26, -228, -52, 152), (0, -236, -80, 140)))
    canh_truoc = ''.join(canh1(x, y, g, L, 44, -1, '#F7FCFF') for x, y, g, L in ((-88, -172, 176, 112), (-72, -196, -156, 136), (-44, -214, -126, 154)))
    d = lambda c, k: (c[0] + math.sin(c[3]) * c[2] * k, c[1] - math.cos(c[3]) * c[2] * k)      # k > 0: phía lưng
    day = lambda Q: 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q)
    T = deu(C, 1.05)[1:]
    chan = ngan = ''
    for c in T[:-1]:
        x, y, r, a = c
        ux, uy = math.cos(a), math.sin(a)
        (gx, gy), (tx, ty) = d(c, -.8), d(c, -1.5)
        chan += b.dot((gx, gy), (tx - ux * r * .3, ty - uy * r * .3), r * .2, 1, dam, 0, 3)
        (ax, ay), (bx, by) = d(c, .97), d(c, -.97)
        ngan += b.n_(f'M{ax:.1f} {ay:.1f}Q{x + ux * r * .5:.1f} {y + uy * r * .5:.1f} {bx:.1f} {by:.1f}', 3, dam)
    vien = 'M' + day([d(c, 1) for c in C]) + 'L' + day([d(c, -1) for c in reversed(C)]) + 'Z'
    toi = 'M' + day([d(c, -.25) for c in C]) + 'L' + day([d(c, -1) for c in reversed(C)]) + 'Z'
    than = b.p(vien, nhat) + b.p(toi, vua, 0) + ngan + b.p(vien, 'none')
    sung = doi(b.p('M18-44C46-66 42-94 16-116C62-106 70-62 44-32Z', dam))
    cang = doi(b.p('M40 22C86 18 102 66 62 96C48 102 32 98 22 88C48 86 58 70 50 58C42 48 26 46 20 36Z', dam))
    dau = b.p('M-72-6C-74-42-42-62 0-62C42-62 74-42 72-6C68 26 40 40 0 42C-40 40-68 26-72-6Z', nhat) + b.p('M-34-56Q0-24 34-56Q0-66-34-56Z', vua, 0)
    m = doi(b.p('M14-2C20-26 48-32 58-14C52 8 26 14 14-2Z', '#E8384A', 3) + b.e(42, -14, 5, 5, '#FFF', 0)) + b.n_('M-10 26Q0 32 10 26', 3.4)
    return bong(160) + canh_sau + chan + than + canh_truoc + f'<g transform="translate(46,-122) scale(1.06)">{sung}{cang}{dau}{m}</g>'


def huyet_ngoc():
    b = But('c', V, 3.6)
    s, t = '#F4F8F6', '#C4D5D1'

    def chan(a, g, c, r, f):
        return b.p(gap(a, g, c, r), f)
    sau = doi(chan((44, -150), (128, -216), (176, -78), 12, t) + chan((48, -130), (150, -170), (188, -30), 13, t))
    truoc = doi(chan((44, -110), (128, -140), (146, 0), 15, s) + chan((34, -92), (92, -104), (88, 8), 14, s))
    bung = b.p('M0-304C62-304 98-264 96-216C94-166 58-136 0-136C-58-136-94-166-96-216C-98-264-62-304 0-304Z', s) + b.p('M56-290C84-272 97-246 96-216C94-166 58-136 0-136C-20-136-36-140-50-146C40-146 86-206 56-290Z', t, 0) \
        + b.n_('M-88-178Q0-148 88-178', 3, '#9DB4B0') + b.p('M0-304C62-304 98-264 96-216C94-166 58-136 0-136C-58-136-94-166-96-216C-98-264-62-304 0-304Z', 'none') + b.p('M0-262L20-228L0-188L-20-228Z', '#D3303F') + b.n_('M-66-256Q-54-278-32-286', 7, '#FFFFFF')
    dau = b.p('M0-164C46-164 74-138 72-102C70-68 40-50 0-50C-40-50-70-68-72-102C-74-138-46-164 0-164Z', s)
    m = doi(b.e(25, -100, 14, 15, '#B81F30', 3) + b.e(30, -106, 4.6, 4.6, '#FFF', 0) + b.e(51, -116, 6.5, 6.5, '#B81F30', 2.6) + b.e(20, -128, 5, 5, '#B81F30', 2.4))
    nanh = doi(b.p('M6-62C28-66 36-46 16-20C14-34 10-40 2-46Z', '#5C6E72'))
    return bong(168) + sau + bung + truoc + nanh + dau + m


def de_hon():
    b = But('d', V, 3.6)
    l1, l2, da, tay_ = '#4B4E57', '#2F3138', '#B9BBC2', '#74777F'
    duoi = b.n_('M58-34C140-10 186-66 158-128C142-160 108-152 112-126', 29) + b.n_('M58-34C140-10 186-66 158-128C142-160 108-152 112-126', 21, l1)
    than = b.p(long_(0, -84, 72, 70, 16, 14, 7), l1) + b.e(0, -76, 36, 46, '#7C8089', 0)
    chan = doi(b.e(54, -10, 34, 18, tay_))
    tay = doi(b.p('M50-142C90-134 98-88 80-54C70-34 54-26 40-22L22-38C42-56 50-76 44-98Z', l1) + b.p('M46-38C52-20 40-4 26-4C12-4 10-20 18-32C26-42 40-46 46-38Z', tay_))
    tai = doi(b.p('M80-228C104-252 128-232 122-204C116-180 94-172 80-184Z', da))
    dau = b.p(long_(0, -210, 90, 80, 22, 18, 11), l1)
    chom = b.p('M-46-272C-44-304-24-318-20-340C-10-326-6-322 0-316C4-332 12-340 24-348C20-326 34-312 48-270Q0-256-46-272Z', l1, 0) + b.n_('M-46-274C-44-304-24-318-20-340C-10-326-6-322 0-316C4-332 12-340 24-348C20-326 34-312 48-272', 3.6)
    mat_ = b.p('M0-232C16-262 74-262 78-216C78-164 48-132 0-132C-48-132-78-164-78-216C-74-262-16-262 0-232Z', da)
    may = doi(b.n_('M18-246Q42-258 64-242', 7, l2))
    m = doi(mat(b, 38, -204, 20, 21, '#F2A92A'))
    mui = b.p('M-25-164C-27-182-13-192 0-192C13-192 27-182 25-164C20-152 8-152 0-152C-8-152-20-152-25-164Z', '#7A4642') + doi(b.e(10, -166, 5, 6, '#2A1416', 0))
    return bong(124) + duoi + than + chan + tai + dau + chom + mat_ + may + m + mui + b.n_('M-18-144Q0-134 18-144', 3.4) + tay


def ong(C, k):
    """Điểm lệch k * bán kính khỏi trục ống (k > 0: phía lưng)."""
    return [(c[0] + math.sin(c[3]) * c[2] * k, c[1] - math.cos(c[3]) * c[2] * k) for c in C]


def dai(C, k1, k2):
    """Dải kín giữa hai độ lệch dọc ống."""
    d = lambda Q: 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q)
    return 'M' + d(ong(C, k1)) + 'L' + d(ong(C[::-1], k2)) + 'Z'


def hoa_dieu():
    """Bản thể là lửa bạc (Thái Âm Chân Hỏa + Thái Dương Tinh Hỏa, nuốt Phệ Viêm, ch. 1243): cánh, mào, đuôi đều là ngọn lửa, lõi trắng."""
    b = But('e', '#3C4A74', 3.6)
    ngoai, giua, loi = '#A9BCEB', '#DCE6FB', '#FFFFFF'

    def lop(d, x, y, k1=.7, k2=.4):         # lửa 3 lớp: thu nhỏ dần về gốc (x, y)
        g = lambda k, f: f'<g transform="translate({x},{y}) scale({k}) translate({-x},{-y})">' + b.p(d, f, 0) + '</g>'
        return b.p(d, ngoai) + g(k1, giua) + g(k2, loi)
    canh = doi(lop('M14-168C46-200 70-240 60-318C88-290 96-262 90-232C112-246 124-268 128-300C146-262 140-228 124-202C146-206 164-220 178-244C182-204 162-176 138-160C156-154 174-156 194-168C184-134 156-118 128-122C140-108 152-102 170-100C142-78 84-74 14-92Z', 22, -128))
    duoi = lop('M-36-96C-44-60-74-52-104-22C-82-26-68-22-58-12C-54-24-46-32-36-36C-38-12-26 6 0 24C26 6 38-12 36-36C46-32 54-24 58-12C68-22 82-26 104-22C74-52 44-60 36-96Z', 0, -84, .68, .4)
    than = b.p('M0-214C28-196 48-160 46-120C44-90 26-70 0-54C-26-70-44-90-46-120C-48-160-28-196 0-214Z', giua) + b.p('M0-156C10-140 28-128 24-104C22-88 10-80 0-72C-10-80-22-88-24-104C-28-128-10-140 0-156Z', loi, 0)
    mao = lop('M-34-256C-54-282-46-306-52-326C-32-318-24-306-20-292C-20-316-8-334 8-354C6-330 20-316 20-294C28-304 36-314 52-320C44-300 54-280 34-256Z', 0, -262, .68, .36)
    dau = b.p('M0-280C34-280 54-256 52-230C50-204 28-190 0-188C-28-190-50-204-52-230C-54-256-34-280 0-280Z', loi) + b.p('M-12-222Q0-232 12-222Q10-200 0-190Q-10-200-12-222Z', '#E8B23E')
    m = doi(b.p('M14-234C22-250 40-250 46-240C42-224 24-220 14-234Z', '#3E6FD0', 3) + b.e(34, -240, 4, 4, '#FFF', 0))
    tan = ''.join(b.p(f'M{x} {y - r * 1.7:.1f}Q{x + r * 1.3:.1f} {y} {x} {y + r}Q{x - r * 1.3:.1f} {y} {x} {y - r * 1.7:.1f}Z', giua, 2.4) for x, y, r in ((-166, -290, 7), (160, -296, 6), (-150, -52, 6), (146, -48, 7), (-92, -330, 5), (98, -336, 5)))
    return bong(84) + '<g transform="translate(0,-24) scale(.98)">' + tan + canh + duoi + mao + than + dau + m + '</g>'


def bao_lan():
    b = But('f', V, 3.6)
    v1, v2, kem, den, bac = '#F2BC38', '#CE9122', '#FBE7B2', '#3A3128', '#DDE3EA'
    C = cong([(64, -36, 13), (124, -30, 13), (158, -74, 12), (138, -126, 11), (160, -166, 9)])
    duoi = b.p(dai(C, 1, -1), v1) + b.p('M148-156C132-184 152-206 146-232C170-218 190-190 174-152Q160-146 148-156Z', kem)
    than = b.p('M-44-160C-62-120-66-60-58-8L70-6C104-8 112-44 98-78C84-116 56-146 44-162Z', v1) + b.p('M38-6C22-40 44-84 82-84C106-60 108-10 70-6Z', v1) + b.p('M96-80C112-44 104-8 70-6L58-6C88-22 94-50 84-84Z', v2, 0) \
        + b.p('M38-6C22-40 44-84 82-84', 'none') + ''.join(b.p(d, den, 0) for d in ('M62-66q12-4 16 6q-6 10-16 4z', 'M54-40q10-4 14 6q-6 8-14 4z', 'M76-38q10 0 10 10q-8 6-12 0z', 'M64-116q12 0 16 12q-10 4-16-2z'))
    truoc = ''.join(b.p(f'M{x - 17}-96L{x - 18}-14Q{x - 24} 6 {x} 6Q{x + 24} 6 {x + 18}-14L{x + 17}-96', v1) + b.n_(f'M{x - 6}-4V4M{x + 7}-4V4', 3) + b.p(f'M{x - 15}-58l14 6l-15 6zM{x - 16}-38l12 5l-12 6z', den, 0) for x in (-34, 12))
    nguc = b.p('M-56-170C-64-130-44-104-34-80L-22-96L-10-70L2-96L16-80C32-108 44-134 40-170Z', kem)
    tai = doi(b.p('M44-250C64-286 88-288 98-280C102-256 92-226 74-210Z', v1) + b.p('M60-248C72-268 82-270 88-268C88-250 82-236 72-226Z', v2, 0))
    sung = doi(b.p('M20-262C16-292 26-322 52-338C46-312 56-288 48-254Z', bac) + b.p('M34-262C32-290 38-314 52-338C46-312 56-288 48-254Z', '#AEB8C6', 0) + b.p('M20-262C16-292 26-322 52-338C46-312 56-288 48-254Z', 'none'))
    dau = b.p('M0-270C46-270 82-246 82-208L98-196L78-186L86-168L62-166C46-146 24-138 0-138C-24-138-46-146-62-166L-86-168L-78-186L-98-196L-82-208C-82-246-46-270 0-270Z', v1) \
        + b.p('M0-190C22-196 42-182 38-164C32-146 16-140 0-140C-16-140-32-146-38-164C-42-182-22-196 0-190Z', kem, 0) \
        + b.p('M-8-268L0-236L8-268Q0-272-8-268Z', den, 0) + doi(b.p('M20-262l-2 20l12-14z', den, 0) + b.p('M80-214l-20 4l18 8z', den, 0) + b.p('M76-190l-18 0l14 8z', den, 0))
    m = doi(b.p('M16-206C24-228 50-230 60-214C54-196 28-190 16-206Z', bac, 3) + b.e(39, -210, 5, 10, '#1E2127', 0) + b.e(44, -216, 3.6, 3.6, '#FFF', 0) + b.n_('M12-218Q34-240 62-224', 5))
    mui = b.p('M-11-186Q0-192 11-186Q8-174 0-172Q-8-174-11-186Z', '#7A3B36', 3) + b.n_('M0-172V-164M-20-162Q-8-152 0-164Q8-152 20-162', 3.2) + doi(b.p('M13-158l8-2l-3 13z', '#FFF', 2.4))
    return bong(116) + f'<g transform="translate(-14,0)">{duoi}{than}{truoc}<g transform="translate(-10,0)">{nguc}{sung}{tai}{dau}{m}{mui}</g></g>'


def mac_giao():
    """Thân cuộn chữ S, đầu nhìn thẳng; vảy đen bóng, bờm tím sẫm, mắt lục, hai vuốt trước (dạng trước khi lột da)."""
    b = But('g', '#14161D', 3.6)
    den, sang, bung, bung_d, bom, bom_s = '#343A49', '#5A6580', '#C3C8DA', '#8D94AE', '#5C4A86', '#8E78BE'
    P = [(-166, -176, 6), (-140, -136, 9), (-160, -78, 18), (-104, -30, 26), (0, -26, 31), (96, -30, 32), (148, -80, 31), (88, -126, 32), (-20, -130, 36), (-66, -186, 36), (-30, -246, 32), (22, -282, 27)]
    C = cong(P)
    cat = 14 * 6                                   # tới đây là khúc trước, sau đó là khúc sau + cổ
    d = lambda Q: 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in Q)

    def khuc(K, S):                                # S: đoạn có dải sáng, tránh chỗ gập
        return b.p(dai(K, 1, -1), den, 0) + b.p(d(ong(S, .74) + [ong([c], .74 - .32 * math.sin(math.pi * n / (len(S) - 1)))[0] for n, c in enumerate(S)][::-1]) + 'Z', sang, 0)

    def vien(K):
        return b.n_(d(ong(K, 1)), 3.6) + b.n_(d(ong(K, -1)), 3.6)
    truoc, sau, co = C[:cat + 9], C[cat:], C[14 * 8 - 4:]
    # bờm dọc sống cổ: túm nhọn cong ngả về sau
    bom_ = ''
    for c in deu(co, .62)[1:]:
        x, y, r, a = c
        (x0, y0), (nx, ny) = ong([c], .8)[0], (math.sin(a), -math.cos(a))
        ux, uy = math.cos(a), math.sin(a)
        L = r * 1.25
        bom_ += b.p(f'M{x0 + ux * r * .5:.1f} {y0 + uy * r * .5:.1f}Q{x0 + nx * L * .8 + ux * r * .3:.1f} {y0 + ny * L * .8 + uy * r * .3:.1f} {x0 + nx * L - ux * r * .75:.1f} {y0 + ny * L - uy * r * .75:.1f}Q{x0 + nx * L * .3 - ux * r * .3:.1f} {y0 + ny * L * .3 - uy * r * .3:.1f} {x0 - ux * r * .45:.1f} {y0 - uy * r * .45:.1f}Z', bom, 3)
    ngan = ''.join(b.n_('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*ong([c], -.36)[0], *ong([c], -.94)[0]), 2.6, bung_d) for c in deu(co, .42)[1:])
    vay = ''
    for c in [c for c in deu(C[:cat], .62) if c[2] > 20]:
        x, y, r, a = c
        vay += f'<g transform="translate({x:.1f},{y:.1f}) rotate({math.degrees(a):.0f})">' + b.n_(f'M{-r * .1:.1f} {-r * .28:.1f}Q{r * .26:.1f} {-r * .02:.1f} {-r * .1:.1f} {r * .24:.1f}', 2.6, sang) + '</g>'
    than_sau = bom_ + khuc(sau, C[14 * 7:]) + b.p(dai(co, -.34, -1), bung, 0) + ngan + vien(sau)
    than_truoc = khuc(truoc, C[14 * 2:14 * 5]) + vay + vien(truoc)
    tum = b.p('M-160-160C-190-166-204-196-188-236C-182-218-174-212-166-222C-164-206-156-202-144-210C-138-188-142-166-160-160Z', bom)

    def tay(x, y, k, f):
        return f'<g transform="translate({x},{y}) scale({k})">' + b.p('M-20-20C4-34 34-24 44-2C56-6 74-4 84 6L98 22L80 16L84 34L68 20L64 38L54 20C44 20 36 16 30 10C14 12-8 8-20-2Z', f) \
            + ''.join(b.p(q, '#F3EFE4', 2.6) for q in ('M84 6L102 26L76 14Z', 'M76 14L86 38L64 18Z', 'M64 18L63 42L52 18Z')) + '</g>'
    # đầu nhìn thẳng như cả bộ: mõm rồng dài, sừng vút ra ngoài, không tai (có tai là thành dơi)
    dau = b.p('M-18 52C-14 66-6 72 0 88C6 72 14 66 18 52Z', bom) \
        + doi(b.p('M36-36C62-46 74-38 98-50C88-30 80-24 72-18C86-16 96-8 112-8C96 8 82 12 68 12C76 22 82 28 94 34C68 42 48 36 34 22Z', bom) + b.n_('M56-26L78-34M60-2L86-4M54 20L72 26', 3, bom_s)) \
        + doi(b.p('M12-40C16-66 30-88 66-108C57-88 57-72 52-58C49-46 44-38 36-32Z', '#6B7084') + b.n_('M24-62L42-54M34-80L50-72', 2.6, '#A6ABBE')) \
        + b.p('M0-50C30-52 56-40 60-13C62 4 50 14 42 24C46 38 42 54 26 60C12 64-12 64-26 60C-42 54-46 38-42 24C-50 14-62 4-60-13C-56-40-30-52 0-50Z', den) \
        + b.p('M0-40C10-34 11-8 17 12C31 18 36 34 24 42C10 47-10 47-24 42C-36 34-31 18-17 12C-11-8-10-34 0-40Z', sang, 0) \
        + doi(b.p('M13-3C18-22 42-27 54-15C49 5 26 10 13-3Z', '#4FE08C', 3) + b.e(34, -9, 4.4, 9, '#10231A', 0) + b.n_('M9-8C18-28 42-34 60-19', 5.4)
              + b.e(12, 30, 4.2, 3, '#14161D', 0) + b.p('M17 50l5 14l7-17z', '#FFF', 2.4) + b.n_('M34 40C60 34 64 62 90 52', 3.6, bom)) \
        + b.e(-29, -14, 3.2, 3.2, '#FFF', 0) + b.e(39, -14, 3.2, 3.2, '#FFF', 0) + b.n_('M-32 46C-14 54 14 54 32 46', 3.4)
    khoi = ''.join(b.n_(q, 7, bom, 'opacity=".3"') for q in ('M-176-22C-196-44-160-60-160-38', 'M150-14C184-22 176-56 154-44', 'M108-196C140-190 150-216 132-222C120-224 118-210 128-208', 'M-126-262C-150-262-150-290-130-288'))
    return bong(140) + '<g transform="scale(.89)">' + khoi + tay(-22, -204, .74, '#2A2F3C') + tum + than_sau + than_truoc + tay(-52, -156, .9, den) + f'<g transform="translate(38,-286)">{dau}</g></g>'


def hoa_thiem():
    b = But('h', '#3A1C18', 3.6)
    do, toi, bung, u = '#DB4A32', '#A93123', '#F5BE8E', '#F58A4B'
    lua = b.p('M-74-150C-96-196-58-214-66-256C-36-242-34-218-28-208C-20-244-12-262 10-290C12-254 36-238 34-206C46-216 50-232 50-250C78-224 92-190 74-150Z', '#FF9A3C') + b.p('M-40-150C-50-184-24-196-22-218C-6-206-4-196 2-188C8-204 12-214 18-228C28-206 50-186 40-150Z', '#FFD36B', 0)
    dui = doi(b.p('M70-86C118-104 160-72 154-30C152-10 136-2 120 0L166 2L150 10L70 8Z', do) + b.p('M154-30C152-10 136-2 120 0L84 0C120-10 140-26 136-72C150-62 156-46 154-30Z', toi, 0) + b.p('M70-86C118-104 160-72 154-30C152-10 136-2 120 0L166 2L150 10L70 8Z', 'none'))
    than = b.p('M0-172C76-172 122-120 118-62C114-14 70 0 0 0C-70 0-114-14-118-62C-122-120-76-172 0-172Z', do) + b.p('M0-92C50-92 78-66 74-38C68-10 40-2 0-2C-40-2-68-10-74-38C-78-66-50-92 0-92Z', bung, 0)
    chan = doi(b.p('M56-64C80-58 84-30 76-8L92 8L74 6L66 14L56 6L42 12L46-6C36-26 38-48 56-64Z', do))
    mieng = b.n_('M-92-106C-60-76 60-76 92-106', 4.4) + doi(b.e(12, -122, 3.6, 5, '#3A1C18', 0))
    mat_ = doi(b.p('M30-150C30-186 54-202 76-196C100-188 108-160 98-134C76-122 44-128 30-150Z', do) + b.p('M42-154C46-180 68-188 84-180C96-170 94-150 88-142C70-132 50-138 42-154Z', '#43B878', 3) + b.e(68, -160, 15, 6, '#10231A', 0) + b.e(76, -170, 4.4, 4.4, '#FFF', 0) + b.n_('M38-160C46-188 72-198 94-178', 5))
    not_ = ''.join(b.e(x, y, r, r, u, 3, toi) for x, y, r in ((-98, -84, 9), (-22, -150, 8), (6, -158, 6), (24, -142, 7), (100, -80, 9), (-106, -52, 6), (106, -50, 6)))
    return bong(158) + lua + dui + than + not_ + chan + mat_ + mieng


THU = [('Phệ Kim Trùng', phe_kim_trung), ('Lục Dực Sương Công', suong_cong), ('Huyết Ngọc Tri Chu', huyet_ngoc), ('Đề Hồn Thú', de_hon),
       ('Phệ Linh Hỏa Điểu', hoa_dieu), ('Báo Lân Thú', bao_lan), ('Mặc Giao', mac_giao), ('Hỏa Thiềm Thú', hoa_thiem)]


def main():
    W, H = 440, 470
    o = [f'<rect x="{W * (k % 4) + 8}" y="{H * (k // 4) + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * (k % 4) + W / 2},{H * (k // 4) + 392})">{f()}</g>'
         f'<text x="{W * (k % 4) + W / 2}" y="{H * (k // 4) + 442}" font-size="24" font-weight="700" fill="#15302A">{ten}</text>' for k, (ten, f) in enumerate(THU)]
    svg = D / 'thu-mau3.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W * 4} {H * 2}" width="{W * 4}" height="{H * 2}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{"".join(o)}</svg>\n', encoding='utf8')
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['google-chrome', '--headless', '--no-sandbox', f'--user-data-dir={t}', '--force-device-scale-factor=1.1', '--timeout=3000', f'--window-size={W * 4},{H * 2}',
                        f'--screenshot={D / "thu-mau3.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=40, check=True)


if __name__ == "__main__":
    main()
