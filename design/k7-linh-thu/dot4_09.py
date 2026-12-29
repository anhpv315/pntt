"""Lô 4-09 linh thú đợt 4 (rùa). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-09.md."""
from bo4 import *


def cu_quy():
    """506: rùa gần ngàn trượng như "một quả núi lớn đang nổi trên mặt biển. Cái mai đen thui, đầu như giao long có màu xanh đang ngửa đầu lên trời ... Tứ chi trên thân thô nhỏ ... cái đuôi to lớn màu bạc không ngừng quét ngang". Đuôi bạc to, gốc dày mọc từ dưới vành mai, có vảy (user 2026-12-27: đuôi cũ như lưỡi liềm dán vào)."""
    c = K.cong([(40, -44, 33), (96, -40, 31), (146, -48, 25), (180, -84, 18), (184, -132, 11), (168, -168, 1)])
    D_ = t.dai(c, 1, -1)
    vay = n_(''.join(f'M{x - 11},{y} Q{x},{y + 12} {x + 11},{y} ' for i, y in enumerate(range(-164, -10, 13)) for x in range(78 + (11 if i % 2 else 0), 214, 22)), 2.6, '#A3AFBC')
    duoi = G.cat('cq9-duoi', D_, G.p(D_, '#D9E0E8', 0) + vay, 3.6)
    s = rua('#5C8A7E', '#3A3E48', '#2A2D36', '#4E5462', '#F2C23A', dau=dau_giao('#4FA08E', '#33776A', '#F2C23A', 'cq9', '#E6DFC8').replace('#A6ABBE', '#A89C78'), y_dau=-96, k_dau=.86)
    s = G.bo(s, 'M96,-40')
    s = s.replace('M-30,-180 L30,-180 L48,-146 L30,-112 L-30,-112 L-48,-146Z" fill="#3A3E48" stroke="#2A2E33"', 'M-30,-180 L30,-180 L48,-146 L30,-112 L-30,-112 L-48,-146Z" fill="#3A3E48" stroke="#6A7082"')
    return G.dat(-14, -4, 1, d.T(duoi) + bo_bong(s)) + nuoc(-40)


def huyen_quy():
    """531: Quy yêu cấp tám tự xưng "Huyền quy thân thể ... giống như là kim cương bất hoại". Rùa đen huyền, vành mai và viền ô ánh kim loại vàng tối, mắt vàng (tự chọn)."""
    net = n_('M-30,-180 L30,-180 L48,-146 L30,-112 L-30,-112 L-48,-146Z M48,-146 L88,-150 M30,-112 L44,-76 M-48,-146 L-88,-150 M-30,-112 L-44,-76', 4, '#B8954A') + n_('M-20,-168 L6,-168', 4, '#7A8092')
    return rua('#3E424C', '#3C414D', '#262931', '#8A7440', '#F2C23A', tren=net)


def linh_miet():
    """942: đại hán họ Nguyên thả "một con cự đại linh miết (con ba ba), cả người bị một cỗ cuồng phong mù mịt bao phủ, cưỡi linh thú bay lên trên trời". Ba ba: mai da trơn dẹt có đốm, mũi ống dài; gió cuộn quanh, bay."""
    dom = ''.join(e(x, y, r, r * .75, '#5E6A3C', 0) for x, y, r in ((-60, -140, 10), (-20, -170, 8), (34, -164, 11), (70, -130, 8), (-84, -104, 7), (10, -140, 7), (-34, -118, 8), (88, -98, 6)))
    van = n_('M-70,-164 C-40,-186 40,-186 70,-164', 4, '#A9B47E')
    mui = p('M-7,14 C-7,7 7,7 7,14 L6,22 Q0,27 -6,22Z', '#B3BE86', 2.4) + e(-2.4, 20, 1.5, 1.8, '#2A2E33', 0) + e(2.4, 20, 1.5, 1.8, '#2A2E33', 0)
    s = rua('#9AA66E', '#7E8A54', '#7E8A54', '#C6CDA0', '#E8A83A', tren=dom + van, tron=True, them_dau=mui)
    sau, truoc = gio_quanh([(0, -52, 200, 36, -30, 215, 26, -10), (0, -150, 172, 30, 150, 390, 18, 10), (4, -10, 150, 20, -20, 190, 15, 6)], '#EDF2EE', '#9DB0A8')
    return sau + G.dat(0, -46, .98, bo_bong(s)) + truoc


