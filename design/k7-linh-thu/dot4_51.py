"""Lô 4-51 linh thú đợt 4 (thú bốn chân và vật có linh). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-51.md."""
import hoa_van_co as HV
from dot4 import lien_khoi, thuon_d
from thu5 import *


def soi_u_am():
    """1811: "một bầy sói u âm tới cả mười vạn con", cự lang "trong mắt chớp động xanh biếc u quang". Sói xám sẫm, mắt xanh biếc phát sáng, sương u ám mờ dưới chân; vẽ hai con so le."""
    s = sang_vien(soi('#5C6470', '#353B46', '#98A2AC', '#4FE0C0'), '#20242C')
    q = nhoe('sua', e(20, -16, 170, 34, '#7C8894', 0) + e(-90, -30, 90, 30, '#7C8894', 0), .6, 13)
    return G.dat(-84, -74, .62, s) + G.dat(38, 0, .86, s.replace('ma-', 'mb-')) + q


def quai_vat():
    """1835: quái vật "vẫn có một chút linh trí", phong ấn "trong Cửu Dương Cương Nhật đại trận". Truyện không tả hình: khối bóng tối không rõ dạng, chín mặt trời của đại trận vây quanh."""
    vong = e(0, -190, 158, 158, 'none', 9).replace('#2A2E33', '#F0B040') + e(0, -190, 158, 158, 'none', 3).replace('#2A2E33', '#FFF0B8')
    mt = ''
    for i in range(9):
        a = 2 * math.pi * i / 9
        x, y = 158 * math.sin(a), -190 - 158 * math.cos(a)
        tia = ''.join(G.dat(x, y, 1, p('M-5,-19 L0,-31 L5,-19Z', '#F08A2A', 2), 45 * k) for k in range(8))
        mt += tia + e(x, y, 20, 20, '#FFC83A', 3) + e(x - 5, y - 6, 7, 5, '#FFF0B8', 0)
    from dot_bu import bong_khong_ro
    b = G.to(bong_khong_ro(), {'#6E7480': '#4A3E50', '#9298A4': '#7A6A84', '#F1ECE0': '#FFB060'}).replace('bkr-', 'qvb-')
    return nhoe('qvn', e(0, -190, 170, 170, '#FFD98A', 0), .5, 14) + G.dat(0, -26, .96, b) + vong + mt


def tu_su():
    """1887: "một đầu tử sắc cự sư (sư tử)". Sư tử tím, bờm tím sẫm."""
    return G.dat(0, 0, 1.08, d.T(su_tu(('#9A78C8', '#654A92', '#E4D6F4'), '#5E3E94', '#402868', '#FFD23A')))


def duoc_linh():
    """1964: dược linh tiến giai Thông Huyền, chỉ nhắc Dược Linh Chi Cốt dùng luyện đan. Dược linh là linh dược hóa linh: củ sâm có mặt nhỏ, lá và chùm quả đỏ trên đầu, linh quang lục nhạt."""
    F, DM, S = '#EBCB8E', '#B08A4C', '#FBEBC4'
    ds = ['M0,-236 C50,-236 78,-202 76,-160 C74,-116 62,-76 34,-58 C14,-48 -14,-48 -34,-58 C-62,-76 -74,-116 -76,-160 C-78,-202 -50,-236 0,-236Z',
          thuon_d((-24, -70), [(-34, -40, -46, -24, -44, -6), (-44, 6, -60, 8, -72, 4)], 40), thuon_d((24, -70), [(34, -40, 46, -24, 44, -6), (44, 6, 60, 8, 72, 4)], 40),
          thuon_d((-60, -126), [(-90, -110, -104, -90, -108, -66), (-110, -52, -122, -48, -130, -54)], 30), thuon_d((60, -126), [(90, -110, 104, -90, 108, -66), (110, -52, 122, -48, 130, -54)], 30)]
    than = lien_khoi(ds, F, 3.6, '#2A2E33')
    ngan = n_('M-40,-96 Q-22,-90 -6,-96 M12,-84 Q28,-78 42,-86 M-20,-72 Q-6,-68 8,-73 M-64,-178 Q-56,-174 -50,-178 M50,-196 Q58,-190 66,-194 M-92,-98 L-100,-90 M92,-98 L100,-90 M-40,-34 L-30,-30 M40,-34 L30,-30', 3, DM)
    mat = d.doi_(e(26, -156, 10, 13, '#2E7A48', 3) + e(26, -155, 5, 8, '#17191F', 0) + e(22, -161, 3, 3.6, '#FFFFFF', 0) + n_('M14,-178 L38,-182', 4) + e(44, -134, 10, 6, '#F2A890', 0)) + n_('M-12,-128 Q0,-118 12,-128', 3.2)
    la = lambda g, k: G.dat(0, -236, k, p('M-7,4 C-10,-30 -34,-56 -30,-92 C-26,-108 -10,-122 0,-130 C10,-122 26,-108 30,-92 C34,-56 10,-30 7,4Z', '#5EB060') + n_('M0,-4 V-108 M0,-46 L-16,-64 M0,-46 L16,-64 M0,-72 L-15,-90 M0,-72 L15,-90', 2.6, '#2F7440'), g)
    qua = nen('M0,-236 V-296', 6, '#5EB060') + ''.join(e(x, y, 10, 10, '#E03A34', 3) + e(x - 3, y - 3, 3, 3, '#FFC8BE', 0) for x, y in ((-14, -298), (14, -298), (0, -286), (0, -312)))
    return nhoe('dlq', e(0, -170, 150, 170, '#B8F0C0', 0), .6, 16) + bong_dat(84) + la(-72, .8) + la(72, .8) + la(-38, .92) + la(38, .92) + than + ngan + mat + qua


