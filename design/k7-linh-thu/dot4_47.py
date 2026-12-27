"""Lô 4-47 linh thú đợt 4 (thú bốn chân, tôm). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-47.md."""
from thu5 import *


def hong_ly():
    """448: "linh thú nhỏ màu đỏ giống như hồ ly", lanh lẹ, khứu giác thính. Cáo đỏ, má và chóp đuôi trắng, chân sẫm."""
    F, DM, S = '#E0502A', '#5A2A24', '#FFF6EA'
    s = soi(F, DM, S, '#5A3418')
    vo = p('M-70,-24 L170,-24 L170,10 L-70,10Z', DM, 0)
    return G.dat(6, 0, .84, tren_minh(s, vo))


def ngan_quang():
    """452: chuột bạc, "trên đầu cũng có một cây sừng bạc nhỏ", phóng điện từ sừng."""
    F, DM, S = '#C2CAD6', '#828C9C', '#F2F5F8'
    h = dau_chuot(F, S, '#5AB0F0') + sung_giua('#EDF1F6', '#8E98A8', 50, 9, -44) + tia_set(((20, -92, .34, 36), (-20, -88, .28, -40)))
    return chuot(F, DM, S, h, .88)


def bao_ba_mat():
    """468: báo đốm lớn gấp mấy lần báo thường, mắt thứ ba ở trán "sắc vàng chớp động"."""
    F, DM, S, N = '#EDB84A', '#B07A26', '#FFF1CE', '#4A3018'
    s = G.bo(thu_goc((F, DM, S), '#8FD05A'), 'M-11,-232')
    dom = ''.join(e(x, y, 9, 7.5, '#C98A2A', 0) + n_(f'M{x - 9},{y + 2} A9,7.5 0 0 1 {x + 3},{y - 8} M{x + 8},{y - 3} A9,7.5 0 0 1 {x - 3},{y + 8}', 3.8, N) for x, y in ((82, -148), (106, -152), (130, -150), (94, -122), (120, -124), (144, -122), (80, -96), (108, -96), (134, -94), (150, -72), (128, -66), (-48, -72), (50, -70), (145, -196)))
    dom += ''.join(e(x, y, 4, 3.4, N, 0) for x, y in ((-50, -44), (-34, -56), (52, -44), (34, -52), (124, -42), (140, -46)))
    s = trong_dau(tren_minh(s, dom), d.doi_(''.join(e(x, y, 4.4, 3.6, N, 0) for x, y in ((62, -196), (48, -212), (30, -219), (72, -180), (76, -160), (66, -146)))) + mat_thu_ba(0, -202, .8, '#FFD21E'))
    return G.dat(0, 0, 1.06, d.T(s))


def loi_kinh():
    """475: chỉ nhắc Man Hồ Tử giết một con, lấy Hấp Lôi thạch; 1200: nội đan "lam sắc viên châu". Cá voi (kình) lam sẫm, tia sét nằm trên thân."""
    m = d.doi_(e(38, 0, 9, 10, '#BFE8FF', 3) + e(38, 1, 4, 6, '#17191F', 0) + e(35, -4, 2.4, 2.8, '#FFFFFF', 0) + n_('M22,-18 L54,-24', 4.6))
    mieng = n_('M-44,34 Q0,54 44,34', 4)
    tia = tia_set(((4, -196, .62, 62), (70, -166, .5, 50), (-96, -196, .34, -30), (122, -188, .3, 40)))
    return G.dat(-14, -36, .9, ca_voi('#3C5C9C', '#D4E2F2', '#27407A', 'lk', G.dat(-66, -150, 1, m + mieng) + tia))


def yem_nao():
    """498: thú nhỏ như mèo con (DB), "hai tai dài như tai thỏ", mắt xanh lục, bộ dạng đáng yêu. Lông xám nâu tự chọn."""
    F, S = '#B9A594', '#FFF6EC'
    h = dau_tho(F, '#EBC0B8', '#3FB06A', S)
    h = G.bo(h, 'M-8,42')      # mõm mèo: bỏ răng thỏ
    duoi = nen('M52,-26 C100,-18 122,-52 104,-84 C96,-98 84,-94 84,-84', 15, F)
    return G.dat(0, 0, .86, ngoi(F, S, '#84705F', h, sau=duoi))


def cu_ha():
    """509: "Một con cự hà (tôm(màu xanh cao khoảng ba bốn trượng xuất hiện, hai bên có sáu con mắt", hai càng lớn. Nhìn nghiêng thấy ba mắt một bên."""
    return G.dat(8, 0, .98, tom('#4C9A8C', '#2C6A62', '#A8DCCB', '#F2B63A'))


def ban_le_dan():
    """522: truyện chỉ cho thấy "một quả trứng màu vàng nho nhỏ". Vẽ đúng quả trứng, không bịa hình thú."""
    return trung('#F0C040', '#D9A02A', '#FFF0B0', k=.8)


