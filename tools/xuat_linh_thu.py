"""Xuất hình linh thú, linh trùng (design/k7-linh-thu) ra web: mỗi con 1 SVG nền trong suốt, có viền sáng + mốc hiện hình.

  .venv/bin/python -B tools/xuat_linh_thu.py    -> web/static/linhthu/<id>.svg, web/linh-thu.json {id: read_order bắt đầu hiện}

HINH: id thực thể -> (tên trong DB, hàm vẽ, mốc). Mốc = read_order đầu tiên truyện tả đúng dáng trong hình (chống lộ truyện);
đọc chương gốc để đặt mốc, đừng chỉ dựa vào câu tả đầu tiên. Dừng lỗi nếu id không có, đã gộp, đổi tên, hoặc mốc sớm hơn lần xuất hiện đầu.
Khung nhìn vuông 440, đặt giữa theo phần nhìn thấy của hình (đo bằng một lần chụp, cần Google Chrome và Pillow).
"""
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'web/static/linhthu'
sys.path.insert(0, str(ROOT / 'design/k7-linh-thu'))
import dot1 as d1  # noqa: E402
import dot1_lai as dl  # noqa: E402
import linh_thu as lt  # noqa: E402

HINH = {
    'x00001': ('Phệ Kim Trùng', lt.phe_kim_trung, 863),         # con thành thục, vàng kim, lần đầu lộ diện (của người Đột Ngột)
    'x00002': ('Đề Hồn Thú', lt.de_hon, 608),                   # lông đổi từ trắng bạc sang đen
    'x00003': ('Báo Lân Thú', dl.bao_lan, 1690),                # có sừng bạc
    'x00004': ('Lục Dực Sương Công', lt.suong_cong, 1230),      # đủ sáu cánh; ở 1157 mới có bốn
    'x00006': ('Phệ Linh Hỏa Điểu', lt.hoa_dieu, 1343),
    'x00014': ('Mặc Giao', lt.mac_giao, 203),                   # hoá giao, mọc sừng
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
    'x00093': ('Tử Văn Phệ Kim Trùng', d1.tu_van, 1801),
    'x00097': ('Hợp Tức thú', d1.hop_tuc, 1846),
    'x00099': ('Hoàng Lương thạch linh', d1.thach_linh, 1873),  # lộ mắt thứ ba màu đỏ
    'x00102': ('Thanh Loan', d1.thanh_loan, 2012),
    'x00104': ('Thiên Long', d1.thien_long, 2076),              # hư ảnh; trước đó chỉ nhắc tên
    'x00106': ('Ngụy Phệ Kim Trùng Vương', d1.nguy_vuong, 2140),
    'x00107': ('Xa Khấp Tử', d1.xa_khap, 2209),
    'x00148': ('Toan Lang Thú', dl.toan_lang, 1209),
    'x00217': ('Tam Thủ Ma Giao', d1.tam_thu, 2041),            # hắc giao ba đầu hiện thân
}
CO = 440
HAO = (f'<defs><filter id="hao" filterUnits="userSpaceOnUse" x="-{CO // 2 + 10}" y="-{CO + 10}" width="{CO + 20}" height="{CO + 60}" color-interpolation-filters="sRGB">'
       '<feMorphology in="SourceAlpha" operator="dilate" radius="7"/><feGaussianBlur stdDeviation="1" result="b"/>'
       '<feFlood flood-color="#F1ECE0" flood-opacity=".95"/><feComposite in2="b" operator="in" result="h"/>'
       '<feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')


def ruot(s):
    """Bóng dưới chân để ngoài viền sáng."""
    bong, than = re.match(r'(<ellipse[^>]*/>|<g[^>]*><ellipse[^>]*/></g>)?(.*)', s, re.S).groups()
    return f'{HAO}{bong or ""}<g filter="url(#hao)">{than}</g>'


def do(ds):
    """{id: (tâm x, tâm y)} của phần nhìn thấy, đo từ một ảnh chụp chung."""
    M = 600                                             # ô đo rộng hơn khung để biết hình có tràn không
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        o = ''
        for n, (i, s) in enumerate(ds.items()):
            (t / f'{i}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-{M // 2} -{M - 100} {M} {M}">{s}</svg>', encoding='utf8')
            o += f'<img src="{i}.svg" width="{M}" height="{M}" style="position:absolute;left:0;top:{n * M}px">'
        (t / 'a.html').write_text(f'<body style="margin:0;background:#0f0">{o}', encoding='utf8')
        subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', f'--user-data-dir={t / "p"}', '--timeout=4000',
                        f'--window-size={M},{M * len(ds)}', f'--screenshot={t / "a.png"}', f'file://{t / "a.html"}'], capture_output=True, timeout=60, check=True)
        anh = Image.open(t / 'a.png').convert('RGB')
        ra = {}
        for n, i in enumerate(ds):
            r, g, b = anh.crop((0, n * M, M, n * M + M)).split()
            x0, y0, x1, y1 = Image.merge('RGB', (r, g.point(lambda v: 255 - v), b)).convert('L').point(lambda v: 255 if v > 24 else 0).getbbox()
            if max(x1 - x0, y1 - y0) > CO:
                sys.exit(f'{i} tràn khung {CO}: {x1 - x0}x{y1 - y0}')
            ra[i] = ((x0 + x1) / 2 - M / 2, (y0 + y1) / 2 - (M - 100))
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
    tam = do(ds)
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('x*.svg'):
        if f.stem not in ds:
            f.unlink()
    for i, s in ds.items():
        x, y = tam[i]
        s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x - CO / 2:g} {y - CO / 2:g} {CO} {CO}">{s}</svg>'
        f = OUT / f'{i}.svg'
        if not f.exists() or f.read_text(encoding='utf8') != s:      # giữ mtime khi hình không đổi (?v= dùng mtime)
            f.write_text(s, encoding='utf8')
    (ROOT / 'web/linh-thu.json').write_text(json.dumps({i: HINH[i][2] for i in ds}, separators=(',', ':')) + '\n', encoding='utf8')
    print(len(ds), 'hình;', sum(f.stat().st_size for f in OUT.glob('*.svg')) // 1024, 'KB')


if __name__ == '__main__':
    main()
