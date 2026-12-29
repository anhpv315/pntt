"""Lô 4-25 linh thú đợt 4 (chim, dơi, chân linh). Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-25.md."""
from thu4 import *


def bach_cot():
    """1466: bạch cốt quái điểu chín đầu, "Mỗi chiếc đầu hại có hai ngọn quỷ diễm lập lòe lục mang trong mắt", "âm khí đen nhánh như mực cuốn quanh toàn thân". Bộ xương chim, chín đầu lâu mắt lửa lục, khói đen phía sau."""
    F, H, L = '#EFEADC', '#23262E', '#5BE37A'
    dau = lambda: so_chim(F, H, L, '#CFC4A6')
    sau_ = ((-128, -286, -30), (128, -286, 30), (-70, -330, -14), (70, -330, 14), (0, -346, 0))
    truoc = ((-84, -240, -20), (84, -240, 20), (-32, -272, -6), (32, -272, 6))
    co = lambda x, y: nen(f'M{x * .08:.0f},-158 Q{x * .62:.0f},{(y - 158) * .5 + 6:.0f} {x},{y}', 7, F)
    h = ''.join(co(x, y) for x, y, _ in sau_) + ''.join(G.dat(x, y, .56, dau(), g) for x, y, g in sau_)
    h += ''.join(co(x, y) for x, y, _ in truoc) + ''.join(G.dat(x, y, .6, dau(), g) for x, y, g in truoc)
    khoi = nhoe('bcq', ''.join(e(x, y, r, r * .8, '#2A2C36', 0) for x, y, r in ((0, -190, 110), (-100, -170, 62), (100, -170, 62), (-60, -80, 60), (60, -80, 60), (0, -40, 60))), .5, 16)
    return G.dat(0, -18, .98, khoi + chim_xuong(F, '#A79E88', h))


def tam_dau_hoan():
    """1551: Tam đầu hoan, chỉ nhắc tên trong mấy loại ma thú. Hoan là lửng: thú khung 01 ba đầu lửng gắn thẳng vào vai, lông nâu xám (tự chọn)."""
    F, S = '#6E6660', '#2F2C30'
    ben = lambda x, g: G.dat(x, 10, .74, dau_hoan('#E6E0D4', S, '#E8503A'), g)
    dau = ben(-72, -12) + ben(72, 12) + G.dat(0, -4, .92, dau_hoan('#F4F0E6', S, '#E8503A'))
    return thu((F, '#46403E', '#BDB2A4'), dau, 'tdh', y_dau=-172, bo_nguc=True)


def chuot_bay():
    """1552: "bộ dáng rất giống sóc nhưng sau lưng lại mọc ra một đôi cánh dơi", "miệng đầy răng nanh". Lông nâu xám (tự chọn)."""
    return G.dat(0, -24, 1.08, soc_bay('#8E735A', '#5C4636', '#E2CFB4', '#A9705E', '#E8503A'))


def kim_o():
    """1556: Kim Ô, chân linh chí dương. Quạ vàng ba chân (Kim Ô theo truyền thuyết), Kim Ô Chân Hỏa: một ngọn lửa lớn mờ phía sau."""
    s = chim('06', '#F2B62E', '#B8741A', '#FFE08A', '#D8402E', '#3A2A20', chan='#4A3426', vuot='#3A2A20', mao='#F28A2A', sau='')
    giua = chan_giua(0, '#4A3426', y=6)
    return aura_ngon('kog', 0, 6, 1.14, .98, '#FFA040', '#FFE28A') + G.dat(0, -8, 1.0, s + giua)


def doc_giac():
    """1558: "hắc sắc độc giác quái điểu", con đầu đàn hơn một trượng "hai mắt xanh biếc". Chim đen một sừng giữa trán."""
    sung = p('M-11,-34 C-10,-62 -4,-88 4,-104 C10,-84 13,-58 11,-34 Q0,-26 -11,-34Z', '#C9BFA6', 3.4) + n_('M-9,-50 Q1,-44 10,-51 M-6,-66 Q2,-61 9,-67', 2.6, '#8A8068')
    s = chim('06', '#3C3E4A', '#23252D', '#5C6070', '#4FC3E0', '#8A8F9C', mao=False, them='', vuot='#1E2026', dau=dau_chim('06', '#3C3E4A', '#23252D', '#4FC3E0', '#8A8F9C', mao=False) + sung)
    return G.dat(0, -10, 1.04, sang_vien(s, '#7F8698'))


