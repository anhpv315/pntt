"""Xuất hình nhân vật chibi (design/k6-nhan-vat) ra web: mỗi người 1 SVG nền trong suốt + mốc hiện hình.

  python -B tools/xuat_hinh.py [--doi-id]    -> web/static/nhanvat/<id>.svg, web/hinh.json {id: read_order bắt đầu hiện}
                                     web/static/nhanvat/bong-<dáng>.svg, web/bong.json {id: dáng}

Hình bóng chung (user chốt 2026-12-24): người trong danh sách web chưa có hình, hoặc hình chưa tới mốc.
Không dùng bóng người cho thú, nhóm người, đồ vật (KHONG_BONG) và người có hình nhưng gốc không phải người (bóng sẽ lộ trước hoá hình).

Mốc hiện hình (tránh lộ trước nội dung):
  - câu tả trải <= 10 chương: chương của câu tả cuối cùng; trải dài hơn: câu tả đầu tiên
  - MOC ghi đè khi hình vẽ dùng chi tiết chỉ lộ về sau (chân thân, hoá hình, đổi dạng). Đơn vị: read_order.
Căn giữa theo chiều dọc: đọc design/k6-nhan-vat/can-giua.json (đo bằng tools/do_hinh.py; thêm hình mới thì đo rồi xuất lại).
Chạy lại sau khi sửa hình hoặc gộp/tách nhân vật. Dừng lỗi nếu id không có trong DB, hai hình trùng id,
hoặc một hình đã xuất nay tra ra người khác (so design/k6-nhan-vat/hinh-id.json, G-125). Hình đổi người có chủ ý: thêm --doi-id.
"""
import json
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
K6 = ROOT / 'design/k6-nhan-vat'
OUT = ROOT / 'web/static/nhanvat'
sys.path.insert(0, str(K6))
import bong  # noqa: E402
import canh_phong_loi  # noqa: E402
import de_nhi_nguyen_anh  # noqa: E402
import han_lap_lvt  # noqa: E402
import luot_lon  # noqa: E402
import ve_nhan_vat as v  # noqa: E402

# (tên hình, bảng) -> id khi tra theo tên không ra đúng người
ID = {('Bạch Quả', 19): 'c03645', ('Trần Xảo Thiến', 6): 'c00112', ('Trần Xảo Thiên', 23): 'c01457',
      ('Phong tiên sư', 7): 'c00204', ('Phong Nhạc', 10): 'c00252', ('Từ tiên sư', 13): 'c00140',
      ('Tú tiên sư', 23): 'c01538', ('Phú lão', 16): 'c00469', ('Phù lão', 20): 'c00507',
      ('Tiểu Hắc (tiệm luyện khí)', 14): 'c03636', ('Tư chưởng quỹ (Khung Vũ Cát)', 11): 'c03642',
      ('Chu Nho', 7): 'c00185', ('Chu Nho (Địa Uyên)', 32): 'c02338', ('Huyết Anh', 19): 'c00552', ('Huyết Ảnh', 33): 'c03489',
      ('Phù lão (Vân thành)', 32): 'c03650', ('Bạch Anh', 33): 'c03071', ('Âu Dương', 11): 'c00194',
      ('Triệu lão', 11): 'c00295', ('Yên Vũ', 40): 'c03508'}
