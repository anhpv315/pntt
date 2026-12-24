"""Hàn Lập, phiên bản "Hàn trưởng lão Lạc Vân Tông" (theo ảnh phim user gửi 2026-12-24) -> han-lap-lvt.svg, đặt cạnh bản gốc.
Mặt, da giữ như bản gốc; tóc rẽ ngôi lệch phải, hai lọn mái; y phục: áo choàng không tay xanh cổ vịt viền vàng, vai nhọn, tay áo xanh lam, áo trong xanh da trời nhạt, quan vàng.
User chốt 2026-12-24 làm hình hiển thị của Hàn Lập trên web (tools/xuat_hinh.py dùng LVT thay bản khung A)."""
import copy
import pathlib
import ve_nhan_vat as v
from bo_phan import p, both, net, el

VANG, CO = '#D9AE55', '#2B4257'


def _ao_khoac(c):  # áo ngoài mở giữa; nẹp vàng liền một dải từ cổ theo vạt giữa xuống gấu (tay vẽ đè lên)
    return (both(p('M46,-205 C66,-180 88,-70 100,-16 Q74,-7 46,-3 L22,-100 L30,-205Z', c.ao2)
                 + p('M26,-206 L40,-206 C38,-170 34,-130 34,-100 L58,-5 L44,-3 L21,-100 C21,-130 24,-170 26,-206Z', VANG)))


def _co_manh(c):  # cổ chéo như bản gốc nhưng chỉ một nét mảnh xanh đen, không viền
    return net('M-28,-206 L2,-162', CO, 6) + net('M28,-206 L-12,-137', CO, 6)


def _cau_vai(c):  # vai áo choàng không tay: liền khối với thân áo, cạnh vát viền vàng nối vào đường nách
    vat = 'M114,-185 Q68,-174 47,-150'
    return both(p('M41,-207 Q78,-202 114,-185 Q68,-174 47,-150 L38,-160 L39,-192Z', c.ao2, '') + net('M41,-206 Q78,-202 114,-185')
                + p(vat + ' Q58,-178 90,-194Z', VANG))


def _dai_trong(c, y1, y2):  # dây lưng thắt áo trong, áo choàng phủ ngoài; phiến lá chữ ký dời vào giữa cho khỏi bị che
    a, b = v.x_hong(y1), v.x_hong(y2)
    la = f'<g transform="translate(-54,2)">{v.la_ky(a, b, y1, y2)}</g>'
    return p(f'M{-a},{y1} Q0,{y1+9} {a},{y1} L{b},{y2} Q0,{y2+9} {-b},{y2}Z', c.dai) + la + _ao_khoac(c)


def _quan(c):  # quan vàng nhỏ ôm chân búi tóc
    return p('M-30,-104 L-33,-128 Q-14,-130 0,-144 Q14,-130 33,-128 L30,-104 Q0,-112 -30,-104Z', VANG) + el(0, -119, 5, 6, '#2F8F8A', '')


def _mai_vuot(c):  # chân tóc thấp, hơi chữ M: giữa trán nhọn nhẹ xuống, tóc phủ kín thái dương
    return p('M-90,64 C-104,30 -112,-10 -104,-40 C-94,-94 -52,-122 0,-122 C52,-122 94,-94 104,-40 C112,-10 104,30 90,64 '
             'C84,42 84,18 77,-4 L62,-18 C56,-38 36,-46 18,-39 C-8,-47 -54,-40 -62,-18 L-77,-4 C-84,18 -84,42 -90,64Z', c.toc)


def _lon_toc(c):  # chân lọn hơi lệch phải; lọn trái vồng tròn lên rồi cuộn sang trái, lọn phải chỉ hơi cong rồi xoã xuống
    trai, phai = 'M22,-46 C42,-74 16,-100 -16,-89 C-54,-75 -72,-48 -75,-16', 'M22,-46 C40,-60 66,-46 73,-14'
    return (p(phai + ' C78,8 74,34 64,52 C68,26 68,6 61,-14 C54,-32 38,-44 22,-46Z', c.toc)
            + p(trai + ' C-79,8 -74,34 -63,52 C-68,26 -68,4 -61,-16 C-52,-46 -34,-64 -14,-66 C2,-66 13,-58 22,-46Z', c.toc)
            + net(phai, '#575260', 3) + net(trai + ' M22,-46 C13,-58 2,-66 -14,-66 C-34,-64 -50,-48 -58,-26', '#575260', 3))


_co_goc, _dai_goc = v.co_ao, v.dai_eo
v.co_ao = lambda c: _co_manh(c) if c.co_ao == 'cheo_manh' else _co_goc(c)
v.dai_eo = lambda c, y1, y2: _dai_trong(c, y1, y2) if getattr(c, 'dai_trong', False) else _dai_goc(c, y1, y2)
v.AO_NGOAI['cau_vai'] = _cau_vai
v.MAI['vuot_ngoi'] = _mai_vuot
v.DAU['lon_toc'] = _lon_toc
v.DAU['quan_vang'] = _quan

goc = next(c for c in v.NV if c.ten == 'Hàn Lập')
LVT = copy.deepcopy(goc)
LVT.__dict__.update(ten='Hàn trưởng lão Lạc Vân Tông', ta='trưởng lão Lạc Vân Tông, áo choàng xanh cổ vịt viền vàng',
                    ao='#BFE1F3', ao_d='#BFE1F3', ao2='#0F5F66', vien=VANG, co_ao='cheo_manh', dai=VANG, giay='#26303A', tay='#183C63',
                    dai_trong=True, ngoai='cau_vai', phu=('lon_toc', 'quan_vang'), tui=False,
                    kieu='ghep', sau='dai', dinh='bui', mai='vuot_ngoi', cai='tram', tram='#C99A4B')  # tóc vuốt, user chốt 2026-12-24

if __name__ == '__main__':
    pathlib.Path(__file__).with_name('han-lap-lvt.svg').write_text(v.bang([goc, LVT], 2).replace('font-size="26"', 'font-size="22"'), encoding='utf8')
