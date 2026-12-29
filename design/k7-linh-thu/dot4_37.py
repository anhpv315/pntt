"""Lô 4-37: quỷ vật Minh Hà, thú Ô La Tộc, khôi lỗi của Nguyên và Giáp Thiên Mộc (1420-1509)."""
from dot4 import thuon_d
from thu7 import *


def phu_van(x, y, k=1, mau='#E2CF9A'):
    """Phù văn khắc: nét gấp khúc nhỏ."""
    return G.dat(x, y, k, n_('M-6,-9 L6,-9 L0,-2 L7,6 M-7,1 L-1,9 M0,-14 L0,-9', 2.8, mau))


def te_nguu():
    """1420: tọa kỵ của ba khôi lỗi võ tướng, "đều là quái thú tê ngưu cả người đỏ như máu", phun "một đoàn thanh sắc quang cầu chói mắt". Vẽ con thú, không vẽ quang cầu."""
    return te('#B4262C', '#74161C', '#E08A7A', '#F2C23A', '#EADFC6', '#B09A78')


def khung_xuong():
    """1424: "một khung xương lớn, ước chừng cao vài trượng" đứng trước thạch động, quanh có "một tầng khói nhẹ", hơi thở rất yếu. Xương xám vàng nứt, mắt lục mờ (tự chọn)."""
    s = bo_xuong('#D2C8AC', '#8AD88A', vuot='#B8AC8C', toi='#26241E', lo='#E2FFD8', them_dau=n_('M20,-92 L30,-66 L20,-52 L32,-36 M-58,-60 L-42,-48', 4, '#7A7054'))
    khoi = lambda o, dd: nhoe(ma('kx'), p(dd, '#B9BEC4', 0), o, 12)
    return khoi(.6, 'M-150,0 C-190,-90 -130,-250 -30,-320 C90,-330 170,-180 150,0 C80,14 -80,14 -150,0Z') + G.dat(0, 0, 1.18, s) + khoi(.55, 'M-170,8 C-180,-30 -110,-46 -60,-26 C-10,-48 60,-44 100,-24 C150,-40 186,-14 170,8 C90,18 -90,18 -170,8Z')


def bay_kl():
    """1435: bảy khôi lỗi "tất cả đều được luyện chế thành từ kim chúc, mặt ngoài thân thể trải rộng phù văn": phi linh nhân, nửa người nửa yêu, hai linh trùng, "một con giun thật lớn", con giống kiến càng. Gộp bốn dáng: người có cánh, nửa yêu, giun, kiến. User 2026-12-29: giun có đủ đầu (mắt, miệng)."""
    b = BAC
    v = b['vien']
    pv = phu_van(-26, -120, .8, v) + phu_van(26, -84, .7, v) + phu_van(-24, -78, .7, v)
    cv = canh_vu([b['sang'], b['vua'], b['dam']], b['vien'])
    canh = canh_o(cv, -30, -146, .86, True, 6) + canh_o(cv, 30, -146, .86, goc=6)
    linh = kl_nguoi(b, giap=False, them=pv, sau=canh)
    tai = d.doi_(p('M36,-84 C44,-128 66,-150 88,-158 C100,-128 98,-88 84,-54Z', b['vua'], VD))
    ban = kl_nguoi(b, mu=tai, giap=False, them=pv, vuot=b['sam'])
    kien = G.to(G.doc('19'), {'#C65D33': b['sang'], '#7D321B': b['dam'], '#F3CB97': b['vien'], '#F0A92B': d.NEON})
    kien = d.T(kien) + d.cham_neon(0, -96, 4)
    gd = [(-30, -100, -84, -100, -86, -52), (-88, -8, -20, -2, 14, -14), (54, -28, 84, -26, 118, -10)]
    giun_d = thuon_d((24, -78), gd, 34, .3)
    giun = d.bong(100) + p(giun_d, b['sang'], 3.6) + G.cat(ma('gi'), giun_d, ''.join(n_(f'M{x},{y - 26} Q{x + 8},{y} {x},{y + 26}', 3, b['sam']) for x, y in ((-14, -84), (-34, -90), (-20, -8), (0, -8), (22, -14), (42, -22), (62, -24), (82, -22))) + n_('M-108,-72 L-60,-64 M-110,-52 L-60,-50 M-108,-34 L-62,-38', 3, b['sam']), 3.6)
    giun += e(30, -86, 36, 34, b['sang'], 3.6) + d.doi_(e(0, 0, 0, 0, b['sang'], 0)) + e(18, -94, 9, 10, d.NEON, 3) + e(46, -94, 9, 10, d.NEON, 3) + n_('M8,-108 L26,-104 M56,-108 L38,-104', 4.4) + p('M14,-72 Q32,-80 50,-72 Q46,-58 32,-58 Q18,-58 14,-72Z', b['sam'], 3) + p('M18,-72 L22,-63 L27,-73Z M37,-73 L42,-63 L46,-72Z', '#FFFFFF', 1.6) + d.cham_neon(-6, -84, 3.4) + d.cham_neon(-83, -58, 3.4)
    return G.dat(-82, -132, .66, linh) + G.dat(92, -142, .66, ban) + G.dat(-96, 0, .82, giun) + G.dat(98, 0, .56, kien)


