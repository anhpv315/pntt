"""Đợt 2, 3 linh thú trên 25 khung mới (B6, B7). Chạy `python3 -B dot2.py [lô]` -> dot2-<lô>.svg/png.
Mỗi con = khung đổi màu (bảng map hex cũ->mới) + lớp chi tiết riêng (sừng, cánh, mắt, aura) theo mô tả DB."""
import re
import subprocess
import sys

import khung as K
import ve_lua_chon as t
from khung import dat, bong
from net import NET, But

R = t.D / 'mau-user' / 'khung-roi'
VIEN = '#2A2E33'


def khung(ma, mau=None, tren='', duoi='', k=1):
    """Lấy thân khung user chốt, đổi màu tô (không đổi viền), chèn lớp dưới/trên."""
    f = next(R.glob(f'{ma}-*.svg'))
    x = f.read_text(encoding='utf8')
    i = x.index('>', x.index('<g id="khung-')) + 1
    body = x[i:x.rindex('</g></g></svg>')]
    for a, b_ in (mau or {}).items():
        body = body.replace(f'fill="{a}"', f'fill="{b_}"')
    return lambda: f'<g transform="scale({.96 * k})">{duoi}{body}{tren}</g>'


B = But('d2', VIEN, NET)
p, e, n_ = B.p, B.e, B.n_


def sung(x, y, h=40, w=10, f='#EDE6D2', r=0):
    return dat(x, y, 1, p(f'M{-w} 0Q{-w * .4:.0f} {-h * .6:.0f} 0 {-h}Q{w * .4:.0f} {-h * .6:.0f} {w} 0Z', f, 3.2), r)


def lua(x, y, k=1, f='#F2662B', g='#FFD05A', r=0):
    s = p('M0 0C-22-8-20-34-6-50C-8-34 2-30 6-44C20-26 24-8 0 0Z', f, 3) + p('M0-2C-10-8-8-22 0-30C8-20 8-8 0-2Z', g, 0)
    return dat(x, y, k, s, r)


def canh(x, y, f, d, k=1, tr=False):
    s = p('M0 0C30-40 90-60 140-48C132-28 112-18 120-6C96 0 70 10 40 14Z', f) + p('M22-6C54-30 90-40 118-36C100-20 84-12 70-4Z', d, 0)
    return dat(x, y, k, s if not tr else f'<g transform="scale(-1,1)">{s}</g>')


def mat3(x, y, c='#FFE24A', k=1):
    return dat(x, y, k, e(0, 0, 11, 9, c, 3) + e(0, 0, 3, 7, '#17191F', 0))


# ---------- lô 1: thú, vượn ----------
def hoa_lan():
    """565: quái thú dài vài trượng, vảy đỏ sậm, răng nhọn. Khung thú đứng, vảy, sừng lửa."""
    vay = ''.join(n_(f'M{x - 9} {y}Q{x} {y + 11} {x + 9} {y}', 3, '#5E1410') for x, y in ((40, -170), (70, -160), (100, -150), (30, -140), (60, -130), (90, -120), (20, -110), (50, -100)))
    return khung('01', {'#F0B72F': '#A3231A', '#B9822A': '#5E1410', '#FFE08A': '#E8693A', '#D3DBE6': '#FFD05A'}, vay + sung(-48, -208, 30, 8, '#2B2729') + sung(-12, -208, 30, 8, '#2B2729') + lua(150, -240, 1))()


def thien_ho():
    """739: đầu hổ mình ưng phủ lông vũ, phi hành. Thú đứng vằn hổ + đôi cánh lông vũ."""
    van = ''.join(p(f'M{x} {y}l10 6l-4-18Z', '#2B2729', 0) for x, y in ((60, -170), (84, -150), (104, -178), (46, -140), (120, -150)))
    return khung('01', {'#F0B72F': '#E9A93C', '#FFE08A': '#FFF3D0', '#B9822A': '#3D3A44'}, van, canh(20, -125, '#F4E7C6', '#C6A86A', .75))()


def tuyet_hong():
    """1042: yêu thú sống bầy, canh vạn năm huyền băng. Thú đứng trắng lam, mõm gầm, tinh thể băng trên lưng."""
    bang = ''.join(p(f'M{x} {y}L{x + 9} {y - 34}L{x + 18} {y}Z', '#BFE6FA', 3) for x, y in ((50, -168), (76, -178), (102, -176)))
    return khung('01', {'#F0B72F': '#EEF5FA', '#B9822A': '#7FA6C8', '#FFE08A': '#BFE6FA', '#D3DBE6': '#5AB8E8'}, bang)()


