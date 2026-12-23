"""Vẽ nhiều nhân vật trên 3 khung đã chọn (A, C, F) -> nhan-vat.svg.
Khung và nét mặt dùng chung; mỗi nhân vật chỉ khai báo màu, kiểu tóc, râu, phụ kiện trong NV."""
import pathlib
from types import SimpleNamespace as NS
LINE, GOLD = '#2A2E33', '#C99A4B'
S = f'stroke="{LINE}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"'
NV = [
    NS(ten='Hàn Lập', ta='da ngăm · thanh bào · tóc xoã', nu=False, da='#D9A673', toc='#2B2A33', kieu='bui', rau=None,
       ao='#5FA08F', ao_d='#3E7569', vien='#DCEBDD', dai='#2F4F4A', giay='#34363D', tui=True),
    NS(ten='Ngân Nguyệt', ta='hồ yêu · tóc bạc · áo lông trắng', nu=True, ho=True, da='#FBE9DF', toc='#CDD3E0', kieu='xoa', rau=None,
       ao='#FCFBFE', ao_d='#C9C3DC', vien='#D3CCE6', dai='#8F82BC', giay='#8F82BC', tui=False),
    NS(ten='Nam Cung Uyển', ta='cung trang trắng · búi đôi', nu=True, da='#FBE3D3', toc='#26242E', kieu='doi', rau=None,
       ao='#FFFFFF', ao_d='#B9C9DA', vien='#BBD3EA', dai='#7FA6CB', giay='#7FA6CB', tui=False),
    NS(ten='Man Hồ Tử', co_ao='ho', ta='cao lớn · râu tóc vàng · áo lam', nu=False, vai=(1.32, 1.27), tran=True, da='#D7AC62', toc='#E3AE2E', kieu='xu', rau='#EFC03F',
       ao='#3F6FA8', ao_d='#2B4F7C', vien='#D8B27A', dai='#4B3527', giay='#4B3527', tui=False),
    # đợt 1
    NS(ten='Mặc đại phu', ta='thầy thuốc bệnh tật, mưu mô', nu=False, da='#CDBFA5', toc='#DAD8D0', kieu='lao', rau='#E6E4DC', rau_kieu='dai', mat='xao',
       ao='#8C7354', ao_d='#66523A', vien='#E3D6B8', dai='#4E4030', giay='#4E4030', tui=False, phu=['ho_lo', 'hac_khi']),
    NS(ten='Lệ Phi Vũ', co_ao='lech', ta='hiệp khách trẻ, trường đao', nu=False, da='#F0C9A4', toc='#2B2A33', kieu='duoi_ngua', rau=None, mat='hiep',
       ao='#FBFAF6', ao_d='#B9BFCB', vien='#34507E', dai='#34507E', giay='#2F3440', tui=False, phu=['dao']),
    NS(ten='Tử Linh', co_ao='v', ta='áo tím, khí tím che mặt', nu=True, da='#FBE6DA', toc='#332A45', kieu='tram', rau=None,
       ao='#A583CC', ao_d='#7B5AA6', vien='#E9DCF7', dai='#6A4896', giay='#6A4896', tui=False, phu=['khi_tim']),
    NS(ten='Cực Âm tổ sư', co_ao='choang', ta='ma đạo, áo trùm, lửa độc xanh lá', nu=False, da='#E4E3DC', toc='#26252E', kieu='trum', rau='#3B3E48', rau_kieu='ngan', mat='hep',
       ao='#33486B', ao_d='#1E2C45', vien='#5C7596', dai='#1E2C45', giay='#1E2C45', tui=False, phu=['lua_doc']),
    NS(ten='Nguyên Dao', co_ao='v', ta='diễm lệ, áo đỏ', nu=True, da='#FDF1EA', toc='#1F1E27', kieu='xoa', rau=None, mat='mi', moi='#C8323F',
       ao='#D93A4E', ao_d='#9C2236', vien='#FFDAD8', dai='#8F1F33', giay='#8F1F33', tui=False, phu=['vong_vang']),
    NS(ten='Khúc Hồn', co_ao='tron', ta='thi nhân cao lớn, nón tre', nu=False, vai=(1.3, 1.34), da='#A9B2A2', toc='#34363A', kieu='non', rau=None, mat='trong',
       ao='#5B7D92', ao_d='#3D586A', vien='#9DB2BC', dai='#3B3F45', giay='#3B3F45', tui=False),
    NS(ten='Băng Phượng', co_ao='dung', ta='hậu duệ Thiên Phượng, ngân sam', nu=True, da='#FCF1EC', toc='#5D80AE', kieu='xoa', rau=None, mat='lanh', mong='#8FA9C4', moi='#C76B7C',
       ao='#DFE6EE', ao_d='#9FB1C4', vien='#8DBBE0', dai='#6F9CC6', giay='#6F9CC6', tui=False, phu=['canh_phuong', 'mao_vu']),
    NS(ten='Đại Diễn Thần Quân', co_ao='tron', ta='tàn hồn trong hình nhân vàng', nu=False, co=.74, da='#F6D471', toc='#C98F1F', kieu='bui', rau='#C98F1F', rau_kieu='ngan', mat='sang',
       ao='#F0BC3E', ao_d='#B9811C', vien='#FFF0B8', dai='#C98F1F', giay='#B9811C', tui=False, phu=['kim_quang', 'ong_truc']),
    # đợt 2
    NS(ten='Huyền Cốt', co_ao='dung', ta='lão ma trong thân thiếu niên, lửa lam', nu=False, da='#F1D3BD', toc='#2E2629', kieu='mai', rau=None, mat='tham',
       ao='#8FA9CC', ao_d='#5F7CA6', vien='#24262E', dai='#24262E', giay='#24262E', tui=False, phu=['lua_lam']),
]
for _c in NV:  # mặc định: không phải hồ yêu, thân cỡ thường, có tay áo
    for _k, _v in dict(ho=False, vai=(1, 1), tran=False, mat=None, rau_kieu='ram', co_ao='cheo', phu=(), co=1).items(): _c.__dict__.setdefault(_k, _v)
