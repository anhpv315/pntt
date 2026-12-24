"""B2 lần 2: 4 linh thú theo hình phim user gửi, nét chỉn chu -> thu-mau2.svg/png.   python -B design/k7-linh-thu/ve_thu_mau2.py"""
import math
import pathlib
import subprocess
import tempfile
from net import But, cong, deu, doi, long_

D = pathlib.Path(__file__).parent


def bong(rx):
    return f'<ellipse rx="{rx}" ry="13" fill="#3A3F48" opacity=".22"/>'


def phe_kim_trung():
    """Dạng trưởng thành đang bay (hình phim user gửi): mai mở đôi có đốm loang, hai đôi cánh ánh cầu vồng, mắt đỏ, càng trước vàng."""
    b = But('pk', '#2A2522')
    vang, vang2 = b.gr('#F6E6BC', '#C09A58', '#5A4226'), b.gr('#CDB078', '#7C5F38', '#362719')
    den = b.gr('#6A6B70', '#17181C')
    kem = b.gr('#FBF5E4', '#D9CBAA', '#8D7B5C')

    def chan(P, r, f):
        s = b.dot(P[-2], P[-1], r[-2], .8, den, .25, 2)
        for k in range(len(P) - 3, -1, -1):
            s += b.dot(P[k], P[k + 1], r[k], r[k + 1] * 1.1, f, .22)
        return s
    # cánh màng
    def canh(g, L, h):
        m = b.gr('#F5C46EE6', '#E58FB4D9', '#A98BE6D0', '#CFE9FBE0', goc=0)
        gan = f'M4 0Q{L * .5:.0f} {-h * .35:.0f} {L * .95:.0f} {-h * .15:.0f}M{L * .3:.0f} {-h * .15:.0f}L{L * .46:.0f} {-h * .72:.0f}M{L * .5:.0f} {-h * .22:.0f}L{L * .68:.0f} {-h * .7:.0f}M{L * .36:.0f} {-h * .16:.0f}L{L * .52:.0f} {h * .3:.0f}M{L * .62:.0f} {-h * .24:.0f}L{L * .76:.0f} {h * .14:.0f}'
        return f'<g transform="translate(72,-122) rotate({g})">' + b.p(f'M0 0C{L * .25:.0f} {-h} {L * .75:.0f} {-h * 1.15:.0f} {L} {-h * .2:.0f}C{L * .8:.0f} {h * .45:.0f} {L * .35:.0f} {h * .55:.0f} 0 0Z', m, 2, '#6E5A8C') + b.n_(gan, 1.5, '#FFFFFF', 'opacity=".85"') + '</g>'
    canh_ = doi(canh(-50, 206, 36) + canh(-20, 150, 34))
    bung = b.p('M-66-110C-78-190-44-236 0-236C44-236 78-190 66-110Z', b.gr('#8C8A8B', '#4E4B4D', '#2B282A')) + ''.join(b.n_(f'M{-w}-{y}Q0-{y + 16} {w}-{y}', 2, '#B5B1AE', 'opacity=".6"') for w, y in ((48, 200), (58, 176), (62, 152)))
    # một mai (bên phải): mặt trong tối, mặt ngoài phồng, sống nhọn cong lên đỉnh
    trong = b.p('M8-112C10-190 26-256 58-300C64-250 58-190 62-120Z', b.gr('#6E675F', '#3A3533'))
    ngoai = b.p('M34-108C22-190 32-262 58-306C72-318 82-314 92-300C126-280 150-256 168-226C164-172 142-126 96-96C74-88 48-94 34-108Z', b.gr('#FFFDF6', '#DCD3C0', '#8A7F70', goc=60))
    song = b.p('M58-306C72-318 82-314 92-300C126-280 150-256 168-226C164-172 142-126 96-96C124-150 122-236 58-306Z', b.gr('#C9C0B0', '#8B8175', '#544C46', goc=70), 2)
    dom = ''.join(b.p(d, c, 0, ex=f'opacity="{o}"') for d, c, o in (
        ('M52-262q14-8 20 6q-2 18-12 26q-14-4-8-32z', '#6B5F54', .75), ('M72-222q16-4 22 12q0 22-14 30q-18-12-8-42z', '#8E939B', .85), ('M46-196q12-2 14 12q-4 16-14 14q-8-12 0-26z', '#6B5F54', .7),
        ('M66-162q18-10 28 4q-2 18-20 22q-16-8-8-26z', '#5B5048', .72), ('M46-140q10 0 10 12q-6 10-14 4z', '#8E939B', .8), ('M126-250q12 6 16 22q-10 4-18-8z', '#4A423C', .6), ('M130-196q14 0 14 18q-8 14-18 8z', '#747A83', .7), ('M122-150q8-4 10 6q-8 14-16 14z', '#4A423C', .6)))
    sang = b.n_('M44-222Q46-262 62-290', 4, '#FFFFFF', 'opacity=".9"') + b.n_('M100-292Q140-268 160-232', 2.4, '#FFF6DE', 'opacity=".8"')
    mai = doi(f'<g transform="scale(.8,1)">{trong}{ngoai}{song}{dom}{sang}</g>')
    sau = doi(chan([(56, -98), (112, -92), (142, -62), (166, -44)], [10, 9, 7, 1], vang2))
    giua = doi(chan([(48, -84), (100, -64), (122, -26), (138, 0)], [12, 11, 8, 1], vang))
    # ngực gồ ghề + đầu
    nguc = b.p('M-60-92C-72-118-52-150-30-156L-14-166L0-160L14-166L30-156C52-150 72-118 60-92C44-68 22-62 0-62C-22-62-44-68-60-92Z', kem)
    nd = ''.join(b.p(d, c, 0, ex='opacity=".7"') for d, c in (('M-40-136q14-6 18 6q-8 12-20 6z', '#6B5F54'), ('M18-148q14 0 16 12q-12 6-18-2z', '#8E939B'), ('M38-116q12 2 10 14q-10 2-12-6z', '#6B5F54'), ('M-8-142q10-4 12 8q-8 8-14 0z', '#8E939B'))) + b.n_('M-34-150Q0-128 34-150', 2, '#8D7B5C')
    dau = b.p('M-36-92C-34-112-16-118 0-118C16-118 34-112 36-92C34-68 18-54 0-50C-18-54-34-68-36-92Z', b.gr('#E9DCC0', '#8A7756', '#2F2620')) + b.p('M-10-112L0-60L10-112Q0-118-10-112Z', b.gr('#4B4640', '#1D1A1A'), 2)
    mat = doi(b.e(27, -92, 14, 16, b.gr('#FF9A86', '#C61D1D', '#4B0508', tron=(.36, .3, .75)), 2.4) + b.e(23, -98, 3.6, 4, '#FFF', 0, ex='opacity=".9"') + b.n_('M36-82Q32-74 24-74', 2, '#FF8B6E', 'opacity=".6"'))
    # càng trước: đốt to, lưỡi nhọn như dao
    cang = doi(b.dot((20, -66), (40, -40), 9, 11, vang, .1) + b.p('M30-46C52-50 62-30 56-8L38 12L30-6C26-20 24-34 30-46Z', vang) + b.p('M46-14L38 12L31-6Q38-8 46-14Z', den, 2) + b.n_('M42-40Q52-28 48-14', 2, '#FFF3D2', 'opacity=".8"') + b.p('M6-60C16-54 14-38 4-28C6-40 2-46 0-50Z', den, 2))
    return ''.join(b.defs), bong(120) + f'<g transform="translate(0,-24) scale(.94)">{canh_}{sau}{bung}{mai}{giua}{nguc}{nd}{dau}{mat}{cang}</g>'