def cu_lang():
    """1227: tọa kỵ của thành chủ, sói lớn lông xám. Thú đứng xám tro."""
    return khung('01', {'#F0B72F': '#8A8F99', '#B9822A': '#4C5058', '#FFE08A': '#D8DCE2', '#D3DBE6': '#E8D24A'})()


def ky_lan():
    """1573: chân linh Kỳ lân: thân trắng ngà, một sừng, vảy lửa quanh chân."""
    return khung('01', {'#F0B72F': '#F4F0E4', '#B9822A': '#D9A441', '#FFE08A': '#F2C85A', '#D3DBE6': '#7FC8B4'}, sung(-30, -208, 52, 9, '#F2C85A') + lua(-60, -4, .6) + lua(60, -4, .6) + lua(150, -246, .9, '#F2B13A'))()


def am_thu():
    """1614: tộc dị thú ở Ám Thú sâm lâm, ban đêm mạnh lên. Thú đứng đen, mắt sáng."""
    return khung('01', {'#F0B72F': '#2E2B38', '#B9822A': '#17151D', '#FFE08A': '#5A4E78', '#D3DBE6': '#B66CFF'})()


def diep_vi():
    """1955: độc thú hiếm, tên đuôi bướm. Thú đứng xanh độc, đuôi mọc cánh bướm."""
    d = canh(118, -178, '#A56CD8', '#5A2E8A', .45)
    return khung('01', {'#F0B72F': '#5E9E4A', '#B9822A': '#2F5E2A', '#FFE08A': '#D6EE8A', '#D3DBE6': '#E86AD0'}, d)()


def han_thuy_te():
    """2013: thú da dày thịt béo, phun hàn khí, lam quang, giống bò biển. Thú ngồi lam, tai mỏ."""
    return khung('02', {'#F0B72F': '#5C90C8', '#B9822A': '#2F5A8E', '#FFE08A': '#C8E4F6', '#D3DBE6': '#BDEBFF'}, ''.join(lua(x, -228, .6, '#8FD2F4', '#E8F8FF') for x in (-40, 0)))()


def tu_quang():
    """2060: quái vật vàng sẫm khổng lồ, hơn mười mắt. Thú đứng vàng sẫm, hàng mắt dọc lưng."""
    ms = ''.join(mat3(x, y, '#FFE24A', .8) for x, y in ((40, -180), (70, -190), (100, -184), (120, -160), (54, -150), (86, -140), (-20, -220)))
    return khung('01', {'#F0B72F': '#B98A1E', '#B9822A': '#6A4A10', '#FFE08A': '#F2D56A'}, ms)()


def moc_vien():
    """1310: chiến thú hóa từ cây cối. Vượn đứng nâu, lá trên đầu, rêu."""
    la = ''.join(p(f'M{x} {y}C{x - 10} {y - 18} {x + 10} {y - 30} {x + 22} {y - 20}C{x + 20} {y - 4} {x + 6} {y + 2} {x} {y}Z', '#5FAE4A', 3) for x, y in ((-30, -260), (0, -270), (28, -262)))
    return khung('04', {'#53565F': '#7A5232', '#B3A299': '#A8CC7A', '#CDBDB3': '#C9E2A4'}, la)()


def oan_vien():
    """1377: yêu hầu cao vài thước, đầu bốn tai, cầm thạch mâu bạch quang. Vượn ngồi, thêm hai tai và cây mâu."""
    tai = ''.join(e(x, -204, 16, 18, '#6E5E56') for x in (-84, 84)) + ''.join(e(x, -226, 14, 16, '#6E5E56') for x in (-52, 52))
    mau = n_('M118 -20V-200', 8, '#9A8F80') + p('M118-200L106-232L130-232Z', '#F4F8FF', 3)
    return khung('03', None, tai + mau)()


# ---------- lô 2: chim ----------
def dau_chim(x, y, f, mo='#E2A448', mc='#E8A93A', k=1, nanh=False):
    s = e(0, 0, 50, 46, f, 3.6) + ''.join(e(q, -4, 11, 13, mc, 3) + e(q + 2, -3, 4, 8, '#17191F', 0) for q in (-20, 20))
    s += p('M-9 12L9 12L0 30Z', mo, 3) + n_('M-32-14L-10-8M32-14L10-8', 4)
    return dat(x, y, k, s)


C6 = {'#A9BBCD': '#A9BBCD'}


def chim(ma, mau, tren='', duoi='', k=1):
    return khung(ma, mau, tren, duoi, k)()