def huyen_nham_quy():
    """971, 981: "huyền nham quy" hóa thành xú phụ nhân, sống không biết bao nhiêu vạn năm. Rùa đá núi: mai là khối đá huyền nham nứt nẻ có rêu, da xám xù xì mụn (theo tên và dạng người xấu xí)."""
    da_ = p('M-88,-96 L-70,-150 L-34,-196 L-12,-206 L6,-226 L34,-204 L66,-168 L92,-130 L98,-86 C60,-66 -60,-66 -98,-80Z', '#565C68', 3.6)
    da_ += p('M-34,-196 L-12,-206 L6,-226 L34,-204 L10,-176 L-20,-172Z', '#7A818E', 3) + p('M-70,-150 L-34,-196 L-20,-172 L-40,-128Z', '#666D7A', 3) + p('M66,-168 L34,-204 L10,-176 L30,-130Z', '#4A505C', 3)
    da_ += d.nut([(-40, -128), (-22, -112), (-30, -92), (-8, -78)], 5) + d.nut([(30, -130), (44, -108), (36, -88), (54, -74)], 5)
    reu = p('M-92,-92 C-84,-112 -70,-108 -62,-98 C-52,-108 -40,-100 -38,-88 C-56,-78 -78,-80 -92,-92Z', '#6E8A4E', 2.8)
    mun = ''.join(e(x, y, r, r * .9, '#8A8F98', 2) for x, y, r in ((-32, -26, 4), (34, -22, 4.6), (-38, 12, 3.6), (22, 26, 3.6), (0, -34, 4)))
    return rua('#73787F', '#565C68', '#3E434D', '#5C626D', '#D8A83A', tren=da_ + reu, them_dau=mun)


def loi_quy():
    """1296: Lôi Quy, Man Hoang Cổ Thú khổng lồ "được sinh ra từ trong thiên lôi", quầng "lam sắc hào quang". Rùa xanh thẫm, hoa văn cổ ở mũi và chân (cổ thú), tia sét lam quanh mai theo dáng tia đã chốt ở Lôi Bằng."""
    import hoa_van_co as HV
    hv = HV.doi(G.dat(80, -13, .34, HV.moc_s()))
    net = n_('M-30,-180 L30,-180 L48,-146 L30,-112 L-30,-112 L-48,-146Z M48,-146 L88,-150 M30,-112 L44,-76 M-48,-146 L-88,-150 M-30,-112 L-44,-76', 3.4, '#6FC0F6')
    s = rua('#46618A', '#2F4A74', '#233A5E', '#6E93C0', '#8FE0FF', tren=net)
    tia = tia_set(((-112, -168, .95, 8), (110, -170, .95, -10), (-132, -84, .75, -6), (134, -80, .75, 8), (4, -206, .8, 62)))
    return nhoe('lq-q', e(0, -120, 160, 130, '#6FB8F6', 0), .4, 18) + tia + s + hv