def doc_giac_ma():
    """1982: thú xa "do bốn con độc giác mã kéo". Ngựa trắng một sừng (màu tự chọn), đai kéo xe ở ngực."""
    F, DM, S = '#F4F2EC', '#C8C4BA', '#EBD9CF'
    B = '#8E9CC0'
    h = dau_ngua(F, S, B, '#5A78C8') + sung_giua('#F0D48A', '#B08E3E', 92, 11, -56)
    dai = n_('M-58,-112 C-36,-66 36,-66 62,-116', 13, '#2A2E33') + n_('M-58,-112 C-36,-66 36,-66 62,-116', 7, '#7A4A2E')
    s = thu((F, DM, S), h, 'dgm', y_dau=-184, guoc='#4A4650', bo_nguc=True, sau_than=duoi_ngua(B, '#5E6C94'), tren_than=dai)
    return duoi_cut(s, 'C144,-170 144,-166 140,-164C132,-166 126,-167 118,-168')


def nhiep_hon():
    """1999: "gặp một đám Nhiếp Hồn thú", hút mất hơn nửa pháp lực; con biến dị giống hệt con thường. Truyện không tả hình: thú xám lam mắt trắng u quang, miệng tròn há để hút, luồng pháp lực nhạt cuốn vào miệng."""
    F, DM, S = '#6A7A96', '#404C64', '#B6C2D4'
    h = dau_hoan(F, DM, '#E6F2FF', nanh=False)
    mieng = e(0, 40, 21, 18, DM, 3.4) + e(0, 41, 14, 12, '#17131E', 0) + ''.join(G.dat(0, 41, 1, p('M-3.4,-15 L0,-7 L3.4,-15Z', '#FFFFFF', 1.6), g) for g in range(0, 360, 45))
    luong = nhoe('nhl', p('M0,-124 C-40,-96 -90,-92 -112,-54 C-124,-34 -144,-28 -166,-36 C-154,-4 -122,-4 -96,-36 C-74,-66 -34,-76 4,-116Z', '#A8D8F6', 0) + p('M-2,-120 C-14,-84 8,-60 -8,-26 C-14,-10 -30,-2 -44,-2 C-8,12 22,-6 24,-36 C26,-66 10,-90 8,-120Z', '#A8D8F6', 0), .85, 4)
    return G.dat(6, 0, 1, thu((F, DM, S), h + mieng, 'nht', bo_nguc=True) + G.dat(-30, 0, 1, luong))


