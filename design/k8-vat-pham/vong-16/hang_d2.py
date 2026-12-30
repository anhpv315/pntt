"""Hạng D, lô 2: nghi khí, tranh, cửa, chìa khóa, dịch, rượu, khoáng, đá, tơ. Quy ước như hang_d1. Chạy: python3 hang_d2.py -> hang-d2.png"""
import math, random
import khung_vat as K, khung_moi as KM, hang_b5 as B5, hang_c1 as C1, hang_c2 as C2, hang_c3 as C3
from khung_vat import P, L, C, E, R, G, Mau, quay, NET
from hang_a import phu, nho, hao
from hang_b1 import vien, loi
from hang_b2 import suong, giao
from hang_b3 import thuan
from hang_c2 import sang, hach, to, gach, TR
from hang_c3 import dich, lo, giot
from hang_d1 import ve, chau, set4, tieu_thuyen, la_ban, bang, KT, KM_binh
from khung_moi import cat, tron, la, day
def ngan_nghi():
    s = K.chung(Mau('#5FA79A', '#3B776C', '#D9C98A')); r = lambda x, g, l: G(giao([(0, 26), (8, 16), (0, 6), (8, -4)], 4, (0, .7), (), '#24574C', '#A6DCCB'), f'translate({x} 74) scale({-1 if l else 1} 1) rotate({g})')
    return sang(s + r(58, 0, True) + r(76, 0, False) + r(102, 0, False), '#8FE6D4', .84, 11)
