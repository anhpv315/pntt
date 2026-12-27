"""Lô 4-12 linh thú đợt 4. Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-12.md."""
from bo4 import *


def nua_ret_nua_hat():
    """1072: tiểu trùng "nửa thân trên giống rết, nửa thân dưới lại giống bò cạp, toàn thân mang màu vàng nhạt", phun hoàng vụ. Đầu và thân rết khung 23 (bỏ cánh), chót thân nối đuôi bọ cạp cong lên có ngòi."""
    s = G.to(G.doc('23'), {'#FBFDFF': '#EFE0A0', '#E4F5FC': '#FFFBE6', '#9AD3EA': '#EFE0A0', '#2F7FC4': '#D8432E', '#4C94B8': '#B8923A', '#5FAFD0': '#C9A94E'})
    s = G.bo(s, 'M0,0 C30.5', 'M0,0 C36.5', 'M0,0 C37.5', 'M8,-1 C')
    dot = ((122, -76, 15), (140, -100, 14.5), (147, -128, 13.5), (142, -156, 12.5), (126, -178, 11.5), (102, -188, 10.5))
    ngoi = p('M100,-196 C80,-198 66,-184 62,-162 C74,-172 88,-176 102,-178Z', '#B8781E', 3.4)
    return d.T(ngoi + ''.join(e(x, y, r, r, '#EFE0A0') for x, y, r in reversed(dot)) + s) + khoi_mieng('nrh', 0, -140, '#E8C84A', .9, .55)


def phi_hat():
    """1230-1231: "một nhóm bò cạp bay, sau lưng mọc lên hai cánh, đám mây này tỏa ra hào quang ngũ sắc sặc sỡ", hàng vạn con phun độc. Ba con đại diện bay so le trong vân vụ năm màu."""
    mot = lambda: bo_bong(bo_cap('#C9824A', '#8A5228', '#FBE6C0', '#E0322A', canh=d.hai_canh(20, -104, 1.12, -30, '#F6FAFF', '#CDE4F2', .85)))
    may_ = nhoe('ph5', e(-110, -250, 70, 44, '#F2767A', 0) + e(-10, -290, 90, 46, '#F6C85A', 0) + e(110, -240, 70, 50, '#6FC88A', 0) + e(-80, -90, 90, 50, '#6FB0F0', 0) + e(84, -80, 90, 50, '#B48AF0', 0), .6, 16)
    return may_ + G.dat(-104, -196, .52, mot(), -10) + G.dat(104, -206, .48, mot(), 10) + G.dat(0, -50, .74, mot())


def hat_vuong():
    """1230: Hạt Vương do hàng vạn phi hạt ngưng tụ, "hình thể lớn chừng mười trượng. Con Hạt Vương này trên lưng không có cánh, nhưng lại được một đám khói nâng lên, phía đuôi vung cao ..., ẩn hiện lục mang cực kỳ yêu dị"."""
    dom = ''.join(e(x, y, 2.6, 2, '#F2D08A', 0) for x, y in ((-44, -104), (-30, -114), (-12, -120), (8, -122), (26, -116), (42, -106), (-50, -90), (50, -90), (-20, -108), (16, -110)))
    s = bo_bong(bo_cap('#8A5236', '#5A3020', '#F2DDB8', '#4AE070', noc='#4AE070', lung=dom))
    khoi_ = ''.join(e(x, y, r, r * .5, m, 0) for x, y, r, m in ((-110, -10, 62, '#F2A0A0'), (-40, 2, 64, '#F2D28A'), (36, 4, 64, '#A0DCB4'), (110, -8, 62, '#A8C4F2')))
    return nhoe('hv-l', e(-62, -236, 34, 36, '#4AF07A', 0), .8, 9) + G.dat(0, -34, 1.12, s) + nhoe('hv-k', khoi_, .85, 9)


