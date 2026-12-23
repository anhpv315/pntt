"""Bộ phận ghép thêm cho khung A: tóc (sau + dinh + mai + cai), mặt, râu, lớp áo, vật mang theo.
Import file này là các bộ phận tự đăng ký vào ve_nhan_vat; người dùng tóc ghép khai kieu='ghep'."""
import ve_nhan_vat as v
def toi_mau(m, k=.78): return '#' + ''.join(f'{int(int(m[i:i+2], 16)*k):02X}' for i in (1, 3, 5))
from ve_nhan_vat import p, el, both, net, LINE, GOLD, S
NGOAI = 'C-108,40 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 108,40'  # vành ngoài mái nữ
BONG = '#5A5560'  # nét trong tóc

# ---- tóc sau lưng (đầu r=100, n = độ dài tới lưng)
v.SAU_TOC.update(
    khong=lambda c, n: '',
    dai=lambda c, n: p(f'M-100,-20 C-112,40 -104,{n-40} -78,{n} Q0,{n+22} 78,{n} C104,{n-40} 112,40 100,-20Z', c.toc),
    vai=lambda c, n: p('M-98,-20 C-106,40 -100,88 -80,112 Q0,124 80,112 C100,88 106,40 98,-20Z', c.toc),
    song=lambda c, n: p('M-98,-20 C-124,20 -96,50 -118,88 C-134,120 -100,140 -112,178 Q-60,206 0,196 Q60,206 112,178 C100,140 134,120 118,88 C96,50 124,20 98,-20Z', c.toc),
    duoi_thap=lambda c, n: p('M-98,-20 C-106,40 -96,84 -66,100 L66,100 C96,84 106,40 98,-20Z', c.toc) + p('M40,70 C96,76 124,110 116,170 Q112,204 92,222 Q86,170 72,140 Q58,112 34,100Z', c.toc),
    duoi=lambda c, n: p('M-2,-112 C20,-172 96,-172 128,-112 C156,-56 150,20 168,66 C138,56 124,36 118,12 C116,40 122,58 128,74 C92,56 88,0 78,-40 C66,-80 34,-92 -2,-112Z', c.toc),
    bim=lambda c, n: both(p('M70,30 C112,50 116,90 104,120 C112,146 104,170 92,190 C78,172 74,150 82,124 C66,96 60,60 56,40Z', c.toc) + p('M80,118 L108,122 L106,134 L78,130Z', c.dai)),
    xu=lambda c, n: p('M-96,-60 L-128,-34 L-112,-22 L-136,14 L-112,20 L-126,58 L-98,58 L-96,92 L-60,84 L60,84 L96,92 L98,58 L126,58 L112,20 L136,14 L112,-22 L128,-34 L96,-60Z', c.toc))
# ---- búi trên đỉnh, vẽ trước mặt
def _tam_giac(c): return p('M-34,-104 L-20,-150 Q0,-176 20,-150 L34,-104Z', c.toc)
def _vong1(c): return p('M-30,-104 C-64,-150 -30,-196 6,-192 C48,-188 60,-138 26,-104Z M-8,-116 C-28,-146 -14,-172 6,-170 C28,-168 30,-138 8,-116Z', c.toc, S+' fill-rule="evenodd"')
v.DINH.update(
    khong=lambda c: '',
    bui=lambda c: el(0, -138, 36, 33, c.toc),
    nho=lambda c: el(0, -130, 28, 26, c.toc),
    cao=lambda c: p('M-44,-104 C-74,-150 -30,-186 8,-168 C44,-190 78,-142 40,-104Z', c.toc) + net('M8,-168 C-10,-150 -8,-128 4,-112', BONG, 3),
    tron=lambda c: p('M-34,-104 C-70,-128 -62,-176 -14,-180 C30,-190 72,-160 62,-124 C58,-110 48,-104 36,-102Z', c.toc) + net('M-40,-132 C-20,-160 24,-164 46,-140', BONG, 3),
    vong1=_vong1,
    vong2=lambda c: both(p('M10,-108 C4,-168 40,-190 62,-170 C84,-150 72,-112 46,-98Z M30,-116 C28,-146 42,-160 52,-150 C60,-140 54,-122 42,-112Z', c.toc, S+' fill-rule="evenodd"')),
    hai_bui=lambda c: both(el(72, -98, 33, 31, c.toc)),
    lech=lambda c: el(66, -106, 40, 34, c.toc) + net('M44,-112 Q66,-132 90,-114', BONG, 3),
    thap=lambda c: both(el(92, 52, 26, 30, c.toc) + net('M82,40 Q96,46 102,62', BONG, 3)),
    tam_giac=_tam_giac,
    buom=lambda c: both(p('M14,-104 C30,-150 84,-168 108,-140 C122,-112 84,-92 44,-92Z', c.toc) + net('M40,-112 Q66,-136 90,-130', BONG, 3)),
    ba_chom=lambda c: p('M-15,-100 C-26,-124 -14,-140 0,-150 C14,-140 26,-124 15,-100Z', c.toc) + both(p('M66,-78 C78,-108 98,-110 112,-104 C112,-84 106,-70 88,-56Z', c.toc)))
