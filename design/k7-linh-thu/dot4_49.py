"""Lô 4-49 linh thú đợt 4 (thú bốn chân). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-49.md."""
import hoa_van_co as HV
from dot4 import lien_khoi, thuon_d
from thu5 import *


def thanh_lang():
    """1221: lang thú toàn thân xanh nhạt, mắt bích lục, nanh (DB, phiếu)."""
    return soi('#9CCDBE', '#5E9486', '#EEF8F2', '#1FA06A')


def hong_lang():
    """1221: chỉ có tên. Sói hồng đỏ, mắt vàng cam."""
    return soi('#D8707A', '#9A3E50', '#FBE3E0', '#F2A03A')


def hoang_lang():
    """1221: chỉ có tên. Sói vàng đất, mắt nâu."""
    return soi('#D9A940', '#97702A', '#FBEFCB', '#8A4A24')


def chien_loc():
    """1229: "một chiến thú hình thù tựa con hươu". Hươu nâu xám có gạc, thêm yên cưỡi vì là tọa kỵ."""
    F, DM, S = '#9C7C5C', '#66503A', '#E8D6B8'
    return yen(duoi_cut(thu((F, DM, S), dau_huou(F, S, '#4A2E1A'), 'cl9', y_dau=-172, guoc='#3A3230', bo_nguc=True)))


def phi_lang():
    """1238: đàn phi lang bay phun phong nhận. Sói xám lam hai cánh lông vũ bằng nhau, đang bay nên không bóng đất."""
    F, DM, S = '#8C9CB0', '#55647A', '#EAF0F5'
    cv = canh_vu(('#AEBBCB', '#8C9CB0', '#6E7F96', '#55647A'), '#E4ECF3')
    s = soi(F, DM, S, '#F2C23A', sau=canh_o(cv, -58, -140, .88, True, 4), tren=canh_o(cv, 58, -140, .88, goc=4))
    return G.dat(20, -44, .98, G.bo(s, 'cx="14" cy="0" rx="122"'))


def ngan_dau():
    """1268: "Còn có một loại cổ thú gọi là Ngân Đầu Thú", ẩn trong rừng rậm, chậm chạp. Đầu lông bạc (theo tên), thân nâu rêu nặng nề, hoa văn cổ ở chân và mũi."""
    F, DM, S = '#7C7A54', '#4E4C32', '#C9C49A'
    h = dau_gau('#D3D9E0', '#F4F6F8', '#8A5A2A', '#8E98A6')
    hv = HV.doi(G.dat(41, -24, .52, HV.moc_s(), -6)) + G.dat(130, -46, .5, HV.moc_s(), 10)
    co = p('M-74,-150 L-84,-122 L-66,-126 L-62,-98 L-44,-112 L-30,-84 L-12,-102 L0,-78 L12,-102 L30,-84 L44,-112 L62,-98 L66,-126 L84,-122 L74,-150Z', '#D3D9E0', 3.2)
    mui = HV.doi(G.dat(23, 24, .3, HV.moc_s(), 78))
    return G.dat(-4, 0, 1.08, duoi_cut(thu((F, DM, S), h + mui, 'nd9', bo_nguc=True, tren_than=hv + co)))