def song_thu_vu():
    """135: quái điểu hai đầu bốn mắt, lông xám dài, móng như liêm đao."""
    return chim('06', {'#A9BBCD': '#8E8E94', '#6F849B': '#55565E', '#EDF2F7': '#C9C9CE'}, '', dau_chim(-78, -214, '#8E8E94'))


def thanh_cuc():
    """Linh thú Thanh Dịch, thân lục, cánh gai xanh."""
    return chim('06', {'#A9BBCD': '#4FA07A', '#6F849B': '#2E6B52', '#EDF2F7': '#CFEBD6'})


def loi_bang():
    """531: chim cực nhanh, thượng cổ, mang sét."""
    return chim('06', {'#A9BBCD': '#7A66C8', '#6F849B': '#41318A', '#EDF2F7': '#E6E0FF'}, t_set(-92, -140) + t_set(92, -140))


def t_set(x, y):
    return dat(x, y, .8, p('M4-32L-14 4L-1 3L-7 30L14-8L2-7L12-32Z', '#FFF07A', 3))


def ly():
    """776: chim vàng kim."""
    return chim('07', {'#A9BBCD': '#E8C23A', '#6F849B': '#B88E1A', '#EDF2F7': '#FFF1B0'})


def hao_duong():
    """Chim nhà Nhạc Dương cung, hỏa dương: trắng ngà, lửa vàng."""
    return chim('05', {'#FAFCFE': '#FFF4D0', '#BCC7D4': '#F2C24A', '#E3E9F0': '#FFE08A'}, lua(-80, -210, .8, '#F2A42B') + lua(80, -210, .8, '#F2A42B'))


def vien_thuu():
    """850: đầu vượn thân chim, cánh dài, có cánh tay vượn."""
    d = e(0, -212, 52, 50, '#B98A52', 3.6) + e(0, -198, 34, 30, '#E4C79A', 0) + ''.join(e(q, -214, 9, 11, '#17191F', 0) for q in (-17, 17)) + e(0, -192, 6, 5, '#7A5232', 0) + n_('M-16-176Q0-168 16-176', 3.2) + e(-58, -222, 15, 17, '#B98A52', 3) + e(58, -222, 15, 17, '#B98A52', 3)
    return chim('07', {'#A9BBCD': '#7A5A3A', '#6F849B': '#4A3420', '#EDF2F7': '#D9C09A'}, d)


def o_phung():
    """894: nhánh hỏa phượng, thượng cổ."""
    return chim('05', {'#FAFCFE': '#4A3A50', '#BCC7D4': '#1F1826', '#E3E9F0': '#6B4A5E', '#8FA9C9': '#F28A2B'}, lua(0, -270, 1.3, '#E8501E') + lua(-110, -150, .8, '#E8501E') + lua(110, -150, .8, '#E8501E'))


def bao_cam():
    """1222: thân ưng đầu báo, cánh một vàng một trắng, mắt tử hồng."""
    d = ''.join(p(f'M{x} -190l6 8l-3-14Z', '#2B2729', 0) for x in (-30, 14, 30))
    return chim('06', {'#A9BBCD': '#E8B83A', '#6F849B': '#B88E1A', '#EDF2F7': '#E9DFC0'}, d)


def hai_dau():
    """1297: quái điểu óng vàng hai đầu."""
    return chim('06', {'#A9BBCD': '#F0C84A', '#6F849B': '#C79A1E', '#EDF2F7': '#FFF2B8'}, '', dau_chim(-80, -218, '#F0C84A'))


def cuu_dau():
    """1466: hung điểu chín đầu, sát khí."""
    ds = ''.join(dau_chim(x, y, '#5A4A66', mc='#F0504A', k=.55) for x, y in ((-110, -190), (-72, -232), (-26, -258), (26, -258), (72, -232), (110, -190), (-130, -140), (130, -140)))
    return chim('07', {'#A9BBCD': '#5A4A66', '#6F849B': '#33283D', '#EDF2F7': '#8E7AA0'}, '', ds)


def song_ung():
    """1496: ưng hai đầu mặc chiến giáp trắng Giác Xi tộc."""
    giap = p('M-40-120L40-120L34-80L-34-80Z', '#F4F6FA', 3) + n_('M-40-100H40', 3, '#B8C0CC')
    return chim('07', {'#A9BBCD': '#8A6A48', '#6F849B': '#5A422A', '#EDF2F7': '#F4F6FA'}, giap, dau_chim(-78, -214, '#8A6A48'))


