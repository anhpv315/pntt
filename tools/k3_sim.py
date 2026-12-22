"""Giả lập vượt ngưỡng chống bot ở local (K3 đợt 2, mục 5) — không cần server, không deploy.

  .venv/bin/python tools/k3_sim.py          # kịch bản hạn mức (Guard + app giả + đồng hồ giả) + kiểm tra app thật
  .venv/bin/python tools/k3_sim.py --fast   # bỏ phần app thật (render DB chậm)

Đồng hồ giả cho phép mô phỏng hàng giờ / cả ngày trong vài giây. Mỗi kịch bản có kỳ vọng; in PASS/FAIL, thoát mã 1
nếu có FAIL. Người dùng thật (đọc thường, bấm nhanh một loạt, gõ gợi ý, nhiều người chung IP) phải 0 lần bị chặn;
bot phải bị chặn đúng khung.
"""
import asyncio
import os
import random
import sys
import time as _time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault('PNTT_ACCESS_LOG', '0')
sys.stdout.reconfigure(encoding='utf-8')

from web import guard as G  # noqa: E402


class Clock:
    """Thay module time trong guard: monotonic/time chạy theo đồng hồ giả."""
    def __init__(self):
        self.t = 1_000_000.0
        self.w = 1_766_400_000.0 + 3 * 3600          # 3 giờ sáng giờ VN (xa nửa đêm)

    def monotonic(self):
        return self.t

    def time(self):
        return self.w - G.TZ

    def perf_counter(self):
        return self.t

    def adv(self, dt):
        self.t += dt
        self.w += dt

    def __getattr__(self, k):
        return getattr(_time, k)


async def dummy_app(scope, receive, send):
    await send({'type': 'http.response.start', 'status': 200, 'headers': [(b'content-type', b'text/plain')]})
    await send({'type': 'http.response.body', 'body': b'ok'})


class Sim:
    def __init__(self):
        self.clock = Clock()
        G.time = self.clock
        self.g = G.Guard(dummy_app)

    async def req(self, path, ip='1.1.1.1', vid=None, ua='Mozilla/5.0 Chrome/120', moc=None):
        q = ''
        if '?' in path:
            path, q = path.split('?', 1)
        cookies = []
        if vid:
            cookies.append(f'vid={vid}')
        if moc:
            cookies.append(f'doc_den={moc}')
        headers = [(b'user-agent', ua.encode())]
        if cookies:
            headers.append((b'cookie', '; '.join(cookies).encode()))
        scope = {'type': 'http', 'method': 'GET', 'path': path, 'query_string': q.encode(), 'headers': headers,
                 'client': (ip, 1234), 'scheme': 'http'}
        out = {}

        async def send(msg):
            if msg['type'] == 'http.response.start':
                out['s'] = msg['status']

        async def receive():
            return {'type': 'http.request'}
        await self.g(scope, receive, send)
        return out['s'], scope['state'].get('blocked')


def tally(res):
    d = {}
    for s, b in res:
        k = 'ok' if s == 200 else (b or str(s))
        d[k] = d.get(k, 0) + 1
    return d


PAGES = ['/arc', '/nhan-vat/c00001', '/thuc-the/i00097', '/canh-gioi', '/chuong/500', '/truyen-thua']


