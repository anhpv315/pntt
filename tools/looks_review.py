#!/usr/bin/env python3
"""G-118: rà toàn bộ mệnh đề ngoại hình bằng worker (AI đọc đoạn nguồn), máy chỉ định vị.

  python tools/looks_review.py pack [--per 75]    co.json -> data/audit/looks/tasks/tNNN.json (người đã vẽ trước)
  python tools/looks_review.py check [tNNN ...]   kiểm kq/tNNN.json: đủ mệnh đề, verdict hợp lệ, câu trích có thật
  python tools/looks_review.py status             số task đã xong / còn lại, thống kê verdict
  python tools/looks_review.py luot2              kiểm luot2.json (kết luận lượt hai, ghi đè kq của lượt một)
  python tools/looks_review.py nghi [tNNN ...]    in mọi mục xoa/chuyen/khong_ro/sua chưa có kết luận lượt hai
  python tools/looks_review.py fixes              gộp kq hợp lệ -> data/audit/looks/look_fixes.json (B12 đọc)

Gói việc KHÔNG chứa kết luận của máy (rà mù): chỉ tên, tên gọi khác, mệnh đề, đoạn nguồn quanh câu khớp nhất.
"""
import json, re, sqlite3, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / 'data' / 'pntt.db'
L = ROOT / 'data' / 'audit' / 'looks'
TASKS, KQ = L / 'tasks', L / 'kq'
VERDICTS = {'giu', 'sua', 'chuyen', 'xoa', 'khong_ro'}
BEFORE, AFTER = 1500, 700
# task giao sau khi siết prompt (2026-12-24): bắt buộc khai các chương đã đọc khi không giữ
DA_TRA = {'t040'} | {f't{i:03d}' for i in range(45, 77)}


def nfc(s):
    return unicodedata.normalize('NFC', s or '')


def squash(s):
    s = nfc(s).lower()
    s = re.sub(r'[“”"«»‘’\'`]', '', s)
    return re.sub(r'[\s\W_]+', ' ', s).strip()


def pack(per=75):
    co = json.load(open(L / 'co.json'))['items']
    drawn = json.load(open(L / 'da-ve-ids.json'))
    db = sqlite3.connect(DB)
    text = {}
    ro2seq = dict(db.execute('SELECT read_order, seq FROM chapters'))
    seq_of = lambda ro: ro2seq.get(ro)
    names = defaultdict(list)
    for cid, n in db.execute('SELECT char_id, name FROM character_names'):
        n = nfc(n).strip()
        if n and n not in names[cid] and (len(n.split()) > 1 or n[:1].isupper()):
            names[cid].append(n)
    by_char = defaultdict(list)
    for r in co:
        by_char[r['char']].append(r)
    order = sorted(by_char, key=lambda c: (c not in drawn, c))
    pieces = []                      # (cid, tập khoá mô tả | None = tất cả, số mệnh đề)
    for cid in order:
        rs = by_char[cid]
        if len(rs) <= per:
            pieces.append((cid, None, len(rs))); continue
        dk = defaultdict(int)
        for r in rs:
            dk[(r['ro'], r['src'])] += 1
        grp, m = set(), 0
        for k in sorted(dk):
            if grp and m + dk[k] > per * 0.8:
                pieces.append((cid, grp, m)); grp, m = set(), 0
            grp.add(k); m += dk[k]
        if grp:
            pieces.append((cid, grp, m))
    tasks, cur, n = [], [], 0
    for pc in pieces:
        if cur and n + pc[2] > per:
            tasks.append(cur); cur, n = [], 0
        cur.append(pc); n += pc[2]
    if cur:
        tasks.append(cur)
    TASKS.mkdir(parents=True, exist_ok=True)
    for f in TASKS.glob('t*.json'):
        f.unlink()

    def chap(ro):
        if ro not in text:
            text[ro] = nfc(db.execute('SELECT text FROM chapters WHERE read_order=?', (ro,)).fetchone()[0])
        return text[ro]

    for ti, cids in enumerate(tasks, 1):
        out = []
        for cid, keys, _ in cids:
            rs = by_char[cid]
            descs = defaultdict(list)
            for r in rs:
                if keys is None or (r['ro'], r['src']) in keys:
                    descs[(r['ro'], r['src'])].append(r)
            dl = []
            for (ro, src), cl in sorted(descs.items()):
                spans = defaultdict(list)
                for r in cl:
                    if r.get('off'):
                        spans[r['found_ro']].append((max(0, r['off'][0] - BEFORE), r['off'][1] + AFTER))
                snips = []
                for fro, sp in sorted(spans.items()):
                    sp.sort(); merged = []
                    for a, b in sp:
                        if merged and a <= merged[-1][1]:
                            merged[-1][1] = max(merged[-1][1], b)
                        else:
                            merged.append([a, b])
                    t = chap(fro)
                    for a, b in merged:
                        snips.append({'seq': seq_of(fro), 'text': t[a:b]})
                lo, hi = cl[0].get('ro_lo', ro - 3), cl[0].get('ro_hi', ro + 7)
                dl.append({'ro': ro, 'seq_db': seq_of(ro), 'tim_trong_seq': [seq_of(lo) or lo, seq_of(hi) or hi],
                           'mo_ta': src,
                           'menh_de': [{'ord': r['ord'], 'text': r['clause'], 'aspect': r['aspect'], 'kind': r['kind']}
                                       for r in sorted(cl, key=lambda x: x['ord'])],
                           'doan_nguon': snips})
            out.append({'char': cid, 'ten': rs[0]['name'], 'ten_khac': names[cid][:12], 'da_ve': cid in drawn,
                        'mo_ta': dl})
        json.dump(out, open(TASKS / f't{ti:03d}.json', 'w'), ensure_ascii=False, indent=1)
    nd = sum(1 for t in tasks if any(c[0] in drawn for c in t))
    print(f'{len(tasks)} task, {len(co)} mệnh đề, {len(by_char)} nhân vật; task có người đã vẽ: 1..{nd}')


