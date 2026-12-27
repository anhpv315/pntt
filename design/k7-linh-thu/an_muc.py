"""Ẩn mục linh thú đợt 4 (trùng hình, tên chung): ghi sua-tay.json, curate.json hidden, bỏ khỏi dot4.json, gạch trong ke-hoach-dot4.md. DB: chạy tools/pha2_b16_curate.py hidden --write.
  python3 -B an_muc.py x00473:TRUNG:"lý do" [...]"""
import json
import pathlib
import re
import sys

D = pathlib.Path(__file__).parent
R = D.parents[1]
doc = lambda f: json.loads(f.read_text(encoding='utf8'))
ghi = lambda f, x: f.write_text(json.dumps(x, ensure_ascii=False, indent=1) + ('\n' if f.read_text(encoding='utf8').endswith('\n') else ''), encoding='utf8')
f1, f2, f3, f4 = D / 'loc4/sua-tay.json', R / 'data/audit/curate.json', D / 'dot4.json', D / 'ke-hoach-dot4.md'
st, cu, ds, kh = doc(f1), doc(f2), doc(f3), f4.read_text(encoding='utf8')
for a in sys.argv[1:]:
    i, loai, ly = a.split(':', 2)
    st[i] = [loai, ly]
    if i not in cu['hidden']:
        cu['hidden'].append(i)
    for lo in ds:
        n = len(lo['con'])
        lo['con'] = [c for c in lo['con'] if c['id'] != i]
        if len(lo['con']) < n:
            print(i, '- bỏ khỏi', lo['lo'], '| còn', len(lo['con']))
            kh = re.sub(rf'^(\| {lo["lo"]} \| [^|]* \| )[^|]*\|', rf'\g<1>{len(lo["con"])} |', kh, flags=re.M)
    kh = re.sub(rf'^- {i} (.*)$', lambda m: f'- ~~{i} {m[1]}~~ ẩn: {ly}', kh, flags=re.M)
ghi(f1, st), ghi(f2, cu), ghi(f3, ds)
f4.write_text(kh, encoding='utf8')
