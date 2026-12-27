"""Hàm thú bốn chân thêm cho đợt D (lô 4-46 đến 4-51). Gồm cả thu4, chim4, bo4."""
import math

from thu4 import *

DUOI01 = 'C144,-172 149,-180 152,-192C158,-212 152,-236 142,-250C138,-240 134,-230 133,-220C133,-198 128,-180 118,-168'
DUOI_NGAN = 'C146,-172 152,-178 160,-182C162,-174 156,-166 146,-162C136,-164 126,-166 118,-168'
_id = [0]


def ma(t='t5'):
    _id[0] += 1
    return f'{t}{_id[0]}'


def duoi_cut(s, moi=DUOI_NGAN):
    """Khung 01: thay đuôi dài mảnh bằng đuôi ngắn, liền đường bao thân."""
    return s.replace(DUOI01, moi)


def trong_dau(s, them):
    """Chèn lên trên cùng của nhóm đầu khung 01 (trước hai thẻ đóng nhóm)."""
    i = s.rindex('</g></g>')
    return s[:i] + them + s[i:]


def soi(than, dam, yem, mat, *, dau_them='', sau='', tren='', duoi=True):
    """Sói theo form lang() đã chốt. dau_them: chèn trên mặt (trán ở (0,-204)); sau / tren: lớp sau / trước thân, toạ độ nhóm thân."""
    s = G.to(G.doc('01'), {'#F0B72F': than, '#B9822A': dam, '#FFE08A': yem, '#D3DBE6': mat})
    s = d.mat_tron(d.dau_soi(s, yem), mat, .75)
    if duoi:
        s = G.sau(s, 'M116,-114', d.duoi_bong(than, dam))
    s = trong_dau(d.lang(s, than, yem), dau_them)
    if sau:
        s = G.truoc(s, '<path d="M-40,-128', sau)
    if tren:
        s = s.replace(d.DAU01, tren + d.DAU01, 1)
    return d.T(s)


def te(than, dam, sang, mat='#1E2A36', sung='#ECE4D0', ngan='#B9AC8E', tai=None):
    """Tê giác theo han_thuy_te() đã duyệt, đổi màu."""
    s = G.to(d.han_thuy_te(), {'#7E9AB2': than, '#4E6680': dam, '#AFC4D6': sang, '#1E2A36': mat, '#ECE4D0': sung, '#B9AC8E': ngan, '#3A4A5C': tai or dam})
    return s.replace('nep-te', ma('nepte'))


def bo_gac(h, GAC='#CDB489'):
    """Đầu hươu bỏ hai gạc."""
    g_ = 'M18,-52 C26,-78 46,-92 44,-130 M30,-76 C46,-80 62,-86 66,-106 M42,-98 C34,-108 30,-116 30,-128'
    return h.replace(d.doi_(nen(g_, 8.6, GAC)), '', 1)


def sung_giua(F, NGAN, h=90, w=13, y=-46):
    """Một sừng dài giữa trán, chân tròn nằm trên mặt trán."""
    s = p(f'M{-w},{y} C{-w * .8:.0f},{y - h * .5:.0f} -4,{y - h * .85:.0f} 3,{y - h} C{w * .6:.0f},{y - h * .8:.0f} {w},{y - h * .5:.0f} {w},{y} Q0,{y + 11} {-w},{y}Z', F)
    return s + n_(''.join(f'M{-w * (1 - .8 * t):.1f},{y - h * t:.0f} Q1,{y - h * t + 6:.0f} {w * (1 - .7 * t):.1f},{y - h * t - 2:.0f} ' for t in (.2, .42, .62)), 2.6, NGAN)