def hoa_hai():
    """522: chỉ có "một tấm da Hỏa Hải thú". Suy từ tên: thú biển hệ hỏa dáng hải cẩu, da đỏ sẫm, một ngọn lửa mờ sau thân, nằm trên mặt nước."""
    F, DM, S = '#C4442E', '#7E2420', '#F6B888'
    th = 'M-70,-150 C-72,-90 -84,-50 -60,-22 C-20,-4 40,-6 92,-20 C130,-32 160,-34 184,-60 C176,-92 142,-104 112,-122 C84,-140 74,-164 60,-186Z'
    duoi = p('M160,-66 C172,-96 182,-116 204,-124 C204,-104 200,-90 194,-80 C208,-78 214,-68 216,-56 C200,-44 178,-44 164,-48Z', DM)
    vay = lambda: p('M34,-74 C66,-66 96,-40 104,-8 C76,-2 40,-14 20,-40 C16,-54 22,-70 34,-74Z', DM) + n_('M52,-46 C64,-38 74,-28 80,-18', 2.8, F)
    dau = p('M0,-66 C48,-66 78,-36 78,2 C78,42 44,62 0,62 C-44,62 -78,42 -78,2 C-78,-36 -48,-66 0,-66Z', F) + p('M0,8 C26,2 46,16 44,34 C40,52 18,52 0,46 C-18,52 -40,52 -44,34 C-46,16 -26,2 0,8Z', S, 3)
    dau += d.doi_(e(38, -12, 12, 14, '#FFD23A', 3.2) + e(38, -11, 5, 8, '#1A1C20', 0) + e(34, -17, 3, 3.6, '#FFFFFF', 0) + n_('M24,-32 L54,-38', 5) + n_('M28,26 L66,20 M28,32 L66,34', 2.2) + p('M10,45 L14,60 L20,46Z', '#FFFFFF', 2)) + p('M-11,10 Q0,4 11,10 Q8,20 0,22 Q-8,20 -11,10Z', '#2A2326', 2) + n_('M0,22 V44', 2.8)
    b = p(th, F) + G.cat(ma('hh'), th, p('M-80,-100 C-50,-60 -10,-40 60,-34 C100,-30 150,-34 190,-44 L190,0 L-90,0Z', S, 0), 3.8)
    return aura_ngon('hht', 6, 0, 1.2, .9) + G.dat(-22, 0, 1, duoi + G.dat(-26, 0, 1, G.lat(vay())) + b + vay() + G.dat(-6, -184, 1, dau)) + nuoc(-16)


def thiet_te():
    """648: "hình thể linh thú này tựa giống như thanh ngưu, trên lưng có lân giáp"."""
    F, DM, S = '#5E8494', '#3A5866', '#A9C4CC'
    s = duoi_cut(thu((F, DM, S), dau_trau(F, S, '#E8A02E', '#DAD2BC'), 'tte', guoc='#3A3230', bo_nguc=True))
    return tren_minh(s, vay_lung('#48606E', '#71909E'))


def giac_ban():
    """715: "một con linh thú Xuyên Sơn Giác Bàn màu đen", húc đầu vào lồng. Theo tên: trâu núi đen, gốc sừng dày liền thành tấm trên trán để húc."""
    F, DM, S = '#4A4C58', '#30323C', '#7A7C8A'
    h = dau_trau(F, S, '#E8A02E', '#8E8676', k_sung=1.04)
    tam = p('M0,-74 C22,-84 48,-72 56,-46 C52,-26 24,-24 0,-34 C-24,-24 -52,-26 -56,-46 C-48,-72 -22,-84 0,-74Z', '#A89E8A') + n_('M0,-70 V-38 M18,-70 C28,-62 36,-50 38,-36 M-18,-70 C-28,-62 -36,-50 -38,-36', 3, '#5E5648')
    return G.dat(-4, 0, 1.04, sang_vien(duoi_cut(thu((F, DM, S), h + tam, 'gb', guoc='#24252C', bo_nguc=True)), '#1C1D24'))


def cu_te_chien():
    """717: cự thú màu rám nắng tựa cự tê, "tại trước mũi cự thú, một cái sừng lớn", "khoác một tầng chiến giáp đen thui phát sáng" có chú văn, "dưới bốn chân đều đạp trên các đám mây quái dị màu xanh"; 718: sừng xanh, mắt xanh."""
    s = te('#C08A56', '#7E5632', '#E2BC8E', '#2E7AD0', '#4E9A8E', '#2A6258', '#5A3C24')
    chu = n_('M58,-150 L70,-150 M64,-156 L64,-132 M56,-140 L72,-140 M126,-148 L142,-148 M126,-138 L142,-138 M134,-154 L134,-128 M128,-118 L140,-118 M66,-118 L58,-104 M66,-118 L74,-104 M60,-124 L72,-124', 3, '#7FE0D8')
    s = tren_minh(G.bo(s, 'M58,-150 C70,-120'), giap('#2A2D36', '#7C8494', chu))
    m = lambda x, y, k: may(x, y, k, '#8FD6D0', '#4E9A98')
    s = G.bo(s, 'cx="14" cy="0" rx="122"')
    return G.dat(-6, -34, 1.1, m(84, -20, .5) + s + m(-72, 6, .56) + m(14, 8, .56) + m(110, -6, .56))


DS = [('Hồng Ly thú', hong_ly), ('Ngân quang thử', ngan_quang), ('báo ba mắt', bao_ba_mat), ('Lôi Kình', loi_kinh), ('Yếm Não', yem_nao), ('Cự hà', cu_ha), ('Bàn Lê Dẫn', ban_le_dan),
      ('Hỏa Hải thú', hoa_hai), ('Thiết Tê Thú', thiet_te), ('Xuyên Sơn Giác Bàn', giac_ban), ('cự tê chiến thú', cu_te_chien)]
