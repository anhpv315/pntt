"""Vòng 5: 7 món sửa theo góp ý vòng 4 (vong-4/chon-khung.json), trên trang chon_server.py."""
import importlib.util, pathlib
import hang_a as H, mau_han_lap as M
TIEU_DE, NHAN, CHU_CU = 'Duyệt bảo vật hạng A, vòng 5', 'Góp ý của bạn', 'Bản trước, để so'
_p = pathlib.Path(__file__).parent / 'vong-4' / 'hang_a.py'
_s = importlib.util.spec_from_file_location('hang_a_v4', _p); V4 = importlib.util.module_from_spec(_s)
b = lambda f, *a: lambda m: f(*a)
CHON = [
 (3, 'Hỗn Nguyên Xích', 'mẫu A nhưng vẽ sét đẹp hơn, phù hợp hơn', [('A', 'Điện hồ phóng từ hai cạnh thước', b(H.hon_nguyen, 'A')), ('B', 'Điện hồ quấn quanh thân', b(H.hon_nguyen, 'B')), ('C', 'Điện hồ phóng từ đầu thước', b(H.hon_nguyen, 'C'))]),
 (4, 'Ngọc Như Ý', 'màu sắc sai, đã là ngọc thì phải là màu ngọc, có thể là bạch ngọc', [('A', 'Bạch ngọc', b(H.nhu_y, H.NY_BACH)), ('B', 'Ngọc vàng nhạt và hồng nhạt, gần truyện', b(H.nhu_y, H.NY_HAI)), ('C', 'Đầu bạch ngọc, cán ngọc xanh', b(H.nhu_y, H.NY_XANH))]),
 (7, 'Kim Cương Tráo', 'hình chiếc bát, giống chiếc chảo không đế, úp ngược phía trước để phòng ngự, phát quang vàng', [('A', 'Úp thẳng', b(H.kim_cuong, 'A')), ('B', 'Nghiêng, lưng bát hướng ra trước', b(H.kim_cuong, 'B')), ('C', 'Nhìn chính diện lưng chảo', b(H.kim_cuong, 'C'))]),
 (11, 'Thất Diễm Phiến', 'dùng họa tiết lửa bao ngoài hồng quang', [('A', 'Ba tầng lửa đỏ, cam, vàng', b(H.that_diem))]),
 (13, 'Thần Phong Chu', 'A đơn giản quá, nên có nét nan gỗ dọc', [('A', 'Nan gỗ dọc thân', b(H.than_phong, 'A')), ('B', 'Nan gỗ và hai thanh ngồi', b(H.than_phong, 'B')), ('C', 'Nan gỗ có mối ghép, thanh ngồi', b(H.than_phong, 'C'))]),
 (14, 'Mặc Linh Thánh Thuyền', 'phù văn quanh thân thôi, không cần ra ngoài', [('A', 'Một hàng phù văn', b(H.mac_linh, 'A')), ('B', 'Hai hàng nhỏ, phủ thân', b(H.mac_linh, 'B')), ('C', 'Thân thuyền và mép mái', b(H.mac_linh, 'C'))]),
 (15, 'Tam Diễm Phiến', 'đổi phần phát quang sang lửa nếu phù hợp', [('A', 'Ba tầng lửa hồng, bạc, vàng', b(M.tam_diem_phien))]),
]
GHI_CHU = {4: 'Truyện tả như ý hai màu vàng và hồng (ch.471, 545). Mẫu B giữ hai màu đó nhưng làm nhạt thành chất ngọc.',
           11: 'Hợp truyện: quạt tuôn thất sắc quang diễm và hỏa điểu (ch.1992).',
           15: 'Truyện tả ba màu vàng, bạc, hồng luân chuyển (ch.956), nên lửa cũng dùng ba màu này.'}
_s.loader.exec_module(V4)
CU = {3: b(V4.hon_nguyen), 4: b(V4.nhu_y), 7: b(V4.kim_cuong), 11: b(V4.that_diem), 13: b(V4.than_phong), 14: b(V4.mac_linh), 15: b(M.tam_diem_phien, False)}
if __name__ == '__main__':
    from khung_vat import o, xuat, G, Mau
    k = 1.4
    o_ = [(f'{so}{a}', f) for so, _, _, ds in CHON for a, _, f in ds]
    xuat('khung-chon', G(''.join(o(10 + i % 6 * 192, 10 + i // 6 * 208, t, f(None)) for i, (t, f) in enumerate(o_)), f'scale({k})'), round(1170*k), round(((len(o_)+5)//6*208+10)*k))
