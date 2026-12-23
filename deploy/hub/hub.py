#!/usr/bin/env python3
"""Trung tâm giám sát PNTTWIKI (chạy trên server munbox, sau NPM). Chỉ dùng thư viện chuẩn.

- Mỗi CHECK giây gọi <TARGET>/healthz; mỗi PULL giây kéo <TARGET>/api/monitor (token).
- Lưu SQLite ở /data, dashboard có mật khẩu (Basic auth), cảnh báo ghi DB + Telegram (nếu có TG_TOKEN, TG_CHAT).
"""
import base64
import datetime
import hmac
import json
import os
import socket
import sqlite3
import ssl
import threading
import time
import traceback
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

E = os.environ.get
TARGET = E('TARGET', 'https://pnttwiki.io.vn').rstrip('/')
TOKEN = E('PNTT_MONITOR_TOKEN', '')
USER, PASSWORD = E('HUB_USER', 'admin'), E('HUB_PASSWORD', '')
CHECK, PULL = int(E('CHECK', '60')), int(E('PULL', '300'))
DB = os.path.join(E('DATA', '/data'), 'hub.db')
VN = datetime.timezone(datetime.timedelta(hours=7))
UA = 'pntt-hub/1 (monitor bot)'
REPEAT = 6 * 3600                      # còn lỗi thì nhắc lại sau 6 giờ


def now():
    return datetime.datetime.now(VN)


def db():
    con = sqlite3.connect(DB, timeout=20)
    con.executescript('''
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS ping (ts INT PRIMARY KEY, ok INT, ms INT, note TEXT);
        CREATE TABLE IF NOT EXISTS metric (t TEXT PRIMARY KEY, j TEXT);
        CREATE TABLE IF NOT EXISTS kv (k TEXT PRIMARY KEY, v TEXT);
        CREATE TABLE IF NOT EXISTS alert (ts INT, key TEXT, msg TEXT);
        CREATE TABLE IF NOT EXISTS active (key TEXT PRIMARY KEY, ts INT);
    ''')
    return con


