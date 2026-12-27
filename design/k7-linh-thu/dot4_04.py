"""Lô 4-04 linh thú đợt 4. Số trong docstring là seq chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-04.md."""
from bo4 import *


def xich_mang():
    """1221-1222: Xích Mãng (đàn Xích Mãng thú), mãng đỏ dài hơn trượng, không độc. Đỏ gạch, bụng kem, mắt vàng (tự chọn)."""
    return ran_mau('#C8452E', '#F6D9B8', '#8E2A1C', '#F2C83A', v='#9A2E1E')


def phi_mang():
    """1222: "phi mãng biến dị ... hình thể bên ngoài không khác gì mãng xà bình thường, nhưng có thể mượn đôi cánh ... phi hành, trong miệng có thể phun ra hắc sắc độc vụ". Xích Mãng có cánh màng, khói đen mờ dưới miệng, bay."""
    s = chen_sau_duoi(ran_mau('#C8452E', '#F6D9B8', '#8E2A1C', '#F2C83A', v='#9A2E1E'), gan_canh(d.mot_canh('#6E1F16', '#E08A62'), 1.12, (42, -136), (18, -136)))
    s = G.bo(s, 'M0 56V82')
    return bay(s + khoi_mieng('pm-k', 0, -196, '#1E1C24', 1.1, .7), 26, .94)


def xa_yeu():
    """1222: con nhỏ nhất trong ba quái mãng "đầu người thân rắn, trên thân có hai cánh tay cầm một thanh cốt mâu". Nửa trên người vảy xanh rêu, nửa dưới rắn cuộn; hai tay cùng nắm một cây cốt mâu chéo trước người (màu tự chọn)."""
    F, B, DM, DA = '#6E8A4E', '#DDE3B8', '#46602E', '#B9C79A'
    than, _ = tach_ran(ran_mau(F, B, DM, '#E8C23A', v=DM))
    i, j = than.index('<path', than.index('<path') + 1), than.index('<path d="M-84-122')
    MINH = 'M-22,-192 C-50,-186 -58,-164 -46,-138 C-36,-118 -40,-104 -46,-88 L60,-88 C54,-104 48,-118 56,-138 C64,-164 50,-186 22,-192Z'
    vay = ''.join(f'M{x - 9},{y} Q{x},{y + 10} {x + 9},{y} ' for n, y in enumerate(range(-126, -84, 12)) for x in range(-54 + (9 if n % 2 else 0), 70, 18))
    minh = G.cat('xy-minh', MINH, G.p(MINH, DA, 0) + G.p('M-70,-138 C-30,-122 40,-122 80,-138 L80,-80 L-70,-80Z', F, 0) + n_(vay, 2.6, DM) + n_('M-26,-156 Q-10,-146 0,-154 Q12,-146 28,-156', 2.8, '#7E8E62'))
    # user 2026-12-27: đầu lấy từ nhân vật k6 (Hắc Kiêu Vương: tóc xù, nanh), đổi da và tóc xanh rêu
    dau = dau_k6('Hắc Kiêu Vương', 0, -240, 78, da=DA, toc='#2A3326')
    tay = d.ong('M-44,-172 C-74,-160 -84,-126 -60,-100', 17, DA) + d.ong('M44,-172 C84,-164 96,-160 78,-180', 17, DA)
    mau_ = G.dat(8, -140, 1, d.gay(-128, 0, 104, 0, 7, '#E9E2CC') + G.p('M100,-13 L122,-20 L118,-9 L166,0 L118,9 L122,20 L100,13Z', '#F6F1E0', 3.4) + G.n_('M112,0 L146,0', 2.4, '#B5AA88') + G.n_('M-108,-4 V4 M-60,-4 V4 M20,-4 V4 M60,-4 V4', 2.4, '#B5AA88'), -34)
    ban = lambda x, y: G.dat(x, y, 1, G.e(0, 0, 13, 13, DA, 3.6) + G.n_('M-4,-11 V-1 M3,-11 V-1', 2.4), -34)
    return than[:i] + minh + than[j:] + dau + tay + mau_ + ban(-58, -96) + ban(76, -186)


