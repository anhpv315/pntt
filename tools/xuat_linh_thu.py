"""Xuất hình linh thú, linh trùng (design/k7-linh-thu) ra web: mỗi con 1 SVG nền trong suốt, có viền sáng + mốc hiện hình.

  .venv/bin/python -B tools/xuat_linh_thu.py    -> web/static/linhthu/<id>.svg, web/linh-thu.json {id: read_order bắt đầu hiện}

HINH: id thực thể -> (tên trong DB, hàm vẽ, mốc). Mốc = read_order đầu tiên truyện tả đúng dáng trong hình (chống lộ truyện);
đọc chương gốc để đặt mốc, đừng chỉ dựa vào câu tả đầu tiên. Dừng lỗi nếu id không có, đã gộp, đổi tên, hoặc mốc sớm hơn lần xuất hiện đầu.
Khung nhìn vuông 440 (CO_WEB chỉnh cỡ từng con), đặt giữa theo phần nhìn thấy của hình (đo bằng một lần chụp, cần Google Chrome và Pillow).
"""
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'web/static/linhthu'
sys.path.insert(0, str(ROOT / 'design/k7-linh-thu'))
import dot1 as d1  # noqa: E402
import dot1_lai as dl  # noqa: E402
import dot2 as d2  # noqa: E402
import dot_bu as bu  # noqa: E402
import trung_moi as tm  # noqa: E402
import linh_thu as lt  # noqa: E402
import dot4 as d4  # noqa: E402
import khung as K  # noqa: E402