def nhan_dien():
    """1555: đại bàng mặt nữ nhân, bốn mắt bích lục, lông đen trắng."""
    mt = e(0, -210, 44, 48, '#F0D3BE', 3.4) + ''.join(e(q, y, 7, 8, '#3EBF8E', 2.6) for q in (-18, 18) for y in (-216, -196)) + p('M-6-176Q0-170 6-176Z', '#C85A5A', 2.6) + p('M-48-214C-52-260 52-260 48-214C40-236-40-236-48-214Z', '#17191F', 3)
    return chim('07', {'#A9BBCD': '#33353C', '#6F849B': '#17191F', '#EDF2F7': '#F4F4F6'}, mt)


def ma_yen():
    """1559: chim đậu vai Tiêm Tiêm, không bị khói đen ảnh hưởng."""
    khoi = ''.join(e(x, y, r, r * .8, '#4A4A52', 0) for x, y, r in ((-90, -40, 26), (-60, -20, 20), (90, -50, 28), (60, -24, 20), (0, -4, 18)))
    return chim('07', {'#A9BBCD': '#4A4458', '#6F849B': '#28232F', '#EDF2F7': '#8B8296'}, '', khoi)


def bach_hac():
    """1751: hạc trắng ngậm hộp gỗ đen."""
    hop = dat(0, -150, 1, p('M-18 0H18V20H-18Z', '#3A2E24', 3) + p('M-18 0L-11-7H11L18 0Z', '#5A4636', 3))
    return chim('07', {'#A9BBCD': '#FFFFFF', '#6F849B': '#D8DEE6', '#EDF2F7': '#FFFFFF', '#E2A448': '#E8503A'}, hop)


# ---------- lô 3: rắn, giao, rùa, cóc ----------
import dot1 as D1


def ran(f, k, d, mat='#F0B73C', tren=''):
    return K.ran(K.M(f, k, d, mat=mat)) + tren


def giao(**mau):
    return D1.nhuom(t.giao_cuon, **mau)


def hoa_mang():
    """442: linh thú của Cực Âm; rắn lửa đỏ."""
    return ran('#C8402A', '#F6C25A', '#7A1E14', '#FFE04A', lua(70, -270, .8))


def ngan_giap():
    """171: rắn bạc dài hơn hai mươi trượng, có sừng đen."""
    return ran('#C9D2DC', '#F2F5F8', '#8794A4', '#E8D24A', sung(0, -276, 34, 8, '#23262E'))


def huyet_tuyen():
    """173: giao khó bắt; giao đỏ máu, vằn tuyến máu."""
    return giao(MUC='#A82838', MUC2='#7A1A28', MUC3='#4A0E18', BUNG='#F2C2B0', VAN='#D8586A')


def han_giao():
    """465: tiểu giao trắng dài mấy trượng."""
    return giao(MUC='#EEF4F8', MUC2='#C8D6E2', MUC3='#98ABBE', BUNG='#FFFFFF', VAN='#B8CCE0', BOM='#BFE6FA')


def dia_giao():
    """1217: yêu thú cấp thấp, lấy gân; giao nâu đất."""
    return giao(MUC='#9A7A4A', MUC2='#6E5230', MUC3='#463018', BUNG='#E6D0A0', VAN='#B8985E', BOM='#6E5230')


def phi_xa():
    """1823: rắn lam dài ba thước, có cánh băng."""
    cb = canh(20, -120, '#CFEFFF', '#8FCBEA', .6) 
    return ran('#3E7ED0', '#CFE6FA', '#234E92', '#F2F8FF', cb)


def giao_long_trang():
    """2180: giao long dài mấy chục trượng, trắng."""
    return khung('11', {'#4F7DAE': '#F2F4F8', '#3E6893': '#B8C2D0', '#EFE3C2': '#E8F0F8'})()


def rua_(mau, tren='', duoi='', k=1):
    return khung('12', mau, tren, duoi, k)()


def ly_quy():
    """465: rùa lớn trong suốt."""
    return rua_({'#8DAF8C': '#CDEBFA', '#7C9A78': '#9ACBE6', '#587A5E': '#6FA8CC', '#D9E6C6': '#EAF6FC'})


def tham_linh():
    """1218: cự quy viễn cổ, trên lưng xây thành."""
    thanh = p('M-60-170H60V-130H-60Z', '#8A8478', 3.2) + ''.join(p(f'M{x} -170V-186H{x + 12}V-170', '#8A8478', 3) for x in (-60, -30, 0, 30, 48)) + p('M-12-130V-150H12V-130Z', '#3A3228', 0)
    return rua_({'#8DAF8C': '#6F8A72', '#7C9A78': '#4F6A56', '#587A5E': '#34503C'}, thanh)