def mat_ngua():
    """1437: "quỷ vật mình người mặt ngựa", "bên ngoài thân thể" tỏa ánh sáng "như lưu ly", "trong tay cầm một đôi trường đao"."""
    DA = '#7A7F92'
    dau = dau_ngua(DA, '#A9AEBE', '#23252E', '#F2C23A')
    dao = d.dao_dai('#A9B4C4', '#3A2E2A')
    s = d.nguoi(DA, DA, '#33363F', '#1E2026', G.dat(0, -226, .92, dau), '#4E5568', '#2A2D36', cam=dao, sau=G.lat(dao), nam=16)
    q = ''.join(nhoe(ma('mn'), p(f'M{x},-20 C{x - 40},-120 {x - 20},-250 {x + 20},-310 C{x + 70},-240 {x + 74},-120 {x + 44},-20Z', m, 0), .3, 14) for x, m in ((-120, '#7AD8F0'), (-66, '#A8F0B0'), (-12, '#F8E08A'), (38, '#F2A0C8')))
    return q + s


def o_giap_thu():
    """1480: "một đàn cự ngưu cao ước chừng bảy tám trượng", "cả người mặc hắc lân giáp", trên lưng "có một cái bành to như cái nhà". Vẽ một con, một bành. User 2026-12-29: bành đặt sát trên lưng, không que chống."""
    T_ = ('#4A4E5A', '#2C2F38', '#7E8492')
    banh = p('M-46,8 L46,8 L42,-54 L-42,-54Z', '#6E4A2E', 3.6) + p('M-24,8 L-24,-38 Q0,-52 24,-38 L24,8Z', '#241C1A', 3.2) + p('M-60,-52 L60,-52 L36,-86 Q0,-98 -36,-86Z', '#3A3230', 3.6) + n_('M-42,-54 L-18,-90 M42,-54 L18,-90 M0,-54 L0,-92', 2.8, '#6E5A48') + p('M-58,6 C-20,0 20,0 58,6 L54,26 C20,18 -20,18 -54,26Z', '#8E2A2E', 3.4)
    s = G.to(G.doc('01'), {'#F0B72F': T_[0], '#B9822A': T_[1], '#FFE08A': T_[2]})
    s = G.bo(s, 'M-28,-100')
    i = s.index(d.DAU01)
    than = d.vay_than(ma('og'), s[:i], '#7A8192')
    x = d.T(than + guoc_('#1E2026') + G.dat(88, -168, .9, banh) + G.dat(-24, -144, .76, dau_trau(T_[0], '#8A8F9C', '#E0483A', '#D9CFB6')) + '</g>')
    return G.dat(-4, 0, 1.12, x)