def hai_thu_cua():
    """1233: hai quái thú đỏ hồng dáng thằn lằn buộc trước cửa Khung Vũ Cát. Hai con khung 14 đỏ hồng so le, vòng cổ và xích sắt về một cọc."""
    mot = lambda: G.to(G.doc('14'), {'#3F5732': '#B8404E', '#66864A': '#EC7F84', '#DCE3B0': '#FCE3DC', '#F0B83A': '#F2D23A'})
    vong = p('M-70,-84 L-58,-88 L-50,-34 L-62,-30Z', '#6E7480', 3)
    coc_ = p('M-10,0 L-8,-150 L8,-150 L10,0Z', '#7A5636', 3.6) + e(0, -152, 13, 7, '#9A7048') + e(0, -112, 11, 5, '#6E7480', 3)
    xich = lambda d_: n_(d_, 6.5, '#2A2E33') + n_(d_, 2.8, '#A9B0BC') + G.n_(d_, 6.5, '#2A2E33').replace('/>', ' stroke-dasharray="2 9"/>')
    return G.dat(0, -74, 1, coc_) + G.dat(-30, -92, .92, d.T(mot() + vong)) + xich('M-78,-150 C-50,-140 -24,-160 0,-182') + G.dat(38, 0, .98, d.T(mot() + vong)) + xich('M-18,-58 C-8,-90 -4,-130 0,-182')


def hoa_ngac():
    """1302: Hỏa Ngạc cấp chân linh, đại chiến Thiên Phượng ở núi lửa. Cá sấu đỏ lửa, gai lưng cam sáng, ngọn lửa lớn mờ phía sau."""
    s = G.to(G.doc('14'), {'#3F5732': '#F28A2E', '#66864A': '#B8301E', '#DCE3B0': '#FFD88A', '#F0B83A': '#FFE84A'})
    return aura_ngon('hng', 0, -4, 1.45, .74) + G.dat(6, 0, 1.22, d.T(s))


def am_chu_phong():
    """1376: Âm Chu phong to bằng ngón tay, "nửa thân trước giống như con nhện, nửa thân sau có độc châm. Thân thể chúng màu lục nhưng trên phần cánh lại có một hoa văn màu vàng". Thân ong khung 20 xanh lục, bụng sau có ngòi, đầu nhiều mắt nhện, tám chân nhện; bay."""
    s = G.to(G.doc('20'), {'#EDB52F': '#5FBE5A', '#3D3430': '#1F5A2E', '#EAF4F8': '#E4F2DA', '#C9503A': '#E0322A', '#A9C4D0': '#E8B82E'})
    chan = d.doi_(''.join(n_(q, 12, '#2A2E33') + n_(q, 5.2, '#3E9A46') for q in ('M34,-128 L92,-150 L122,-92', 'M38,-112 L88,-118 L112,-54', 'M36,-92 L76,-88 L92,-24', 'M28,-72 L56,-60 L66,-6')))
    i = s.index('<path d="M-8,-26 L0,-2')
    s = G.bo(s[:i] + chan + s[i:], 'M36,-112 Q56')
    mat_ = d.doi_(e(43, -216, 5, 5.6, '#E0322A', 2.6) + e(12, -222, 4.6, 5.2, '#E0322A', 2.6))
    van = d.doi_(p('M64,-172 C78,-186 96,-184 104,-172 C94,-166 78,-164 64,-172Z', '#F2C23A', 2.4))
    return bay(d.T(s + mat_ + van), 34, 1.08)


def bang_tri_chu():
    """1386: băng tri chu, mắt đỏ tươi, "toàn thân chúng nó phát ra ánh sáng đen", phun tơ; loài lớn "hắc mang lưu chuyển ... trên lưng hiện ra một đôi cánh". Nhện đen viền băng xanh, cánh trùng mờ, quầng đen."""
    bung = n_('M-52,-196 C-30,-214 30,-214 52,-196 M-60,-170 C-34,-186 34,-186 60,-170', 3.4, '#8CC8E8') + ''.join(d.sao4(x, y, r, '#CFEFFC') for x, y, r in ((0, -206, 9), (-34, -182, 6), (34, -182, 6)))
    canh = d.hai_canh(24, -176, 1.3, -26, '#CFE4F0', '#8FB4CC', .8)
    s = sang_vien(nhen('#26282F', '#4A4F5C', '#F0282E', '#DDEBF2', bung=bung), '#7FA4BC')
    i = s.index('<ellipse cx="0" cy="-160"')
    return nhoe('btc', e(0, -130, 150, 130, '#1A1A24', 0), .32, 18) + s[:i] + canh + s[i:]


