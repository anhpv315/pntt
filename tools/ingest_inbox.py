"""W3 — Nạp văn bản chương user lưu vào data/inbox/ (thay cho dán nguyên văn vào chat).

  python tools/ingest_inbox.py            -> chỉ báo cáo: chương in N -> seq, độ dài cũ/mới, tiêu đề khớp?
  python tools/ingest_inbox.py --apply    -> ghi data/chapters/NNNN.txt khi map được đúng 1 seq và file cũ là stub
                                             (< --stub ký tự, mặc định 3000) hoặc có --force; bản cũ sao lưu vào
                                             data/chapters_stub_bak/; file inbox đã nạp chuyển vào data/inbox/done/

Định dạng inbox: file .txt/.md bất kỳ, mỗi chương bắt đầu bằng dòng "Chương <số in>: <tiêu đề>".
Dòng rác giao diện web (A-, 17px, A+, "2.546 chữ", "14 lượt đọc") tự bỏ.
Sau khi nạp: chạy lại trích xuất các lô chứa seq đó (agent quyết định) — script không tự gọi AI.
"""
import argparse
import glob
import json
import os
import re
import shutil
import unicodedata
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
HEAD = re.compile(r'^\s*Chương\s+(\d+)\s*[:.\-–]\s*(.*?)\s*$', re.I)
JUNK = re.compile(r'^\s*(A[-+]|\d+px|[\d.,]+\s*chữ|\d+\s*lượt đọc)\s*$', re.I)


def norm(s):
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFC', s).lower())


ap = argparse.ArgumentParser()
ap.add_argument('--apply', action='store_true')
ap.add_argument('--force', action='store_true')
ap.add_argument('--stub', type=int, default=3000)
a = ap.parse_args()

index = json.load(open('data/index.json', encoding='utf-8'))
by_label = {}
for e in index:
    by_label.setdefault(e['label_num'], []).append(e)

files = [f for f in sorted(glob.glob('data/inbox/*')) if f.lower().endswith(('.txt', '.md'))]
if not files:
    print('inbox trống (data/inbox/*.txt|.md)')
    sys.exit()

wrote = skipped = 0
for f in files:
    chaps, cur = [], None
    for line in open(f, encoding='utf-8-sig').read().splitlines():
        m = HEAD.match(line)
        if m:
            cur = {'num': int(m.group(1)), 'title': m.group(2), 'lines': [line.strip()]}
            chaps.append(cur)
        elif cur is not None and not JUNK.match(line):
            cur['lines'].append(line.rstrip())
    ok_all = True
    for c in chaps:
        body = '\n'.join(c['lines']).strip() + '\n'
        cands = by_label.get(c['num'], [])
        if len(cands) == 1:
            e = cands[0]
            path = f"data/chapters/{e['seq']:04d}.txt"
            old = len(open(path, encoding='utf-8').read()) if os.path.exists(path) else 0
            tmatch = norm(e['title']) == norm(c['title'])
            can = old < a.stub or a.force
            act = 'GHI' if a.apply and can else ('sẽ ghi' if can else f'bỏ qua (file cũ {old} ký tự ≥ stub, dùng --force)')
            print(f"Ch.{c['num']} → seq {e['seq']} | cũ {old} → mới {len(body)} ký tự | tiêu đề "
                  f"{'khớp' if tmatch else 'KHÁC: ' + e['title']} | {act}")
            if a.apply and can:
                if old:
                    os.makedirs('data/chapters_stub_bak', exist_ok=True)
                    shutil.copy(path, f"data/chapters_stub_bak/{e['seq']:04d}.txt")
                open(path, 'w', encoding='utf-8', newline='\n').write(body)
                wrote += 1
            elif not can:
                ok_all = False
                skipped += 1
        else:
            ok_all = False
            skipped += 1
            seqs = [x['seq'] for x in cands]
            print(f"Ch.{c['num']} '{c['title']}' → {'không có trong index' if not seqs else f'nhiều seq {seqs}'}: "
                  f"cần agent/user chọn seq")
    if not chaps:
        print(f'{f}: không thấy dòng "Chương N: ..."')
    elif a.apply and ok_all:
        os.makedirs('data/inbox/done', exist_ok=True)
        shutil.move(f, os.path.join('data/inbox/done', os.path.basename(f)))

print(f"{'Đã ghi' if a.apply else 'Dự kiến'}: {wrote if a.apply else '-'} | cần xử lý tay: {skipped} | file: {len(files)}")
