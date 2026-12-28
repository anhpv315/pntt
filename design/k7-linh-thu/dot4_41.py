"""Lô 4-41: ma vật, ma thú trên đường vào Ma giới, thú triều Hạo Lang, thú của Trữ gia (1897-1976)."""
from thu7 import *


def ma_dau_ngua():
    """1897: ma vật thân người đầu ngựa (DB), "tay cầm mộc côn, thân khoác da thú cao hơn mười truợng, bộ dáng vô cùng hung ác". Lông nâu tự chọn."""
    DA, DM = '#8A6248', '#5A3C2A'
    dau = dau_ngua(DA, '#B08C70', '#2E211A', '#E0402E') + p('M-19,72 L-13,84 L-8,73Z M8,73 L13,84 L19,72Z', '#FFFFFF', 2.2)
    da_thu = p('M-54,-150 L36,-164 L50,-100 L54,-86 L64,-44 L48,-50 L38,-34 L22,-46 L6,-30 L-10,-46 L-26,-34 L-40,-50 L-62,-42 L-54,-86Z', '#C09A62', 3.6) + ''.join(p(f'M{x},{y} l8,-3 l3,8 l-8,4Z', '#7A5A32', 0) for x, y in ((-34, -128), (6, -136), (-20, -98), (22, -104), (-40, -70), (0, -72), (32, -68)))
    return d.nguoi(DA, DA, DA, DM, G.dat(0, -226, .92, dau), to_tay=1.35, ao=DA, them=da_thu, cam=gay_lon(), nam=16)


def rang_kiem():
    """1897: "hắc sắc ma thú hình thái phảng phất cọp răng kiếm". Hổ đen, hai răng kiếm dài mọc từ hàm trên."""
    s = G.bo(thu_goc(('#454852', '#2A2C34', '#7C808C'), '#F2C23A'), 'M-11,-232', 'M9,-117')
    s = tren_minh(s, p('M66,-172 L78,-132 L88,-172Z M98,-174 L110,-128 L120,-174Z M130,-172 L140,-134 L150,-172Z M172,-108 L142,-100 L170,-92Z M-70,-74 L-40,-68 L-68,-58Z M74,-74 L46,-68 L72,-58Z', '#1E2027', 0))
    rang_ = d.doi_(p('M10,-120 C22,-124 32,-122 34,-116 C36,-92 30,-70 20,-54 C12,-72 8,-96 10,-120Z', '#F4EEDC', 3.4) + n_('M18,-112 C20,-94 20,-82 19,-70', 2.2, '#C9BE9E'))
    s = trong_dau(s, rang_ + d.doi_(p('M86,-176 L56,-168 L86,-162Z M88,-150 L62,-146 L84,-138Z', '#1E2027', 0)))
    return sang_vien(d.T(s), '#15161B')


def thi_kl():
    """1926: thi khôi lỗi "sắc mặt trắng bệch không chút huyết sắc, hai mắt xanh biếc dị thường, mười ngón tay trần nhưng lại sắc nhọn vô cùng". Vừa là thi (có vết khâu), vừa là khôi lỗi (khớp đồng sỉn, chấm neon)."""
    DA, b = '#E6E7E2', BAC
    dau = dau_quy(DA, '#22C48E', toc=toc_xoa('#33363E'), mieng=False, khau='#7A7672', khau_o=(46, 50))
    s = d.nguoi(DA, '#5C625E', '#4A4E4C', '#2C2E30', dau, '#6E716A', '#3E403E', vuot='#2A2C30')
    k = d.doi_(n_('M11,-37 L43,-37 M11,-28 L42,-28', 2.8, b['sam']) + d.cham_neon(68, -153, 3.8) + d.cham_neon(27, -32.5, 3) + p('M68,-104 L94,-98 L92,-88 L66,-94Z', b['vien'], 2.8)) + d.cham_neon(0, -122, 4.4)
    return s.replace('<g transform="translate(0,-222)', k + '<g transform="translate(0,-222)', 1)