def da_bac():
    d = 'M34 18 Q58 30 80 20 Q104 10 128 24 Q120 48 132 72 Q142 100 126 138 Q104 128 82 142 Q58 152 32 136 Q42 108 28 82 Q20 48 34 18 Z'
    r = random.Random(4); v = phu(tuple((i % 4, 44 + (i % 4)*24 + r.uniform(-3, 3), 44 + (i//4)*24 + r.uniform(-3, 3), r.uniform(1, 1.7)) for i in range(16)), '#6F7F98', 2.4)
    return sang(P(d, '#E4EAF1') + cat(d, P('M106 6 Q96 70 112 146 H150 V6 Z', '#BAC6D6', 0)) + P(d, 'none') + v, '#C4D4EE', .9, 10)
def tu_bao():
    n = lambda s, x, y, k: G(s, f'translate({x} {y}) scale({k})')
    s = n(K.binh(Mau('#4A4954', '#2C2B33', '#8C88A0')), 2, -2, .5) + n(K.bat(Mau('#5AA0EC', '#2F6CB8', '#CFE4FA')), 78, -6, .5) + n(K.kiem(Mau('#E4EAF1', '#A9B5C5', '#C3CCDA')), 0, 78, .5)
    bp = ''.join(P(f'M{x} {a} L{x+20} {b} V{b+52} L{x} {a+52} Z', c, 2.8) for x, a, b, c in ((86, 88, 94, '#5FA79A'), (106, 94, 88, '#7CC4B4'), (126, 88, 94, '#5FA79A'))) + R(109, 106, 14, 32, '#2E3038', 3, 2.4)
    return sang(s + bp, '#C4DCE4', .94, 7)
def hoa_truc():
    s = R(40, 22, 80, 116, '#F4EBD4', 1) + R(30, 10, 100, 14, '#C3CCDA', 6) + R(30, 136, 100, 14, '#C3CCDA', 6) + L('M60 10 L80 -4 L100 10', NET, 3)
    ng = P('M66 126 Q62 96 70 76 Q80 68 90 76 Q98 96 94 126 Z', '#8FA6C4', 2.8) + C(80, 58, 9.5, '#3A3744', 2.6) + C(80, 45, 4.5, '#3A3744', 2.2) + L('M62 66 L100 108', NET, 6) + L('M62 66 L100 108', '#C9A24E', 2.4) + L('M66 76 L58 68', NET, 3)
    return sang(s + ng, '#C4D4EE', .92)
def gan(): 
    d = 'M20 116 C48 40 74 132 98 66 C110 34 130 34 144 48'
    return sang(L(d, NET, 15) + L(d, '#D9B98C', 8.6) + L(d, '#F3E0C0', 2.4), '#E8CFA6')
def cua(c, t, p, q, mat=False):
    s = P('M20 152 V44 Q80 12 140 44 V152 Z', t) + P('M34 152 V56 Q80 32 126 56 V152 Z', c) + L('M80 42 V152', NET, 3.4) + P('M8 48 Q80 0 152 48 L146 58 Q80 16 14 58 Z', p) + R(12, 148, 136, 10, p, 3)
    dau = lambda x: G(P('M-13 0 C-15 -18 15 -18 13 0 L7 5 V13 H-7 V5 Z', '#D9EFE2', 2.8) + C(-5, -2, 3, NET, 0) + C(5, -2, 3, NET, 0) + L('M-3 7 V13 M3 7 V13', NET, 2), f'translate({x} 92)')
    return sang(s + (dau(57) + dau(103) if mat else ''), q, .92, 10)
def chia():
    s = C(80, 40, 22, 'none', 15) + C(80, 40, 22, 'none', 8, '#DCE4EE') + R(75, 60, 10, 84, '#DCE4EE', 2) + R(85, 116, 20, 9, '#DCE4EE', 1) + R(85, 132, 15, 9, '#DCE4EE', 1)
    tr = L('M58 26 Q34 14 30 34', NET, 3.4) + P('M30 34 L44 52 L30 74 L16 52 Z', '#F0C24B', 3.2)
    return sang(tr + G(s, 'rotate(-24 80 80)'), '#D6E2F2', .92, 9)
def ruou(c, t, nuoc, q, nap='#B4543A'):
    d = 'M50 34 H92 C92 54 120 62 120 98 C120 132 104 146 71 146 C38 146 22 132 22 98 C22 62 50 54 50 34 Z'
    return sang(P(d, c) + cat(d, P('M92 36 C120 90 102 132 50 148 H130 V36 Z', t, 0)) + P(d, 'none') + P('M44 34 Q46 16 71 15 Q96 16 98 34 Q71 42 44 34 Z', nap) + P('M100 116 H152 Q150 146 126 146 Q102 146 100 116 Z', '#FBF6EA') + E(126, 116, 26, 8, nuoc, 3.2), q, .92)
def chen_vang():
    d = 'M26 52 Q30 112 72 118 H88 Q130 112 134 52 Z'
    return nho(suong('chh', ((56, 24, 14, 20), (84, 14, 14, 20), (110, 26, 14, 18)), '#F9C4CE', .75, 7) + hao(P('M72 116 H88 L92 136 H68 Z', '#C08F1E') + E(80, 142, 34, 9, '#F2C84B') + P(d, '#F2C84B') + cat(d, P('M108 40 Q108 100 80 120 H140 V40 Z', '#C08F1E', 0)) + P(d, 'none') + E(80, 52, 54, 16, '#F9DDE2') + E(80, 54, 44, 10, '#F7C6D0', 0), ('#F9D0A0', 8, 6, .8), TR), .92)
def ngu_giot():
    ma = ((62, 112, '#F2C53D'), (98, 112, '#4F9BE8'), (80, 78, '#5DC46F'), (70, 138, '#F0644C'), (100, 136, '#A56BEA')); d = 'M80 23 C92 53 122 83 122 113 A42 42 0 0 1 38 113 C38 83 68 53 80 23 Z'
    return sang(P(d, '#F9F1D8') + cat(d, ''.join(suong(f'ng{i}', ((x, y, 24, 24),), c, 1, 7) for i, (x, y, c) in enumerate(ma))) + P(d, 'none'), '#E6D0F0', .9, 10)
def huyet_binh():
    b = lambda x, y, g: G(R(-6, -14, 12, 28, '#F2CF6A', 1, 2.2) + phu(((2, 0, 0, .9),), '#A8222A', 2), f'translate({x} {y}) rotate({g})')
    return sang(KM_binh('#D8343C', '#96181F', '#6A1018') + b(64, 100, -8) + b(92, 104, 10), '#FF5A5A', .9, 11)
def quang_ti():
    s = ''.join((L(f'M{x} {y} Q{x+22} {y-16} {x+48} {y-40}', c, w)) for x, y, c, w in ((14, 78, '#8FA2C0', 3), (30, 104, '#B4C2D8', 2.4), (52, 70, '#8FA2C0', 3), (60, 112, '#6F84A8', 3), (84, 82, '#B4C2D8', 2.4), (94, 126, '#8FA2C0', 3), (28, 140, '#6F84A8', 3), (66, 146, '#B4C2D8', 2.4), (98, 58, '#6F84A8', 2.6)))
    return nho(suong('bcq', ((80, 82, 58, 54),), '#DCE8FA', 1, 10) + s, .96)
def bang_(c, t, p, q, k=1):   # khối băng / đá lớn nhiều mặt
    v = 'M20 116 L28 58 L62 28 L104 24 L138 60 L146 112 L112 142 L50 146 Z'
    return sang(P(v, c) + P('M104 24 L138 60 L146 112 L112 142 L104 78 Z', t, 2.8) + P('M28 58 L62 28 L104 24 L104 78 L58 82 Z', p, 2.8) + L('M58 82 L50 146 M104 78 L112 142 M58 82 L104 78', NET, 2.8) + P(v, 'none'), q, .9*k, 10)
def da_tron(c, t, q, them='', n=8):   # tảng đá thô
    d = 'M20 104 C18 74 40 58 58 48 C84 34 116 44 132 66 C150 90 144 122 118 130 C84 140 24 142 20 104 Z'
    return sang(P(d, c) + cat(d, P('M108 34 C122 70 116 112 60 142 H160 V34 Z', t, 0) + them) + P(d, 'none'), q, .92, n)
def vu():
    d = 'M80 4 C116 34 118 90 92 132 L80 142 L68 132 C42 90 44 34 80 4 Z'
    return sang(quay(P(d, '#5AA8E0') + cat(d, P('M80 0 H130 V150 H80 Z', '#2F72B0', 0)) + P(d, 'none') + L('M80 26 V158', NET, 6) + L('M80 26 V156', '#CFE8FA', 2.2) + L('M112 60 L96 68 M46 72 L62 80 M110 92 L96 98 M52 104 L64 108', NET, 3), 34), '#8FD0FF', .9, 11)
def huong():
    s = P('M36 104 H124 Q120 142 80 144 Q40 142 36 104 Z', '#5F6E88') + P('M96 104 H124 Q120 142 80 144 Q100 132 96 104 Z', '#3F4C64', 0) + E(80, 104, 44, 12, '#8593AC') + E(80, 104, 34, 7, '#C9CED8', 0)
    return nho(suong('hub', ((74, 26, 14, 20), (90, 12, 14, 16)), '#6E7690', .5, 7) + hao(R(76, 50, 8, 54, '#26262E', 2) + E(80, 50, 4, 2.4, '#9AB8E0', 2) + s, ('#A9BCE0', 7, 6, .75), TR), .92)
def xa_loi(): return sang(''.join(vien(x, y, r, '#F6CB48', '#C08F1E') for x, y, r in ((80, 44, 19), (44, 74, 19), (116, 74, 19), (58, 116, 19), (102, 116, 19))), '#FFD24A', .94, 11)
def kim_cau():
    s = ''.join(G(E(80, 80, 44, r, 'none', 2.6, '#A8741A'), f'rotate({g} 80 80)') for r, g in ((14, 20), (30, 70), (20, 130), (36, 160), (10, 95)))
    return sang(C(80, 80, 45, '#F7D873') + cat(tron(80, 80, 45), s) + C(80, 80, 45, 'none') + L('M112 112 Q128 118 122 132 Q118 144 136 146', NET, 5.6) + L('M112 112 Q128 118 122 132 Q118 144 136 146', '#F7D873', 2.2), '#FFE08A', .92)
def giac():
    d = 'M52 148 C44 98 62 40 118 8 C122 60 110 110 100 148 Q76 156 52 148 Z'
    return sang(P(d, '#D9704A') + cat(d, P('M118 0 C118 60 96 110 84 156 H130 V0 Z', '#A44426', 0) + ''.join(L(f'M36 {y} Q76 {y+16} 124 {y-6}', c, w) for y, c, w in ((128, '#F9D8B8', 5), (106, '#F2B48C', 4), (84, '#F9D8B8', 5), (62, '#F2B48C', 4), (42, '#F9D8B8', 4)))) + P(d, 'none'), '#F5A882')
def tinh_bi():
    v = phu(tuple((i % 4, x, y, 1.25) for i, (x, y) in enumerate((x, y) for y in (42, 62, 82, 102) for x in (62, 80, 98))), '#E4F4FF', 2.4)
    return sang(P('M46 20 Q80 6 114 20 V124 H46 Z', '#4F97DC') + P('M100 14 L114 20 V124 H100 Z', '#2F6AAA', 0) + P('M46 20 Q80 6 114 20 V124 H46 Z', 'none') + v + R(32, 122, 96, 24, '#3A78BC', 3), '#8FC8FF')
def hop(c, t, p, q, them=''):
    return sang(P('M10 70 L42 44 H150 L118 70 Z', p) + P('M118 70 L150 44 V104 L118 134 Z', t) + P('M10 70 H118 V134 H10 Z', c) + L('M10 88 H118 L150 62', NET, 3) + them, q, .9)
def linh_thach():
    return nho(hao(G(KM.khoi(Mau('#F0584A', '#B42A24', '#FFB0A0')), 'translate(-14 14) scale(.8)'), ('#FF7A6A', 8, 6, .8), TR) + hao(G(KM.khoi(Mau('#C9962E', '#8E6516', '#EBCB7A')), 'translate(50 14) scale(.8)'), ('#E8C05A', 8, 6, .8), TR), .94)
def lu_huong():
    s = R(75, 14, 10, 46, '#26262E', 2) + P('M34 62 H126 Q132 116 100 124 H60 Q28 116 34 62 Z', '#6F9F86') + P('M104 62 H126 Q132 116 100 124 H84 Q110 108 104 62 Z', '#4A745E', 0) + P('M34 62 H126 Q132 116 100 124 H60 Q28 116 34 62 Z', 'none') + R(26, 54, 108, 13, '#A8B87E', 5) + ''.join(P(f'M{x} 120 L{x-5} 150 H{x+15} L{x+12} 120 Z', '#4A745E') for x in (46, 74, 104)) + P('M34 74 Q10 70 16 48 L26 50 Q24 62 36 62 Z M126 74 Q150 70 144 48 L134 50 Q136 62 124 62 Z', '#6F9F86', 3)
    return sang(s, '#B4D8C4', .92)
def ma_hach(): return nho(hao(vien(56, 74, 40, '#FBF7EA', '#DDD3B8'), ('#F0E6C0', 10, 6, .85), TR) + suong('mhh', ((124, 116, 30, 26),), '#3A3744', .6, 7) + vien(124, 114, 22, '#4A4654', '#26242C'), .92)
def thiet(): return sang(hach(70, 70, 1.7, Mau('#8D97A6', '#5A6474', '#C3CBD6')) + hach(124, 124, .75, Mau('#8D97A6', '#5A6474', '#C3CBD6'), 24), '#B4C0D0')
def yeu_dan():
    v = 'M80 30 L118 52 V104 L80 128 L42 104 V52 Z'; return sang(P(v, '#8FCB6A') + P('M80 78 L118 52 V104 L80 128 Z', '#5A9440', 2.8) + P('M80 30 L118 52 L80 78 L42 52 Z', '#D4F0A8', 2.8) + P(v, 'none'), '#A9E87A', .9, 11)
def tan_bi(): return sang(G(P('M20 60 L52 30 H142 L112 60 Z', '#FFFFFF') + P('M112 60 L142 30 V92 L112 124 Z', '#D2DDD8') + P('M20 60 H112 V124 H20 Z', '#F4F6F0'), 'translate(0 4)'), '#CFE3DC')

_d, _t, _o, _x = ('43 Linh dịch', KM.dich), ('40 Tinh thể', KM.tinh_the), ('41 Khối ngọc', KM.khoi), ('Khối đá', KM.khoi)
tt = lambda c, t, p, q, k=.9, n=9: ve(KM.tinh_the, c, t, p, q, k, n)
kn = lambda c, t, p, q, k=.86, n=10: ve(KM.khoi, c, t, p, q, k, n)
DS = [('i00551', '20 Chung', K.chung, 'Nghiễm Hàn Nghi', 'đại chung màu xanh, tượng rồng quanh thân (DB ch.1608)', ngan_nghi),
 ('i00554', 'Tấm da', K.do, 'Thiên Biến Huyễn Diện', 'tấm da bạc, ngân sắc phù văn (DB ch.1617)', da_bac),
 ('i00609', 'Bộ bốn món', K.binh, 'Thiên Hà Tứ Bảo', 'hồ lô đen, bát lam, ngân kiếm, bình phong (DB, ch.1987)', tu_bao),
 ('i00420', '28 Võng', K.vong, 'Tử Vân Đâu', 'là Tử Vân Đấu (lưới tím), dùng chung hình', B5.tu_van),
 ('i00432', '27 Đồ', K.do, 'Họa trục (tranh chứa tinh hồn)', 'họa trục ngân quang, bóng lưng nho sinh đeo kiếm (DB ch.794)', hoa_truc),
 ('i00475', '42 Sợi', KM.soi_to, 'Địa Giao Cân', 'sợi gân dai, làm dây cung (DB). SL: màu ngà', gan),
 ('i00594', 'Cửa', KM.nha, 'Thiên Quỷ Môn', 'cánh cửa xanh (ch.1821). SL: mặt quỷ trên cửa', lambda: cua('#6FA99A', '#47796C', '#2F574D', '#8FE0CC', True)),
 ('i00604', '19 Đỉnh', K.dinh, 'Hư Hoàng Đỉnh', 'đỉnh nhỏ màu xanh (DB ch.1868)', lambda: ve(K.dinh, '#5CB48A', '#35805E', '#F0CF6A', '#8AE8BA', .88)),
 ('i00624', *_d, 'Tham Thiên Tạo Hóa Lộ', 'giọt lục dịch (ch.2087)', lambda: giot('#4CC46A', '#7FF09A')),
 ('i00436', '51 Khóa', KM.khoa, 'Chìa khóa bạc', 'chìa bạc, treo dưới vật trang sức vàng (DB ch.852)', chia),
 ('i00533', '33 Trận bàn', K.tran, 'Pháp bàn truy tung Chi Tiên', KT + 'pháp bàn lục, kim chỉ', lambda: la_ban('#9CCB9A', '#3F7A4A', '#F0F8E4', '#B4E8B0', '#A56BEA')),
 ('i00406', *_d, 'Bích Diễm Tửu', KT + 'rượu xanh biếc theo tên', lambda: ruou('#4F9E8A', '#2F6E5E', '#5CD8B0', '#7FE8C8', '#D9C98A')),
 ('i00487', *_d, 'Chân Thiềm Dịch', 'là Chân Thiềm Linh Dịch (ch.1460), dùng chung hình', lambda: lo('#FCFAF2', '#DCD6C4', '#CFC4A4', '#6FCFC0', '#A8E8DC')),
 ('i00530', *_d, 'Cửu Hương Linh Tửu', 'rượu trong hơi hồng trong chén vàng (ch.1532)', chen_vang),
 ('i00518', *_d, 'Ngũ Sắc Khổng Tước Chân Huyết', 'một bình (ch.1457). SL: giọt năm màu', ngu_giot),
 ('i00622', *_d, 'Thanh Loan Chân Huyết', 'đựng bình nhỏ (ch.2075). SL: màu xanh lam', lambda: lo('#EEF6F8', '#BFD6DE', '#5AA8B8', '#2F9EB8', '#8FE0F0')),
 ('i00241', *_d, 'Thiên Hỏa Dịch', 'hỏa dịch đỏ đậm (DB ch.1544)', lambda: dich('#D9CFC4', '#A89A8A', '#DE3A22', '#FF7A4A')),
 ('i00477', *_d, 'Thần Huyết', KT + 'máu vàng đỏ', lambda: giot('#D8262E', '#FFD24A', L('M60 104 Q58 124 74 132', '#FFC24A', 4.6))),
 ('i00408', *_d, 'Trầm Thủy', 'chất lỏng, còn gọi Âm Linh Thủy (ch.573). SL: màu đen lam', lambda: dich('#C9CED8', '#8D97A6', '#3A4A6E', '#8C9CC4')),
 ('i00381', *_d, 'Tuyết Linh Thủy', 'chất lỏng lạnh (DB). SL: trắng xanh', lambda: dich('#E9F4FA', '#B4D3E6', '#D4EEFA', '#A9DCF8')),
 ('i00480', *_d, 'Huyết sắc tiểu bình', 'bình huyết hồng, dán mấy tấm bùa (ch.1636)', huyet_binh),
 ('i00603', '32 Chu', K.chu, 'Huyết sắc tiểu thuyền', 'thuyền nhỏ màu máu (DB ch.1857)', lambda: tieu_thuyen('#C42A34', '#84141E', '#FF6A6A')),
 ('i00536', '30 Thuẫn', K.thuan, 'Thủy tinh thuẫn', 'thuẫn thủy tinh (ch.1556)', lambda: sang(thuan(Mau('#DDF0F6', '#B4D6E4', '#F4FBFD')), '#A9DCF2', .88)),
 ('i00452', *_d, 'Vạn Niên Linh Thủy', 'bình nhỏ, uống từng giọt (ch.975). SL: màu trắng ngà', lambda: lo('#DCE8EE', '#A9C4D0', '#7FA0B4', '#F9F6E4', '#D8ECF4')),
 ('i00578', 'Tia sáng', KM.soi_to, 'Bắc Cực Nguyên Quang', 'những tia sáng trắng bạc (DB ch.2375)', quang_ti),
 ('i00652', *_t, 'Bắc Cực Nguyên Tinh', KT + 'trắng bạc', lambda: tt('#EFF3F8', '#B4C2D6', '#8E9DB4', '#CFDDF2')),
 ('i00585', *_d, 'Chân Long Chi Huyết', KT + 'giọt đỏ kim', lambda: giot('#E2382C', '#F5B83A', giao([(66, 126), (92, 118), (98, 98), (74, 88), (72, 74), (84, 62)], 4.4, (0, .8), (), '#8A1A14', '#FFD27A'))),
 ('i00466', 'Lông vũ', KM.si, 'Côn Bằng Chi Vũ', KT + 'lông xanh theo màu Côn Bằng (ch.1358)', vu),
 ('i00588', *_x, 'Huyền Băng vạn năm', 'khối huyền băng (ch.1044). SL: xanh trong', lambda: bang_('#CFEAF8', '#8CC0DE', '#EFFAFF', '#A9DCF8')),
 ('i00471', *_o, 'Huyền Ngọc', 'trong suốt như băng, khí lạnh (DB ch.1322)', lambda: kn('#E4F3FA', '#A9CCE0', '#FFFFFF', '#B4DCF5')),
 ('i00403', *_o, 'Huyễn Mộng Thạch', KT + 'tím hồng', lambda: kn('#D8A6E0', '#A46CB4', '#F6E0FA', '#E8B8F4')),
 ('i00444', *_t, 'Huyễn Quang Tinh', 'thạch nhũ vàng, hào quang tím (DB)', lambda: tt('#F2D05A', '#BD9426', '#A88A4A', '#A45CFF', .88, 14)),
 ('i00464', *_o, 'Hóa Giới Thạch', KT + 'xám lam', lambda: bang_('#8FA0C4', '#5E6E94', '#C4D0EA', '#B0C0EE')),
 ('i00577', *_x, 'Hạo Âm Chi Thạch', 'đá nơi chí hàn (ch.1726). SL: trắng lam', lambda: da_tron('#DDEAF4', '#A4C0D8', '#B4D6F4', L('M34 92 L58 78 L74 96 M92 66 L104 84', '#7FA4C4', 3), 12)),
 ('i00411', *_x, 'Hấp Linh Thạch', 'còn gọi Thanh Kim Thạch (ch.593). SL: xanh sắt', lambda: bang_('#6F9A9A', '#47696C', '#A4C8C4', '#9CC8C8')),
 ('i00559', 'Hương', KM.lua, 'Hắc U Băng Hương', 'nửa đoạn tàn hương đen (ch.1639, DB ch.1694)', huong),
 ('i00620', *_o, 'Hỏa Vân Thạch', KT + 'đỏ cam', lambda: kn('#F0784A', '#B8431F', '#FFC48A', '#FF9A5A')),
 ('i00441', *_o, 'Kim Cương Xá Lợi', 'năm kim cầu lập lòe kim quang (ch.1033)', xa_loi),
 ('i00392', '42 Sợi tơ', KM.soi_to, 'Kim Ti Cầu (Kim Ti Võng)', 'quả cầu cỡ trứng gà, bung thành lưới tơ vàng (DB ch.436)', kim_cau),
 ('i00507', *_t, 'Lôi Tinh Thạch', KT + 'tinh thể lam tím, sét', lambda: nho(tt('#8FA8F0', '#5A70C0', '#6E7490', '#A9C0FF') + loi(((46, 60, 18, 36, 3), (116, 56, 146, 30, 3)), 6, '#8FB8FF', '#3E6FC4'), 1)),
 ('i00478', '12 Châu', K.chau, 'Lạc Dương Tinh', 'tinh cầu ánh sáng vàng chói lọi (ch.1244)', lambda: chau('#FFD84A', '#E09A1A', '#FFC21F', '', 17, 44)),
 ('i00401', 'Sừng', KM.khoi, 'Mã Não Giác', 'độc giác của Mã Não Thú (ch.488). SL: vân mã não đỏ cam', giac),
 ('i00618', *_x, 'Phong Viêm Tinh', 'tinh thạch to đỏ thẫm (DB ch.1972)', lambda: bang_('#C0303A', '#7E1620', '#EE7068', '#FF6A5A')),
 ('i00448', 'Bia', K.chuyen, 'Tinh Bi', 'khối chữ nhật lam, khắc cổ văn (DB ch.973)', tinh_bi),
 ('i00410', 'Hộp', KM.tui, 'Hộp xương', 'hộp xương (ch.576)', lambda: hop('#F2ECD8', '#CFC5A6', '#FBF8EC', '#E8DDB8', L('M28 112 H100 M34 104 V120 M94 104 V120', '#A89C78', 3.4))),
 ('i00555', '12 Châu', K.chau, 'Lam sắc tinh cầu', 'quả cầu lam cỡ nắm tay (DB ch.1618)', lambda: chau('#4F97E0', '#2C66A8', '#7FBEFF')),
 ('i00349', *_o, 'Linh thạch bậc trung', 'khối hỏa hồng quang, khối thổ vàng sậm (ch.151)', linh_thach),
 ('i00546', *_o, 'Linh thạch cực phẩm', 'linh thạch trong suốt (ch.1578)', lambda: kn('#F2FAFC', '#C2DDE6', '#FFFFFF', '#C8F0F8', .84, 14)),
 ('i00558', '19 Lô', K.dinh, 'Lư hương thanh đồng', 'lư thanh đồng cắm nửa đoạn tàn hương đen (ch.1694)', lu_huong),
 ('i00528', '12 Châu', K.chau, 'Ma hạch', 'viên trắng ngà cỡ nắm đấm (DB ch.1556), viên thánh giai tỏa ma khí (ch.1570)', ma_hach),
 ('i00362', *_x, 'Thiết Tinh', KT + 'xám thép', thiet),
 ('i00498', *_x, 'Thạch đôn', 'đá xám trắng thô ráp, hơi dẹt (DB ch.1343)', lambda: da_tron('#CFCCC2', '#A09C90', '#DAD5C6', ''.join(C(x, y, r, '#A8A498', 0) for x, y, r in ((44, 96, 3), (66, 72, 2.6), (78, 108, 3.4), (96, 66, 2.4), (56, 118, 2.4), (104, 94, 3))))),
 ('i00640', '12 Châu', K.chau, 'Tinh cầu trắng', 'quả cầu trắng cỡ trứng chim (DB ch.2203)', lambda: chau('#FFFFFF', '#D6DEE6', '#D4E0EC', '', 10, 36)),
 ('i00439', *_o, 'Tinh hóa yêu đan', KT + 'yêu đan kết tinh, màu lục', yeu_dan),
 ('i00634', *_o, 'Viên tinh thạch đen', 'tinh thạch đen nhánh (DB ch.2162)', lambda: sang(hach(80, 80, 1.7, Mau('#3A3842', '#1D1C22', '#5E5A6C')), '#7A748C', .9, 11)),
 ('i00543', *_o, 'Đỉnh giai linh thạch', 'linh thạch xanh biếc (ch.1570)', lambda: kn('#4FC08E', '#2A8660', '#B4F0D0', '#7FF0BC', .84, 13)),
 ('i00415', *_o, 'Hóa Nhất Thần Nê', 'màu trắng như mỹ ngọc (ch.933)', tan_bi)]
if __name__ == '__main__': bang('hang-d2', DS)
