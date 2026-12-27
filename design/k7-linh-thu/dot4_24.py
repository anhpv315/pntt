"""Lô 4-24 linh thú đợt 4 (chim, thú Mộc tộc, Địa Uyên). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-24.md."""
import dot_bu
from thu4 import *


def quai_dieu_de():
    """1295: cổ thú quái điểu hơn trượng, "trên lưng mọc ra bốn cánh, thân thể giống như dơi nhưng đầu tựa sơn dương, hai cái sừng cong dài uốn cong về phía sau", đầy nanh nhọn, "hắc sắc thiết trảo". Hoa văn cổ nhỏ ở sống mũi (quy tắc cổ thú)."""
    import hoa_van_co as HV
    F, MG, XG = '#7E6A56', '#B09A80', '#54443A'
    c2 = d.doi_(f'<g transform="translate(4,20) rotate(26 40 -124) scale(.9)">{d.mot_canh(XG, "#8E7A64")}</g>')
    c1 = d.doi_(G.dat(-8, 0, 1, d.mot_canh(XG, MG)))
    chan = d.doi_(nen('M16,-72 L20,-40', 7, XG)) + G.dat(0, -34, 1, d.vuot_liem('#23252C')).replace('stroke="#2A2E33"', 'stroke="#14161B"')
    than = p('M0,-176 C38,-176 50,-150 46,-114 C42,-82 20,-60 0,-56 C-20,-60 -42,-82 -46,-114 C-50,-150 -38,-176 0,-176Z', F) + e(0, -112, 26, 34, MG, 0)
    dau = dau_de(F, MG, '#F2C23A') + G.dat(0, 12, .3, HV.ba_nhanh(0, 0, 1, 0))
    return G.dat(0, -34, 1, c2 + c1 + chan + than + G.dat(0, -204, .92, dau))


def cot_phuong():
    """1296-1297: Cốt Phượng dưới chân bạch ảnh, "cuồng trướng" tới hơn trăm trượng; DB: khôi lỗi luyện từ di hài Thượng Cổ Thải Phượng, cốt điểu sặc sỡ. Bộ xương phượng, xương lông cánh nhiều màu, mào xương, lửa neon trong hốc mắt (khôi lỗi)."""
    mau = ('#E0685A', '#E8A84A', '#E6D26A', '#6FB88A', '#6AA0D0', '#A584CC')
    mao = ''.join(G.dat(0, -44, 1, nen('M0,0 C-4,-20 4,-34 0,-50', 6.5, m), g) for m, g in ((mau[0], -34), (mau[4], 34), (mau[1], -17), (mau[3], 17), (mau[5], 0)))
    dau = nen('M0,-160 V-186', 13, '#F2EDDF') + G.dat(0, -218, .96, so_chim('#F6F2E6', '#2E3038', d.NEON, '#D9B45A', mao))
    return G.dat(0, -24, 1.04, chim_xuong('#F2EDDF', '#B9AF98', dau, canh=mau))


def hac_buou():
    """1307: "một đám quái điểu tiên hạc to lớn, trên đầu dường như có một bướu thịt", đầu màu vàng. Dáng hạc bay, đầu vàng, bướu thịt đỏ nâu trên đỉnh."""
    s = hac_bay(than='#F4F1EA', chot='#4A4E58', mao='#F2C23A', dam='#C6C2B8')
    s = s.replace(G.e(0, -276, 34, 31, '#F4F1EA', 3.6), p('M-22,-296 C-30,-322 -14,-336 2,-334 C20,-334 30,-318 22,-296Z', '#C8705A', 3.6) + n_('M-10,-318 Q-4,-326 4,-324 M6,-312 Q12,-316 14,-310', 2.8, '#8E4436') + G.e(0, -276, 34, 31, '#F2C23A', 3.6))
    return G.dat(0, -14, 1.02, s)