def get(url, headers=None, timeout=15):
    req = urllib.request.Request(url, headers={'User-Agent': UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read(5_000_000)


def kv(con, k, default=None):
    r = con.execute('SELECT v FROM kv WHERE k=?', (k,)).fetchone()
    return json.loads(r[0]) if r else default


def put(con, k, v):
    con.execute('INSERT OR REPLACE INTO kv VALUES (?,?)', (k, json.dumps(v, ensure_ascii=False)))


def telegram(text):
    tok, chat = E('TG_TOKEN'), E('TG_CHAT')
    if not (tok and chat):
        return
    try:
        data = urllib.parse.urlencode({'chat_id': chat, 'text': text}).encode()
        urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data, timeout=10)
    except Exception as e:
        print('telegram lỗi:', type(e).__name__)


def set_alert(con, key, bad, msg):
    ts = int(time.time())
    r = con.execute('SELECT ts FROM active WHERE key=?', (key,)).fetchone()
    if bad and (not r or ts - r[0] >= REPEAT):
        con.execute('INSERT OR REPLACE INTO active VALUES (?,?)', (key, ts))
        text = f'🔴 {msg}'
    elif not bad and r:
        con.execute('DELETE FROM active WHERE key=?', (key,))
        text = f'✅ đã ổn: {msg}'
    else:
        return
    con.execute('INSERT INTO alert VALUES (?,?,?)', (ts, key, text))
    telegram(f'PNTTWIKI {now():%H:%M %d/%m}\n{text}')


def check(con):
    t0 = time.perf_counter()
    try:
        status, body = get(TARGET + '/healthz', timeout=10)
        ok, note = status == 200 and body.startswith(b'ok'), body[:60].decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        ok, note = False, f'HTTP {e.code}'
    except Exception as e:
        ok, note = False, f'{type(e).__name__}: {e}'[:120]
    ms = round((time.perf_counter() - t0) * 1000)
    con.execute('INSERT OR REPLACE INTO ping VALUES (?,?,?,?)', (int(time.time()), ok, ms, note))
    last = con.execute('SELECT ok, ms FROM ping ORDER BY ts DESC LIMIT 5').fetchall()
    set_alert(con, 'down', len(last) >= 2 and not last[0][0] and not last[1][0],
              'web không trả lời /healthz 2 lần liên tiếp')
    set_alert(con, 'slow_ping', len(last) == 5 and all(o and m > 2000 for o, m in last),
              '/healthz chậm hơn 2 s trong 5 lần liền')


def cert_days():
    u = urllib.parse.urlsplit(TARGET)
    if u.scheme != 'https':
        return None
    with socket.create_connection((u.hostname, u.port or 443), timeout=10) as s:
        with ssl.create_default_context().wrap_socket(s, server_hostname=u.hostname) as w:
            end = ssl.cert_time_to_seconds(w.getpeercert()['notAfter'])
    return int((end - time.time()) // 86400)


def disk_full_in(rows):
    """Số ngày đến khi đĩa đầy theo đà giảm 24 giờ qua; None nếu không giảm đáng kể."""
    pts = [(datetime.datetime.fromisoformat(r['t']), r['disk_free_pct']) for r in rows if 'disk_free_pct' in r]
    if len(pts) < 2:
        return None
    hours = (pts[-1][0] - pts[0][0]).total_seconds() / 3600
    drop = pts[0][1] - pts[-1][1]
    if hours < 12 or drop < 0.5:
        return None
    return round(pts[-1][1] / (drop / hours) / 24, 1)


def pull(con):
    try:
        days = cert_days()
        put(con, 'cert_days', days)
        if days is not None:
            set_alert(con, 'cert', days < 14, f'chứng chỉ TLS còn {days} ngày')
    except Exception as e:
        print('kiểm TLS lỗi:', e)
    if not TOKEN:
        put(con, 'api', 'chưa cấu hình token')
        return
    last = con.execute('SELECT max(t) FROM metric').fetchone()[0] or ''
    try:
        _, body = get(f'{TARGET}/api/monitor?since={urllib.parse.quote(last)}',
                      {'Authorization': f'Bearer {TOKEN}'}, timeout=30)
        data = json.loads(body)
        api = 'ok'
    except Exception as e:
        data, api = None, f'{type(e).__name__}: {e}'[:120]
    put(con, 'api', api)
    set_alert(con, 'api', data is None, f'không lấy được /api/monitor ({api})')
    if data is None:
        return
    for m in data['metrics']:
        con.execute('INSERT OR REPLACE INTO metric VALUES (?,?)', (m['t'], json.dumps(m)))
    if data['stats']:
        put(con, 'stats', data['stats'])
    put(con, 'vps_alerts', data['alerts'])
    cut = (now() - datetime.timedelta(hours=24)).strftime('%Y-%m-%dT%H:%M')
    rows = [json.loads(j) for (j,) in con.execute('SELECT j FROM metric WHERE t>=? ORDER BY t', (cut,))]
    stale = (now() - datetime.timedelta(minutes=20)).strftime('%Y-%m-%dT%H:%M')
    set_alert(con, 'stale', not rows or rows[-1]['t'] < stale, 'cron thu số liệu trên VPS ngừng hơn 20 phút')
    if not rows:
        return
    m = rows[-1]
    set_alert(con, 'container', m.get('state') != 'running' or m.get('health') == 'unhealthy',
              f"container web {m.get('state')}/{m.get('health')}")
    set_alert(con, 'mem', m.get('mem_pct', 0) > 85, f"RAM container {m.get('mem_pct')}% giới hạn")
    set_alert(con, 'hostmem', 0 < m.get('host_avail_mb', 999) < 100, f"RAM VPS còn {m.get('host_avail_mb')} MB")
    set_alert(con, 'load', len(rows) >= 3 and all(r.get('load1', 0) > 2 for r in rows[-3:]),
              f"load VPS cao liên tục ({m.get('load1')})")
    set_alert(con, 'disk', m.get('disk_free_pct', 100) < 15, f"đĩa VPS còn {m.get('disk_free_pct')}%")
    full = disk_full_in(rows)
    set_alert(con, 'disk_trend', full is not None and full < 14, f'đĩa VPS sẽ đầy sau khoảng {full} ngày')
    set_alert(con, '5xx', m.get('s5', 0) >= 5 and m['s5'] > 0.02 * m.get('n', 0), f"lỗi 5xx: {m.get('s5')}/5 phút")
    ns = sorted(r.get('n', 0) for r in rows[:-1])
    med = ns[len(ns) // 2] if ns else 0
    set_alert(con, 'spike', len(ns) >= 100 and m.get('n', 0) > max(300, 8 * med),
              f"lưu lượng tăng đột biến: {m.get('n')} request/5 phút (thường {med})")


def loop():
    next_pull = 0
    while True:
        t0 = time.time()
        try:
            con = db()
            with con:
                check(con)
            if t0 >= next_pull:
                next_pull = t0 + PULL
                with con:
                    pull(con)
                    con.execute('DELETE FROM ping WHERE ts<?', (int(t0) - 90 * 86400,))
                    con.execute('DELETE FROM metric WHERE t<?',
                                ((now() - datetime.timedelta(days=400)).strftime('%Y-%m-%d'),))
            con.close()
        except Exception:
            traceback.print_exc()
        time.sleep(max(1, CHECK - (time.time() - t0)))


# ---------------------------------------------------------------- dữ liệu cho dashboard.html
HERE = os.path.dirname(os.path.abspath(__file__))
RANGES = {'24h': (86400, 900, '15 phút'), '7d': (7 * 86400, 3600, '1 giờ'), '30d': (30 * 86400, 14400, '4 giờ')}
SUM = ('n', 's5', 's429', 's403')
AVG = ('cpu', 'mem_mb', 'p95')


def epoch(t):
    return int(datetime.datetime.fromisoformat(t).replace(tzinfo=VN).timestamp())


def events(con):
    """Cảnh báo của hub + của cron trên VPS, mới nhất trước."""
    out = []
    for ts, msg in con.execute('SELECT ts, msg FROM alert ORDER BY ts DESC LIMIT 50'):
        out.append({'ts': ts, 'ok': msg.startswith('✅'), 'src': 'munbox',
                    'msg': msg.lstrip('🔴✅ ').removeprefix('đã ổn: ')})
    for line in kv(con, 'vps_alerts', []):
        parts = line.split(' | ')
        try:
            ts = epoch(parts[0].split()[1])
        except (IndexError, ValueError):
            continue
        out += [{'ts': ts, 'ok': p.startswith('✅'), 'src': 'VPS', 'msg': p.lstrip('🔴✅ ').removeprefix('hết: ')}
                for p in parts[1:] if p and p[0] in '🔴✅']
    return sorted(out, key=lambda e: -e['ts'])[:50]


def payload(rng):
    span, step, label = RANGES[rng]
    con = db()
    try:
        t = int(time.time())
        r = con.execute('SELECT ts, ok, ms, note FROM ping ORDER BY ts DESC LIMIT 1').fetchone()
        first = con.execute('SELECT min(ts) FROM ping').fetchone()[0]
        uptime = []
        for name, sec in (('24 giờ', 86400), ('7 ngày', 7 * 86400), ('30 ngày', 30 * 86400)):
            v = con.execute('SELECT avg(ok) FROM ping WHERE ts>?', (t - sec,)).fetchone()[0]
            uptime.append({'n': name, 'v': None if v is None else v * 100, 'since': first,
                           'short': bool(first and first > t - sec + 3600)})      # chưa đo đủ cả khoảng
        b0 = t // 1800 - 47
        ok = dict(con.execute('SELECT ts/1800, avg(ok) FROM ping WHERE ts>=? GROUP BY 1', (b0 * 1800,)))
        strip = [{'t': b * 1800, 'v': ok.get(b)} for b in range(b0, b0 + 48)]

        k0, k1 = (t - span) // step + 1, t // step
        ping = dict(con.execute('SELECT ts/?, avg(ms) FROM ping WHERE ok AND ts>=? GROUP BY 1', (step, k0 * step)))
        cut = datetime.datetime.fromtimestamp(k0 * step, VN).strftime('%Y-%m-%dT%H:%M')
        groups = {}
        for (j,) in con.execute('SELECT j FROM metric WHERE t>=?', (cut,)):
            m = json.loads(j)
            groups.setdefault(epoch(m['t']) // step, []).append(m)
        ks = range(k0, k1 + 1)
        series = {'t': [k * step for k in ks], 'ping': [ping.get(k) for k in ks]}
        for f in SUM + AVG:
            col = []
            for k in ks:                           # p95 = 0 khi không có request thành công: coi là không có số
                v = [m[f] for m in groups.get(k, ()) if f in m and not (f == 'p95' and not m[f])]
                col.append(None if not v else sum(v) if f in SUM else round(sum(v) / len(v), 1))
            series[f] = col
        r2 = con.execute('SELECT j FROM metric ORDER BY t DESC LIMIT 1').fetchone()
        metric = json.loads(r2[0]) if r2 else None
        if metric:
            metric['ts'] = epoch(metric['t'])
        active = []
        for key, ts in con.execute('SELECT key, ts FROM active ORDER BY ts DESC').fetchall():
            a = con.execute('SELECT msg FROM alert WHERE key=? ORDER BY ts DESC LIMIT 1', (key,)).fetchone()
            active.append({'ts': ts, 'msg': a[0].lstrip('🔴✅ ') if a else key})
        return {'now': t, 'today': now().strftime('%Y-%m-%d'), 'target': TARGET, 'range': rng, 'step': label,
                'check': CHECK, 'pull': PULL, 'cert': kv(con, 'cert_days'), 'api': kv(con, 'api', 'chưa gọi'),
                'last': dict(zip(('ts', 'ok', 'ms', 'note'), r)) if r else None, 'uptime': uptime, 'strip': strip,
                'series': series, 'metric': metric, 'active': active, 'events': events(con),
                'stats': kv(con, 'stats', {})}
    finally:
        con.close()


CSP = ("default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; connect-src 'self'; "
       "base-uri 'none'; form-action 'none'; frame-ancestors 'none'")


class H(BaseHTTPRequestHandler):
    server_version, sys_version = 'hub', ''

    def reply(self, code, body, headers=(), ctype='text/html; charset=utf-8'):
        self.send_response(code)
        for k, v in (('Content-Type', ctype), ('Content-Length', str(len(body))),
                     ('Cache-Control', 'no-store'), ('X-Robots-Tag', 'noindex'), *headers):
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == '/healthz':
            return self.reply(200, b'ok')
        want = 'Basic ' + base64.b64encode(f'{USER}:{PASSWORD}'.encode()).decode()
        if not hmac.compare_digest(self.headers.get('Authorization', '').encode('latin-1', 'replace'), want.encode()):
            time.sleep(1)                          # làm chậm dò mật khẩu
            return self.reply(401, b'can dang nhap', [('WWW-Authenticate', 'Basic realm="monitor"')])
        u = urllib.parse.urlsplit(self.path)
        if u.path == '/':
            with open(os.path.join(HERE, 'dashboard.html'), 'rb') as f:
                return self.reply(200, f.read(), [('Content-Security-Policy', CSP), ('X-Frame-Options', 'DENY')])
        if u.path == '/api/data':
            rng = urllib.parse.parse_qs(u.query).get('range', ['24h'])[0]
            body = json.dumps(payload(rng if rng in RANGES else '24h'), ensure_ascii=False).encode()
            return self.reply(200, body, ctype='application/json')
        self.reply(404, b'404')

    def log_message(self, *a):
        pass


if __name__ == '__main__':
    if len(PASSWORD) < 8:
        raise SystemExit('cần HUB_PASSWORD ≥ 8 ký tự')
    db().close()
    threading.Thread(target=loop, daemon=True).start()
    ThreadingHTTPServer(('0.0.0.0', 8000), H).serve_forever()
