"""Tra chương: python3 -B tra.py <read_order|a-b> (cùng số ro trong phiếu, KHÔNG phải tên file) 'từ|khóa' [số lần] [trước] [sau]"""
import re, sys, pathlib, sqlite3
R = pathlib.Path(__file__).resolve().parents[2]
a, _, b = sys.argv[1].partition('-')
db = sqlite3.connect(f"file:{R / 'data/pntt.db'}?mode=ro", uri=True)
n, tr, sau = [int(x) for x in (sys.argv[3:] + ['2', '200', '300'][len(sys.argv[3:]):])]
for k in range(int(a), int(b or a) + 1):
    r = db.execute('select text from chapters where read_order=?', (k,)).fetchone(); t = r[0] if r else ''; c = 0; cuoi = -999
    for m in re.finditer(sys.argv[2], t, re.I):
        if m.start() < cuoi: continue
        print(f'[{k}]', t[max(0, m.start() - tr):m.end() + sau].replace('\n', ' '), '\n'); c += 1; cuoi = m.end() + sau
        if c >= n: break
