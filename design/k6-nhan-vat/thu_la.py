"""Soi chữ ký "phiến lá" trên đai (đã đưa vào ve_nhan_vat.la_ky) ở các ca đặc biệt.
Xuất thu-la.svg: nam không túi, nữ có dải thõng, người có túi, áo ngoài (giáp, cà sa, lụa), cụt tay, áo trùm."""
import pathlib
import ve_nhan_vat as v
import luot_lon as L

ds0 = {c.ten: c for c in list(v.NV) + [c for _, d in L.BANG.values() for c in d]}
TEN = ('Lệ Phi Vũ', 'Nam Cung Uyển', 'Hàn Lập', 'Thạch Côn', 'Ngũ Khấp', 'Kim Việt thiền sư',
       'Ôn Thanh', 'Bạch Dao Di', 'Thi Tiêu', 'Lục Túc', 'Mộc Linh Anh', 'Dương Lộc')
pathlib.Path(__file__).with_name('thu-la.svg').write_text(v.bang([ds0[t] for t in TEN], 4), encoding='utf8')
print(len(TEN), 'hình')