async def scenarios():
    R = []

    def check(name, d, ok_fn, expect):
        R.append((name, d, ok_fn(d), expect))

    rnd = random.Random(7)

    # 1. Người đọc thường: 1 trang mỗi 8–40 s trong 1,5 giờ (~225 trang)
    s = Sim(); res = []
    end = s.clock.t + 5400
    while s.clock.t < end:
        res.append(await s.req(rnd.choice(PAGES), vid='userAAAAAAAAAAAAAAAA'))
        s.clock.adv(rnd.uniform(8, 40))
    d = tally(res); check('Người đọc thường (1,5 giờ)', d, lambda d: set(d) == {'ok'}, '0 chặn')

    # 1b. Đọc liên tục 3 giờ (~450–600 trang): vượt 500/ngày là ĐÚNG ý ngưỡng (site tra cứu, không đọc liên tục)
    s = Sim(); res = []
    end = s.clock.t + 3 * 3600
    while s.clock.t < end:
        res.append(await s.req(rnd.choice(PAGES), vid='userA2AAAAAAAAAAAAAA'))
        s.clock.adv(rnd.uniform(8, 40))
    d = tally(res); check('(giới hạn) Đọc liên tục 3 giờ', d, lambda d: d.get('ok') == min(500, len(res)),
                          'chặn sau 500 trang/ngày')

    # 2. Tra cứu dồn dập: 15 cú bấm trong 6 s, nghỉ 1–3 phút, lặp 20 lần (300 trang ~ 40 phút)
    s = Sim(); res = []
    for _ in range(20):
        for _ in range(15):
            res.append(await s.req(rnd.choice(PAGES), vid='userBBBBBBBBBBBBBBBB')); s.clock.adv(0.4)
        s.clock.adv(rnd.uniform(60, 180))
    d = tally(res); check('Bấm nhanh từng loạt 15 trang', d, lambda d: set(d) == {'ok'}, '0 chặn')

    # 3. Gõ gợi ý: 25 phím (140 ms) + 1 trang tìm, 30 lần
    s = Sim(); res = []
    for _ in range(30):
        for _ in range(25):
            res.append(await s.req('/api/goi-y?q=x', vid='userCCCCCCCCCCCCCCCC')); s.clock.adv(0.14)
        res.append(await s.req('/tim?q=han', vid='userCCCCCCCCCCCCCCCC')); s.clock.adv(rnd.uniform(20, 60))
    d = tally(res); check('Gõ gợi ý + tìm (780 request)', d, lambda d: set(d) == {'ok'}, '0 chặn')

    # 4. Nhiều người thật chung 1 IP (CGNAT), mỗi người 1 trang / 10–30 s, 1 giờ
    async def cgnat(n, ip):
        s = Sim(); res = []
        nxt = {i: rnd.uniform(0, 30) for i in range(n)}
        end = s.clock.t + 3600; base = s.clock.t
        while True:
            i = min(nxt, key=nxt.get)
            if base + nxt[i] > end:
                break
            s.clock.adv(base + nxt[i] - s.clock.t)
            res.append(await s.req(rnd.choice(PAGES), ip=ip, vid=f'cgnat{i:02d}xxxxxxxxxxx'))
            nxt[i] += rnd.uniform(10, 30)
        return tally(res)
    d = await cgnat(10, '9.9.9.9'); check('10 người chung IP (1 giờ)', d, lambda d: set(d) == {'ok'}, '0 chặn')
    d = await cgnat(40, '8.8.8.8')
    check('(giới hạn) 40 người chung IP liên tục 1 giờ', d, lambda d: d.get('ok') == 3000, 'trần IP 3000/ngày')

    # 5. Bot nhanh 10 req/s, 60 s
    s = Sim(); res = []
    for _ in range(600):
        res.append(await s.req(rnd.choice(PAGES), vid='botDDDDDDDDDDDDDDDD')); s.clock.adv(0.1)
    d = tally(res); check('Bot 10 req/s (60 s)', d, lambda d: d.get('ok', 0) <= 20 + 60 and d.get('sec', 0) > 0,
                          '≤ 60/phút + burst, chặn giây')

    # 6. Bot đều 1 req/s cả ngày → chặn phút rồi ngày (500)
    s = Sim(); res = []
    for _ in range(4000):
        res.append(await s.req(rnd.choice(PAGES), vid='botEEEEEEEEEEEEEEEE')); s.clock.adv(1.0)
    d = tally(res); check('Bot 1 req/s (~1 giờ 7 phút)', d, lambda d: d.get('ok') == 500 and d.get('day', 0) > 0,
                          'đúng 500 qua, rồi chặn ngày')

    # 7. Bot cào /tim 1 req/2 s → 15/phút
    s = Sim(); res = []
    for _ in range(300):
        res.append(await s.req('/tim?q=a', vid='botFFFFFFFFFFFFFFFF')); s.clock.adv(2.0)
    d = tally(res); check('Bot /tim 1 req/2 s (10 phút)', d, lambda d: d.get('ok', 0) <= 150 and d.get('min', 0) > 0,
                          '≤ 15/phút')

    # 8. Bot đổi cookie mỗi request, 3 req/s → trần IP (400/phút, 3000/ngày)
    s = Sim(); res = []
    for k in range(12000):
        res.append(await s.req(rnd.choice(PAGES), vid=f'rot{k:017d}')); s.clock.adv(1 / 3)
    d = tally(res); check('Bot đổi cookie 3 req/s (~67 phút)', d,
                          lambda d: d.get('ok') == 3000 and d.get('day', 0) > 0, 'đúng 3000/ngày cả IP')

    # 9. Bot bỏ cookie (không gửi vid) 1 req/s → đếm chung theo IP như 1 khách
    s = Sim(); res = []
    for _ in range(1000):
        res.append(await s.req(rnd.choice(PAGES))); s.clock.adv(1.0)
    d = tally(res); check('Bot không cookie 1 req/s', d, lambda d: d.get('ok') == 500, 'đúng 500 qua')

    # 10. UA máy cào
    s = Sim()
    d = tally([await s.req('/arc', ua='python-requests/2.31')]); check('UA python-requests', d, lambda d: d == {'ua': 1}, '403')

    # 11. Đổi mốc liên tục (phá cache): 60 mốc khác nhau trong 2 phút
    s = Sim(); res = []
    for k in range(60):
        res.append(await s.req('/arc', vid='botGGGGGGGGGGGGGGGG', moc=str(100 + k * 30))); s.clock.adv(2.0)
    d = tally(res); check('Đổi 60 mốc / 2 phút', d, lambda d: d.get('ok') == G.MOC_MAX, f'{G.MOC_MAX} mốc qua')

    # 12. Sang ngày mới (0 giờ VN) thì mở lại
    s = Sim()
    for _ in range(500):
        await s.req('/arc', vid='userHHHHHHHHHHHHHHHH'); s.clock.adv(3)
    b1 = (await s.req('/arc', vid='userHHHHHHHHHHHHHHHH'))[1]
    s.clock.adv(86400 - s.clock.w % 86400 + 5)
    a = await s.req('/arc', vid='userHHHHHHHHHHHHHHHH')
    check('Hết lượt ngày rồi qua 0 giờ', {'trước': b1, 'sau': a[0]}, lambda d: d['trước'] == 'day' and d['sau'] == 200,
          'mở lại')

    G.time = _time
    return R


