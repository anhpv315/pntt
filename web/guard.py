"""Lớp bảo vệ PNTTWIKI (K3, G-059): ASGI middleware thuần, chạy trong 1 worker nên giữ trạng thái trong bộ nhớ.

- Chặn User-Agent của crawler cào dữ liệu / huấn luyện AI và thư viện cào phổ biến (403).
- Giới hạn tốc độ theo IP (token bucket): bucket chung cho mọi trang + bucket chặt cho đường nặng (tìm kiếm, API đồ thị).
- Chống phá cache bằng cookie `doc_den`: mỗi mốc chương mới tốn ~1-2 s CPU, nên mỗi IP chỉ được dùng tối đa
  MOC_MAX mốc khác nhau trong MOC_WINDOW giây (mốc đã dùng thì vẫn xem bình thường).
- Giới hạn số request động chạy đồng thời (máy 1 vCPU dùng chung): chờ tối đa QUEUE_WAIT giây rồi trả 503.
- Header bảo mật cho mọi phản hồi, CSP có nonce theo request (`request.state.nonce`, template gắn vào <script>).

IP lấy từ `scope['client']`: uvicorn chạy `--proxy-headers` sau Caddy, Caddy (v2) tự đặt X-Forwarded-For bằng IP
thật và bỏ giá trị client gửi lên, nên không giả mạo được. Chạy local không qua Caddy thì IP là 127.0.0.1.
"""
import asyncio
import os
import re
import secrets
import time
from http.cookies import SimpleCookie

from . import errors

# --- tham số (đổi bằng biến môi trường khi cần, vd thử tải) ---
RATE = float(os.environ.get('PNTT_RATE', '3'))            # request/giây mỗi IP (bucket chung)
BURST = float(os.environ.get('PNTT_BURST', '90'))
HEAVY_RATE = float(os.environ.get('PNTT_HEAVY_RATE', '0.5'))
HEAVY_BURST = float(os.environ.get('PNTT_HEAVY_BURST', '20'))
MOC_MAX = int(os.environ.get('PNTT_MOC_MAX', '40'))       # số mốc `doc_den` khác nhau mỗi IP trong cửa sổ
MOC_WINDOW = 600
CONCURRENCY = int(os.environ.get('PNTT_CONCURRENCY', '4'))
QUEUE_WAIT = 15.0
MAX_IPS = 50000                                           # trần bộ nhớ cho bảng theo IP

HEAVY = ('/tim', '/api/quan-he.json', '/api/cap.json', '/dong-thoi-gian')
EXEMPT = ('/static/', '/healthz', '/robots.txt', '/favicon.ico')

BAD_UA = re.compile(
    r'gptbot|chatgpt-user|oai-searchbot|ccbot|claudebot|claude-web|anthropic-ai|bytespider|perplexitybot|'
    r'amazonbot|meta-externalagent|meta-externalfetcher|facebookbot|diffbot|imagesiftbot|omgili|cohere-ai|'
    r'ai2bot|youbot|timpibot|petalbot|ahrefsbot|semrushbot|mj12bot|dotbot|dataforseobot|blexbot|'
    r'scrapy|python-requests|aiohttp|httpx|go-http-client|okhttp|libwww-perl|java/|headlesschrome|phantomjs',
    re.I)

CSP = ("default-src 'self'; script-src 'self' 'nonce-{n}'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; object-src 'none'; "
       "base-uri 'self'; form-action 'self'; frame-ancestors 'none'")
LITE_CSP = CSP.replace("'nonce-{n}'", "'none'").replace("script-src 'self' 'none'", "script-src 'none'").encode()
STATIC_HEADERS = [
    (b'x-content-type-options', b'nosniff'),
    (b'x-frame-options', b'DENY'),
    (b'referrer-policy', b'strict-origin-when-cross-origin'),
    (b'permissions-policy', b'camera=(), microphone=(), geolocation=(), payment=(), usb=()'),
    (b'cross-origin-opener-policy', b'same-origin'),
]


class _Bucket:
    __slots__ = ('tok', 'ts')

    def __init__(self, burst):
        self.tok, self.ts = burst, time.monotonic()

    def take(self, rate, burst, now):
        self.tok = min(burst, self.tok + (now - self.ts) * rate)
        self.ts = now
        if self.tok >= 1:
            self.tok -= 1
            return 0.0
        return (1 - self.tok) / rate          # giây phải chờ