def p(d, f, extra=S): return f'<path d="{d}" fill="{f}" {extra}/>'
def el(x, y, rx, ry, f, extra=S): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {extra}/>'
def both(s): return s + f'<g transform="scale(-1,1)">{s}</g>'
def at(cy, r, s): return f'<g transform="translate(0,{cy}) scale({r/100})">{s}</g>'
def fold(c, *ls): return ''.join(f'<path d="{d}" fill="none" stroke="{c.ao_d}" stroke-width="4" stroke-linecap="round"/>' for d in ls)

# ---- bộ phận riêng: khai tên trong `phu`; SAU vẽ sau lưng, TRUOC vẽ trên thân (toạ độ gốc ở chân), DAU vẽ trên mặt (đầu r=100)
def dao(c):  # trường đao đeo ngang hông, chuôi ló bên trái
    return ('<g transform="translate(0,-88) rotate(-68) scale(.92)">' + p('M-11,-60 L11,-60 L13,150 Q2,176 -13,184Z', '#6E4A35') + p('M-12,128 L13,122 L13,150 Q2,176 -13,184Z', GOLD)
            + f'<rect x="-8" y="-196" width="16" height="74" rx="5" fill="#34507E" {S}/>' + el(0, -122, 25, 8, GOLD) + el(0, -200, 11, 10, GOLD) + '</g>')
def canh_phuong(c):  # đôi cánh băng xoè sau lưng: một lớp lông
    def long(goc, dai, w, mau, mut):
        return (f'<g transform="translate(60,-150) rotate({goc}) scale(.93)">' + p(f'M{-w*.5},0 L{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.5},0Z', mau)
                + p(f'M{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.1},{-dai*.7}Z', mut, '')
                + net(f'M{-w*.5},0 L{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.5},0') + '</g>')
    s = ''.join(long(g, d, 19, '#F4FAFF', '#A9D3F0') for g, d in ((122, 108), (97, 122), (72, 138), (47, 162)))
    return both(s)
def kim_quang(c):
    s = '<circle cy="-190" r="176" fill="#FBE7A6" opacity=".55"/><circle cy="-190" r="138" fill="#FFF3C8" opacity=".8"/>'
    return s + ''.join(f'<path d="M0,-162 L0,-186" transform="translate(0,-190) rotate({g})" stroke="#E9B93C" stroke-width="5" stroke-linecap="round"/>' for g in range(-120, 121, 30))
def lua(x, y, k, ngoai, trong):
    return (f'<g transform="translate({x},{y}) scale({k})">' + p('M0,30 C-26,30 -30,2 -14,-14 C-12,-4 -4,-6 -6,-20 C-8,-36 4,-46 10,-54 C8,-36 30,-22 28,4 C27,20 16,30 0,30Z', ngoai)
            + p('M1,24 C-12,24 -14,8 -3,-4 C0,-12 4,-16 6,-20 C6,-8 17,-2 15,10 C14,19 9,24 1,24Z', trong, '') + '</g>')
def lua_doc(c): return lua(-138, -120, 1.05, '#3FBF4F', '#D8FFB8') + lua(138, -120, 1.05, '#3FBF4F', '#D8FFB8')  # theo phim hoạt hình
def lua_lam(c): return lua(-138, -120, 1.05, '#2F9FE0', '#CDF3FF') + lua(138, -120, 1.05, '#2F9FE0', '#CDF3FF')  # Huyền Cốt, theo phim
def ho_lo(c):
    return ('<g transform="translate(56,-74) rotate(-6)">' + el(0, 40, 21, 21, '#D08A3C') + el(0, 13, 13, 12, '#D08A3C') + f'<rect x="-5" y="-6" width="10" height="9" rx="2" fill="#6E4A35" {S}/>'
            + '<path d="M-12,24 Q0,30 12,24" stroke="#B3392F" stroke-width="5" fill="none"/></g>')