def tich_dich_go():
    """1386: mười mấy "mộc khôi lỗi ... phảng phất như thằn lằn thật lớn, chỉ há miệng phun ra từng đạo lục sắc quang trụ". Thằn lằn gỗ: vân gỗ, nẹp đồng, mắt và khớp neon, ánh lục mờ trong miệng."""
    s = G.to(G.doc('14'), {'#3F5732': '#6A4A2C', '#66864A': '#A87A4A', '#DCE3B0': '#CDA56E', '#F0B83A': d.NEON})
    s = G.bo(s, 'M-3.0,-6 C4.8')
    van = n_('M-34,-78 C-14,-84 10,-82 26,-86 M-30,-64 C0,-70 40,-68 66,-72 M56,-84 C72,-82 84,-78 96,-72 M96,-58 C110,-56 122,-54 134,-52', 2.6, '#7A5230') + n_('M2,-95 C-4,-78 -4,-58 2,-42 M86,-80 C80,-68 80,-56 86,-44', 5, '#2A2E33') + n_('M2,-95 C-4,-78 -4,-58 2,-42 M86,-80 C80,-68 80,-56 86,-44', 2.4, d.DONG['vien'])
    s = G.truoc(s, '<path d="M-48,-78', van)
    return G.dat(6, 0, 1.18, d.T(nhoe('tdg', e(-128, -34, 40, 20, '#5AF08A', 0), .9, 6) + s + d.cham_neon(-38, -50, 5) + d.cham_neon(52, -50, 5)))


def hac_doc_hat():
    """1390: hắc sắc độc hạt ở Bắc Uyên, "mặc dù không có cánh, nhưng lại có thể búng người lên không", miệng phun chất dịch, đuôi độc. Bọ cạp đen, thân nghiêng giữa cú nhảy, dịch độc xanh nhỏ xuống."""
    s = sang_vien(bo_bong(bo_cap('#2A2C34', '#1A1B21', '#C9CCB8', '#C8E03A', noc='#8AB82E')))
    giot = ''.join(p(f'M{x},{y} C{x + 8},{y + 12} {x + 7},{y + 21} {x},{y + 22} C{x - 7},{y + 21} {x - 8},{y + 12} {x},{y}Z', '#A6D83A', 2.4) for x, y in ((-6, -4), (8, 18), (-10, 34)))
    return BONG_DAT(70) + G.dat(0, -84, 1.05, s + giot, -10)


def ma_chu_han_dam():
    """1773: Hàn Đàm Ma Chu (cũng viết Mặc Chu), yêu đan hắc lục, cực độc. Nhện đen ánh lục, vằn lục trên bụng, hơi lạnh trắng mờ dưới chân (sống ở hàn đàm, tự chọn)."""
    bung = d.doi_(p('M8,-218 C34,-210 52,-188 54,-166 C38,-176 20,-182 8,-184Z', '#2F8A5A', 2.8)) + p('M0,-176 L10,-162 L0,-148 L-10,-162Z', '#5AD88A', 2.4)
    s = sang_vien(nhen('#22332E', '#3E5A50', '#6AF09A', '#D8E8D0', bung=bung), '#5E8A78')
    han = ''.join(e(x, y, r, r * .42, '#FFFFFF', 0) for x, y, r in ((-120, -4, 56), (-40, 4, 58), (44, 4, 58), (122, -4, 54)))
    return s + nhoe('hdm', han, .75, 9)


def hat_lam():
    """1871: "một con bọ cạp toàn thân màu xanh lam trong suốt, bất quá chỉ lớn hơn một thước nhỏ, nhưng trên lưng mọc mờ mờ một đôi cánh chim tinh xảo". Bán trong như thủy tinh, cánh lông vũ xanh nhạt."""
    cv = canh_vu(['#EAF8FF', '#D2EEFC', '#B4E0F8', '#96D0F2'], '#6FB4DC')
    canh = canh_o(cv, 34, -112, .9, goc=-6) + canh_o(cv, -34, -112, .9, True, -6)
    s = bo_cap('#5FBCF0', '#3A8CD0', '#E2F6FF', '#F2D23A', noc='#2E6EC8', canh=canh, lung=n_('M-42,-104 C-30,-118 -14,-124 0,-125', 5, '#FFFFFF'))
    return f'<g opacity=".88">{bay(s, 40, .92)}</g>'


DS = [('nửa rết nửa bọ cạp', nua_ret_nua_hat), ('Phi Hạt', phi_hat), ('Hạt Vương', hat_vuong), ('hai thú giữ cửa', hai_thu_cua), ('Hỏa Ngạc', hoa_ngac),
      ('Âm Chu phong', am_chu_phong), ('băng tri chu', bang_tri_chu), ('tích dịch khôi lỗi', tich_dich_go), ('hắc sắc độc hạt', hac_doc_hat), ('Hàn Đàm Ma Chu', ma_chu_han_dam),
      ('bọ cạp xanh lam có cánh', hat_lam)]
