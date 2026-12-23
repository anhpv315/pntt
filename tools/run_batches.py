"""W2 — Runner nền: chạy hàng loạt worker `claude -p` ngoài hội thoại, checkpoint theo file kết quả, 1 báo cáo cuối.

  python tools/run_batches.py b14 <D1|D2|D3|D4> [opts]   dòng đời B14 (task_<T>_<id>.json -> result_<T>_<id>.json)
  python tools/run_batches.py extract [opts]              trích xuất pha 1 (data/extract/<lô>.json)

opts: --limit N (số đơn vị tối đa, mặc định hết) --per K (đơn vị/worker, b14 mặc định 2, extract 1)
      --workers W (song song, mặc định 8) --model M (mặc định sonnet) --timeout PHÚT (mặc định 45)
      --no-load (b14: không nạp DB sau khi kiểm) --dry (chỉ in kế hoạch + prompt mẫu, sinh task nếu thiếu)
      --post (chỉ kiểm + nạp + tóm tắt; dùng sau mỗi lượt subagent trong phiên)

Chế độ mặc định của dự án = TRONG PHIÊN (CLAUDE.md): agent `--dry --limit N` -> giao subagent nền theo nhóm + prompt
mẫu -> `--post` -> `/wrap` checkpoint. Chạy runner đầy đủ (gọi `claude -p`) chỉ khi user tự mở terminal ngoài.

- Checkpoint: đơn vị đã có file kết quả bị bỏ qua -> bị ngắt ở đâu thì chạy lại đúng lệnh là tiếp tục.
- Hết hạn mức (rate/usage limit): không mở worker mới, các worker đang chạy được để xong, báo LIMIT.
- Log từng worker + report.md ở data/runs/<thời điểm>-<job>/ (không commit). Dòng 1 report = tóm tắt cho status.py.
- CHẠY TỪ TERMINAL NGOÀI Claude Code (Claude Code chặn `claude -p` lồng trong phiên). Agent chỉ đưa lệnh + đọc report.md.
"""
import argparse
import concurrent.futures as cf
import datetime
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ENV = {**os.environ, 'PYTHONUTF8': '1', 'PYTHONIOENCODING': 'utf-8'}
PY = 'python' if shutil.which('python') else 'python3'  # tên lệnh in trong prompt (máy Linux chỉ có python3)
LIMIT_RE = re.compile(r'usage limit|hit your limit|rate.?limit|limit reached|limit.*resets|overloaded', re.I)

WORKER_SYS = (
    'Bạn là worker headless do tools/run_batches.py gọi. BỎ QUA Session Bootstrap (không đọc agent-logs/), '
    'không gọi subagent, không commit, chỉ sửa đúng các file output được giao. Thư mục hiện tại đã là gốc repo '
    'và biến môi trường UTF-8 đã đặt: chạy `python ...` trực tiếp (không `cd`, không tiền tố biến môi trường). '
    'Máy không có lệnh sqlite3: dùng `python -c "import sqlite3; ..."`.'
)
REPORT_FMT = (
    'Trả lời cuối ĐÚNG mẫu sau (gọn nhưng đủ, không thêm gì khác):\n'
    'STATUS: OK | PARTIAL | FAIL\nSCOPE: <đơn vị đã làm>\nCOUNTS: <số liệu chính>\n'
    'REASON: <lý do PARTIAL/FAIL hoặc quyết định không hiển nhiên, 1 dòng | ->\n'
    'ISSUES: <mã: 1 dòng>, tối đa 5 mục | -\nFILES: <đường dẫn output>'
)


# ---------- job: b14 ----------
def b14_units(a):
    gen = [sys.executable, 'tools/pha2_b14_life.py', 'tier', a.tier] + ([str(a.limit)] if a.limit else [])
    if True:  # sinh task (idempotent) cả khi --dry để chế độ trong phiên dùng được
        subprocess.run(gen, env=ENV, check=True, capture_output=True)
    out = []
    for p in sorted(glob.glob(f'data/audit/b14/task_{a.tier}_*.json')):
        sid = os.path.basename(p)[:-5].split('_')[-1]
        res = f'data/audit/b14/result_{a.tier}_{sid}.json'
        if not os.path.exists(res):
            out.append({'id': sid, 'task': p.replace('\\', '/'), 'out': res})
    return out


def b14_prompt(a, units):
    tasks = ', '.join(f"`{u['task']}`" for u in units)
    outs = ', '.join(f"`{u['out']}`" for u in units)
    ids = '|'.join(u['id'] for u in units)
    return (
        f"Đọc kỹ hướng dẫn `tools/b14_prompt.md` rồi làm theo, với {len(units)} task: {tasks}. Ghi kết quả tương ứng vào "
        f"{outs} (đúng schema trong hướng dẫn, `id` lấy từ task).\n\n"
        "Khác biệt môi trường so với hướng dẫn: thư mục gốc là thư mục hiện tại (không phải /Users/...). Dùng Grep/Read "
        "để đọc `data/chapters/NNNN.txt`. Mọi `quote` phải nguyên văn từ chương `reveal`.\n"
        f"Sau khi ghi xong, tự kiểm từng file: `{PY} tools/check_b14.py result_{a.tier}_<id>` và sửa đến khi bad=0.\n"
        "Không dùng script để tự sinh nội dung mốc.\n\n"
        f"{REPORT_FMT}\nCOUNTS ghi số mốc mỗi đối tượng; ISSUES ghi mốc conf low, đối tượng để rỗng (lý do), điểm không tìm được."
    ), ids


