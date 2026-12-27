"""Lô 4-46 linh thú đợt 4 (thú bốn chân). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-46.md."""
from thu5 import *


def tam_vi():
    """127: chỉ nhắc "một chòm râu của yêu thú Tam vĩ miêu". Mèo ba đuôi (theo tên), râu dài; lông xám vằn tự chọn."""
    F, DM, S = '#A9AEB8', '#6E7480', '#F1F0EC'
    s = duoi_cut(G.bo(thu_goc((F, DM, S), '#8FD05A'), 'M-11,-232'), 'C144,-170 144,-166 140,-164C132,-166 126,-167 118,-168')
    q = ''.join(G.dat(132, -166, 1, G.dat(-138, 172, 1, d.duoi_bong(F, DM)), r) for r in (62, 30, -2))
    s = s.replace('<path d="M-40,-128', q + '<path d="M-40,-128', 1)
    van = n_('M0,-226 V-206 M-14,-223 L-11,-206 M14,-223 L11,-206', 5, DM) + d.doi_(n_('M84,-160 L64,-156 M82,-146 L66,-145', 4.4, DM))
    return d.T(trong_dau(s, van))


def cat_kim():
    """138: "một con chuột màu bạc", yêu thú bậc một, đựng vừa trong tay áo."""
    return chuot('#C9D1DB', '#8B95A3', '#F2F5F8', dau_chuot('#C9D1DB', '#F2F5F8', '#3A3E48'), .8)


def xuyen_son():
    """181: "dã thú giống như là Xuyên sơn giáp". Tê tê: thân cong phủ vảy xếp lớp, đầu nhọn nhỏ, đuôi dày; màu nâu đất tự chọn."""
    F, DM, S = '#A9804E', '#6E4E2C', '#E9CFA4'
    th = 'M-118,-74 C-112,-128 -58,-172 6,-168 C72,-164 112,-126 136,-84 C152,-58 176,-40 206,-34 C196,-12 156,-8 124,-22 C104,-30 92,-34 74,-34 L-84,-34 C-108,-38 -120,-54 -118,-74Z'
    vay = ''
    for r in range(9):
        for c in range(24):
            x, y = -132 + c * 16 + (8 if r % 2 else 0), -10 - (8 - r) * 19
            vay += p(f'M{x},{y - 14} C{x + 14},{y - 14} {x + 17},{y + 2} {x + 17},{y + 13} C{x + 8},{y + 15} {x - 1},{y + 5} {x},{y - 14}Z', F, 2.4, )
    ch = lambda x, k=1: G.dat(x, 0, k, p('M-20,-46 C-24,-22 -24,-8 -28,-2 C-26,6 14,6 18,0 C20,-14 20,-32 22,-46Z', S) + ''.join(p(f'M{q - 5},-3 C{q - 10},3 {q - 13},9 {q - 14},12 C{q - 6},12 {q + 2},7 {q + 4},0Z', '#4A3A2A', 2) for q in (-18, -7, 4)))
    s = e(20, 6, 150, 12, '#000', 0).replace('/>', ' opacity=".12"/>') + ch(-36, .9) + ch(92, .9) + p(th, DM) + G.cat(ma('xs'), th, vay, 3.8) + ch(-74) + ch(56)
    dau = p('M-88,-112 C-112,-126 -140,-116 -156,-92 C-170,-74 -188,-60 -196,-46 C-192,-38 -180,-38 -168,-42 C-142,-46 -112,-50 -94,-62 C-82,-76 -80,-98 -88,-112Z', S)
    dau += p('M-86,-116 C-108,-134 -136,-126 -150,-102 C-132,-100 -110,-96 -84,-90Z', F, 3) + e(-139, -80, 6, 7, '#1A1C20', 0) + e(-141, -83, 2, 2.4, '#FFFFFF', 0) + e(-191, -46, 4.5, 3.6, '#2A2326', 0) + p('M-108,-88 C-98,-98 -88,-92 -90,-80 C-96,-74 -106,-78 -108,-88Z', S, 3)
    return s + dau