MOC = {'Mặc Thải Hoàn': 247, 'Khúc Hồn': 78, 'Chung Linh Đạo': 216, 'Hướng Chi Lễ': 188, 'Đổng Huyên Nhi': 244,
       'Lăng Khiếu Phong': 1114, 'Ô Sửu': 399, 'Tử Linh': 402, 'Lăng Ngọc Linh': 1088, 'Hứa Vân': 540, 'Diệu Hạc': 546,
       'Phong Hi': 1197, 'Ngân Nguyệt': 619, 'Nam Lũng Hầu': 775, 'Mộc Linh Anh': 1143, 'Đệ nhị Nguyên Anh Hàn Lập': 1199, 'Vân Lộ lão ma': 744,
       'Kim lão quái': 1131, 'Nguyên Sát': 1886, 'Hàn Ly': 1058, 'Băng Phượng': 1207, 'Băng Phách': 2294,
       'Ôn Thanh': 1114, 'Điền Cầm Nhi': 1124, 'Phách Hoàng': 1733, 'Đại Nhi': 1746, 'Hắc Phượng Yêu Vương': 1732,
       'Thanh Nguyên Tử': 1789, 'Lục Túc': 1425, 'Mộc Thanh': 1442, 'Cửu Dạ': 1572, 'Huyết Quang': 1884,
       'Hắc Ngạc': 1889, 'Chi tiên': 1864, 'Thạch Côn': 1636, 'Hiểu Phong tiên tử': 1758, 'Huyết Phách': 2238,
       'Khí Linh Tử': 1715, 'Bạch Quả Nhi': 1800, 'Bảo Hoa': 1888, 'Kim Diễm Hậu': 2251, 'Báo Lân thú': 1905,
       'Niết Bàn': 2176, 'Lục Dực': 2316, 'Nguyên Yểm': 2023, 'Bích Ảnh': 2270, 'Điền Phi Nhi': 2270,
       'Hoa Thiên Kỳ': 977, 'Ngân Sí Dạ Xoa': 979, 'Lệnh Hồ lão tổ': 703, 'Liệt hỏa lão quái': 1131,
       'Tống sư điệt': 1130, 'Hợp Hoan lão ma': 839, 'Phong Tà': 2043, 'Minh Tôn': 2335, 'Mai Ngưng': 723,
       'Thiên Khuê Lang Vương': 1026, 'Oa oa': 1690, 'Hải Đại Thiếu': 1712, 'Thiên Thu thánh nữ': 1767, 'Diệp Tính': 144, 'Độc Giao': 530,
       # truyện không tả hình dáng: hiện từ lần xuất hiện đầu
       'Mã phó môn chủ (Thất Huyền môn)': 5,
       'Tiễn trưởng lão (Thất Huyền môn)': 68,
       'Phu nhân của Lý Hóa Nguyên (sư nương Hàn Lập)': 235,
       'Phong sư huynh (Hoàng Phong cốc)': 245,
       'Vương sư huynh (Lạc Vân Tông, nhóm bắt Tuyết Vân Hồ)': 590,
       'Lão giả họ Mã (trưởng lão Hạo Nhiên Tông)': 718,
       'Chung trưởng lão (Quỷ Linh Môn)': 774,
       'Trưởng lão Diệp gia (ngọc xích trắng)': 975,
       'Lục Dư Nhân (Mặc Lục tộc)': 1497,
       'Nanh huynh (Giác Xi tộc)': 1499,
       'Phụng tông chủ': 2279}

# không phải một người có dáng người: nhóm, gia tộc / thú, yêu vương, chân linh / pháp tướng, khí linh, Nguyên Anh / dáng nửa thú / ghi chú người dịch
KHONG_BONG = {f'c{i:05d}' for i in (
    141, 509, 510, 566, 747, 963, 1051, 1285, 1310, 1430, 1595, 1596, 1597, 1801, 2872,
    98, 211, 227, 280, 293, 538, 569, 583, 1830, 1831, 1838, 1843, 1959, 2126, 2127, 2252, 2258, 2276, 2489, 2625, 2682, 2684, 2707, 2709,
    3062, 3465, 3466, 3469, 3558, 92, 182, 221, 225, 379, 2342, 2901, 3249, 3344, 3596, 621, 626, 1763, 3516, 2923)}

# viền sáng mảnh ôm quanh người: hình đặt được trên cả nền đen lẫn nền trắng
# hình đổi theo cốt truyện (user chốt 2026-12-29): {id: (mốc read_order, hậu tố file, bản vẽ, hàm vẽ cánh)}
# trước mốc dùng bản trong bảng; 622 = Hàn Lập làm Thái thượng trưởng lão Lạc Vân Tông
DOI = {'c00001': (622, 'lvt', han_lap_lvt.LVT, canh_phong_loi.canh)}
HAO = ('<defs><filter id="hao" filterUnits="userSpaceOnUse" x="-204" y="-514" width="408" height="554" color-interpolation-filters="sRGB">'
       '<feMorphology in="SourceAlpha" operator="dilate" radius="7"/><feGaussianBlur stdDeviation="1" result="b"/>'
       '<feFlood flood-color="#F1ECE0" flood-opacity=".95"/><feComposite in2="b" operator="in" result="h"/>'
       '<feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')