def thach_nguyen():
    """1685: rùa biển lớn, mười mấy xúc tu trên lưng."""
    xt = ''.join(n_(f'M{x} -150Q{x + d} -190 {x + d * 2} -214', 9, '#7A5AA8') + n_(f'M{x} -150Q{x + d} -190 {x + d * 2} -214', 4.5, '#B79AD8') for x, d in ((-60, -14), (-30, -8), (0, 0), (30, 8), (60, 14)))
    return rua_({'#8DAF8C': '#4F8A9A', '#7C9A78': '#34687A', '#587A5E': '#1F4A5A'}, '', xt)


def huyen_vu():
    """1727: cự quy như lục địa, đầu hơn mười sừng cong, thành đen trên lưng."""
    sg = ''.join(sung(x, -116, 36, 8, '#23262E', r) for x, r in ((-30, -50), (-15, -25), (0, 0), (15, 25), (30, 50)))
    thanh = p('M-70-150H70V-120H-70Z', '#2B2C34', 3.2) + ''.join(p(f'M{x} -150V-166H{x + 14}V-150', '#2B2C34', 3) for x in (-70, -40, -10, 20, 50))
    return rua_({'#8DAF8C': '#3A4A58', '#7C9A78': '#252F3A', '#587A5E': '#161C24'}, thanh + sg, '', 1)


def cu_quy():
    """Thú kéo xe Linh giới: rùa lớn vàng."""
    return rua_({'#8DAF8C': '#B89A4A', '#7C9A78': '#8A6E2E', '#587A5E': '#5E4818'})


def quy_khoi_loi():
    """812: khôi lỗi rùa lớn của Hàn Lập; thân gỗ, kim loại, mắt đỏ."""
    ocv = ''.join(p(f'M{x} -150l8 8l-8 8l-8-8Z', '#B9B4A6', 2.4) for x in (-40, -14, 14, 40))
    return rua_({'#8DAF8C': '#8A5A32', '#7C9A78': '#6A4224', '#587A5E': '#4A2C14', '#D9E6C6': '#B9B4A6', '#E3B23C': '#E8403A'}, ocv)


def thiem_co():
    """706: cổ thú sống vạn năm trong Trụy Ma Cốc; cóc cổ xanh rêu, đá bám lưng."""
    da = ''.join(p(q, '#7A7A70', 3) for q in ('M-60-190L-44-210L-30-188Z', 'M20-196L40-218L52-190Z', 'M-8-206L6-228L18-204Z'))
    return khung('13', {'#F6A53C': '#7A8F5A', '#D23A28': '#4F6A3A', '#A32619': '#2E4224', '#F0805A': '#C9D29A', '#54C779': '#E8D24A'}, da)()


# ---------- lô 4: giáp xác, nhện, côn trùng, hoa, cá ----------
def hat():
    """1062: bọ cạp hai đuôi, bốn cánh, hoa văn lưng như mặt người."""
    mt = e(0, -92, 24, 22, '#F0D3BE', 3) + ''.join(e(q, -96, 3.6, 4.4, '#17191F', 0) for q in (-8, 8)) + n_('M-8-84Q0-78 8-84', 2.8)
    c = canh(-10, -190, '#E8F4F8', '#B8D4E0', .5) + canh(10, -190, '#E8F4F8', '#B8D4E0', .5, True)
    return khung('17', {'#D9B563': '#D98A3A', '#94702F': '#7A4418', '#F6E7B8': '#FFE0A8'}, mt, c)()


def tich_dich():
    """1297: thằn lằn bích lục, đốm đen như đồng tiền, hai sừng đỏ như san hô."""
    dom = ''.join(e(x, y, 7, 7, '#1F2A18', 0) + e(x, y, 3, 3, '#66864A', 0) for x, y in ((-30, -50), (0, -56), (30, -52), (60, -44), (90, -46)))
    return khung('14', {'#3F5732': '#2FA060', '#66864A': '#5FCB8A', '#DCE3B0': '#E8F6C8'}, dom + sung(-100, -62, 30, 7, '#E8503E', -14) + sung(-78, -66, 30, 7, '#E8503E', 8))()


def cu_giai():
    """1472: cua cao hơn mười trượng, giáp xanh có gai, phun bọt tinh khí."""
    bot = ''.join(e(x, y, r, r, '#E6FAF6', 2.6) for x, y, r in ((-60, -190, 10), (-76, -214, 7), (-44, -222, 6), (66, -186, 9), (80, -210, 6)))
    return khung('16', {'#D9B563': '#3E9A8A', '#94702F': '#1F5E56', '#F6E7B8': '#BFEDE0'}, bot)()


