#!/usr/bin/env python3
"""G-118: kiểm mệnh đề ngoại hình trong DB có tả đúng người, đúng chương không.

Mỗi mệnh đề (appearance_parts, ref_id 'c...') được dò lại trong chương gốc:
  - so khớp theo tập từ đã quy về lớp nghĩa (bạch/bạc/trắng -> TRANG, phát/tóc -> TOC...),
    trọng số IDF, đơn vị là câu (ghép 2 câu liền nhau);
  - ở câu khớp nhất, xác định chủ thể: tên riêng trong câu, hoặc nếu câu dùng danh từ ẩn danh
    (lão giả, tráng hán...) thì dò tên gần nhất ngoài lời thoại (bỏ Hàn Lập: thường là người nhìn).

Trạng thái:
  OK           chủ thể là chính nhân vật, đúng chương ro
  LECH_CHUONG  đúng người nhưng câu nằm ở chương khác ro (found_ro)
  NGUOI_KHAC   chủ thể gần nhất là người khác
  AN_DANH      câu tả người ẩn danh, không dò được là ai (cần rà)
  KHONG_TEN    câu khớp nhưng chương không có tên nhân vật
  KHONG_THAY   không tìm được câu khớp (diễn đạt lại / bịa / đọc sai)
  QUA_NGAN     mệnh đề quá chung (vd "cao") để kiểm bằng máy — không đưa đi rà
Thêm cờ TRUNG: cùng một câu nguồn được gán cho >= 2 nhân vật.

Dùng:
  python tools/audit_looks.py --gold            # đo trên data/audit/looks/loi-chuan.json
  python tools/audit_looks.py --drawn           # chỉ 585 người đã vẽ
  python tools/audit_looks.py                   # cả bộ -> data/audit/looks/co.json
"""
import argparse, json, math, re, sqlite3, sys, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / 'data' / 'pntt.db'
OUT = ROOT / 'data' / 'audit' / 'looks'
HAN_LAP = 'c00001'

COLORS = {
    'trắng': 'TRANG', 'bạch': 'TRANG', 'bạc': 'TRANG', 'ngân': 'TRANG', 'tuyết': 'TRANG',
    'đen': 'DEN', 'hắc': 'DEN', 'mực': 'DEN', 'ô': 'DEN',
    'xanh': 'XANH', 'thanh': 'XANH', 'lục': 'XANH', 'bích': 'XANH', 'lam': 'XANH', 'biếc': 'XANH',
    'đỏ': 'DO', 'hồng': 'DO', 'xích': 'DO', 'thắm': 'DO', 'son': 'DO',
    'vàng': 'VANG', 'hoàng': 'VANG', 'kim': 'VANG',
    'tím': 'TIM', 'tử': 'TIM',
    'xám': 'XAM', 'tro': 'XAM', 'hôi': 'XAM',
}
WORDS = {
    'tóc': 'TOC', 'áo': 'AO', 'bào': 'AO', 'sam': 'AO', 'váy': 'AO', 'quần': 'AO', 'phục': 'AO',
    'mắt': 'MAT', 'mục': 'MAT', 'nhãn': 'MAT', 'đồng': None,
    'râu': 'RAU', 'già': 'GIA', 'mặt': 'MAT_', 'diện': 'MAT_', 'dung': 'MAT_',
    'da': 'DA', 'bì': 'DA', 'mày': 'MAY', 'mi': 'MAY',
    'gầy': 'GAY', 'ốm': 'GAY', 'béo': 'BEO', 'mập': 'BEO', 'phì': 'BEO',
    'lùn': 'LUN', 'nhỏ': 'NHO', 'tiểu': 'NHO', 'to': 'TO', 'lớn': 'TO', 'đại': 'TO',
    'đẹp': 'DEP', 'mỹ': 'DEP', 'tú': 'DEP', 'lệ': 'DEP', 'xinh': 'DEP',
    'xấu': 'XAU', 'trọc': 'TROC', 'sừng': 'SUNG', 'vảy': 'VAY', 'vẩy': 'VAY', 'lân': 'VAY',
    'cánh': 'CANH', 'sí': 'CANH', 'răng': 'RANG', 'nanh': 'RANG', 'nha': 'RANG',
}
# cặp chữ Hán-Việt: <màu> + phát/y -> TOC/AO + màu
PAIR_HEAD = {'phát': 'TOC', 'y': 'AO'}
STOP = set('''một có và là của rất như khi sau hơi với thì mà đã được các những trên dưới trong ngoài cái con gã
vẻ hai ba này đó kia nhưng lại cũng người hắn nàng lão y thành ra vào mang mặc đeo cả toàn thân bộ chiếc
khoảng chừng tuổi trông nhìn thấy đang vô cùng hết sức đều nên còn nữa tựa giống cực kỳ phần nửa khá ở
khuôn dáng hình sắc màu'''.split())
ANON = ['lão giả', 'lão già', 'lão nhân', 'lão đầu', 'lão tăng', 'lão đạo', 'lão phụ', 'lão bà', 'lão ẩu',
        'nữ tử', 'thiếu nữ', 'thiếu phụ', 'mỹ phụ', 'phụ nhân', 'nữ tu', 'nam tử', 'thanh niên', 'thiếu niên',
        'trung niên', 'đại hán', 'tráng hán', 'hán tử', 'tu sĩ', 'đạo sĩ', 'đạo nhân', 'hòa thượng', 'tăng nhân',
        'đồng tử', 'tiểu đồng', 'nam nhân', 'nữ nhân', 'cô gái', 'đàn ông', 'đàn bà', 'bé gái', 'cô nương',
        'quái nhân', 'ma nhân', 'bào nhân', 'y nhân', 'tiểu ảnh', 'bóng người', 'thân ảnh', 'mỹ nữ', 'nữ tu sĩ',
        'người này', 'kẻ này', 'người kia']