def khung_nhin(i, nang):
    """viewBox chung 408x554, dời xuống để hình nâng lên giữa khung."""
    return f'viewBox="-204 {-514 + nang.get(i, 0)} 408 554"'


def khoa(s, ngoac=True):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').replace('đ', 'd')
    if ngoac:
        s = re.sub(r'\(.*?\)', '', s)
    return re.sub(r'\s+', ' ', s).strip()


def net_theo_ti_le(s):
    """Bỏ non-scaling-stroke (thu nhỏ hình thì viền vẫn dày 4px, đen kịt); chia sẵn độ dày cho tỉ lệ các <g> bao ngoài."""
    chong = [1.0]

    def ti_le(tag):
        k = 1.0
        for a in re.findall(r'scale\(([^)]*)\)', tag):
            x = [abs(float(t)) for t in re.split(r'[ ,]+', a.strip())]
            k *= (x[0] * x[-1]) ** .5
        return k

    def doi(m):
        tag = m[0]
        if tag == '</g>':
            chong.pop()
            return tag
        k = chong[-1] * ti_le(tag)
        if tag.startswith('<g') and not tag.endswith('/>'):
            chong.append(k)
        if 'non-scaling-stroke' in tag:
            tag = tag.replace(' vector-effect="non-scaling-stroke"', '')
            tag = re.sub(r'stroke-width="([\d.]+)"', lambda w: f'stroke-width="{float(w[1]) / k:.3g}"', tag)
        return tag
    s = re.sub(r'<[^>]+>', doi, s)
    assert len(chong) == 1 and 'non-scaling' not in s
    return s


