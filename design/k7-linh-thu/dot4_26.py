"""Lô 4-26 linh thú đợt 4 (chim, dơi, phượng). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-26.md."""
import hoa_van_co as HV
from thu4 import *

NGU = ('#E0584A', '#F0A83A', '#F2DA5A', '#5DB86A', '#4A9AD8')


def quang_ngu(ma, y, r):
    """Ngũ sắc linh quang: quầng năm màu nhạt, nhòe, đồng tâm sau thân."""
    return nhoe(ma, ''.join(e(0, y, r * k, r * k * .92, c, 0) for c, k in zip(NGU + ('#F7F3E6',), (.98, .86, .74, .62, .5, .36))), .5, 9)


def anh_duong():
    """1579: Anh Đường hiện "ma ưng màu đen dài hơn một trượng". Ưng đen, mắt đỏ, mỏ xám sẫm (tự chọn)."""
    s = chim('06', '#3A3C48', '#22242C', '#5A5E6E', '#E8402E', '#E0A83A', ung=True, mao=False, vuot='#1C1E24')
    return G.dat(0, -12, 1.06, sang_vien(s, '#7C8294'))


def tu_dieu():
    """1613: "tử sắc đại điểu", to không kém cự viên. Chim lớn lông tím."""
    return G.dat(0, -12, 1.1, chim('06', '#8A5CC0', '#553088', '#D9C4F0', '#F2D24A', '#E8B04A', vuot='#3A2E4A', mao='#B48AE0'))


def phong_nhan():
    """1627: đàn quái điểu "miệng phun ra phong nhận". Chim xám lục (tự chọn), há mỏ phun ba lưỡi gió cong lớn dần."""
    F, D_ = '#7E9A8E', '#4A6258'
    dau = dau_chim('06', F, D_, '#F2C23A', '#D8A040')
    dau = G.bo(dau, 'M-13,-186', 'M-10,-180') + p('M-13,18 L13,18 L9,40 Q0,46 -9,40Z', '#4A1210', 2.4) + p('M-15,24 C-10,40 10,40 15,24 C12,52 4,58 0,60 C-4,58 -12,52 -15,24Z', '#B8842E') + p('M-18,14 C-8,2 8,2 18,14 C14,24 5,30 0,36 C-5,30 -14,24 -18,14Z', '#D8A040')
    s = chim('06', F, D_, '#DCE6DC', '#F2C23A', '#D8A040', dau=dau, vuot='#33403A')
    luoi = lambda y, w: G.p(f'M{-w},{y - w * .34:.0f} C{-w * .5:.0f},{y + w * .34:.0f} {w * .5:.0f},{y + w * .34:.0f} {w},{y - w * .34:.0f} C{w * .5:.0f},{y + w * .06:.0f} {-w * .5:.0f},{y + w * .06:.0f} {-w},{y - w * .34:.0f}Z', '#E9FBF6', 2.6).replace('#2A2E33', '#5FAE9C')
    return G.dat(0, -22, 1.04, s + luoi(-118, 26) + luoi(-88, 40) + luoi(-52, 56))


def tieu_dieu():
    """1631: "tiểu thú trông như mang sí tiểu điêu, ngoài thân phóng ra ngũ sắc quang mang". Chồn nhỏ nâu vàng (tự chọn) có cánh, ngũ sắc quang nhạt."""
    s = thu_canh(('#B98A56', '#80592F', '#F4E2C0'), dau_chon('#B98A56', '#F4E2C0', '#4AA0D8'), ['#FFFDF6', '#F6EEDC', '#EADDC2', '#D9C8A4'], '#C0A878', 'mst', k_canh=.94, k_dau=1.0, vai=dict(goc=4, x=60, y=-110))
    return quang_ngu('mstq', -150, 210) + G.dat(0, 0, .96, s)


def tieu_dieu_ngu_sac():
    """1659: tiểu điểu tỏa "ngũ sắc linh quang". Chim nhỏ khung 07, thân trắng ngà, cánh và đuôi ngũ sắc (tự chọn cách chia màu)."""
    s = chim('07', '#F6F0DC', '#4A9AD8', '#FFFFFF', '#E0584A', '#F0A83A', canh='#5DB86A', mao='#E0584A')
    return quang_ngu('tdn', -140, 200) + G.dat(0, 0, .92, s)


def hac_phuong():
    """1718, 1733: Hắc Phượng Tộc, hiện hình phượng đen. Phượng lông đen ánh tím, lông đuôi và mào xám tím."""
    return sang_vien(phuong('#3A3A48', '#7A7690', '#5A5078', '#8A7CB4', '#F2C23A', '#B8A070', canh='#33333F', canh2='#5E587A', nguc='#4C4A5E'), '#8A88A0')


def huyet_diem_ung():
    """1753: Huyết Diễm Ưng, man hoang cổ thú huyết thuộc tính, trưởng thành cánh hơn mười trượng. Ưng đỏ máu, một ngọn huyết diễm phía sau, hoa văn cổ nhỏ ở cánh."""
    s = chim('06', '#A81E26', '#5E0C14', '#E0685A', '#F6D24A', '#E0A83A', ung=True, mao=False, vuot='#2A1A1E', chan='#B8862E')
    hv = d.doi_(G.dat(66, -146, .5, HV.moc_s(), 60))
    return aura_ngon('hdu', 0, 6, 1.18, .98, '#F0424A', '#FF9A8A') + G.dat(0, -8, 1.04, s + hv)


