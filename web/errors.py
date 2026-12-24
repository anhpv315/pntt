"""Thông báo lỗi PNTTWIKI (K3 đợt 2, mục 3): một nguồn chữ cho app, guard và trang lỗi Caddy.

Người dùng chỉ thấy thông báo trung tính, giọng đồng môn (đạo hữu / tại hạ); traceback chỉ ghi log server.
- Trình duyệt: HTML (trong app dùng msg.html qua base.html; ở guard/khi DB lỗi dùng `lite_html`, không chạm DB).
- `/api/...`: JSON {"error": <mã>, "message": <câu thông báo>}.
"""
import base64
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# mã -> (status, tiêu đề, câu thông báo). Chữ do user chốt 2026-12-23 (changelog 2026-12-23-ke-hoach-g036-k3.md).
MSG = {
    'not_found': (404, 'Không thấy ngọc giản',
                  'Đạo hữu, tại hạ lục khắp Tàng Kinh Các mà không thấy ngọc giản này. Có lẽ đường dẫn có chỗ sai.'),
    'slow_down': (429, 'Xin chậm tay một chút',
                  'Đạo hữu xin chậm tay một chút, trận pháp cần vài hơi thở để hồi linh lực.'),
    'daily_limit': (429, 'Tàng Kinh Các tạm khép cửa',
                    'Hôm nay đạo hữu đã tra cứu rất nhiều. Tàng Kinh Các tạm khép cửa với đạo hữu đến giờ Tý, '
                    'mai lại ghé nhé.'),
    'chua_chon_moc': (428, 'Chưa chọn mốc chương',
                      'Đạo hữu chưa cho tại hạ biết đã đọc tới đâu. Chọn mốc chương trước để khỏi lộ tình tiết.'),
    'busy': (503, 'Tàng Kinh Các đang đông khách',
             'Tàng Kinh Các đang đông khách, tại hạ xoay xở không kịp. Đạo hữu đợi chốc lát rồi thử lại.'),
    'server_error': (500, 'Trận pháp trục trặc',
                     'Trận pháp vừa trục trặc, tại hạ đã ghi nhận. Đạo hữu thử lại sau giây lát.'),
    'maintenance': (502, 'Đang bế quan tu sửa',
                    'Tàng Kinh Các đang bế quan tu sửa, đạo hữu quay lại sau ít phút.'),
    # tự đặt (không có trong bảng user chốt): UA máy cào bị chặn
    'bot': (403, 'Không tiếp khách máy',
            'Tàng Kinh Các không tiếp khách là máy cào tự động. Đạo hữu là người thì mở bằng trình duyệt thường nhé.'),
}

# status HTTP -> mã thông báo (405/422 thường do đường dẫn/tham số sai: coi như không tìm thấy)
BY_STATUS = {404: 'not_found', 405: 'not_found', 422: 'not_found', 428: 'chua_chon_moc', 429: 'slow_down',
             403: 'bot', 503: 'busy', 500: 'server_error', 502: 'maintenance', 504: 'maintenance'}


def code_of(status):
    return BY_STATUS.get(status, 'server_error' if status >= 500 else 'not_found')


def wants_json(path):
    return path.startswith('/api/')


def json_body(code):
    return json.dumps({'error': code, 'message': MSG[code][2]}, ensure_ascii=False).encode('utf-8')


def _asset(name):
    try:
        return f"/static/{name}?v={int(os.path.getmtime(os.path.join(HERE, 'static', name)))}"
    except OSError:
        return f'/static/{name}'


def _tran():
    """Trận pháp sau lệnh bài: vòng ngoài (vạch khắc + bát quái) và sao tám cánh trong; màu theo currentColor."""
    tick = ''.join('<path d="M0-%d V-190" transform="rotate(%d)"/>' % (180 if k % 3 else 174, k * 5) for k in range(72))
    # bát quái, thứ tự Tiên Thiên: 1 = hào dương (liền), 0 = hào âm (đứt), kể từ trong ra
    que = []
    for k, bits in enumerate(('111', '011', '010', '001', '000', '100', '101', '110')):
        hao = ''.join('<path d="%s"/>' % (f'M-15 {y}H15' if h == '1' else f'M-15 {y}H-4M4 {y}H15')
                      for h, y in zip(bits, (-146, -154, -162)))
        que.append('<g transform="rotate(%d)">%s</g>' % (k * 45, hao))
    return ('<svg class="tran" viewBox="-200 -200 400 400" aria-hidden="true">'
            '<g class="tran-ngoai"><circle r="194"/><circle class="dam" r="172"/>%s<g class="que">%s</g></g>'
            '<g class="tran-trong"><circle r="134"/><path d="M-92-92H92V92H-92Z"/>'
            '<path d="M-92-92H92V92H-92Z" transform="rotate(45)"/></g></svg>' % (tick, ''.join(que)))