def bien_di_mang():
    """1222: biến dị cự mãng của đàn Xích Mãng, "thân thể cao vọt quá mười trượng, cũng không khác mấy với tiểu Xích Giao"; DB: có kim quang hộ thể. Đỏ sẫm, vảy to, thêm một khoanh thân, nanh; quầng vàng ôm dáng."""
    s = ran_mau('#A82E22', '#E8BE92', '#6A1812', '#FFD23A', v='#741C14')
    s = G.bo(d.thoi(s, '#741C14', lambda x, y: n_(f'M{x - 15},{y - 8} Q{x - 14},{y + 9} {x},{y + 12} Q{x + 14},{y + 9} {x + 15},{y - 8}', 4, '#6A1812')), 'M0 56V82')
    nanh = p('M-30,51 L-24,70 L-17,56Z M17,56 L24,70 L30,51Z', '#FFFFFF', 2.8)
    khoanh = K.But('bdm', '#22262C', K.NET).p('M-146-52C-74-28 74-28 146-52C192-50 196 24 152 36C74 52 -74 52 -152 36C-196 24 -192-50 -146-52Z', '#A82E22') + ''.join(n_(f'M{x - 15},-4 Q{x - 14},13 {x},16 Q{x + 14},13 {x + 15},-4', 4, '#6A1812') for x in range(-132, 150, 38))
    than = G.dat(0, -34, 1, bo_bong(s)) + khoanh + G.dat(0, -286, 1, nanh)
    return BONG_DAT(150) + G.dat(0, -34, .86, d.quang(than, '#F2C23A', ((26, .3), (12, .5))).replace('height="482"', 'height="600"').replace('y="-480"', 'y="-520"') + than)


def tam_dau_xa():
    """1222: "dài khoảng bảy tám trượng, thân đen nhánh không có vảy, nhưng lại có ba cái đầu tam giác, bộ dáng là loại kỳ độc vô cùng". Thân trơn, ba cổ tách từ một thân; mắt tím (tự chọn)."""
    F, B, NG = '#25262E', '#43444F', '#15161B'
    s = d.thoi(K.ran(K.M(F, B, NG, v='#25262F', mat='#B46AE0', vien='#0D0E12')), '#25262F', lambda x, y: '')
    dau = dau_tam_giac(F, '#5E606E', '#B46AE0', '#0D0E12', 'tdx')
    b = lambda q, x, y, k, r: co_dau(F, B, NG, [(8 + q * 22, -80, r), (8 + q * 44, -124, r - 1), (x * .8, (y - 124) / 2 - 20, r - 3), (x, y, r - 7)], dau, k, '#0D0E12', f'tdx{q + 1}')
    s = nhieu_dau(s, [b(0, 6, -262, .68, 32), b(-1, -112, -176, .66, 31), b(1, 122, -176, .66, 31)])
    return s + n_('M-104,-88 C-70,-80 -40,-77 0,-76 M-136,-40 C-100,-30 -60,-27 -10,-26', 3.6, '#565866')


def mao_ran(F, S, k=1):
    """Mào vây dựng dọc giữa đỉnh đầu rắn: năm tia, màng giữa; gốc (0,0)."""
    m = p('M-20,6 C-34,-10 -40,-30 -36,-46 C-28,-38 -22,-36 -18,-38 C-22,-52 -18,-66 -10,-76 C-6,-64 -2,-58 2,-56 C8,-66 18,-72 28,-74 C26,-62 26,-54 28,-48 C36,-50 42,-48 48,-42 C36,-34 28,-14 22,6 Q0,14 -20,6Z', F, 3.4)
    return G.dat(0, 0, k, m + n_('M-10,0 C-18,-14 -26,-28 -32,-40 M-4,-2 C-8,-24 -10,-48 -10,-66 M4,-2 C8,-24 16,-50 24,-66 M12,0 C20,-18 30,-34 42,-42', 2.6, S))


