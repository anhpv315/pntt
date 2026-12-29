"""Lô 4-50 linh thú đợt 4 (thú bốn chân, tôm, vẹt). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-50.md."""
from thu5 import *


def huyet_diem_tom():
    """1492: "đúng là một con tôm lớn toàn thân màu huyết hồng", ngạnh giáp "bóng loáng trong suốt", nửa thân ghé vào đá ngầm. Một mắt mỗi bên."""
    s = tom('#D23A44', '#8E1C2C', '#F8A8A4', '#1A1C20', mot_mat=True)
    bong_ = n_('M-60,-226 C-30,-234 10,-234 34,-228 M54,-214 C68,-212 78,-206 86,-198 M104,-186 C114,-176 120,-168 124,-158', 6, '#FFD6D2')
    return G.dat(8, 8, .98, s + bong_) + nuoc(-48)


def hieu_hinh():
    """1513: linh thú gần tuyệt tích, chỉ tả nội đan giúp "tạm thời đề cao thần thức". Hình suy đoán: thú nhỏ ngồi, tai lớn vểnh nghe, lông tím nhạt, trán sáng."""
    F, S = '#A99CCB', '#F3EEFB'
    tai = d.doi_(p('M22,-40 C28,-84 62,-118 106,-116 C116,-80 98,-36 60,-14Z', F) + p('M40,-44 C48,-74 70,-94 94,-98 C98,-74 86,-46 62,-30Z', '#EAC6D6', 0))
    h = dau_chon(F, S, '#4E7AD8')
    i = h.index('<path d="M0,-') if '<path d="M0,-' in h else 0
    dau = tai + h[i:] + e(0, -34, 8, 8, '#E6F4FF', 2.6) + e(-2, -37, 2.6, 2.6, '#FFFFFF', 0)
    duoi = p('M50,-20 C96,-6 134,-36 128,-86 C126,-108 110,-122 96,-116 C108,-96 98,-72 78,-62Z', F) + p('M128,-86 C126,-108 110,-122 96,-116 C104,-102 104,-92 100,-84 C110,-80 120,-80 128,-86Z', S, 3)
    return G.dat(0, 0, .9, ngoi(F, S, '#75689A', dau, sau=duoi))


def ky_anh():
    """1545: hư ảnh Kỳ lân xanh cỡ nắm tay, đầy lân phiến, hai sừng, thân gió thổi cũng tan. Lân theo mẫu chuẩn, trong mờ, lơ lửng, không bóng đất."""
    s = d.lan('#5FB6C8', '#357E94', '#D6F4F4', '#8FDCE0', '#C2F0EE', '#F0F6EE', '#FFE27A', '#3F93A8', co_lua=False)
    s = G.bo(s, 'cx="14" cy="0" rx="122"')
    return nhoe('kaq', e(8, -164, 132, 122, '#A8ECF0', 0), .6, 16) + f'<g opacity=".78">{G.dat(8, -64, .72, s)}</g>'


def vet_huyet():
    """1558: "đúng là một con vẹt lớn, cả người đầy màu huyết hồng", mắt huyết hồng, tự bạo thành huyết vụ. Mỏ quặp, đuôi dài, huyết vụ mờ sau thân."""
    F, DM, S = '#C8202E', '#7E101E', '#E85A5A'
    dau = p('M-14,-58 C-24,-84 -14,-100 4,-108 C2,-92 10,-86 20,-90 C18,-74 20,-66 14,-56Z', DM, 3.4)
    dau += p('M0,-62 C38,-62 62,-36 62,0 C62,38 36,60 0,60 C-36,60 -62,38 -62,0 C-62,-36 -38,-62 0,-62Z', F)
    dau += d.doi_(e(29, -10, 19, 21, '#F9D9D2', 3) + e(29, -10, 11, 12, '#FF3A30', 2.6) + e(29, -9, 5, 6.5, '#1A0A0C', 0) + e(26, -14, 2.6, 3, '#FFFFFF', 0) + n_('M14,-34 L46,-40', 4.6))
    dau += p('M-19,4 C-14,-10 14,-10 19,4 C22,24 12,40 0,54 C-12,40 -22,24 -19,4Z', '#3A3036') + p('M-10,34 C-6,44 6,44 10,34 C8,48 4,54 0,60 C-4,54 -8,48 -10,34Z', '#6A5A60', 2.6) + e(-6, 4, 2.2, 2.6, '#8A7A80', 0) + e(6, 4, 2.2, 2.6, '#8A7A80', 0)
    vu = nhoe('vhv', ''.join(e(x, y, r, r * .8, '#E0485A', 0) for x, y, r in ((0, -150, 130), (-100, -200, 70), (100, -200, 70), (0, -70, 90))), .36, 18)
    return vu + chim('06', F, DM, S, '#FF3A30', '#4A3A40', dau=dau)


def tam_nhan():
    """1617: Tam nhãn ám thú, cao giai hơn ám thú thường: "con mắt thứ ba có thể thả ra một loại tia sáng quỷ dị"; mắt xám (1620: "hôi sắc"). Dáng ám thú: sói lông đen."""
    return sang_vien(soi('#454152', '#2A2734', '#6A6478', '#C2C6CC', dau_them=mat_thu_ba(0, -205, .78, '#D6DADF')), '#1B1922')