def ong_truc(c):  # nửa ống trúc phía trước, che phần chân
    s = p('M-116,-78 L-116,-6 Q0,34 116,-6 L116,-78 Q0,-48 -116,-78Z', '#8DB255') + p('M-122,-92 Q0,-62 122,-92 L122,-74 Q0,-44 -122,-74Z', '#A9CB6C')
    return s + ''.join(f'<path d="M{x},{y} L{x},{y+34}" stroke="#64873A" stroke-width="4" stroke-linecap="round"/>' for x, y in ((-82, -48), (-40, -38), (52, -40)))
def khi_tim(c):  # làn khí che nửa dưới mặt
    return ('<path d="M-92,34 C-72,46 -50,38 -28,42 C-10,46 12,38 30,42 C52,46 74,38 92,34 C98,56 88,76 76,84 C80,98 62,108 48,102 C36,120 8,118 0,106 C-10,120 -38,118 -48,102 C-64,108 -82,96 -76,82 C-90,74 -98,54 -92,34Z" fill="#B48BE0" opacity=".88"/>'
            '<path d="M-66,60 Q-40,72 -12,60 T44,60 M-36,86 Q-10,96 20,84 T58,82" fill="none" stroke="#EBDCFA" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>')
def hac_khi(c):  # hắc khí phủ ấn đường
    return '<path d="M-78,-20 C-58,-64 -24,-72 0,-70 C24,-72 58,-64 78,-20 C70,-6 62,-22 50,-14 C40,-8 34,-26 20,-18 C12,-12 8,2 0,4 C-8,2 -12,-12 -20,-18 C-34,-26 -40,-8 -50,-14 C-62,-22 -70,-6 -78,-20Z" fill="#453E44" opacity=".34"/>'
def vong_vang(c):
    return p('M-76,-20 Q-38,-42 0,-46 Q38,-42 76,-20 L77,-30 Q38,-54 0,-58 Q-38,-54 -77,-30Z', GOLD)
def mao_vu(c):  # lông vũ cài hai bên tóc
    s = ''.join(f'<g transform="translate(74,-76) rotate({g})">' + p(f'M0,0 C-15,-{h*.4} -10,-{h*.8} 5,-{h} C17,-{h*.7} 15,-{h*.3} 0,0Z', m) + f'<path d="M1,-10 L4,-{h*.7}" stroke="#8DBBE0" stroke-width="3"/></g>'
                for g, h, m in ((74, 66, '#CFE3F4'), (46, 84, '#E8F3FB'), (18, 74, '#CFE3F4')))
    return both(s)
SAU = dict(dao=dao, canh_phuong=canh_phuong, kim_quang=kim_quang)
TRUOC = dict(lua_lam=lua_lam, lua_doc=lua_doc, ho_lo=ho_lo, ong_truc=ong_truc)
DAU = dict(khi_tim=khi_tim, hac_khi=hac_khi, vong_vang=vong_vang, mao_vu=mao_vu)
def phu(c, bang): return ''.join(bang[k](c) for k in c.phu if k in bang)

