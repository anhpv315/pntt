#!/usr/bin/env python3
"""K4 — Dashboard HTML tĩnh (1 file, không thư viện ngoài, không gọi mạng) từ dữ liệu giám sát.

  python3 deploy/monitor/stats_html.py --data data/monitor --db data/pntt.db --out data/monitor/dashboard.html

Đọc: <data>/stats.db (stats_build.py), <data>/metrics/*.jsonl (collect.py), <data>/alerts.log.
--db (tuỳ chọn) để hiện tên nhân vật/thực thể/arc thay mã. Thường chạy ở máy local sau `tools/stats_pull.sh`.
"""
import argparse
import datetime
import glob
import html
import json
import os
import sqlite3

E = html.escape


def fmt(n):
    if n is None:
        return '–'
    if isinstance(n, float) and not n.is_integer():
        return f'{n:,.1f}'.replace(',', ' ').replace('.', ',')
    return f'{int(n):,}'.replace(',', '.')


# ---------------------------------------------------------------- biểu đồ SVG
def gap(points, pw):
    """Cứ bao nhiêu điểm thì in 1 nhãn trục để nhãn không đè nhau (ước 6,5 px/ký tự cỡ 11px)."""
    wmax = max(len(tick(str(l))) for l, _ in points) * 6.5 + 10
    return max(1, -(-int(len(points) * wmax) // int(pw)))


def tick(lab):
    """Nhãn trục ngắn: '2026-12-16 10h' -> '12-16 10h', '2026-12-16' -> '12-16', nhãn khác giữ nguyên."""
    return lab[5:] if lab[:4].isdigit() and lab[4:5] == '-' else lab

def bars(points, title, unit='', w=640, h=180):
    """points = [(nhãn, giá trị)]; 1 series → 1 màu, không chú giải; tooltip theo cột (vùng bấm cao hết khung)."""
    if not points:
        return f'<figure class="chart"><figcaption>{E(title)}</figcaption><p class="empty">Chưa có số liệu</p></figure>'
    L, R, T, B = 44, 8, 10, 24
    pw, ph = w - L - R, h - T - B
    mx = max(v for _, v in points) or 1
    step = pw / len(points)
    bw = max(2, min(28, step - 2))
    g = []
    for k in range(5):                                       # lưới mờ + nhãn trục
        y = T + ph - ph * k / 4
        g.append(f'<line class="grid" x1="{L}" x2="{w - R}" y1="{y:.1f}" y2="{y:.1f}"/>'
                 f'<text class="ax" x="{L - 6}" y="{y + 4:.1f}" text-anchor="end">{fmt(round(mx * k / 4))}</text>')
    every = gap(points, pw)
    for i, (lab, v) in enumerate(points):
        x = L + i * step + (step - bw) / 2
        bh = ph * v / mx
        r = min(4, bw / 2, bh)
        y = T + ph - bh
        g.append(f'<g class="hit"><title>{E(str(lab))}: {fmt(v)}{unit}</title>'
                 f'<rect class="hitbox" x="{L + i * step:.1f}" y="{T}" width="{step:.1f}" height="{ph}"/>'
                 f'<path class="bar" d="M{x:.1f},{T + ph} v{-(bh - r):.1f} q0,{-r:.1f} {r:.1f},{-r:.1f} '
                 f'h{bw - 2 * r:.1f} q{r:.1f},0 {r:.1f},{r:.1f} v{bh - r:.1f} z"/></g>' if bh > 0 else
                 f'<g class="hit"><title>{E(str(lab))}: 0{unit}</title>'
                 f'<rect class="hitbox" x="{L + i * step:.1f}" y="{T}" width="{step:.1f}" height="{ph}"/></g>')
        if i % every == 0:
            g.append(f'<text class="ax" x="{L + i * step + step / 2:.1f}" y="{h - 6}" text-anchor="middle">'
                     f'{E(tick(str(lab)))}</text>')
    g.append(f'<line class="base" x1="{L}" x2="{w - R}" y1="{T + ph}" y2="{T + ph}"/>')
    return (f'<figure class="chart"><figcaption>{E(title)}</figcaption>'
            f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{E(title)}">{"".join(g)}</svg></figure>')


def line(points, title, unit='', w=640, h=180, ref=None):
    """points = [(nhãn, giá trị|None)]; đường 2px, điểm có tooltip; ref = ngưỡng cảnh báo (nét đứt)."""
    pts = [(l, v) for l, v in points if v is not None]
    if not pts:
        return f'<figure class="chart"><figcaption>{E(title)}</figcaption><p class="empty">Chưa có số liệu</p></figure>'
    L, R, T, B = 44, 8, 10, 24
    pw, ph = w - L - R, h - T - B
    mx = max([v for _, v in pts] + ([ref * 1.15] if ref else [])) or 1      # chừa chỗ cho nhãn ngưỡng
    n = max(1, len(points) - 1)
    X = lambda i: L + pw * i / n
    Y = lambda v: T + ph - ph * v / mx
    g = []
    for k in range(5):
        y = T + ph - ph * k / 4
        g.append(f'<line class="grid" x1="{L}" x2="{w - R}" y1="{y:.1f}" y2="{y:.1f}"/>'
                 f'<text class="ax" x="{L - 6}" y="{y + 4:.1f}" text-anchor="end">{fmt(round(mx * k / 4))}</text>')
    if ref:
        g.append(f'<line class="ref" x1="{L}" x2="{w - R}" y1="{Y(ref):.1f}" y2="{Y(ref):.1f}"/>'
                 f'<text class="ax" x="{w - R}" y="{Y(ref) - 4:.1f}" text-anchor="end">ngưỡng {fmt(ref)}{unit}</text>')
    d, seg = [], False
    for i, (l, v) in enumerate(points):
        if v is None:
            seg = False
            continue
        d.append(f'{"L" if seg else "M"}{X(i):.1f},{Y(v):.1f}')
        seg = True
    g.append(f'<path class="line" d="{" ".join(d)}"/>')
    step = pw / max(1, len(points))
    for i, (l, v) in enumerate(points):
        if v is not None:
            g.append(f'<g class="hit"><title>{E(str(l))}: {fmt(v)}{unit}</title>'
                     f'<rect class="hitbox" x="{X(i) - step / 2:.1f}" y="{T}" width="{step:.1f}" height="{ph}"/>'
                     f'<circle class="dot" cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4"/></g>')
    every = gap(points, pw)
    for i, (l, _) in enumerate(points):
        if i % every == 0:
            g.append(f'<text class="ax" x="{X(i):.1f}" y="{h - 6}" text-anchor="middle">{E(tick(str(l)))}</text>')
    g.append(f'<line class="base" x1="{L}" x2="{w - R}" y1="{T + ph}" y2="{T + ph}"/>')
    return (f'<figure class="chart"><figcaption>{E(title)}</figcaption>'
            f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{E(title)}">{"".join(g)}</svg></figure>')


def table(title, head, rows, num_from=1):
    if not rows:
        return f'<section class="tbl"><h3>{E(title)}</h3><p class="empty">Chưa có số liệu</p></section>'
    th = ''.join(f'<th{" class=n" if i >= num_from else ""}>{E(h)}</th>' for i, h in enumerate(head))
    tr = ''.join('<tr>' + ''.join(f'<td{" class=n" if i >= num_from else ""}>'
                                  f'{fmt(c) if isinstance(c, (int, float)) else E(str(c))}</td>'
                                  for i, c in enumerate(r)) + '</tr>' for r in rows)
    return f'<section class="tbl"><h3>{E(title)}</h3><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></section>'


def tile(label, value, sub=''):
    return f'<div class="tile"><div class="lab">{E(label)}</div><div class="val">{value}</div><div class="sub">{sub}</div></div>'


CSS = """
:root{--bg:#f6f6f4;--surface:#ffffff;--ink:#1d1d1b;--ink2:#5e5e5a;--line:#e4e4e0;--series:#257de0;
--good:#0aac23;--crit:#dc3c3d;--warn:#b07800}
@media (prefers-color-scheme:dark){:root{--bg:#111111;--surface:#191919;--ink:#ececea;--ink2:#a3a3a0;
--line:#2e2e2c;--series:#338ced;--good:#0aac23;--crit:#e0514f;--warn:#fbb315}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:14px/1.45 system-ui,-apple-system,
"Segoe UI",Roboto,sans-serif}main{max-width:1320px;margin:0 auto;padding:20px}
h1{font-size:20px;margin:0 0 2px}h2{font-size:16px;margin:28px 0 10px}h3{font-size:14px;margin:0 0 8px}
.meta{color:var(--ink2);font-size:13px}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px}
.tile,.chart,.tbl{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:12px 14px;margin:0}
.lab{color:var(--ink2);font-size:12px}.val{font-size:24px;font-weight:600;font-variant-numeric:tabular-nums}
.sub{color:var(--ink2);font-size:12px;min-height:1em}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:12px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px;align-items:start}
figcaption{font-weight:600;font-size:13px;margin-bottom:6px}svg{width:100%;height:auto;display:block}
.grid{stroke:var(--line);stroke-width:1}.base{stroke:var(--ink2);stroke-width:1}
.ax{fill:var(--ink2);font-size:11px;font-variant-numeric:tabular-nums}
.bar{fill:var(--series)}.line{fill:none;stroke:var(--series);stroke-width:2;stroke-linejoin:round}
.dot{fill:var(--series);stroke:var(--surface);stroke-width:2;opacity:0}.hit:hover .dot{opacity:1}
.hitbox{fill:transparent}.hit:hover .hitbox{fill:var(--line);opacity:.5}.hit:hover .bar{opacity:.85}
.ref{stroke:var(--crit);stroke-width:1;stroke-dasharray:4 4}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{text-align:left;padding:4px 6px;border-bottom:1px solid var(--line);font-size:13px;vertical-align:top}
th{color:var(--ink2);font-weight:500}.n{text-align:right;white-space:nowrap}
.empty{color:var(--ink2);font-style:italic;margin:4px 0}
.st{font-weight:600}.st.ok{color:var(--good)}.st.bad{color:var(--crit)}
.alerts{font:12px/1.5 ui-monospace,Menlo,monospace;white-space:pre-wrap;color:var(--ink2);max-height:260px;overflow:auto}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default='data/monitor')
    ap.add_argument('--db', default='data/pntt.db', help='DB wiki để tra tên (bỏ qua nếu không có)')
    ap.add_argument('--days', type=int, default=30)
    ap.add_argument('--top', type=int, default=15)
    ap.add_argument('--out')
    a = ap.parse_args()
    out = a.out or os.path.join(a.data, 'dashboard.html')

    names = {}
    if a.db and os.path.exists(a.db):
        w = sqlite3.connect(f'file:{a.db}?mode=ro', uri=True)
        for t in ('characters', 'entities', 'arcs'):
            names.update({str(i): n for i, n in w.execute(f'SELECT id, name FROM {t}')})
    nm = lambda i: f'{names[i]} ({i})' if i in names else i

    S = sqlite3.connect(os.path.join(a.data, 'stats.db')) if os.path.exists(os.path.join(a.data, 'stats.db')) else None
    days = [r for r in S.execute('SELECT * FROM daily ORDER BY day DESC LIMIT ?', (a.days,))][::-1] if S else []
    cols = [d[0] for d in S.execute('SELECT * FROM daily LIMIT 0').description] if S else []
    D = [dict(zip(cols, r)) for r in days]
    since = D[0]['day'] if D else '9999'

    def q(sql, *args):
        return list(S.execute(sql, (since,) + args)) if S else []

    # chỉ số 7 ngày (collect.py)
    M = []
    for f in sorted(glob.glob(os.path.join(a.data, 'metrics', '*.jsonl')))[-2:]:
        M += [json.loads(l) for l in open(f, encoding='utf-8') if l.strip()]
    if M:
        cut = (datetime.datetime.fromisoformat(M[-1]['t']) - datetime.timedelta(days=7)).strftime('%Y-%m-%dT%H:%M')
        M = [m for m in M if m['t'] >= cut]
    up = [m for m in M if m.get('state') == 'running' and m.get('health') != 'unhealthy']
    hourly_m = {}
    for m in M:                                              # gộp theo giờ cho biểu đồ
        k = m['t'][:13]
        h = hourly_m.setdefault(k, {'mem': [], 'p95': [], 's5': 0, 'n': 0})
        if m.get('mem_mb') is not None:
            h['mem'].append(m['mem_mb'])
        if m.get('n'):
            h['p95'].append(m.get('p95', 0))
        h['s5'] += m.get('s5', 0)
        h['n'] += m.get('n', 0)
    alerts = []
    ap_ = os.path.join(a.data, 'alerts.log')
    if os.path.exists(ap_):
        alerts = open(ap_, encoding='utf-8').read().splitlines()[-30:][::-1]

    last = D[-1] if D else {}
    sumv = lambda k: sum(d[k] for d in D)
    cur = M[-1] if M else {}
    ok = cur.get('state') == 'running' and cur.get('health') != 'unhealthy'
    status = (f'<span class="st ok">● Đang chạy</span>' if ok else
              f'<span class="st bad">▲ {E(cur.get("state", "chưa có số liệu"))}</span>') if M else '–'

    p = []
    p.append(f'<h1>PNTTWIKI — giám sát &amp; thống kê</h1><p class="meta">Dựng lúc '
             f'{datetime.datetime.now().strftime("%Y-%m-%d %H:%M")} · thống kê {len(D)} ngày gần nhất'
             f'{" (" + D[0]["day"] + " → " + D[-1]["day"] + ")" if D else ""} · chỉ số dịch vụ 7 ngày · '
             f'không có IP thô, "khách" = cookie vid hoặc IP băm theo ngày. Lượt xem lặp lại lấy từ cache trình '
             f'duyệt không được đếm (G-108).</p>')

    p.append('<h2>Dịch vụ</h2><div class="tiles">')
    p.append(tile('Trạng thái hiện tại', status, E(f'lúc {cur.get("t", "–")}, health {cur.get("health", "–")}')))
    p.append(tile('Thời gian hoạt động 7 ngày', f'{len(up) * 100 / len(M):.2f}%' if M else '–', f'{len(M)} lượt đo 5 phút'))
    p.append(tile('RAM container', f'{fmt(cur.get("mem_mb"))} MB', f'cao nhất 7 ngày {fmt(max([m.get("mem_mb", 0) for m in M] or [0]))} MB / 320'))
    p.append(tile('CPU', f'{fmt(cur.get("cpu"))}%', f'tải máy chủ {fmt(cur.get("load1"))}'))
    p.append(tile('p95 thời gian phản hồi', f'{fmt(last.get("p95"))} ms', f'ngày {last.get("day", "–")}'))
    p.append(tile('Lỗi 5xx', fmt(last.get('s5xx')), f'ngày {last.get("day", "–")}; 7 ngày: {fmt(sum(m.get("s5", 0) for m in M))}'))
    p.append(tile('Cảnh báo', fmt(len(alerts)), '30 dòng gần nhất trong alerts.log'))
    p.append('</div>')
    hk = sorted(hourly_m)
    p.append('<div class="grid2" style="margin-top:12px">')
    p.append(line([(k.replace('T', ' ') + 'h', max(hourly_m[k]['mem']) if hourly_m[k]['mem'] else None) for k in hk],
                  'RAM container cao nhất mỗi giờ (MB)', ' MB', ref=288))
    p.append(line([(k.replace('T', ' ') + 'h', max(hourly_m[k]['p95']) if hourly_m[k]['p95'] else None) for k in hk],
                  'p95 thời gian phản hồi mỗi giờ (ms)', ' ms', ref=1500))
    p.append(bars([(k.replace('T', ' ') + 'h', hourly_m[k]['s5']) for k in hk], 'Lỗi 5xx mỗi giờ'))
    p.append(bars([(d['day'], d['s429']) for d in D], 'Request bị chặn 429 mỗi ngày'))
    p.append('</div>')

    p.append('<h2>Người đọc</h2><div class="tiles">')
    p.append(tile(f'Lượt xem {last.get("day", "")}', fmt(last.get('views')), f'{len(D)} ngày: {fmt(sumv("views")) if D else "–"}'))
    p.append(tile('Khách', fmt(last.get('visitors')), f'mới {fmt(last.get("visitors_new"))}'))
    p.append(tile('Trên điện thoại', f'{last["mob_visitors"] * 100 / last["visitors"]:.0f}%' if last.get('visitors') else '–', 'tỉ lệ khách'))
    p.append(tile('Lượt tìm kiếm', fmt(last.get('searches')), f'{len(D)} ngày: {fmt(sumv("searches")) if D else "–"}'))
    p.append(tile('Bấm cạnh đồ thị Quan hệ', fmt(last.get('graph_clicks')), f'{len(D)} ngày: {fmt(sumv("graph_clicks")) if D else "–"}'))
    p.append(tile('Request của bot/công cụ', fmt(last.get('bot_req')), f'trên {fmt(last.get("req"))} request'))
    p.append('</div><div class="grid2" style="margin-top:12px">')
    p.append(bars([(d['day'], d['views']) for d in D], 'Lượt xem mỗi ngày'))
    p.append(bars([(d['day'], d['visitors']) for d in D], 'Khách mỗi ngày'))
    hrs = dict(q('SELECT hour, SUM(views) FROM hourly WHERE day>=? GROUP BY hour'))
    p.append(bars([(f'{h}h', hrs.get(h, 0)) for h in range(24)], f'Lượt xem theo giờ trong ngày (giờ VN, {len(D)} ngày)'))
    prog = q('SELECT bucket, SUM(visitors) FROM progress WHERE day>=? GROUP BY bucket ORDER BY bucket')
    p.append(bars([(f'ch.{b}–{b + 99}', n) for b, n in prog], 'Tiến độ "đã đọc đến" (khách, nhóm 100 chương)'))
    p.append('</div>')

    T = a.top
    p.append(f'<h2>Nội dung được xem nhiều ({len(D)} ngày)</h2><div class="grid3">')
    for route, title in (('/nhan-vat/{id}', 'Nhân vật'), ('/thuc-the/{id}', 'Thực thể'), ('/arc/{id}', 'Arc'),
                         ('/chuong/{id}', 'Chương')):
        rows = q("SELECT id, SUM(views) v, SUM(visitors) u FROM page WHERE day>=? AND route=? AND id!='' "
                 'GROUP BY id ORDER BY v DESC LIMIT ?', route, T)
        p.append(table(title, ['', 'Lượt xem', 'Khách·ngày'], [(nm(i), v, u) for i, v, u in rows]))
    rows = q("SELECT route, SUM(views) v, SUM(visitors) u FROM page WHERE day>=? AND id='' GROUP BY route "
             'ORDER BY v DESC LIMIT ?', T)
    p.append(table('Theo loại trang', ['Trang', 'Lượt xem', 'Khách·ngày'], rows))
    rows = q('SELECT q, SUM(n) v, SUM(visitors) u FROM search WHERE day>=? GROUP BY q ORDER BY v DESC LIMIT ?', T)
    p.append(table('Từ khoá tìm kiếm (≥ 2 khách/ngày)', ['Từ khoá', 'Lượt', 'Khách·ngày'], rows))
    rows = q('SELECT a, b, SUM(n) v, SUM(visitors) u FROM pair WHERE day>=? GROUP BY a, b ORDER BY v DESC LIMIT ?', T)
    p.append(table('Cặp quan hệ được bấm', ['Cặp', 'Lượt', 'Khách·ngày'],
                   [(f'{nm(x)} — {nm(y)}', v, u) for x, y, v, u in rows]))
    rows = q('SELECT host, SUM(views) v, SUM(visitors) u FROM referrer WHERE day>=? GROUP BY host ORDER BY v DESC LIMIT ?', T)
    p.append(table('Nguồn truy cập (trang ngoài dẫn tới)', ['Trang', 'Lượt xem', 'Khách·ngày'], rows))
    rows = q('SELECT ua, SUM(req) v FROM agent WHERE day>=? GROUP BY ua ORDER BY v DESC LIMIT ?', T)
    p.append(table('Trình duyệt / công cụ (mọi request)', ['UA', 'Request'], rows))
    p.append('</div>')

    p.append('<h2>Bảng số liệu theo ngày</h2>')
    p.append(table('', ['Ngày', 'Request', 'Lượt xem', 'Khách', 'Khách mới', 'Bot', 'Bị chặn', '304', '429', '5xx',
                        'p50 ms', 'p95 ms', 'MB'],
                   [(d['day'], d['req'], d['views'], d['visitors'], d['visitors_new'], d['bot_req'], d['blocked'],
                     d['s304'], d['s429'], d['s5xx'], d['p50'], d['p95'], d['mb']) for d in D[::-1]]))
    p.append('<h2>Cảnh báo gần nhất</h2><section class="tbl"><div class="alerts">'
             + (E('\n'.join(alerts)) if alerts else 'Không có cảnh báo.') + '</div></section>')

    doc = ('<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" '
           'content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">'
           f'<title>PNTTWIKI — giám sát</title><style>{CSS}</style></head><body><main>{"".join(p)}</main></body></html>')
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(doc)
    print(out)


if __name__ == '__main__':
    main()