# ---- mái trước trán
def _nu(trong): return lambda c: p(f'M-88,92 {NGOAI} 88,92 {trong} -88,92Z', c.toc)
def _nam(trong): return lambda c: p(f'M-90,64 C-104,30 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,30 90,64 {trong} -90,64Z', c.toc)
v.MAI.update(
    giua=_nu('C74,60 82,20 72,-6 C46,-16 14,-40 0,-72 C-14,-40 -46,-16 -72,-6 C-82,20 -74,60'),
    bang=lambda c: _nu('C76,60 82,20 77,-14 Q0,-30 -77,-14 C-82,20 -76,60')(c) + net('M-40,-48 L-44,-24 M0,-52 L0,-28 M40,-48 L44,-24', BONG, 3),
    bay=_nu('C76,60 84,20 77,-8 C62,-20 48,-44 42,-72 C20,-36 -30,-12 -73,-2 C-82,20 -76,60'),
    lech=_nam('C82,40 82,10 74,-12 C48,-18 10,-34 -16,-66 C-26,-38 -50,-18 -74,-10 C-82,10 -82,40'),
    nguoc=_nam('C84,30 84,-2 78,-22 C58,-66 24,-74 0,-72 C-24,-74 -58,-66 -78,-22 C-84,-2 -84,30'),
    chop=_nam('C84,30 84,-2 78,-22 C60,-52 26,-62 0,-34 C-26,-62 -60,-52 -78,-22 C-84,-2 -84,30'),
    ngan=lambda c: p('M-92,24 C-112,-20 -104,-116 0,-118 C104,-116 112,-20 92,24 L82,-12 Q62,-44 34,-40 L18,-52 L0,-38 L-20,-52 L-36,-40 Q-62,-44 -82,-12Z', c.toc),
    toi=lambda c: p('M-86,52 C-104,24 -112,-10 -104,-40 C-94,-92 -52,-120 4,-120 C56,-118 94,-92 104,-40 C110,-14 106,8 94,24 C92,4 88,-14 78,-30 C66,-44 54,-54 44,-70 C42,-46 30,-22 8,-6 C12,-20 14,-32 12,-44 C2,-22 -18,-4 -40,4 C-32,-8 -28,-20 -28,-32 C-40,-14 -56,-4 -72,0 C-78,14 -80,34 -86,52Z', c.toc),
    xu=lambda c: p('M-94,30 C-108,-10 -110,-40 -104,-56 L-112,-86 L-84,-88 L-78,-118 L-46,-108 L-26,-136 L0,-114 L26,-136 L46,-108 L78,-118 L84,-88 L112,-86 L104,-56 C110,-40 108,-10 94,30 C86,10 84,-8 76,-26 L54,-40 L36,-28 L16,-48 L-6,-30 L-28,-48 L-48,-28 L-76,-26 C-84,-8 -86,10 -94,30Z', c.toc),
    tre=lambda c: p('M-26,-97 C-34,-70 -16,-48 0,-42 C16,-48 34,-70 26,-97 Q0,-104 -26,-97Z', c.toc),
    troc=lambda c: '')
# ---- đồ cài, mũ; màu chính c.tram
def _mu_giap(c): return (p('M-104,40 C-128,-60 -80,-134 0,-134 C80,-134 128,-60 104,40 L82,34 C88,-10 80,-40 60,-50 L16,-44 L0,-16 L-16,-44 L-60,-50 C-80,-40 -88,-10 -82,34Z', c.tram)
                         + p('M-10,-132 L0,-176 L10,-132Z', c.tram))