def truong_mao():
    """1308-1309: chiến thú Mộc tộc, "hai cự viên màu xanh biếc thân dài mười trượng, phân biệt khiêng một cây đồng xiên thật lớn"; "con mắt thứ ba của chúng" tỏa quang; lông dài. Vượn lông lục dài, mắt thứ ba, đồng xiên."""
    s = vuon('#3E8E7A', '#A8B89A', '#CBD6BC', '#F2C23A', '#5FAF9A', cam=xoa('#B98A3E', '#8E6A32', 8, 1.16))
    tua = d.doi_(''.join(p(f'M{x - 7},{y} C{x - 6},{y + 16} {x - 2},{y + 24} {x + 2},{y + 32} C{x + 7},{y + 20} {x + 8},{y + 10} {x + 8},{y}Z', '#3E8E7A', 3) for x, y in ((62, -96), (46, -58), (28, -50))))
    mat3 = G.dat(0, -258, 1, G.p('M-15,0 Q0,-15 15,0 Q0,13 -15,0Z', '#F0482E', 3.2) + e(0, -1, 3.4, 6, '#17191F', 0))
    return s + tua + mat3


def bach_quai():
    """1329: "bạch sắc phi cầm lớn vài thước, từng con trông như chiếc thuyền nhỏ dài, ở bụng sinh ra một đôi lục sắc lợi trảo", miệng phun "đạo thủy tiễn đen nhánh". Chim trắng mình thuôn dài như thuyền, vuốt lục, tia nước đen từ mỏ."""
    than, _ = d.tach_dau('06', {'#A9BBCD': '#FAFBFD', '#6F849B': '#BCC7D3', '#EDF2F7': '#FFFFFF', '#E2A448': '#4E9A5A'})
    a, b = than.index('<path d="M30,-140 C50,-200'), than.index('<ellipse cx="0" cy="-108"')
    minh = p('M0,-186 C36,-176 48,-130 40,-92 C32,-54 14,-30 0,-10 C-14,-30 -32,-54 -40,-92 C-48,-130 -36,-176 0,-186Z', '#FFFFFF') + n_('M0,-160 C10,-120 10,-70 0,-34', 3, '#BCC7D3')
    chan = d.doi_(nen('M20,-66 L36,-44', 6, '#4E9A5A') + ''.join(p(f'M{x - 4},-46 C{x - 2},-32 {x + 4},-26 {x - 2},-16 C{x + 10},-24 {x + 10},-36 {x + 5},-47Z', '#5FC070', 2.8) for x in (28, 38, 48)))
    dau = dau_chim('06', '#FAFBFD', '#BCC7D3', '#3FA060', '#8A93A0', mao=False) + mo_nhon('#8A93A0', .8)
    tien = nhoe('bqt', G.p('M-4,-150 C-8,-110 -20,-60 -24,-14 Q0,4 24,-14 C20,-60 8,-110 4,-150Z', '#23262E', 0), .9, 2.4) + n_('M0,-136 C-2,-100 -8,-60 -10,-26 M2,-120 C4,-90 8,-60 10,-30', 2.6, '#6C7890')
    return G.dat(0, -30, 1.02, d.T(than[a:b] + chan + minh + G.dat(0, -206, .9, dau) + G.dat(0, -6, .94, tien)))


def quai_do_bien():
    """1338: "một đám quái điểu xích hồng sắc miệng dài móng sắc nhọn" bay trên biển, lao xuống dùng miệng bắt cá. Chim đỏ mỏ dài ngậm cá, vuốt sắc."""
    s = chim('06', '#D8402E', '#8E2018', '#F8C4A8', '#F6E04A', '#E8A84A', chan='#8A5A3A', vuot='#3A3036', mao='#8E2018')
    mo_ = lambda q, m: p(q, m, 3.2)
    ca = G.dat(4, -118, .62, p('M-54,0 C-34,-24 14,-24 40,0 C14,24 -34,24 -54,0Z', '#9FC4D8', 5) + p('M34,0 L62,-20 L58,0 L62,20Z', '#6F9AB4', 5) + e(-32, -4, 4, 5, '#1A1C20', 0) + n_('M-16,-12 Q-8,0 -16,12', 4, '#5A86A0'), -8)
    duoi_mo = mo_('M8,-186 C10,-150 10,-122 4,-96 C-4,-122 -4,-150 -2,-186Z', '#C98A3A')
    tren_mo = mo_('M-15,-189 C-6,-196 6,-196 15,-189 C12,-164 2,-134 -10,-108 C-12,-134 -14,-164 -15,-189Z', '#E8A84A')
    return G.dat(0, -22, 1.04, s + duoi_mo + ca + tren_mo)