def real_app():
    """Kiểm tra end-to-end trên app thật: mã lỗi, thông báo, cache."""
    from fastapi.testclient import TestClient
    from web.app import app
    c = TestClient(app, raise_server_exceptions=False)
    R = []
    r = c.get('/khong-co'); R.append(('404 HTML', r.status_code, r.status_code == 404 and 'ngọc giản' in r.text))
    r = c.get('/api/cap.json'); R.append(('428 JSON', r.status_code, r.status_code == 428 and 'mốc chương' in r.text))
    r = c.get('/arc', headers={'user-agent': 'scrapy'}); R.append(('403 UA', r.status_code, r.status_code == 403))
    c.cookies.set('doc_den', '400')
    r = c.get('/canh-gioi'); tag = r.headers.get('etag')
    r2 = c.get('/canh-gioi', headers={'if-none-match': tag or ''})
    R.append(('ETag → 304, không CSP', r2.status_code, r2.status_code == 304 and 'content-security-policy' not in r2.headers))
    codes = [c.get('/dmca').status_code for _ in range(40)]
    r = c.get('/dmca')
    R.append(('Dội 40 request → 429 + Retry-After', codes.count(429),
              codes.count(429) > 0 and r.status_code == 429 and 'retry-after' in r.headers and 'chậm tay' in r.text))
    return R


def main():
    t0 = _time.time()
    R = asyncio.run(scenarios())
    fails = 0
    print('| Kịch bản | Kết quả | Kỳ vọng | |\n|---|---|---|---|')
    for name, d, ok, exp in R:
        fails += not ok
        print(f"| {name} | {', '.join(f'{k}: {v}' for k, v in d.items())} | {exp} | {'PASS' if ok else 'FAIL'} |")
    if '--fast' not in sys.argv:
        for name, val, ok in real_app():
            fails += not ok
            print(f"| App thật: {name} | {val} | | {'PASS' if ok else 'FAIL'} |")
    print(f'\n{len(R)} kịch bản hạn mức, {fails} FAIL, {_time.time() - t0:.1f} s')
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