def trong_suot():
    """1269: "lộ ra một cái miệng trong suốt dài mấy trượng, bên trong mọc đầy băng nhận trong suốt tựa như răng nanh", "hai ngân sắc nhãn châu"; hóa từ thủy đàm. Thân nước trong, trồi lên từ mặt đầm."""
    th = 'M-150,-10 C-172,-90 -164,-206 -104,-262 C-66,-300 -20,-312 20,-306 C92,-300 146,-250 156,-180 C166,-116 162,-60 150,-10Z'
    m = 'M-112,-150 C-70,-186 70,-190 116,-152 C122,-96 84,-46 0,-44 C-84,-46 -120,-96 -112,-150Z'
    rang = ''
    for i in range(9):
        t = (i + .5) / 9
        x = -104 + 210 * t
        y = -160 - 18 * math.sin(math.pi * t)
        l = 44 if i % 2 == 0 else 32
        rang += p(f'M{x - 11},{y - 8} L{x + 1},{y + l} L{x + 11},{y - 8}Z', '#F2FCFF', 2.6, ) + p(f'M{x + 1},{y - 4} L{x + 1},{y + l - 6} L{x + 8},{y - 4}Z', '#BFE4F2', 0)
        yd = -60 + 26 * abs(2 * t - 1) ** 2 * -1.6
        l = 34 if i % 2 else 24
        rang += p(f'M{x * .86 - 10},{yd + 12} L{x * .86},{yd - l} L{x * .86 + 10},{yd + 12}Z', '#F2FCFF', 2.6)
    s = f'<path d="{th}" fill="#BFE6F2" fill-opacity=".62" stroke="#4E93AE" stroke-width="3.8" stroke-linejoin="round"/>' + G.p('M-118,-196 C-108,-244 -70,-276 -30,-286 C-66,-258 -88,-230 -98,-190Z', '#FFFFFF', 0).replace('/>', ' opacity=".75"/>')
    s += G.cat(ma('ts'), m, p(m, '#5FA4C0', 0) + rang, 3.6)
    s += d.doi_(e(56, -222, 21, 19, '#DCE3EB', 3.6) + e(56, -222, 9, 12, '#8894A4', 0) + e(56, -222, 3.4, 9, '#2A2E33', 0) + e(49, -229, 4.6, 5, '#FFFFFF', 0) + n_('M28,-246 L84,-256', 5.5, '#4E93AE'))
    return G.dat(0, 0, 1, s) + nuoc(-26)


def nguu_su():
    """1339: "một đám hung thú đầu trâu mình sư tử"."""
    F, DM, S = '#C08A4A', '#7E5630', '#EACD9E'
    h = dau_trau(F, S, '#D8382A', '#D8CEB6') + d.doi_(p('M22,60 L28,86 L35,57Z', '#FFFFFF', 2.6))
    s = su_tu((F, DM, S), '#7A4A28', '#57331A', '#D8382A')
    i, j = s.index(d.DAU01) + len(d.DAU01), s.rindex('</g></g>')
    return d.T(G.bo(s[:i], 'M-28,-100') + bom_tron('#7A4A28', '#57331A') + G.dat(0, -160, .9, h) + s[j:])


def bom_tron(F, NET, N=16):
    """Vòng bờm sư tử không tai, tâm (0,-158)."""
    b = bom_su_tu(F, NET, F, N=N)
    ds = re.findall(r'<path d="[^"]*"[^>]*/>', b)
    return ''.join(ds[:2])


def bat_dien():
    """1380: chỉ có tên (Bát Diện: tám mặt). Thú xám đá, một mặt lớn ở giữa, bảy mặt nhỏ mọc liền thành vòng quanh."""
    F, DM, S = '#8E8494', '#5A5264', '#D9D0DC'
    def mat(k, c):
        return p('M0,-60 C40,-60 62,-34 60,0 C58,36 34,58 0,58 C-34,58 -58,36 -60,0 C-62,-34 -40,-60 0,-60Z', c, 3.6 / k) + d.doi_(e(23, -8, 10, 12, '#F2C23A', 3 / k) + e(23, -7, 4, 7, '#1A1C20', 0) + n_('M10,-24 L38,-32', 5 / k ** .5)) + p('M-8,14 L8,14 L0,24Z', '#2A2326', 0) + n_('M-22,36 Q0,46 22,36', 3 / k ** .7)
    dau = ''.join(G.dat(78 * math.sin(a), -8 - 76 * math.cos(a), .66, mat(.76, '#A89EAE' if i % 2 else '#7C7284'), math.degrees(a) * .35) for i, a in sorted(((i, math.radians(-132 + 44 * i)) for i in range(7)), key=lambda q: -abs(q[0] - 3)))
    return duoi_cut(thu((F, DM, S), e(0, -8, 84, 84, DM) + dau + mat(1, F), 'bd9', k_dau=1.02, y_dau=-172, bo_nguc=True))