def xich_hong():
    """1369: "cao giai xích hống cầm" của Thiên Minh, chỉ nhắc tên. Chim đỏ há mỏ gầm (hống, theo tên)."""
    dau = dau_chim('06', '#C83A24', '#6E1A10', '#FFD84A', '#E8B83A', mao='#F0862A')
    dau = G.bo(dau, 'M-13,-186', 'M-10,-180')
    dau += p('M-16,24 C-10,40 10,40 16,24 C12,56 4,60 0,64 C-4,60 -12,56 -16,24Z', '#C98A2A') + p('M-13,18 L13,18 L10,38 Q0,46 -10,38Z', '#4A1210', 2.4) + p('M-18,14 C-8,2 8,2 18,14 C14,24 5,30 0,36 C-5,30 -14,24 -18,14Z', '#E8B83A')
    s = chim('06', '#C83A24', '#6E1A10', '#F6B48A', '#FFD84A', '#E8B83A', dau=dau, vuot='#3A3036')
    return G.dat(0, -22, 1.04, s)


def kim_nha():
    """1379: Kim Nha Thú, chỉ thấy "bóng đen phía trước" chạy vào cửa tầng thứ hai. Thú đen, răng vàng (theo tên), mắt vàng."""
    s = G.bo(thu_goc(('#3A3C47', '#22242B', '#5E6170'), '#F2C23A'), 'M-11,-232', 'M9,-117', 'M0,-131', 'cy="-128"', 'cy="-124"')
    i = s.rindex('</g></g>')
    nanh = p('M-30,-122 Q0,-130 30,-122 Q26,-98 0,-96 Q-26,-98 -30,-122Z', '#2A0E14', 3) + d.doi_(p('M12,-124 L19,-84 L27,-122Z', '#F6C93A', 2.8) + p('M2,-125 L6,-112 L10,-125Z', '#F6C93A', 2)) + d.doi_(p('M6,-97 L10,-108 L14,-98Z', '#F6C93A', 2))
    return sang_vien(d.T(s[:i] + nanh + s[i:]), '#7A7F90')


