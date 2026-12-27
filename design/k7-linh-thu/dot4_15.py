"""Lô 4-15 linh thú đợt 4 (bướm, ve, dế, kiến, trùng). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-15.md."""
from bo4 import *


def buom_canh_gioi():
    """178: "bươm bướm nhiều màu ... màu sắc trên người cũng dần dần biến ảo cho phù hợp với cảnh vật xung quanh". Bướm nhiều màu; hai con phía sau mờ dần theo màu nền (đang ẩn mình)."""
    van = G.p('M30,-160 C52,-206 92,-238 132,-240 C140,-214 134,-184 112,-164 C84,-152 54,-152 30,-160Z', '#F2A53A', 0) + G.p('M44,-166 C62,-196 92,-218 120,-220 C124,-200 118,-182 102,-172 C82,-162 60,-162 44,-166Z', '#F2D86A', 0) + e(100, -196, 13, 13, '#4A8AD8', 2.8) + e(100, -196, 5, 5, '#FFFFFF', 0) + G.p('M34,-138 C60,-138 92,-126 104,-104 C100,-86 84,-78 68,-84 C48,-96 36,-116 34,-138Z', '#6FC88A', 0) + e(84, -104, 9, 9, '#D8487A', 2.6)
    mot = lambda: bo_bong(nga('#E0567A', '#6A4A3A', '#3A2A24', '#2A2E33', van=van))
    return G.dat(-116, -216, .42, f'<g opacity=".34">{mot()}</g>', -14) + G.dat(122, -196, .46, f'<g opacity=".5">{mot()}</g>', 12) + G.dat(0, -30, .92, mot())


def hac_ti_co():
    """227: Hắc Ti Cổ, độc cổ của Cổ Độc Tông (Hoàng Long). Cổ trùng đen, thân tằm nhỏ tua tủa sợi tơ đen (theo tên "hắc ti"), mắt xanh lục độc."""
    ti = ''.join(n_(f'M{x},{y} C{x + a * .4:.0f},{y - 20} {x + a * 1.2:.0f},{y - 28} {x + a:.0f},{y - 52 - h}', 3, '#2A2B33') for x, y, a, h in ((168, -78, 18, 0), (150, -62, 6, 8), (128, -64, 14, 4), (104, -66, -6, 12), (82, -68, 12, 0), (58, -74, -8, 10), (34, -76, 10, 6), (8, -84, -10, 4), (-10, -88, 14, 14)))
    s = sang_vien(tam('#33343E', '#474955', '#1E1F26', '#7EE04A', dom='#7EE04A').replace('stroke="#22262C"', 'stroke="#6A6F80"'))
    i = s.index('/>') + 2
    return G.dat(0, 0, .96, s[:i] + ti + s[i:])


def toan_tam_trung():
    """333: Toàn tâm trùng "thân thể bé như sợi lông, dùng mắt thường thì cơ hồ không thể nhìn rõ", theo huyết mạch về tim. Vẽ phóng to: trùng sợi đỏ mảnh uốn quanh một trái tim mờ (minh họa nơi ký sinh)."""
    tim = 'M0,-60 C-60,-104 -118,-150 -110,-206 C-104,-250 -46,-262 0,-212 C46,-262 104,-250 110,-206 C118,-150 60,-104 0,-60Z'
    t_ = nhoe('ttt', G.p(tim, '#F2A0A0', 0), .55, 5)
    b = K.But('tttr', '#4A1014', 3.4)
    # user 2026-12-27: đầu liền thân (một đường bao, phình nhẹ rồi thuôn về mõm), miệng rắn nhỏ
    c = K.cong([(-150, -96, .6), (-112, -124, 5), (-60, -96, 6.5), (0, -118, 7.5), (56, -96, 7.5), (92, -140, 7.5), (50, -176, 7.5), (-10, -158, 7.5), (-66, -182, 8), (-44, -226, 8.5), (4, -238, 9), (28, -238, 14), (50, -234, 12.5), (70, -229, 8), (80, -226, 1.5)])
    than = t.dai(c, 1, -1)
    dau = e(46, -241, 4.6, 5.2, '#FFE04A', 2.4) + e(47, -241, 1.7, 3.2, '#1A1012', 0) + n_('M80,-226 C70,-222 58,-223 46,-227', 2.8, '#4A1014') + p('M64,-224 L62,-215 L58,-224Z', '#FFFFFF', 1.6) + n_('M79,-226 L94,-222 M94,-222 L102,-227 M94,-222 L101,-215', 2.4, '#8E1A24') + e(72, -231, 1.2, 1.2, '#4A1014', 0)
    return t_ + b.p(than, '#D8323A') + dau