def bang_sat_vat():
    """1383-1384: yêu vật cấp thấp ẩn nặc dưới băng, "mấy hắc sắc yêu vật". Thú đen lam trồi nửa mình khỏi lớp băng đen."""
    F, DM, S = '#3E4658', '#262C3A', '#6E7C94'
    s = sang_vien(d.T(G.bo(thu_goc((F, DM, S), '#7FE0F2'), 'M-11,-232', 'cx="14" cy="0" rx="122"')), '#1A1E28')
    bang = p('M-190,-10 L-160,-44 L-112,-34 L-84,-58 L-40,-40 L-4,-62 L36,-40 L84,-60 L118,-38 L164,-48 L192,-12 L150,14 L70,8 L8,18 L-66,8 L-140,14Z', '#4A5A72') + p('M-160,-44 L-112,-34 L-122,2 L-140,14 L-190,-10Z M-84,-58 L-40,-40 L-54,8 L-66,8 L-112,-34Z M36,-40 L84,-60 L118,-38 L92,8 L70,8Z', '#6A7E9A', 0) + n_('M-160,-44 L-122,2 M-84,-58 L-54,6 M-4,-62 L8,16 M84,-60 L92,8 M164,-48 L150,12', 2.4, '#A8C4DC')
    return f'<clipPath id="bsv"><path d="M-300,-500 H300 V-14 H-300Z"/></clipPath><g clip-path="url(#bsv)">{G.dat(0, 26, 1, s)}</g>' + bang


def hac_te():
    """1383: hắc tê yêu, giống trâu cao vài chục trượng, da cứng (DB). Tê giác đen xám."""
    return G.dat(-4, 0, 1.12, sang_vien(te('#4C4E5A', '#2E303A', '#74778A', '#D8382A', '#C9C0AC', '#8A8270'), '#1C1D24'))


def minh_ha():
    """1415: "chủ nhân của xúc tu" bị kéo ra: cầu thịt không mặt, miệng lớn, 7-8 xúc tu (DB). Thịt tím hồng tự chọn; tám xúc tu mọc quanh thân dưới."""
    F, DM, S = '#A86478', '#6E3A50', '#D49AA6'
    xt = lambda ds, c: lien_khoi([thuon_d(*q) for q in ds], c, 3.4)
    sau = [((-70, -120), [(-130, -110, -170, -150, -178, -210), (-182, -240, -200, -250, -206, -236)], 40), ((70, -120), [(130, -110, 170, -150, 178, -210), (182, -240, 200, -250, 206, -236)], 40),
           ((-40, -90), [(-60, -50, -70, -20, -96, 2), (-108, 12, -122, 8, -122, -4)], 38), ((40, -90), [(60, -50, 70, -20, 96, 2), (108, 12, 122, 8, 122, -4)], 38)]
    tr = [((-84, -130), [(-140, -90, -160, -70, -186, -58), (-200, -50, -210, -62, -204, -74)], 42), ((84, -130), [(140, -90, 160, -70, 186, -58), (200, -50, 210, -62, 204, -74)], 42),
          ((-22, -84), [(-24, -50, -10, -20, -26, 6), (-34, 18, -48, 14, -48, 2)], 40), ((26, -84), [(26, -46, 44, -24, 32, 6), (26, 18, 12, 16, 12, 4)], 40)]
    gan = n_('M-90,-250 C-70,-262 -60,-250 -44,-266 M50,-276 C66,-262 80,-266 92,-246 M-112,-200 C-100,-206 -96,-196 -88,-202 M94,-196 C104,-204 112,-196 116,-206', 4, DM)
    m = 'M-72,-196 C-44,-222 44,-222 72,-196 C78,-150 46,-118 0,-118 C-46,-118 -78,-150 -72,-196Z'
    rang = ''.join(p(f'M{x - 8},-222 L{x},{-184 - abs(x) * .16:.0f} L{x + 8},-222Z', '#F6EFDC', 2.4) for x in range(-56, 57, 16)) + ''.join(p(f'M{x - 8},-108 L{x},{-146 + abs(x) * -.1:.0f} L{x + 8},-108Z', '#F6EFDC', 2.4) for x in range(-48, 49, 16))
    tron = 'M-122,-186 A122,116 0 1 1 122,-186 A122,116 0 1 1 -122,-186Z'
    return bong_dat(120) + xt(sau, DM) + lien_khoi([tron] + [thuon_d(*q) for q in tr], F, 3.6, '#2A2E33') + gan + G.cat(ma('mh'), m, p(m, '#4A1220', 0) + rang, 4) + p('M-86,-226 C-74,-252 -40,-272 -6,-276 C-36,-262 -58,-246 -70,-222Z', S, 0)