def don_quy():
    """1402: Độn Quy Thú giữ cửa Huyết Diễm Cung, trồi lên từ hồ dung nham: "thân hình giáp xác, phảng phất như cự quy, nhưng ... lại có xúc tu, đầu lâu quỷ dị, trên trán lại có sừng màu đỏ tươi"; "ba cái đầu lâu hướng về hai gã huyết bào nhân kêu lên" (câu sau lại ghi một đầu phun mây đỏ, "ba cái đầu còn lại"; user chốt ba đầu 2026-12-27, hợp với "ba loại linh diễm khác nhau"); "cái đuôi thô to".
    Ba đầu đều có sừng đỏ, mỗi miệng một màu lửa; xúc tu mọc sau mai (user 2026-12-27)."""
    F, DM = '#8A4032', '#4A201C'
    voi_ = ''.join(d.voi(x, y, r, dai, c, 10, '#9A4632', '#E8A07A') for x, y, r, dai, c in ((-92, -46, -98, 104, 1), (92, -46, 98, 104, -1)))
    net = n_('M-30,-180 L30,-180 L48,-146 L30,-112 L-30,-112 L-48,-146Z M48,-146 L88,-150 M30,-112 L44,-76 M-48,-146 L-88,-150 M-30,-112 L-44,-76', 4, '#F28A2E')
    s = G.bo(rua(F, DM, DM, '#A85A3A', '#FFD23A', tren=net, sau=voi_), 'M-24,28 C-10,35')
    i = s.index(d.DAU_RUA)
    goc = s[i + len(d.DAU_RUA):s.rindex('</g></g>')]

    def dau(n, m1, m2):
        lua_ = nhoe(f'dql{n}', G.p('M-11,30 C-17,46 -14,58 -7,68 C-5,60 -2,60 0,76 C3,60 6,60 8,68 C15,58 17,46 11,30Z', m1, 0) + G.p('M-6,30 C-8,42 -5,50 0,58 C5,50 8,42 6,30Z', m2, 0), .95, 1.6)
        mieng = p('M-21,19 C-10,15 10,15 21,19 C21,32 10,37 0,37 C-10,37 -21,32 -21,19Z', '#3A0E10', 2.8) + p('M-15,18 L-11,28 L-6,18Z M6,18 L11,28 L15,18Z', '#FFFFFF', 1.8)
        return goc + mieng + lua_ + G.dat(0, -36, .8, sung_ran('#E8202A', '#9A1018'))
    co = lambda q: d.ong(f'M{q * 58},-70 C{q * 92},-78 {q * 116},-90 {q * 124},-108', 28, F) + n_(f'M{q * 88},-92 L{q * 97},-66 M{q * 107},-102 L{q * 120},-80', 2.8, DM)
    ben = lambda q, *m: G.dat(q * 132, -122, .92, dau(*m))
    than = s[:i] + co(-1) + co(1) + ben(-1, 1, '#4A8AF0', '#C6E2FF') + ben(1, 2, '#9A5CF0', '#E2D0FF') + G.dat(0, -78, 1.2, dau(3, '#F2662B', '#FFE07A')) + '</g>'
    duoi = G.dat(0, 0, 1, p('M70,-60 C110,-64 146,-56 168,-34 C178,-22 176,-8 160,-8 C130,-12 100,-18 70,-20Z', DM, 3.6))
    return G.dat(0, -10, .94, d.T(duoi) + bo_bong(than) + ''.join(d.voi(q * x, -8, q * r, dai, q * c, 11, '#9A4632', '#E8A07A') for q in (-1, 1) for x, r, dai, c in ((184, 4, 92, -1), (146, -6, 62, 1)))) + nuoc(-30, '#F08A2E', '#B83E18', .94, '#FFE28A')


def khoi_loi_ba_dau():
    """1514: khôi lỗi thú của Giác Xi tộc, "giống cự quy, nhưng lại có ba đầu, quy xác trải rộng thô to", hơn trăm trượng. Vàng đồng sỉn, mắt và chấm neon, ống bắn trên mai (DB: bắn vật từ mai)."""
    D = d.DONG
    ong_ = lambda h, w: G.p(f'M{-w - 1},6 L{-w},{-h} L{w},{-h} L{w + 1},6Z', D['vua'], 3) + G.e(0, -h, w + 1.5, 4.5, D['vien'], 3) + G.e(0, -h, w - 2.5, 2.4, '#1E1A12', 0)
    sau, tr = gai_mai(ong_, ((-52, 26), (50, 26), (0, 26)), ((-66, 30, .84), (66, 30, .84), (-26, 34, .8), (26, 34, .8)))
    s = rua(D['sang'], D['vua'], D['dam'], D['vien'], d.NEON, tren=tr + d.cham_neon(0, -146, 5) + d.cham_neon(-56, -110) + d.cham_neon(56, -110), sau=sau)
    s = s.replace('rx="2.6" ry="10" fill="#2A2E33"', f'rx="5" ry="6.4" fill="{d.NEON_SANG}"').replace('<ellipse cx="25.6" cy="-9" rx="3" ry="3.8" fill="#fff"', '<ellipse cx="29" cy="-4" rx="0" ry="0" fill="#fff"')
    i = s.index(d.DAU_RUA)
    dau = s[i + len(d.DAU_RUA):s.rindex('</g></g>')] + n_('M-34,-40 C-41,-20 -41,8 -32,34 M34,-40 C41,-20 41,8 32,34', 2.4, D['sam']) + G.p('M-8,-46 L8,-46 L5,-28 L0,-22 L-5,-28Z', D['vien'], 2.4)
    co = lambda q: d.ong(f'M{q * 60},-74 C{q * 96},-84 {q * 122},-96 {q * 132},-116', 26, D['vua']) + n_(f'M{q * 92},-98 L{q * 100},-72 M{q * 112},-108 L{q * 124},-86', 2.8, D['sam'])
    ben = lambda q: G.dat(q * 138, -134, .92, dau)
    return G.dat(0, 0, .94, s[:i] + co(-1) + co(1) + ben(-1) + ben(1) + G.dat(0, -78, 1.36, dau) + '</g>')