def suong_cong():
    b = But('sc', '#1E2730')
    P = [(172, -26, 6), (120, -20, 14), (40, -34, 21), (-62, -38, 27), (-128, -92, 31), (-112, -176, 34), (-38, -226, 38), (34, -204, 41), (36, -140, 42)]
    T = deu(cong(P), .62)
    giap, bung = b.gr('#A99C8B', '#6B5E54', '#2F2B2C'), b.gr('#D8E6EE', '#7F98A8')
    bang = [b.gr('#FFFFFF', '#BFE6F8', '#5FA9D6', goc=g) for g in (70, 110)]
    than = ''
    for k, (x, y, r, a) in enumerate(T):
        nx, ny = math.sin(a), -math.cos(a)       # phía lưng (bên trái hướng đi)
        if k < len(T) - 3:
            for h, dai in ((-1, 1.05), (1, .55)):   # chân cong hai bên thân, phía bụng dài hơn
                gx, gy = x + nx * r * .8 * h, y + ny * r * .8 * h
                if h > 0:
                    continue
                kx, ky = gx - nx * r * dai * .6 + math.cos(a) * r * .5, gy - ny * r * dai * .6 + math.sin(a) * r * .5
                tx, ty = gx - nx * r * dai * 1.25 - math.cos(a) * r * .1, gy - ny * r * dai * 1.25 - math.sin(a) * r * .1 + 4
                than += b.dot((gx, gy), (kx, ky), r * .17, r * .13, '#8C7B6B', 0, 1.8) + b.dot((kx, ky), (tx, ty), r * .13, .8, '#C2A88C', 0, 1.8)
        do = math.degrees(a)
        L = r * (1.15 if k % 2 else .8)          # gai băng trên lưng
        ux, uy, vx, vy = x + nx * r * .7, y + ny * r * .7, math.cos(a), math.sin(a)
        than += b.p(f'M{ux - vx * r * .42:.1f} {uy - vy * r * .42:.1f}L{ux + nx * L - vx * r * .35:.1f} {uy + ny * L - vy * r * .35:.1f}L{ux + vx * r * .42:.1f} {uy + vy * r * .42:.1f}Z', bang[k % 2], 1.8, '#3F7FA8')
        than += f'<g transform="translate({x:.1f},{y:.1f}) rotate({do:.0f})">' + b.p(f'M{-r * .5:.1f} {-r:.1f}Q{r * .75:.1f} {-r * .8:.1f} {r * .62:.1f} 0Q{r * .75:.1f} {r * .8:.1f} {-r * .5:.1f} {r:.1f}Q{-r * .1:.1f} 0 {-r * .5:.1f} {-r:.1f}Z', giap, 2.2) \
            + b.n_(f'M{r * .12:.1f} {-r * .72:.1f}Q{r * .42:.1f} {-r * .3:.1f} {r * .4:.1f} {r * .1:.1f}', 2, '#E3D8C8', 'opacity=".65"') + '</g>'
    # sáu cánh băng dạng lưỡi đao
    canh = ''
    for x, y, g, L, h in ((-52, -236, -148, 118, 20), (-24, -246, -122, 142, 22), (52, -228, -62, 150, 22), (70, -206, -30, 128, 20), (-92, -210, -172, 92, 17), (76, -180, -4, 104, 17)):
        canh += f'<g transform="translate({x},{y}) rotate({g})">' + b.p(f'M0-8L{L * .3:.0f} {-h}L{L}-3L{L * .72:.0f} {h * .45:.0f}L{L * .3:.0f} {h * .7:.0f}L0 8Z', bang[0], 2, '#3F7FA8', 'opacity=".93"') \
            + b.p(f'M0 0L{L * .32:.0f} {-h * .3:.0f}L{L}-3L{L * .3:.0f} {h * .3:.0f}Z', '#FFFFFF', 0, ex='opacity=".6"') + b.n_(f'M{L * .3:.0f} {-h}L{L * .36:.0f} {h * .6:.0f}M{L * .55:.0f} {-h * .7:.0f}L{L * .6:.0f} {h * .5:.0f}', 1.4, '#6DB4DA') + '</g>'
    do_ = b.gr('#FF8A70', '#C9271F', '#6B1012')
    x0, y0 = 36, -118
    sung = doi(b.p('M14-38C38-52 40-78 16-104C52-92 60-52 32-30Z', do_, 2) + b.n_('M36-82Q46-80 50-82M42-64l12 2M36-48l12 6', 1.8, '#6B1012'))
    rau = doi(b.p('M44-16C74-42 98-10 132-44C108 2 78-18 48-4Z', do_, 1.8))
    dau = b.p('M-58-6C-60-34-34-50 0-50C34-50 60-34 58-6C54 14 34 26 0 28C-34 26-54 14-58-6Z', b.gr('#8D7C6D', '#54483F', '#2A2526')) + b.p('M-34-40L0-20L34-40Q0-54-34-40Z', b.gr('#C7B7A3', '#7D6C5D'), 2) + b.n_('M0-20V20', 2)
    mat = doi(b.p('M14-10Q32-26 48-14Q36 0 14-10Z', b.gr('#FFF0EC', '#FF5A6A', '#A5122A', tron=(.5, .4, .6)), 2))
    cang = doi(b.p('M36 12C74 14 86 52 54 82C44 90 26 88 14 80C36 78 48 62 42 50C36 38 24 36 20 26Z', b.gr('#D9A06C', '#8A5636', '#3B2620')) + b.n_('M52 28Q68 46 52 68', 2, '#F2CDA0', 'opacity=".7"') + b.p('M44 52l-10 2 7 8z', '#F1E3CC', 1.4))
    rang = doi(b.p('M4 24Q14 32 6 46Q2 36 0 34Z', '#E9DCC8', 1.6))
    suong = ''.join(b.e(x, y, rx, ry, '#CDE9F6', 0, ex=f'opacity="{o}"') for x, y, rx, ry, o in ((-70, -8, 110, 16, .55), (80, -4, 90, 12, .5), (-150, -20, 40, 9, .4)))
    dom = ''.join(b.p(f'M{x} {y - r}L{x + r * .3} {y - r * .3}L{x + r} {y}L{x + r * .3} {y + r * .3}L{x} {y + r}L{x - r * .3} {y + r * .3}L{x - r} {y}L{x - r * .3} {y - r * .3}Z', '#EAF8FF', 1, '#7FBEDD') for x, y, r in ((-168, -286, 7), (166, -110, 6), (-160, -150, 5), (120, -320, 6)))
    # canh sau lưng nhưng trước phần đuôi
    return ''.join(b.defs), bong(165) + canh + than + suong + f'<g transform="translate({x0},{y0})">{rau}{sung}{rang}{dau}{mat}{cang}</g>' + dom