def hac_kl():
    """1929-1931: vật "toàn thân đen kịt có chút giống sơn quái" của Hung; khôi lỗi khắc kim ngân phù trận, mặt xanh nanh vàng, tứ chi dài (DB); "phía sau đầu khôi lỗi lại có thêm một khuôn mặt màu tím nhạt", hai mắt nhắm nghiền. Truyện tả mắt huyết quang; mắt giữ neon theo mẫu khôi lỗi."""
    b = dict(sam='#121317', dam='#24262C', vua='#35373D', sang='#474847', vien='#A88C4E')
    pv = ''.join(phu(x, y, k, m) for x, y, k, m in ((-30, -146, 1, '#D8B45A'), (30, -146, 1, '#C9D0DA'), (-32, -108, 1, '#C9D0DA'), (32, -108, 1, '#D8B45A'), (-24, -76, .9, '#D8B45A'), (26, -78, .9, '#C9D0DA')))
    XA, TIM = '#4E9A86', '#B9A2D6'
    # mặt tím sau đầu: nhìn thấy một phần, chếch bên phải, liền với gáy
    sau_ = G.dat(122, -34, .74, p(d.MAT_NGUOI, TIM, VD) + d.doi_(n_('M18,16 Q34,26 52,14', 5, '#4E3E6E')) + n_('M-14,56 Q0,60 16,56', 4.4, '#4E3E6E'), 12)
    m = d.mat_neon_nguoi() + d.rang(44, 50, 34, '#E8C24A') + n_('M-8,34 Q0,40 8,34', 4)
    mu = p('M-98,0 C-104,-76 -56,-114 0,-114 C56,-114 104,-76 98,0 L74,-24 L40,-38 L0,-20 L-40,-38 L-74,-24Z', b['vua'], VD) + d.doi_(p('M30,-100 L46,-150 L64,-82Z', b['vien'], 4))
    tay_dai = d.doi_(d.ong('M48,-150 C92,-150 116,-118 118,-66', 21, b['sang']) + n_('M106,-108 L126,-114 M108,-98 L128,-104', 2.8, b['vien']) + ''.join(p(f'M{x - 5},-42 L{x + c},-10 L{x + 5},-42Z', '#C9B06A', 2.4) for x, c in ((108, -5), (118, 0), (128, 6))) + e(118, -50, 16, 16, b['sang'], 3.6))
    chan = d.doi_(p('M8,-78 L12,-10 L44,-10 L48,-78Z', b['vua'], 3.6) + n_('M10,-46 L46,-46', 2.8, b['vien']) + d.cham_neon(28, -44, 3) + p('M8,-14 L46,-14 C58,-10 62,-2 58,3 L10,3Z', b['dam'], 3.6))
    than = p('M-44,-166 C-56,-134 -48,-98 -48,-68 C-28,-60 28,-60 48,-68 C48,-98 56,-134 44,-166Z', b['sang'], 3.6) + pv + d.cham_neon(0, -126, 4.6)
    return d.bong(100) + tay_dai + chan + than + d.dau_nguoi(XA, m + mu, sau=sau_, y=-228)


def phu(x, y, k, mau):
    return G.dat(x, y, k, n_('M-7,-9 L7,-9 M0,-13 L0,9 M-7,0 L7,0 M-7,9 L7,9', 2.8, mau))


def ma_phong():
    """1949: "Huyễn Khiếu ma phong nổi danh ở phiến sa mạc này", chỉ nhắc tên. Vẽ ong ma màu cát sẫm, sọc tím đen (tự chọn), hai con so le."""
    con = lambda: bo_bong(ong_chinh('#C99A52', '#3A2A44', '#F0E6F4', '#E8303A', LONG='#E8D0A0', GAN='#A894B8', kim='#2A1C34', kim_dai=14))
    return G.dat(-84, -150, .62, con()) + G.dat(58, -20, .86, con())


def mot_sung_vay():
    """1952: ma thú ùa tới từ bốn phía, "mỗi một con đều có lân phiến, đầu mọc một sừng"; màu đen (DB)."""
    T_ = ('#464954', '#2B2D35', '#757A88')
    s = G.bo(thu_goc(T_, '#E84A32'), 'M-28,-100', 'M-11,-232')
    i = s.index(d.DAU01)
    s = d.vay_than(ma('ms'), s[:i], '#737988') + s[i:]
    sung = p('M-15,-216 C-13,-252 -4,-286 8,-306 C14,-276 18,-244 15,-216 C10,-206 -10,-206 -15,-216Z', '#C9BFA6', 3.8) + n_('M-13,-234 L15,-242 M-10,-254 L14,-262 M-5,-274 L12,-281', 3, '#7E7254')
    vay_ = n_('M-52,-204 q8,8 16,0 M-30,-214 q7,7 13,0 M36,-204 q8,8 16,0 M17,-214 q7,7 13,0 M-78,-176 q7,8 14,2 M64,-174 q7,6 14,-2 M-84,-150 q8,8 15,2 M69,-148 q7,6 15,-2', 3, '#737988')
    return d.T(trong_dau(s, vay_ + sung))


def yeu_lang():
    """1953: thú triều vô tận, "tất cả đều là ma thú yêu lang một màu duy nhất". Màu tro nâu tự chọn; hai con cùng màu so le."""
    con = lambda: soi('#83786F', '#5A514A', '#B9AEA2', '#E8A02E')
    return G.dat(-76, -104, .68, bo_bong(con())) + G.dat(40, 0, .86, con())


