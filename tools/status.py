"""W1 — Tiến độ hiện tại, gọn (thay cho "tiến độ hiện tại", "còn bao nhiêu lô", "pha X còn gì").

  python tools/status.py        -> STATUS + git + Pha 1 + B14 theo nhóm + DB + lượt chạy nền gần nhất

Chỉ đọc, không sửa gì. Agent trả lời user dựa trên output này, không đọc lại log/suy luận lại.
"""
import glob
import json
import os
import re
import sqlite3
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, 'tools'))


def status_block():
    txt = open('agent-logs/current-state.md', encoding='utf-8').read()
    m = re.search(r'<!-- STATUS:BEGIN -->(.*?)<!-- STATUS:END -->', txt, re.S)
    kv = dict(l.split(':', 1) for l in m.group(1).strip().splitlines() if ':' in l) if m else {}
    return {k.strip(): v.strip() for k, v in kv.items()}


def git(*a):
    try:
        return subprocess.run(['git', *a], capture_output=True, text=True, encoding='utf-8').stdout.strip()
    except Exception:
        return '?'


s = status_block()
print(f"[{s.get('state', '?')}] {s.get('task', '-')}")
print(f"  dừng: {s.get('stopped_at', '-')}")
print(f"  tiếp: {s.get('next', '-')}" + (f" | chặn: {s['blocker']}" if s.get('blocker', '-') != '-' else ''))

dirty = [l for l in git('status', '--porcelain').splitlines() if l.strip()]
print(f"git: {git('branch', '--show-current')} | {len(dirty)} file chưa commit | {git('log', '-1', '--format=%h %s')[:70]}")

try:
    man = json.load(open('data/batches/manifest.json', encoding='utf-8'))
    done = sum(os.path.exists(f"data/extract/{b['name']}.json") for b in man)
    print(f"Pha 1 trích xuất: {done}/{len(man)} lô" + (' ✅' if done == len(man) else ''))
except FileNotFoundError:
    pass

# B14 dòng đời theo nhóm
try:
    import pha2_b14_life as b14
    parts = []
    for t in ('D1', 'D2', 'D3', 'D4'):
        res = len(glob.glob(f'data/audit/b14/result_{t}_*.json'))
        left = len(b14.tier_entries(t))
        parts.append(f"{t} {res}/{res + left}" + ('✅' if left == 0 else f" (còn {left})"))
    print('B14 dòng đời: ' + ' | '.join(parts))
except Exception as e:
    print(f'B14: không đọc được ({e})')

try:
    con = sqlite3.connect('data/pntt.db')
    n_ev = con.execute('SELECT count(*) FROM life_events').fetchone()[0]
    n_subj = con.execute('SELECT count(DISTINCT subj_id) FROM life_events').fetchone()[0]
    print(f'DB local: {n_ev} mốc dòng đời / {n_subj} đối tượng')
except Exception as e:
    print(f'DB: không đọc được ({e})')

runs = sorted(glob.glob('data/runs/*/report.md'))
if runs:
    head = open(runs[-1], encoding='utf-8').readline().strip()
    print(f"Lượt chạy nền gần nhất ({os.path.basename(os.path.dirname(runs[-1]))}): {head}")