def su_tu_co():
    """2188: mấy con sư tử "toàn thân cháy rừng rực", DB gọi cổ thú. Sư tử đỏ cam trong một ngọn lửa lớn, hoa văn cổ ở chân và mũi."""
    s = su_tu(('#E07A34', '#9C4420', '#FFD9A0'), '#D8401E', '#8E2414', '#FFE45A')
    hv = HV.doi(G.dat(41, -24, .52, HV.moc_s(), -6)) + G.dat(130, -46, .5, HV.moc_s(), 10)
    s = s.replace(d.DAU01, hv + d.DAU01, 1)
    s = trong_dau(s, HV.doi(G.dat(25, -130, .3, HV.moc_s(), 78)))
    return aura_ngon('stc', 6, 0, 1.34, .97) + d.T(s)


def bo_ngua():
    """2237: đàn thú lớn "có hình dáng đầu bò thân ngựa" trên thảo nguyên. Đầu bò sừng ngắn, đuôi chùm ngựa."""
    F, DM, S = '#A8744A', '#6C452A', '#EBCDA8'
    h = dau_trau(F, S, '#3A2A20')
    h = d.doi_(p('M34,-50 C56,-60 78,-68 88,-98 C104,-74 92,-40 46,-26Z', '#E8DEC8') + p('M62,-20 C82,-32 104,-28 114,-14 C102,0 80,4 64,-2Z', F)) + h[h.index('<path d="M0,-66'):]
    dom = p('M0,-62 C14,-40 12,-10 20,16 C8,26 -8,26 -20,16 C-12,-10 -14,-40 0,-62Z', '#F6EADA', 0)
    s = thu((F, DM, S), h + dom, 'bng', k_dau=.86, y_dau=-176, guoc='#3A3230', bo_nguc=True, sau_than=duoi_ngua('#4A3024', '#7E5A40'))
    return duoi_cut(s, 'C144,-170 144,-166 140,-164C132,-166 126,-167 118,-168')


def my_ho():
    """2257: Tam Vĩ Mỵ Hồ "có thêm ba cái đuôi màu phấn hồng". Chân thân hồ ly trắng (tự chọn), ba đuôi hồng xòe từ hông."""
    F, DM, S = '#FBF3F0', '#D9A8B0', '#FFFFFF'
    s = ho_ly(F, DM, S, '#C2507E', duoi=((64, 1.12), (32, 1.16), (0, 1.12)), CHOP='#F4A6BE')
    return G.dat(-12, 0, .98, s)


def loi_su():
    """2258: Hoàng Kim Lôi Sư, một trong tam đại thánh thú Lôi Minh đại lục, "vừa sinh ra đã có năng lực thiên phú điều khiển lôi điện". Sư tử vàng kim, tia lôi tím nằm trên thân."""
    s = su_tu(('#F6C63A', '#B9861E', '#FFF3C4'), '#D9971E', '#8E5A10', '#8A4AD8')
    tia = tia_set(((104, -146, .42, 28), (138, -96, .36, 70), (-41, -46, .28, 80), (42, -46, .28, 100)), '#F3E4FF', '#8A3AD0')
    s = s.replace(d.DAU01, tia + d.DAU01, 1)
    s = trong_dau(s, tia_set(((0, -262, .3, 0), (-84, -214, .28, -40), (84, -214, .28, 40)), '#F3E4FF', '#8A3AD0'))
    return G.dat(0, 0, 1.06, d.T(s))