def bo_ngua_():
    """336: bọ ngựa xám đen cao một trượng, mắt lục quang, có cánh."""
    return khung('22', {'#466F2A': '#3A3C44', '#7FAA45': '#6A6C76', '#DAE6A6': '#A8AAB4'}, '', canh(-10, -120, '#C6C8D0', '#8A8C98', .5) + canh(10, -120, '#C6C8D0', '#8A8C98', .5, True))()


def thiet_hoa():
    """448: kiến bay thứ 37, nơi nóng có quặng đồng sắt."""
    return khung('19', {'#C65D33': '#8A5A3A', '#7D321B': '#4A2A18', '#F3CB97': '#D88A4A'}, lua(-60, -300, .6) + lua(60, -300, .6), canh(-20, -170, '#F2B56A', '#C7752E', .5) + canh(20, -170, '#F2B56A', '#C7752E', .5, True))()


def tam_sac():
    """671: đàn trùng, hóa trùng vân, giáp trùng hoặc trùng tráo; ba sắc."""
    van = ''.join(n_(f'M{x} -190V-120', 9, c) for x, c in ((-34, '#D8352E'), (0, '#3E7ED0'), (34, '#F2C14A')))
    return khung('18', {'#B9822A': '#E8B83A'}, van)()


def hac_nghi():
    """1328: kiến máu đen dài một thước, cánh xanh, bát cấp."""
    c = canh(-20, -170, '#7FC8E8', '#3E88B8', .5) + canh(20, -170, '#7FC8E8', '#3E88B8', .5, True)
    return khung('19', {'#C65D33': '#1E1A22', '#7D321B': '#0E0C12', '#F3CB97': '#6A1E2A'}, '', c)()


def ma_phong():
    """1554: đàn ong ma, đen tím."""
    return khung('20', {'#EDB52F': '#4A2E6A', '#3D3430': '#17101F', '#EAF4F8': '#B8A8D8', '#C9503A': '#B66CFF'})()


def ong_do():
    """2095: ong đỏ to bằng ngón tay, tanh nồng, bắn tia máu."""
    tia = ''.join(n_(f'M{x} {y}l{dx} {dy}', 4, '#D8352E') for x, y, dx, dy in ((-60, -150, -30, -10), (60, -150, 30, -10), (0, -230, 0, -30)))
    return khung('20', {'#EDB52F': '#D8352E', '#3D3430': '#5A1010', '#EAF4F8': '#F4C8C8'}, tia)()


def linh_hoa():
    """1377: đóa hoa khổng lồ cánh xám bạc, tâm đỏ máu, hai chân dài."""
    pet = ''.join(dat(0, -170, 1, p('M0 0C-34-30-30-84 0-110C30-84 34-30 0 0Z', '#C9CFD8', 3.4), a) for a in (-100, -60, -20, 20, 60, 100))
    tam_ = e(0, -170, 36, 34, '#C02838', 3.4) + e(-10, -178, 6, 6, '#F2A0A8', 0) + ''.join(e(q, -168, 5, 7, '#17191F', 0) for q in (-12, 12)) + n_('M-12-152Q0-144 12-152', 3)
    chan = ''.join(n_(f'M{x} -140C{x * 1.4:.0f} -90 {x * 1.2:.0f} -50 {x * 1.5:.0f} -6', 9, '#7A7F8A') + n_(f'M{x * 1.5:.0f} -6l{x * .3:.0f} 0', 12, '#4A4F5A') for x in (-24, 24))
    return bong(100) + chan + pet + tam_


def phi_hong():
    """1664: quái ngư đầu như độc xà, lưng hai cánh, bụng có móng trong suốt; Thất Thải đan."""
    cb = canh(-5, -240, '#F2A0C8', '#C0508A', .55) + canh(10, -240, '#F2A0C8', '#C0508A', .55, True)
    return K.ca(K.M('#E8689A', '#FDE6F0', '#A02E66', mat='#7FE8C8')) + cb


# ---------- lô 5: dáng người, khôi lỗi, quỷ thi (khung vượn đứng làm dáng người tạm, ghi G-130) ----------
V4 = {'#53565F': '#53565F', '#B3A299': '#B3A299'}


def vuon4(thân, mat_, da, tren='', duoi='', k=1):
    return khung('04', {'#53565F': thân, '#B3A299': da, '#CDBDB3': da, '#7FD26A': mat_}, tren, duoi, k)()


def giap_nguc(c='#8A94A2'):
    return p('M-42-170C-30-180 30-180 42-170L38-110C20-100-20-100-38-110Z', c, 3.4) + n_('M0-176V-106', 3, '#4A5360')