def quai_xa_do():
    """1237: đám quái xà "trên đầu có mào toàn thân màu đỏ", "phun độc vụ". Đỏ son, mào vây cam trên đỉnh đầu, vảy cung; độc vụ xanh xám mờ."""
    s = d.thoi(G.bo(ran_mau('#D8382E', '#FBE0C4', '#9A1F1A', '#F6E04A', v='#A8241C'), 'M0 56V82', 'M0-62L9'), '#A8241C', VAY_CUNG('#A8241C'))
    t_, dau = tach_ran(s)
    return G.dat(0, 0, .92, t_ + dau + G.dat(0, -306, 1, mao_ran('#F28A2E', '#B8501A')) + khoi_mieng('qxd', 0, -196, '#8FA86A', 1, .6))


def xa_vuong():
    """1237: Xà Vương, cùng đám quái xà đỏ có mào nhưng "thể hình to hơn hẳn đồng loại", có răng nanh. Đỏ sẫm hơn, mào lớn, há miệng nanh dài, thêm một khoanh thân."""
    s = d.thoi(G.bo(ran_mau('#B8261F', '#F2CDA6', '#76130F', '#FFE04A', v='#841813'), 'M-46 44Q0', 'M0 56V82', 'M0-62L9'), '#841813', VAY_CUNG('#841813'))
    mieng = p('M-40,32 C-18,26 18,26 40,32 C38,58 20,70 0,70 C-20,70 -38,58 -40,32Z', '#4A0F12', 3.4) + p('M-31,31 L-23,58 L-14,29Z M14,29 L23,58 L31,31Z', '#FFFFFF', 2.4) + n_('M0,54 V84 M0,83 L-8,95 M0,83 L8,95', 4.2, '#E0606A')
    khoanh = K.But('xv', '#22262C', K.NET).p('M-146-52C-74-28 74-28 146-52C192-50 196 24 152 36C74 52 -74 52 -152 36C-196 24 -192-50 -146-52Z', '#B8261F') + ''.join(VAY_CUNG('#841813')(x, 8) for x in range(-126, 140, 42))
    return BONG_DAT(150) + G.dat(0, -32, .78, G.dat(0, -34, 1, bo_bong(s)) + khoanh + G.dat(0, -340, 1.35, mao_ran('#F28A2E', '#B8501A')) + G.dat(0, -286, 1, mieng))


def man_thu():
    """1269: thủy đàm biến thành: "hai ngân sắc nhãn châu", "một cái miệng trong suốt dài mấy trượng, bên trong mọc đầy băng nhận trong suốt tựa như răng nanh", "cự thú trong suốt". Khối nước trong suốt trồi lên từ mặt đầm, hai mắt bạc, miệng rộng răng băng."""
    NUOC, VI = '#8FD0E8', '#3E88A8'
    dam = e(0, -4, 186, 24, '#A9DCEC', 0).replace('/>', ' fill-opacity=".55"/>') + n_('M-170,-2 C-140,10 -100,14 -70,14 M90,14 C130,12 156,6 172,-4 M-120,2 C-100,6 -84,6 -70,4', 3, VI)
    TH = 'M-150,-4 C-168,-60 -150,-120 -128,-160 C-122,-196 -140,-216 -150,-226 C-122,-228 -100,-218 -88,-206 C-66,-250 -30,-268 0,-268 C30,-268 66,-250 88,-206 C100,-218 122,-228 150,-226 C140,-216 122,-196 128,-160 C150,-120 168,-60 150,-4 C100,14 -100,14 -150,-4Z'
    th = f'<path d="{TH}" fill="{NUOC}" fill-opacity=".5" stroke="{VI}" stroke-width="3.8" stroke-linejoin="round"/>'
    song = n_('M-126,-60 C-108,-72 -96,-72 -84,-62 M84,-52 C96,-62 112,-62 124,-50 M-40,-240 C-20,-252 20,-252 44,-238', 3, '#E9FAFF') + ''.join(e(x, y, r, r, 'none', 2.2).replace('#2A2E33', '#E9FAFF') for x, y, r in ((-112, -100, 6), (-98, -118, 3.6), (112, -96, 5), (100, -30, 4), (-60, -20, 5), (52, -22, 3.6)))
    ML = 'M-104,-132 C-50,-116 50,-116 104,-132 C104,-70 56,-40 0,-40 C-56,-40 -104,-70 -104,-132Z'
    rang = ''.join(p(f'M{x - 11},{y} L{x},{y + 30} L{x + 11},{y}Z', '#EAFBFF', 2.4) for x, y in ((-78, -126), (-52, -122), (-26, -120), (0, -119), (26, -120), (52, -122), (78, -126)))
    rang += ''.join(p(f'M{x - 10},{y} L{x},{y - 26} L{x + 10},{y}Z', '#EAFBFF', 2.4) for x, y in ((-60, -52), (-34, -42), (-8, -38), (18, -39), (44, -45), (68, -58)))
    mieng = G.cat('mt-m', ML, f'<path d="{ML}" fill="#2E6E8E" fill-opacity=".75"/>' + rang, 3.6)
    mat = d.doi_(nhoe('mt-q', e(48, -182, 26, 26, '#FFFFFF', 0), .8, 6) + e(48, -182, 19, 19, '#DCE3EA', 3.4) + e(48, -182, 7, 9, '#4A5866', 0) + e(54, -190, 4.4, 4.4, '#FFFFFF', 0))
    return dam + th + song + mieng + mat


