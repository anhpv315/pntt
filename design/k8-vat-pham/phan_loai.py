"""Phân loại vật phẩm theo khung dáng K8 và độ phổ biến (số lô nhắc tới). Chỉ đọc DB.
Phân loại tự động theo từ trong tên rồi tới type; cần rà tay khi vẽ. Chạy: python3 phan_loai.py -> phan-loai.tsv, in bảng tóm tắt."""
import sqlite3, re, pathlib, collections, unicodedata
D = pathlib.Path(__file__).parent
nfc = lambda s: unicodedata.normalize('NFC', s or '').lower()
# (nhóm, khung, biểu thức). Khớp từ CUỐI cùng trong tên (danh từ chính Hán Việt đứng cuối); không có thì xét type
LUAT = [
 ('Binh khí', '01 Phi kiếm', 'kiếm|phi kiếm|cự kiếm'), ('Binh khí', '02 Đao', 'đao'), ('Binh khí', '03 Phi đao / nhận', 'phi đao|nhận|chủy thủ|chủy|đoản đao|tử mẫu đao'),
 ('Binh khí', '04 Thương', 'thương|mâu|trường thương'), ('Binh khí', '05 Xoa', 'xoa'), ('Binh khí', '06 Kích', 'kích|qua'), ('Binh khí', '07 Chùy / phủ', 'chùy|phủ|búa|rìu|việt'),
 ('Binh khí', '08 Thước / xích', 'thước|xích'), ('Binh khí', '09 Trượng', 'như ý|trượng|quải|côn|bổng|gậy|quyền trượng'), ('Binh khí', '10 Châm / đinh', 'châm|đinh|toản|thứ|trùy|phi châm|trâm'),
 ('Binh khí', '11 Cung tiễn', 'cung|tiễn|nỏ|tên'),
 ('Khối, tròn', '12 Châu', 'châu|viên châu|lôi châu|hạt châu|lôi tử'), ('Khối, tròn', '13 Hoàn (nhẫn)', 'hoàn|giới chỉ|nhẫn'), ('Khối, tròn', '14 Vòng / trạc', 'vòng|trạc|quyển|vòng tay|khuyên'),
 ('Khối, tròn', '15 Luân', 'luân|bánh xe'), ('Khối, tròn', '16 Kính', 'kính|gương|cổ kính'), ('Khối, tròn', '17 Ấn', 'ấn|tỷ'), ('Khối, tròn', '18 Chuyên', 'chuyên|gạch'),
 ('Khối, tròn', '19 Đỉnh / lô', 'đỉnh|lô|lò|đan lô|tiểu đỉnh'), ('Khối, tròn', '20 Chung', 'chung|chuông|linh đang|linh đinh'), ('Khối, tròn', '21 Bát / tráo', 'bát|tráo|bồn|chén|oản|bình bát'),
 ('Khối, tròn', '22 Bình / hồ lô', 'bình|hồ lô|lọ|tiểu bình|hồ'), ('Khối, tròn', '23 Tháp', 'tháp|lâu|các|điện|cung điện'), ('Khối, tròn', '24 Sơn', 'sơn|phong|núi|cực sơn'),
 ('Mềm, giấy, đèn', '25 Phiên / kỳ', 'phiên|kỳ|cờ|phướn|tràng phiên'), ('Mềm, giấy, đèn', '26 Phiến', 'phiến|quạt'), ('Mềm, giấy, đèn', '27 Đồ / quyển trục', 'đồ|quyển trục|bức hoạ|bức họa|họa quyển|bản đồ|địa đồ'),
 ('Mềm, giấy, đèn', '28 Võng / sa / khăn', 'võng|sa|khăn|mạt|lăng|la|lưới|trướng|tán|dù|lụa'), ('Mềm, giấy, đèn', '29 Đăng', 'đăng|đèn|cổ đăng'),
 ('Hộ thân, công cụ', '30 Thuẫn', 'thuẫn|khiên|thuẫn bài'), ('Hộ thân, công cụ', '31 Áo bào', 'giáp|y|bào|áo|chiến giáp|bảo y|áo choàng|phi phong|nội giáp'), ('Hộ thân, công cụ', '32 Chu / xa', 'chu|thuyền|xa|phi thuyền|chiến thuyền|phi chu|xe|hạm'),
 ('Hộ thân, công cụ', '33 Trận kỳ', 'trận|trận kỳ|trận bàn|đại trận|pháp trận|pháp bàn|bàn|trận pháp|cấm chế'),
 ('Chưa có khung', 'Đan dược', 'đan|đan dược|hoàn dược|giải dược|độc dược|dược hoàn|thuốc|tán dược'), ('Chưa có khung', 'Ngọc giản / sách', 'ngọc giản|ngọc thư|giản|sách|điển tịch|kinh|quyết|kinh thư|bí tịch|ngọc đồng|thư|thiếp|công pháp|tài liệu'),
 ('Chưa có khung', 'Linh dược / cây quả', 'thảo|hoa|quả|quả thực|chi|sâm|linh dược|linh thảo|trúc|mộc|thụ|liên|liên tử|linh quả|linh mộc|dược thảo|căn|đằng|hạt giống'),
 ('Chưa có khung', 'Phù lục', 'phù|phù lục|linh phù|phù bảo|phù triện|bảo phù'), ('Chưa có khung', 'Lệnh bài / ngọc bài', 'lệnh bài|lệnh|bài|ngọc bài|tín vật|lệnh phù|thẻ bài'), ('Chưa có khung', 'Ngọc bội', 'ngọc bội|bội|ngọc quyết'),
 ('Chưa có khung', 'Túi / hộp chứa', 'túi trữ vật|túi|đại|trữ vật đại|trữ vật|linh thú đại|nang|hộp|hạp|ngọc hạp|vòng tay trữ vật|trữ vật trạc|hộp ngọc|hộp gỗ|vật chứa|rương|quan tài'),
 ('Chưa có khung', 'Khoáng / vật liệu', 'thạch|tinh thạch|linh thạch|tinh|ngọc|kim|thiết|đồng|sa thạch|vật liệu|khóang thạch|khoáng thạch|nguyên liệu|cốt|giác|lân|vũ|lông|sừng|xương|tài liệu luyện khí|sừng|da|tơ|ti|thổ|băng|noãn'),
 ('Chưa có khung', 'Dịch / tửu / trà', 'dịch|thủy|tửu|trà|lộ|nhũ|huyết|linh dịch|linh tửu|linh trà|linh nhũ|tuyền|tương|chân huyết'), ('Chưa có khung', 'Yêu đan / nội đan', 'yêu đan|nội đan|ma hạch|tinh hạch'),
 ('Chưa có khung', 'Lửa / lôi / linh khí', 'thần lôi|lôi|thần quang|tà quang|nhị khí|âm khí|hỏa|diễm|linh hỏa|băng diễm|hoả'), ('Chưa có khung', 'Khôi lỗi (đã làm ở K7)', 'khôi lỗi|con rối|nhân ngẫu'),
 ('Chưa có khung', 'Cánh (sí)', 'sí|cánh|song sí'), ('Chưa có khung', 'Dây / roi / khóa', 'tác|dây|roi|tiên|khóa|tỏa|liên hoàn|tỏa liên|thằng|xích sắt'), ('Chưa có khung', 'Nhạc khí / bút', 'cầm|tiêu|địch|sáo|bút|trống|tỳ bà|đàn'), ('Chưa có khung', 'Thoi (toa)', 'toa|thoa'), ('Chưa có khung', 'Cửa / nhà / nơi chốn', 'môn|ốc|động phủ|trì|cung điện'),
 ('Chưa có khung', 'Mặt nạ / mũ', 'mặt nạ|mũ|quan|khôi|nạ'),
]
TU = [(w, n, k) for n, k, r in LUAT for w in r.split('|')]
def tim(s, cuoi=True):
    """Từ khoá nằm gần cuối nhất; cùng vị trí kết thúc thì lấy cụm dài hơn."""
    tot = None
    for w, n, k in TU:
        for m in re.finditer(r'(?<!\w)' + re.escape(w) + r'(?!\w)', s):
            v = (m.end(), len(w)) if cuoi else (-m.start(), len(w))
            if tot is None or v > tot[0]: tot = (v, n, k)
    return tot and tot[1:]
