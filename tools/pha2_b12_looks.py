"""Pha 2 - B12: tách và gắn nhãn mô tả ngoại hình để web ghép ngoại hình tổng hợp theo mốc đọc.

Nguồn: character_profiles.appearance (Pha 1, nhân vật) + appearances.text (B10, nhân vật lẫn thực thể).
Mỗi mô tả (khác nhau theo fold) được subagent tách thành các mệnh đề, mỗi mệnh đề có:
  a (khía cạnh): dang | mat | da | mat2 | toc | y | khi | than | khac
      dang = tuổi, giới, vóc dáng, chiều cao;  mat = gương mặt, tướng mạo, râu;  da = làn da;
      mat2 = đôi mắt, ánh mắt;  toc = tóc;  y = y phục, trang sức, đồ mang theo;  khi = khí chất, thần thái;
      than = hình dạng/thân thể/màu sắc/kích thước (thú, vật, dị tộc: sừng, cánh, vảy...);  khac = còn lại
  k (loại):  base   = đặc điểm thường thấy / dạng thật ở lúc đó
             change = biến đổi lâu dài (già đi, mất tay, tiến hoá, đoạt xá thân mới, hoá hình lâu dài)
             temp   = tạm thời (biến thân, hoá thân chốc lát, pháp tướng, cải trang, dịch dung, che mặt,
                      "khi thi triển...", "có thể biến...", đang bị thương)
  t: lời của mệnh đề (cắt từ câu gốc, không thêm thông tin)
Mệnh đề không phải ngoại hình thì bỏ.

Chạy:
  python tools/pha2_b12_looks.py tasks [số_lô]   -> data/audit/b12/task_NN.json (chỉ mô tả chưa có kết quả)
  python tools/pha2_b12_looks.py load            -> kiểm tra data/audit/b12/result_*.json, nạp bảng appearance_parts
Kết quả khoá theo fold(mô tả) nên chạy lại B3/B10 không mất nhãn.
"""
import glob
import json
import os
import sqlite3
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'data/pntt.db')
OUT = os.path.join(ROOT, 'data/audit/b12')
ASPECTS = ('dang', 'mat', 'da', 'mat2', 'toc', 'y', 'khi', 'than', 'khac')
KINDS = ('base', 'change', 'temp')


def fold(s):
    s = (s or '').replace('đ', 'd').replace('Đ', 'D')
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn')
    return ' '.join(unicodedata.normalize('NFC', s).lower().split()).strip(' .;,')


def sources(con):
    """[(ref_id, ro, text)] mọi mô tả ngoại hình."""
    rows = [tuple(r) for r in con.execute(
        "SELECT char_id, ro, appearance FROM character_profiles WHERE appearance<>''")]
    if con.execute("SELECT 1 FROM sqlite_master WHERE name='appearances'").fetchone():
        rows += [tuple(r) for r in con.execute("SELECT ref_id, ro, text FROM appearances WHERE text<>''")]
    return [(a, b, t.strip()) for a, b, t in rows if t and t.strip()]


def results():
    out = {}
    for p in sorted(glob.glob(os.path.join(OUT, 'result_*.json'))):
        with open(p, encoding='utf-8') as f:
            for r in json.load(f):
                out[r['key']] = r.get('parts') or []
    return out


def tasks(n_batches):
    con = sqlite3.connect(DB)
    names = {r[0]: (r[1], 'nhân vật') for r in con.execute("SELECT id, name FROM characters")}
    names.update({r[0]: (r[1], r[2]) for r in con.execute("SELECT id, name, etype FROM entities")})
    done = results()
    items = {}
    for ref, _ro, t in sources(con):
        k = fold(t)
        if k and k not in done and k not in items:
            nm, kind = names.get(ref, ('?', '?'))
            items[k] = {'key': k, 'who': f'{nm} ({kind})', 'text': t}
    items = list(items.values())
    os.makedirs(OUT, exist_ok=True)
    size = -(-len(items) // n_batches) if items else 0
    for i in range(n_batches):
        part = items[i * size:(i + 1) * size]
        if part:
            with open(os.path.join(OUT, f'task_{i + 1:02d}.json'), 'w', encoding='utf-8') as f:
                json.dump(part, f, ensure_ascii=False, indent=0)
    print(f'{len(items)} mô tả chưa làm -> {n_batches} lô ~{size}')


def load():
    con = sqlite3.connect(DB)
    res = results()
    bad, miss = [], 0
    for k, parts in res.items():
        for p in parts:
            if p.get('a') not in ASPECTS or p.get('k') not in KINDS or not (p.get('t') or '').strip():
                bad.append((k, p))
    con.executescript("""
    DROP TABLE IF EXISTS appearance_parts;
    CREATE TABLE appearance_parts(ref_id TEXT, ro INTEGER, src TEXT, ord INTEGER, text TEXT, aspect TEXT, kind TEXT);
    CREATE INDEX appearance_parts_ref ON appearance_parts(ref_id, ro);
    """)
    rows = []
    for ref, ro, t in sources(con):
        parts = res.get(fold(t))
        if parts is None:
            miss += 1
            continue
        for i, p in enumerate(parts):
            if p.get('a') in ASPECTS and p.get('k') in KINDS and (p.get('t') or '').strip():
                rows.append((ref, ro, t, i, p['t'].strip(), p['a'], p['k']))
    con.executemany("INSERT INTO appearance_parts VALUES(?,?,?,?,?,?,?)", rows)
    con.commit()
    from collections import Counter
    print(f'kết quả {len(res)} mô tả; mệnh đề nạp {len(rows)}; mô tả chưa có kết quả {miss}; mệnh đề lỗi {len(bad)}')
    print('khía cạnh:', Counter(r[5] for r in rows).most_common())
    print('loại:', Counter(r[6] for r in rows).most_common())
    for k, p in bad[:10]:
        print('  lỗi:', k[:60], p)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'tasks':
        tasks(int(sys.argv[2]) if len(sys.argv) > 2 else 6)
    elif cmd == 'load':
        load()
    else:
        print(__doc__)