TRAN = _tran()
THU_LAI, VE_NHA = ('', 'Thử lại'), ('/', 'Về trang Hành trình')
# mã -> các nút (href, chữ); nút đầu là nút chính. Hết lượt trong ngày / máy cào: bấm gì cũng bị chặn nên không có nút.
NUT = {'not_found': (VE_NHA, ('/tim', 'Tìm kiếm')), 'chua_chon_moc': (VE_NHA,), 'slow_down': (THU_LAI, VE_NHA),
       'busy': (THU_LAI, VE_NHA), 'server_error': (THU_LAI, VE_NHA), 'maintenance': (THU_LAI,)}
LOGO = {'ngoc': 'brand/logo-xanh.svg', 'ma': 'brand/logo-do.svg'}


def medal(themes=('ngoc', 'ma'), src=_asset):
    """Lệnh bài lớn giữa trận pháp. Trong app nhúng cả 2 theme (đổi theme tại chỗ), trang nhẹ chỉ 1."""
    return '<div class="err-an">%s%s</div>' % (TRAN, ''.join(
        '<img class="err-logo %s" src="%s" alt="" width="168" height="216">' % (t, src(LOGO[t])) for t in themes))


def section(code, themes=('ngoc', 'ma'), src=_asset, them=''):
    """Khối nội dung trang lỗi, dùng chung cho msg.html, trang nhẹ và trang Caddy."""
    status, title, text = MSG[code]
    nut = ''.join('<a class="btn%s" href="%s">%s</a>' % (' ghost' if i else '', h, c)
                  for i, (h, c) in enumerate(NUT.get(code, ())))
    return ('<section class="err" data-code="%s">%s<div class="err-chu"><h1>%s</h1><p>%s</p>%s%s'
            '<p class="err-ma">Mã lỗi %d</p></div></section>'
            % (code, medal(themes, src), html.escape(title), html.escape(text), them,
               '<div class="err-nut">%s</div>' % nut if nut else '', status))


def _read(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return f.read()


WORDMARK = re.sub(r'\{#.*?#\}', '', _read('templates/_wordmark.html'), flags=re.S).strip()
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700'
         '&amp;family=Mali:wght@700&amp;display=swap&amp;subset=vietnamese">')
FX = ('<div class="fx" aria-hidden="true"><i class="ngoc bb-r"></i><i class="ngoc bb-l"></i>%s'
      '<i class="ma sl-r"></i><i class="ma sl-l"></i></div>'
      % ''.join('<i class="ngoc st st%d"></i>' % k for k in range(1, 8)))


def _trang(code, theme, css, src, head='', them='', dau=''):
    return ('<!DOCTYPE html>\n<html lang="vi" data-theme="%s"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
            '<meta name="theme-color" content="%s">%s<title>%s · PNTTWIKI</title>%s%s</head>'
            '<body class="err-page"><div class="tex" aria-hidden="true"></div>'
            '<header class="top"><a class="brand" href="/" aria-label="PNTTWIKI, về trang chính">%s'
            '<span class="brand-text"><span class="wm">%s</span><small>Bách Khoa Toàn Thư</small></span></a></header>'
            '<div class="stage">%s<main class="page">%s</main></div></body></html>'
            % (theme, '#0d0e12' if theme == 'ma' else '#15322b', head, html.escape(MSG[code][1]), FONTS, css,
               dau, WORDMARK, FX, section(code, (theme,), src, them)))


def lite_html(code, theme='ngoc'):
    """Trang lỗi nhẹ: không DB, không script (khỏi cần nonce), dùng site.css nên cùng giao diện 2 theme."""
    theme = 'ma' if theme == 'ma' else 'ngoc'
    dau = '<img class="brand-mark %s" src="%s" alt="" width="45" height="58">' % (
        theme, _asset('brand/logo-do.svg' if theme == 'ma' else 'brand/logo-trang.svg'))
    icon = '<link rel="icon" type="image/svg+xml" href="%s">' % _asset(
        'brand/logo-nho-do.svg' if theme == 'ma' else 'brand/logo-nho-xanh.svg')
    return _trang(code, theme, '<link rel="stylesheet" href="%s">' % _asset('site.css'), _asset, icon, dau=dau).encode('utf-8')


def standalone_html(theme):
    """Trang bế quan cho Caddy khi app sập: nhúng sẵn CSS + hình vì lúc đó không lấy được /static.
    Sinh file bằng tools/xuat_trang_loi.py (deploy.sh tự gọi)."""
    def data(name):
        return 'data:image/svg+xml;base64,' + base64.b64encode(_read('static/' + name).encode('utf-8')).decode()
    bo = 'slash-|smoke' if theme == 'ngoc' else 'bamboo-|strike-|paper'   # hình của theme kia: bỏ cho nhẹ
    css = re.sub(r'/\*.*?\*/', '', _read('static/site.css'), flags=re.S)
    css = re.sub(r'url\((fx/[^)]+)\)', lambda m: 'none' if re.search(bo, m[1]) else 'url(%s)' % data(m[1]), css)
    return _trang('maintenance', theme, '<style>%s</style>' % css, data, '<meta http-equiv="refresh" content="30">',
                  '<p>Trang tự thử lại sau mỗi 30 giây.</p>')


def theme_of_cookie(raw):
    return 'ma' if 'theme=ma' in (raw or '') else 'ngoc'