ANON_RE = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, ANON), key=len, reverse=True)) + r')\b')
IDENT_RE = re.compile(r'(chính là|hóa ra là|hoá ra là|thì ra là|tức là)\s*$')
TOK_RE = re.compile(r'\w+')
SENT_RE = re.compile(r'[^.!?…\n“”"]+|[“”"]')


def nfc(s):
    return unicodedata.normalize('NFC', s or '')


def canon(tokens):
    """tokens: list[str] lower. Trả list lớp nghĩa/chữ, bỏ stopword."""
    out = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        nx = tokens[i + 1] if i + 1 < len(tokens) else None
        if t in COLORS and nx in PAIR_HEAD:
            out += [PAIR_HEAD[nx], COLORS[t]]; i += 2; continue
        if t in COLORS:
            out.append(COLORS[t])
        elif t in WORDS:
            if WORDS[t]:
                out.append(WORDS[t])
        elif t not in STOP and not t.isdigit():
            out.append(t)
        i += 1
    return out


class Chap:
    """Một chương đã tách câu + vị trí tên."""
    __slots__ = ('ro', 'seq', 'sents', 'quoted', 'names')

    def __init__(self, ro, seq, text, name_idx):
        self.ro, self.seq = ro, seq
        text = nfc(text)
        self.sents = []          # (start, end, raw, canon_set)
        self.quoted = []         # câu nằm trong lời thoại
        inq = False
        for m in SENT_RE.finditer(text):
            s = m.group(0)
            if s in '“”"':
                inq = (s == '“') or (s == '"' and not inq)
                if s == '”':
                    inq = False
                continue
            if not s.strip():
                continue
            toks = TOK_RE.findall(s.lower())
            self.sents.append((m.start(), m.end(), s.strip(), set(canon(toks))))
            self.quoted.append(inq)
        # tên: n-gram âm tiết 1..6 trong từng câu
        self.names = []          # per sentence: list[(tok_pos, name, frozenset(char_ids))]
        maxn = name_idx['maxn']
        for (_, _, raw, _) in self.sents:
            toks = TOK_RE.findall(raw.lower())
            found = []
            i = 0
            while i < len(toks):
                hit = None
                for n in range(min(maxn, len(toks) - i), 0, -1):
                    key = ' '.join(toks[i:i + n])
                    ids = name_idx['map'].get(key)
                    if ids:
                        hit = (i, key, ids, n); break
                if hit:
                    found.append(hit[:3]); i += hit[3]
                else:
                    i += 1
            self.names.append(found)


