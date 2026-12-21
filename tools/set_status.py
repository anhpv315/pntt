"""Cập nhật khối STATUS trong agent-logs/current-state.md mà không cần mở cả file.

  python tools/set_status.py key=value [key=value ...] [--item "✅|🚧 tiêu đề" "dòng 1" "dòng 2" ...]

- key thuộc: task state stopped_at next blocker changelog branch (updated tự đặt = hôm nay).
- state chỉ nhận DONE | IN_PROGRESS | BLOCKED | PAUSED; mỗi giá trị 1 dòng ≤ 200 ký tự (rule 14).
- --item: chèn mục chi tiết mới ngay dưới khối STATUS: "### <icon> YYYY-MM-DD — <tiêu đề>" + các dòng "- ...".
"""
import datetime
import re
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')
PATH = 'agent-logs/current-state.md'
KEYS = ['project', 'updated', 'branch', 'task', 'state', 'stopped_at', 'next', 'blocker', 'changelog']
STATES = {'DONE', 'IN_PROGRESS', 'BLOCKED', 'PAUSED'}


def die(msg):
    print('LỖI:', msg)
    sys.exit(1)


args = sys.argv[1:]
item = None
if '--item' in args:
    i = args.index('--item')
    item, args = args[i + 1:], args[:i]

txt = open(PATH, encoding='utf-8').read()
m = re.search(r'<!-- STATUS:BEGIN -->\n(.*?)\n<!-- STATUS:END -->', txt, re.S)
kv = dict(l.split(': ', 1) for l in m.group(1).splitlines())
today = datetime.date.today().isoformat()
for a in args:
    k, v = a.split('=', 1)
    if k not in KEYS or k == 'updated':
        die(f'key không hợp lệ: {k}')
    v = ' '.join(v.split())
    if len(v) > 200:
        die(f'{k} dài {len(v)} > 200 ký tự')
    if k == 'state' and v not in STATES:
        die(f'state phải thuộc {sorted(STATES)}')
    kv[k] = v
kv['updated'] = today
kv.setdefault('branch', subprocess.run(['git', 'branch', '--show-current'], capture_output=True, text=True).stdout.strip())
block = '<!-- STATUS:BEGIN -->\n' + '\n'.join(f'{k}: {kv.get(k, "-")}' for k in KEYS) + '\n<!-- STATUS:END -->'
txt = txt[:m.start()] + block + txt[m.end():]
if item:
    head, *lines = item
    icon, title = head.split(' ', 1)
    sec = f'\n\n### {icon} {today} — {title}\n' + '\n'.join(f'- {l}' for l in lines)
    pos = txt.index('<!-- STATUS:END -->') + len('<!-- STATUS:END -->')
    txt = txt[:pos] + sec + txt[pos:]
open(PATH, 'w', encoding='utf-8', newline='\n').write(txt)
print(block)