HINH = {
    'x00001': ('Phệ Kim Trùng', lt.phe_kim_trung, 863),         # con thành thục, vàng kim, lần đầu lộ diện (của người Đột Ngột)
    'x00002': ('Đề Hồn Thú', lt.de_hon, 608),                   # lông đổi từ trắng bạc sang đen
    'x00003': ('Báo Lân Thú', dl.bao_lan, 1690),                # có sừng bạc
    'x00004': ('Lục Dực Sương Công', lt.suong_cong, 1230),      # đủ sáu cánh; ở 1157 mới có bốn
    'x00006': ('Phệ Linh Hỏa Điểu', lt.hoa_dieu, 1343),
    'x00014': ('Mặc Giao', d2.mac_giao_trang, 203),            # hoá giao: thân trắng không vảy, sừng đen (G-129)
    'x00016': ('Huyết Ngọc Tri Chu', lt.huyet_ngoc, 392),       # thân trong như ngọc
    'x00020': ('Hỏa Thiềm thú', lt.hoa_thiem, 784),
    # đợt 1 (B5)
    'x00007': ('Thiên Phượng', d1.thien_phuong, 1896),
    'x00008': ('Kim Mao Cự Viên', d1.kim_mao_vien, 1742),
    'x00010': ('Sơn Nhạc Cự Viên', d1.son_nhac, 1849),
    'x00011': ('Cự Viên', d1.cu_vien, 519),
    'x00015': ('Sư Cầm Thú', d1.su_cam, 960),
    'x00019': ('Kim Ti Tằm', d1.kim_ti_tam, 466),
    'x00021': ('Thổ Giáp Long', d1.tho_giap, 898),
    'x00023': ('Chân Long', d1.chan_long, 1315),                # đầu rồng vàng, sừng như cây nhỏ
    'x00025': ('Linh Tê Khổng Tước', d1.linh_te, 972),
    'x00026': ('Minh Lôi Thú', dl.minh_loi, 1427),
    'x00027': ('Ám thú vương', dl.am_vuong, 1619),
    'x00028': ('Bát Túc Ma Tích', d1.bat_tuc, 1986),            # ở 1950 mới chỉ nhắc tên
    'x00030': ('Vân sí điểu', d1.van_si, 40),
    'x00032': ('Anh Lý Thú', d1.anh_ly, 375),
    'x00037': ('Tuyết Vân Hồ', d1.tuyet_ho, 596),
    'x00041': ('Xích Hỏa Giao', d1.xich_hoa, 930),              # hiện bản thể
    'x00042': ('Côn Bằng', d1.con_bang, 1880),                  # ngân sắc cự bằng
    'x00043': ('Lôi thú', d1.loi_thu, 1361),
    'x00044': ('Ngũ Sắc Khổng Tước', d1.ngu_sac, 1489),
    'x00048': ('Minh Trùng', d1.minh_trung, 2142),
    'x00053': ('Âm Chi Mã', d1.am_chi_ma, 959),
    'x00057': ('Quái Nga', d1.quai_nga, 1488),                  # đầu mãng mở mắt vàng
    'x00059': ('Cửu Mục Huyết Thiềm', d1.huyet_thiem, 2274),
    'x00062': ('Bạch tri thù', d1.bach_tri, 264),
    'x00063': ('Huyễn Diễm Nga', d1.huyen_diem, 504),
    'x00065': ('Lưu Ly thú', d1.luu_ly, 510),
    'x00073': ('Du Thiên Côn Bằng', d1.du_thien, 1120),
    'x00078': ('Mặc kỳ lân', dl.mac_lan, 1560),
    'x00081': ('Kim Tủy Tinh Trùng', d1.tinh_trung, 1341),
    'x00093': ('Tử Văn Phệ Kim Trùng', tm.tu_van, 1801),                # trùng vàng, văn tự tím
    'x00097': ('Hợp Tức thú', d1.hop_tuc, 1846),
    'x00099': ('Hoàng Lương thạch linh', d1.thach_linh, 1873),  # lộ mắt thứ ba màu đỏ
    'x00102': ('Thanh Loan', d1.thanh_loan, 2012),
    'x00104': ('Thiên Long', d1.thien_long, 2262),              # ngũ trảo kim long, vảy, bốn râu; trước đó chỉ nhắc tên/hư ảnh
    'x00106': ('Ngụy Phệ Kim Trùng Vương', tm.nguy_vuong, 2140),
    'x00107': ('Xa Khấp Tử', d1.xa_khap, 2209),
    'x00148': ('Toan Lang Thú', dl.toan_lang, 1209),
    'x00217': ('Tam Thủ Ma Giao', d1.tam_thu, 2041),            # hắc giao ba đầu hiện thân
}
# đợt 2, 3 và đợt bù (user duyệt 2026-12-25): id -> (tên trong DB, tên hàm vẽ trong dot2.LO / dot_bu.DS, mốc)
VE = {n: f for ds in d2.LO.values() for n, f in ds} | dict(bu.DS)
DOT_SAU = {
    'x00018': ('khôi lỗi cự viên', 'khôi lỗi cự viên', 420),
    'x00012': ('khôi lỗi thú', 'khôi lỗi thú (đại diện)', 777),
    'x00036': ('Liệt Phong Thú', 'Liệt Phong Thú', 531),
    'x00045': ('tử huyết khôi lỗi', 'tử huyết khôi lỗi', 1423),
    'x00225': ('Tu La Thù', 'Tu La Thù', 2213),
    'x00067': ('đồng giáp luyện thi', 'đồng giáp luyện thi', 743),
    'x00071': ('thi lang', 'thi lang', 949),
    'x00074': ('La Miên Thú', 'La Miên Thú', 1121),
    'x00082': ('huyết khôi lỗi', 'huyết khôi lỗi', 1388),
    'x00083': ('huyết giao', 'huyết giao', 1392),
    'x00094': ('Già Luân Chiến Ma', 'Già Luân Chiến Ma', 1831),
    'x00095': ('Vạn Tượng Ma Kỵ', 'Vạn Tượng Ma Kỵ', 1831),
    'x00050': ('hỏa mãng', 'hỏa mãng', 467),
    'x00109': ('Song thủ vụ', 'Song thủ vụ', 244),
    'x00110': ('Ngân giáp giác mãng', 'Ngân giáp giác mãng', 171),
    'x00111': ('Huyết Tuyến Giao', 'Huyết Tuyến Giao', 173),
    'x00114': ('Kim Bối Yêu Lang', 'Kim Bối Yêu Lang', 340),
    'x00116': ('Yêu thi (Cực Âm)', 'Yêu thi (Cực Âm)', 401),
    'x00118': ('Quỷ Dạ Xoa', 'Quỷ Dạ Xoa', 430),
    'x00119': ('Thiết Hỏa Kiến', 'Thiết Hỏa Kiến', 449),
    'x00120': ('Hàn Giao', 'Hàn Giao', 470),
    'x00121': ('Ly Quy', 'Ly Quy', 469),
    'x00122': ('Thanh Cức Điểu', 'Thanh Cức Điểu', 468),
    'x00123': ('Lôi Bằng điểu', 'Lôi Bằng điểu', 531),
    'x00124': ('Âm thú', 'Âm thú', 568),
    'x00125': ('Hỏa Lân thú', 'Hỏa Lân thú', 565),
    'x00128': ('Tam Sắc Phệ Kim Trùng', 'Tam Sắc Phệ Kim Trùng', 671),
    'x00130': ('Hỏa Thiềm cổ thú', 'Hỏa Thiềm cổ thú', 784),
    'x00131': ('Thiên Hổ Thú', 'Thiên Hổ Thú', 739),
    'x00132': ('Khôi lỗi ác quỷ', 'Khôi lỗi ác quỷ', 770),
    'x00133': ('thiên lý ly', 'thiên lý ly', 776),
    'x00134': ('cự quy khôi lỗi', 'cự quy khôi lỗi', 816),
    'x00135': ('Hạo Dương Điểu', 'Hạo Dương Điểu', 898),
    'x00136': ('viên thứu', 'viên thứu', 851),
    'x00137': ('Ô phượng', 'Ô phượng', 894),
    'x00139': ('Âm Quỷ', 'Âm Quỷ', 945),
    'x00141': ('Tuyết Hống thú', 'Tuyết Hống thú', 1043),
    'x00142': ('Song vĩ nhân diện hạt', 'Song vĩ nhân diện hạt', 1062),
    'x00149': ('Địa Giao', 'Địa Giao', 1217),
    'x00150': ('Tham Linh', 'Tham Linh', 1218),
    'x00152': ('Báo Cầm Thú', 'Báo Cầm Thú', 1222),
    'x00155': ('cự lang', 'cự lang', 1227),
    'x00156': ('Thượng Cổ Cự Nhân', 'Thượng Cổ Cự Nhân', 1245),
    'x00157': ('Linh tộc', 'Linh tộc', 1242),
    'x00158': ('Thiên Mục Cự Nhân', 'Thiên Mục Cự Nhân', 1297),
    'x00159': ('Cự Tích Dịch', 'Cự Tích Dịch', 1298),
    'x00160': ('quái điểu hai đầu', 'quái điểu hai đầu', 1297),
    'x00163': ('mộc viên thú', 'mộc viên thú', 1312),
    'x00167': ('Ảnh trùng thú', 'Ảnh trùng thú', 1327),
    'x00168': ('Hắc Huyết Nghĩ', 'Hắc Huyết Nghĩ', 1329),
    'x00169': ('Xương Nô', 'Xương Nô', 1336),
    'x00173': ('Oán viên thú', 'Oán viên thú', 1378),
    'x00174': ('cự linh hoa', 'cự linh hoa', 1377),
    'x00175': ('băng sát yêu vương', 'băng sát yêu vương', 1385),
    'x00176': ('Âm giáp huyền quỷ', 'Âm giáp huyền quỷ', 1414),
    'x00177': ('La Hầu Thú', 'La Hầu Thú', 1448),
    'x00178': ('Cửu Đầu Điểu', 'Cửu Đầu Điểu', 1466),
    'x00179': ('cự giải', 'cự giải', 1472),
    'x00180': ('Song đầu ưng', 'Song đầu ưng', 1496),
    'x00186': ('ma phong', 'ma phong', 1587),
    'x00187': ('Nhân diện thứu', 'Nhân diện thứu', 1555),
    'x00189': ('Ma Yên Điểu', 'Ma Yên Điểu', 1559),
    'x00191': ('Chân linh Kỳ lân', 'Chân linh Kỳ lân', 1573),
    'x00193': ('Cự thử', 'Cự thử', 1578),
    'x00196': ('ám thú', 'ám thú', 1616),
    'x00197': ('Ngân sắc Tam nhãn ám thú', 'Ngân sắc Tam nhãn ám thú', 1663),
    'x00198': ('Phi Hồng Ngư', 'Phi Hồng Ngư', 1664),
    'x00199': ('Thạch Nguyên Quy', 'Thạch Nguyên Quy', 1688),
    'x00201': ('Huyền Vũ (cự thú của Bá Hoàng)', 'Huyền Vũ', 1727),
    'x00202': ('Bạch hạc', 'Bạch hạc', 1751),
    'x00205': ('phi xà lam sắc', 'phi xà lam sắc', 1823),
    'x00206': ('Thiên Quỷ', 'Thiên Quỷ', 1825),
    'x00207': ('Tử Mẫu Chân Ma', 'Tử Mẫu Chân Ma', 1825),
    'x00209': ('Thanh Đồng khôi lỗi', 'Thanh Đồng khôi lỗi', 1833),
    'x00214': ('Điệp Vĩ Thú', 'Điệp Vĩ Thú', 1955),
    'x00216': ('Hàn Thủy Tê', 'Hàn Thủy Tê', 2076),
    'x00220': ('Từ Quang Thú', 'Từ Quang Thú', 2125),
    'x00222': ('đàn ong đỏ', 'đàn ong đỏ', 2095),
    'x00223': ('minh trùng tự bạo', 'minh trùng tự bạo', 2153),
    'x00224': ('Giao Long trắng', 'Giao Long trắng', 2242),
    'x01253': ('cự quy (thú kéo xe Linh giới)', 'cự quy Linh giới', 1213),
    'x01255': ('Thiên Ngoại Ma Đầu (kiếp số)', 'Thiên Ngoại Ma Đầu', 2112),
}
HINH |= {i: (ten, VE[ve], moc) for i, (ten, ve, moc) in DOT_SAU.items()}