def expected(tid):
    """{(char, ro, ord, n)}: n = lần lặp khi một nhân vật có 2 mô tả cùng ro (hồ sơ + appearances)."""
    t = json.load(open(TASKS / f'{tid}.json'))
    exp, seen = {}, Counter()
    for c in t:
        for d in c['mo_ta']:
            for m in d['menh_de']:
                k = (c['char'], d['ro'], m['ord'])
                exp[k + (seen[k],)] = (c, d, m); seen[k] += 1
    return exp


def keyed(kq):
    """Gắn n theo thứ tự xuất hiện trong kết quả worker."""
    seen, out = Counter(), []
    for r in kq:
        k = (r.get('char'), r.get('ro'), r.get('ord'))
        out.append((k + (seen[k],), r)); seen[k] += 1
    return out


_chap_cache = {}


def chap_seq(db, seq):
    if seq not in _chap_cache:
        r = db.execute('SELECT text FROM chapters WHERE seq=?', (seq,)).fetchone()
        _chap_cache[seq] = squash(r[0]) if r else ''
    return _chap_cache[seq]


def quote_ok(db, seq, q):
    q = squash(q)
    if len(q) < 6:
        return None
    for s in (seq, seq - 1, seq + 1):
        if s and q in chap_seq(db, s):
            return s
    # trích có dấu "..." nối nhiều đoạn: mọi mảnh >= 12 ký tự phải có
    parts = [p for p in re.split(r'\.\.\.|…', q) if len(p.strip()) >= 12]
    if len(parts) >= 2 and all(squash(p) in chap_seq(db, seq) for p in parts):
        return seq
    return None


