"""Thông báo lỗi PNTTWIKI (K3 đợt 2, mục 3): một nguồn chữ cho app, guard và trang lỗi Caddy.

Người dùng chỉ thấy thông báo trung tính, giọng đồng môn (đạo hữu / tại hạ); traceback chỉ ghi log server.
- Trình duyệt: HTML (trong app dùng msg.html qua base.html; ở guard/khi DB lỗi dùng `lite_html`, không chạm DB).
- `/api/...`: JSON {"error": <mã>, "message": <câu thông báo>}.
"""
import html
import json
import os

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


def lite_html(code, theme='ngoc'):
    """Trang lỗi nhẹ: không DB, không script (khỏi cần nonce), dùng site.css nên cùng giao diện 2 theme."""
    _, title, text = MSG[code]
    theme = 'ma' if theme == 'ma' else 'ngoc'
    logo = 'brand/logo-do.svg' if theme == 'ma' else 'brand/logo-trang.svg'
    return (
        '<!DOCTYPE html>\n<html lang="vi" data-theme="%s"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
        '<title>%s · PNTTWIKI</title><link rel="stylesheet" href="%s"></head>'
        '<body><div class="tex" aria-hidden="true"></div>'
        '<header class="top"><a class="brand" href="/" aria-label="PNTTWIKI - về trang chính">'
        '<img class="brand-mark %s" src="%s" alt="" width="45" height="58">'
        '<span class="brand-text"><b>PNTTWIKI</b><small>Bách Khoa Toàn Thư</small></span></a></header>'
        '<main><section class="msg"><h1>%s</h1><p>%s</p><p><a href="/">Về trang chính</a></p></section></main>'
        '</body></html>' % (theme, html.escape(title), _asset('site.css'), theme, _asset(logo),
                            html.escape(title), html.escape(text))).encode('utf-8')


def theme_of_cookie(raw):
    return 'ma' if 'theme=ma' in (raw or '') else 'ngoc'