def hai_thu_bien_di():
    """1486: "Từ xa nhìn lại giống như một đầu cự kình"; 1492: "có rất nhiều vảy, phía trên đầu lại có một cái sừng màu vàng cùng một đôi xúc tua thật dài", hơi giống đầu rồng."""
    F, B, DM = '#4A8290', '#DCEBE6', '#2C5864'
    vay = ''.join(n_(f'M{x},{y} q9,13 18,0', 2.6, DM) for r in range(7) for c in range(16) for x, y in ((-40 + c * 18 + (9 if r % 2 else 0), -224 + r * 17),) if y < -86 - max(0, x - 40) * .55 and y > -228 + abs(x) * .06)
    s = ca_voi(F, B, DM, 'htb')
    T = re.search(r'clipPath id="htb-b"[^>]*><path d="([^"]+)"', s).group(1)
    v = f'<clipPath id="htbv"><path d="{T}"/></clipPath><g clip-path="url(#htbv)">{G.dat(30, 0, 1, vay)}</g>'
    m = d.doi_(e(38, 0, 11, 11, '#F2C23A', 3) + e(38, 1, 3.6, 8, '#17191F', 0) + e(35, -4, 2.4, 2.8, '#FFFFFF', 0) + p('M20,-16 C32,-28 48,-28 62,-22 C50,-20 40,-16 28,-10Z', DM, 0)) + n_('M-50,34 Q0,56 50,34', 4) + d.doi_(p('M26,44 L31,58 L38,40Z', '#FFFFFF', 2.2) + e(12, 18, 3.6, 4.6, '#17191F', 0))
    sung = p('M-16,-52 C-18,-92 -10,-130 6,-158 C16,-124 20,-88 17,-54 Q0,-42 -16,-52Z', '#F0BE3A') + n_('M-16,-74 Q2,-66 18,-76 M-12,-100 Q4,-94 17,-102', 3, '#A87A1E')
    rau = ''.join(dai_thon(bez(*q), 13, '#7FC0C4', '#2A2E33', 3, 1, .6) for q in (((-40, 22), (-74, 34, -96, 20, -104, 50), (-110, 80, -84, 96, -96, 132)), ((40, 22), (80, 40, 70, 84, 96, 100), (120, 112, 134, 96, 126, 78))))
    return G.dat(-8, -44, .88, s + v + G.dat(-66, -150, 1, rau + m + sung))


DS = [('Thanh Lang thú', thanh_lang), ('Hồng Lang', hong_lang), ('Hoàng Lang', hoang_lang), ('Chiến thú hình hươu', chien_loc), ('Phi Lang', phi_lang), ('Ngân Đầu Thú', ngan_dau),
      ('cự thú trong suốt', trong_suot), ('hung thú đầu trâu mình sư tử', nguu_su), ('Bát Diện Thú', bat_dien), ('băng sát yêu vật', bang_sat_vat), ('hắc tê yêu', hac_te),
      ('Minh Hà chi linh', minh_ha), ('Hải Thú biến dị', hai_thu_bien_di)]
