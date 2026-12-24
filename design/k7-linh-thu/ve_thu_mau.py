"""B2: 8 linh thú vẽ thử để chốt phong cách -> thu-mau.svg, thu-mau.png. Gốc toạ độ: giữa chân, y âm là lên trên.
  python -B design/k7-linh-thu/ve_thu_mau.py"""
import pathlib
import subprocess
import tempfile

D = pathlib.Path(__file__).parent
LINE = '#2A2E33'
S = f'stroke="{LINE}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def p(d, f, ex=S):
    return f'<path d="{d}" fill="{f}" {ex}/>'


def el(x, y, rx, ry, f, ex=S):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {ex}/>'


def net(d, c=LINE, w=4, ex=''):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {ex}/>'


def both(s):
    return s + f'<g transform="scale(-1,1)">{s}</g>'


def mat(x, y, r=13, mau='#23252B'):
    return el(x, y, r, r * 1.15, mau, f'stroke="{LINE}" stroke-width="3"') + el(x + r * .3, y - r * .42, r * .34, r * .34, '#fff', '') + el(x - r * .3, y + r * .45, r * .16, r * .16, '#fff', '')


def bong(rx=110):
    return el(0, 0, rx, 14, '#808080', 'opacity=".28"')


def phe_kim_trung():
    nho = ''.join(f'<g transform="translate({x},{y}) rotate({r}) scale({k})">' + el(0, 0, 17, 21, '#D8DCE4') + net('M0-19V20', w=3) + el(0, -24, 9, 8, '#5A5E68') + '</g>'
                  for x, y, r, k in ((-135, -250, -35, 1), (128, -268, 30, .85), (150, -130, 70, .7), (-150, -110, -75, .65)))
    chan = both(net('M62-100Q104-96 112-64', w=11) + net('M66-66Q100-52 100-20', w=11) + net('M44-44Q62-22 58-8', w=11))
    rau = both(net('M22-222Q34-270 66-276', w=6) + el(68, -277, 7, 7, '#E2B54A'))
    than = el(0, -96, 86, 84, '#DDE1E9') + net('M0-176V-14', w=4) + both(
        p('M30-160Q56-150 60-124Q40-120 26-134Z', '#E2B54A', '') + p('M58-92Q80-84 78-62Q60-58 50-72Z', '#E2B54A', '') + p('M18-58Q34-48 30-30Q14-30 10-44Z', '#E2B54A', '')) + net('M-62-140Q-44-166-16-170', '#fff', 8)
    dau = el(0, -188, 58, 46, '#6A6F7C') + both(mat(27, -192, 16) + p('M10-156Q26-140 16-128Q12-142 2-146Z', '#E2B54A'))
    return bong() + nho + chan + than + rau + dau


def de_hon_thu():
    long, mat_ = '#4E8C74', '#E9C9A8'
    duoi = p('M62-50C130-30 160-90 138-138C126-164 98-146 112-128C130-106 114-70 64-84Z', long)
    than = p('M-56-20C-82-60-70-126 0-132C70-126 82-60 56-20Z', long) + el(0, -62, 34, 40, '#8FBFA6', '') + both(el(40, -14, 30, 17, mat_) + p('M46-112C84-96 86-56 58-46C40-44 38-62 52-68C62-78 54-92 36-96Z', long))
    tai = both(el(92, -218, 28, 32, long) + el(92, -216, 15, 19, mat_, ''))
    dau = p('M0-292C62-292 100-250 100-198C100-140 56-110 0-110C-56-110-100-140-100-198C-100-250-62-292 0-292Z', long) + p('M-14-290Q-4-318 16-314Q4-304 10-290Z', long)
    mat_to = p('M0-262C34-270 76-244 74-200C74-150 42-124 0-124C-42-124-74-150-74-200C-76-244-34-270 0-262Z', mat_)
    mui = el(0, -176, 45, 40, '#D9A585') + both(el(17, -166, 9, 12, '#5A3A34', '')) + net('M-22-204Q-4-214 14-208', '#fff', 6)
    return bong() + duoi + than + tai + dau + mat_to + both(mat(38, -228, 14) + net('M20-252L56-260', w=5)) + mui + net('M-16-128Q0-118 16-128')


