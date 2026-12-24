"""Lớp bảo vệ PNTTWIKI (K3, G-059): ASGI middleware thuần, chạy trong 1 worker nên giữ trạng thái trong bộ nhớ.

- Chặn User-Agent của crawler cào dữ liệu / huấn luyện AI và thư viện cào phổ biến (403).
- Hạn mức 3 khung giây / phút / ngày (K3 đợt 2, user chốt 2026-12-23): ai dùng như người thường thì không bao giờ
  chạm; chỉ chặn khi vượt. Giây = token bucket; phút, ngày = cửa sổ cố định theo giờ Việt Nam (ngày mới lúc 0 giờ,
  tức giờ Tý). Đếm theo khách = IP (băm) + cookie `vid`; thêm trần chung cho cả IP (nhiều người chung IP, cookie giả).
  Lớp `page` gồm mọi trang/API (trừ gợi ý); lớp `heavy` (tìm kiếm, dòng thời gian, dữ liệu đồ thị) đếm thêm hạn
  mức chặt hơn; `/api/goi-y` (bắn theo từng lần gõ) chỉ giới hạn giây + trần IP. Bị chặn thì không bị trừ lượt.
- Chống phá cache bằng cookie `doc_den`: mỗi mốc chương mới tốn ~1-2 s CPU, nên mỗi IP chỉ được dùng tối đa
  MOC_MAX mốc khác nhau trong MOC_WINDOW giây (mốc đã dùng thì vẫn xem bình thường).
- Giới hạn số request động chạy đồng thời (máy 1 vCPU dùng chung): chờ tối đa QUEUE_WAIT giây rồi trả 503.
- Header bảo mật cho mọi phản hồi, CSP có nonce theo request (`request.state.nonce`, template gắn vào <script>).

IP lấy từ `scope['client']`: uvicorn chạy `--proxy-headers` sau Caddy, Caddy (v2) tự đặt X-Forwarded-For bằng IP
thật và bỏ giá trị client gửi lên, nên không giả mạo được. Chạy local không qua Caddy thì IP là 127.0.0.1.
Không giữ IP thô: mọi bảng khoá bằng `ip_hash` (blake2b, muối đổi mỗi ngày từ PNTT_SALT hoặc muối ngẫu nhiên lúc chạy).
"""
import asyncio
import hashlib
import json
import logging
import os
import re
import secrets
import sys
import time
from http.cookies import SimpleCookie

from . import errors


def _lim(name, default):
    """Hạn mức (rate/giây, burst, /phút, /ngày) đổi được bằng env, vd PNTT_LIMIT_PAGE=2,20,60,500."""
    v = os.environ.get(name, default).split(',')
    return float(v[0]), float(v[1]), int(v[2]), int(v[3])


# --- tham số (đổi bằng biến môi trường khi cần, vd thử tải) ---
LIMITS = {
    'page': _lim('PNTT_LIMIT_PAGE', '2,20,60,500'),
    'heavy': _lim('PNTT_LIMIT_HEAVY', '0.5,5,15,150'),
    'ip': _lim('PNTT_LIMIT_IP', '10,60,400,3000'),       # trần chung cả IP (mọi khách trên IP đó cộng lại)
}
SUGGEST_RATE, SUGGEST_BURST = 5.0, 20.0                  # /api/goi-y, /api/xem: chỉ giới hạn giây (theo IP)
MOC_MAX = int(os.environ.get('PNTT_MOC_MAX', '40'))       # số mốc `doc_den` khác nhau mỗi IP trong cửa sổ
MOC_WINDOW = 600
CONCURRENCY = int(os.environ.get('PNTT_CONCURRENCY', '4'))
QUEUE_WAIT = 15.0
MAX_KEYS = 50000                                          # trần bộ nhớ mỗi bảng đếm
TZ = 7 * 3600                                             # giờ Việt Nam
SALT = os.environ.get('PNTT_SALT', '').encode() or secrets.token_bytes(16)
VID = 'vid'
VID_RE = re.compile(r'^[A-Za-z0-9_-]{16,32}$')