def huyet_ngoc():
    b = But('hn', '#2C3A40')
    ngoc, ngoc2 = b.gr('#FFFFFF', '#CFE0DC', '#7E9B9B'), b.gr('#DCE8E5', '#93ADAD', '#4E6A6E')
    vuot = b.gr('#6B7C7F', '#2A3236')

    def chan(P, r, f):
        s = b.dot(P[3], P[4], r[3], .8, vuot, .1)
        s += b.dot(P[2], P[3], r[2], r[3], f, .1) + b.dot(P[0], P[1], r[0], r[1] * .9, f, .25) + b.dot(P[1], P[2], r[1], r[2] * .9, f, .15)
        x, y = P[1]
        return s + b.e(x, y, r[1] * 1.02, r[1] * .95, f, 2) + b.e(P[2][0], P[2][1], r[2] * .95, r[2] * .9, f, 1.8)
    sau = doi(chan([(42, -140), (100, -232), (140, -186), (152, -128), (160, -92)], [11, 11, 8, 6], ngoc2) + chan([(48, -128), (128, -206), (170, -140), (178, -78), (184, -40)], [12, 12, 9, 6], ngoc2))
    truoc = doi(chan([(50, -112), (124, -168), (156, -92), (150, -34), (144, 2)], [15, 15, 11, 8], ngoc) + chan([(36, -98), (82, -126), (104, -62), (88, -14), (74, 10)], [15, 14, 10, 7], ngoc))
    bung = b.p('M0-318C66-318 104-276 102-226C100-172 60-142 0-142C-60-142-100-172-102-226C-104-276-66-318 0-318Z', b.gr('#FFFFFF', '#D3E3DF', '#86A2A2', tron=(.4, .28, .8)))
    dot = ''.join(b.n_(d, 2, '#6F8B8D', 'opacity=".75"') for d in ('M-84-272Q0-246 84-272', 'M-100-230Q0-196 100-230', 'M-88-184Q0-152 88-184', 'M0-316Q-10-290 0-258', 'M-44-306Q-40-280-48-262M44-306Q40-280 48-262'))
    dom = b.p('M0-252L15-226L0-186L-15-226Z', b.gr('#FF8D8D', '#C41F33', '#7A0E20'), 2, '#6B1420') + ''.join(b.p(f'M{x}-222l8 13-8 18-8-18z', '#C93A48', 0, ex='opacity=".75"') for x in (-40, 40))
    sang = b.n_('M-70-268Q-52-300-18-308', 6, '#FFFFFF', 'opacity=".9"')
    nguc = b.p('M0-168C40-168 64-144 62-112C60-82 36-64 0-62C-36-64-60-82-62-112C-64-144-40-168 0-168Z', b.gr('#F9FCFB', '#C6D9D5', '#7B9797', tron=(.42, .3, .75)))
    vet = b.n_('M-38-150Q-14-134 0-104Q14-134 38-150', 2, '#7E9A9B') + doi(b.n_('M54-128Q40-122 34-108', 1.8, '#7E9A9B'))
    m = b.gr('#FF9C9C', '#A81226', '#2A060C', tron=(.38, .32, .7))
    mat = doi(b.e(14, -98, 7.5, 7, m, 1.8) + b.e(32, -104, 5.4, 5, m, 1.6) + b.e(45, -114, 4, 3.8, m, 1.4) + b.e(22, -114, 3.6, 3.4, m, 1.4) + b.e(12, -100, 2, 1.8, '#FFF', 0))
    nanh = doi(b.p('M3-80C24-84 34-68 28-50C26-42 20-38 14-36C6-46 2-62 3-80Z', ngoc) + b.p('M25-46C28-28 20-14 8-8C12-22 10-32 13-38Z', vuot, 2))
    xuc = doi(b.dot((40, -78), (52, -48), 7, 6, ngoc, .1, 2) + b.dot((52, -48), (44, -22), 6, 1.5, ngoc, .1, 2))
    return ''.join(b.defs), bong(170) + b.e(0, -190, 170, 140, b.gr('#E8485A55', '#E8485A00', tron=(.5, .5, .5)), 0) + sau + bung + dot + dom + sang + xuc + truoc + nguc + vet + nanh + mat


