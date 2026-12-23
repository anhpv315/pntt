"""GET /api/monitor: số liệu cho trung tâm giám sát (deploy/hub). Chỉ đọc file do deploy/monitor ghi.

Cần PNTT_MONITOR_TOKEN (≥ 24 ký tự) + header `Authorization: Bearer <token>`; thiếu hoặc sai → 404 như không có.
PNTT_MON_DIR = thư mục monitor/data của máy chủ, gắn chỉ đọc. Không đọc .env, log thô; không có IP.
"""
import datetime
import glob
import hmac
import json
import os
import sqlite3

DIR = os.environ.get('PNTT_MON_DIR', '/monitor')
TOKEN = os.environ.get('PNTT_MONITOR_TOKEN', '')


def allowed(authorization):
    return len(TOKEN) >= 24 and hmac.compare_digest(authorization.encode('latin-1', 'replace'),
                                                    f'Bearer {TOKEN}'.encode())


def _tail(path, n):
    try:
        with open(path, 'rb') as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - n * 400))
            return f.read().decode('utf-8', 'replace').splitlines()[-n:]
    except OSError:
        return []


def _metrics(since):
    rows = []
    for path in sorted(glob.glob(os.path.join(DIR, 'metrics', '*.jsonl')))[-2:]:
        for line in _tail(path, 600):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get('t', '') > since:
                rows.append(r)
    return rows[-576:]          # tối đa 2 ngày (5 phút/dòng)


def _stats():
    path = os.path.join(DIR, 'stats.db')
    if not os.path.exists(path):
        return {}
    since = (datetime.datetime.utcnow() + datetime.timedelta(hours=7, days=-6)).strftime('%Y-%m-%d')
    con = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=5)
    con.row_factory = sqlite3.Row

    def q(sql, *a):
        return [dict(r) for r in con.execute(sql, a)]

    try:
        return {
            'days': q('SELECT * FROM daily ORDER BY day DESC LIMIT 30'),
            'pages': q("SELECT route, id, sum(views) views FROM page WHERE day>=? AND id!='' "
                       'GROUP BY route, id ORDER BY views DESC LIMIT 20', since),
            'routes': q("SELECT route, sum(views) views FROM page WHERE day>=? AND id='' "
                        'GROUP BY route ORDER BY views DESC LIMIT 15', since),
            'referrers': q('SELECT host, sum(views) views FROM referrer WHERE day>=? '
                           'GROUP BY host ORDER BY views DESC LIMIT 15', since),
            'agents': q('SELECT ua, sum(req) req FROM agent WHERE day>=? GROUP BY ua ORDER BY req DESC', since),
            'searches': q('SELECT q, sum(n) n FROM search WHERE day>=? GROUP BY q ORDER BY n DESC LIMIT 15', since),
            'hourly': q('SELECT hour, sum(views) views FROM hourly WHERE day>=? GROUP BY hour ORDER BY hour', since),
        }
    finally:
        con.close()


def snapshot(since=''):
    try:
        stats = _stats()
    except sqlite3.Error:
        stats = {}
    return {'metrics': _metrics(since[:16]), 'alerts': _tail(os.path.join(DIR, 'alerts.log'), 20), 'stats': stats}