def hoa_lang3():
    """188: "một đầu hỏa lang ba mắt", phun hỏa cầu. Sói lửa, mắt thứ ba giữa trán, một ngọn lửa mờ sau thân."""
    return aura_ngon('hl3', 6, 0, 1.24, .96) + soi('#E0602A', '#9A3418', '#FFD08A', '#FFE45A', dau_them=mat_thu_ba(0, -205, .72, '#FFD23A'))


def hoa_diem_thu():
    """191: chỉ có tên. Chuột đỏ lửa, một ngọn lửa mờ sau thân, chóp đuôi cháy."""
    F, DM, S = '#E2502E', '#9A2A1A', '#FFD59A'
    return aura_ngon('hdt', 8, 0, 1.08, .84) + chuot(F, DM, S, dau_chuot(F, S, '#FFD23A', '#FFB088'), .84, duoi=G.lua(142, -240, .9, r=6))


def truy_phong():
    """191: chỉ có tên. Thỏ xanh trắng nhạt, gió quấn quanh thân (theo tên truy phong, chạy nhanh)."""
    F = '#DDEBEA'
    duoi = e(74, -40, 22, 20, '#FFFFFF')
    sau, truoc = gio_quanh([(0, -96, 138, 30, 150, 420, 15, -16), (0, -34, 116, 22, 110, 330, 11, 12)])
    return sau + ngoi(F, '#FFFFFF', '#8FB0B2', dau_tho(F, '#F3BFC2', '#D8483A'), sau=duoi) + truoc


def bang_hoa():
    """191: chỉ có tên. Sói nửa xanh băng nửa đỏ lửa: lửa mờ bên phải, sương lạnh bên trái."""
    a = soi('#8FC6E6', '#4E88B4', '#EAF7FF', '#2E7AD0')
    b = soi('#E0602A', '#9A3418', '#FFD08A', '#FFE45A')
    suong = nhoe('bhs', e(-96, -150, 84, 120, '#CFEBFA', 0) + e(-110, -60, 80, 50, '#CFEBFA', 0), .7, 14)
    return aura_ngon('bhl', 78, 0, .86, .8) + suong + hai_nua(a, b, -30)


def thoi_son():
    """193: "Heo rừng to lớn màu rám nắng", cao hơn một trượng."""
    F, DM, S = '#B8834E', '#7A5230', '#E6BE8C'
    bom = p('M-52,-228 L-40,-252 L-26,-238 L-12,-262 L0,-242 L14,-262 L26,-238 L42,-252 L52,-228 C30,-214 -30,-214 -52,-228Z', DM)
    return G.dat(-6, 0, 1.12, duoi_cut(thu((F, DM, S), G.dat(0, 170, 1, bom) + dau_heo(F, S, '#E8A02E', nanh_dai=1.25), 'tst', guoc='#3A3230', bo_nguc=True)))


def chich_giac():
    """195: "quái lộc với độc giác màu đỏ lửa dài". Hươu một sừng, lông nâu vàng đốm trắng."""
    F, DM, S = '#C98A4C', '#8A5A2E', '#F6E2BE'
    h = bo_gac(dau_huou(F, S, '#5A3418')) + sung_giua('#F0482A', '#A82416', 118, 13, -40)
    dom = ''.join(e(x, y, r, r * .8, '#FFF3DA', 0) for x, y, r in ((96, -146, 6), (112, -128, 6), (128, -148, 5), (92, -118, 5), (132, -114, 5)))
    return duoi_cut(thu((F, DM, S), h, 'cgl', y_dau=-172, guoc='#3A3230', bo_nguc=True, tren_than=dom))


def cu_lang_do():
    """197: cự lang màu đỏ. Sói đỏ sẫm, mắt vàng."""
    return G.dat(0, 0, 1.06, soi('#B8302A', '#741A1C', '#F0A088', '#FFD23A'))