def hai_dau_am():
    """1622: hai ngân mục ám thú dung hợp "thành cự thú hai đầu", lông ngân sắc, mắt bạc, yêu mục thứ ba phun ngân quang. Hai đầu gắn thẳng vai."""
    s = soi_nhieu('#B4BCC8', '#737C8C', '#EDF1F5', '#DCE6F2', [(52, -148, .76, 10), (-36, -148, .86, -7)], mat3='#8FB4E8')
    return G.dat(4, 0, 1, s)


def bon_dau_am():
    """1622-1623: bốn ngân mục ám thú "hợp thành một đầu ngân sắc cự thú bốn đầu", "Đệ tam nhãn của cự thú bốn đầu đang thả ra ngân tuyến"."""
    s = soi_nhieu('#A4AEBE', '#5E6880', '#E6ECF4', '#DCE6F2', [(-106, -122, .6, -14), (112, -140, .6, 13), (50, -178, .66, 6), (-36, -164, .74, -4)], mat3='#8FB4E8')
    return G.dat(4, 0, 1.02, s)


def sau_canh():
    """1676: "con quái thú sáu cánh", đồng tử xanh biếc, bạch quang (phiếu). Thú lông trắng, ba cặp cánh lông vũ mọc từ lưng, quầng trắng mờ."""
    F, DM, S = '#F1F3F6', '#B9C3D0', '#FFFFFF'
    cv = lambda: canh_vu(('#FFFFFF', '#E6ECF3', '#CBD6E2', '#A9B8C8'), '#FFFFFF')
    trai = canh_o(cv(), -50, -176, .8, True, -34) + canh_o(cv(), -58, -96, .66, True, 34) + canh_o(cv(), -58, -140, .86, True, 0)
    phai = canh_o(cv(), 50, -176, .8, goc=-34) + canh_o(cv(), 58, -96, .66, goc=34) + canh_o(cv(), 58, -140, .86, goc=0)
    s = duoi_cut(G.bo(thu_goc((F, DM, S), '#2FB8A8'), 'M-11,-232'))
    s = s.replace('<path d="M-40,-128', trai + '<path d="M-40,-128', 1).replace(d.DAU01, phai + d.DAU01, 1)
    return nhoe('scq', e(0, -160, 180, 150, '#FFFFFF', 0), .75, 18) + G.dat(16, 0, .94, d.T(s))


def le_hong():
    """1697: "hình thể giống như tuấn mã nhưng toàn thân dày đặc lân phiến đỏ ngầu", ba đầu: một đầu "có một cái sừng", "đầu hổ màu đen", "lam sắc sư thủ"."""
    F, DM, S = '#C43A34', '#7C1C20', '#E88A78'
    ngua_ = dau_ngua(F, S, DM, '#FFD23A') + sung_giua('#F0E2C0', '#A8946A', 74, 11, -56)
    ho = thu_goc(('#3A3C46', '#22242C', '#8E909C'), '#FFD23A')
    ho = G.bo(ho, 'M-11,-232')
    ho = sang_vien(ho[ho.index(d.DAU01) + len(d.DAU01):ho.rindex('</g></g>')], '#17181D') + n_('M-16,-214 L16,-214 M-12,-204 L12,-204 M-16,-194 L16,-194 M0,-214 V-194', 4.4, '#B8BAC6') + d.doi_(p('M84,-174 L58,-168 L84,-160Z M86,-150 L62,-147 L82,-138Z', '#8E909C', 0))
    su = su_tu(('#4E8CD0', '#2C5A94', '#D2E4F6'), '#2A62A8', '#173E72', '#FFD23A')
    su = su[su.index(d.DAU01) + len(d.DAU01):su.rindex('</g></g>')]
    dat = lambda x, y, k, h, g: G.dat(x, y, 1, G.dat(0, 160 * k, k, h), g)
    s = thu((F, DM, S), '', 'lh50', vay='#8E2224', guoc='#3A2A2A', bo_nguc=True, sau_than=duoi_ngua('#5A1418', '#A83A3A'))
    s = duoi_cut(s, 'C144,-170 144,-166 140,-164C132,-166 126,-167 118,-168')
    i = s.rindex('</g></g>') if '</g></g>' in s else s.rindex('</g>')
    return G.dat(-6, 0, .98, s[:i] + dat(-84, -150, .66, ho, -10) + dat(90, -158, .62, su, 10) + G.dat(0, -190, .92, ngua_) + s[i:])


def lam_lang():
    """1727: "cốt giáp vệ sĩ cưỡi lam sắc cự lang, đang lượn vòng trên không trung"; 1732 gọi Lam sắc Phi lang. Sói lam có yên, đang bay nên không bóng đất; truyện không tả cánh nên không vẽ."""
    s = yen(soi('#4A86CC', '#28548E', '#D6E8F8', '#FFD23A'), '#3A3E4C', '#B8C0CC')
    return G.dat(0, -46, 1.04, G.bo(s, 'cx="14" cy="0" rx="122"'))


DS = [('Huyết diễm tôm', huyet_diem_tom), ('Hiếu Hình thú', hieu_hinh), ('Kỳ ảnh', ky_anh), ('con vẹt huyết hồng', vet_huyet), ('Tam nhãn ám thú', tam_nhan), ('cự thú hai đầu', hai_dau_am),
      ('cự thú bốn đầu', bon_dau_am), ('quái thú sáu cánh', sau_canh), ('Lê Hống', le_hong), ('Lam sắc cự lang', lam_lang)]