def rua_lam():
    """2066: Lam Bộc Thánh Tổ "đang đứng trên một con rùa màu lam"; DB: phun khí trắng như dây. Rùa lam, vành trắng xanh, khí trắng mờ phả từ miệng."""
    s = rua('#5C9CDC', '#3A78BC', '#2C5F9C', '#CFE4F6', '#F2C23A')
    day = lambda o, w: n_('M-10,-36 C-34,-20 -56,6 -92,0 C-122,-6 -132,-30 -118,-42 M0,-34 C-6,-14 8,0 0,14 C-6,24 -20,22 -20,12 M10,-36 C34,-20 56,6 92,0 C122,-6 132,-30 118,-42', w, o)
    return s + nhoe('rl', day('#FFFFFF', 15), .7, 4) + day('#A9C4DC', 9) + day('#FFFFFF', 5.4)


def huyen_thu():
    """2193: Huyền Thừ thú, "giống rùa mà không phải rùa, giống cóc mà không phải cóc. Sau lưng nó mọc lên giáp gai, cổ ngắn, toàn thân có màu đen vàng". Thân cóc khung 13 đen, đốm vàng, mai gai sau lưng."""
    F, DM, V = '#33343C', '#1F2026', '#E8B83A'
    s = G.to(G.doc('13'), {'#D23A28': F, '#A32619': DM, '#F6A53C': V, '#F0805A': '#C99A2E', '#54C779': '#F2D24A'})
    gai = ''.join(G.dat(0, -92, 1, p(f'M-13,-104 L0,{-148 - (i % 2) * 14} L13,-104Z', V, 3.2), g) for i, g in enumerate(range(-88, 90, 22)))
    mai = p('M-128,-52 C-134,-150 -76,-214 0,-214 C76,-214 134,-150 128,-52 C90,-36 -90,-36 -128,-52Z', DM, 3.8) + n_('M-108,-70 C-104,-140 -62,-190 0,-194 C62,-190 104,-140 108,-70', 5, V)
    i = s.index('<path d="M62,-84')
    return G.dat(0, 0, .86, d.T(s[:i] + gai + mai + s[i:]))


def rua_reu():
    """2208: một con lớn như một hòn đảo nhỏ, trên vỏ cứng mọc đầy rêu xanh, ước chừng trăm trượng, cả người có vẩy cứng đen nhánh, đánh nhau trong hồ. Rùa đen, mai phủ rêu rủ, cỏ mọc trên đỉnh (user 2026-12-29: cỏ sát nhau, không lộ chân nét), nước hồ che chân."""
    reu = p('M-106,-84 C-104,-140 -64,-196 0,-198 C64,-196 104,-140 106,-84 C98,-74 92,-92 84,-96 C80,-76 70,-74 64,-92 C56,-108 48,-104 44,-88 C38,-76 28,-80 24,-98 C16,-112 6,-108 0,-94 C-8,-80 -18,-86 -22,-102 C-32,-112 -40,-104 -46,-90 C-54,-78 -64,-84 -68,-98 C-78,-104 -86,-94 -92,-80 C-98,-72 -104,-74 -106,-84Z', '#6E9A4A', 3.4)
    reu += n_('M-60,-150 q6,-10 12,0 M-10,-170 q6,-10 12,0 M40,-154 q6,-10 12,0 M-30,-128 q6,-10 12,0 M14,-134 q6,-10 12,0 M66,-122 q6,-10 12,0 M-82,-118 q6,-10 12,0', 2.8, '#4A7030')
    d_ = 'M-54,-186 L-50,-206 L-40,-196 L-34,-220 L-24,-200 L-14,-228 L-6,-204 L4,-224 L12,-203 L24,-232 L30,-202 L40,-216 L44,-196 L54,-204 L54,-184'
    co_ = p(d_ + ' C30,-174 -30,-174 -54,-186Z', '#5E8A3E', 0) + n_(d_, 2.8)
    vay = ''.join(p(f'M{x - 5},{y} L{x},{y - 5} L{x + 5},{y} L{x},{y + 5}Z', '#5A5F6A', 0) for x, y in ((-26, -30), (26, -30), (0, -36), (-34, 14), (34, 14)))
    s = rua('#3A3D46', '#2C2F37', '#2C2F37', '#565B66', '#D8E04A', tren=reu + co_, them_dau=vay)
    return G.dat(0, -4, 1, bo_bong(s)) + nuoc(-40)


