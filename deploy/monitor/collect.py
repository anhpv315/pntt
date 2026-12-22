#!/usr/bin/env python3
"""K4 — Giám sát trên máy chủ, cron 5 phút/lần (chỉ dùng thư viện chuẩn, python3 của máy chủ).

Mỗi lượt:
  1. Gom log container (`docker logs --since <lần trước> --until <bây giờ>`) nối vào data/logs/YYYY-MM-DD.jsonl.gz
     (log Docker chỉ giữ 5 MB × 2, khoảng 1–2 ngày; ở đây giữ KEEP_LOG_DAYS ngày). Dòng không phải JSON
     (traceback, log uvicorn) cũng giữ để `tools/log_report.py` đếm lỗi.
  2. Ghi 1 dòng chỉ số vào data/metrics/YYYY-MM.jsonl: trạng thái/health/restart container, CPU/RAM (docker stats),
     RAM/đĩa/load máy chủ, và từ log của lượt: số request, 5xx, 429/403, p50/p95 ms, traceback.
  3. Cảnh báo khi vượt ngưỡng (ALERTS), mỗi loại tối đa 1 lần/giờ, báo "đã ổn" khi hết; ghi data/alerts.log và gửi
     Telegram nếu data/.env có TG_TOKEN, TG_CHAT.

  python3 collect.py                      # chạy thật (cron)
  python3 collect.py --fake DIR --now 2026-12-23T10:00:00   # thử ở local: DIR có logs.txt, inspect.txt, stats.json
"""
import argparse
import datetime
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get('PNTT_MON_DATA', os.path.join(HERE, 'data'))
NAME = os.environ.get('PNTT_CONTAINER', 'pntt-wiki')
VN = datetime.timezone(datetime.timedelta(hours=7))
KEEP_LOG_DAYS = 30
KEEP_METRIC_MONTHS = 13
COOLDOWN = 3600

# (khoá, mô tả, hàm điều kiện trên bản ghi chỉ số m)
ALERTS = [
    ('down', 'container không chạy', lambda m: m.get('state') not in (None, 'running')),
    ('unhealthy', 'healthcheck báo unhealthy', lambda m: m.get('health') == 'unhealthy'),
    ('restart', 'container vừa khởi động lại', lambda m: m.get('restarted')),
    ('mem', 'RAM container > 90% giới hạn', lambda m: m.get('mem_pct', 0) > 90),
    ('5xx', 'lỗi 5xx > 2% (≥ 5 lỗi)', lambda m: m.get('s5', 0) >= 5 and m['s5'] > 0.02 * m.get('n', 0)),
    ('slow', 'p95 > 1,5 s (≥ 20 request)', lambda m: m.get('n', 0) >= 20 and m.get('p95', 0) > 1500),
    ('429', 'hơn 300 request bị chặn 429 trong 5 phút (có thể bị dội)', lambda m: m.get('s429', 0) > 300),
    ('trace', 'có traceback trong log', lambda m: m.get('trace', 0) > 0),
    ('disk', 'đĩa còn < 10%', lambda m: m.get('disk_free_pct', 100) < 10),
    ('hostmem', 'RAM máy chủ còn < 80 MB', lambda m: 0 < m.get('host_avail_mb', 999) < 80),
]


def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout + r.stderr
    except Exception as e:                      # docker không có/treo
        return 1, str(e)


def load_env():
    env = {}
    p = os.path.join(DATA, '.env')
    if os.path.exists(p):
        for line in open(p, encoding='utf-8'):
            if '=' in line and not line.lstrip().startswith('#'):
                k, v = line.strip().split('=', 1)
                env[k.strip()] = v.strip().strip('"\'')
    return env


def pct(xs, p):
    if not xs:
        return 0
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(len(xs) * p))]


def parse_mem(s):
    """'123.4MiB' -> MB."""
    m = re.match(r'([\d.]+)\s*([KMG]i?B|B)', s.strip())
    if not m:
        return 0.0
    n, u = float(m.group(1)), m.group(2)
    return n * {'B': 1 / 1048576, 'KiB': 1 / 1024, 'KB': 1 / 1024, 'MiB': 1, 'MB': 1, 'GiB': 1024, 'GB': 1024}[u]


def log_stats(lines):
    n = s5 = s429 = s403 = trace = 0
    ms = []
    for line in lines:
        if line.startswith('{'):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if 's' not in r:
                continue
            n += 1
            s = r['s']
            s5 += s >= 500
            s429 += s == 429
            s403 += s == 403
            if s < 400 and not r.get('blk'):
                ms.append(r.get('ms', 0))
        elif 'Traceback' in line or ' ERROR ' in line or line.startswith('ERROR'):
            trace += 1
    return {'n': n, 's5': s5, 's429': s429, 's403': s403, 'trace': trace,
            'p50': pct(ms, 0.5), 'p95': pct(ms, 0.95)}


def host_stats():
    out = {}
    try:
        mi = dict(l.split(':', 1) for l in open('/proc/meminfo'))
        out['host_avail_mb'] = round(int(mi['MemAvailable'].split()[0]) / 1024)
        out['load1'] = float(open('/proc/loadavg').read().split()[0])
    except Exception:
        pass
    try:
        du = shutil.disk_usage(DATA)
        out['disk_free_pct'] = round(du.free * 100 / du.total, 1)
    except Exception:
        pass
    return out