def main():
    db = sqlite3.connect(f"file:{ROOT / 'data/pntt.db'}?mode=ro", uri=True)
    red = dict(db.execute('SELECT old_id, new_id FROM char_redirect'))
    first = dict(db.execute('SELECT id, first_ro FROM characters'))
    ten = {}
    for ngoac in (False, True):                         # khớp cả ngoặc trước, rồi mới bỏ ngoặc
        for sql in ('SELECT id, name FROM characters ORDER BY id', 'SELECT char_id, name FROM character_names ORDER BY char_id'):
            for i, n in db.execute(sql):
                ten.setdefault(khoa(n, ngoac), i)
    hang = {khoa(x['ten'], False): x['id'] for x in json.loads((K6 / 'hang-doi/hang-doi.json').read_text(encoding='utf8'))}
    parts = {}
    for i, ro, kind in db.execute('SELECT ref_id, ro, kind FROM appearance_parts'):
        parts.setdefault(i, []).append((kind == 'temp', ro))

    nguoi = [(c, 0) for c in v.NV] + [(c, k) for k, (_, ds) in sorted(luot_lon.BANG.items()) for c in ds] + [(de_nhi_nguyen_anh.DNNA, 0)]
    hinh, svg, loi, id_ten, hinh_id = {}, {}, [], {}, {}
    dung = set()
    can = K6 / 'can-giua.json'
    nang = json.loads(can.read_text(encoding='utf8')) if can.exists() else {}
    for c, bang in nguoi:
        cid = ID.get((c.ten, bang)) or hang.get(khoa(c.ten, False)) or ten.get(khoa(c.ten, False)) or ten.get(khoa(c.ten))
        cid = red.get(cid, cid)
        if cid not in first:
            loi.append(f'không có id: {c.ten} (bảng {bang})')
            continue
        if cid in hinh:
            loi.append(f'trùng id {cid}: {c.ten} (bảng {bang})')
            continue
        ros = [ro for tam, ro in parts.get(cid, ()) if not tam] or [ro for _, ro in parts.get(cid, ())]
        if c.ten in MOC:
            moc = MOC[c.ten]
            dung.add(c.ten)
        elif ros:
            moc = max(ros) if max(ros) - min(ros) <= 10 else min(ros)
        else:
            loi.append(f'không có câu tả để đặt mốc: {c.ten} {cid}')
            continue
        id_ten[cid] = c.ten
        hinh_id[f'{c.ten}|{bang}'] = cid
        hinh[cid] = max(moc, first[cid] or 0)
        svg[cid] = net_theo_ti_le(f'<svg xmlns="http://www.w3.org/2000/svg" {khung_nhin(cid, nang)}>{HAO}<ellipse rx="{112 * c.vai[0]:g}" ry="14" '
                                  f'fill="#808080" opacity=".28"/><g filter="url(#hao)"><g transform="scale({c.co})">{v.A(c)}</g></g></svg>')
    doi = {}
    for cid, (moc, duoi, c, canh) in DOI.items():
        # cánh rộng hơn khung chung: nới khung 1,3 lần (giữ tỉ lệ, chân vẫn đúng chỗ); cánh nằm ngoài viền sáng để aura không bị viền trắng
        k = 1.3
        khung = f'viewBox="{-204 * k:g} {(-514 + nang.get(cid, 0)) * k:g} {408 * k:g} {554 * k:g}"'
        svg[f'{cid}-{duoi}'] = net_theo_ti_le(f'<svg xmlns="http://www.w3.org/2000/svg" {khung}>{HAO.replace('x="-204"', 'x="-270"').replace('width="408"', 'width="540"')}'
                                              f'<ellipse rx="{112 * c.vai[0]:g}" ry="14" fill="#808080" opacity=".28"/><g transform="scale({c.co})">{canh()}</g>'
                                              f'<g filter="url(#hao)"><g transform="scale({c.co})">{v.A(c)}</g></g></svg>')
        doi[cid] = [moc, f'{cid}-{duoi}']
    khoa_id = K6 / 'hinh-id.json'                      # {tên|bảng: id} của lần xuất trước
    cu = json.loads(khoa_id.read_text(encoding='utf8')) if khoa_id.exists() else {}
    if '--doi-id' not in sys.argv:
        loi += [f'hình đổi người: {k} {red.get(cu[k], cu[k])} -> {i} (đúng ý thì chạy lại với --doi-id, sai thì ghi id vào ID)'
                for k, i in hinh_id.items() if k in cu and red.get(cu[k], cu[k]) != i]
    loi += [f'MOC thừa: {t}' for t in MOC if t not in dung]
    if loi:
        sys.exit('\n'.join(loi))
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('c*.svg'):
        if f.stem not in svg:
            f.unlink()
    for cid, s in svg.items():
        f = OUT / f'{cid}.svg'
        if not f.exists() or f.read_text(encoding='utf8') != s:   # giữ mtime khi hình không đổi (?v= dùng mtime)
            f.write_text(s, encoding='utf8')
    khoa_id.write_text(json.dumps(dict(sorted(hinh_id.items())), ensure_ascii=False, indent=0) + '\n', encoding='utf8')
    (ROOT / 'web/hinh.json').write_text(json.dumps(dict(sorted(hinh.items())), separators=(',', ':')) + '\n', encoding='utf8')
    (ROOT / 'web/hinh-doi.json').write_text(json.dumps(doi, separators=(',', ':')) + '\n', encoding='utf8')
    bongs = {}
    for i, gt, toc in db.execute('SELECT id, gender, race FROM web_char ORDER BY id'):
        toc = (toc or '').strip().lower()
        nguoi_that = toc.startswith(('nhân', 'người', 'phàm nhân')) or (not toc and id_ten.get(i) not in MOC)
        if i in KHONG_BONG or (i in hinh and not nguoi_that):
            continue
        bongs[i] = {'nam': 'nam', 'nữ': 'nu'}.get((gt or '').strip().lower(), 'trum')
    for d in bong.DANG:
        s = net_theo_ti_le(f'<svg xmlns="http://www.w3.org/2000/svg" {khung_nhin(f'bong-{d}', nang)}>{HAO}{bong.DEFS}<g filter="url(#hao)">{bong.bong(d)}</g></svg>')
        f = OUT / f'bong-{d}.svg'
        if not f.exists() or f.read_text(encoding='utf8') != s:
            f.write_text(s, encoding='utf8')
    (ROOT / 'web/bong.json').write_text(json.dumps(bongs, separators=(',', ':')) + '\n', encoding='utf8')
    print(sum(i not in hinh for i in bongs), 'người dùng bóng vì chưa có hình;', sum(i in hinh for i in bongs), 'người dùng bóng trước mốc hiện hình')
    print(len(hinh), 'hình,', sum(map(len, svg.values())) // 1024, 'KB')


if __name__ == '__main__':
    main()