def dau_trau_thu():
    """1490: thú dài ba bốn trượng, "thân thể có màu xanh dị thường, đầu giống như trâu", hồ quang trên thân sáng chói, dùng lôi độn."""
    T_ = ('#3E86A8', '#255A78', '#A8D4E2')

    s = thu(T_, dau_trau(T_[0], '#9CC6D4', '#F2D23A', '#E6E2D2'), 'dtt', bo_nguc=True, guoc='#1E3442')
    q = nhoe(ma('dt'), p('M-170,-10 C-200,-110 -140,-260 -20,-290 C100,-300 200,-220 196,-100 C196,-40 160,0 100,6 C0,12 -120,14 -170,-10Z', '#9FE2FF', 0), .6, 12)
    return q + s


def than_tuong():
    """1495: thần tượng cao mấy trượng "toàn thân đen thui ngồi dưới đất, bụng béo phệ, bốn mắt bốn tay, hai chân thon thả", dựa vách; trong bụng có truyền tống trận. Là khôi lỗi: đồng sỉn ngả đen, mắt neon."""
    b = dict(sam='#17181C', dam='#2E2F34', vua='#44454A', sang='#5C5B5A', vien='#9A8450')
    tay = lambda q, x, y, r=0: d.ong(q, 21, b['sang']) + e(x, y, 14, 14, b['sang'], 3.6)
    sau_ = d.doi_(tay('M44,-168 C84,-186 106,-208 116,-240', 118, -250) + d.cham_neon(82, -188, 3.4) + p('M96,-222 L128,-216 L126,-206 L94,-212Z', b['vien'], 2.8))
    chan = ''.join(d.ong(q, 20, b['vua']) for q in ('M56,-44 C120,-52 142,-26 96,-14 C60,-6 20,-10 -28,-10', 'M-56,-44 C-120,-52 -142,-26 -96,-14 C-60,-6 -20,-10 28,-10')) + d.doi_(p('M-42,-18 C-52,-20 -64,-10 -58,-2 C-46,4 -30,0 -24,-6Z', b['vua'], 3.4))
    bung = p('M-52,-176 C-96,-150 -104,-84 -78,-44 C-50,-22 50,-22 78,-44 C104,-84 96,-150 52,-176Z', b['sang'], 3.8) + e(0, -86, 46, 40, b['vua'], 3.4) + n_('M-46,-86 Q0,-78 46,-86', 2.8, b['sam']) + d.cham_neon(0, -86, 5.4) + n_('M-60,-150 Q0,-128 60,-150', 5, b['vien'])
    truoc = d.doi_(tay('M66,-150 C108,-138 116,-100 92,-72', 86, -66) + d.cham_neon(103, -122, 3.4))
    mat_ = lambda x, y, r: d.doi_(e(x, y, r * 1.2, r, d.NEON, 4) + e(x, y, r * .5, r * .52, d.NEON_SANG, 0))
    m = mat_(38, 16, 14) + mat_(44, -20, 11) + p('M-9,20 L9,20 L13,42 L-13,42Z', b['vua'], 3.6) + n_('M-30,62 Q0,76 30,62', 5, b['sam'])
    mu = p('M-92,-26 C-86,-84 -46,-108 0,-108 C46,-108 86,-84 92,-26 C60,-48 -60,-48 -92,-26Z', b['dam'], VD) + p('M-15,-102 C-20,-128 -10,-146 0,-154 C10,-146 20,-128 15,-102Z', b['vien'], 4)
    return d.bong(130) + sau_ + bung + chan + truoc + d.dau_nguoi(b['sang'], m + mu, tai=True, y=-228)


