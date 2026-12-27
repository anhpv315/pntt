"""Lô 4-32: hổ khôi lỗi, quỷ vật Hư Thiên điện, thú chỉ có tên."""
from thu7 import *


def kl_ho_lon():
    """226: "khôi lỗi hổ khổng lồ" cao năm sáu trượng, có cửa bí mật trên đầu để đặt linh thạch. Đồng sỉn theo mẫu khôi lỗi; không vẽ Hoàng Long ngồi trên đầu, không vẽ quang trụ."""
    b = d.DONG
    s = kl_ho(b)
    return G.dat(0, 0, 1.12, s)


def vi_ngo():
    """430: quỷ hiếm, "trên đầu có sừng, mười ngón tay sắc nhọn", đi thành đám bảy tám con. Da xám (DB: ảnh xám), hai sừng tự chọn."""
    DA = '#8A8E9C'
    return d.nguoi(DA, DA, '#4A4C5A', DA, dau_quy(DA, '#E8E04A', sung=hai_sung('#3A3C48', '#6E7280'), toc=None), vuot='#1E2028', ao=DA, to_tay=1.1, them=p('M-54,-88 Q0,-76 54,-88 L62,-46 L44,-54 L30,-38 L12,-52 L-4,-36 L-22,-52 L-38,-38 L-62,-46Z', '#4A4C5A', 3.6))


def ho_ba_dau():
    """431: "yêu hổ ba đầu", đứng, "đôi tay khổng lồ đầy lông lá" chụp cự kiếm, miệng phun hắc vụ. Ba đầu gắn thẳng vào vai, hắc vụ ở miệng đầu giữa."""
    F, DM, S = '#D98A34', '#8E5420', '#F6E2B4'
    dau = lambda: dau01((F, DM, S), '#F0E04A') + vien_ho()
    ba = G.dat(-82, 8, .62, dau(), -14) + G.dat(82, 8, .62, dau(), 14) + G.dat(0, -4, .84, dau())
    vu = nhoe(ma('hv'), G.p('M-9,-182 C-26,-168 -34,-150 -26,-134 C-14,-140 -4,-130 6,-136 C18,-130 28,-140 30,-150 C28,-166 20,-176 9,-182Z', '#1E1A20', 0), .8, 3.5)
    van = d.doi_(n_('M52,-132 L36,-124 M54,-112 L38,-106 M50,-92 L36,-88', 6, '#3A2616'))
    return vuon_dau(F, S, S, ba, y_dau=-216, them=van) + vu


def cau_hon():
    """434: "cả một đoàn Câu Hồn Phi Linh" trong quỷ vụ, chỉ có tên. Quỷ hồn bay thành đàn, xanh xám nhạt (tự chọn), không bóng đất."""
    return hon_ma('ch', '#9FB4BE', '#5E7480', '#7DF0E0', 72, -58, .8, -1) + hon_ma('ch', '#B9CBD2', '#6E8490', '#7DF0E0', -74, -128, .76) + hon_ma('ch', '#D3E0E4', '#7E94A0', '#7DF0E0', -20, 30, .96)


def kl_lang_thu():
    """462: khôi lỗi vỡ ra khối bạc, "kim sắc lang thủ" và lưỡi đao đen thui. Thân đồng ngả bạc, đầu sói vàng đồng sỉn, cầm đao đen."""
    b, g = BAC, d.DONG
    h = dau01((g['sang'], g['dam'], g['vien']), d.NEON, True)
    tam = G.dat(0, 167, 1, G.p('M-15,-230 L15,-230 L12,-206 L0,-194 L-12,-206Z', g['vien'], 3) + d.cham_neon(0, -214, 4.2))
    s = d.nguoi(b['sang'], b['sang'], b['vua'], b['dam'], G.dat(0, -222, .82, d.mat_neon(h) + tam), b['vua'], b['dam'], cam=d.dao_dai('#2E3038', g['vien']), nam=16)
    k = d.doi_(G.n_('M11,-37 L43,-37 M11,-28 L42,-28', 2.8, b['sam']) + d.cham_neon(68, -153, 3.8) + d.cham_neon(27, -32.5, 3)) + G.p('M0,-141 L12,-131 L8,-116 L-8,-116 L-12,-131Z', b['vien'], 3) + d.cham_neon(0, -127, 4.4)
    return s.replace(f'<g transform="translate(0,-222)', k + '<g transform="translate(0,-222)', 1)