def huyet_linh():
    """2287: từng cái "đầu lâu đầy máu" bay ra từ "cuồn cuộn khí đen", phình thành bánh xe khổng lồ, kêu quái dị. Đầu lâu lơ lửng, máu chảy, khí đen mờ."""
    F, S, M = '#EFE4D2', '#C9B79C', '#B4141E'
    kh = nhoe('hlk', ''.join(e(x, y, r, r * .9, '#3A3038', 0) for x, y, r in ((0, -200, 150), (-110, -130, 70), (110, -130, 70), (-90, -290, 60), (90, -290, 60))), .55, 18)
    so = 'M0,-338 C88,-338 142,-282 140,-212 C138,-176 120,-156 104,-146 C98,-128 98,-116 92,-104 C60,-92 -60,-92 -92,-104 C-98,-116 -98,-128 -104,-146 C-120,-156 -138,-176 -140,-212 C-142,-282 -88,-338 0,-338Z'
    ham = p('M-76,-104 C-78,-70 -60,-44 0,-42 C60,-44 78,-70 76,-104 C40,-92 -40,-92 -76,-104Z', S)
    mieng = p('M-72,-112 C-40,-98 40,-98 72,-112 C70,-84 44,-70 0,-68 C-44,-70 -70,-84 -72,-112Z', '#2A1014', 3.2)
    rang = ''.join(p(f'M{x - 8},-113 L{x - 7},-90 L{x + 7},-90 L{x + 8},-113Z', '#FBF4E6', 2.4) for x in (-51, -34, -17, 0, 17, 34, 51)) + ''.join(p(f'M{x - 7},-66 L{x - 6},-83 L{x + 6},-83 L{x + 7},-66Z', '#FBF4E6', 2.4) for x in (-32, -16, 0, 16, 32))
    mau_ = p('M-150,-350 L150,-350 L150,-262 C140,-250 138,-226 128,-226 C118,-226 118,-262 106,-266 C96,-268 96,-282 84,-282 C72,-282 74,-296 60,-296 C48,-296 50,-262 38,-262 C26,-262 28,-292 14,-294 C0,-296 0,-280 -14,-280 C-28,-280 -26,-300 -42,-300 C-58,-300 -54,-268 -68,-268 C-82,-268 -80,-284 -94,-280 C-108,-276 -104,-218 -118,-218 C-130,-218 -132,-256 -150,-262Z', M, 0)
    mat = d.doi_(p('M18,-206 C22,-242 78,-250 94,-216 C102,-184 78,-160 50,-164 C28,-168 16,-184 18,-206Z', '#2A1014', 3.6) + e(56, -202, 13, 14, '#FF4A3A', 0) + e(56, -202, 5.5, 6.5, '#FFE6B0', 0) + p('M60,-166 C66,-152 66,-140 60,-128 C54,-140 54,-152 60,-166Z', M, 0))
    mui = p('M0,-166 C10,-156 18,-142 14,-132 L0,-138 L-14,-132 C-18,-142 -10,-156 0,-166Z', '#2A1014', 3)
    giot = p('M-40,-46 C-34,-30 -34,-16 -40,-8 C-46,-16 -46,-30 -40,-46Z M30,-46 C38,-24 38,-4 30,8 C22,-4 22,-24 30,-46Z', M, 2.4)
    return kh + G.dat(0, -34, .92, ham + mieng + p(so, F) + G.cat(ma('hl'), so, mau_, 4) + n_('M-86,-300 L-70,-318 M96,-244 L112,-236 L108,-220', 3.4, S) + mat + mui + rang + giot)


def hai_ma():
    """2318: hải thú "là Hải Mã nhưng lớn gấp trăm lần bình thường", "nửa người lại bị một vòng tròn ánh vàng rực rỡ khóa lại". Cá ngựa lớn lam tím, vòng sáng vàng siết ngang thân."""
    F, DM, S = '#6C86C4', '#3E5288', '#D6E0F6'
    than = 'M-34,-338 C6,-352 52,-332 62,-292 C70,-262 58,-240 60,-216 C96,-190 104,-136 78,-96 C62,-70 34,-56 32,-34 C32,-12 58,-8 64,-26 C68,-40 54,-48 46,-42 C52,-62 88,-56 90,-28 C92,4 60,22 30,16 C-4,8 -12,-22 0,-52 C10,-78 -14,-92 -26,-122 C-40,-158 -28,-194 -4,-222 C-12,-234 -22,-242 -34,-250 L-104,-240 C-120,-238 -128,-250 -126,-262 C-124,-274 -114,-280 -102,-280 L-60,-288 C-64,-310 -54,-330 -34,-338Z'
    dot = ''.join(n_(f'M{a},{y} Q{(a + b) / 2},{y + 12} {b},{y - 4}', 3.2, DM) for a, b, y in ((-8, 66, -206), (-24, 90, -182), (-32, 98, -156), (-30, 98, -130), (-20, 88, -104), (-6, 68, -80), (0, 48, -56), (-4, 34, -34), (0, 34, -12)))
    bung = p('M-60,-250 L-4,-222 C-26,-190 -10,-150 0,-120 C12,-92 20,-70 6,-40 L-60,-40Z', S, 0)
    vay = p('M84,-190 C112,-206 136,-200 150,-182 C140,-172 142,-162 148,-152 C136,-146 136,-136 138,-124 C120,-116 102,-118 88,-126Z', '#9CB2E6') + n_('M94,-176 L134,-180 M96,-158 L134,-154 M94,-140 L126,-132', 2.8, DM)
    mao = ''.join(p(f'M{x - 12},{y + 12} L{x + 6},{y - 24} L{x + 14},{y + 12}Z', '#9CB2E6', 3.2) for x, y in ((-22, -344), (8, -346), (36, -334), (58, -308)))
    dau = e(4, -292, 17, 18, '#F2C23A', 3.4) + e(2, -291, 7, 10, '#1A1C20', 0) + e(-2, -298, 4, 4.6, '#FFFFFF', 0) + n_('M-18,-316 L22,-322', 5.4) + e(-114, -264, 3, 4, '#1A1C20', 0) + n_('M-124,-254 L-108,-250', 3)
    nua = lambda sau: f'<path d="M-74,-128 A96,30 0 0 {0 if not sau else 1} 142,-128" fill="none" stroke="#B8801A" stroke-width="21"/><path d="M-74,-128 A96,30 0 0 {0 if not sau else 1} 142,-128" fill="none" stroke="#FFD23A" stroke-width="14"/><path d="M-74,-131 A96,30 0 0 {0 if not sau else 1} 142,-131" fill="none" stroke="#FFF6C8" stroke-width="4"/>'
    g = nhoe('hmg', f'<ellipse cx="34" cy="-128" rx="108" ry="34" fill="none" stroke="#FFD860" stroke-width="34"/>', .75, 9)
    return G.dat(-6, -14, .97, g + nua(True) + vay + mao + p(than, F) + G.cat(ma('hma'), than, bung + dot, 4) + dau + nua(False))