def notify(env, text):
    tok, chat = env.get('TG_TOKEN'), env.get('TG_CHAT')
    if not (tok and chat):
        return
    try:
        data = urllib.parse.urlencode({'chat_id': chat, 'text': text}).encode()
        urllib.request.urlopen(f'https://api.telegram.org/bot{tok}/sendMessage', data, timeout=10)
    except Exception as e:
        print('telegram lỗi:', e, file=sys.stderr)


def prune(now):
    cut = (now - datetime.timedelta(days=KEEP_LOG_DAYS)).strftime('%Y-%m-%d')
    d = os.path.join(DATA, 'logs')
    for f in os.listdir(d):
        if f[:10] < cut:
            os.remove(os.path.join(d, f))
    mcut = (now.replace(day=1) - datetime.timedelta(days=31 * KEEP_METRIC_MONTHS)).strftime('%Y-%m')
    d = os.path.join(DATA, 'metrics')
    for f in os.listdir(d):
        if f[:7] < mcut:
            os.remove(os.path.join(d, f))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--fake', help='thư mục dữ liệu giả để thử (logs.txt, inspect.txt, stats.json)')
    ap.add_argument('--now', help='giờ VN giả, ISO')
    a = ap.parse_args()

    now = datetime.datetime.fromisoformat(a.now).replace(tzinfo=VN) if a.now else datetime.datetime.now(VN)
    for sub in ('logs', 'metrics'):
        os.makedirs(os.path.join(DATA, sub), exist_ok=True)
    state_p = os.path.join(DATA, 'state.json')
    state = json.load(open(state_p)) if os.path.exists(state_p) else {}
    since = state.get('since') or (now - datetime.timedelta(minutes=5)).isoformat()
    until = now.isoformat()

    # 1. log
    if a.fake:
        txt = open(os.path.join(a.fake, 'logs.txt'), encoding='utf-8').read()
        rc_l = 0
    else:
        rc_l, txt = run(['docker', 'logs', '--since', since, '--until', until, NAME])
    lines = [l for l in txt.splitlines() if l.strip()] if rc_l == 0 else []
    if lines:
        with gzip.open(os.path.join(DATA, 'logs', now.strftime('%Y-%m-%d') + '.jsonl.gz'), 'at',
                       encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
    if rc_l == 0:                               # docker lỗi thì giữ mốc cũ để lượt sau gom bù
        state['since'] = until

    # 2. chỉ số
    m = {'t': now.strftime('%Y-%m-%dT%H:%M')}
    if a.fake:
        rc_i, ins = 0, open(os.path.join(a.fake, 'inspect.txt')).read()
    else:
        rc_i, ins = run(['docker', 'inspect', '-f',
                         '{{.State.Status}} {{if .State.Health}}{{.State.Health.Status}}{{else}}-{{end}} '
                         '{{.RestartCount}} {{.State.StartedAt}}', NAME])
    if rc_i == 0 and len(ins.split()) >= 4:
        st, health, rcount, started = ins.split()[:4]
        m.update(state=st, health=health, restarts=int(rcount))
        m['restarted'] = bool(state.get('started') and started != state['started'])
        state['started'] = started
    else:
        m['state'] = 'missing'
    if m.get('state') == 'running':
        if a.fake:
            rc_s, sj = 0, open(os.path.join(a.fake, 'stats.json')).read()
        else:
            rc_s, sj = run(['docker', 'stats', '--no-stream', '--format', '{{json .}}', NAME])
        try:
            s = json.loads(sj.strip().splitlines()[0])
            used, lim = (parse_mem(x) for x in s['MemUsage'].split('/'))
            m.update(cpu=float(s['CPUPerc'].rstrip('%')), mem_mb=round(used, 1),
                     mem_pct=round(used * 100 / lim, 1) if lim else 0)
        except Exception:
            pass
    m.update(log_stats(lines))
    m.update(host_stats())
    with open(os.path.join(DATA, 'metrics', now.strftime('%Y-%m') + '.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps(m, ensure_ascii=False, separators=(',', ':')) + '\n')

    # 3. cảnh báo (mỗi loại 1 lần/giờ khi còn lỗi; báo 'đã ổn' khi hết)
    env = load_env()
    active = state.get('alerts', {})
    msgs = []
    ts = now.timestamp()
    for key, desc, cond in ALERTS:
        try:
            bad = bool(cond(m))
        except Exception:
            bad = False
        if bad and ts - active.get(key, 0) >= COOLDOWN:
            msgs.append(f'🔴 {desc}')
            active[key] = ts
        elif not bad and key in active:
            if key not in ('restart', 'trace'):     # sự kiện tức thời: không báo 'đã ổn'
                msgs.append(f'✅ hết: {desc}')
            del active[key]
    state['alerts'] = active
    if msgs:
        detail = (f"n={m.get('n')} 5xx={m.get('s5')} 429={m.get('s429')} p95={m.get('p95')}ms "
                  f"mem={m.get('mem_mb', '-')}MB cpu={m.get('cpu', '-')}% health={m.get('health', '-')}")
        text = f"PNTTWIKI {m['t']} (giờ VN)\n" + '\n'.join(msgs) + '\n' + detail
        with open(os.path.join(DATA, 'alerts.log'), 'a', encoding='utf-8') as f:
            f.write(text.replace('\n', ' | ') + '\n')
        notify(env, text)
        print(text)

    json.dump(state, open(state_p + '.tmp', 'w'))
    os.replace(state_p + '.tmp', state_p)
    prune(now)


if __name__ == '__main__':
    main()
