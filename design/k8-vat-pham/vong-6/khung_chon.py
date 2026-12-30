"""Vòng 6: 3 món sửa theo góp ý vòng 5 (vong-5/chon-khung.json), trên trang chon_server.py."""
import importlib.util, pathlib
import hang_a as H, mau_han_lap as M
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật hạng A, vòng 6', 'Góp ý của bạn', 'Khung gốc hoặc bản trước'
_p = pathlib.Path(__file__).parent / 'vong-4' / 'hang_a.py'
_s = importlib.util.spec_from_file_location('hang_a_v4', _p); V4 = importlib.util.module_from_spec(_s)
b = lambda f, *a: lambda m: f(*a)
_q = lambda f: [('A', 'Quầng lửa mềm', b(f, 'A')), ('B', 'Quầng lửa rõ ngọn hơn', b(f, 'B')), ('C', 'Quầng lửa tỏa rộng, nhòe nhiều', b(f, 'C'))]
CHON = [
 (7, 'Kim Cương Tráo', 'mẫu B nhưng hơi đơn giản, trang trí nhẹ và thêm viên ngọc nhỏ', [('A', 'Ngọc trên đỉnh, hai đường chỉ', b(H.kim_cuong, 'A')), ('B', 'Ngọc trên đài sen, hai đường chỉ', b(H.kim_cuong, 'B')), ('C', 'Ngọc trên đỉnh, vành có ba ngọc nhỏ', b(H.kim_cuong, 'C'))]),
 (11, 'Thất Diễm Phiến', 'phần phát quang có hình lửa, không vẽ hẳn ngọn lửa ra', _q(H.that_diem)),
 (15, 'Tam Diễm Phiến', 'giống Thất Diễm Phiến', _q(M.tam_diem_phien)),
]
GHI_CHU = {7: 'Truyện không tả hoa văn. Viên ngọc lấy ý xá lợi (ch.1160), đài sen lấy ý bảo vật Phật môn (ch.873).'}
_s.loader.exec_module(V4)
from khung_vat import bat as K21, phienquat as K26
CU = {7: lambda m: K21(m), 11: b(V4.that_diem), 15: K26}
if __name__ == '__main__':
    from khung_vat import o, xuat, G, Mau
    k = 1.4
    o_ = [(f'{so}{a}', f) for so, _, _, ds in CHON for a, _, f in ds]
    xuat('khung-chon', G(''.join(o(10 + i % 6 * 192, 10 + i // 6 * 208, t, f(None)) for i, (t, f) in enumerate(o_)), f'scale({k})'), round(1170*k), round(((len(o_)+5)//6*208+10)*k))