def check(tids=None):
    db = sqlite3.connect(DB)
    tids = tids or sorted(p.stem for p in KQ.glob('t*.json'))
    allbad = 0
    for tid in tids:
        f = KQ / f'{tid}.json'
        if not f.exists():
            print(f'{tid}: CHƯA CÓ kq'); allbad += 1; continue
        try:
            kq = json.load(open(f))
        except Exception as e:
            print(f'{tid}: JSON lỗi {e}'); allbad += 1; continue
        exp = expected(tid)
        got, bad = {}, []
        for k, r in keyed(kq):
            if k not in exp:
                bad.append(f'khoá lạ {k}'); continue
            v = r.get('verdict')
            if v not in VERDICTS:
                bad.append(f'{k} verdict {v}'); continue
            if v in ('giu', 'sua', 'chuyen'):
                s = quote_ok(db, r.get('seq') or 0, r.get('quote', ''))
                if s is None:
                    bad.append(f'{k} {v}: trích không thấy ở seq {r.get("seq")}: {r.get("quote", "")[:70]}')
                    continue
                r['seq'] = s
            if tid in DA_TRA and v in ('xoa', 'chuyen', 'khong_ro') and (
                    not isinstance(r.get('da_tra'), list) or len(r['da_tra']) < 3 or not (r.get('note') or '').strip()):
                bad.append(f'{k} {v}: thiếu note hoặc da_tra (>= 3 chương đã đọc)'); continue
            if v == 'sua' and not (r.get('new_text') or '').strip():
                bad.append(f'{k} sua thiếu new_text'); continue
            if v == 'chuyen' and not (r.get('target') or '').strip():
                bad.append(f'{k} chuyen thiếu target'); continue
            got[k] = r
        miss = [k for k in exp if k not in got]
        ok = not bad and not miss
        allbad += not ok
        c = Counter(r['verdict'] for r in got.values())
        print(f'{tid}: {"OK " if ok else "LỖI"} {len(got)}/{len(exp)} {dict(c)}'
              + (f' thiếu {len(miss)}' if miss else '') + (f' lỗi {len(bad)}' if bad else ''))
        for b in bad[:8]:
            print('   ', b)
        if ok:
            json.dump([got[k] for k in exp], open(f, 'w'), ensure_ascii=False, indent=1)
    return allbad


def luot2():
    """{(char, ro, ord): r}: kết luận lượt hai của phiên chính, ghi đè kết quả worker."""
    f = L / 'luot2.json'
    return {(r['char'], r['ro'], r['ord']): r for r in json.load(open(f))} if f.exists() else {}


def check_luot2():
    db, bad = sqlite3.connect(DB), 0
    known = {k[:3] for f in TASKS.glob('t*.json') for k in expected(f.stem)}
    l2 = luot2()
    for k, r in l2.items():
        e = []
        if k not in known:
            e.append('khoá không có trong task')
        if r['verdict'] not in VERDICTS:
            e.append('verdict lạ')
        if r['verdict'] in ('giu', 'sua', 'chuyen') and quote_ok(db, r.get('seq') or 0, r.get('quote', '')) != r.get('seq'):
            e.append('trích không khớp')
        if r['verdict'] in ('xoa', 'khong_ro') and not r.get('note'):
            e.append('thiếu note')
        if e:
            bad += 1; print(k, e)
    print(f'luot2: {len(l2)} mục, lỗi {bad}')
    return bad


def nghi(tids=None):
    l2 = luot2()
    for tid in tids or sorted(p.stem for p in KQ.glob('t*.json')):
        exp = expected(tid)
        for k, r in keyed(json.load(open(KQ / f'{tid}.json'))):
            if r['verdict'] != 'giu' and k in exp and k[:3] not in l2:
                c, d, m = exp[k]
                print(f"{tid} {k[0]}|{k[1]}|{k[2]} {c['ten']} «{m['text']}» {r['verdict']} -> {r.get('target') or r.get('new_text') or ''}"
                      f" | s{r.get('seq')} {r.get('quote', '')[:160]} | {r.get('note', '')} | tra {r.get('da_tra')}")


def status():
    ts = sorted(p.stem for p in TASKS.glob('t*.json'))
    done = sorted(p.stem for p in KQ.glob('t*.json'))
    c = Counter()
    for t in done:
        try:
            c.update(r.get('verdict') for r in json.load(open(KQ / f'{t}.json')))
        except Exception:
            pass
    todo = [t for t in ts if t not in done]
    print(f'task {len(done)}/{len(ts)} có kq; còn {len(todo)}: {" ".join(todo[:12])}{" ..." if len(todo) > 12 else ""}')
    print('verdict:', dict(c))