def load(db):
    chaps = {}
    for ro, seq in db.execute('SELECT read_order, seq FROM chapters'):
        chaps[ro] = seq
    seq2ro = {s: r for r, s in chaps.items()}
    # tên -> char_ids
    nm = defaultdict(set)
    for cid, name in db.execute('SELECT char_id, name FROM character_names'):
        key = ' '.join(TOK_RE.findall(nfc(name).lower()))
        if key:
            nm[key].add(cid)
    for cid, name in db.execute('SELECT id, name FROM characters'):
        key = ' '.join(TOK_RE.findall(nfc(name).lower()))
        if key:
            nm[key].add(cid)
    # bỏ tên quá chung: 1 âm tiết thường dùng, tên trùng >= 4 nhân vật, danh từ ẩn danh
    anon = set(ANON)
    generic = {k for k, v in nm.items() if len(v) >= 4 or k in anon or k in STOP
               or (len(k.split()) == 1 and len(k) <= 3)}
    for k in generic:
        nm.pop(k, None)
    idx = {'map': {k: frozenset(v) for k, v in nm.items()}, 'maxn': max(len(k.split()) for k in nm)}
    return chaps, seq2ro, idx


class Corpus:
    def __init__(self, db, chaps, idx):
        self.db, self.chaps, self.idx, self.cache = db, chaps, idx, {}
        self.own_names = defaultdict(set)
        for k, ids in idx['map'].items():
            for c in ids:
                self.own_names[c].add(k)

    def get(self, ro):
        if ro not in self.chaps:
            return None
        c = self.cache.get(ro)
        if c is None:
            text = self.db.execute('SELECT text FROM chapters WHERE read_order=?', (ro,)).fetchone()[0]
            c = self.cache[ro] = Chap(ro, self.chaps[ro], text, self.idx)
        return c


def build_idf(db):
    df = Counter(); n = 0
    for (text,) in db.execute('SELECT text FROM chapters'):
        for m in SENT_RE.finditer(nfc(text)):
            s = m.group(0)
            if len(s) < 3:
                continue
            n += 1
            df.update(set(canon(TOK_RE.findall(s.lower()))))
    return {k: math.log((n + 1) / (v + 1)) for k, v in df.items()}, math.log(n + 1)


def match(clause_set, chap, idf, maxidf):
    """Trả list (score, sent_index) các câu (ghép với câu sau) khớp."""
    tot = sum(idf.get(t, maxidf) for t in clause_set)
    res = []
    for i in range(len(chap.sents)):
        win = chap.sents[i][3] | (chap.sents[i + 1][3] if i + 1 < len(chap.sents) else set())
        hit = clause_set & win
        if not hit:
            continue
        sc = sum(idf.get(t, maxidf) for t in hit) / tot
        if sc >= 0.6:
            # câu đại diện: câu chứa nhiều từ khớp hơn
            j = i
            if i + 1 < len(chap.sents) and len(clause_set & chap.sents[i + 1][3]) > len(clause_set & chap.sents[i][3]):
                j = i + 1
            res.append((sc, j))
    return res


def subject(chap, si, cid, corpus):
    """Xác định chủ thể của câu si. Trả (status, note, names_near)."""
    own = lambda ids: cid in ids
    sent_names = [(p, k, ids) for (p, k, ids) in chap.names[si]]
    near = [k for (_, k, _) in sent_names]
    if any(own(ids) for (_, _, ids) in sent_names):
        return 'OK', 'tên trong câu', near
    raw = chap.sents[si][2].lower()
    anon = ANON_RE.search(raw)
    others = [(k, ids) for (_, k, ids) in sent_names if HAN_LAP not in ids or cid == HAN_LAP]
    if not anon:
        if others and not chap.quoted[si]:
            return 'NGUOI_KHAC', 'câu nêu ' + ', '.join(k for k, _ in others), near
        # câu không tên, không ẩn danh: chủ thể nối từ câu trước (hắn/nàng/lão...)
        for j in range(si - 1, max(-1, si - 4), -1):
            if chap.quoted[j]:
                continue
            ns = [(k, ids) for (_, k, ids) in chap.names[j] if HAN_LAP not in ids or cid == HAN_LAP]
            if ns:
                last = ns[-1]
                if own(last[1]) or any(own(ids) for _, ids in ns):
                    return 'OK', f'tên ở câu trước ({si - j})', [k for k, _ in ns]
                return 'NGUOI_KHAC', f'câu trước nêu {", ".join(k for k, _ in ns)}', [k for k, _ in ns]
        return 'AN_DANH', 'không có tên gần', near
    # câu tả người ẩn danh: dò "chính là X" và tên gần nhất ngoài lời thoại
    for j in range(si, min(len(chap.sents), si + 4)):
        s = chap.sents[j][2].lower()
        for (p, k, ids) in chap.names[j]:
            pre = ' '.join(TOK_RE.findall(s)[:p])
            if IDENT_RE.search(pre):
                if own(ids):
                    return 'OK', f'"chính là" ở câu +{j - si}', [k]
                return 'NGUOI_KHAC', f'"chính là {k}" ở câu +{j - si}', [k]
    cand = []
    for d in (0, -1, 1, -2, 2, 3, -3):
        j = si + d
        if j < 0 or j >= len(chap.sents) or (d != 0 and chap.quoted[j]):
            continue
        for (_, k, ids) in chap.names[j]:
            if HAN_LAP in ids and cid != HAN_LAP:
                continue
            cand.append((d, k, ids))
        if cand:
            break
    if not cand:
        return 'AN_DANH', f'tả "{anon.group(1)}", không có tên gần', near
    if any(own(ids) for (_, _, ids) in cand):
        return 'OK', f'tả "{anon.group(1)}", tên gần ở câu {cand[0][0]:+d}', [k for _, k, _ in cand]
    return 'NGUOI_KHAC', f'tả "{anon.group(1)}", tên gần là {", ".join(k for _, k, _ in cand)}', [k for _, k, _ in cand]


