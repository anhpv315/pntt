"""Với các món muc = SL của một lô, dò toàn truyện chỗ có từ màu đứng gần tên món. Chỉ đọc. Chạy: python3 hang-e/tra_mau.py NN"""
import csv, pathlib, re, sys, unicodedata
D = pathlib.Path(__file__).parent; G = D.parents[2]; N = lambda s: unicodedata.normalize('NFC', s)
ten = {r['id']: N(r['ten']) for r in csv.DictReader(open(D.parent / 'phan-loai.tsv', encoding='utf-8'), delimiter='\t')}
rows = [l.rstrip('\n').split('\t') for l in open(D / 'khai' / f'{sys.argv[1]}.tsv', encoding='utf-8') if l.strip()]
M = re.compile(r'màu\s+\w+|\w+\s+sắc\b|trắng|đen|đỏ|xanh|vàng|tím|bạc|hồng quang|kim quang|ngân quang|thanh quang|hắc quang|bạch quang|lục quang|lam quang|trong suốt|óng ánh', re.I)
can = {}
for r in rows:
    if r[7] != 'SL': continue
    t = re.sub(r'\s*\(.*?\)', '', ten[r[0]]).split(' / ')[0].strip()
    if len(t.split()) >= 2: can.setdefault(t.lower(), []).append(r)
rx = re.compile(r'(?<!\w)(' + '|'.join(re.escape(t) for t in sorted(can, key=len, reverse=True)) + r')(?!\w)', re.I); ra = {}
for p in sorted((G / 'data/chapters').glob('*.txt')):
    s = re.sub(r'\s+', ' ', N(p.read_text(encoding='utf-8', errors='replace')))
    for m in rx.finditer(s):
        w = s[max(0, m.start() - 60):m.end() + 90]; ngoai = s[max(0, m.start() - 60):m.start()] + ' ' + s[m.end():m.end() + 90]
        if M.search(ngoai): ra.setdefault(m[1].lower(), []).append((len(M.findall(ngoai)), p.stem, w))
for t, x in ra.items():
    x.sort(key=lambda v: -v[0])
    for r in can[t]:
        print(f'## {r[0]} {ten[r[0]]} | {r[1]} than {r[2]} | {r[8]}'); [print(f'  ch.{int(c)}: …{w}…') for _, c, w in x[:3]]
print(len(ra), 'tên có từ màu ở gần /', len(can), 'tên SL')