class Guard:
    def __init__(self, app):
        self.app = app
        self.gen, self.heavy = {}, {}          # ip -> _Bucket
        self.mocs = {}                         # ip -> {mốc: lần dùng cuối}
        self.sem = None
        self.last_sweep = time.monotonic()
        self.stats = {'ua': 0, 'rate': 0, 'moc': 0, 'busy': 0}

    # ---------------------------------------------------------------- tiện ích
    def _sweep(self, now):
        if now - self.last_sweep < 60 and len(self.gen) < MAX_IPS:
            return
        self.last_sweep = now
        for tbl in (self.gen, self.heavy):
            for ip in [ip for ip, b in tbl.items() if now - b.ts > MOC_WINDOW]:
                del tbl[ip]
        for ip in list(self.mocs):
            d = {k: t for k, t in self.mocs[ip].items() if now - t < MOC_WINDOW}
            if d:
                self.mocs[ip] = d
            else:
                del self.mocs[ip]
        if len(self.gen) >= MAX_IPS:           # bị dội nhiều IP: bỏ bảng (thà nới tay còn hơn hết RAM)
            self.gen.clear(), self.heavy.clear(), self.mocs.clear()

    @staticmethod
    def _header(scope, name):
        for k, v in scope.get('headers', ()):
            if k == name:
                return v.decode('latin-1')
        return ''

    def _moc(self, scope):
        """Mốc chương request này dùng: ?ch= ở /doc-den, không thì cookie doc_den."""
        if scope['path'] == '/doc-den':
            m = re.search(r'(?:^|&)ch=(\d{1,5})', scope.get('query_string', b'').decode('latin-1'))
            return m.group(1) if m else None
        raw = self._header(scope, b'cookie')
        if 'doc_den' not in raw:
            return None
        try:
            c = SimpleCookie(raw).get('doc_den')
        except Exception:
            return None
        return c.value[:6] if c else None

    async def _reply(self, scope, send, code, retry=None):
        """Trả lỗi bằng thông báo chung (web/errors.py): JSON cho /api, trang HTML nhẹ cho trình duyệt."""
        status = errors.MSG[code][0]
        if errors.wants_json(scope['path']):
            body, ctype = errors.json_body(code), b'application/json'
        else:
            body = errors.lite_html(code, errors.theme_of_cookie(self._header(scope, b'cookie')))
            ctype = b'text/html; charset=utf-8'
        headers = [(b'content-type', ctype), (b'content-length', str(len(body)).encode()),
                   (b'cache-control', b'no-store')] + STATIC_HEADERS + [(b'content-security-policy', LITE_CSP)]
        if retry:
            headers.append((b'retry-after', str(max(1, int(retry + 0.999))).encode()))
        await send({'type': 'http.response.start', 'status': status, 'headers': headers})
        await send({'type': 'http.response.body', 'body': body})

    # ---------------------------------------------------------------- ASGI
    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http':
            return await self.app(scope, receive, send)
        path = scope['path']
        nonce = secrets.token_urlsafe(16)
        scope.setdefault('state', {})['nonce'] = nonce
        csp = CSP.replace('{n}', nonce).encode()

        async def send_h(msg):
            if msg['type'] == 'http.response.start':
                msg['headers'] = list(msg.get('headers', [])) + STATIC_HEADERS + [(b'content-security-policy', csp)]
            await send(msg)

        if path.startswith(EXEMPT):
            return await self.app(scope, receive, send_h)

        if BAD_UA.search(self._header(scope, b'user-agent')):
            self.stats['ua'] += 1
            return await self._reply(scope, send, 'bot')

        ip = (scope.get('client') or ('?',))[0]
        now = time.monotonic()
        self._sweep(now)
        wait = self.gen.setdefault(ip, _Bucket(BURST)).take(RATE, BURST, now)
        if not wait and path.startswith(HEAVY):
            wait = self.heavy.setdefault(ip, _Bucket(HEAVY_BURST)).take(HEAVY_RATE, HEAVY_BURST, now)
        if wait:
            self.stats['rate'] += 1
            return await self._reply(scope, send, 'slow_down', wait)

        moc = self._moc(scope)
        if moc:
            used = self.mocs.setdefault(ip, {})
            if moc not in used and sum(1 for t in used.values() if now - t < MOC_WINDOW) >= MOC_MAX:
                self.stats['moc'] += 1
                oldest = min(used.values())
                return await self._reply(scope, send, 'slow_down', MOC_WINDOW - (now - oldest))
            used[moc] = now

        if self.sem is None:
            self.sem = asyncio.Semaphore(CONCURRENCY)
        try:
            await asyncio.wait_for(self.sem.acquire(), QUEUE_WAIT)
        except asyncio.TimeoutError:
            self.stats['busy'] += 1
            return await self._reply(scope, send, 'busy', 5)
        try:
            await self.app(scope, receive, send_h)
        finally:
            self.sem.release()


ROBOTS = """# PNTTWIKI: bách khoa tra cứu, không đăng toàn văn truyện.
User-agent: GPTBot
User-agent: ChatGPT-User
User-agent: OAI-SearchBot
User-agent: CCBot
User-agent: ClaudeBot
User-agent: Claude-Web
User-agent: anthropic-ai
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: Bytespider
User-agent: PerplexityBot
User-agent: Amazonbot
User-agent: meta-externalagent
User-agent: FacebookBot
User-agent: Diffbot
User-agent: cohere-ai
User-agent: AhrefsBot
User-agent: SemrushBot
User-agent: MJ12bot
User-agent: DotBot
User-agent: PetalBot
Disallow: /

User-agent: *
Disallow: /tim
Disallow: /api/
Disallow: /doc-den
Crawl-delay: 5
"""