def phe_linh_hoa_dieu():
    lua = both(p('M46-150C90-190 108-250 176-262C150-236 168-226 184-228C160-206 166-190 182-184C148-176 144-158 156-140C124-142 100-108 56-106Z', '#E8EEF8')
               + p('M62-142C92-170 112-208 146-226C132-200 142-192 150-190C130-176 128-160 130-154C104-150 88-126 66-122Z', '#B9CBEA', ''))
    duoi = ''.join(p(d, f) for d, f in (('M-20-70C-70-40-60 4-112 2C-90-20-108-32-96-52C-80-44-62-86-30-100Z', '#D6E0F4'), ('M20-70C70-40 60 4 112 2C90-20 108-32 96-52C80-44 62-86 30-100Z', '#D6E0F4'),
                                        ('M-18-64C-30-30-6-20 0 6C6-20 30-30 18-64Z', '#B9CBEA')))
    than = el(0, -112, 56, 66, '#F7F9FD') + el(0, -96, 32, 40, '#DCE6F7', '')
    mao = p('M-30-240C-40-290-10-306-4-334C6-306 16-304 30-318C24-292 46-284 34-240Z', '#E8EEF8') + p('M-10-250C-14-276 0-286 4-300C12-280 20-272 12-250Z', '#B9CBEA', '')
    dau = el(0, -202, 68, 58, '#F7F9FD') + both(mat(30, -208, 15, '#3A4E86')) + p('M-17-188Q0-196 17-188Q10-166 0-160Q-10-166-17-188Z', '#F0C14E') + both(el(48, -182, 11, 6, '#C9D8F5', ''))
    chan = both(net('M20-48V-14M20-14l-16 10M20-14v12M20-14l16 10', '#C99A4B', 7))
    tia = ''.join(el(x, y, r, r * 1.5, '#D6E0F4', 'opacity=".9"') for x, y, r in ((-150, -90, 6), (156, -70, 5), (-118, -300, 4), (122, -316, 6)))
    return bong(70) + tia + lua + duoi + chan + than + mao + dau


def bao_lan_thu():
    vang, dam = '#F2C13D', '#2E2A26'
    duoi = net('M78-60C150-40 170-110 136-150', LINE, 30) + net('M78-60C150-40 170-110 136-150', vang, 22) + p('M118-150Q116-190 142-206Q138-184 164-176Q146-166 154-144Q134-152 118-150Z', '#F7DC7A')
    than = p('M-68-18C-92-70-60-128 8-128C78-128 108-76 92-18Z', vang) + el(-4, -54, 36, 36, '#FBE8B0', '') + both(el(34, -14, 24, 17, '#FBE8B0') + net('M28-8v-10M40-8v-10', w=3))
    van = ''.join(p(d, dam, '') for d in ('M46-116q20 6 22 26q-14-6-28-6z', 'M70-82q18 10 14 32q-10-14-24-16z', 'M-62-96q14-4 24 6q-14 2-22 14z'))
    tai = both(p('M46-226Q92-274 98-216Q96-190 78-184Z', vang) + p('M62-222Q84-244 84-212Q80-202 72-200Z', '#E58B7A', ''))
    sung = both(p('M22-240C20-276 40-296 56-306C48-278 58-262 46-236Z', '#DCE1E8'))
    bom = p('M-104-150L-86-168L-108-192L-82-198L-92-232L-56-224L-48-254L-16-236L0-262L16-236L48-254L56-224L92-232L82-198L108-192L86-168L104-150L76-140Q0-90-76-140Z', vang)
    dau = el(0, -170, 80, 66, vang) + el(0, -140, 42, 28, '#FBE8B0', '') + both(mat(36, -176, 16) + net('M18-202Q36-214 58-200', w=5) + net('M46-146l34-6M46-136l32 4', w=2.5))
    mieng = p('M-9-152h18l-9 10z', '#7A3B36') + net('M0-142Q-4-128-20-130M0-142Q4-128 20-130') + both(p('M8-132l8-1-4 13z', '#fff', f'stroke="{LINE}" stroke-width="2"'))
    hoa = net('M0-230q-12 10 0 18q10 6 14-2', dam, 6)
    return bong() + duoi + than + van + bom + tai + sung + dau + hoa + mieng