def net(d, m=LINE, w=4): return f'<path d="{d}" fill="none" stroke="{m}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
def mat_rieng(c):  # nét mặt riêng theo `mat`
    if c.mat == 'xao':  # lão mưu mô: mắt híp, bọng mắt, nếp nhăn, cười lệch
        return (both(el(35, 20, 8, 8, LINE, '') + el(38, 17, 2.5, 3, '#fff', '') + net('M20,14 Q36,6 52,16') + net('M24,34 Q36,40 48,33', '#8B7B66', 3) + p('M18,-4 Q36,-18 58,-4 Q38,-8 20,3Z', c.toc)
                     + net('M60,20 L70,14 M60,26 L71,26', '#8B7B66', 3)) + net('M-16,-34 Q0,-40 16,-34 M-12,-24 Q0,-29 12,-24', '#8B7B66', 3) + net('M-12,52 Q4,58 16,46'))
    if c.mat == 'hiep':
        return both(el(35, 20, 9, 12, LINE, '') + el(38, 15, 3, 4, '#fff', '')) + both(p('M16,2 L52,-14 L54,-7 L19,8Z', LINE, '')) + net('M-10,54 Q4,60 18,48')
    if c.mat == 'hep':  # mắt dài nhỏ, quầng tím
        return (both(p('M14,22 Q36,8 64,10 Q46,28 14,22Z', '#fff') + el(38, 17, 5, 5.5, '#7A2436', '') + net('M24,32 Q42,34 58,24', '#A5A5A2', 3) + p('M14,4 L58,-12 L56,-5 L17,10Z', LINE, ''))
                + net('M-14,54 Q0,50 16,52'))
    if c.mat == 'trong':  # thi nhân: mắt trắng dã, vết khâu
        return (both(el(35, 20, 12, 11, '#F4F4EC') + net('M22,34 Q35,40 48,34', '#7E8878', 3)) + net('M-16,58 L16,58')
                + net('M46,46 L70,66 M50,60 L60,48 M60,68 L70,56', '#6B7566', 3) + net('M-6,40 Q0,44 6,40', '#7E8878', 3))
    if c.mat == 'sang':  # mắt lục quang
        return both(el(35, 20, 15, 17, '#B9F2A0', 'opacity=".8"') + el(35, 20, 9, 12, '#2F9E4F', '') + el(38, 15, 3, 4, '#fff', '') + net('M22,-6 Q36,-14 50,-7', '#8A5F10')) + net('M-10,50 Q0,57 10,50', '#8A5F10')
    if c.mat == 'tham':  # nam trẻ thâm trầm: mí sụp, miệng mím
        return (both(el(35, 21, 9, 11, LINE, '') + el(38, 16, 3, 4, '#fff', '') + net('M19,18 Q34,9 54,16', LINE, 5) + p('M15,5 L54,-7 L56,-1 L18,11Z', c.toc, ''))
                + net('M-13,55 Q0,52 14,55'))
    if c.mat == 'mi':  # nữ kiều mị: mi cong, má hồng, môi đỏ cười
        return (both(el(36, 22, 9.5, 12, LINE, '') + el(39, 17, 3.2, 4.2, '#fff', '') + net('M20,16 Q34,4 52,11 L61,3 M52,11 L60,11', LINE, 4) + net('M24,-5 Q38,-14 53,-7') + el(57, 44, 12, 7, '#F2A9A0', ''))
                + p('M-13,52 Q-5,49 0,52 Q5,49 13,52 Q0,68 -13,52Z', c.moi, ''))
    if c.mat == 'lanh':  # nữ lạnh lùng: mí sụp, mắt màu, môi đậm
        return (both(el(36, 23, 10, 12, LINE, '') + el(36, 25, 7, 8.5, c.mong, '') + el(39, 19, 3, 4, '#fff', '') + net('M20,17 Q34,8 52,14 L60,6', LINE, 5) + net('M24,-6 Q38,-14 52,-12'))
                + p('M-10,54 Q-4,50 0,53 Q4,50 10,54 Q0,63 -10,54Z', c.moi, ''))
def rau_rieng(c):
    if c.rau_kieu == 'dai':
        return p('M-40,64 C-34,84 -36,128 -4,176 C30,134 36,88 40,62 C24,72 -24,74 -40,64Z', c.rau) + net('M-14,86 Q-14,116 -5,142 M12,86 Q12,112 4,134', '#B9B6AA', 3) \
            + both(p('M0,44 C16,40 36,48 46,78 C30,66 14,60 0,54Z', c.rau))
    return p('M-13,72 Q0,78 13,72 L7,92 L3,86 L-1,104 L-5,88 L-9,92Z', c.rau, '')  # vài cọng râu ngắn dưới cằm

def back_hair(c, cy, r, n):
    if c.kieu == 'mai':  # tóc buộc thấp, đuôi dài vắt sau vai phải
        return at(cy, r, p('M20,60 C66,60 90,82 98,118 C106,150 100,176 104,204 C84,196 74,180 70,158 C64,126 48,100 20,96Z', c.toc)
                  + p('M-98,-20 L-100,52 L-86,46 L-82,74 L-62,66 L62,66 L82,74 L86,46 L100,52 L98,-20Z', c.toc))
    if c.kieu == 'trum': return at(cy, r, p('M-118,-10 C-124,50 -104,100 -70,112 L70,112 C104,100 124,50 118,-10Z', c.ao_d))
    if c.kieu == 'non': return at(cy, r, p('M-94,-10 L-104,60 L-86,52 L-84,88 L-60,74 L60,74 L84,88 L86,52 L104,60 L94,-10Z', c.toc))
    if c.kieu == 'duoi_ngua':
        return at(cy, r, p('M-2,-112 C20,-172 96,-172 128,-112 C156,-56 150,20 168,66 C138,56 124,36 118,12 C116,40 122,58 128,74 C92,56 88,0 78,-40 C66,-80 34,-92 -2,-112Z', c.toc))
    if c.kieu == 'xu':  # tóc xù ngắn, ngọn tua tủa
        return at(cy, r, p('M-96,-60 L-128,-34 L-112,-22 L-136,14 L-112,20 L-126,58 L-98,58 L-96,92 L-60,84 L60,84 L96,92 L98,58 '
                           'L126,58 L112,20 L136,14 L112,-22 L128,-34 L96,-60Z', c.toc))
    return at(cy, r, p(f'M-100,-20 C-112,40 -104,{n-40} -78,{n} Q0,{n+22} 78,{n} C104,{n-40} 112,40 100,-20Z', c.toc))