def thi_lang():
    """949: sói lông xanh biến dị cao ba trượng, phun thi hỏa xanh."""
    return khung('01', {'#F0B72F': '#4C8A6A', '#B9822A': '#2A4A3A', '#FFE08A': '#8EC8A8', '#D3DBE6': '#7FFFB0'}, lua(150, -240, 1, '#3EE8A0', '#C8FFE8') + lua(-70, -216, .8, '#3EE8A0', '#C8FFE8'))()


def khoi_loi_vien():
    """440: mười con khỉ lớn khôi lỗi; thân gỗ, ốc kim loại."""
    oc = ''.join(e(x, y, 5, 5, '#B9B4A6', 2.4) for x, y in ((-44, -100), (44, -100), (-30, -230), (30, -230)))
    return vuon4('#8A5A32', '#E8403A', '#C99A62', oc)


def khoi_loi_thu():
    """308: cơ quan thú Hàn Lập dùng; thân gỗ kim, mắt đỏ."""
    oc = ''.join(e(x, y, 5, 5, '#B9B4A6', 2.4) for x, y in ((-50, -120), (50, -150), (90, -90)))
    return khung('01', {'#F0B72F': '#9A6A3A', '#B9822A': '#5E3E1E', '#FFE08A': '#B9B4A6', '#D3DBE6': '#E8403A'}, oc)()


def dong_giap():
    """737: thi binh luyện chế của Âm La Tông; mặt xám, giáp đồng."""
    return vuon4('#B9824A', '#E8D24A', '#9AA79A', giap_nguc('#C9893A'))


def huyet_khoi():
    """1388: huyết hồng tiểu nhân mặc hồng sắc chiến giáp."""
    return vuon4('#B02A34', '#FFE04A', '#E4504A', giap_nguc('#D8404A'))


def yeu_thi():
    """401: luyện thi xanh biếc mặc giáp sắt đen."""
    return vuon4('#2A2E36', '#FF5A4A', '#3EA878', giap_nguc('#3A3E48'))


def da_xoa():
    """430: cương thi lông xanh có sừng, cầm bạch cốt đoản xoa, phun quỷ hỏa."""
    xoa = n_('M110-20V-200', 7, '#EDE6D2') + p('M96-200L110-232L124-200Z', '#EDE6D2', 3) + p('M96-200C96-190 124-190 124-200', 'none', 3)
    return vuon4('#3E7A5A', '#FF5A4A', '#7FBF9A', sung(-30, -262, 36, 8, '#EDE6D2', -12) + sung(30, -262, 36, 8, '#EDE6D2', 12) + xoa + lua(-70, -150, .7, '#3EE8A0', '#C8FFE8'))


def xuong_no():
    """1334: bán quỷ bán yêu, hình sói tay vượn cánh dơi đỏ tươi."""
    return vuon4('#B02A34', '#FFE04A', '#D86A5A', '', canh(30, -190, '#C8202E', '#7A1018', .7) + canh(-30, -190, '#C8202E', '#7A1018', .7, True))


def am_giap():
    """1414: quỷ binh hắc giáp, da xám, đầu bao quỷ hỏa xanh."""
    return vuon4('#23262E', '#3EE8A0', '#8A8F96', giap_nguc('#17191F') + lua(0, -256, 1.3, '#3EC8E8', '#C8F4FF') + lua(-36, -250, .8, '#3EC8E8', '#C8F4FF') + lua(36, -250, .8, '#3EC8E8', '#C8F4FF'))


def thanh_dong():
    """1831: đồng nhân khôi lỗi, đồng giáp khôi lỗi."""
    return vuon4('#2F8A7A', '#E8D24A', '#5BB8A0', giap_nguc('#3EA890'))


def thien_quy():
    """1825: quỷ đỏ không lông như viên hầu, hai sừng đen, đuôi móc xanh, cánh tím khi xuất kích."""
    return vuon4('#C8302E', '#FFE04A', '#E8584A', sung(-34, -262, 40, 9, '#17191F', -14) + sung(34, -262, 40, 9, '#17191F', 14), canh(30, -190, '#8A4EC8', '#4A2288', .7) + canh(-30, -190, '#8A4EC8', '#4A2288', .7, True))


def cu_thu():
    """1578: cự thử nhân cao mấy trượng, cầm pháp bàn."""
    tai = e(-62, -250, 26, 28, '#B3A299', 3.4) + e(62, -250, 26, 28, '#B3A299', 3.4)
    ban = e(100, -60, 30, 30, '#C9A24A', 3.4) + e(100, -60, 12, 12, '#8A5A18', 2.6)
    return vuon4('#6E5A48', '#E8403A', '#C9B8A6', tai + ban)