def de_hon():
    b = But('dh', '#141A2B')
    lam = b.gr('#7D9AD0', '#3D568F', '#1D2A50')
    lam2 = b.gr('#4F6BA8', '#263868', '#141D3A')
    da = b.gr('#C3CBDD', '#8E9BBB', '#5F6C92')
    tay_da = b.gr('#6D7491', '#343A55')

    def tum(ds, c='#8FAADB', w=2.2, o=.7):
        return ''.join(b.n_(d, w, c, f'opacity="{o}"') for d in ds)
    duoi = b.n_('M60-34C140-10 186-66 158-128C142-160 108-152 112-126', 27) + b.n_('M60-34C140-10 186-66 158-128C142-160 108-152 112-126', 21, '#31477D') + b.n_('M70-38C138-20 172-68 150-124', 5, '#6A86C2', 'opacity=".7"')
    dui = doi(b.p(long_(62, -44, 44, 38, 15, 11, 4), lam2) + b.p('M34-14C40-26 84-26 100-8C104 4 92 8 80 6L40 8C30 6 28-4 34-14Z', tay_da) + b.n_('M62-8V4M78-9V4', 1.8))
    than = b.p(long_(0, -92, 66, 74, 26, 13, 7), lam) + b.p(long_(0, -84, 34, 46, 16, 8, 3), b.gr('#A9B8D8', '#6C7FAE'), 0, ex='opacity=".8"')
    tay = doi(b.p('M56-150C92-140 102-98 88-66C82-46 66-34 56-26L30-36C46-56 54-78 46-98Z', lam) + b.p('M88-92l14 8-12 6M84-70l13 10-14 4M94-112l12 4-9 8', '#3D568F', 2)
              + b.p('M58-28C60-12 44 2 32 6L28-2L22 6L18-4L12 2C10-14 20-34 32-40Z', tay_da) + b.n_('M28-2Q30-12 36-18M18-4Q22-14 28-20', 1.6))
    tai = doi(b.p('M78-226C100-250 122-232 118-206C114-184 94-174 80-184Z', da) + b.p('M88-218C100-230 110-220 107-205C104-194 94-190 87-194Z', '#5A5470', 0))
    dau = b.p(long_(0, -216, 86, 78, 34, 17, 11), lam) 
    chom = b.p('M-46-276C-44-306-24-318-20-338C-10-326-6-322 0-316C4-330 12-338 24-346C20-326 34-312 48-274Q22-262 0-264Q-24-262-46-276Z', b.gr('#5674B8', '#5B78B8')) + b.p('M-48-268Q0-300 50-266Q30-250 0-252Q-30-250-48-268Z', '#5B78B8', 0)
    toc = chom + tum(('M-60-262Q-34-286-4-284', 'M-76-236Q-62-258-46-266', 'M8-284Q38-282 60-262', 'M72-240Q64-254 54-262', 'M-14-318Q-10-304-14-294', 'M12-318Q14-306 18-296', 'M-84-200Q-86-186-80-172', 'M84-200Q86-186 80-172'))
    mat_ = b.p('M0-236C16-262 70-264 74-222C76-196 66-178 56-166C44-148 22-140 0-140C-22-140-44-148-56-166C-66-178-76-196-74-222C-70-264-16-262 0-236Z', da) \
        + doi(b.p('M10-236C24-256 60-254 66-222C52-240 28-240 12-224Z', '#4C5A85', 0, ex='opacity=".55"'))
    may = doi(b.p('M8-238C26-262 58-262 76-236C56-246 34-246 14-230Z', '#2A3D70', 2))
    h = b.gr('#FFE79A', '#E89A18', '#8A4708', tron=(.45, .65, .6))
    mat = doi(b.p('M12-208C18-230 50-234 60-210C52-194 22-190 12-208Z', '#141A2B', 2) + b.e(36, -210, 16.5, 15.5, h, 2) + b.e(35, -210, 6, 8.6, '#120C08', 0) + b.e(42, -217, 3.6, 3.4, '#FFF', 0) + b.n_('M11-208C18-232 50-236 61-210', 4.2))
    mui = b.p('M-24-168C-26-184-12-196 0-196C12-196 26-184 24-168C18-158 8-160 0-156C-8-160-18-158-24-168Z', b.gr('#8E5A50', '#5A2F30', '#2F1719')) + doi(b.e(10, -168, 5, 5.5, '#170B0C', 0)) + b.n_('M-8-188Q0-192 8-188', 2.4, '#D9A596', 'opacity=".8"')
    mieng = b.n_('M-30-150Q-14-141 0-148Q14-141 30-150', 2.6) + b.n_('M0-156V-148', 2) + doi(b.p('M15-145l7 0-4 9z', '#FFF', 1.3))
    return ''.join(b.defs), bong(130) + duoi + dui + than + tai + dau + toc + mat_ + may + mat + mui + mieng + tay


