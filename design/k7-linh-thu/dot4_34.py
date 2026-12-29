"""Lô 4-34: quỷ Côn Ngô sơn, Ngân Nguyệt lang yêu, huyết thi, ma vật ở Khôi Tinh Đảo."""
from thu7 import *


def quy_toc_do():
    """975: "bảy tám con ác quỷ tóc đỏ lõa thể", mặt mũi hung tợn, miệng phun âm khí, trảo mang đen nhánh. Da lục xám tự chọn."""
    DA = '#8FA08A'
    return d.nguoi(DA, DA, DA, DA, dau_quy(DA, '#F2502A', toc=toc_ru('#C2281E')), ao=DA, vuot='#1A1C22', to_tay=1.15, them=n_('M-26,-134 Q-13,-124 -2,-132 M26,-134 Q13,-124 2,-132 M-20,-108 L20,-108 M-18,-94 L18,-94', 3, '#5E6E5A'))


def ngan_lang():
    """976-977: song thủ ngân lang vượt trăm trượng, "bộ lông ngân quang lấp lánh"; một đầu bạc ngủ say, một "Lang thủ màu đen" mắt tử mang; trên người vô số xiềng xích đen."""
    s = soi_nhieu('#C6CFDA', '#8A94A4', '#F2F5F9', '#B06AF0', [(46, -156, .8, 11), (-30, -154, .86, -7)])
    i = s.index('<g transform="translate(46,-156)'); j = s.index('<g transform="translate(-30,-154)')
    den = s[i:j].replace('#C6CFDA', '#3A3D48').replace('#8A94A4', '#24262E').replace('#F2F5F9', '#6A6F7E')
    k, sau_ = j, 0      # hết nhóm đầu bạc
    while True:
        a, c = s.find('<g', k + 1), s.find('</g>', k + 1)
        if a != -1 and a < c:
            sau_ += 1; k = a
        else:
            k = c
            if sau_ == 0:
                break
            sau_ -= 1
    nham = G.dat(0, 160 * .86, .86, d.doi_(e(37, -165, 19, 22, '#C6CFDA', 0) + n_('M21,-164 Q37,-150 53,-164', 5)))
    s = s[:i] + den + s[j:k] + nham + s[k:]
    xich = lambda q: n_(q, 11, '#17191F') + n_(q, 4.5, '#5A5F6C').replace('/>', ' stroke-dasharray="9 7"/>')
    s = tren_minh(s, xich('M-78,-74 C-40,-58 30,-58 76,-84 M58,-196 C70,-160 74,-130 66,-96 M100,-186 C104,-160 104,-130 96,-100 M-76,-34 L-8,-34 M8,-34 L76,-34 M100,-52 L170,-52'))
    return G.dat(0, 0, 1.08, s)


def quy_am_la():
    """986: "ác quỷ mặt mũi hung tợn thân cao hơn trượng", mặc "chiến giáp màu đen sáng bóng", cầm "Thác Thiên xoa, trên xoa lục hoả chớp động"."""
    DA = '#7E8AA0'
    lua_ = nhoe(ma('ql'), G.p('M56,-226 C44,-262 62,-286 66,-316 C78,-300 82,-286 84,-268 C90,-290 96,-304 108,-318 C108,-286 124,-262 112,-226Z', '#5CF07A', 0) + G.p('M70,-228 C64,-252 76,-270 80,-286 C92,-270 104,-252 98,-228Z', '#D8FFC8', 0), .8, 4)
    return d.nguoi(DA, '#2C2F38', '#2C2F38', '#1B1D23', dau_quy(DA, '#F2C22A', toc=toc_xoa('#1E2028'), sung=hai_sung('#C9BFA6', '#8A7E62', .86)), '#3C404C', '#1B1D23', cam=lua_ + dinh_ba('#3A3230', '#9AA2B0'), cam_truoc=True)


def nhan_hinh_kl():
    """1001, 1071: "bóng người màu bạc", khôi lỗi hình người của Hàn Lập, đâm tay xuyên yêu thú. Đồng sỉn ngả bạc, tay không, mắt và khớp neon theo mẫu khôi lỗi."""
    b = BAC
    mu = G.p('M-98,-6 C-102,-76 -56,-112 0,-112 C56,-112 102,-76 98,-6 L78,-24 Q0,-48 -78,-24Z', b['vua'], VD) + G.n_('M0,-112 L0,-38 M-48,-98 C-54,-74 -54,-54 -52,-34 M48,-98 C54,-74 54,-54 52,-34', 4, b['sam']) + G.dat(0, -58, 1.4, d.cham_neon(0, 0, 4))
    return kl_nguoi(b, mu=mu)