def luc_duc_suong_cong():
    canh = ''.join(f'<g transform="translate({x},{y}) rotate({r})">' + p('M0 0C30-34 92-42 118-20C92 6 40 16 0 0Z', '#DDF2FB', S + ' opacity=".88"') + net('M8-2Q56-20 104-20', '#8CC4DE', 3) + '</g>'
                   for x, y, r in ((30, -190, -48), (50, -138, -12), (52, -86, 20)))
    dot = [(96, -26, 24), (62, -22, 30), (22, -38, 36), (-6, -72, 40), (-2, -114, 42), (8, -156, 44)]
    chan = ''.join(net(f'M{x - r + 6} {y}q-20 2-24 20M{x + r - 6} {y}q20 2 24 20', '#7C93AC', 8) for x, y, r in dot[1:])
    than = ''.join(el(x, y, r, r * .9, '#EDF5FA') + el(x, y + r * .25, r * .55, r * .4, '#C3DCEC', '') for x, y, r in dot)
    duoi = p('M112-34Q150-40 158-72Q132-64 112-46Z', '#C3DCEC')
    rau = both(net('M28-262Q50-316 96-308', w=6))
    dau = el(0, -212, 66, 56, '#F7FBFD') + rau + both(mat(30, -218, 15, '#2F6F92') + p('M30-176Q50-152 26-134Q30-156 12-164Z', '#8CC4DE')) + net('M-12-182Q0-174 12-182') + p('M-14-266l14-24 14 24z', '#8CC4DE')
    suong = ''.join(net(f'M{x} {y}v18M{x - 9} {y + 9}h18M{x - 6} {y + 3}l12 12M{x + 6} {y + 3}l-12 12', '#A9D4EA', 3) for x, y in ((-140, -250), (-122, -120), (150, -262), (-156, -40)))
    return bong(125) + suong + both(canh) + duoi + chan + than + dau


def mac_giao():
    den, bung, vay = '#3B3F4A', '#8B8F99', '#6D7482'
    khoi = ''.join(el(x, y, rx, ry, '#4A4458', 'opacity=".24"') for x, y, rx, ry in ((-104, -40, 60, 30), (110, -52, 56, 34), (-90, -190, 34, 24), (112, -200, 30, 22)))
    than = (p('M-124-34C-124-86-60-96 0-92C70-96 128-78 122-36C118 2-118 4-124-34Z', den) + net('M-96-34Q0 -6 96-36', vay, 5)
            + p('M112-44C160-40 168-96 148-124C150-96 134-74 108-80Z', den) + p('M-70-78C-96-130-20-140-28-176L44-184C52-130 -6-124 38-78Z', den)
            + p('M-30-84C-40-124 20-134 8-176L36-178C40-134-2-118 12-84Z', bung, '') + net('M-14-108h30M-4-128h28M6-148h24', den, 3))
    vuot = both(p('M46-112Q80-104 78-78l-9 12-4-14-8 14-4-16-10 8Q44-96 30-100Z', '#F1EEE6'))
    sung = both(p('M30-264C40-300 66-318 92-322C74-300 74-280 62-250Z', '#1D1F26'))
    bom = both(p('M62-232L104-236L86-214L112-196L74-188Z', '#2C2F38'))
    dau = p('M0-278C50-278 80-248 80-212C80-190 66-176 50-166C36-148 18-140 0-140C-18-140-36-148-50-166C-66-176-80-190-80-212C-80-248-50-278 0-278Z', den)
    mom = el(0, -172, 45, 28, vay) + both(el(16, -182, 4, 6, '#14151A', '') + net('M26-176C60-170 78-140 110-148', '#2C2F38', 5) + p('M14-148l9 1-5 14z', '#fff', f'stroke="{LINE}" stroke-width="2"'))
    mat_ = both(mat(36, -220, 17, '#2FA66A') + net('M16-244L60-254', w=7))
    van = net('M-10-266q10 8 20 0M-18-250q18 12 36 0', vay, 4)
    return bong(130) + khoi + than + vuot + bom + sung + dau + van + mat_ + mom + net('M-22-156Q0-148 22-156')


def huyet_ngoc_tri_chu():
    sang = el(0, -110, 156, 128, '#E2394B', 'opacity=".13"')
    chan = both(''.join(net(d, LINE, 19) + net(d, '#F4EEF2', 12) for d in
                        ('M46-130Q96-224 142-160Q150-144 148-112', 'M58-106Q124-160 160-82L164-52', 'M56-82Q122-96 134-40L130-12', 'M40-60Q80-52 82-24L70-4')))
    bung = el(0, -166, 76, 72, '#F8F3F6', S + ' opacity=".96"') + el(0, -170, 40, 44, '#F2B9C1', 'opacity=".75"') + p('M0-204Q24-176 0-146Q-24-176 0-204Z', '#D9374A', '') + net('M-52-190Q-40-220-12-228', '#fff', 8)
    dau = el(0, -84, 66, 54, '#FBF8FA') + both(mat(24, -92, 17, '#C4283E') + mat(50, -110, 8, '#C4283E') + mat(12, -124, 6, '#C4283E') + p('M14-48Q30-36 18-18Q14-34 4-38Z', '#D9374A')) + net('M-10-58Q0-52 10-58')
    return sang + bong(130) + chan + bung + dau


