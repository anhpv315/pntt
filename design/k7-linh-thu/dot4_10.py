"""Lô 4-10 linh thú đợt 4 (cóc). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-10.md."""
from bo4 import *


def han_bang_thiem():
    """177: Hàn băng thiềm bậc một ở thủy đàm, "đại thiềm thừ màu lam", tính ôn thuận. Cóc lam, bụng xanh nhạt, mắt hiền (mí sụp nhẹ của khung)."""
    return coc('#4A8AC8', '#2F639A', '#8CC4EE', '#D6EAF8', '#F2C23A')


def bang_tuyet_thiem():
    """444: Băng Tuyết thiềm (chỉ có tên). Cóc trắng tuyết, đốm là mảnh băng sáu cạnh, chỏm tuyết trên lưng, mắt xanh băng."""
    s = coc('#EEF4F9', '#B9CFE0', None, '#FFFFFF', '#4FB8E8')
    bang = ''.join(G.dat(x, y, k, p('M0,-10 L9,-5 L9,5 L0,10 L-9,5 L-9,-5Z', '#BFE4F6', 2.8) + n_('M-4,-4 L3,-6', 2, '#FFFFFF')) for x, y, k in ((0, -172, .9), (-78, -146, .7), (80, -146, .7), (-24, -158, .5), (28, -156, .55), (-101, -48, .7), (102, -50, .7)))
    return s + bang


def bich_thiem():
    """576: Bích Thiềm Thú ở âm minh, "thân thể xanh biếc", "có nhiều bướu trên cơ thể. Mặc dù trông vô cùng xấu xí ... là một con cóc phóng to", không độc; phun âm khí đen. Cóc xanh biếc, bướu nổi to nhỏ."""
    buou = ''.join(e(x, y, r, r * .85, '#5CC08E', 3) + n_(f'M{x - r * .45:.1f},{y - r * .3:.1f} q{r * .4:.1f},{-r * .4:.1f} {r * .8:.1f},{-r * .05:.1f}', 2, '#A6E6C6') for x, y, r in ((0, -186, 13), (-24, -168, 8), (24, -170, 9), (-84, -152, 11), (86, -150, 10), (-66, -134, 7), (64, -136, 7), (-102, -58, 11), (104, -56, 11), (-94, -30, 8), (96, -30, 8), (-2, -160, 6)))
    return coc('#36A070', '#1F6E4C', None, '#C6E8C4', '#F2D23A', them=buou)


def chan_thiem():
    """1328: bích nhãn chân thiềm, cổ thú trong sào huyệt dưới lòng đất, mắt xanh biếc, tinh huyết trắng bạc (1339). Cóc bạc xám, mắt biếc sáng; hoa văn cổ ở ria và bốn chân như Hỏa Thiềm (cổ thú)."""
    import hoa_van_co as HV
    ria = HV.moc(14, -140, 90, .86, 62, -10, 10, 8.4, 1.1) + G.e(14, -140, 3, 3.6, G.VIEN, 0)
    chan = lambda x, y, k, r: G.dat(x, y, k, G.dat(-3, 0, 1, HV.moc_s()), r)
    hv = HV.doi(ria + chan(55, -26, .66, -7) + chan(104, -44, .62, 16))
    return coc('#B9C3CC', '#7E8B98', None, '#EEF2F5', '#1FD09A', them=G.dat(0, 0, 1, hv))


def huyet_thiem():
    """2317: "một con cóc lớn đỏ như máu", Mã Lương bóp, dò nguyên thần (khác cách vẽ chín mắt của Cửu Mục Huyết Thiềm; vẽ lúc lành). Cóc đỏ máu bóng, vệt máu chảy ở lưng."""
    giot = ''.join(p(f'M{x - 7},{y} C{x - 7},{y + h * .5:.0f} {x - 6},{y + h} {x},{y + h + 6} C{x + 6},{y + h} {x + 7},{y + h * .5:.0f} {x + 7},{y}Z', '#7A0A12', 0) for x, y, h in ((-19, -202, 16), (-4, -203, 26), (12, -203, 14), (22, -201, 20)))
    dinh = p('M-28,-201 C-14,-205 14,-205 30,-200 L28,-193 L-26,-193Z', '#7A0A12', 0)
    bong_ = n_('M-96,-146 C-93,-156 -89,-163 -84,-168', 5, '#F2707A')
    return coc('#C4161E', '#7A0A12', '#8E0E16', '#F09A8A', '#F6D23A', them=dinh + giot + bong_)


DS = [('Hàn băng thiềm', han_bang_thiem), ('Băng Tuyết thiềm', bang_tuyet_thiem), ('Bích Thiềm Thú', bich_thiem), ('bích nhãn chân thiềm', chan_thiem), ('Huyết Thiềm', huyet_thiem)]