def kim_thien():
    """398: đàn Kim Thiền (ve sầu) của Diệu Âm môn dùng theo dõi. Ve vàng kim nhìn từ trên: đầu rộng mắt lồi hai bên, hai cặp cánh màng dài phủ dọc thân; ba con so le."""
    def ve_(ma):
        canh = d.doi_(f'<path d="M14,-34 C52,-28 84,20 78,104 C58,112 34,76 20,30 C14,8 10,-14 14,-34Z" fill="#FFF6D8" fill-opacity=".85" stroke="#2A2E33" stroke-width="3.4" stroke-linejoin="round"/>' + n_('M20,-24 C46,0 64,44 74,98 M22,0 C36,28 50,60 66,92 M44,0 L30,40 M60,28 L44,66', 2.2, '#C99A2E'))
        than = p('M0,-40 C28,-40 32,-8 26,30 C20,66 10,90 0,98 C-10,90 -20,66 -26,30 C-32,-8 -28,-40 0,-40Z', '#E8B52E', 3.6) + n_('M-26,16 Q0,28 26,16 M-24,34 Q0,46 24,34 M-19,54 Q0,64 19,54 M-13,72 Q0,80 13,72', 3, '#A87A12')
        ng = p('M-36,-52 C-20,-62 20,-62 36,-52 C38,-34 24,-24 0,-24 C-24,-24 -38,-34 -36,-52Z', '#F2CC5A', 3.6) + n_('M-14,-50 C-8,-40 -8,-34 -12,-28 M14,-50 C8,-40 8,-34 12,-28', 2.6, '#A87A12')
        dau = d.doi_(n_('M10,-82 C14,-96 22,-104 32,-108', 3) + p('M20,-46 C44,-44 58,-30 60,-10', 'none', 0)) + p('M-40,-66 C-34,-84 34,-84 40,-66 C36,-54 -36,-54 -40,-66Z', '#E8B52E', 3.6) + d.doi_(e(38, -68, 12, 12.5, '#D8432E', 3.4) + e(35, -72, 3, 3.4, '#FFFFFF', 0))
        chan = d.doi_(n_('M30,-44 L58,-58 L66,-42 M30,-30 L62,-26 L74,-4', 7.4) + n_('M30,-44 L58,-58 L66,-42 M30,-30 L62,-26 L74,-4', 2.6, '#C99A2E'))
        return chan + than + canh + ng + dau
    return G.dat(-112, -250, .62, ve_(1), -18) + G.dat(116, -236, .58, ve_(2), 20) + G.dat(0, -142, 1.22, ve_(3))