def b14_post(a, ran):
    msgs = []
    r = subprocess.run([sys.executable, 'tools/check_b14.py', f'result_{a.tier}_*'], env=ENV, capture_output=True,
                       text=True, encoding='utf-8')
    lines = r.stdout.strip().splitlines()
    msgs.append('check_b14: ' + (lines[-1] if lines else r.stderr[-300:]))
    msgs += ['  ' + l for l in lines if not re.match(r'^\S+\.json \d+$', l) and not l.startswith('total')][:10]
    bad = re.search(r'bad (\d+)', lines[-1] if lines else '')
    if a.load and bad and bad.group(1) == '0' and ran:
        r = subprocess.run([sys.executable, 'tools/pha2_b14_life.py', 'load'], env=ENV, capture_output=True, text=True,
                           encoding='utf-8')
        keep = [l for l in (r.stdout + r.stderr).strip().splitlines()
                if re.search(r'^(mốc:|TỔNG)|lỗi|LỖI|KHÔNG|MỒ CÔI|Error', l)]
        out = re.sub(r"\{[^{}]*\}", "", ' | '.join(keep[-6:]))
        msgs.append('load: ' + re.sub(r'\s+', ' ', out)[:400])
    elif a.load and ran:
        msgs.append('load: BỎ QUA vì còn quote sai — sửa rồi chạy `python tools/pha2_b14_life.py load`')
    return msgs


# ---------- job: extract (pha 1) ----------
def extract_units(a):
    man = json.load(open('data/batches/manifest.json', encoding='utf-8'))
    return [{'id': b['name'], 'first': b['first'], 'last': b['last'], 'out': f"data/extract/{b['name']}.json"}
            for b in man if not os.path.exists(f"data/extract/{b['name']}.json")]


def extract_prompt(a, units):
    u = units[0]
    return (
        f"Đọc kỹ hướng dẫn và schema trong tools/extract_prompt.md (v3). Lô được giao: TÊN_LÔ = {u['id']}, gồm các file "
        f"data/chapters/{u['first']}.txt đến {u['last']}.txt. Đọc đủ rồi ghi {u['out']} đúng schema. Tạo mục riêng cho "
        "MỌI nhân vật, vật phẩm, linh dược, tài liệu, công pháp, thần thông, cảnh giới, địa danh, thế lực được nêu tên, "
        "kể cả chỉ nhắc qua; ghi state_changes cho mọi lần lộ/đổi cảnh giới, đổi chủ vật phẩm; mục explicit phải có quote "
        "đúng chương. Không thêm khoá ngoài schema. Bỏ qua các chương trong `skip_seq` của data/audit/overrides.json "
        "(bản sao). Kiểm tra parse bằng Python.\n\n" + REPORT_FMT
    ), u['id']


def extract_post(a, ran):
    if not ran:
        return []
    r = subprocess.run([sys.executable, 'tools/check_extract.py', *ran], env=ENV, capture_output=True, text=True,
                       encoding='utf-8')
    return ['check_extract: ' + ' | '.join((r.stdout + r.stderr).strip().splitlines()[-6:])]


def remaining(a):
    if a.job == 'b14':
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        import pha2_b14_life
        return len(pha2_b14_life.tier_entries(a.tier))
    return len(extract_units(a))


JOBS = {'b14': (b14_units, b14_prompt, b14_post, 2), 'extract': (extract_units, extract_prompt, extract_post, 1)}


