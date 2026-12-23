"""Cache phía trình duyệt cho PNTTWIKI (K3 đợt 2, mục 2): ASGI middleware thuần, nằm trong Guard.

- Trang HTML / API dữ liệu (GET 200): `Cache-Control: private, max-age=86400` + `Vary: Cookie` + ETag yếu.
  Nội dung chỉ phụ thuộc: phiên bản code, phiên bản DB, URL (đường dẫn + query), cookie `doc_den` (mốc) và `theme`,
  nên ETag tính TRƯỚC khi render: `If-None-Match` khớp → 304 ngay, không chạm DB / template (tiết kiệm CPU).
  Đổi mốc hoặc theme → cookie đổi → Vary: Cookie làm trình duyệt tải lại; deploy code/DB mới → ETag đổi.
- Phản hồi đã tự đặt `no-store` (lỗi, gợi ý, set cookie…) hoặc `public` (mục lục arc) thì giữ nguyên.
- File tĩnh có `?v=` (hàm asset(), đổi theo mtime) → `public, max-age=31536000, immutable`; còn lại 1 ngày.
- Phản hồi 304 không mang CSP: Guard bỏ CSP khi status 304, để header cũ (nonce khớp HTML đã cache) được giữ.
"""
import hashlib
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE_CC = b'private, max-age=86400'
SKIP = ('/static/', '/healthz', '/robots.txt', '/doc-den', '/api/goi-y', '/api/giao-dien', '/api/monitor')


def _code_version():
    """Phiên bản code = mtime lớn nhất trong web/ (py, template, static): deploy mới → ETag mới."""
    m = 0.0
    for root, dirs, files in os.walk(HERE):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        for f in files:
            try:
                m = max(m, os.path.getmtime(os.path.join(root, f)))
            except OSError:
                pass
    return str(int(m))


def _db_version():
    from .db import DB_PATH
    try:
        st = os.stat(DB_PATH)
        return f'{int(st.st_mtime)}-{st.st_size}'
    except OSError:
        return '0'


def _cookies(raw):
    out = {}
    for part in raw.split(';'):
        k, _, v = part.strip().partition('=')
        if k in ('doc_den', 'theme'):
            out[k] = v.strip('"')[:8]
    return out


class Cache:
    def __init__(self, app):
        self.app = app
        self.ver = None

    def etag(self, scope):
        if self.ver is None:                      # tính lười: DB_PATH có thể đặt env sau khi import
            self.ver = _code_version() + '.' + _db_version()
        raw = ''
        for k, v in scope.get('headers', ()):
            if k == b'cookie':
                raw = v.decode('latin-1')
                break
        c = _cookies(raw)
        key = '|'.join((self.ver, scope['path'], scope.get('query_string', b'').decode('latin-1'),
                        c.get('doc_den', '-'), c.get('theme', '-')))
        return 'W/"%s"' % hashlib.blake2b(key.encode('utf-8'), digest_size=10).hexdigest()

    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http' or scope['method'] != 'GET':
            return await self.app(scope, receive, send)
        path = scope['path']
        if path.startswith('/static/'):
            return await self.app(scope, receive, self._static_send(scope, send))
        if path.startswith(SKIP):
            return await self.app(scope, receive, send)

        tag = self.etag(scope)
        inm = next((v.decode('latin-1') for k, v in scope.get('headers', ()) if k == b'if-none-match'), '')
        if inm and tag in [t.strip() for t in inm.split(',')]:
            scope.setdefault('state', {})['cache'] = '304'
            await send({'type': 'http.response.start', 'status': 304, 'headers': [
                (b'etag', tag.encode()), (b'cache-control', PAGE_CC), (b'vary', b'Cookie')]})
            await send({'type': 'http.response.body', 'body': b''})
            return

        async def send_c(msg):
            if msg['type'] == 'http.response.start' and msg['status'] == 200:
                hs = list(msg.get('headers', []))
                cc = next((v for k, v in hs if k.lower() == b'cache-control'), b'')
                if b'no-store' not in cc and b'public' not in cc:
                    vary = [v for k, v in hs if k.lower() == b'vary' and b'cookie' not in v.lower()]
                    hs = [(k, v) for k, v in hs if k.lower() not in (b'cache-control', b'etag', b'vary')]
                    hs += [(b'cache-control', PAGE_CC), (b'etag', tag.encode()),
                           (b'vary', b', '.join(vary + [b'Cookie']))]
                    msg = dict(msg, headers=hs)
            await send(msg)

        await self.app(scope, receive, send_c)

    @staticmethod
    def _static_send(scope, send):
        versioned = b'v=' in scope.get('query_string', b'')

        async def send_s(msg):
            if msg['type'] == 'http.response.start' and msg['status'] in (200, 304):
                hs = [(k, v) for k, v in msg.get('headers', []) if k.lower() != b'cache-control']
                hs.append((b'cache-control', b'public, max-age=31536000, immutable' if versioned
                           else b'public, max-age=86400'))
                msg = dict(msg, headers=hs)
            await send(msg)
        return send_s