# Đợt 4: 51 lô trong design/k7-linh-thu/dot4.json. Mốc = chương muộn nhất ghi trong docstring hàm vẽ (hình có đủ chi tiết từ chương đó);
# MOC_4 đặt tay cho con mà docstring nhắc thêm chương không tả hình.
MOC_4 = {'x00715': 1491, 'x00839': 1699, 'x00840': 1715, 'x00909': 1830, 'x01030': 2014, 'x01096': 2182}


def moc_4(i, ro, doc):
    if i in MOC_4:
        return MOC_4[i]
    doc = re.sub(r'20\d\d-\d\d-\d\d', '', doc or '')
    return max([ro or 0] + [int(x) for x in re.findall(r'(?<![\dx.-])\d{2,4}(?![\d%])', doc) if (ro or 0) <= int(x) < 2500])


def dot_4():
    ra = {}
    for lo in json.loads((ROOT / 'design/k7-linh-thu/dot4.json').read_text(encoding='utf8')):
        ds = d4.lo_ds(lo['lo'])
        if len(ds) != len(lo['con']):
            sys.exit(f"{lo['lo']}: vẽ {len(ds)} con, danh sách {len(lo['con'])}")
        for con, (_, ve) in zip(lo['con'], ds):
            ra[con['id']] = (con['ten'], ve, moc_4(con['id'], con['ro'], ve.__doc__))
    return ra


