"""Lô 4-27 linh thú đợt 4 (chim, dơi, ma thú Ma giới). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-27.md."""
from thu4 import *


def bach_ung():
    """1811: mấy nghìn "con ưng khổng lồ màu trắng", "huy động một đôi cương trảo, ngân hồ quấn quanh". Ưng trắng, vuốt thép, tia điện bạc trên chân."""
    s = chim('06', '#F6F8FB', '#A9B6C6', '#FFFFFF', '#F2B62E', '#E8B03A', ung=True, mao=False, chan='#8E98A6', vuot='#5E6878')
    set_ = d.doi_(tia_set(((30, -26, .46, -16), (47, -2, .3, 30)), '#FFFFFF', '#7E93B8'))
    return G.dat(0, -14, 1.08, s + set_)


def hac_den():
    """1819: cự hạc của Lực tôn giả, "con cự hạc đen thui, thân dài cỡ mười trượng", hai cánh "huyễn hóa thành bốn cánh màu đen". Hạc đen bốn cánh, mào đỏ."""
    s = hac_bay(than='#3E404C', chot='#22242C', mao='#C8322E', dam='#1E2028', chan='#8A8C98', mo='#C9B27A', mat='#F2C23A')
    return G.dat(0, -18, .98, sang_vien(canh_sau('#33353F', '#1E2028', .98, 32, 6) + s, '#848A9C'))


def tien_diem():
    """1842: tiên diễm cự điểu, siêu cấp ma thú, hơn ba mươi con ("tiên diễm" là màu lông rực rỡ). Chim lớn lông năm màu, vuốt sẫm."""
    return G.dat(0, -10, 1.1, chim_ngu('#C8407A', '#6E2A8A', '#FFE2A0', '#F6E04A', '#F0A83A', '#7ACBB0', mao='#4A7AD0', vuot='#3A2A40'))


def bao_viem():
    """1871: ba con "hỏa điểu rực lửa", "có một tia hỏa phượng huyết mạch bạo viêm điểu". Chim lửa đỏ sẫm, đuôi mào dáng phượng, một ngọn lửa mờ phía sau."""
    return aura_ngon('bvd', 0, 4, 1.16, .98, '#FF6A3A', '#FFC05A') + phuong('#B8301C', '#6A140C', '#E0581E', '#FFB03A', '#FFE27A', '#3A2420', canh='#A02818', canh2='#F07A2A', nguc='#E0581E')


def ma_cam():
    """1926: "ma cầm có khuôn mặt mỹ nữ, ma cầm này toàn thân xanh biếc, lưng sinh bốn cánh", miệng phát âm chói tai. Đầu người lấy từ nhân vật k6, tóc xanh sẫm."""
    than, _ = d.tach_dau('06', {'#A9BBCD': '#2E9C8E', '#6F849B': '#17665E', '#EDF2F7': '#A6E0D0', '#E2A448': '#E0B04A'})
    dau = dau_k6(NU, 0, -216, 54, toc='#17665E')
    return G.dat(0, -10, 1.04, d.T(canh_sau('#27877B', '#17665E', 1.0, 32, 4) + than + d.vuot_liem('#1E4A46') + dau))


def ngan_thu():
    """1953-1954: "ma thú cao lớn màu bạc", "cả người cứng" như pháp bảo, vây công hai Ma tộc. Thú khung 01 màu bạc, vảy bạc (tự chọn vì thân cứng), mắt lam."""
    s = thu_goc(('#C3CCD8', '#7F8B9C', '#EEF2F7'), '#4FA8F0')
    return G.dat(0, 0, 1.06, d.vay_than('ngth', s, '#97A4B6'))


def thiet_nha():
    """1955: Thiết Nha Thú, loài đáng sợ ở thảo nguyên Ma giới, đi thành thú triều. Lông vàng đất như cỏ khô (tự chọn), răng sắt lớn (theo tên)."""
    s = G.bo(thu_goc(('#A08A5C', '#6A5836', '#D9CAA0'), '#E8503A'), 'M-11,-232', 'M9,-117', 'M0,-131', 'cy="-128"', 'cy="-124"')
    i = s.rindex('</g></g>')
    T_ = '#8E99A8'
    nanh = p('M-32,-122 Q0,-130 32,-122 Q28,-96 0,-94 Q-28,-96 -32,-122Z', '#2A0E14', 3) + d.doi_(p('M12,-124 C12,-108 16,-92 22,-78 C28,-92 30,-108 29,-122Z', T_, 2.8) + n_('M19,-116 L21,-94', 2.2, '#DCE3EB') + p('M1,-125 L6,-110 L11,-125Z', T_, 2)) + d.doi_(p('M4,-95 L9,-108 L14,-96Z', T_, 2))
    return d.T(s[:i] + nanh + s[i:])