def fixes():
    db = sqlite3.connect(DB)
    ro_of = dict(db.execute('SELECT seq, read_order FROM chapters'))
    name2id = defaultdict(set)
    for cid, n in db.execute('SELECT id, name FROM characters'):   # chỉ tên chính; alias dễ trùng -> chốt tay
        name2id[squash(n)].add(cid)
    out, cnt, unres = [], Counter(), []
    man = json.load(open(L / 'chuyen-chot.json')) if (L / 'chuyen-chot.json').exists() else {}
    # chuyen-chot.json: {"<char>|<ro>|<ord>": "<target_id hoặc null>"} phiên chính chốt tay
    manual_key = lambda r: ({r['char']: man[f"{r['char']}|{r['ro']}|{r['ord']}"]}
                            if f"{r['char']}|{r['ro']}|{r['ord']}" in man else {})
    l2 = luot2()
    for f in sorted(KQ.glob('t*.json')):
        exp = expected(f.stem)
        for k, r in keyed(json.load(open(f))):
            if k not in exp:
                continue
            r = l2.get(k[:3], r)
            c, d, m = exp[k]
            v = r['verdict']
            new_ro = ro_of.get(r.get('seq')) if r.get('seq') else None
            fx = {'char': r['char'], 'ro': r['ro'], 'src': d['mo_ta'], 'ord': r['ord'], 'clause': m['text'],
                  'action': v, 'quote': r.get('quote', ''), 'note': r.get('note', '')}
            if v == 'giu':
                if r.get('new_kind'):       # lượt hai: ngoại hình tạm thời (cải trang, che thân)
                    fx['new_kind'] = r['new_kind']
                if r.get('new_kind') or new_ro and new_ro != r['ro']:
                    fx['action'] = 'sua_ro'; fx['new_ro'] = new_ro or r['ro']
                else:
                    cnt['giu'] += 1; continue
            elif v == 'sua':
                fx['new_text'] = r['new_text'].strip()
                if new_ro and new_ro != r['ro']:
                    fx['new_ro'] = new_ro
            elif v == 'chuyen':
                if r.get('target_id') and str(r['target_id']).startswith('c'):
                    ids = {r['target_id']}
                else:
                    t = r['target']
                    ids = set(name2id.get(squash(t), set()))
                    if not ids:
                        ids = set(name2id.get(squash(re.sub(r'\(.*?\)', '', t)), set()))
                ids -= {r['char']}      # tên trùng alias của chính nhân vật = lỗi gộp tên, không chuyển về mình
                if r['char'] in manual_key(r):
                    ids = {manual_key(r)[r['char']]} if manual_key(r)[r['char']] else set()
                fx['target'] = r['target']
                fx['target_id'] = next(iter(ids)) if len(ids) == 1 else None
                if not fx['target_id']:
                    unres.append(fx)
                fx['new_ro'] = new_ro
            cnt[fx['action']] += 1
            out.append(fx)
    json.dump({'counts': cnt, 'fixes': out}, open(L / 'look_fixes.json', 'w'), ensure_ascii=False, indent=1)
    with open(L / 'chuyen-chua-ro.md', 'w') as fo:
        fo.write('# Mệnh đề chuyển sang người chưa có id (chốt trong chuyen-chot.json)\n\n')
        for x in unres:
            fo.write(f"- {x['char']}|{x['ro']}|{x['ord']} «{x['clause']}» -> {x['target']} | seq {x.get('new_ro')} | {x['quote'][:120]}\n")
    print('look_fixes:', dict(cnt), f'; chuyển chưa có id {len(unres)} (chuyen-chua-ro.md)', '->', L / 'look_fixes.json')


if __name__ == '__main__':
    a = sys.argv[1:]
    cmd = a[0] if a else ''
    if cmd == 'pack':
        pack(int(a[a.index('--per') + 1]) if '--per' in a else 75)
    elif cmd == 'check':
        sys.exit(1 if check(a[1:]) else 0)
    elif cmd == 'luot2':
        sys.exit(1 if check_luot2() else 0)
    elif cmd == 'nghi':
        nghi(a[1:])
    elif cmd == 'status':
        status()
    elif cmd == 'fixes':
        fixes()
    else:
        print(__doc__)