def thien_bang():
    """1777: Thiên Bằng chân linh. Đại bàng lớn lông nâu vàng, cánh ngoài vàng kim (tự chọn, theo truyền thuyết cánh vàng)."""
    return G.dat(0, -10, 1.12, chim('06', '#9A6A34', '#6A421C', '#F2DDB0', '#F2B62E', '#E8B03A', ung=True, mao=False, canh='#E2AC3E', canh2='#F6D88A', vuot='#3A2A20'))


def yeu_cam_qua():
    """1782: "yêu cầm màu đen có hình thể trông khá giống một loài quạ lớn". Quạ đen đậu."""
    s = chim('07', '#383A44', '#20222A', '#4E525F', '#D8402E', '#6A6E7A', mao=False, vuot=None)
    return G.dat(0, 0, 1.08, sang_vien(s, '#7E8496'))


def loi_van_ung():
    """1783: Lôi Vân Ưng, chỉ nhắc tên. Ưng xám lam, tia sét trên cánh, mây dưới chân (theo tên)."""
    s = chim('06', '#6E84A4', '#40526E', '#DCE6F2', '#F2D24A', '#E8B83A', ung=True, mao=False, vuot='#2E3646')
    set_ = d.doi_(tia_set(((112, -170, .36, -20),)))
    return G.dat(0, -34, 1.02, s + set_) + may(-58, -14, .8, '#E6ECF4', '#A9B8CC') + may(56, -8, .86, '#F4F7FB', '#A9B8CC')


def quai_cam():
    """1786: Quái Cầm "hai đầu tám cánh, hình dáng nửa thân trên như người, nửa thân dưới như chim"; một đầu chim lôi thú, một đầu Ngư điếm chủ; sáu cánh lôi thú và hai cánh ngũ sắc Khổng Tước, lông trắng bạc."""
    T, N = '#F2F5FA', '#AEBCCE'
    w = lambda F, N_, g, k, y: d.doi_(f'<g transform="translate(0,{y}) rotate({g} 30 -140) translate(30,-140) scale({k}) translate(-30,140)">' + p(CANH06, F) + n_('M124,-206 C130,-214 137,-224 141,-234 M116,-166 C130,-170 142,-178 150,-187 M104,-126 C120,-128 134,-134 143,-143', 3, N_) + '</g>')
    ngu = w('#3FA088', '#1C5575', -16, 1.06, -30)
    mat_l = d.doi_(''.join(G.dat(x, y, 1, e(0, 0, 9, 11, a, 2.6) + e(0, 1, 4.4, 5.6, b_, 0), 30) for x, y, a, b_ in ((96, -262, '#F2C23A', '#2E86AB'), (122, -290, '#E0584A', '#F2DA5A'), (118, -246, '#F0A83A', '#7A4AB8'))))
    canh = ngu + mat_l + w(T, N, 6, 1.06, -4) + w('#E6ECF4', N, 34, 1.0, 10) + w(T, N, 62, .9, 20)
    duoi = ''.join(G.dat(0, -72, 1, e(0, 30, 11, 34, N), g) for g in (-24, 24, 0))
    chan = d.doi_(chan_giua(24, '#E2A448'))
    than = e(0, -92, 46, 48, T) + n_('M-20,-92 A10,10 0 0 0 0,-92 A10,10 0 0 0 20,-92 M-10,-70 A10,10 0 0 0 10,-70', 3, N)
    nguoi_ = p('M-52,-196 C-40,-210 40,-210 52,-196 C54,-168 42,-142 38,-118 C24,-106 -24,-106 -38,-118 C-42,-142 -54,-168 -52,-196Z', '#E8CDB0') + n_('M-26,-172 Q-12,-162 0,-170 Q12,-162 26,-172 M0,-168 V-130', 3, '#A9835E')
    tay = d.doi_(d.ong('M46,-190 C66,-176 66,-152 46,-140', 15, '#E8CDB0') + e(42, -138, 10, 9, '#E8CDB0', 3.2))
    dau = G.dat(-34, -216, .76, dau_chim('06', T, N, '#4FA8F0', '#E2A448'), -12) + G.dat(36, -218, 1, dau_k6('Ngư điếm chủ', 0, 0, 44, manh=True), 9)
    return G.dat(0, -10, .96, d.T(canh + duoi + chan + than + nguoi_ + tay + dau))


def ma_doi():
    """1808: Ma Dơi dài hơn trượng, "lông cũng đỏ tươi như máu, trên đầu nhô ra một sừng đen nhánh", há mồm gào sóng âm."""
    sung = p('M-10,-240 C-9,-266 -3,-288 4,-302 C10,-284 12,-262 10,-240 Q0,-233 -10,-240Z', '#2A2C34', 3.4) + n_('M-2,-252 L2,-282', 2.6, '#7E8496')
    return G.dat(0, -6, 1.0, doi_bay('#C8202A', '#8E1620', '#4E0A12', '#F6D84A', TAI='#F08A80', bung='#E04A48', nanh=1.3, dau_them=sung))


DS = [('Anh Đường', anh_duong), ('cự điểu tử sắc', tu_dieu), ('quái điểu phong nhận', phong_nhan), ('tiểu thú mang sí', tieu_dieu), ('tiểu điểu ngũ sắc', tieu_dieu_ngu_sac), ('Hắc Phượng Tộc', hac_phuong), ('Huyết Diễm Ưng', huyet_diem_ung),
      ('Thiên Bằng', thien_bang), ('yêu cầm giống quạ', yeu_cam_qua), ('Lôi Vân Ưng', loi_van_ung), ('Quái Cầm', quai_cam), ('Ma Dơi', ma_doi)]