def thu_vuong():
    """1954: Thú Vương của thú triều Hạo Lang, xác "ma thú đầu mọc quái sừng năm màu"; thân đen thui, hai sừng, đầy cục máu (DB). Sói đen lớn, hai sừng năm khúc màu; các cục máu nhỏ trên thân."""
    MAU = ('#D8484E', '#E8A23A', '#E8D85A', '#4AB07A', '#4A86D8')
    s = soi('#3E404A', '#26272E', '#6E717E', '#F0C23A')
    SG = 'M26,-212 C24,-250 38,-282 74,-304 C82,-276 78,-240 56,-204 C48,-196 32,-200 26,-212Z'
    khuc = ''.join(p(f'M0,{y} L110,{y - 14} L110,{y - 36} L0,{y - 22}Z', MAU[i], 3) for i, y in enumerate((-184, -206, -228, -250, -272)))
    sung = p(SG, MAU[0], 4) + G.cat(ma('tv'), SG, khuc, 4)
    mau_ = ''.join(e(x, y, r, r * .8, '#8E1E26', 2.8) + e(x - 2, y - 2, r * .3, r * .24, '#D86A6E', 0) for x, y, r in ((82, -144, 9), (112, -120, 11), (142, -146, 8), (96, -96, 7), (146, -96, 9), (-44, -66, 8), (52, -60, 7)))
    s = tren_minh(s, mau_)
    return sang_vien(G.dat(0, 0, 1.06, trong_dau_soi(s, d.doi_(sung))), '#15161B')


def trong_dau_soi(s, them):
    """Chèn lên trên cùng nhóm đầu của form sói."""
    j = s.rindex('</g></g>', 0, s.rindex('<path d="M138,-272'))
    return s[:j] + them + s[j:]


def ngan_canh():
    """1953-1954: Ngân Cảnh Thú, cao giai ma thú màu bạc trong thú triều, thân cứng hơn pháp bảo (DB). Thú bạc có tấm giáp da cứng ghép trên lưng."""
    T_ = ('#C6CED9', '#8791A0', '#EEF2F6')
    s = G.bo(thu_goc(T_, '#3A8AE0'), 'M-28,-100', 'M-11,-232')
    tam = p('M36,-180 L180,-190 L176,-132 L150,-120 L122,-132 L96,-118 L68,-130 L40,-118Z', '#A3AEBD', 3.4) + n_('M68,-184 L68,-130 M122,-186 L122,-132 M150,-186 L150,-122 M96,-184 L96,-120', 3, '#6A7482') + p('M52,-166 L64,-170 L62,-140Z M106,-168 L118,-172 L116,-142Z', '#F6F9FC', 0)
    s = tren_minh(s, tam)
    tran = p('M-30,-222 L30,-222 L22,-190 L0,-176 L-22,-190Z', '#A3AEBD', 3.4) + n_('M0,-220 L0,-180', 3, '#6A7482')
    return d.T(trong_dau(s, tran)) + ''.join(d.sao4(x, y, r, '#FFFFFF') for x, y, r in ((130, -158, 10), (-66, -196, 8)))


def luc_thu():
    """1953-1954: đám ma thú biến dị "toàn thân bích lục", cao lớn hơn đồng loại, lông "mơ hồ chớp động bích lục u quang", kịch độc, "tất cả lông sau lưng dựng đứng, hóa thành vô số lục mang". Sói lục sẫm, lông lưng dựng liền thân, xanh neon."""
    s = soi('#2E7A52', '#1C5038', '#6ACB8A', '#C8FF4A')
    gai = p('M40,-150 L30,-204 L56,-180 L60,-228 L80,-188 L92,-232 L104,-190 L124,-226 L130,-184 L152,-204 L156,-150Z', '#4FE08A', 3.6) + n_('M58,-212 L62,-176 M90,-216 L90,-180 M120,-212 L114,-178', 2.6, '#1C5038')
    s = G.truoc(s, '<path d="M-40,-128', gai)
    q = nhoe(ma('lt'), p('M-170,0 C-200,-110 -120,-280 10,-300 C140,-300 210,-190 194,-60 C186,-10 150,8 60,8 C-20,14 -130,14 -170,0Z', '#7AF0A0', 0), .42, 14)
    return q + G.dat(0, 0, 1.06, s)


