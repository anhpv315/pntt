#!/usr/bin/env python3
"""K4 — Dựng thống kê theo ngày từ log đã gom (data/logs/YYYY-MM-DD.jsonl.gz) → data/stats.db.

Chạy lại được: ngày nào file log đổi (kích thước khác lần dựng trước) thì xoá số liệu ngày đó rồi dựng lại.
Log thô chỉ giữ 30 ngày; bảng tổng hợp giữ mãi (không IP, không vid — chỉ số đếm).

  python3 stats_build.py                 # cron 23:55 (collect.sh) hoặc chạy tay
  python3 stats_build.py --all           # dựng lại mọi ngày còn log

Định nghĩa (G-110):
- "lượt xem" = GET trang HTML (không /api, không /doc-den), status 200 hoặc 304, UA không phải bot/công cụ;
  cộng lượt lấy từ cache trình duyệt do web/static/dem.js báo qua POST /api/xem (204, phải có cookie vid; G-108).
- "khách" = cookie vid, chưa có vid thì ip_hash (băm theo ngày, muối đổi khi container khởi động lại → có thể đếm
  trùng trong ngày có restart).
- Từ khoá tìm kiếm (/tim?q=) chỉ lưu khi có ≥ 2 khách khác nhau tìm trong ngày (không giữ chữ riêng của 1 người).
"""
import argparse
import collections
import glob
import gzip
import json
import os
import sqlite3
import unicodedata
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('PNTT_MON_DATA', os.path.join(HERE, 'data'))
BOTS = {'googlebot', 'bingbot', 'yandex', 'baiduspider', 'duckduckbot', 'applebot', 'facebookexternalhit',
        'curl', 'wget', 'bot', 'spider', 'crawl', '-'}
ID_ROUTES = ('/nhan-vat/', '/thuc-the/', '/arc/', '/chuong/')
SEARCH_MIN_VISITORS = 2

SCHEMA = """
CREATE TABLE IF NOT EXISTS built (day TEXT PRIMARY KEY, size INTEGER, at TEXT);
CREATE TABLE IF NOT EXISTS daily (day TEXT PRIMARY KEY, req INT, views INT, visitors INT, visitors_new INT,
  mob_visitors INT, bot_req INT, blocked INT, s304 INT, s4xx INT, s429 INT, s403 INT, s5xx INT,
  p50 INT, p95 INT, mb REAL, graph_clicks INT, searches INT);
CREATE TABLE IF NOT EXISTS page (day TEXT, route TEXT, id TEXT, views INT, visitors INT, PRIMARY KEY (day, route, id));
CREATE TABLE IF NOT EXISTS search (day TEXT, q TEXT, n INT, visitors INT, PRIMARY KEY (day, q));
CREATE TABLE IF NOT EXISTS pair (day TEXT, a TEXT, b TEXT, n INT, visitors INT, PRIMARY KEY (day, a, b));
CREATE TABLE IF NOT EXISTS progress (day TEXT, bucket INT, visitors INT, PRIMARY KEY (day, bucket));
CREATE TABLE IF NOT EXISTS referrer (day TEXT, host TEXT, views INT, visitors INT, PRIMARY KEY (day, host));
CREATE TABLE IF NOT EXISTS agent (day TEXT, ua TEXT, req INT, PRIMARY KEY (day, ua));
CREATE TABLE IF NOT EXISTS hourly (day TEXT, hour INT, views INT, visitors INT, PRIMARY KEY (day, hour));
"""
TABLES = ('daily', 'page', 'search', 'pair', 'progress', 'referrer', 'agent', 'hourly')


def pct(xs, p):
    if not xs:
        return 0
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(len(xs) * p))]


def norm_q(s):
    s = unicodedata.normalize('NFC', s).strip().lower()
    return ' '.join(s.split())[:60]


def route_of(path):
    """('/nhan-vat/{id}', 'c00001') hoặc (path, '')."""
    for pre in ID_ROUTES:
        if path.startswith(pre) and len(path) > len(pre):
            return pre + '{id}', path[len(pre):].strip('/')[:40]
    return path, ''


def records(path):
    with gzip.open(path, 'rt', encoding='utf-8', errors='replace') as f:
        for line in f:
            if line.startswith('{'):
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                if 's' in r and 'p' in r:
                    yield r