def _khan_dau(c): return p('M-105,-34 C-104,-104 -56,-132 0,-132 C56,-132 104,-104 105,-34 Q0,-70 -105,-34Z', c.tram) + net('M-84,-84 Q0,-110 92,-60 M-92,-58 Q-20,-100 62,-114', LINE, 3)
v.CAI.update(
    khong=lambda c: '',
    tram=lambda c: net('M-56,-120 L56,-130', c.tram, 7),
    tram_cao=lambda c: net('M-62,-96 L72,-150', c.tram, 7),
    dai=lambda c: p('M-26,-120 L26,-120 L28,-103 Q0,-111 -28,-103Z', c.tram),
    dai_duoi=lambda c: p('M-26,-128 L26,-132 L30,-106 L-24,-102Z', c.tram),
    hoa=lambda c: ''.join(el(-62+15*x, -84+15*y, 9, 9, c.tram) for x, y in ((0, -1), (.95, -.3), (.6, .8), (-.6, .8), (-.95, -.3))) + el(-62, -84, 6, 6, GOLD, ''),
    no=lambda c: both(p('M4,-116 C22,-140 46,-138 50,-120 C48,-104 24,-100 4,-110Z', c.tram)) + el(0, -113, 9, 9, c.tram),
    no2=lambda c: both(net('M54,-78 Q70,-66 88,-72', c.tram, 7)),
    mien=lambda c: p('M-34,-98 Q0,-118 34,-98 L24,-86 L12,-94 L0,-78 L-12,-94 L-24,-86Z', c.tram),
    luoc=lambda c: p('M-34,-112 Q0,-136 34,-112 L30,-98 Q0,-114 -30,-98Z', c.tram),
    quan=lambda c: net('M-56,-124 L56,-124', c.tram, 6) + p('M-30,-104 L-34,-136 Q0,-154 34,-136 L30,-104 Q0,-112 -30,-104Z', c.tram),
    mu_cao=lambda c: p('M-44,-98 L-36,-172 Q0,-188 36,-172 L44,-98 Q0,-116 -44,-98Z', c.tram) + el(0, -138, 9, 11, '#F4EBD0'),
    khan_nho=lambda c: p('M-60,-92 L-50,-146 L50,-146 L60,-92 Q0,-112 -60,-92Z', c.tram) + net('M-55,-120 L55,-120', LINE, 3),
    mu_dao=lambda c: p('M-42,-98 L-52,-134 Q-26,-132 0,-164 Q26,-132 52,-134 L42,-98 Q0,-114 -42,-98Z', c.tram),
    khan_dau=_khan_dau, mu_giap=_mu_giap)
# ---- mặt ghép: may, nhin, mieng, mong (màu mắt), gia (nếp nhăn), ma (má hồng)
def _may(c):
    m = c.may or 'thang'; f = c.may_mau or c.toc
    return both({'thang': net('M20,-6 L50,-9'), 'kiem': p('M15,4 L62,-20 L56,-6 L18,11Z', f, ''), 'ram': p('M13,2 L56,-16 L60,-2 L17,12Z', f),
                 'xuoi': p('M18,-11 Q42,-24 64,4 Q42,-9 20,-2Z', f), 'dai': p('M16,-6 Q44,-24 66,-2 Q80,24 74,52 Q62,24 54,8 Q38,-4 18,4Z', f),
                 'cong': net('M24,-12 Q36,-18 48,-13'), 'xech': net('M22,-3 Q38,-14 54,-15'), 'lieu': net('M22,-8 Q38,-19 55,-9', f, 4), 'khong': ''}[m])
def _nhin(c):
    k = c.nhin or 'thuong'; m = c.mong
    iris = (el(35, 25, 6.5, 8, m, '') if m else '')
    sang = el(38, 16, 3, 4, '#fff', '')
    if k == 'nu': return both(el(35, 22, 9.5, 12.5, LINE, '') + iris + el(38, 17, 3, 4, '#fff', '') + net('M22,14 Q36,3 51,11 L57,5'))
    if k == 'nu_to': return both(el(36, 22, 12, 15, LINE, '') + (el(36, 26, 8, 9.5, m, '') if m else '') + el(40, 16, 4.2, 5.2, '#fff', '') + net('M22,10 Q36,0 52,9 L57,4'))
    if k == 'nu_sac': return both(el(36, 23, 10, 11.5, LINE, '') + iris + el(39, 19, 3, 3.6, '#fff', '') + net('M19,17 Q34,8 52,13 L63,3', LINE, 5))
    if k == 'sac': return both(el(35, 21, 9, 11, LINE, '') + iris + sang + net('M19,18 Q34,9 54,16', LINE, 5))
    if k == 'ti': return both(el(35, 21, 7, 7, LINE, '') + (el(35, 21, 5, 5, m, '') if m else '') + el(37, 18, 2.2, 2.6, '#fff', '') + net('M23,15 Q36,9 50,16'))
    if k == 'cuoi': return both(net('M22,22 Q36,10 50,22', LINE, 5))
    if k == 'trang': return both(el(35, 20, 11, 12, m or '#EEF1EE'))
    if k == 'doc': return both(el(37, 18, 12, 11, m or '#E3B53A') + el(37, 18, 3, 9, LINE, ''))
    return both(el(35, 20, 9, 12.5, LINE, '') + iris + sang)