def cu_nhan():
    """1231: người khổng lồ cao hơn mười trượng."""
    return vuon4('#8A6A4A', '#2A2E33', '#E4B88E', '', '', 1.0)


def tu_mau():
    """1825: hài cốt hóa ma nữ trắng cao hai trượng, ma diễm đen, phun độc khí."""
    d = ''.join(e(x, y, r, r * .8, '#2A2438', 0) for x, y, r in ((-60, -120, 20), (60, -110, 22), (0, -40, 18)))
    return vuon4('#E8E4DA', '#6A3AA8', '#F4F2EA', '', d)


LO = {'5': [('thi lang', thi_lang), ('khôi lỗi cự viên', khoi_loi_vien), ('khôi lỗi thú', khoi_loi_thu), ('đồng giáp luyện thi', dong_giap), ('huyết khôi lỗi', huyet_khoi), ('Yêu thi (Cực Âm)', yeu_thi), ('Quỷ Dạ Xoa', da_xoa), ('Xương Nô', xuong_no),
            ('Âm giáp huyền quỷ', am_giap), ('Thanh Đồng khôi lỗi', thanh_dong), ('Thiên Quỷ', thien_quy), ('Cự thử', cu_thu), ('Thượng Cổ Cự Nhân', cu_nhan), ('Tử Mẫu Chân Ma', tu_mau)],
      '4': [('Song vĩ nhân diện hạt', hat), ('Cự Tích Dịch', tich_dich), ('cự giải', cu_giai), ('Bọ ngựa', bo_ngua_), ('Thiết Hỏa Kiến', thiet_hoa), ('Tam Sắc Phệ Kim Trùng', tam_sac), ('Hắc Huyết Nghĩ', hac_nghi), ('ma phong', ma_phong), ('đàn ong đỏ', ong_do), ('cự linh hoa', linh_hoa), ('Phi Hồng Ngư', phi_hong)],
      '3': [('hỏa mãng', hoa_mang), ('Ngân giáp giác mãng', ngan_giap), ('Huyết Tuyến Giao', huyet_tuyen), ('Hàn Giao', han_giao), ('Địa Giao', dia_giao), ('phi xà lam sắc', phi_xa), ('Giao Long trắng', giao_long_trang),
            ('Ly Quy', ly_quy), ('Tham Linh', tham_linh), ('Thạch Nguyên Quy', thach_nguyen), ('Huyền Vũ', huyen_vu), ('cự quy Linh giới', cu_quy), ('cự quy khôi lỗi', quy_khoi_loi), ('Hỏa Thiềm cổ thú', thiem_co)],
      '2': [('Song thủ vụ', song_thu_vu), ('Thanh Cức Điểu', thanh_cuc), ('Lôi Bằng điểu', loi_bang), ('thiên lý ly', ly), ('Hạo Dương Điểu', hao_duong), ('viên thứu', vien_thuu), ('Ô phượng', o_phung), ('Báo Cầm Thú', bao_cam), ('quái điểu hai đầu', hai_dau), ('Cửu Đầu Điểu', cuu_dau), ('Song đầu ưng', song_ung), ('Nhân diện thứu', nhan_dien), ('Ma Yên Điểu', ma_yen), ('Bạch hạc', bach_hac)],
      '1': [('Hỏa Lân thú', hoa_lan), ('Thiên Hổ Thú', thien_ho), ('Tuyết Hống thú', tuyet_hong), ('cự lang', cu_lang), ('Chân linh Kỳ lân', ky_lan), ('ám thú', am_thu), ('Điệp Vĩ Thú', diep_vi),
            ('Hàn Thủy Tê', han_thuy_te), ('Từ Quang Thú', tu_quang), ('mộc viên thú', moc_vien), ('Oán viên thú', oan_vien)]}


def bang(ten, ds, N=4):
    W, H = 440, 480
    o = ''.join(f'<rect x="{W * (n % N) + 8}" y="{H * (n // N) + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * (n % N) + W / 2},{H * (n // N) + 406})">{ve()}</g><text x="{W * (n % N) + W / 2}" y="{H * (n // N) + 455}" font-size="24" font-weight="700" fill="#15302A">{nhan}</text>' for n, (nhan, ve) in enumerate(ds))
    TW, TH = W * min(N, len(ds)), H * -(-len(ds) // N)
    svg = t.D / f'{ten}.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={t.D / (ten + ".png")}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == '__main__':
    for k in sys.argv[1:] or LO:
        bang(f'dot2-{k}', LO[k])