def bich_moc():
    """1387: Bích Mộc Yêu "toàn thân màu bích lục, cao vài trăm trượng", "nửa trên là người, nửa dưới là lộc", "cái đầu toàn màu xanh biếc, phảng phất như cự mộc, phía trên còn có lá xanh và tiên hoa", "cầm đôi cự chùy"."""
    F, DM, S = '#4E9A6A', '#2F6A48', '#9FD0A0'
    s = G.bo(thu_goc((F, DM, S), '#F2D23A'), 'M-28,-100', 'M116,-114')
    s = s[:s.index(d.DAU01)] + guoc_('#3A2E24')
    dom = ''.join(e(x, y, 6, 5, S, 0) for x, y in ((66, -142), (88, -154), (110, -140), (90, -122), (128, -122), (142, -140), (150, -104)))
    duoi = p('M140,-150 C156,-172 172,-170 176,-156 C172,-142 156,-134 142,-136Z', S)
    lung = p('M-40,-120 C-52,-160 -56,-196 -44,-224 L44,-224 C56,-196 52,-160 44,-120 C20,-106 -20,-106 -40,-120Z', F) + n_('M-24,-196 Q-10,-186 0,-194 Q10,-186 24,-196 M0,-190 V-136 M-22,-164 H22', 3, DM)
    tay = lambda: d.ong('M42,-208 C74,-200 92,-176 92,-148', 20, F)
    chuy_ = G.dat(94, -146, 1, p('M-5,34 L-5,-62 L5,-62 L5,34Z', '#6E4C2E', 3) + e(0, -86, 32, 30, '#6A7078') + n_('M-20,-98 C-14,-108 -4,-112 6,-110', 4.6, '#B4BAC4') + n_('M-30,-80 Q0,-68 30,-80', 3.4, '#3E434B'), 8)
    hai_tay = d.doi_(tay() + chuy_ + e(94, -146, 13, 12, S, 3.4))
    la = ''.join(G.dat(x, y, k, p('M0,0 C-18,-12 -18,-36 0,-52 C18,-36 18,-12 0,0Z', m, 3) + n_('M0,-4 V-40', 2.4, DM), g) for x, y, k, g, m in ((-40, -284, .9, -52, '#5FB35A'), (40, -284, .9, 52, '#5FB35A'), (-28, -300, 1, -28, '#7CC96A'), (28, -300, 1, 28, '#7CC96A'), (0, -306, 1.05, 0, '#5FB35A')))
    hoa = ''.join(G.dat(x, y, .8, ''.join(G.dat(0, 0, 1, e(0, -8, 6, 7.5, m, 2.4), g) for g in range(0, 360, 72)) + e(0, 0, 4.4, 4.4, '#FFE27A', 2)) for x, y, m in ((-34, -306, '#F08AB0'), (30, -316, '#F6A0C0'), (0, -330, '#F08AB0')))
    dau = p('M-44,-216 C-40,-240 -46,-268 -42,-296 C-22,-306 22,-306 42,-296 C46,-268 40,-240 44,-216 C24,-204 -24,-204 -44,-216Z', '#6A9A5A') + n_('M-34,-292 C-30,-270 -34,-250 -30,-226 M34,-292 C30,-270 34,-250 30,-226 M0,-298 V-284', 3, DM) + d.doi_(e(17, -258, 9, 10, '#F2D23A', 3) + e(16, -257, 4, 6, '#17191F', 0) + n_('M6,-272 L30,-276', 5)) + n_('M-14,-228 Q0,-220 14,-228', 4)
    return G.dat(0, 0, .98, d.T(s + dom + duoi + '</g>' + G.dat(-30, 0, 1, hai_tay + lung + la + dau + hoa)))


def linh_thi():
    """1402-1403: Linh Thị, bán khôi lỗi luyện từ linh thể, "bóng người" hầu rượu, "mỗi người đều có vóc dáng thon thả, hơn nữa từ trong vụ khí lại tản mát ra hương thơm". Bóng nữ thon trong sương, không rõ mặt."""
    dang = 'M0,-300 C24,-300 36,-284 34,-262 C32,-244 22,-236 14,-230 C40,-224 48,-206 46,-178 C44,-156 30,-146 28,-128 C52,-92 66,-48 72,-6 C40,6 -40,6 -72,-6 C-66,-48 -52,-92 -28,-128 C-30,-146 -44,-156 -46,-178 C-48,-206 -40,-224 -14,-230 C-22,-236 -32,-244 -34,-262 C-36,-284 -24,-300 0,-300Z'
    toc = 'M0,-306 C30,-306 42,-284 40,-258 C40,-228 46,-206 40,-184 C30,-196 28,-220 28,-244 C16,-274 -16,-274 -28,-244 C-28,-220 -30,-196 -40,-184 C-46,-206 -40,-228 -40,-258 C-42,-284 -30,-306 0,-306Z'
    s = nhoe('lth1', ''.join(e(x, y, r, r * .7, '#D8D2E4', 0) for x, y, r in ((0, -150, 120), (-60, -40, 90), (60, -40, 90), (0, -270, 70))), .8, 18)
    s += nhoe('lth2', G.p(dang, '#A79CC4', 0), .92, 3.4) + nhoe('lth3', G.p(toc, '#6E6292', 0), .85, 3.4) + nhoe('lth4', d.doi_(e(11, -250, 4.4, 5.4, '#FFFFFF', 0)) + n_('M-26,-150 Q0,-138 26,-150 M-18,-100 C-22,-66 -30,-36 -38,-10 M18,-100 C22,-66 30,-36 38,-10', 4, '#D9D0EC'), .85, 1.6)
    return s + nhoe('lth5', ''.join(e(x, 0, 60, 18, '#E8E3F0', 0) for x in (-90, -30, 30, 90)), .9, 9)