def _mieng(c):
    return {'cuoi': net('M-11,54 Q1,61 13,53'), 'mim': net('M-13,56 L13,56'), 'meo': net('M-13,58 Q0,51 13,58'), 'nhech': net('M-13,54 Q4,60 18,47'),
            'toe': p('M-17,47 Q0,52 17,47 Q12,64 0,64 Q-12,64 -17,47Z', '#A3423A'), 'son': p('M-11,53 Q-4,49 0,52 Q4,49 11,53 Q0,65 -11,53Z', c.moi or '#C6453F', ''),
            'hong': net('M-10,54 Q0,62 10,54', c.moi or '#C6453F', 5), 'nanh': net('M-22,54 Q0,62 22,54') + both(p('M9,57 L14,72 L19,55Z', '#F6F1E2'))}[c.mieng or 'cuoi']
def _mat(c):
    s = _nhin(c) + _may(c) + _mieng(c)
    if c.gia: s += net('M-14,-30 Q0,-35 14,-30', '#8B7B66', 3) + both(net('M59,21 L70,17 M59,28 L70,30', '#8B7B66', 3))
    if c.gia == 2: s += both(net('M24,36 Q36,42 48,35 M50,44 Q46,56 36,64', '#8B7B66', 3)) + net('M-10,-22 Q0,-26 10,-22', '#8B7B66', 3)
    if c.ma: s += both(el(57, 44, 12, 7, '#F2A9A0', ''))
    return s
v.MAT['ghep'] = _mat
v.RAU.update(
    ba_chom=lambda c: both(p('M4,42 C16,40 30,48 34,74 C24,64 12,56 4,52Z', c.rau)) + p('M-11,76 Q0,82 11,76 Q8,116 0,138 Q-8,116 -11,76Z', c.rau),
    quai=lambda c: p('M-90,14 C-84,40 -52,40 -26,42 Q0,34 26,42 C52,40 84,40 90,14 C98,64 66,112 0,116 C-66,112 -98,64 -90,14Z', c.rau) + p('M-19,56 Q0,50 19,56 Q0,68 -19,56Z', '#8E3B34'),
    ria=lambda c: both(p('M2,42 C14,38 28,42 38,52 C26,52 12,52 2,49Z', c.rau, '')))
# ---- lớp áo (toạ độ thân)
def _giap(c):
    return both(p('M38,-205 C74,-206 102,-176 101,-142 Q76,-148 48,-168Z', c.ao2) + net('M46,-186 Q74,-182 92,-160', c.vien, 4)) + p('M-34,-194 Q0,-178 34,-194 L28,-146 Q0,-132 -28,-146Z', c.ao2) + el(0, -164, 7, 7, c.vien)
v.AO_LOT.update(
    khoac=lambda c: p('M-24,-205 L24,-205 L42,1 Q0,4 -42,1Z', c.ao2),
    vien=lambda c: p('M-94,-40 Q0,-18 94,-40 L100,-16 Q0,8 -100,-16Z', c.vien),
    vat=lambda c: p('M-6,-72 L64,-72 L50,-4 Q20,-2 6,-10Z', c.ao2))
def _van(f, xs=(-66, -18, 18, 66)): return lambda c: ''.join(f'<g transform="translate({x},{-30+abs(x)*-.06})">{f(c)}</g>' for x in xs)
def _m(c): return c.van or c.vien
v.AO_LOT.update(  # váy hai màu, hoa văn gấu áo (màu `van`)
    vay=lambda c: p('M-86,-84 Q0,-74 86,-84 L100,-16 Q0,8 -100,-16Z', c.ao2) + net('M-34,-60 L-42,-10 M34,-60 L42,-10 M0,-60 L0,-4', toi_mau(c.ao2), 3),
    hoa=_van(lambda c: ''.join(el(7*x, 7*y, 4.6, 4.6, _m(c), '') for x, y in ((0, -1), (.95, -.3), (.6, .8), (-.6, .8), (-.95, -.3))) + el(0, 0, 3, 3, '#FFF3C4', '')),
    la=_van(lambda c: ''.join(f'<path d="M0,8 C-7,0 -5,-12 0,-18 C5,-12 7,0 0,8Z" transform="rotate({g})" fill="{_m(c)}"/>' for g in (-48, 0, 48))),
    sao=_van(lambda c: f'<path d="M0,-11 L3,-3 L11,0 L3,3 L0,11 L-3,3 L-11,0 L-3,-3Z" fill="{_m(c)}"/>'),
    tuyet=_van(lambda c: net('M0,-10 L0,10 M-9,-5 L9,5 M-9,5 L9,-5', _m(c), 3.5)),
    may=_van(lambda c: net('M-14,6 Q-18,-4 -8,-5 Q-4,-14 5,-8 Q15,-8 13,2 Q10,8 4,3', _m(c), 4), (-58, 0, 58)),
    soc=lambda c: net('M-60,-66 L-72,-12 M-22,-66 L-26,-4 M22,-66 L26,-4 M60,-66 L72,-12', _m(c), 7))