def cuu_dien():
    """1972: "một đám cưu diện quái điểu lông đỏ thẫm" kêu oa oa đuổi theo. Cưu là chim cu, bồ câu: chim đỏ thẫm, đầu chim cưu có gốc mỏ trắng phồng, cườm cổ."""
    F, D_ = '#A8262A', '#5E1216'
    dau = dau_chim('06', F, D_, '#F6C23A', '#5A4A4E', mao=False) + d.doi_(e(6, 11, 8, 6.5, '#F2E6DC', 2.8))
    s = chim('06', F, D_, '#D8605A', '#F6C23A', '#5A4A4E', chan='#8A4A40', vuot='#2E1A1E', dau=dau)
    cuom = ''.join(e(x, y, 4, 4, '#F6D8C0', 0) for x, y in ((-20, -131), (-7, -127), (7, -127), (20, -131), (-25, -124), (-9, -118), (9, -118), (25, -124)))
    return G.dat(0, -12, 1.04, s + cuom)


def huyet_tuyen():
    """1974-1975: đàn dơi "hai cánh đỏ như máu", mỗi con lớn nửa trượng, thân phủ ma văn; "há miệng phun ra lục diễm". Thân đen tím, cánh đỏ, văn đỏ trên thân, lửa lục phả xuống."""
    van = n_('M-22,-136 L-8,-126 L0,-140 L8,-126 L22,-136 M-20,-108 L-7,-98 L0,-110 L7,-98 L20,-108', 3.6, '#D8303A')
    s = doi_bay('#3E3238', '#C8202A', '#5A0C14', '#A8F05A', TAI='#A83A40', bung='#54444C', them=van)
    return G.dat(0, -12, 1.02, s + luong_lua('htl', -160, 120, 34, '#4FD06A', '#D8FFB0'))


def cu_buc_dau_linh():
    """1975: con dơi ma cực lớn, "trên đầu còn có một cặp quái sừng màu tím nhạt, điện quang thấp thoáng"; sừng phóng "ngân sắc hồ quang". Cánh đỏ như đồng loại."""
    sung = d.doi_(p('M8,-240 C6,-262 12,-284 28,-304 C28,-284 30,-262 26,-238 Q17,-232 8,-240Z', '#C3A6E6', 3.4) + n_('M10,-254 Q18,-250 27,-254 M12,-270 Q20,-266 28,-270', 2.6, '#8A6AB8'))
    set_ = tia_set(((0, -290, .44, 84),), '#FFFFFF', '#8A93B0')
    s = doi_bay('#4A2A34', '#B01C28', '#4E0A12', '#F2D24A', TAI='#A83A40', bung='#64404A', nanh=1.4)
    return G.dat(0, -8, 1.08, s + sung + set_)


def that_tuc():
    """2030: Thất Túc Chân Ô, chân linh, chỉ nhắc yêu đan của nó. Quạ đen bảy chân (theo tên), mắt vàng."""
    s = chim('06', '#3A3B47', '#20222B', '#565A6A', '#F2C23A', '#8A8F9E', mao=False)
    s = G.bo(s, 'M24,-56 L24,-8')
    c = lambda x, g, m, y=0: chan_giua(x, m, goc=g, y=y)
    sau_ = ''.join(c(x, g, '#6A6E7C', -10) for x, g in ((-44, 26), (-15, 9), (15, -9), (44, -26)))
    truoc = ''.join(c(x, g, '#A8ADBA', 0) for x, g in ((-31, 14), (0, 0), (31, -14)))
    i = s.index('<ellipse cx="0" cy="-108"')
    return G.dat(0, -8, 1.06, sang_vien(s[:i] + sau_ + truoc + s[i:], '#7F8698'))


def nhiep_linh():
    """2070: Nhiếp Linh Điêu của Lam Bộc Thánh Tổ, "một con chim nhỏ toàn thân trắng như tuyết", mũi mấp máy đánh hơi. Chim nhỏ trắng, lỗ mũi rõ trên mỏ."""
    s = chim('06', '#FBFCFE', '#BECADA', '#FFFFFF', '#5AB0E0', '#F0A85A', mao='#E4ECF5')
    return G.dat(0, -34, .84, s + d.doi_(e(5.5, -181, 2.2, 2.8, '#2A2E33', 0)))


NU = 'Bạch Mộng Hinh'
DS = [('Bạch ưng', bach_ung), ('cự hạc đen', hac_den), ('tiên diễm cự điểu', tien_diem), ('bạo viêm điểu', bao_viem), ('ma cầm mặt mỹ nữ', ma_cam), ('ngân thú', ngan_thu), ('Thiết Nha Thú', thiet_nha),
      ('Quái điểu cưu diện', cuu_dien), ('Huyết Tuyến dơi ma', huyet_tuyen), ('cự bức đầu lĩnh', cu_buc_dau_linh), ('Thất Túc Chân Ô', that_tuc), ('Nhiếp Linh Điêu', nhiep_linh)]