D4 = dot_4()
if set(D4) & set(HINH):
    sys.exit(f'trùng id với đợt trước: {sorted(set(D4) & set(HINH))}')
HINH |= D4
CO = 440
HAO = (f'<defs><filter id="hao" filterUnits="userSpaceOnUse" x="-{CO // 2 + 10}" y="-{CO + 10}" width="{CO + 20}" height="{CO + 60}" color-interpolation-filters="sRGB">'
       '<feMorphology in="SourceAlpha" operator="dilate" radius="7"/><feGaussianBlur stdDeviation="1" result="b"/>'
       '<feFlood flood-color="#F1ECE0" flood-opacity=".95"/><feComposite in2="b" operator="in" result="h"/>'
       '<feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')


# Cỡ hiện trên web (user 2026-12-25: ô nào cũng cân nhau, giao đỡ to, long đỡ bé). 1 = cỡ vẽ; phóng to tự dừng khi chạm mép khung.
# Đặt theo diện tích thân thật trong ô; con không có tên ở đây giữ cỡ vẽ.
CO_WEB = {i: k for k, ds in {
    0.79: 'x00097',
    0.84: 'x00014 x00120 x00149',
    0.83: 'x00107',
    0.86: 'x00010 x00217',
    0.87: 'x00008 x00057 x00063 x00205',
    0.88: 'x00004 x00007 x00015 x00044 x00224',
    0.89: 'x00006 x00073',
    0.9: 'x00011 x00041 x00043 x00083 x00111',
    0.91: 'x00025 x00065 x00125',
    0.93: 'x00001 x00042 x00174 x00206',
    0.94: 'x00016 x00032 x00157',
    0.95: 'x00062 x00102 x00199',
    0.96: 'x00036 x00078',
    0.97: 'x00110 x00136 x00160',
    1.03: 'x00209',
    1.04: 'x00132',
    1.06: 'x00067 x00121',
    1.08: 'x00116 x00176',
    1.11: 'x00159 x00202 x00207',
    1.12: 'x00139',
    1.14: 'x00133 x00187',
    1.15: 'x00030',
    1.2: 'x00023 x00104',
    1.36: 'x00122',
    1.47: 'x00189',
}.items() for i in ds.split()}