def head(c, cy, r):
    s = ''
    if c.kieu == 'bui': s += el(0, -138, 36, 33, c.toc)
    if c.kieu in ('lao', 'quan'): s += el(0, -130, 30, 27, c.toc)
    if c.kieu == 'tram': s += p('M-44,-104 C-74,-150 -30,-186 8,-168 C44,-190 78,-142 40,-104Z', c.toc) + net('M8,-168 C-10,-150 -8,-128 4,-112', '#5B4C78', 3)
    if c.kieu == 'doi':  # hai vòng tóc kiểu cung trang
        s += both(p('M10,-108 C4,-168 40,-190 62,-170 C84,-150 72,-112 46,-98Z M30,-116 C28,-146 42,-160 52,-150 C60,-140 54,-122 42,-112Z', c.toc, S+' fill-rule="evenodd"'))
    if c.ho:
        s += both(p('M22,-104 C44,-132 74,-152 104,-160 C114,-126 114,-88 100,-46Z', c.toc) + p('M50,-108 C62,-122 78,-134 94,-140 C100,-118 100,-96 92,-74Z', '#F3B9B4', ''))
    else:
        s += both(el(93, 16, 13, 17, c.da))
    s += p('M-92,-10 C-92,58 -52,92 0,92 C52,92 92,58 92,-10 C92,-70 50,-100 0,-100 C-50,-100 -92,-70 -92,-10Z', c.da)
    if c.kieu == 'xu':
        s += p('M-94,30 C-108,-10 -110,-40 -104,-56 L-112,-86 L-84,-88 L-78,-118 L-46,-108 L-26,-136 L0,-114 L26,-136 L46,-108 L78,-118 L84,-88 '
               'L112,-86 L104,-56 C110,-40 108,-10 94,30 C86,10 84,-8 76,-26 L54,-40 L36,-28 L16,-48 L-6,-30 L-28,-48 L-48,-28 L-76,-26 C-84,-8 -86,10 -94,30Z', c.toc)
    elif c.kieu == 'non':
        s += p('M-90,40 L-104,-30 L0,-90 L104,-30 L90,40 L78,-4 L-78,-4Z', c.toc)
    elif c.kieu == 'mai':  # mái lệch, lọn nhọn
        s += p('M-86,52 C-104,24 -112,-10 -104,-40 C-94,-92 -52,-120 4,-120 C56,-118 94,-92 104,-40 C110,-14 106,8 94,24 C92,4 88,-14 78,-30 C66,-44 54,-54 44,-70 '
               'C42,-46 30,-22 8,-6 C12,-20 14,-32 12,-44 C2,-22 -18,-4 -40,4 C-32,-8 -28,-20 -28,-32 C-40,-14 -56,-4 -72,0 C-78,14 -80,34 -86,52Z', c.toc)
    elif c.kieu in ('lao', 'quan', 'trum'):  # chải ngược, trán cao; `quan` có chóp tóc giữa trán
        s += p('M-90,58 C-104,30 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,30 90,58 C84,30 84,-2 78,-22 '
               + ('C60,-52 26,-62 0,-34 C-26,-62 -60,-52 -78,-22' if c.kieu != 'lao' else 'C58,-66 24,-74 0,-72 C-24,-74 -58,-66 -78,-22') + ' C-84,-2 -84,30 -90,58Z', c.toc)
    elif c.nu:  # rẽ ngôi giữa, hai lọn mai dài
        s += p('M-88,92 C-108,40 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 108,40 88,92 '
               'C74,60 82,20 72,-6 C46,-16 14,-40 0,-72 C-14,-40 -46,-16 -72,-6 C-82,20 -74,60 -88,92Z', c.toc)
    else:
        s += p('M-90,64 C-104,30 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,30 90,64 '
               'C82,40 82,10 74,-12 C48,-18 10,-34 -16,-66 C-26,-38 -50,-18 -74,-10 C-82,10 -82,40 -90,64Z', c.toc)
    if c.kieu == 'bui':
        s += f'<path d="M-56,-122 L56,-130" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
        s += f'<rect x="-25" y="-122" width="50" height="17" rx="6" fill="{c.ao}" {S}/>'
    if c.kieu == 'duoi_ngua': s += p('M-26,-128 L26,-132 L30,-106 L-24,-102Z', c.dai)
    if c.kieu == 'lao': s += net('M-46,-122 L46,-130', '#6E4A35', 7)
    if c.kieu == 'quan': s += net('M-58,-124 L58,-124', '#A5A7AA', 7) + p('M-30,-104 L-34,-134 Q0,-150 34,-134 L30,-104 Q0,-112 -30,-104Z', '#6C6E73') + el(0, -124, 6, 8, '#B3263A', '')
    if c.kieu == 'tram':
        s += net('M-62,-96 L70,-150', GOLD, 7) + ''.join(el(-58+15*x, -92+15*y, 9, 9, '#D9B8F5') for x, y in ((0, -1), (.95, -.3), (.6, .8), (-.6, .8), (-.95, -.3))) + el(-58, -92, 6, 6, GOLD, '')
    if c.kieu == 'doi':
        s += p('M-34,-98 Q0,-118 34,-98 L24,-86 L12,-94 L0,-78 L-12,-94 L-24,-86Z', GOLD) + el(0, -98, 6, 6, '#D9534F', '')
    # mặt chung; hồ yêu có mắt xếch, mũi nhỏ, ria
    if c.mat: s += mat_rieng(c)
    elif c.ho:
        s += both(f'<g transform="rotate(-6 36 20)">' + el(36, 20, 10, 12, LINE, '') + el(39, 15, 3, 4, '#fff', '') + '</g>'
                  + f'<path d="M22,16 Q36,2 54,9 L64,-1" fill="none" {S}/><path d="M26,-13 Q38,-21 52,-18" {S}/>' + el(52, 42, 11, 6, '#F2A9A0', '')
                  + f'<g stroke="{LINE}" stroke-width="2.5" stroke-linecap="round"><path d="M58,50 L98,42"/><path d="M58,58 L98,62"/></g>')
        s += p('M-7,38 L7,38 L0,46Z', '#C6453F', '')
        s += f'<path d="M-14,54 Q-7,64 0,54 Q7,64 14,54" fill="none" {S}/>'
        s += '<g transform="translate(0,-26) rotate(20) scale(.42)">' + p('M4,-26 A26,26 0 1,0 24,10 A21,21 0 0,1 4,-26Z', '#8F82BC', '') + '</g>'
    elif c.nu:
        s += both(el(35, 22, 9, 13, LINE, '') + el(38, 17, 3, 4, '#fff', '') + f'<path d="M24,12 Q36,2 50,10 L55,5" fill="none" {S}/>'
                  + f'<path d="M24,-12 Q36,-18 48,-13" fill="none" {S}/>' + el(56, 44, 12, 7, '#F2A9A0', ''))
        s += '<path d="M-10,55 Q0,63 10,55" fill="none" stroke="#C6453F" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
    elif c.rau:
        s += p('M-86,34 C-66,54 -30,46 0,46 C30,46 66,54 86,34 C98,70 82,98 62,98 C56,116 34,122 22,112 C14,124 -14,124 -22,112 C-34,122 -56,116 -62,98 C-82,98 -98,70 -86,34Z', c.rau)
        s += both(p('M0,46 C18,34 44,40 58,54 C66,60 76,54 72,42 C92,46 88,74 64,74 C40,76 18,66 0,60Z', c.rau))
        s += both(el(35, 12, 9, 12, LINE, '') + el(38, 7, 3, 4, '#fff', '') + p('M16,-4 L54,-20 L56,-10 L18,6Z', '#B9821C'))
    else:
        s += both(el(35, 20, 9, 13, LINE, '') + el(38, 15, 3, 4, '#fff', '') + f'<path d="M20,-6 L50,-9" {S}/>')
        s += f'<path d="M-11,54 Q1,60 13,53" fill="none" {S}/>'
    if c.rau and c.rau_kieu != 'ram': s += rau_rieng(c)
    if c.kieu == 'trum':  # mũ trùm: vành ngoài nhọn đỉnh, chừa khoảng mặt
        s += p('M-104,92 C-134,40 -132,-50 -92,-96 C-60,-128 -24,-132 0,-152 C24,-132 60,-128 92,-96 C132,-50 134,40 104,92 C96,98 86,94 80,84 '
               'C98,40 98,-22 72,-58 C48,-84 22,-88 0,-98 C-22,-88 -48,-84 -72,-58 C-98,-22 -98,40 -80,84 C-86,94 -96,98 -104,92Z', c.ao)
    if c.kieu == 'non':  # nón tre
        s += p('M-154,-26 Q-72,-112 0,-130 Q72,-112 154,-26 Q0,10 -154,-26Z', '#D9B871') + net('M0,-130 Q-62,-84 -84,-14 M0,-130 Q-24,-76 -30,-9 M0,-130 Q24,-76 30,-9 M0,-130 Q62,-84 84,-14 M-88,-80 Q0,-52 88,-80', '#A98645', 3)
    return at(cy, r, s + phu(c, DAU))