def doi_kim_van():
    """1558: "một con dơi lớn dài vài thước, bên ngoài thân đầy kim văm". Dơi nâu đen, văn vàng trên ngực, trán và màng cánh."""
    V = '#F0C040'
    van = n_('M-22,-138 C-14,-150 -6,-146 0,-136 C6,-146 14,-150 22,-138 M-24,-116 C-14,-128 -6,-122 0,-112 C6,-122 14,-128 24,-116 M-14,-94 Q0,-84 14,-94', 4, V)
    canh = d.doi_(n_('M74,-150 C86,-164 100,-158 98,-146 C96,-138 86,-140 88,-147 M112,-160 C124,-176 140,-168 136,-156 C133,-148 123,-151 126,-158', 4, V))
    tran = n_('M0,-242 V-226 M-14,-238 Q-8,-228 0,-226 Q8,-228 14,-238', 4, V)
    s = doi_bay('#4A3C40', '#6B5257', '#2E2428', '#F0503A', TAI='#A8787A', bung='#5E4B50', them=van, dau_them=tran + canh)
    return G.dat(0, -10, 1.02, s)


def bat_tuc():
    """1563: Bát túc nguyên thú, chỉ nhắc tên (tám chân). Lông xám lam (tự chọn). User 2026-12-29: dựng theo mẫu mau-user/gau_vector.svg (năm chân gần, ba chân xa sẫm màu, bàn chân sau cao dần)."""
    F, X, S = '#6F8AA0', '#46596C', '#D5E0E6'

    def chan(x, y, mau):
        d = (f'M{x - 13},-88 L{x - 13},{y - 15} C{x - 21},{y - 9} {x - 20},{y} {x - 9},{y} '
             f'L{x + 6},{y} C{x + 15},{y} {x + 16},{y - 8} {x + 14},{y - 18} L{x + 14},-88')
        return p(d, mau) + n_(f'M{x - 8},{y - 1} q-2,-8 2,-11 M{x + 1},{y - 1} q-2,-8 2,-11', 2.4)

    xa = ''.join(chan(x, y, X) for x, y in ((-23, -5), (31, -13), (71, -12)))
    duoi = p('M126,-142 C148,-162 156,-184 143,-207 C163,-197 168,-166 156,-145 C152,-136 146,-128 139,-122Z', F)
    than = p('M10,-168 C56,-172 118,-164 130,-146 C143,-128 141,-108 133,-94 C128,-78 108,-76 90,-78 '
             'L-30,-78 C-62,-90 -66,-140 -40,-160Z', F)
    gan = ''.join(chan(x, y, F) for x, y in ((-58, 0), (2, 0), (44, -2), (89, -5), (119, -12)))
    dau = G.dat(-46, -154, .98, dau_gau(F, S, '#F2C23A', '#46596C'))
    return G.dat(-14, -4, .96, bong_dat(122) + xa + duoi + than + gan + dau)

def bat_tu_dieu():
    """1563: Bất tử điểu, chỉ nhắc linh huyết của nó. Chim phượng lửa đỏ vàng (theo tên), một ngọn lửa mờ phía sau."""
    return aura_ngon('btd', 0, 4, 1.16, .98, '#FF8A4A', '#FFD27A') + phuong('#E8502A', '#8E2010', '#F28A2A', '#FFD85A', '#FFF0A0', '#F2B63A', canh='#D83A22', canh2='#FFB84A', nguc='#F6A04A')


DS = [('bạch cốt quái điểu', bach_cot), ('Tam đầu hoan', tam_dau_hoan), ('chuột bay', chuot_bay), ('Kim Ô', kim_o), ('hắc sắc độc giác quái điểu', doc_giac), ('dơi kim văn', doi_kim_van), ('Bát túc nguyên thú', bat_tuc), ('Bất tử điểu', bat_tu_dieu)]