def dang_van_giao():
    """1301: Đằng Vân Giao, chỉ có tên (kỳ vật luyện Đằng Long Đan): giao cưỡi mây. Giao chung xanh thiên thanh, mây trắng đỡ dưới thân (tự chọn), lơ lửng."""
    s = bo_bong(d.giao_('#5E8FB4', MUC='#9CC6E2', MUC2='#7CABCB', MUC3='#5E8AAA', BUNG='#FFFFFF', VAN='#BBD6E8', LUC='#F2B83A'))
    return may(112, -34, 1.1) + may(-116, -34, 1.05) + G.dat(0, -34, .86, s) + may(-60, -14, 1.15) + may(58, -10, 1.2)


def ac_giao_uyen():
    """1302: đàn ác giao trong Giao Uyên đại hạp cốc (chỉ nhắc tên). Giao chung đen ánh đỏ, mắt đỏ rực, sừng đỏ sẫm (tự chọn) để khác ác giao biển 928."""
    s = d.giao_('#5A2430', MUC='#453A44', MUC2='#7A2A34', MUC3='#2C242C', BUNG='#C9A9A0', VAN='#8A6A68', LUC='#FF4A2E')
    return s.replace('#666D7E', '#8E2C30').replace('#A6ABBE', '#D87A6A')


def song_dau_oa():
    """1304-1306: "quái thú song đầu thân dài hơn mười trượng, đầu rắn thân ếch, con mắt màu đỏ quay tít"; "kim sắc xà thủ"; hắc khí hóa thành; mười con rắn vàng, bạc. Thân ếch khung 13 màu xám đen, hai đầu rắn gắn thẳng vào thân, một vàng kim, một bạc (bạc suy từ rắn vàng bạc 1306), hắc khí dưới chân."""
    F, DM = '#4E5A4A', '#333C30'
    s = G.to(G.doc('13'), {'#D23A28': F, '#A32619': DM, '#F6A53C': '#7E8C6E', '#F0805A': '#C9CFAE'})
    s = G.bo(s, 'cx="56" cy="-19', 'cx="49" cy="-204"', 'M-106,-128', 'M-93,-114', 'M-96,-122', 'M96,-122', 'cx="9" cy="-140"', 'M30,-206', 'cy="-178"', 'cy="-164"', 'cy="-160"', 'cy="-150"', 'cy="-152"', 'cy="-134"', 'cy="-132"')

    def dau(f, v, ten):
        return dau_tam_giac(f, v, '#E0322A', '#22262C', ten) + n_('M0,56 V88 M0,86 L-9,100 M0,86 L9,100', 5, '#C8313A')
    # user 2026-12-27: bỏ cổ, hai đầu gắn thẳng vào thân ếch
    s += G.dat(-68, -146, .74, dau('#E0B03A', '#8A6414', 'sdo1'), -6) + G.dat(68, -146, .74, dau('#C3CCD6', '#6A7684', 'sdo2'), 6)
    khi = ''.join(e(x, y, r, r * .55, '#2A2A30', 0) for x, y, r in ((-120, -4, 44), (-60, 4, 40), (0, 6, 48), (66, 4, 42), (124, -4, 40)))
    return G.dat(0, -16, 1.14, bo_bong(s)) + nhoe('sdo-k', khi, .6, 9)