def dau_tho(F, TAI, mat, mom='#FFFFFF'):
    """Đầu thỏ nhìn thẳng, tâm (0,0): hai tai dài dựng, má tròn, mũi nhỏ, hai răng cửa."""
    s = d.doi_(p('M12,-48 C6,-96 16,-140 38,-152 C58,-138 60,-92 46,-42Z', F) + p('M24,-56 C20,-94 26,-124 38,-134 C48,-122 48,-90 38,-52Z', TAI, 0))
    s += p('M0,-62 C44,-62 74,-34 74,2 C74,40 42,62 0,62 C-42,62 -74,40 -74,2 C-74,-34 -44,-62 0,-62Z', F)
    s += p('M0,14 C22,12 34,24 32,38 C28,54 12,58 0,58 C-12,58 -28,54 -32,38 C-34,24 -22,12 0,14Z', mom, 0)
    s += d.doi_(e(36, -4, 12, 15, mat, 3.2) + e(36, -3, 6, 9, '#1A1C20', 0) + e(32, -10, 3.4, 4.2, '#FFFFFF', 0) + n_('M36,30 L68,24 M36,38 L66,40', 2.2))
    return s + p('M-8,42 L-7,55 L7,55 L8,42Z', '#FFFFFF', 2.4) + n_('M0,42 V55', 2) + p('M-8,20 Q0,15 8,20 Q5,29 0,30 Q-5,29 -8,20Z', '#D8707A', 2.4) + n_('M0,30 V37 M-14,38 Q-6,46 0,37 Q6,46 14,38', 2.8)


def ngoi(F, B, DM, dau, *, sau='', y_dau=-176, k_dau=.92, them=''):
    """Thú nhỏ ngồi nhìn thẳng (thỏ, thú con): thân quả lê, bụng sáng, hai chân trước chống giữa, hai bàn chân sau chìa ra."""
    th = 'M0,-150 C40,-148 62,-116 74,-76 C84,-40 74,-8 44,-2 L-44,-2 C-74,-8 -84,-40 -74,-76 C-62,-116 -40,-148 0,-150Z'
    s = bong_dat(92) + sau + p(th, F) + G.cat(ma('ngoi'), th, e(0, -58, 40, 62, B, 0), 3.6)
    s += d.doi_(n_('M50,-64 C70,-48 72,-24 58,-8', 3, DM) + p('M30,-16 C46,-24 76,-20 82,-8 C84,2 76,6 62,6 L36,6 C24,4 22,-10 30,-16Z', F))
    s += d.doi_(p('M6,-84 C6,-50 4,-26 3,-10 C2,4 12,8 20,7 C30,6 32,-4 30,-14 C32,-40 34,-60 34,-82', F) + n_('M12,5 V-4 M21,5 V-4', 2.4))
    return s + them + G.dat(0, y_dau, k_dau, dau)


def chuot(F, DM, S, dau, k=.86, **kw):
    """Chuột trên thân khung 01, đuôi trơn dài mảnh."""
    return G.dat(8, 0, k, thu((F, DM, S), dau, ma('ch'), y_dau=-164, bo_nguc=True, **kw))


def hai_nua(a, b, x=0):
    """Con vật chia đôi màu: nửa trái a, nửa phải b (cùng hình)."""
    m = ma('nua')
    return (f'<clipPath id="{m}a"><rect x="-300" y="-500" width="{300 + x}" height="600"/></clipPath><clipPath id="{m}b"><rect x="{x}" y="-500" width="300" height="600"/></clipPath>'
            f'<g clip-path="url(#{m}a)">{a}</g><g clip-path="url(#{m}b)">{b}</g>')


def tren_minh(s, hinh, moc='M-40,-128'):
    """Hoa văn, giáp cắt theo thân khung 01 (toạ độ nhóm thân: lưng y -168, bụng -80, x -60..168), nằm trên thân, dưới đuôi xù và đầu."""
    return G.sau(s, moc, G.cat(ma('tm'), G.duong(s, moc), hinh, 3.6))


GIAP = 'M22,-210 L190,-210 L190,-84 C164,-66 126,-66 104,-84 C84,-66 52,-64 34,-84 C24,-112 20,-150 22,-210Z'


def giap(F='#3A3F4A', RIA='#8A93A2', them=''):
    """Áo giáp phủ lưng và ngực, ba phiến sườn có nẹp viền; dùng với tren_minh()."""
    s = p('M-70,-140 L70,-140 C66,-100 40,-74 0,-62 C-40,-74 -66,-100 -70,-140Z', F, 0) + n_('M-70,-122 C-56,-90 -34,-72 0,-62 C34,-72 56,-90 70,-122', 6, RIA)
    return s + p(GIAP, F, 0) + n_('M34,-84 C52,-64 84,-66 104,-84 C126,-66 164,-66 190,-84 M104,-84 C112,-110 112,-140 104,-190', 6, RIA) + them