def collar(c, w, y, d):
    b = w*.42
    band = lambda x1, y1, x2, y2: (f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{LINE}" stroke-width="{b+7}"/>'
                                   f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c.vien}" stroke-width="{b}"/>')
    return band(-w, y, w*.1, y+d*.62) + band(w, y, -w*.42, y+d)
def dai_vien(c, d, b=13):  # dải viền có nét bao
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="{b+7}"/><path d="{d}" fill="none" stroke="{c.vien}" stroke-width="{b}"/>'
def co_ao(c):  # kiểu cổ áo khung A
    k = c.co_ao
    vong = p('M-46,-205 Q0,-150 46,-205 L54,-194 Q0,-130 -54,-194Z', c.vien)
    if k == 'tron': return vong                                   # cổ tròn
    if k == 'lech': return p('M16,-170 Q30,-158 30,-126 L42,-130 Q42,-164 30,-178Z', c.vien) + vong  # võ phục cài lệch
    if k == 'v': return p('M-40,-208 L0,-134 L40,-208Z', c.da) + dai_vien(c, 'M-42,-210 L0,-136 L42,-210', 11)       # chữ V cân
    if k == 'ho': return p('M-46,-206 L-20,-112 L20,-112 L46,-206Z', c.da)                              # phanh ngực
    if k == 'ngang': return p('M-46,-208 Q-46,-178 -43,-164 L43,-164 Q46,-178 46,-208Z', c.da) + p('M-44,-172 Q0,-164 44,-172 L44,-158 Q0,-150 -44,-158Z', c.vien)  # cung trang ngang ngực
    if k == 'dung': return net('M0,-170 L0,-122') + both(p('M0,-186 L0,-154 L-54,-184 L-62,-214Z', c.vien))  # cổ đứng
    if k == 'choang': return net('M0,-190 L0,-122') + el(0, -168, 9, 9, c.vien)                        # áo trùm cài khuy
    return collar(c, 32, -204, 74)