def audit_one(item, corpus, idf, maxidf, seq2ro):
    cid, ro, clause = item['char'], item['ro'], item['clause']
    toks = canon(TOK_RE.findall(nfc(clause).lower()))
    cset = set(toks)
    weight = sum(idf.get(t, maxidf) for t in cset)
    base = dict(item, found_ro=None, found_seq=None, quote='', note='', near=[])
    if not cset or weight < 4.0:
        return dict(base, status='QUA_NGAN', note=f'trọng số {weight:.1f}')
    lo, hi = item.get('ro_lo', ro - 3), item.get('ro_hi', ro + 7)
    rngs = [range(lo - 1, hi + 2), range(ro - 7, ro + 8)]
    best = None
    seen = set()
    for rg in rngs:
        for r in rg:
            if r in seen:
                continue
            seen.add(r)
            ch = corpus.get(r)
            if not ch:
                continue
            for sc, si in match(cset, ch, idf, maxidf):
                st, note, near = subject(ch, si, cid, corpus)
                ok = st == 'OK'
                key = (round(sc, 1), ok, -abs(r - ro))
                if best is None or key > best[0]:
                    best = (key, r, si, st, note, near, sc)
        if best and best[3] == 'OK':
            break
    if not best:
        own_in = None
        return dict(base, status='KHONG_THAY', note='không câu nào khớp ≥ 0,6')
    _, r, si, st, note, near, sc = best
    ch = corpus.get(r)
    res = dict(base, found_ro=r, found_seq=ch.seq, quote=ch.sents[si][2][:240], near=near,
               note=f'{note}; khớp {sc:.2f}', sent=si, off=[ch.sents[si][0], ch.sents[si][1]])
    if st == 'OK':
        res['status'] = 'OK' if r == ro else 'LECH_CHUONG'
    elif st == 'AN_DANH':
        # tên nhân vật có xuất hiện trong chương khớp không?
        names = corpus.own_names.get(cid, set())
        has = any(cid in ids for lst in ch.names for (_, _, ids) in lst)
        res['status'] = 'AN_DANH' if has else 'KHONG_TEN'
    else:
        res['status'] = st
    return res


def load_items(db, seq2ro, only=None):
    prof = {}
    for cid, ro, batch, app in db.execute(
            "SELECT char_id, ro, batch, appearance FROM character_profiles WHERE appearance<>''"):
        a, b = (int(x) for x in batch.split('-'))
        ra = seq2ro.get(a) or min((seq2ro[s] for s in range(a, b + 1) if s in seq2ro), default=ro)
        rb = seq2ro.get(b) or max((seq2ro[s] for s in range(a, b + 1) if s in seq2ro), default=ro)
        prof[(cid, ro, nfc(app))] = (ra, rb)
    items = []
    q = ("SELECT p.ref_id, p.ro, p.src, p.ord, p.text, p.aspect, p.kind, c.name FROM appearance_parts p "
         "JOIN characters c ON c.id=p.ref_id WHERE p.ref_id LIKE 'c%' ORDER BY p.ref_id, p.ro, p.ord")
    for cid, ro, src, ordn, text, aspect, kind, name in db.execute(q):
        if only and cid not in only:
            continue
        it = dict(char=cid, name=name, ro=ro, ord=ordn, clause=nfc(text), src=nfc(src), aspect=aspect, kind=kind)
        rr = prof.get((cid, ro, nfc(src)))
        if rr:
            it['ro_lo'], it['ro_hi'] = rr
        items.append(it)
    return items