def thi_nhen():
    """477: xác Huyết Ngọc Tri Thù Huyền Cốt luyện thành yêu thi, "năng lực của nó so với lúc sống yếu hơn một ít"; lục quang (DB). Nhện trắng ngả xanh xám, mắt lục đục, vết khâu."""
    return nhen('#C3CFC0', '#8FA08E', '#5CD87A', '#D8D2B8', dau=d.vet_khau(30, -196, .8, 40, '#3E5644'))


def toan_nghe():
    """532: yêu thú vương tộc Vạn trượng hải, truyện không tả hình. Toan nghê là loài sư tử trong thần thoại: thân lam xám, bờm lam sẫm (tự chọn)."""
    F, DM, S = '#7FA8B8', '#4A7286', '#E4F0F0'
    s = su_tu((F, DM, S), '#2F5E7E', '#1E3E58', '#F2C23A')
    return G.dat(0, 0, 1.04, d.T(s))


def la_ma():
    """569: ma thú trong truyền thuyết, ẩn dưới đáy biển, "có thể thôn phệ nhật nguyệt". Truyện không tả hình: kình ma tím đen miệng khổng lồ (suy đoán)."""
    m = 'M-138,-128 C-116,-146 -20,-146 4,-128 C4,-84 -28,-58 -67,-58 C-106,-58 -138,-84 -138,-128Z'
    rang = ''.join(p(f'M{x - 9},-148 L{x},-108 L{x + 9},-148Z', '#EDE6D2', 2.2) for x in range(-122, 0, 19)) + ''.join(p(f'M{x - 9},-50 L{x},-84 L{x + 9},-50Z', '#EDE6D2', 2.2) for x in range(-103, -20, 19))
    mt = M_('#E83A4A', .95, -66, -176)
    return G.dat(-14, -18, .94, sang_vien(ca_voi('#4A4260', '#8A7E9C', '#2E283E', ma('lm'), mt + G.cat(ma('lm'), m, p(m, '#180E1C', 0) + rang, 4)), '#1C1826'))


def thiet_boi():
    """632: thánh thú trấn tộc Phó Gia, chỉ có tên. "Thiết Bối" là lưng sắt: thú to nâu xám, lưng phủ phiến sắt (suy từ tên)."""
    F, DM, S = '#8E7660', '#5E4C3C', '#DCCDB4'
    s = thu((F, DM, S), dau_gau(F, S, '#F2B83A'), 'tb4', k_dau=1.04, y_dau=-172, duoi='')
    sat = p('M40,-240 L200,-240 L200,-122 C176,-108 150,-104 124,-108 C96,-104 66,-108 40,-122Z', '#6E7683', 0) + n_('M40,-122 C66,-108 96,-104 124,-108 C150,-104 176,-108 200,-122', 5, '#A6AEBA') + n_('M66,-240 C72,-190 72,-150 68,-112 M96,-240 C102,-190 102,-150 98,-106 M126,-240 C130,-190 130,-150 126,-108', 3.4, '#3A3F4A') + ''.join(e(x, y, 3.6, 3.6, '#C6CCD4', 2) for x, y in ((82, -128), (112, -126), (84, -160), (114, -160)))
    return G.dat(0, 0, 1.06, tren_minh(s, sat))


DS = [('khôi lỗi hổ khổng lồ', kl_ho_lon), ('Vĩ Ngô', vi_ngo), ('yêu hổ ba đầu', ho_ba_dau), ('Câu Hồn Phi Linh', cau_hon), ('khôi lỗi lang thủ', kl_lang_thu), ('yêu thi Tri Thù', thi_nhen), ('Toan Nghê Thú', toan_nghe), ('La Ma thú', la_ma), ('Thiết Bối thánh thú', thiet_boi)]