def binh_linh():
    """2363-2365: Bình Linh của Chưởng Thiên Bình, bình nhỏ màu vàng nhạt có đôi mắt đen (DB). Bình tròn cổ ngắn, lơ lửng trong quầng sáng nhạt."""
    F, DM, S = '#F0DC98', '#C2A450', '#FFF8DC'
    b = 'M-24,-250 L24,-250 C22,-228 26,-216 44,-204 C86,-180 104,-142 96,-100 C90,-66 64,-46 40,-42 L-40,-42 C-64,-46 -90,-66 -96,-100 C-104,-142 -86,-180 -44,-204 C-26,-216 -22,-228 -24,-250Z'
    ho = p('M20,-280 C62,-210 80,-120 30,-30 L120,-30 L120,-280Z', '#E2C878', 0) + p('M-100,-66 C-40,-54 40,-54 100,-66 L100,-30 L-100,-30Z', DM, 0) + n_('M-60,-194 C-24,-182 24,-182 60,-194 M-98,-72 C-40,-60 40,-60 98,-72', 3.2, DM)
    mat = d.doi_(e(34, -128, 14, 19, '#17191F', 0) + e(29, -136, 5, 6.4, '#FFFFFF', 0) + e(38, -120, 2.6, 3, '#FFFFFF', 0))
    s = p('M-34,-268 L34,-268 C40,-262 40,-254 34,-248 L-34,-248 C-40,-254 -40,-262 -34,-268Z', F)
    return nhoe('blq', e(0, -150, 140, 140, '#FFF0B0', 0), .7, 18) + G.dat(0, -30, .92, p(b, F) + G.cat(ma('bl'), b, ho, 4) + s + p('M-30,-42 L30,-42 L36,-28 L-36,-28Z', DM) + e(-60, -150, 9, 24, S, 0, ex='transform="rotate(24 -60 -150)"') + mat)


DS = [('Sói u âm', soi_u_am), ('quái vật bị phong ấn', quai_vat), ('tử sắc cự sư', tu_su), ('Thông Huyền Dược Linh', duoc_linh), ('độc giác mã', doc_giac_ma), ('Nhiếp Hồn thú', nhiep_hon),
      ('sư tử cổ thú', su_tu_co), ('thú đầu bò thân ngựa', bo_ngua), ('Tam Vĩ Mỵ Hồ', my_ho), ('Hoàng Kim Lôi Sư', loi_su), ('Huyết Linh', huyet_linh), ('hải mã Trấn Hải Cung', hai_ma), ('Bình Linh', binh_linh)]