def ruot(s):
    """Bóng đất để ngoài viền sáng (user 2026-12-29, G-149): bóng nằm ở nhóm con nào cũng tách ra, giữ nguyên transform của các nhóm bọc ngoài."""
    than, bong, chong, cuoi = [], [], [], 0
    for m in re.finditer(r'<(/?)([\w:-]+)([^>]*?)(/?)>', s):
        dong, ten, thuoc, tu_dong = m.groups()
        if ten == 'ellipse' and re.search(r'fill="#(?:808080|D8D1BF)"', thuoc) and not any(t in ('clipPath', 'defs', 'mask') for t, _ in chong):
            than.append(s[cuoi:m.start()])
            cuoi = m.end() if tu_dong else s.index('</ellipse>', m.end()) + 10
            x = m.group(0) if tu_dong else m.group(0)[:-1] + '/>'
            for _, a in reversed(chong):
                if a:
                    x = f'<g{a}>{x}</g>'
            bong.append(x)
        elif dong:
            if ten != 'ellipse':
                chong.pop()
        elif not tu_dong:
            chong.append((ten, ''.join(re.findall(r' (?:transform|opacity)="[^"]*"', thuoc))))
    than.append(s[cuoi:])
    return f'{HAO}{"".join(bong)}<g filter="url(#hao)">{"".join(than)}</g>'