ACCESS_LOG = os.environ.get('PNTT_ACCESS_LOG', '1') != '0'
alog = logging.getLogger('pntt.access')
if ACCESS_LOG and not alog.handlers:
    _h = logging.StreamHandler(sys.stdout)
    _h.setFormatter(logging.Formatter('%(message)s'))
    alog.addHandler(_h)
    alog.setLevel(logging.INFO)
    alog.propagate = False

UA_FAMILY = re.compile(r'(googlebot|bingbot|yandex|baiduspider|duckduckbot|applebot|facebookexternalhit|zalo|'
                       r'coccoc|edg|opr|firefox|chrome|crios|safari|curl|wget|bot|spider|crawl)', re.I)

HEAVY = ('/tim', '/api/quan-he.json', '/dong-thoi-gian')
SUGGEST = '/api/goi-y'
BEACON = '/api/xem'                                     # báo lượt xem lấy từ cache trình duyệt (G-108)
EXEMPT = ('/static/', '/healthz', '/robots.txt', '/favicon.ico', '/api/monitor')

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

    def wait(self, rate, burst, now):
        """Giây phải chờ (0 = còn lượt); không trừ lượt."""
        self.tok = min(burst, self.tok + (now - self.ts) * rate)
        self.ts = now
        return 0.0 if self.tok >= 1 else (1 - self.tok) / rate