v.AO_NGOAI.update(
    giap=_giap,
    ca_sa=lambda c: p('M-46,-205 L-12,-190 C2,-160 34,-138 76,-128 L82,-98 C24,-98 -46,-134 -74,-184Z', c.ao2) + el(-30, -176, 8, 8, GOLD) + el(0, -107, 17, 13, c.da),
    lua=lambda c: both(p('M46,-204 C92,-190 114,-130 102,-86 C96,-58 112,-40 108,-14 L92,-16 C94,-40 80,-56 88,-90 C94,-128 78,-170 42,-186Z', c.ao2)))
# ---- vật sau lưng
def _ran(c, m='#3F4C3C', d='#6F8A45', b='#A8B586'):  # độc xà cuộn tròn cạnh chân, ngẩng đầu nhìn thẳng
    than = p('M112,-40 C104,-74 122,-84 118,-118 L156,-118 C160,-84 174,-70 164,-40Z', m)
    bung = p('M126,-40 C120,-72 134,-86 129,-118 L146,-118 C149,-86 156,-70 150,-40Z', b, '') + net('M127,-58 L151,-58 M129,-74 L152,-74 M131,-90 L149,-90', '#7C8B5E', 3)
    cuon = p('M172,-6 Q194,-10 187,-30 Q182,-20 168,-22Z', m) + p('M84,-14 Q84,-34 134,-34 Q182,-34 182,-14 Q182,8 134,8 Q84,8 84,-14Z', m) \
        + p('M98,-40 Q98,-58 137,-58 Q174,-58 174,-40 Q174,-22 137,-22 Q98,-22 98,-40Z', m) \
        + ''.join(el(x, y, 7, 4.5, d, '') for x, y in ((104, -10), (132, -5), (160, -10), (118, -37), (152, -37)))
    dau = p('M137,-178 C158,-178 166,-164 170,-146 C174,-126 156,-112 137,-112 C118,-112 100,-126 104,-146 C108,-164 116,-178 137,-178Z', m) \
        + p('M137,-172 L144,-161 L137,-150 L130,-161Z', d, '') \
        + ''.join(el(137 + k*17, -142, 8, 9, '#F6D24A') + el(137 + k*16, -142, 2.4, 6.5, LINE, '') + net(f'M{137+k*6},-150 L{137+k*27},-157', LINE, 5) for k in (-1, 1)) \
        + net('M137,-122 L137,-110 M137,-110 L132,-103 M137,-110 L142,-103', '#D4202A', 3.5) + net('M123,-125 Q137,-118 151,-125', LINE, 3.5)
    return f'<g transform="translate(4,0) scale(.94)">{than}{bung}{cuon}{dau}</g>'
GOC = dict(xoe=((122, 108), (97, 122), (72, 138), (47, 162)), cao=((92, 96), (68, 118), (44, 146), (20, 176)), cup=((160, 128), (140, 146), (120, 146), (98, 128)))  # xoè ngang, giương cao, cụp xuống
def _long(c, goc, dai, w=19):
    d = f'M{-w*.5},0 L{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.5},0Z'
    return f'<g transform="translate(60,-150) rotate({goc}) scale(.93)">' + p(d, c.canh[0]) + p(f'M{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.1},{-dai*.7}Z', c.canh[1], '') + net(d[:-1]) + '</g>'