def loai(ten, typ):
    t = re.sub(r'\(.*?\)', '', nfc(ten)).split(' / ')[0].strip()
    # tên riêng Hán Việt viết hoa: danh từ chính ở cuối; tên tả thuần Việt (viết thường): danh từ chính ở đầu
    if nfc(typ) in ('pháp khí', 'pháp bảo', 'cổ bảo'): t = re.sub(r'(cổ bảo|pháp khí|pháp bảo)', '', t)
    r = tim(t, cuoi=bool(re.search(r'\b[A-ZĐÂÔÊƯƠÁÀÍ]', ten)) or len(t.split()) <= 2)
    # vật liệu, đan, linh dược... mà type nói rõ thì theo type
    ty = tim(nfc(typ), False)
    if ty and ty[0] == 'Chưa có khung' and nfc(typ) not in ('tài liệu', 'vật chứa', 'tín vật', 'công pháp'): return ty
    return r or ty or ('Chưa rõ', 'Chưa rõ dáng')
def hang(n): return 'A' if n >= 10 else 'B' if n >= 5 else 'C' if n >= 3 else 'D' if n == 2 else 'E'
if __name__ == '__main__':
    c = sqlite3.connect(f'file:{D.parent.parent}/data/pntt.db?mode=ro', uri=True)
    co = {r[0] for r in c.execute('select ref_id from appearances union select subj_id from life_looks')}
    ds = []
    for i, ten, typ, n, fl, ex in c.execute("select id,name,type,n_batches,flags,extra from entities where etype='item'"):
        if re.search('hidden|generic', fl or ''): continue
        nh, kh = loai(ten, typ)
        ds.append((hang(n or 1), -(n or 1), nh, kh, i, ten, typ, 'có' if i in co else '-', 'HL' if 'owner:Hàn Lập' in (ex or '') else '-'))
    ds.sort(key=lambda r: (r[1], r[3], r[5]))
    (D / 'phan-loai.tsv').write_text('hang\tso_lo\tnhom\tkhung\tid\tten\ttype\tngoai_hinh\than_lap\n' + '\n'.join('\t'.join((r[0], str(-r[1]), *r[2:])) for r in ds) + '\n', encoding='utf-8')
    print('tổng', len(ds))
    for g, ten in zip('ABCDE', ('>=10 lô', '5-9', '3-4', '2', '1')):
        x = [r for r in ds if r[0] == g]
        print(g, ten, len(x), '| có khung', sum(r[2] not in ('Chưa có khung', 'Chưa rõ') for r in x), '| chưa khung', sum(r[2] == 'Chưa có khung' for r in x), '| chưa rõ', sum(r[2] == 'Chưa rõ' for r in x), '| có ngoại hình', sum(r[7] == 'có' for r in x), '| Hàn Lập', sum(r[8] == 'HL' for r in x))
    bang = collections.defaultdict(collections.Counter)
    for r in ds: bang[(r[2], r[3])][r[0]] += 1
    for (n, k), v in sorted(bang.items(), key=lambda t: -sum(t[1].values())):
        print(f'{sum(v.values()):5d}  {k:26s} {n:18s}', ' '.join(f'{g}{v[g]}' for g in 'ABCDE'))