class _Quota(_Bucket):
    """Token bucket (giây) + đếm cửa sổ phút, ngày."""
    __slots__ = ('m', 'mn', 'd', 'dn')

    def __init__(self, burst):
        super().__init__(burst)
        self.m = self.d = -1
        self.mn = self.dn = 0

    def check(self, lim, now, wall):
        """None nếu qua, không thì (lý do, mã thông báo, giây chờ). Không trừ lượt (xem take)."""
        rate, burst, per_min, per_day = lim
        minute, day = int(wall // 60), int(wall // 86400)
        if self.d != day:
            self.d, self.dn = day, 0
        if self.m != minute:
            self.m, self.mn = minute, 0
        if self.dn >= per_day:
            return 'day', 'daily_limit', 86400 - wall % 86400
        if self.mn >= per_min:
            return 'min', 'slow_down', 60 - wall % 60
        w = self.wait(rate, burst, now)
        return ('sec', 'slow_down', w) if w else None

    def take(self):
        self.tok -= 1
        self.mn += 1
        self.dn += 1


class Guard:
    def __init__(self, app):
        self.app = app
        self.ipq, self.vq, self.hq = {}, {}, {}   # ip_hash -> _Quota; khách (ip_hash|vid) -> _Quota (page, heavy)
        self.sug = {}                             # ip_hash -> _Bucket (gợi ý)
        self.mocs = {}                            # ip_hash -> {mốc: lần dùng cuối}
        self.sem = None
        self.last_sweep = time.monotonic()
        self.stats = {'ua': 0, 'sec': 0, 'min': 0, 'day': 0, 'ip': 0, 'moc': 0, 'busy': 0}

    # ---------------------------------------------------------------- tiện ích
    @staticmethod
    def wall():
        return time.time() + TZ

    @staticmethod
    def ip_hash(ip, day):
        """IP băm, muối đổi theo ngày (log và bảng đếm không giữ IP thô)."""
        return hashlib.blake2b(f'{day}|{ip}'.encode(), key=SALT[:64], digest_size=8).hexdigest()

    def _sweep(self, now, day):
        big = max(len(self.ipq), len(self.vq), len(self.sug)) >= MAX_KEYS
        if now - self.last_sweep < 60 and not big:
            return
        self.last_sweep = now
        for tbl in (self.ipq, self.vq, self.hq):   # bỏ khách ngày cũ / đã nghỉ đủ lâu để bucket đầy lại
            for k in [k for k, q in tbl.items() if q.d != day or (big and now - q.ts > MOC_WINDOW)]:
                del tbl[k]
        for k in [k for k, b in self.sug.items() if now - b.ts > 60]:
            del self.sug[k]
        for ip in list(self.mocs):
            d = {k: t for k, t in self.mocs[ip].items() if now - t < MOC_WINDOW}
            if d:
                self.mocs[ip] = d
            else:
                del self.mocs[ip]
        # bị dội quá nhiều khoá: bỏ bảng theo khách (thà nới tay còn hơn hết RAM), giữ trần IP
        if len(self.vq) >= MAX_KEYS or len(self.sug) >= MAX_KEYS:
            self.vq.clear(), self.hq.clear(), self.sug.clear(), self.mocs.clear()
        if len(self.ipq) >= MAX_KEYS:
            self.ipq.clear()

    def _limit(self, path, ipk, vk, now, wall):
        """None nếu cho qua (đã trừ lượt), không thì (lý do, mã thông báo, giây chờ)."""
        if path.startswith((SUGGEST, BEACON)):    # không trừ hạn mức trang: người đọc không chủ động gọi
            w = self.sug.setdefault(ipk, _Bucket(SUGGEST_BURST)).wait(SUGGEST_RATE, SUGGEST_BURST, now)
            if w:
                return 'sec', 'slow_down', w
            self.sug[ipk].tok -= 1
            q = [(self.ipq, ipk, 'ip')]
        else:
            q = [(self.ipq, ipk, 'ip'), (self.vq, vk, 'page')]
            if path.startswith(HEAVY):
                q.append((self.hq, vk, 'heavy'))
        got = []
        for tbl, k, kind in q:
            lim = LIMITS[kind]
            qq = tbl.get(k) or tbl.setdefault(k, _Quota(lim[1]))
            r = qq.check(lim, now, wall)
            if r:
                return ('ip' if kind == 'ip' and r[0] != 'day' else r[0]), r[1], r[2]
            got.append(qq)
        for qq in got:
            qq.take()
        return None

    @staticmethod
    def _header(scope, name):
        for k, v in scope.get('headers', ()):
            if k == name:
                return v.decode('latin-1')
        return ''

    def _cookie(self, scope, name):
        raw = self._header(scope, b'cookie')
        if name + '=' not in raw:
            return None
        try:
            c = SimpleCookie(raw).get(name)
        except Exception:
            return None
        return c.value if c else None

    def _moc(self, scope):
        """Mốc chương request này dùng: ?ch= ở /doc-den, không thì cookie doc_den."""
        if scope['path'] == '/doc-den':
            m = re.search(r'(?:^|&)ch=(\d{1,5})', scope.get('query_string', b'').decode('latin-1'))
            return m.group(1) if m else None
        v = self._cookie(scope, 'doc_den')
        return v[:6] if v else None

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

    def _log(self, scope, info, dt):
        st = scope.get('state', {})
        ua = self._header(scope, b'user-agent')
        m = UA_FAMILY.search(ua)
        fam = (m.group(1).lower() if m else ('-' if not ua else 'other'))
        fam = {'edg': 'edge', 'opr': 'opera', 'crios': 'chrome'}.get(fam, fam)
        ref = self._header(scope, b'referer')
        host = self._header(scope, b'host')
        if ref:
            r = ref.split('/')
            ref = r[2][:60] if len(r) > 2 and r[2] != host else ''   # chỉ giữ host trang ngoài dẫn tới
        rec = {'t': time.strftime('%Y-%m-%dT%H:%M:%S', time.gmtime(time.time() + TZ)),
               'ip': st.get('ip_hash', '-'), 'v': st.get('vid', '-'), 'm': scope.get('method', ''),
               'p': scope['path'][:120], 's': info['s'], 'ms': round(dt * 1000), 'b': info['b'], 'ua': fam}
        q = scope.get('query_string', b'')
        if q:
            rec['q'] = q.decode('latin-1')[:120]
        if 'mobile' in ua.lower():
            rec['mob'] = 1
        if ref:
            rec['ref'] = ref
        if st.get('blocked'):
            rec['blk'] = st['blocked']
        if st.get('cache'):
            rec['c'] = st['cache']
        dd = self._cookie(scope, 'doc_den')
        if dd and dd[:5].isdigit():               # mốc "đã đọc đến" (K4: phân bố tiến độ đọc)
            rec['dd'] = int(dd[:5])
        try:
            alog.info(json.dumps(rec, ensure_ascii=False, separators=(',', ':')))
        except Exception:
            pass

    # ---------------------------------------------------------------- ASGI
    async def __call__(self, scope, receive, send):
        if scope['type'] != 'http':
            return await self.app(scope, receive, send)
        path = scope['path']
        nonce = secrets.token_urlsafe(16)
        scope.setdefault('state', {})['nonce'] = nonce
        csp = CSP.replace('{n}', nonce).encode()
        extra = []                                # header thêm vào phản hồi (vd Set-Cookie vid)

        async def send_h(msg):
            if msg['type'] == 'http.response.start':
                # 304: không gửi CSP mới, nếu không trình duyệt ghép nonce mới với HTML cũ đã cache -> chặn script
                c = [] if msg['status'] == 304 else [(b'content-security-policy', csp)]
                msg['headers'] = list(msg.get('headers', [])) + STATIC_HEADERS + c + extra
            await send(msg)

        if path.startswith(EXEMPT):
            return await self.app(scope, receive, send_h)

        # log 1 dòng JSON/request (không IP thô): status, byte, thời gian, lý do chặn, 304 (K3 đợt 2, mục 4)
        info = {'s': 0, 'b': 0}

        async def tap(msg):
            if msg['type'] == 'http.response.start':
                info['s'] = msg['status']
            elif msg['type'] == 'http.response.body':
                info['b'] += len(msg.get('body', b''))
            await send(msg)

        t0 = time.perf_counter()
        try:
            await self._serve(scope, receive, tap, extra, csp)
        finally:
            if ACCESS_LOG:
                if not info['s']:              # ngoại lệ chưa kịp trả: ServerErrorMiddleware bên ngoài sẽ trả 500
                    info['s'] = 500
                self._log(scope, info, time.perf_counter() - t0)

    async def _serve(self, scope, receive, send, extra, csp):
        path = scope['path']

        async def send_h(msg):
            if msg['type'] == 'http.response.start':
                c = [] if msg['status'] == 304 else [(b'content-security-policy', csp)]
                msg['headers'] = list(msg.get('headers', [])) + STATIC_HEADERS + c + extra
            await send(msg)

        ip = (scope.get('client') or ('?',))[0]
        now, wall = time.monotonic(), self.wall()
        day = int(wall // 86400)
        self._sweep(now, day)
        ipk = self.ip_hash(ip, day)
        scope['state']['ip_hash'] = ipk

        if BAD_UA.search(self._header(scope, b'user-agent')):
            self.stats['ua'] += 1
            scope['state']['blocked'] = 'ua'
            return await self._reply(scope, send, 'bot')

        vid = self._cookie(scope, VID)
        if vid and VID_RE.match(vid):
            vk = f'{ipk}|{vid}'
        else:                                     # chưa có cookie (lần đầu, hoặc bot bỏ cookie): đếm chung theo IP
            vk = f'{ipk}|-'
            new = secrets.token_urlsafe(12)
            sec = '; Secure' if scope.get('scheme') == 'https' else ''
            extra.append((b'set-cookie', f'{VID}={new}; Max-Age=34560000; Path=/; HttpOnly; SameSite=Lax{sec}'.encode()))
        scope['state']['vid'] = vk.split('|')[1]

        hit = self._limit(path, ipk, vk, now, wall)
        if hit:
            reason, code, wait = hit
            self.stats[reason] += 1
            scope['state']['blocked'] = reason
            return await self._reply(scope, send, code, wait)

        moc = self._moc(scope)
        if moc:
            used = self.mocs.setdefault(ipk, {})
            if moc not in used and sum(1 for t in used.values() if now - t < MOC_WINDOW) >= MOC_MAX:
                self.stats['moc'] += 1
                oldest = min(used.values())
                scope['state']['blocked'] = 'moc'
                return await self._reply(scope, send, 'slow_down', MOC_WINDOW - (now - oldest))
            used[moc] = now

        if self.sem is None:
            self.sem = asyncio.Semaphore(CONCURRENCY)
        try:
            await asyncio.wait_for(self.sem.acquire(), QUEUE_WAIT)
        except asyncio.TimeoutError:
            self.stats['busy'] += 1
            scope['state']['blocked'] = 'busy'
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