def song_dong():
    """216: "ngoại hình như lão thử bình thường" nhưng có mắt thần trời sinh; DB: chuột vàng, mắt to ngũ sắc. Song đồng: mỗi mắt hai con ngươi."""
    F, DM, S = '#E8BE4A', '#A87C22', '#FFF0C0'
    NS = ('#E0483A', '#F2C230', '#4FB060', '#3E86D0', '#8A5AC0')
    q = ''.join(f'<path d="M0,0 L{19 * math.cos(2 * math.pi * i / 5 - 1.57):.1f},{19 * math.sin(2 * math.pi * i / 5 - 1.57):.1f} A19,19 0 0 1 {19 * math.cos(2 * math.pi * (i + 1) / 5 - 1.57):.1f},{19 * math.sin(2 * math.pi * (i + 1) / 5 - 1.57):.1f}Z" fill="{NS[i]}"/>' for i in range(5))
    mat = G.dat(37, -6, 1, q + e(0, 0, 19, 19, 'none', 3.2) + e(-6, 1, 4.6, 7.4, '#1A1C20', 0) + e(6, 1, 4.6, 7.4, '#1A1C20', 0) + e(-7, -5, 2, 2.6, '#FFFFFF', 0))
    return chuot(F, DM, S, dau_chuot(F, S, '#FFFFFF') + mat + G.dat(-74, 0, 1, mat), .86)


def thu_xa():
    """364: thú xa "do hai con quái thú nửa trâu nửa dê kéo". Đầu trâu, sừng khía và râu cằm của dê; vẽ hai con so le."""
    def con(F, DM, S):
        rau = p('M-18,72 C-18,98 -8,112 0,122 C8,112 18,98 18,72Z', DM, 3.2) + n_('M-6,88 L-2,106 M6,88 L3,106', 2.4)
        sg = d.doi_(p('M22,-48 C28,-86 60,-112 96,-104 C116,-98 122,-76 110,-60 C104,-78 88,-86 72,-80 C56,-74 50,-60 50,-40Z', '#D9CDB4') + n_('M40,-82 L52,-68 M60,-99 L66,-82 M84,-105 L84,-86 M104,-96 L98,-80', 2.8, '#6E6048'))
        h = dau_trau(F, S, '#E8A02E')
        i = h.index('<path d="M0,-66')
        tai = d.doi_(p('M62,-20 C82,-32 104,-28 114,-14 C102,0 80,4 64,-2Z', F))
        return duoi_cut(thu((F, DM, S), sg + tai + rau + h[i:], ma('tx'), k_dau=.94, guoc='#3A3230'))
    return G.dat(-76, -70, .72, con('#8A7460', '#5A4838', '#CDB79C')) + G.dat(52, 0, .82, con('#A08468', '#6A5240', '#E0CBAE'))


def thien_muc():
    """390: "toàn thân tròn như trái banh cả người đều là gai nhọn màu lửa đỏ", có "mấy chục con ngươi màu xanh". Gai hai lớp mọc quanh thân cầu."""
    g1, g2 = gai_nhon('#C8341E', '#F08050'), gai_nhon('#F2562A', '#FFB070')
    cx, cy = 0, -176
    vong = lambda n, r, h, w, g, l: ''.join(G.dat(cx + r * math.sin(a), cy - r * math.cos(a), 1, g(h + (9 if i % 3 == 0 else -7 if i % 3 == 1 else 0), w), math.degrees(a)) for i in range(n) for a in (2 * math.pi * (i + l) / n,))
    s = vong(26, 104, 78, 12, g1, 0) + vong(26, 100, 58, 12, g2, .5) + e(cx, cy, 112, 112, '#E2482A')
    m = lambda x, y, r: e(x, y, r, r * .9, '#F4FFF4', 2.8) + e(x, y, r * .66, r * .72, '#2FA866', 0) + e(x, y, r * .26, r * .58, '#12261C', 0) + e(x - r * .3, y - r * .32, r * .18, r * .2, '#FFFFFF', 0)
    ds = [(0, 0, 25)] + [(54 * math.sin(a), 54 * math.cos(a), 14.5) for a in (2 * math.pi * i / 8 for i in range(8))] + [(88 * math.sin(a), 88 * math.cos(a), 10) for a in (2 * math.pi * (i + .5) / 14 for i in range(14))]
    return s + ''.join(m(cx + x, cy + y, r) for x, y, r in ds)