def pouch(c, x, y, k=1):
    if c.tui: return f'<g transform="translate({x},{y}) scale({k})">' + p('M-7,0 C-22,12 -18,34 0,34 C18,34 22,12 7,0Z', GOLD) + '</g>'
    if c.nu: return f'<g transform="translate({x-14},{y}) scale({k})">' + p('M-5,0 L-9,46 L0,40 L9,46 L5,0Z', c.dai) + '</g>'
    return ''
def belt(c, w, y, h): return f'<rect x="{-w}" y="{y}" width="{2*w}" height="{h}" rx="3" fill="{c.dai}" {S}/>'

def duoi(c, k=1):  # đuôi hồ ly, xoè bên phải sau lưng
    if not c.ho: return ''
    return f'<g transform="scale({k})">' + p('M40,-20 C90,8 150,-14 152,-76 C154,-124 128,-150 134,-190 C96,-170 88,-130 92,-100 C94,-70 74,-60 40,-60Z', '#FCFBFE') \
        + p('M134,-190 C96,-170 88,-134 91,-112 L104,-122 L112,-106 L124,-120 L136,-108 L142,-124 C136,-146 130,-164 134,-190Z', c.toc) + '</g>'
def co_long(c, y, w):  # cổ áo lông trắng
    if not c.ho: return ''
    d = f'M{-w},{y-14} ' + ' '.join(f'Q{x0},{y1} {x1},{y2}' for x0, y1, x1, y2 in
        [(-w-16, y+8, -w*.72, y+16), (-w*.6, y+36, -w*.3, y+27), (-w*.12, y+48, 0, y+32), (w*.12, y+48, w*.3, y+27), (w*.6, y+36, w*.72, y+16), (w+16, y+8, w, y-14)])
    return p(d+'Z', '#FFFFFF')
def ghep(c, cy, co, r, n, than, k=1):  # co: y của cổ; vóc lớn chỉ phóng thân, đầu giữ cỡ
    sx, sy = c.vai; cy += co*(sy-1)
    return phu(c, SAU) + duoi(c, k) + back_hair(c, cy, r, n) + f'<g transform="scale({sx},{sy})">{than}</g>' + head(c, cy, r) + phu(c, TRUOC)
def bap(c, d): return f'<path d="{d}" fill="none" {S}/>' if c.tran else ''

def bez(P, t):  # chia đường cong bậc 3 tại t: trả (điểm, 2 điểm điều khiển của nửa đầu)
    m = lambda a, b: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
    a, b, d = m(P[0], P[1]), m(P[1], P[2]), m(P[2], P[3])
    e, g = m(a, b), m(b, d)
    return m(e, g), a, e
HONG_A = [(46, -205), (66, -180), (88, -70), (100, -16)]  # mép thân bên phải
def x_hong(y): return next(q[0] for q in (bez(HONG_A, t/400)[0] for t in range(401)) if q[1] >= y)
def dai_eo(c, y1, y2):  # đai chạy hết hai mép hông, hơi võng theo thân
    a, b = x_hong(y1), x_hong(y2)
    return p(f'M{-a},{y1} Q0,{y1+9} {a},{y1} L{b},{y2} Q0,{y2+9} {-b},{y2}Z', c.dai)