def han_vu_quy():
    """2298: Hàn Vũ Huyền Quy, hư ảnh "một con rùa trắng như tuyết lớn hơn ngàn trượng. Ở trên mai rùa mọc ra vô số các loại gai băng trong suốt", miệng "bắn ra từng đoàn khí lạnh trắng xóa". Bán trong, hàn khí trắng."""
    bang = lambda h, w: f'<path d="M{-w},6 L{-w * .7:.1f},{-h * .6:.0f} L0,{-h} L{w * .6:.1f},{-h * .66:.0f} L{w},6Z" fill="#DFF3FC" stroke="#6FA8C8" stroke-width="3" stroke-linejoin="round"/>' + G.p(f'M0,{-h + 6} L{w * .5:.1f},{-h * .62:.0f} L{w * .5:.1f},2 L0,4Z', '#A9DAF0', 0)
    sau, tr = gai_mai(bang)
    s = rua('#F6FAFD', '#D8E8F2', '#C6DCEA', '#F1F7FB', '#4FA8DC', tren=tr, sau=sau)
    s = bo_bong(s).replace('#2A2E33', '#4A6A82')
    return nhoe('hvq', e(0, -130, 170, 130, '#FFFFFF', 0), .7, 16) + f'<g opacity=".92">{s}</g>' + khoi_mieng('hvq-k', 0, -40, '#FFFFFF', .95, .95)


def rua_bich():
    """2318: hải thú Trấn Hải Cung, "một con rùa lớn màu xanh biếc" vây công Giao Long bạc; mai vỡ, máu xanh (vẽ lúc lành). Rùa biển: hai vây bơi lớn THAY hai chân trước (user 2026-12-27: bản cũ vừa vây vừa chân, thừa chi), mai giữ ô của khung."""
    F, DM = '#4FC0A8', '#2F8E80'
    vay = d.doi_(p('M58,-58 C104,-74 164,-66 200,-22 C206,-10 196,-4 184,-12 C152,-32 108,-34 64,-22Z', F, 3.6) + n_('M104,-58 C112,-52 116,-46 117,-38 M134,-54 C142,-48 146,-42 147,-34 M164,-42 C170,-38 173,-33 174,-26', 3, DM))
    s = G.bo(rua(F, '#3FA896', DM, '#BFEBDD', '#F2C23A'), 'M44,-50', 'M72,1')
    i = s.index('<path d="M-112,-50')
    return G.dat(0, -12, .98, bo_bong(s[:i] + vay + s[i:])) + nuoc(-44)


def rua_ngoc_quan():
    """2319-2320: "một con rùa lớn đang ở vị trí tiên phong", nam tử râu dài đội ngọc quan đứng trên lưng, dẫn hải thú (không tả màu, không tả đồ trên lưng). Rùa nâu, rẽ sóng; bỏ bệ đứng tự thêm vì trông như cái mũ (user 2026-12-27)."""
    o_ = n_('M-20,-170 L20,-170 L33,-146 L20,-122 L-20,-122 L-33,-146Z', 2.8, '#A98E68')
    s = rua('#9A8464', '#7E6A4E', '#665440', '#D2C09A', '#E8A83A', tren=o_)
    return G.dat(0, -4, 1, bo_bong(s)) + nuoc(-40)


def tho_quy():
    """2340: "một con rùa lớn tầm sáu bảy chục trượng, toàn thân trải một lớp màu vàng nhạt. Phía trên tấm mai mọc ra một cái đầu ..., trên đỉnh còn có thêm cái sừng tầm một thước màu vàng"; Thổ Quy. Đầu ngẩng cao trước mai, sừng vàng trên đỉnh; bỏ mảng đất tự thêm vì trông như cái mũ (user 2026-12-27)."""
    s = rua('#EBD48A', '#D8BC68', '#C9A94E', '#F6E8B4', '#B8501E')
    sung = G.dat(0, -40, .62, sung_ran('#F2B82E', '#B07E12'))
    j = s.rindex('</g></g>')
    return s[:j] + sung + s[j:]


DS = [('cự quy (506)', cu_quy), ('Huyền quy', huyen_quy), ('linh miết', linh_miet), ('huyền nham quy', huyen_nham_quy), ('Lôi Quy', loi_quy),
      ('Độn Quy Thú', don_quy), ('khôi lỗi cự quy ba đầu', khoi_loi_ba_dau), ('rùa lam', rua_lam), ('Huyền Thừ thú', huyen_thu), ('rùa khổng lồ (rêu)', rua_reu),
      ('Hàn Vũ Huyền Quy', han_vu_quy), ('rùa lớn xanh biếc', rua_bich), ('rùa của nam tử râu dài', rua_ngoc_quan), ('Thổ Quy', tho_quy)]