def _canh(c): return both(''.join(_long(c, g, d) for g, d in GOC[c.canh_kieu]))
def _canh_ve(c): return both(''.join(f'<g transform="translate(40,-160) rotate({g})">' + p(f'M0,0 C-26,-{d*.45} -20,-{d*.95} 4,-{d} C26,-{d*.9} 24,-{d*.4} 0,0Z', '#EAF4F8') + '</g>' for g, d in ((112, 132), (84, 156), (56, 166))))
def _mai_rua(c): return el(0, -120, 134, 112, '#4E5A4A') + ''.join(net(f'M{x*96},{-120+y*78} L{x*130},{-120+y*108}', '#E6E4D8', 5) for x, y in ((-1, -.3), (1, -.3), (-.96, .3), (.96, .3), (-.8, -.72), (.8, -.72)))
def _quy(x, y, k): return f'<g transform="translate({x},{y}) scale({k})" opacity=".8">' + p('M-26,34 C-36,-6 -28,-36 0,-38 C28,-36 36,-6 26,34 L13,22 L0,36 L-13,22Z', '#6C6388') + both(el(10, -8, 6, 7, '#F2D04E', '')) + '</g>'
def _lung(goc, s): return f'<g transform="translate(0,-128) rotate({goc})">{s}</g>'
def _but(c): return _lung(-58, f'<rect x="-7" y="-150" width="14" height="180" rx="5" fill="{GOLD}" {S}/>' + p('M-13,-146 C-20,-170 -4,-190 0,-204 C4,-190 20,-170 13,-146Z', '#E8E8EA') + f'<rect x="-12" y="-150" width="24" height="12" rx="3" fill="#B9BEC6" {S}/>')
def _chuy(c): return _lung(-52, f'<rect x="-7" y="-150" width="14" height="260" rx="5" fill="#4A4650" {S}/>' + both(p('M0,-196 C26,-206 42,-188 36,-170 C44,-152 24,-138 0,-146Z', '#35333C')))
def _hoa_vang(c): return ''.join(v.canh_hoa(g, d, 34, '#F0C341') for g, d in ((-84, 158), (84, 158), (-66, 146), (66, 146)))
def _hoa_vang2(c): return '<g transform="translate(0,11)">' + ''.join(v.canh_hoa(g, d, 14, '#F9DD80') for g, d in ((-96, 128), (96, 128))) + p('M-66,6 Q-34,-2 0,8 Q34,-2 66,6 Q36,22 0,18 Q-36,22 -66,6Z', '#F9DD80') + '</g>'
def _tron(m, o): return f'<circle cy="-200" r="178" fill="{m}" opacity="{o}"/>'
def _duoi(c): return p('M40,-50 C92,-4 128,-14 148,-60 L142,-80 L158,-78 L154,-102 L172,-92 C178,-36 140,24 60,2Z', c.duoi)
v.SAU.update(canh=_canh, canh_ve=_canh_ve, mai_rua=_mai_rua, but=_but, chuy=_chuy, hoa_vang=_hoa_vang, duoi=_duoi,
             sau_quy=lambda c: ''.join(_quy(*q) for q in ((-142, -120, .85), (142, -120, .85), (-150, -226, .85), (150, -226, .85), (-124, -330, .85), (124, -330, .85))),
             tui_lung=lambda c: p('M-70,-190 C-150,-214 -158,-96 -96,-76 L-40,-80Z', '#8A6B49') + net('M-128,-170 Q-104,-150 -112,-104', '#5E4630', 3) + p('M-84,-196 L-112,-222 L-88,-228 L-66,-200Z', '#8A6B49'),
             quang=lambda c: _tron(c.quang, .35) + f'<circle cy="-200" r="146" fill="{c.quang}" opacity=".55"/>',
             khoi=lambda c: both(f'<path d="M70,12 C140,24 182,4 164,-30 C190,-50 176,-92 142,-86 C140,-122 98,-126 84,-96Z" fill="{c.quang}" opacity=".5"/>' + f'<path d="M104,-20 Q128,-10 138,-28 Q142,-46 124,-46 M112,-72 Q134,-62 146,-74" fill="none" stroke="{c.quang}" stroke-width="5" stroke-linecap="round"/>'),
             ran=_ran,
             choang=lambda c: p('M-48,-200 C-104,-180 -128,-60 -134,-2 Q0,26 134,-2 C128,-60 104,-180 48,-200Z', c.ao2))