THU = [('Phệ Kim Trùng', phe_kim_trung), ('Lục Dực Sương Công', suong_cong), ('Huyết Ngọc Tri Chu', huyet_ngoc), ('Đề Hồn Thú', de_hon)]


def main():
    W, H = 440, 470
    o, df = [], []
    for k, (ten, f) in enumerate(THU):
        x, y = W * (k % 2), H * (k // 2)
        d, s = f()
        df.append(d)
        o.append(f'<rect x="{x + 8}" y="{y + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E4E0D6"/><g transform="translate({x + W / 2},{y + 392})">{s}</g>'
                 f'<text x="{x + W / 2}" y="{y + 442}" font-size="24" font-weight="700" fill="#15302A">{ten}</text>')
    svg = D / 'thu-mau2.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W * 2} {H * 2}" width="{W * 2}" height="{H * 2}" font-family="sans-serif" text-anchor="middle"><defs>{"".join(df)}</defs>'
                   f'<rect width="100%" height="100%" fill="#F4F1EA"/>{"".join(o)}</svg>\n', encoding='utf8')
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['google-chrome', '--headless', '--no-sandbox', f'--user-data-dir={t}', '--force-device-scale-factor=1.7', '--timeout=3000', f'--window-size={W * 2},{H * 2}',
                        f'--screenshot={D / "thu-mau2.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=40, check=True)


main()