def son_duong():
    """1965: "ma thú sơn dương hai sừng", tọa kỵ của ma vệ cầm đầu, "hai cái đầu ma thú lay động xuống, đồng thời phun ra hai đạo lam sắc hồ quang". Dê núi hai đầu, có yên."""
    T_ = ('#6E7484', '#474C5A', '#B4BAC6')
    dau = lambda: dau_de(T_[0], T_[2], '#5AB0F4')
    h = G.dat(-62, -6, .74, dau(), -8) + G.dat(62, 0, .8, dau(), 8)
    yen = G.p('M84,-176 C88,-150 88,-128 86,-108 L128,-108 C128,-130 130,-150 128,-178 C116,-166 98,-166 84,-176Z', '#8E2A2E', 3.6) + n_('M92,-164 C94,-146 94,-130 92,-114 M120,-166 C122,-146 122,-130 121,-114', 2.6, '#D8A23A')
    return G.dat(6, 0, 1, thu(T_, h, 'sd41', guoc='#22252D', bo_nguc=True, tren_than=yen, y_dau=-166))


def giap_thu():
    """1973: "một con ma thú cổ quái mặc giáp thú" nằm trong thạch động. Thú đầu gấu mặc giáp da thú, tự chọn màu."""
    T_ = ('#7A6A8E', '#51455F', '#B8A9C8')
    s = G.bo(G.to(G.doc('01'), {'#F0B72F': T_[0], '#B9822A': T_[1], '#FFE08A': T_[2]}), 'M-28,-100')
    s = tren_minh(s, giap('#7E6040', '#C8A05A', ''.join(e(x, y, 4, 4, '#E2C27A', 2.2) for x, y in ((64, -96), (84, -150), (146, -92), (130, -150), (-46, -116), (46, -116)))))
    dau = dau_gau(T_[0], T_[2], '#E8C23A') + p('M-40,-62 L40,-62 L30,-30 L0,-16 L-30,-30Z', '#7E6040', 3.6) + n_('M-36,-54 L-26,-34 L0,-22 L26,-34 L36,-54', 3, '#C8A05A')
    return d.T(s[:s.index(d.DAU01)] + G.dat(0, -168, 1, dau) + '</g>')


def kim_hi():
    """1976: Kim Hi Thử, ma thú chuột lớn hơn mười trượng, lông ánh vàng (DB), cực hiếm. Lông vàng, vài điểm lấp lánh."""
    F, DM, S = '#F0C24A', '#B8862A', '#FFF0C0'
    return chuot(F, DM, S, dau_chuot(F, S, '#7A3A1E'), 1.0) + ''.join(d.sao4(x, y, r, '#FFFBE0') for x, y, r in ((118, -140, 11), (78, -104, 8), (-62, -212, 8)))


def da_yem():
    """1976: Dạ Yểm Sư, "một con sư tử ma hai đầu uy phong lẫm lẫm", "cả người đen nhánh, cao năm sáu trượng"."""
    T_, BO, NE = ('#3C3E48', '#24252C', '#6C6F7C'), '#23242B', '#5A5D6A'
    s = su_tu(T_, BO, NE, '#C84AF0')
    i = s.index(d.DAU01)
    k = i + len(d.DAU01)
    h = s[k:s.rindex('</g></g>')]
    dau = lambda x, y, c, g: G.dat(x, y, c, G.dat(0, 167, 1, re.sub(r'(id="|url\(#)(ma-[0-9A-F]+)', rf'\g<1>\g<2>{abs(x)}{int(x > 0)}', h)), g)
    khi = nhoe(ma('dy'), p('M-180,-4 C-210,-120 -130,-290 0,-310 C140,-310 216,-190 196,-50 C186,-4 140,10 50,10 C-30,14 -140,12 -180,-4Z', '#3A3448', 0), .42, 15)
    return khi + G.dat(18, 0, 1, sang_vien(d.T(G.bo(s[:i], 'M-28,-100') + dau(-66, -176, .74, -8) + dau(64, -166, .8, 8) + '</g>'), '#121318'))


DS = [('ma vật thân người đầu ngựa', ma_dau_ngua), ('ma thú hình cọp răng kiếm', rang_kiem), ('thi khôi lỗi', thi_kl), ('khôi lỗi đen mặt xanh nanh vàng', hac_kl), ('Huyễn Khiếu ma phong', ma_phong), ('ma thú một sừng có lân phiến', mot_sung_vay),
      ('ma thú yêu lang', yeu_lang), ('Thú Vương', thu_vuong), ('Ngân Cảnh Thú', ngan_canh), ('lục thú', luc_thu), ('Ma thú sơn dương hai đầu', son_duong), ('ma thú mặc giáp thú', giap_thu), ('Kim Hi Thử', kim_hi), ('Dạ Yểm Sư', da_yem)]