def kim_giap():
    """1498: "một khối kim giáp khôi lỗi tay cầm trường nhận từ phía dưới mặt đất như quỷ mị chậm rãi chui lên". Giáp Nguyên của Hàn Lập: đồng sỉn ngả vàng, trường nhận."""
    b = dict(sam='#4A3818', dam='#7E6426', vua='#A98A3A', sang='#B9A05A', vien='#D8BC6A')
    nhan = d.gay(84, -30, 84, -86, 9, b['dam']) + p('M64,-88 L104,-88 L100,-79 L68,-79Z', b['vien'], 3) + p('M74,-90 L74,-262 L88,-300 L95,-262 L95,-90Z', '#C9CED2', 3.4) + n_('M84,-98 L84,-262', 3, '#8E979E')
    mu = p('M-100,6 C-108,-78 -58,-116 0,-116 C58,-116 108,-78 100,6 L80,-10 Q0,-46 -80,-10Z', b['vua'], VD) + p('M-12,-112 C-18,-138 -8,-160 0,-170 C8,-160 18,-138 12,-112Z', b['vien'], 4) + n_('M-70,-60 Q0,-92 70,-60', 4, b['sam'])
    return kl_nguoi(b, mu=mu, cam=nhan, nam=0)


def bich_ho_tam_mi():
    """1501: linh thú của Tâm Mị tộc "giống như bích hổ", cỡ vài trượng, toàn thân phát ra "từng tầng hoàng sắc hà quang" lẫn vào màu đất, đuôi dài. Thân vàng đất, đốm sần."""
    s = G.to(G.doc('14'), {'#3F5732': '#8A6A2C', '#66864A': '#D0A650', '#DCE3B0': '#F4E6B8', '#F0B83A': '#E0482A'})
    q = nhoe(ma('bh'), p('M-190,0 C-216,-80 -130,-160 -20,-164 C90,-170 210,-110 206,-20 C160,14 -120,18 -190,0Z', '#F6DC7A', 0), .7, 12)
    return q + G.dat(8, 0, 1.12, d.T(s))


def quai_su():
    """1508-1509: khôi lỗi "sư tử quái dị với bảy đầu lớn nhỏ khác nhau, vô cùng dữ tợn", bảy miệng phun hỏa cầu. Đồng sỉn, mắt và khớp neon; đầu gắn thẳng vào vai."""
    b = d.DONG
    s = G.to(G.doc('01'), {'#F0B72F': b['sang'], '#B9822A': b['dam'], '#FFE08A': b['vien'], '#D3DBE6': d.NEON})
    than = kl_than(b, s)
    i = than.index(d.DAU01)
    def dau():
        h = d.mat_neon(su_tu((b['sang'], b['dam'], b['vien']), b['vua'], b['sam'], d.NEON))
        k = h.index(d.DAU01) + len(d.DAU01)
        return G.dat(0, 167, 1, G.bo(h[k:h.rindex('</g></g>')], 'M-11,-232'))
    cac = [(-118, -262, .36, -10), (118, -262, .36, 10), (-46, -278, .46, -5), (46, -278, .46, 5), (-104, -180, .5, -10), (104, -180, .5, 10), (0, -160, .78, 0)]
    return G.dat(20, 0, 1, d.T(than[:i] + ''.join(G.dat(x, y, k, dau(), g) for x, y, k, g in cac) + '</g>'))


DS = [('tê ngưu', te_nguu), ('khung xương quỷ vật cao vài trượng', khung_xuong), ('bảy khôi lỗi kim chúc', bay_kl), ('quỷ vật mình người mặt ngựa', mat_ngua), ('Ô Giáp thú', o_giap_thu), ('quái thú đầu trâu', dau_trau_thu),
      ('khôi lỗi thần tượng', than_tuong), ('Khôi lỗi kim giáp (Giáp Nguyên)', kim_giap), ('Bích hổ', bich_ho_tam_mi), ('khôi lỗi quái sư', quai_su)]