def hoa_thiem_thu():
    do, bung = '#D8452F', '#F6B489'
    may = ''.join(el(x, y, 30, 22, '#F4A6A0', 'opacity=".55"') + el(x + 24, y + 6, 22, 16, '#F4A6A0', 'opacity=".55"') for x, y in ((-150, -200), (112, -236), (130, -140)))
    dui = both(el(100, -52, 48, 48, do) + p('M84-18Q132-28 152-2L128 0L116-6L106 2L96-6L80 0Z', do))
    than = p('M-122-30C-138-110-96-176 0-176C96-176 138-110 122-30C108 6-108 6-122-30Z', do) + p('M-80-20C-92-82-50-112 0-112C50-112 92-82 80-20C50-2-50-2-80-20Z', bung)
    loi = both(el(56, -178, 38, 36, do) + mat(56, -182, 21, '#2E9E62'))
    mieng = net('M-88-112Q0-58 88-112', w=6) + net('M-88-112q-6-6-2-12M88-112q6-6 2-12') + both(el(12, -138, 4, 5, '#6E1F16', ''))
    not_ = ''.join(el(x, y, r, r, '#F07A45', f'stroke="#8E2418" stroke-width="3"') for x, y, r in ((-92, -106, 12), (-70, -140, 8), (-104, -66, 7), (90, -110, 11), (72, -146, 7), (108, -74, 8), (-10, -164, 7), (16, -166, 5)))
    chan = both(p('M40-40Q58-20 72 0L56-2L48 4L38-4L24 2L28-34Z', do))
    lua = p('M0-190C-30-214-6-232-8-254C8-240 6-230 14-226C16-238 26-242 24-258C46-232 34-204 0-190Z', '#FF9A3C')
    return bong(150) + may + dui + than + chan + not_ + loi + mieng + lua


THU = [('Phệ Kim Trùng', 'bọ · kim ban · kết đàn', phe_kim_trung), ('Đề Hồn Thú', 'vượn · lông xanh · mũi lớn', de_hon_thu),
       ('Phệ Linh Hỏa Điểu', 'chim · ngân sắc hỏa diễm', phe_linh_hoa_dieu), ('Báo Lân Thú', 'bốn chân · sừng bạc', bao_lan_thu),
       ('Lục Dực Sương Công', 'rết · sáu cánh · băng', luc_duc_suong_cong), ('Mặc Giao', 'giao · vảy đen · mắt lục', mac_giao),
       ('Huyết Ngọc Tri Chu', 'nhện · trong suốt · huyết quang', huyet_ngoc_tri_chu), ('Hỏa Thiềm Thú', 'cóc · đỏ lửa · mắt lục', hoa_thiem_thu)]


def main():
    W, H = 400, 470
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W * 4} {H * 2}" width="{W * 4}" height="{H * 2}" font-family="sans-serif" text-anchor="middle">',
         f'<rect width="{W * 4}" height="{H * 2}" fill="#F4F1EA"/>']
    for k, (ten, ta, f) in enumerate(THU):
        x, y = W * (k % 4), H * (k // 4)
        o.append(f'<rect x="{x + 8}" y="{y + 8}" width="{W - 16}" height="{H - 16}" rx="16" fill="#E9E5DB"/><g transform="translate({x + W / 2},{y + 370})">{f()}</g>'
                 f'<text x="{x + W / 2}" y="{y + 416}" font-size="26" font-weight="700" fill="#15302A">{ten}</text><text x="{x + W / 2}" y="{y + 444}" font-size="18" fill="#4A655E">{ta}</text>')
    svg = D / 'thu-mau.svg'
    svg.write_text(''.join(o) + '</svg>\n', encoding='utf8')
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['google-chrome', '--headless', '--no-sandbox', f'--user-data-dir={t}', '--timeout=4000', f'--window-size={W * 4},{H * 2}',
                        f'--screenshot={D / "thu-mau.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=40, check=True)


main()