def A(c):
    # tay áo mọc liền từ cổ vai: kẻ mép ngoài và nét trong dừng ở nách, không kẻ lên vai
    ngoai = [(45, -205), (78, -190), (105, -130), (89, -99)]
    dd = 'M45,-205 C78,-190 105,-130 89,-99 C70,-84 28,-86 0,-92'
    trong = 'C22,-122 40,-129 46,-148 C50,-166 47,-188 40,-206'
    net = lambda d: f'<path d="{d}" fill="none" {S}/>'
    sl = p(dd + ' L0,-122 ' + trong + 'Z', c.da if c.tran else c.ao, '')
    if c.tran:
        q, a, e = bez(ngoai, .5)
        sl += p(f'M45,-205 C{a[0]},{a[1]} {e[0]},{e[1]} {q[0]},{q[1]} Q66,-140 47,-152 L42,-153 C45,-168 42,-188 37,-206Z', c.ao, '')
        sl += net(f'M{q[0]},{q[1]} Q66,-140 47,-152') + bap(c, 'M80,-132 Q69,-122 74,-110')
    sl += net(dd) + net('M0,-122 C22,-122 40,-129 47,-152')
    return ghep(c, -280, -205, 100, 190, both(el(34, -6, 27, 13, c.giay))
        + p('M-46,-205 C-66,-180 -88,-70 -100,-16 Q0,8 100,-16 C88,-70 66,-180 46,-205Z', c.ao)
        + fold(c, 'M-34,-46 L-40,-18', 'M34,-46 L40,-18') + co_ao(c) + dai_eo(c, -95, -70)
        + pouch(c, 52, -66, .9) + both(sl) + el(0, -107, 17, 13, c.da) + co_long(c, -186, 58))
def C(c):
    arm = p('M44,-256 C76,-250 98,-190 106,-134 L62,-124 C60,-160 54,-190 44,-206Z', c.da if c.tran else c.ao) + (p('M42,-260 C68,-256 84,-232 92,-204 L48,-192Z', c.ao) if c.tran else '') + bap(c, 'M88,-186 Q74,-176 78,-162') + p('M106,-134 L62,-124 L63,-138 L104,-148Z', c.vien)
    return ghep(c, -334, -262, 80, 210, both(p('M12,-44 L12,-12 L46,-12 L44,-44Z', c.ao_d) + el(32, -9, 25, 13, c.giay))
        + both(el(85, -120, 15, 16, c.da))
        + p('M-48,-262 C-58,-220 -54,-180 -54,-160 L-84,-34 Q0,-16 84,-34 L54,-160 C54,-180 58,-220 48,-262Z', c.ao)
        + fold(c, 'M-26,-122 L-40,-40', 'M26,-122 L40,-40') + both(arm) + collar(c, 28, -260, 86)
        + belt(c, 56, -164, 24) + pouch(c, 34, -140) + co_long(c, -246, 54), 1.15)
def F(c):
    arm = p('M78,-122 C112,-112 118,-76 98,-62 C78,-52 48,-58 30,-66 L36,-92 C52,-88 66,-90 72,-98Z', c.da if c.tran else c.ao) + (p('M72,-128 C92,-122 106,-108 108,-94 L72,-92Z', c.ao) if c.tran else '')
    return ghep(c, -222, -140, 112, 96, p('M-84,-140 C-94,-90 -96,-50 -96,-16 Q-96,0 -76,3 Q0,12 76,3 Q96,0 96,-16 C96,-50 94,-90 84,-140Z', c.ao)
        + p('M-96,-20 Q0,-4 96,-20 L96,-14 Q96,0 76,3 Q0,12 -76,3 Q-96,0 -96,-14Z', c.vien)
        + collar(c, 34, -134, 62) + p('M-94,-60 Q0,-46 94,-60 L95,-42 Q0,-28 -95,-42Z', c.dai)
        + both(arm) + el(0, -78, 32, 15, c.da) + pouch(c, 58, -42, .8) + co_long(c, -122, 74))

if __name__ == '__main__':
    W, H = 380, 660
    khung = [('A', 'Búp bê', A), ('C', 'Chibi cân đối', C), ('F', 'Trụ lùn', F)]
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*4} {H*3}" font-family="Noto Sans, Arial, sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F3EFE4"/>'
    for j, (k, tk, f) in enumerate(khung):
        for i, c in enumerate(NV[:4]):
            o += (f'<g transform="translate({W*i + W/2},{H*j + 550})"><ellipse rx="{112*c.vai[0]}" ry="14" fill="#D8D1BF"/>{f(c)}'
                  f'<text y="56" font-size="25" font-weight="700" fill="#2A2E33">{k} · {c.ten}</text>'
                  f'<text y="86" font-size="18" fill="#5C5F5E">{c.ta}</text></g>')
    pathlib.Path(__file__).with_name('nhan-vat.svg').write_text(o+'</svg>', encoding='utf8')

    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*4} {620*-(-len(NV)//4)}" font-family="Noto Sans, Arial, sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F3EFE4"/>'
    for i, c in enumerate(NV):
        o += (f'<g transform="translate({W*(i%4) + W/2},{620*(i//4) + 520})"><ellipse rx="{112*c.vai[0]}" ry="14" fill="#D8D1BF"/><g transform="scale({c.co})">{A(c)}</g>'
              f'<text y="62" font-size="26" font-weight="700" fill="#2A2E33">{c.ten}</text></g>')
    pathlib.Path(__file__).with_name('khung-a.svg').write_text(o+'</svg>', encoding='utf8')