# ---- vật trước thân
tay = lambda c, x=0, y=-107: el(x, y, 16, 12, c.da)
v.TRUOC.update(hoa_vang2=_hoa_vang2,
    sach=lambda c: p('M-34,-142 Q-16,-150 0,-140 Q16,-150 34,-142 L34,-100 Q16,-108 0,-98 Q-16,-108 -34,-100Z', '#F4F7F2') + net('M0,-140 L0,-98', LINE, 3) + net('M-25,-130 L-10,-130 M-25,-120 L-10,-120 M10,-130 L25,-130 M10,-120 L25,-120', '#8FB7A6', 3) + both(el(32, -104, 11, 10, c.da)),
    the_tre=lambda c: ''.join(f'<rect x="{x}" y="-150" width="13" height="50" rx="2" fill="#C9B26B" {S}/>' for x in (-28, -14, 0, 14)) + net('M-26,-134 L25,-134', '#8A6A2C', 3) + both(el(26, -104, 11, 10, c.da)),
    guong=lambda c: el(0, -124, 32, 32, '#D9A441') + el(0, -124, 22, 22, '#FBF1C8') + net('M-10,-122 L6,-136 M-2,-114 L12,-126', '#FFFFFF', 4) + both(el(26, -104, 11, 10, c.da)),
    lang_hoa=lambda c: net('M36,-108 Q62,-140 88,-84', '#8A6B49', 6) + ''.join(el(x, y, 12, 11, '#A778D6') for x, y in ((46, -84), (64, -92), (82, -84))) + p('M34,-80 L94,-80 L84,-42 L44,-42Z', '#C49A62') + net('M38,-62 L90,-62', '#8A6B49', 3),
    trang_hat=lambda c: ''.join(el(x, y, 7, 7, '#7A3E26') for x, y in ((-42, -180), (-38, -162), (-28, -147), (-14, -137), (0, -133), (14, -137), (28, -147), (38, -162), (42, -180))),
    ngan_toa=lambda c: net('M-34,-190 Q0,-166 34,-190', '#C7CED6', 5) + p('M-20,-164 Q0,-176 20,-164 L16,-144 Q0,-132 -16,-144Z', '#DCE2E8'),
    vuot=lambda c: both(el(18, -107, 17, 13, c.da) + p('M6,-98 L4,-78 L14,-94 L16,-76 L24,-94 L30,-80 L32,-100Z', '#3B4A48')),
    tay_tran=lambda c: v.chan_tran(c),
    bao_tui=lambda c: ''.join(f'<g transform="translate({x},-66) scale(.75)">' + p('M-7,0 C-22,12 -18,34 0,34 C18,34 22,12 7,0Z', m) + '</g>' for x, m in ((-58, '#A5793F'), (-26, '#6E8A55'), (26, '#8D5B4C'), (58, '#A5793F'))))
v.TRUOC['toc_vai'] = v.toc_vat
# ---- trên mặt, trên đầu
def _na_ho(c): return (p('M-84,-34 L-78,-74 L-48,-60 Q0,-74 48,-60 L78,-74 L84,-34 C92,40 54,92 0,94 C-54,92 -92,40 -84,-34Z', '#E9A13B') + both(p('M12,20 Q36,2 62,14 Q44,34 12,20Z', '#1E1F24') + el(36, 17, 5, 5, '#fff', '') + net('M58,-28 L36,-22 M76,2 L62,4 M74,34 L56,38', LINE, 6))
                       + net('M-14,-52 L14,-52 M0,-60 L0,-32 M-12,-38 L12,-38', LINE, 6) + p('M-12,40 L12,40 L0,52Z', LINE, '') + net('M-24,64 Q0,54 24,64') + both(p('M12,60 L17,74 L22,63Z', '#fff')))
v.NEN_DAU.update(tai_gau=lambda c: both(el(72, -92, 30, 30, c.toc) + el(72, -90, 15, 15, '#B9A79A', '')),
                 la_sam=lambda c: net('M0,-112 L0,-150', '#4C8A3F', 6) + ''.join(f'<g transform="translate(0,-146) rotate({g})">' + p('M0,0 C-16,-16 -14,-42 0,-54 C14,-42 16,-16 0,0Z', '#6DB55A') + '</g>' for g in (-72, 72, 0)))
