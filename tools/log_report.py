"""Báo cáo log truy cập PNTTWIKI (K3 đợt 2, mục 4): đọc log JSON do web/guard.py ghi ra stdout.

  ssh deploy@<host> docker logs pntt-wiki 2>&1 | python tools/log_report.py          # từ máy chủ
  python tools/log_report.py log.txt [--hours 24] [--top 15] [--out data/runs/log_report.md]

Dòng không phải JSON của guard (log uvicorn, traceback) bị bỏ qua, riêng traceback/ERROR được đếm.
IP đã băm theo ngày (`ip`), nên "khách" = số ip_hash khác nhau trong ngày; `v` = cookie vid ('-' = chưa có cookie).
"""
import argparse
import collections
import datetime
import json
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')


def pct(xs, p):
    if not xs:
        return 0
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(len(xs) * p))]


def kind(path):
    """Gom đường dẫn thành nhóm route: /nhan-vat/c00001 -> /nhan-vat/{id}."""
    for pre in ('/nhan-vat/', '/thuc-the/', '/arc/', '/chuong/', '/api/muc-luc/'):
        if path.startswith(pre) and len(path) > len(pre):
            return pre + '{id}'
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file', nargs='?', help='file log (mặc định: stdin)')
    ap.add_argument('--hours', type=float, default=0, help='chỉ xét N giờ gần nhất (theo dòng log mới nhất)')
    ap.add_argument('--top', type=int, default=15)
    ap.add_argument('--out', help='ghi báo cáo markdown ra file')
    a = ap.parse_args()

    src = open(a.file, encoding='utf-8', errors='replace') if a.file else sys.stdin
    recs, errors = [], 0
    for line in src:
        line = line.strip()
        i = line.find('{"t":')
        if i < 0:
            if re.search(r'Traceback|ERROR|Exception', line):
                errors += 1
            continue
        try:
            recs.append(json.loads(line[i:]))
        except ValueError:
            continue
    if not recs:
        print('Không có dòng log JSON nào.')
        return
    if a.hours:
        last = max(datetime.datetime.fromisoformat(r['t']) for r in recs)
        cut = (last - datetime.timedelta(hours=a.hours)).isoformat()
        recs = [r for r in recs if r['t'] >= cut]

    T = a.top
    n = len(recs)
    days = collections.defaultdict(set)
    vids = set()
    for r in recs:
        days[r['t'][:10]].add(r['ip'])
        if r.get('v', '-') != '-':
            vids.add(r['v'])
    st = collections.Counter(r['s'] for r in recs)
    blk = collections.Counter(r['blk'] for r in recs if r.get('blk'))
    c304 = sum(1 for r in recs if r.get('c') == '304')
    ok = [r for r in recs if r['s'] < 400]
    routes = collections.Counter(kind(r['p']) for r in ok)
    lat = collections.defaultdict(list)
    for r in ok:
        if r.get('c') != '304':
            lat[kind(r['p'])].append(r['ms'])
    pages = collections.Counter(r['p'] for r in ok if r['p'].startswith(('/nhan-vat/', '/thuc-the/')))
    searches = collections.Counter()
    for r in ok:
        if r['p'] == '/tim' and r.get('q'):
            m = re.search(r'(?:^|&)q=([^&]*)', r['q'])
            if m:
                from urllib.parse import unquote_plus
                q = unquote_plus(m.group(1)).strip().lower()
                if q:
                    searches[q] += 1
    refs = collections.Counter(r['ref'] for r in recs if r.get('ref'))
    uas = collections.Counter(r.get('ua', '-') for r in recs)
    mob = sum(1 for r in recs if r.get('mob'))
    per_ip = collections.Counter(r['ip'] for r in recs)
    ip_blk = collections.Counter(r['ip'] for r in recs if r.get('blk'))
    e5 = [r for r in recs if r['s'] >= 500]

    out = []
    w = out.append
    w(f"# Báo cáo log PNTTWIKI\n\n{recs[0]['t']} → {recs[-1]['t']} (giờ VN)\n")
    w('## Tổng quan')
    w(f'- Request (không tính file tĩnh): **{n}**; 304 (cache): {c304} ({c304 * 100 // n}%)')
    w('- Khách (ip_hash khác nhau) theo ngày: ' + ', '.join(f'{d}: {len(s)}' for d, s in sorted(days.items())))
    w(f'- Cookie vid khác nhau: {len(vids)}; di động: {mob * 100 // n}%')
    w('- Status: ' + ', '.join(f'{k}: {v}' for k, v in sorted(st.items())))
    w(f'- Bị chặn: {sum(blk.values())} — ' + (', '.join(f'{k}: {v}' for k, v in blk.most_common()) or '0')
      + '  (sec/min/day = hạn mức khách, ip = trần IP, ua = máy cào, moc = đổi mốc, busy = 503)')
    w(f'- Lỗi 5xx: {len(e5)}; dòng Traceback/ERROR trong log: {errors}')
    w('\n## Route (request thành công) — số lượt, p50/p95/max ms (không tính 304)')
    w('| Route | Lượt | p50 | p95 | max |\n|---|---:|---:|---:|---:|')
    for k, v in routes.most_common(T):
        xs = lat.get(k, [])
        w(f'| `{k}` | {v} | {pct(xs, .5)} | {pct(xs, .95)} | {max(xs) if xs else 0} |')
    w('\n## Trang nhân vật / thực thể xem nhiều')
    w('\n'.join(f'- `{k}` {v}' for k, v in pages.most_common(T)) or '- (không có)')
    w('\n## Từ khoá tìm kiếm')
    w('\n'.join(f'- {k} ({v})' for k, v in searches.most_common(T)) or '- (không có)')
    w('\n## Nguồn dẫn tới (trang ngoài)')
    w('\n'.join(f'- {k} ({v})' for k, v in refs.most_common(T)) or '- (không có)')
    w('\n## Trình duyệt / bot')
    w(', '.join(f'{k}: {v}' for k, v in uas.most_common(T)))
    w('\n## ip_hash nhiều request nhất (nghi bot)')
    w('| ip_hash | Request | Bị chặn |\n|---|---:|---:|')
    for k, v in per_ip.most_common(min(T, 10)):
        w(f'| `{k}` | {v} | {ip_blk.get(k, 0)} |')
    if e5:
        w('\n## 5xx gần nhất')
        for r in e5[-10:]:
            w(f"- {r['t']} {r['s']} `{r['p']}` {r['ms']} ms")
    txt = '\n'.join(out) + '\n'
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as f:
            f.write(txt)
        print(f'Đã ghi {a.out}')
    print(txt)


if __name__ == '__main__':
    main()