def xa_lan():
    """437: "Trên đầu của nó có một cái sừng dài màu đỏ toả ra một mùi hương dễ chịu". Thú nhỏ dáng xạ hương (theo tên), làn hương hồng nhạt ở sừng."""
    F, DM, S = '#8C7A6A', '#5A4C40', '#E6D8C4'
    huong = nhoe('xlh', p('M-34,-250 C-60,-276 -34,-296 -44,-326 C-50,-350 -26,-372 6,-366 C-10,-352 -8,-338 0,-322 C10,-300 -4,-284 -10,-262 C-14,-248 -24,-244 -34,-250Z', '#F6A0B0', 0) + p('M-24,-262 C2,-280 -6,-298 14,-318 C28,-330 44,-326 50,-312 C34,-312 34,-296 26,-280 C16,-262 -2,-250 -24,-262Z', '#F6A0B0', 0), .75, 6)
    nanh = d.doi_(p('M9,58 L13,78 L18,57Z', '#FFFFFF', 2.2))
    h = bo_gac(dau_huou(F, S, '#3A2A20')) + nanh + sung_giua('#D8304A', '#8E1A30', 104, 11, -42)
    return huong + G.dat(0, 0, .88, duoi_cut(thu((F, DM, S), h, 'xlt', y_dau=-168, guoc='#3A3230', bo_nguc=True)))


def viem_linh():
    """447: thú lửa ở Dung Nham lộ. Thân đá sẫm nứt đường dung nham (tự chọn), chân ngâm trong dung nham, lửa mờ sau thân."""
    F, DM, S = '#5A3A38', '#3A2426', '#F0702A'
    s = G.bo(thu_goc((F, DM, S), '#FFE45A'), 'M-11,-232', 'M-28,-100')
    than = G.duong(s, 'M-40,-128')
    nut_ = n_('M60,-160 L74,-140 L66,-122 L84,-104 L78,-84 M112,-164 L104,-142 L120,-126 L112,-100 M-46,-70 L-36,-52 L-46,-34 M46,-70 L36,-50 L48,-30 M130,-84 L140,-62 L130,-46', 5, '#FF8A2A') + n_('M60,-160 L74,-140 L66,-122 L84,-104 L78,-84 M112,-164 L104,-142 L120,-126 L112,-100', 2, '#FFE08A')
    s = G.sau(s, 'M-40,-128', G.cat(ma('vl'), than, nut_, 3.6))
    s = trong_dau(s, n_('M-20,-226 L-10,-212 L-16,-200 M26,-224 L18,-210 L28,-198 M-76,-150 L-64,-142 M76,-146 L64,-140', 4.4, '#FF8A2A'))
    return aura_ngon('vlt', 4, 0, 1.2, .94, '#FF9050', '#FFC870') + d.T(s) + nuoc(-14, '#F0602A', '#A8321A', .9, '#FFD06A')


DS = [('Tam vĩ miêu', tam_vi), ('Cật kim thử', cat_kim), ('Xuyên sơn giáp', xuyen_son), ('Hỏa lang ba mắt', hoa_lang3), ('Hỏa diễm thử', hoa_diem_thu), ('Truy phong thỏ', truy_phong),
      ('Băng hỏa lang', bang_hoa), ('Thôi sơn thú', thoi_son), ('Chích giác lộc', chich_giac), ('cự lang đỏ', cu_lang_do), ('Song đồng thử', song_dong),
      ('thú xa quái thú nửa trâu nửa dê', thu_xa), ('Thiên mục yêu', thien_muc), ('Xạ Lan Thú', xa_lan), ('Viêm Linh thú', viem_linh)]