def drawn_ids(db):
    p = ROOT / 'design' / 'k6-nhan-vat' / 'hang-doi' / 'hang-doi.json'
    names = set()
    try:
        d = json.load(open(p))
        rows = d if isinstance(d, list) else d.get('items') or d.get('hang_doi') or list(d.values())
        for r in rows:
            if isinstance(r, dict):
                for k in ('id', 'char_id', 'cid'):
                    if isinstance(r.get(k), str) and r[k].startswith('c'):
                        names.add(r[k])
    except Exception as e:
        print('! không đọc được hang-doi.json:', e, file=sys.stderr)
    return names


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--gold', action='store_true')
    ap.add_argument('--drawn', action='store_true')
    ap.add_argument('--char', help='chỉ 1 nhân vật (id)')
    ap.add_argument('--out', default=str(OUT / 'co.json'))
    a = ap.parse_args()
    db = sqlite3.connect(DB)
    chaps, seq2ro, idx = load(db)
    idf, maxidf = build_idf(db)
    corpus = Corpus(db, chaps, idx)

    if a.gold:
        gold = json.load(open(OUT / 'loi-chuan.json'))['items']
        all_items = {(i['char'], i['ro'], i['clause']): i for i in load_items(db, seq2ro, {g['char'] for g in gold})}
        caught = tot = fa = 0
        for g in gold:
            src = next((v for (c, r, cl), v in all_items.items() if c == g['char'] and r == g['ro'] and
                        (cl == g['clause'] or g['clause'] in v['src'])), None)
            it = dict(char=g['char'], name=g['name'], ro=g['ro'], clause=g['clause'])
            if src:
                it.update({k: src[k] for k in ('ro_lo', 'ro_hi') if k in src})
            r = audit_one(it, corpus, idf, maxidf, seq2ro)
            e = g['expect']
            if e == 'OK' or g['id'].startswith('K'):
                good = r['status'] in ('OK', 'LECH_CHUONG') and (r['found_ro'] == g['true_ro'])
                fa += not good
                tag = 'đối chứng ' + ('ĐÚNG' if good else 'BÁO NHẦM')
            else:
                tot += 1
                if e == 'LECH_CHUONG':
                    good = r['found_ro'] == g['true_ro'] and r['status'] in ('LECH_CHUONG',)
                else:
                    good = r['status'] not in ('OK', 'LECH_CHUONG', 'QUA_NGAN')
                caught += good
                tag = 'BẮT' if good else 'SÓT'
            print(f"{g['id']} {tag:16} {g['name'][:18]:18} exp={e:11} got={r['status']:11} "
                  f"ro {g['ro']}->{r['found_ro']} | {r['note']} | {r['quote'][:110]}")
        print(f'\nrecall {caught}/{tot} = {caught / tot:.0%}; đối chứng báo nhầm {fa}')
        return

    only = None
    if a.char:
        only = {a.char}
    elif a.drawn:
        only = drawn_ids(db)
        print('người đã vẽ có id:', len(only), file=sys.stderr)
    items = load_items(db, seq2ro, only)
    res = [audit_one(it, corpus, idf, maxidf, seq2ro) for it in items]
    # TRUNG: cùng câu nguồn cho >= 2 nhân vật
    by_sent = defaultdict(set)
    for r in res:
        if r.get('found_ro') is not None and r['status'] not in ('KHONG_THAY', 'QUA_NGAN'):
            by_sent[(r['found_ro'], r['sent'])].add(r['char'])
    for r in res:
        k = (r.get('found_ro'), r.get('sent'))
        if len(by_sent.get(k, ())) >= 2:
            r['trung'] = sorted(by_sent[k] - {r['char']})
    cnt = Counter(r['status'] for r in res)
    n_tr = sum(1 for r in res if r.get('trung'))
    OUT.mkdir(parents=True, exist_ok=True)
    json.dump({'counts': cnt, 'trung': n_tr, 'items': res}, open(a.out, 'w'), ensure_ascii=False, indent=1)
    print(f'{len(res)} mệnh đề / {len({r["char"] for r in res})} nhân vật')
    for k, v in cnt.most_common():
        print(f'  {k:12} {v:5}  {v / len(res):.0%}')
    print(f'  TRUNG (cờ phụ) {n_tr}')
    print('->', a.out)


if __name__ == '__main__':
    main()