v.DAU.update(
    canh_giac=lambda c: both(p('M38,-98 C42,-128 56,-146 78,-158 C82,-134 78,-112 66,-86Z', c.sung)),
    gac_giao=lambda c: both(net('M40,-100 Q46,-134 76,-160 M54,-134 L88,-128', LINE, 17) + net('M40,-100 Q46,-134 76,-160 M54,-134 L88,-128', c.sung, 10)),
    vay=lambda c: both(net('M56,40 Q63,50 70,40 M66,28 Q73,38 80,28 M50,54 Q57,64 64,54', c.vay, 5)),
    linh_van=lambda c: net('M-70,30 L-54,36 L-66,46 L-50,54', '#D9A92E', 5) + net('M70,30 L54,36 L66,46 L50,54', '#9FB0C2', 5),
    xam_xanh=lambda c: both(net('M70,-4 Q56,8 66,22 Q50,32 62,46 Q46,54 50,68', '#3E8E6E', 5)),
    seo=lambda c: net('M20,-34 L62,48', '#A8483C', 6) + net('M30,-6 L42,-12 M42,18 L54,12 M52,38 L63,32', '#A8483C', 4),
    not_ruoi=lambda c: el(24, 47, 5, 5, '#D4202A', ''),
    phu_do=lambda c: net('M0,-52 L0,-26 M-8,-44 Q0,-36 8,-44 M-7,-32 L7,-32', '#D4202A', 5),
    ban_tim=lambda c: v.da_tran('#8D5BD0', '#D9C2F5'),
    ban_luc=lambda c: v.da_tran('#3FB07A', '#C9F5DC'),
    na_bac=lambda c: p('M-80,-14 Q-40,-32 0,-26 Q40,-32 80,-14 C84,18 74,42 50,42 Q22,42 0,28 Q-22,42 -50,42 C-74,42 -84,18 -80,-14Z', '#D3DAE3') + both(p('M16,16 Q36,0 60,10 Q50,30 16,16Z', '#fff') + el(38, 14, 7.5, 7.5, LINE, '') + el(40, 11, 2.4, 2.8, '#fff', '')),
    na_trang=lambda c: p('M-80,-20 Q0,-44 80,-20 C86,44 48,88 0,90 C-48,88 -86,44 -80,-20Z', '#F5F4F0') + both(p('M16,22 Q36,8 58,18 Q40,32 16,22Z', LINE) + net('M62,-6 Q50,-16 38,-8 M62,44 Q50,58 34,56', '#A9B4C2', 4)) + net('M0,-22 L0,-2 M-9,-12 L9,-12', '#A9B4C2', 4),
    na_ho=_na_ho,
    mat_giap=lambda c: p('M-88,-40 Q-60,-84 0,-88 Q60,-84 88,-40 L80,40 L44,84 L0,98 L-44,84 L-80,40Z', '#3A3D48') + both(p('M12,14 L66,-2 L60,28 L20,32Z', '#15161B') + el(40, 15, 11, 9, '#8CD4F6', '') + net('M20,56 L52,48 M18,70 L42,64', '#1D1E24', 4)) + net('M0,-88 L0,98', LINE, 4),
    khi_che=lambda c: '<path d="M-78,-20 C-50,-36 -26,-8 0,-22 C26,-36 52,-10 78,-22 C84,40 54,94 0,94 C-54,94 -84,40 -78,-20Z" fill="#8E8C8A" opacity=".62"/>' + net('M-60,6 Q-30,-6 0,6 T56,4 M-54,44 Q-24,32 4,44 T54,42 M-30,72 Q0,62 30,72', '#C9C6C2', 5),
    buou=lambda c: el(0, -98, 25, 21, '#C2413A') + el(-7, -104, 6, 4, '#E98A80', ''),
    mui_nhon=lambda c: net('M-3,16 L-10,43 L3,43', LINE, 3.5),
    mui_be=lambda c: net('M-9,36 Q0,44 9,36', '#8B6A56', 4),
    mo_cam=lambda c: net('M-34,80 Q0,96 34,80', '#B9805F', 4),
    khan_dai=lambda c: p('M-98,-30 Q0,-64 98,-30 L99,-12 Q0,-46 -99,-12Z', c.tram),
    long_den=lambda c: both(''.join(f'<g transform="translate(74,-76) rotate({g})">' + p(f'M0,0 C-15,-{h*.4} -10,-{h*.8} 5,-{h} C17,-{h*.7} 15,-{h*.3} 0,0Z', m) + '</g>' for g, h, m in ((70, 62, c.long), (40, 80, c.long)))),
    lua_mat=lambda c: v.hac_khi(c),
    nep_mat=lambda c: both(net('M66,-2 Q56,24 68,48', '#6E5D4C', 3)))

MD = dict(kieu='ghep', sau='dai', dinh='khong', mai='lech', cai='khong', tram=GOLD, mat='ghep', nhin=None, mieng=None, mong=None, moi=None, gia=0, ma=False, may_mau=None,
          ao2='#FFFFFF', canh=None, quang='#FFFFFF', duoi=None, sung=GOLD, vay='#C99A4B', long='#24222B', rau=None, tui=False, dau=1, van=None, tay=None, canh_kieu='xoe')