def doi_mau():
    """1416: "đàn dơi quái dị toàn thân đỏ như máu", xé nát tự ráp lại; "hơn mười con dơi lớn nhất hình dáng lại là thân dơi mặt người, miệng phun xích hồng huyết quang". Con lớn mặt người (đầu nhân vật k6), hai dơi thường nhỏ."""
    lon = doi_bay('#9E1A24', '#D23A40', '#5A0C14', '#F6E04A')
    i = lon.index(p('M0,-250 C36,-250 58,-228 58,-198 C58,-168 34,-150 0,-150 C-34,-150 -58,-168 -58,-198 C-58,-228 -36,-250 0,-250Z', '#9E1A24'))
    lon = lon[:i] + dau_k6('Hung', 0, -200, 56, da='#D88A80', toc='#5A0C14')
    phun = nhoe('dmp', G.p('M-6,-160 L6,-160 C24,-120 30,-60 34,-20 Q0,0 -34,-20 C-30,-60 -24,-120 -6,-160Z', '#FF3A2A', 0), .8, 5) + nhoe('dmp2', G.p('M-3,-160 L3,-160 L12,-40 Q0,-30 -12,-40Z', '#FFD0B0', 0), .9, 3)
    con = lambda: doi_bay('#B8202A', '#E05A5A', '#6E1018', '#F6E04A', nanh=1.4, TAI='#F0A09A')
    return G.dat(-138, -272, .34, con(), -10) + G.dat(138, -278, .34, con(), 10) + G.dat(0, 0, 1.0, lon + phun)


def tieu_thu_trau():
    """1460-1461: "tiểu thú đầu trâu", một trong tứ yêu bị Thiên Bằng Tộc hạ nô ngân, từng trải. Thú nhỏ khung 01 đầu trâu, lông xám nâu (tự chọn), dấu nô ngân trên trán."""
    dau = dau_trau('#8E7A66', '#CDB79E', '#F2B42A', k_sung=1) + G.dat(0, -46, .8, e(0, 0, 13, 13, 'none', 3).replace('#2A2E33', '#C8402E') + n_('M-7,0 H7 M0,-7 V7', 3, '#C8402E'))
    return G.dat(0, 0, .86, thu(('#8E7A66', '#5E4E40', '#CDB79E'), dau, 'ttt', k_dau=.96, y_dau=-164, guoc='#3A3230'))


DS = [('Cổ thú quái điểu', quai_dieu_de), ('Cốt Phượng', cot_phuong), ('quái điểu đầu có bướu thịt', hac_buou), ('trường mao thú', truong_mao), ('bạch sắc quái điểu', bach_quai), ('quái điểu xích hồng', quai_do_bien),
      ('lê thú', None), ('Xích hống cầm', xich_hong), ('Kim Nha Thú', kim_nha), ('Bích Mộc Yêu', bich_moc), ('Linh Thị', linh_thi), ('dơi máu', doi_mau), ('tiểu thú đầu trâu', tieu_thu_trau)]


def le_thu():
    """1347: "ba lê thú chạy ra từ địa uyên" giết Côn Bằng thánh chủ, không tả hình. Dùng hình bóng không xác định đã duyệt."""
    return dot_bu.bong_khong_ro()


DS[6] = ('lê thú', le_thu)