# ---------- runner ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('job', choices=JOBS)
    ap.add_argument('tier', nargs='?')
    ap.add_argument('--limit', type=int)
    ap.add_argument('--per', type=int)
    ap.add_argument('--workers', type=int, default=8)
    ap.add_argument('--model', default='sonnet')
    ap.add_argument('--timeout', type=int, default=45)
    ap.add_argument('--no-load', dest='load', action='store_false')
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--post', action='store_true')
    a = ap.parse_args()
    if a.job == 'b14' and a.tier not in ('D1', 'D2', 'D3', 'D4'):
        sys.exit('b14 cần tier D1|D2|D3|D4')
    units_fn, prompt_fn, post_fn, per_default = JOBS[a.job]
    if a.post:  # chế độ trong phiên: sau khi subagent xong -> kiểm + nạp + tóm tắt, không gọi claude
        a.dry = True
        print('\n'.join(post_fn(a, ['*'])) + f'\nCòn chưa làm: {remaining(a)}')
        return
    if os.environ.get('CLAUDECODE') and not a.dry:
        print('LỖI: runner phải chạy từ terminal ngoài Claude Code (Claude Code chặn phiên lồng nhau). '
              'Dán lệnh này vào terminal: python tools/run_batches.py ' + ' '.join(sys.argv[1:]))
        sys.exit(2)
    per = a.per or per_default
    units = units_fn(a)[:a.limit] if a.limit else units_fn(a)
    groups = [units[i:i + per] for i in range(0, len(units), per)]
    label = f"{a.job}{' ' + a.tier if a.tier else ''}"
    if not groups:
        print(f'✅ {label} — không còn đơn vị nào chưa làm')
        return
    if a.dry:
        print(f'{label}: {len(units)} đơn vị, {len(groups)} worker x{per}, song song {a.workers}, model {a.model}')
        print('Nhóm:', ' / '.join(' '.join(u['id'] for u in g) for g in groups))
        print('--- prompt mẫu ---\n' + prompt_fn(a, groups[0])[0])
        return

    claude = shutil.which('claude') or 'claude'
    run_dir = f"data/runs/{datetime.datetime.now():%Y%m%d-%H%M}-{label.replace(' ', '-')}"
    os.makedirs(run_dir, exist_ok=True)
    stop = threading.Event()
    t0 = time.time()

    def work(g):
        prompt, gid = prompt_fn(a, g)
        log = {'units': [u['id'] for u in g]}
        if stop.is_set():
            log['status'] = 'SKIPPED'
            return gid, log
        cmd = [claude, '-p', '--model', a.model, '--output-format', 'json', '--permission-mode', 'acceptEdits',
               '--allowedTools', 'Read,Grep,Glob,Write,Edit,Bash(python:*)',
               '--disallowedTools', 'Agent,WebFetch,WebSearch', '--append-system-prompt', WORKER_SYS]
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding='utf-8', env=ENV,
                               timeout=a.timeout * 60)
            try:
                j = json.loads(r.stdout)
            except Exception:
                j = {'is_error': True, 'result': (r.stdout + r.stderr)[-1500:]}
            log.update(result=j.get('result', ''), is_error=j.get('is_error'), turns=j.get('num_turns'),
                       cost=j.get('total_cost_usd'), usage=j.get('usage'), rc=r.returncode)
            if (j.get('is_error') or r.returncode) and LIMIT_RE.search(str(j.get('result', '')) + r.stderr):
                stop.set()
                log['status'] = 'LIMIT'
        except subprocess.TimeoutExpired:
            log['result'] = f'timeout {a.timeout} phút'
        if 'status' not in log:
            done = all(os.path.exists(u['out']) for u in g)
            m = re.search(r'STATUS:\s*(OK|PARTIAL|FAIL)', str(log.get('result', '')))
            log['status'] = (m.group(1) if m else 'OK') if done else 'FAIL'
        json.dump(log, open(f'{run_dir}/{gid.replace("|", "_")}.json', 'w', encoding='utf-8'), ensure_ascii=False,
                  indent=1)
        return gid, log

    results = []
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for fut in cf.as_completed([ex.submit(work, g) for g in groups]):
            results.append(fut.result())

    st = {}
    for _, lg in results:
        st[lg['status']] = st.get(lg['status'], 0) + 1
    ran = [u for _, lg in results if lg['status'] in ('OK', 'PARTIAL') for u in lg['units']]
    post = post_fn(a, ran)
    cost = sum(lg.get('cost') or 0 for _, lg in results)
    icon = '❌' if st.get('LIMIT') or st.get('FAIL') else ('⚠️' if st.get('PARTIAL') else '✅')
    reason = ('Hết hạn mức → dừng mở worker mới; chạy lại đúng lệnh để tiếp tục (checkpoint theo file).'
              if st.get('LIMIT') else
              'Có worker FAIL/PARTIAL — xem ISSUES bên dưới, chạy lại lệnh sẽ chỉ làm đơn vị chưa có kết quả.'
              if st.get('FAIL') or st.get('PARTIAL') else 'Mọi worker xong và có file kết quả.')
    rest = remaining(a)
    lines = [
        f"{icon} {label} — {len(ran)}/{len(units)} đơn vị xong, còn {rest} chưa làm "
        f"({', '.join(f'{k} {v}' for k, v in sorted(st.items()))}; {(time.time() - t0) / 60:.0f} phút, ~${cost:.2f})",
        f'Lý do: {reason}', 'Hiện trạng:', *['  ' + m for m in post], 'Vấn đề:']
    for gid, lg in sorted(results):
        res = str(lg.get('result', ''))
        iss = re.search(r'ISSUES:\s*(.+?)(?:\nFILES:|\Z)', res, re.S)
        iss = ' '.join(iss.group(1).split()) if iss else res[-200:].replace('\n', ' ')
        if lg['status'] != 'OK' or (iss and iss.strip() not in ('-', '')):
            lines.append(f"  [{lg['status']}] {gid}: {iss[:300]}")
    lines.append(f'Log: {run_dir}/')
    open(f'{run_dir}/report.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