def build_day(con, day, path):
    req = bot = blocked = s304 = s4 = s429 = s403 = s5 = 0
    byt = 0
    ms = []
    vis, vis_new, vis_mob = set(), set(), set()
    page_v = collections.Counter()
    page_u = collections.defaultdict(set)
    srch_n = collections.Counter()
    srch_u = collections.defaultdict(set)
    pair_n = collections.Counter()
    pair_u = collections.defaultdict(set)
    last_dd = {}
    ref_v = collections.Counter()
    ref_u = collections.defaultdict(set)
    agents = collections.Counter()
    hour_v = collections.Counter()
    hour_u = collections.defaultdict(set)
    views = graph = searches = 0

    for r in records(path):
        req += 1
        s, p, ua = r['s'], r['p'], r.get('ua', '-')
        agents[ua] += 1
        byt += r.get('b', 0)
        if r.get('blk'):
            blocked += 1
        s304 += s == 304
        s4 += 400 <= s < 500
        s429 += s == 429
        s403 += s == 403
        s5 += s >= 500
        if s < 400 and not r.get('blk'):
            ms.append(r.get('ms', 0))
        if ua in BOTS:
            bot += 1
            continue
        v = r.get('v', '-')
        beacon = p == '/api/xem' and r.get('m') == 'POST' and s == 204 and v != '-'
        if not beacon and (s not in (200, 304) or r.get('m', 'GET') != 'GET'):
            continue
        who = v if v != '-' else 'ip:' + r.get('ip', '-')
        if r.get('dd'):
            last_dd[who] = r['dd']
        q = urllib.parse.parse_qs(r.get('q', ''))
        if beacon:
            p = q.get('p', [''])[0]
            if not p.startswith('/'):
                continue
        if p == '/api/cap.json':
            a, b = sorted([q.get('a', [''])[0][:12], q.get('b', [''])[0][:12]])
            if a and b:
                graph += 1
                pair_n[(a, b)] += 1
                pair_u[(a, b)].add(who)
            continue
        if p.startswith('/api/') or p == '/doc-den':
            continue
        views += 1
        vis.add(who)
        if v == '-':
            vis_new.add(who)                     # chưa có cookie vid = lần đầu vào (hoặc chặn cookie)
        if r.get('mob'):
            vis_mob.add(who)
        route, rid = route_of(p)
        page_v[(route, rid)] += 1
        page_u[(route, rid)].add(who)
        if rid:                                  # thêm 1 dòng tổng của route
            page_v[(route, '')] += 1
            page_u[(route, '')].add(who)
        h = int(r.get('t', 'T00')[11:13] or 0)
        hour_v[h] += 1
        hour_u[h].add(who)
        if r.get('ref'):
            ref_v[r['ref']] += 1
            ref_u[r['ref']].add(who)
        if p == '/tim' and q.get('q'):
            k = norm_q(q['q'][0])
            if k:
                searches += 1
                srch_n[k] += 1
                srch_u[k].add(who)

    for t in TABLES:
        con.execute(f'DELETE FROM {t} WHERE day=?', (day,))
    con.execute('INSERT INTO daily VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                (day, req, views, len(vis), len(vis_new), len(vis_mob), bot, blocked, s304, s4, s429, s403, s5,
                 pct(ms, .5), pct(ms, .95), round(byt / 1048576, 2), graph, searches))
    con.executemany('INSERT INTO page VALUES (?,?,?,?,?)',
                    [(day, k[0], k[1], n, len(page_u[k])) for k, n in page_v.items()])
    con.executemany('INSERT INTO search VALUES (?,?,?,?)',
                    [(day, k, n, len(srch_u[k])) for k, n in srch_n.items() if len(srch_u[k]) >= SEARCH_MIN_VISITORS])
    con.executemany('INSERT INTO pair VALUES (?,?,?,?,?)',
                    [(day, k[0], k[1], n, len(pair_u[k])) for k, n in pair_n.items()])
    buckets = collections.Counter(min(dd // 100, 99) * 100 for dd in last_dd.values())
    con.executemany('INSERT INTO progress VALUES (?,?,?)', [(day, b, n) for b, n in buckets.items()])
    con.executemany('INSERT INTO referrer VALUES (?,?,?,?)',
                    [(day, k, n, len(ref_u[k])) for k, n in ref_v.items()])
    con.executemany('INSERT INTO agent VALUES (?,?,?)', [(day, k, n) for k, n in agents.items()])
    con.executemany('INSERT INTO hourly VALUES (?,?,?,?)',
                    [(day, h, n, len(hour_u[h])) for h, n in hour_v.items()])
    return req, views, len(vis)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--all', action='store_true', help='dựng lại mọi ngày còn log')
    a = ap.parse_args()
    con = sqlite3.connect(os.path.join(DATA, 'stats.db'))
    con.executescript(SCHEMA)
    built = dict(con.execute('SELECT day, size FROM built'))
    for path in sorted(glob.glob(os.path.join(DATA, 'logs', '*.jsonl.gz'))):
        day = os.path.basename(path)[:10]
        size = os.path.getsize(path)
        if not a.all and built.get(day) == size:
            continue
        req, views, vis = build_day(con, day, path)
        con.execute("INSERT OR REPLACE INTO built VALUES (?, ?, datetime('now'))", (day, size))
        con.commit()
        print(f'{day}: {req} request, {views} lượt xem, {vis} khách')
    con.close()


if __name__ == '__main__':
    main()