def hac_trung_de():
    """422: "một con hắc trùng giống như dế mèn ... vây quanh quang đoàn màu trắng, không ngừng kêu to", bay ra từ khúc xương. Dế mèn đen nhìn chếch, râu dài, đùi sau to; quang đoàn trắng bên cạnh."""
    F, V = '#33343E', '#767B8C'
    q = lambda D_, m=F, w=3.8: G.p(D_, m, w).replace('stroke="#2A2E33"', f'stroke="{V}"')
    nn = lambda D_, w=3, m=V: n_(D_, w, m)
    ong_ = lambda D_, w: n_(D_, w + 7, V) + n_(D_, w, F)
    s = nn('M150,-60 L186,-78 M150,-50 L190,-52', 5)
    s += ong_('M30,-50 L44,-22 L30,0', 6) + ong_('M-20,-48 L-10,-20 L-26,0', 6)
    s += q('M-46,-78 C-30,-108 60,-118 120,-92 C150,-78 162,-58 152,-46 C120,-30 0,-28 -40,-44 C-54,-52 -54,-66 -46,-78Z') + ''.join(nn(f'M{x},-46 Q{x + 8},-40 {x + 16},-36') for x in (20, 46, 72, 98))
    s += q('M-40,-88 C-10,-116 70,-118 128,-86 C100,-76 30,-70 -20,-74Z', '#454752') + nn('M-16,-86 C20,-100 70,-100 112,-88 M10,-78 C30,-92 56,-98 80,-98', 2.6)
    s += q('M60,-64 C74,-116 96,-140 114,-148 C126,-142 122,-116 96,-60 C84,-48 66,-50 60,-64Z') + ong_('M114,-140 L146,-66 L168,-2 L184,0', 5) + nn('M130,-104 l10,-2 M138,-86 l10,-2 M146,-64 l10,-2', 3)
    s += q('M-46,-96 C-28,-104 -14,-96 -14,-70 C-14,-46 -28,-38 -46,-40Z', '#454752')
    s += q('M-46,-104 C-86,-110 -112,-84 -108,-56 C-104,-34 -76,-28 -48,-36 C-36,-56 -36,-86 -46,-104Z')
    s += e(-78, -76, 13, 15, '#E8B52E', 3) + e(-80, -75, 6, 8.6, '#17181D', 0) + e(-84, -81, 3, 3.6, '#FFFFFF', 0) + nn('M-102,-46 Q-90,-40 -78,-44', 3.2)
    s += nn('M-84,-106 C-96,-168 -60,-226 0,-240 M-96,-98 C-128,-140 -168,-158 -200,-150', 4) + ong_('M-34,-40 L-52,-16 L-70,0', 6)
    keu = n_('M-128,-66 C-136,-60 -136,-46 -128,-40 M-142,-74 C-154,-62 -154,-44 -142,-32', 3.4, '#9AA0B0')
    quang_ = nhoe('dem', e(-120, -230, 40, 38, '#FFFFFF', 0), .95, 9) + e(-120, -230, 20, 19, '#FFFFFF', 0)
    return BONG_DAT(150, 20) + quang_ + s + keu


def thien_tinh_kien():
    """449: Thiên Tinh Kiến, linh trùng kiến xếp thứ chín Kỳ trùng bảng, một loại phi trùng (chỉ nhắc tên). Kiến khung 19 xanh đêm, chấm sao sáng trên bụng, đôi cánh trong; bay (tự chọn theo tên)."""
    s = G.to(G.doc('19'), {'#C65D33': '#33508E', '#7D321B': '#1E2F5C', '#F3CB97': '#8FB0E8', '#F0A92B': '#F2D85A'})
    canh = d.hai_canh(16, -132, 1.2, -36, '#EAF4FF', '#BBD4F2', .85) + d.hai_canh(16, -124, .92, -4, '#EAF4FF', '#BBD4F2', .85)
    sao = ''.join(d.sao4(x, y, r, '#FFF6C8') for x, y, r in ((0, -92, 7), (-12, -66, 6), (13, -60, 6), (0, -36, 6), (-30, -214, 5), (30, -214, 5), (0, -224, 7)))
    i = s.index('<ellipse cx="0" cy="-128"')
    return bay(d.T(s[:i] + canh + s[i:] + sao), 30, 1.04)