def do_nhom(ds, cot=6):
    """Nhúng thẳng SVG vào một bảng (mỗi con một tiền tố id): Chrome trên máy Mac treo khi nạp nhiều <img> từ file."""
    M = 600                                             # ô đo rộng hơn khung để biết hình có tràn không
    W, H = M * cot, M * -(-len(ds) // cot)
    o = ''
    for n, (i, s) in enumerate(ds.items()):
        s = re.sub(r'(\bid="|url\(#|href="#)', rf'\g<1>{i}-', s)
        o += f'<svg x="{n % cot * M}" y="{n // cot * M}" width="{M}" height="{M}" viewBox="-{M // 2} -{M - 100} {M} {M}">{s}</svg>'
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / 'a.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}"><rect width="100%" height="100%" fill="#0f0"/>{o}</svg>', encoding='utf8')
        subprocess.run([K.CHROME, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={W},{H}',
                        f'--screenshot={t / "a.png"}', f'file://{t / "a.svg"}'], capture_output=True, timeout=60, check=True)
        anh = Image.open(t / 'a.png').convert('RGB')
    ra = {}
    for n, i in enumerate(ds):
        x, y = n % cot * M, n // cot * M
        r, g, b = anh.crop((x, y, x + M, y + M)).split()
        x0, y0, x1, y1 = Image.merge('RGB', (r, g.point(lambda v: 255 - v), b)).convert('L').point(lambda v: 255 if v > 24 else 0).getbbox()
        if max(x1 - x0, y1 - y0) > CO:
            print(f'{i} rộng hơn khung {CO}: {x1 - x0}x{y1 - y0}, tự thu nhỏ')
        ra[i] = ((x0 + x1) / 2 - M / 2, (y0 + y1) / 2 - (M - 100), max(x1 - x0, y1 - y0))
    return ra


def main():
    db = sqlite3.connect(f"file:{ROOT / 'data/pntt.db'}?mode=ro", uri=True)
    loi = []
    for i, (ten, _, moc) in HINH.items():
        r = db.execute('SELECT name, first_ro FROM entities WHERE id=?', (i,)).fetchone()
        if not r or r[0] != ten:
            loi.append(f'{i} {ten}: trong DB là {r and r[0]}')
        elif moc < (r[1] or 0):
            loi.append(f'{i} {ten}: mốc {moc} sớm hơn lần xuất hiện đầu {r[1]}')
    if loi:
        sys.exit('\n'.join(loi))
    ds = {i: ruot(ve()) for i, (_, ve, _) in sorted(HINH.items())}
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('x*.svg'):
        if f.stem not in ds:
            f.unlink()
    cu = {f.stem: f.read_text(encoding='utf8') for f in OUT.glob('x*.svg')}
    # hình không đổi thì giữ file (mtime dùng cho ?v=), khỏi đo lại; sửa CO_WEB thì chạy với --tat-ca
    ks = [i for i, s in ds.items() if '--tat-ca' in sys.argv or not cu.get(i, '').endswith(f'>{s}</svg>')]
    print('đo và ghi', len(ks), 'hình', flush=True)

    def ghi(nhom):
        try:
            kq = do_nhom({i: ds[i] for i in nhom})
        except subprocess.TimeoutExpired:       # nhóm nhiều quầng mờ, hoặc Chrome treo: chia đôi làm lại
            if len(nhom) == 1:
                raise
            ghi(nhom[:len(nhom) // 2]), ghi(nhom[len(nhom) // 2:])
            return
        for i, (x, y, canh) in kq.items():
            o = round(max(CO / CO_WEB.get(i, 1), canh + 4), 1) if i in CO_WEB or canh > CO else CO      # cạnh khung nhìn: rộng hơn thì hình nhỏ đi
            s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x - o / 2:g} {y - o / 2:g} {o:g} {o:g}">{ds[i]}</svg>'
            if cu.get(i) != s:
                (OUT / f'{i}.svg').write_text(s, encoding='utf8')
        print('xong', nhom[0], '-', nhom[-1], flush=True)
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(ghi, [ks[n:n + 12] for n in range(0, len(ks), 12)]))
    (ROOT / 'web/linh-thu.json').write_text(json.dumps({i: HINH[i][2] for i in ds}, separators=(',', ':')) + '\n', encoding='utf8')
    print(len(ds), 'hình;', sum(f.stat().st_size for f in OUT.glob('*.svg')) // 1024, 'KB')


if __name__ == '__main__':
    main()