def phong_giao():
    """1310: đám phong giao ở Nhất Tuyến Thiên (chỉ nhắc tên). Giao xanh lơ nhạt, bay; ba dải gió lượn quanh thân (theo tên "phong"), nửa xa khuất sau thân, nửa gần vắt trước thân (user 2026-12-27)."""
    s = d.giao_('#4E8E8A', MUC='#86C8BE', MUC2='#66ACA2', MUC3='#4A8A82', BUNG='#F2FBF6', VAN='#A9D8CC', LUC='#F2C23A')
    sau, truoc = gio_quanh([(4, -44, 200, 34, -30, 215, 26, -10), (0, -150, 150, 26, 10, 250, 18, 12), (6, -4, 150, 20, -20, 190, 15, 6)])
    return sau + bay(s, 34, .9) + truoc


def ngu_thu_cau_giao():
    """1334-1335: "một con quái giao dài hơn mười trượng", năm đầu năm màu khác nhau (hóa từ ngọc thuyền ngũ sắc), "một lũ tinh phách của ngũ sắc cầu giao". Thân ngọc trắng xanh; năm đầu đỏ, vàng, trắng, lam, đen (năm màu cụ thể tự chọn theo ngũ hành)."""
    s = d.thoi(K.ran(K.M('#A9D6C8', '#F4FBF6', '#6FA898', v='#6FA899', mat='#F2C23A', vien='#17191F')), '#6FA899', VAY_CUNG('#6FA898'))
    mau = {'do': ('#D8483A', '#A82E24', '#F2C23A'), 'vang': ('#EDBE3A', '#C0921E', '#D8382E'), 'trang': ('#F4F6F8', '#C9D2DC', '#3A9AD8'), 'lam': ('#4A8AD0', '#2E64A0', '#F2C23A'), 'den': ('#3E434E', '#2A2D36', '#E8503A')}
    mot = lambda ten, diem, k: co_giao('ntg' + ten, *mau[ten], diem, k)
    s = nhieu_dau(s, [mot('trang', [(4, -76, 25), (14, -130, 25), (-8, -190, 23), (0, -262, 19)], .54), mot('do', [(-14, -76, 25), (-34, -120, 25), (-70, -164, 22), (-86, -212, 19)], .54),
                      mot('lam', [(18, -76, 25), (42, -120, 25), (76, -164, 22), (90, -212, 19)], .54), mot('vang', [(-36, -70, 24), (-78, -96, 23), (-118, -108, 20), (-144, -138, 17)], .5), mot('den', [(40, -70, 24), (84, -96, 23), (122, -108, 20), (148, -138, 17)], .5)])
    return bay(s, 10, .98)


DS = [('Xích Mãng', xich_mang), ('phi mãng biến dị', phi_mang), ('xà yêu đầu người', xa_yeu), ('biến dị cự mãng', bien_di_mang), ('Tam Đầu Quái Xà', tam_dau_xa),
      ('quái xà đỏ', quai_xa_do), ('Xà Vương', xa_vuong), ('Man Thú', man_thu), ('Đằng Vân Giao', dang_van_giao), ('ác giao Giao Uyên', ac_giao_uyen),
      ('song đầu rắn thân ếch', song_dau_oa), ('phong giao', phong_giao), ('ngũ thủ cầu giao', ngu_thu_cau_giao)]