def tu_di_trung():
    """669: "Tu Di Trùng ... một trong những thượng cổ kỳ trùng nổi danh", xé mở không gian tạo khe; DB: ấu trùng dài sáu trượng, bốn cánh bạc, nanh sắc. Sâu tím than đốt bạc, bốn cánh bạc, nanh, cạnh một khe không gian tối."""
    khe = nhoe('tdt', G.p('M150,-300 C168,-256 172,-210 160,-150 C140,-196 136,-250 150,-300Z', '#8A7AF0', 0), .8, 6) + p('M151,-286 C160,-250 164,-210 158,-168 C146,-204 144,-248 151,-286Z', '#17141F', 2.6).replace('#2A2E33', '#B8A8FF')
    ve_ = lambda x, y, k, r: G.dat(x, y, k, G.p('M0,0 C26,-34 90,-58 128,-40 C138,-20 108,6 60,14 C30,18 8,12 0,0Z', '#DCE4EE', 3.2) + n_('M8,-3 C44,-24 82,-36 118,-34 M22,3 C54,-4 86,-10 112,-20', 2.4, '#8E9AAE'), r)
    canh = ve_(-24, -92, 1.0, -78) + ve_(6, -78, 1.05, -48) + ve_(44, -66, .86, -66) + ve_(66, -62, .9, -36)
    ng = ''.join(n_(f'M{x},{y - r + 4} Q{x + 13},{y} {x},{y + r - 6}', 4, '#C3CCDA') for x, y, r in ((140, -38, 30), (98, -34, 36), (48, -38, 40), (-4, -46, 43)))
    nanh = G.dat(-62, -186, 1, d.doi_(p('M22,26 C44,30 46,58 20,70 C28,56 26,46 12,42Z', '#E8EDF4', 3.2)))
    return khe + tam('#4A4470', '#6A6494', '#2E2A4A', '#F2C23A', van=ng + canh, them=nanh)


def doc_nga():
    """766: "mấy trăm con cự đại phi nga ... to nhỏ cỡ bàn tay hai cánh chớp động không ngừng, miệng phun độc phấn năm màu". Ba con ngài xám nâu so le, bụi phấn năm màu mờ."""
    van = G.p('M36,-170 C58,-208 96,-234 130,-236 C134,-216 128,-200 118,-186 C88,-194 60,-186 36,-170Z', '#8E6A8E', 0) + n_('M60,-112 C78,-108 94,-100 104,-90', 5, '#8E6A8E')
    mot = lambda: bo_bong(nga('#6E5E6A', '#D8C6B4', '#3A2E38', '#C8E03A', van=van))
    phan = e(-120, -120, 56, 40, '#F2707A', 0) + e(-40, -60, 58, 38, '#F2C85A', 0) + e(50, -56, 58, 38, '#6FD08A', 0) + e(126, -112, 56, 40, '#6FB0F0', 0) + e(0, -300, 66, 36, '#B48AF0', 0)
    return nhoe('dn', phan, .6, 14) + G.dat(-112, -200, .5, mot(), -14) + G.dat(114, -210, .46, mot(), 14) + G.dat(0, -36, .82, mot())


def ma_diep():
    """814: "Ma điệp (bướm ma) Thánh giới", coi linh trùng chưa trưởng thành là thuốc bổ (chỉ nhắc tên). Bướm đen tím, hoa văn hình mắt đỏ trên cánh, ma khí đen mờ (tự chọn)."""
    van = G.p('M34,-164 C54,-204 92,-236 132,-240 C140,-214 134,-184 112,-164 C84,-152 56,-154 34,-164Z', '#4A2A66', 0) + p('M78,-196 C90,-212 110,-212 122,-198 C110,-182 90,-182 78,-196Z', '#F2E0E0', 2.6) + e(100, -197, 9, 10, '#D8242A', 0) + e(100, -197, 3, 8, '#17121C', 0) + n_('M46,-128 C70,-120 92,-108 102,-92 M44,-116 C60,-108 76,-98 84,-86', 4, '#A04AC8')
    khi = ''.join(e(x, y, r, r * .8, '#1E1626', 0) for x, y, r in ((-130, -170, 60), (130, -170, 60), (0, -90, 84), (-80, -110, 60), (80, -110, 60), (0, -230, 70)))
    return nhoe('md', khi, .4, 16) + bay(nga('#2A2036', '#5E4A6E', '#17121C', '#F03A3A', van=van), 30, 1.06)


DS = [('bươm bướm cảnh giới', buom_canh_gioi), ('Hắc Ti Cổ', hac_ti_co), ('Toàn tâm trùng', toan_tam_trung), ('Kim Thiền', kim_thien), ('hắc trùng giống dế mèn', hac_trung_de),
      ('Thiên Tinh Kiến', thien_tinh_kien), ('Tu Di Trùng', tu_di_trung), ('độc nga', doc_nga), ('Ma điệp', ma_diep)]