def vay_lung(F, SANG, y1=-104):
    """Mảng lân giáp phủ lưng; dùng với tren_minh()."""
    s = ''
    for r in range(5):
        for c in range(13):
            x, y = 26 + c * 13 + (6.5 if r % 2 else 0), y1 - r * 14
            s = p(f'M{x - 9},{y - 12} L{x + 9},{y - 12} L{x + 8},{y + 2} L{x},{y + 9} L{x - 8},{y + 2}Z', F if (r + c) % 3 else SANG, 2) + s
    return s


def trung(F, DM, S, them='', k=1):
    """Một quả trứng đứng trên đất."""
    t_ = 'M0,-196 C52,-196 84,-122 84,-76 C84,-28 48,0 0,0 C-48,0 -84,-28 -84,-76 C-84,-122 -52,-196 0,-196Z'
    v = p('M30,-210 C60,-130 62,-50 6,10 L110,10 L110,-210Z', DM, 0) + them + e(-34, -132, 14, 28, S, 0, ex='transform="rotate(22 -34 -132)"')
    return bong_dat(80) + G.dat(0, 0, k, p(t_, F) + G.cat(ma('tr'), t_, v, 4))


def tom(F, DM, S, mat, mot_mat=False):
    """Tôm nhìn nghiêng, đầu trái, thân cong xuống đuôi quạt; ba mắt mỗi bên; hai càng lớn. Thân treo trong nước, tâm (0,-170)."""
    s = ''
    rau = n_('M-96,-232 C-140,-300 -70,-352 20,-344 M-100,-222 C-168,-262 -196,-226 -200,-160', 4.4, '#2A2E33') + n_('M-96,-232 C-140,-300 -70,-352 20,-344 M-100,-222 C-168,-262 -196,-226 -200,-160', 1.8, S)
    chan = ''.join(nen(f'M{x},-142 L{x + 9 - i * 3},-{106 - i * 2} L{x - 22 + i * 5},-{66 + (i % 2) * 7}', 7 - i * .3, DM) for i, x in enumerate((-64, -40, -16, 8, 30)))
    boi = ''.join(p(f'M{x - 9},{y} C{x - 16},{y + 26} {x - 8},{y + 40} {x + 2},{y + 44} C{x + 12},{y + 30} {x + 13},{y + 12} {x + 9},{y}Z', S, 3) for x, y in ((56, -148), (82, -134), (102, -112)))
    dot = [(28, -190, 47, -4), (62, -178, 45, 16), (92, -154, 42, 36), (112, -122, 38, 60), (118, -88, 32, 84), (108, -56, 26, 108)]
    duoi = ''.join(G.dat(92, -34, 1, p('M-8,-6 C-20,24 -14,50 0,62 C14,50 20,24 8,-6Z', F if i % 2 else S, 3.4) + n_('M0,4 V44', 2.4, DM), r) for i, r in enumerate((118, 28, 94, 50, 72)))
    than = ''.join(G.dat(x, y, 1, p(f'M-24,{-r} C-6,{-r - 6} 16,{-r - 4} 24,{-r + 6} C30,{-r * .3:.0f} 28,{r * .5:.0f} 16,{r * .8:.0f} C2,{r} -14,{r} -24,{r * .8:.0f}Z', F) + n_(f'M12,{-r + 6} C18,{-r * .3:.0f} 16,{r * .4:.0f} 8,{r * .7:.0f}', 3, DM), g) for x, y, r, g in reversed(dot))
    dau = p('M46,-236 C10,-252 -52,-250 -92,-238 L-156,-250 L-104,-216 C-112,-196 -108,-172 -92,-156 C-56,-136 10,-132 46,-142 C60,-170 60,-208 46,-236Z', F) + n_('M34,-228 C46,-204 46,-172 34,-150 M-70,-160 C-40,-150 -10,-148 14,-152', 3, DM) + p('M-92,-238 L-156,-250 L-104,-216 L-60,-222Z', DM, 3.2)
    m = ''.join(e(x, y, r, r, mat, 3) + e(x - 1, y, r * .45, r * .55, '#17191F', 0) + e(x - 3, y - 3, r * .24, r * .24, '#FFFFFF', 0) for x, y, r in (((-80, -202, 13),) if mot_mat else ((-84, -204, 11), (-60, -210, 9.5), (-39, -212, 8))))
    cang = lambda: nen('M-58,-150 L-92,-122 L-116,-134', 17, F) + G.dat(-120, -134, 1, p('M8,20 C-18,28 -46,18 -66,-8 C-72,-24 -70,-40 -62,-52 C-56,-34 -44,-22 -26,-18 C-34,-34 -34,-52 -24,-66 C-8,-52 14,-30 20,-6 C20,8 16,16 8,20Z', F) + n_('M-20,8 C-36,4 -48,-6 -54,-18', 3, S))
    return rau + G.dat(34, -26, .82, cang(), 22) + duoi + boi + chan + than + dau + m + cang()