def huyet_thi():
    """1103: hai người mặt khá giống tu sĩ đầu bạc, "sắc mặt hai người này lại tái nhợt vô huyết", áo bào trắng; là Âm Sát huyết thi. Hai con so le, có vết khâu."""
    def con(x, y, k):
        DA, AO = '#D9DAD4', '#F6F5F0'
        dau = dau_quy(DA, '#B8242E', toc=toc_xoa('#C9CDD2'), mieng=False, khau='#6E5A5A', khau_o=(44, 50))
        ao = p('M-52,-84 Q0,-72 52,-84 L70,-6 C40,4 -40,4 -70,-6Z', AO, 3.6) + n_('M-26,-70 L-34,-6 M24,-70 L32,-6 M0,-68 L0,-2', 3, '#C2C4C2') + p('M-50,-96 Q0,-84 50,-96 L52,-80 Q0,-68 -52,-80Z', '#B8BCC0', 3.4) + n_('M-24,-160 L2,-120 L28,-160', 4, '#C2C4C2')
        return G.dat(x, y, k, d.nguoi(DA, AO, AO, '#5A5E66', dau, ao=AO, them=ao, to_tay=1.05))
    return con(-72, -92, .82) + con(62, 0, .96)


def quy_cuu():
    """1118: "quái ô hơn trượng hình thể kỳ dị", hắc khí quấn thân, "hai mắt xanh biếc, trên đầu có một cái mào gà đỏ như máu"."""
    s = chim('06', '#3E414E', '#24262F', '#5E6272', '#3FD0A8', '#5A5048', chan='#5A5048', mao=False, them=G.dat(0, -201, 1, mao_do('#C8202A')))
    khi = nhoe(ma('qc'), G.p('M-190,-60 C-210,-170 -140,-300 -20,-340 C70,-350 170,-280 196,-160 C200,-90 150,-30 60,-10 C-40,10 -150,0 -190,-60Z', '#2A2630', 0), .42, 16)
    return khi + sang_vien(bo_bong(s), '#17181F')


def ma_sung_de():
    """1160: ma vật cao bốn năm trượng, "lân phiến hình đồng tiền, đỉnh đầu có một đôi nhuyễn dương tiêm giác, một cái đuôi dài màu xanh" sau lưng. Da nâu vàng tự chọn."""
    DA, DM = '#B8925A', '#7A5A2E'
    than_ = 'M-44,-164 C-58,-134 -54,-94 -52,-62 C-30,-54 30,-54 52,-62 C54,-94 58,-134 44,-164Z'
    tien = ''.join(e(x, y, 8, 8, '#D8B26A', 2.4) + p(f'M{x - 2.6},{y - 2.6} h5.2 v5.2 h-5.2Z', DM, 0) for i, y in enumerate(range(-150, -58, 18)) for x in range(-45 + (10 if i % 2 else 0), 52, 20))
    sung = d.doi_(G.p('M22,-84 C28,-124 62,-146 96,-128 C122,-112 118,-76 96,-68 C104,-88 96,-104 80,-106 C62,-106 56,-86 54,-64Z', '#D9CDB4', VD) + G.n_('M36,-106 L56,-90 M62,-128 L68,-106 M92,-126 L86,-106 M112,-102 L98,-94', 3.6, '#8A7A5A'))
    duoi = thuon((20, -56), [(70, -20, 130, -20, 150, -60), (164, -94, 150, -130, 172, -152)], 26, '#3E9A62', 3.6, .1)
    return G.dat(-8, 0, 1.04, d.nguoi(DA, DA, DA, DM, dau_quy(DA, '#4AE07A', sung=sung, tai=False), ao=DA, vuot='#2E2620', to_tay=1.15, sau=duoi, them=G.cat(ma('sd'), than_, tien, 3.6)))


def ma_bon_mat():
    """1160: ma vật đỏ như máu, "hai tay hai chân chớp chớp ngân quang giống như làm từ bạc", "cái đầu hình tam giác dữ tợn, trên đó có sẵn bốn con mắt xanh biếc"; giống con nhím nên có gai trên lưng."""
    DA, BC = '#C2282E', '#C6CED8'
    gai = ''.join(G.dat(0, -128, 1, p(f'M-9,0 L0,-{h} L9,0Z', '#7E1418', 3), a) for a, h in ((-112, 84), (-94, 100), (-76, 108), (-58, 116), (58, 116), (76, 108), (94, 100), (112, 84)))
    D_ = 'M-104,-74 C-60,-104 60,-104 104,-74 C96,-20 40,64 0,92 C-40,64 -96,-20 -104,-74Z'
    m = p(D_, DA, VD) + d.doi_(p('M14,-14 C24,-38 54,-44 68,-32 C62,-8 34,2 14,-14Z', '#3FD8A8', 4) + e(41, -22, 4.6, 9, '#17191F', 0) + p('M20,-52 C28,-68 52,-74 64,-64 C58,-48 36,-42 20,-52Z', '#3FD8A8', 3.6) + e(43, -58, 3.6, 6.4, '#17191F', 0)) + d.rang(26, 26, 30, '#F4EEDC', n=5)
    return d.nguoi(BC, BC, BC, '#8E98A6', G.dat(0, -196, K_ * 1.06, m), ao=DA, vuot='#6E7886', to_tay=1.15, sau=gai)


DS = [('ác quỷ tóc đỏ', quy_toc_do), ('Ngân Nguyệt lang yêu', ngan_lang), ('ác quỷ trong Âm La Phiên', quy_am_la), ('nhân hình khôi lỗi', nhan_hinh_kl), ('Âm Sát huyết thi', huyet_thi), ('Quỷ Cưu', quy_cuu), ('Song giác ma vật', ma_sung_de), ('ma vật bốn mắt', ma_bon_mat)]