def soi_nhieu(than, dam, yem, mat, cac, *, mat3=None, tren=''):
    """Sói nhiều đầu gắn thẳng vào thân: cac = [(x, y, cỡ, nghiêng)...] vẽ từ sau ra trước (tâm đầu); mat3: màu mắt thứ ba."""
    s = soi(than, dam, yem, mat, dau_them=mat_thu_ba(0, -205, .72, mat3) if mat3 else '')
    i, j = s.index('<g transform="translate(0,-6)">'), s.rindex('</g></g>', 0, s.rindex('<path d="M138,-272 C146'))
    n = len('<g transform="translate(0,-6)">')
    h, than_ = s[i + n:j], s[:i + n]
    than_ = re.sub(r'<path d="M-28,-100[^>]*/>', '', than_)
    k_ = lambda q: re.sub(r'(id="|url\(#)(ma-[0-9A-F]+)', rf'\g<1>\g<2>{q}', h)      # mỗi đầu một id clip
    return than_ + ''.join(G.dat(x, y, 1, G.dat(0, 160 * k, k, k_(q)), g) for q, (x, y, k, g) in enumerate(cac)) + s[j:]


def yen(s, F='#6A3A3A', NEP='#D8B25A'):
    """Yên cưỡi: chữ U rộng bám viền lưng, cắt theo thân khung 01."""
    u = p('M50,-215 C54,-160 50,-136 54,-118 C58,-98 104,-98 110,-118 C115,-136 112,-160 116,-215Z', F, 3.4) + n_('M57,-200 C60,-160 57,-138 61,-122 C65,-106 98,-106 103,-122 C107,-138 105,-160 109,-200', 3, NEP)
    return tren_minh(s, u)


def duoi_ngua(F, NET):
    """Đuôi ngựa: chùm lông rủ sau hông, chèn sau thân (sau_than)."""
    return p('M140,-168 C170,-176 186,-150 184,-112 C183,-84 192,-62 180,-34 C172,-44 168,-48 164,-46 C166,-34 160,-24 152,-18 C150,-48 140,-70 146,-104 C149,-126 146,-146 134,-152Z', F) + n_('M156,-158 C170,-140 164,-108 166,-72 M168,-150 C178,-126 174,-96 178,-62', 2.6, NET)


def ho_ly(F, DM, S, mat, *, duoi=((0, 1),), CHOP=None):
    """Hồ ly trên form sói: đuôi xù theo (góc, cỡ) quanh hông."""
    s = soi(F, DM, S, mat, duoi=False)
    b = d.duoi_bong(CHOP or F, DM)
    q = ''.join(f'<g transform="rotate({g} 126 -166) translate(126,-166) scale({k}) translate(-126,166)">{b}</g>' for g, k in duoi)
    s = duoi_cut(s, 'C144,-170 144,-166 140,-164C132,-166 126,-167 118,-168')
    s = s.replace('<path d="M-40,-128', q + '<path d="M-40,-128', 1)
    i = s.rindex('<path d="M138,-272')      # chóp đuôi của form lang: bỏ, vì đuôi vẽ riêng
    a = s.rindex('<g transform="translate(-30,0)', 0, i)
    return s[:a] + s[s.index('</g>', i) + 4:]
