"""Sửa máy móc dữ liệu trích xuất Pha 1 theo kết quả audit_extract.py.

Mỗi thay đổi được ghi vào data/audit/fix_log.json (lot, sec, idx, field, old, new, reason).
Chạy:  python tools/fix_extract.py          # dry-run, chỉ in thống kê
       python tools/fix_extract.py --write  # ghi file

Nhóm sửa:
  B  khoá cũ/sai tên, enum lạ, số chương in -> seq, plot_thread mâu thuẫn
  A' lệch cột lẻ tẻ (vài mục) — bảng TARGETED
  D  state_changes: quote khớp đúng ở đúng 1 chương khác trong lô -> sửa chapter
  E  relations: quote khớp sớm hơn start_chapter -> lùi start_chapter
  F  quote explicit không khớp/khớp mờ -> thay bằng câu nguyên văn gần nhất;
     không tìm được -> kind=inferred, quote chuyển vào note
  H  tiêu đề chương tự đặt -> lấy từ dòng đầu file
"""
import json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(".")
WRITE = "--write" in sys.argv
MIN_SCORE = float(next((x.split("=")[1] for x in sys.argv if x.startswith("--min=")), "0.7"))
SKIP_LOTS = {"2105-2109", "2348-2353", "2354-2359"}  # chạy lại toàn lô
manifest = {b["name"]: b for b in json.load(open(ROOT / "data/batches/manifest.json", encoding="utf8"))}
log = []


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def toks(s):
    return re.sub(r"[^\w\s]", " ", nfc(s).lower()).split()


_raw = {}


def chap(seq):
    """(raw text, list of (token_lower, start, end))"""
    if seq not in _raw:
        p = ROOT / f"data/chapters/{seq:04d}.txt"
        raw = nfc(p.read_text(encoding="utf-8")) if p.exists() else ""
        tl = [(m.group().lower(), m.start(), m.end()) for m in re.finditer(r"\w+", raw)]
        _raw[seq] = (raw, tl, " " + " ".join(t for t, _, _ in tl) + " ")
    return _raw[seq]


def exact_in(q, seq):
    w = toks(q)
    return bool(w) and (" " + " ".join(w) + " ") in chap(seq)[2]


def segments_ok(q, seq):
    """Quote dùng '...' để lược: mọi đoạn (>=2 từ) đều khớp nguyên văn trong cùng chương."""
    parts = [p for p in re.split(r"\.\.\.|…", q) if toks(p)]
    if len(parts) < 2:
        return False
    return all(len(toks(p)) >= 2 and exact_in(p, seq) for p in parts)


def best_window(q, seqs):
    """Tìm đoạn liên tục (không qua xuống dòng) giống quote nhất. Trả (score, seq, text) hoặc None.
    score = trung bình của: recall từ, precision từ, 2 x độ phủ bigram."""
    w = toks(q)
    if len(w) < 3:
        return None
    qset = set(w)
    qbig = {(w[i], w[i + 1]) for i in range(len(w) - 1)}
    lo, hi = 4, 15
    best = None
    for s in seqs:
        raw, tl, _ = chap(s)
        words = [t for t, _, _ in tl]
        n = len(words)
        for i in range(n):
            if words[i] not in qset:
                continue
            for l in range(lo, hi + 1):
                j = i + l - 1
                if j >= n:
                    break
                if words[j] not in qset:
                    continue
                if "\n" in raw[tl[i][1]:tl[j][2]]:
                    break
                win = words[i:j + 1]
                prec = sum(1 for x in win if x in qset) / l
                rem = list(w)
                hit = 0
                for x in win:
                    if x in rem:
                        rem.remove(x); hit += 1
                rec_ = hit / len(w)
                big = sum(1 for k in range(l - 1) if (win[k], win[k + 1]) in qbig) / max(1, len(qbig))
                sc = (rec_ + prec + 2 * big) / 4
                if rec_ < 0.6:
                    continue
                if best is None or sc > best[0]:
                    best = (sc, s, raw[tl[i][1]:tl[j][2]])
    return best


def rec(lot, sec, idx, field, old, new, reason):
    log.append({"lot": lot, "sec": sec, "idx": idx, "field": field, "old": old, "new": new, "reason": reason})


def printed_map(a, b):
    m = {}
    for s in range(a, b + 1):
        raw = chap(s)[0]
        mm = re.match(r"\s*Chương\s+(\d+)", raw)
        if mm:
            m[int(mm.group(1))] = s
    return m


CREATURE_TYPE = {"khí linh": "khác", "linh cầm": "linh thú", "ma thú": "yêu thú", "ám thú / yêu thú": "yêu thú"}

# A': sửa tay từng mục (lot, sec, idx) -> {field: new}; idx kiểm theo tên để chắc chắn đúng mục
TARGETED = [
    ("2087-2092", "events", 0, "Linh Vương nhập khôi lỗi đấu Nguyên Yểm",
     {"open_at_start": True, "open_at_end": False, "kind": "explicit"}, "lệch cột: open_at_end->open_at_start, kind mất"),
    ("1918-1923", "events", 0, "Hắc giáp đại hán chia người truy đuổi",
     {"kind": "explicit", "winner": ""}, "kind rỗng, winner sai kiểu"),
    ("1918-1923", "events", 2, None,
     {"methods": "Phân Giới kính", "open_at_start": False, "kind": "explicit", "winner": ""}, "lệch cột: methods nằm ở kind"),
    ("1870-1875", "characters", None, "Hàn Lập", {"named": True}, "named rỗng"),
    ("2176-2181", "characters", None, "Hàn Lập", {"named": True, "race": "Nhân tộc"}, "lệch cột: race nằm ở named"),
]
for i in (3, 4, 5):
    TARGETED.append(("2082-2086", "events", i, None, {"__shift_tm_methods": True, "kind": "explicit"},
                     "lệch cột: methods nằm ở time_marker, kind rỗng"))
TITLE_FIX = {("2330-2335", 2331): "Mười Âm Ti Vương", ("2330-2335", 2332): "Thành Huyết Hạc",
             ("2330-2335", 2335): "Thanh Bình đạo nhân cùng Vạn Hoa phu nhân"}


def fix_lot(lot):
    p = ROOT / f"data/extract/{lot}.json"
    d = json.load(open(p, encoding="utf8"))
    a, b = manifest[lot]["first"], manifest[lot]["last"]
    seqs = [s for s in range(a, b + 1)]
    n0 = len(log)

    # --- B: khoá cũ ---
    for i, c in enumerate(d.get("chapters", [])):
        for k in ("continues_from_previous", "continues_next"):
            if k in c:
                rec(lot, "chapters", i, k, c.pop(k), None, "khoá cũ, boundary đã thay")
    for i, e in enumerate(d.get("events", [])):
        if "continues_from_previous" in e:
            v = e.pop("continues_from_previous")
            new = bool(v) and e.get("chapter_start") == a
            if "open_at_start" not in e:
                e["open_at_start"] = new
                rec(lot, "events", i, "open_at_start", v, new, "continues_from_previous -> open_at_start (chỉ ở mép lô)")
        if "continues_next" in e:
            v = e.pop("continues_next")
            new = bool(v) and e.get("chapter_end") == b
            if "open_at_end" not in e:
                e["open_at_end"] = new
                rec(lot, "events", i, "open_at_end", v, new, "continues_next -> open_at_end (chỉ ở mép lô)")
        for old, newk in (("meth", "methods"), ("win", "winner")):
            if old in e:
                v = e.pop(old)
                if not e.get(newk):
                    e[newk] = v
                rec(lot, "events", i, newk, v, e[newk], f"đổi khoá {old} -> {newk}")
        for k in ("open_at_start", "open_at_end"):
            if k in e and not isinstance(e[k], bool) and lot not in SKIP_LOTS:
                pass  # xử lý trong TARGETED
    bd = d.get("boundary", {})
    if "ending_note_extra" in bd:
        v = bd.pop("ending_note_extra")
        if v:
            bd["ending_note"] = (bd.get("ending_note", "") + " " + v).strip()
        rec(lot, "boundary", None, "ending_note_extra", v, None, "khoá lạ")
    for i, c in enumerate(d.get("creatures", [])):
        t = c.get("type")
        if t in CREATURE_TYPE:
            c["type"] = CREATURE_TYPE[t]
            rec(lot, "creatures", i, "type", t, c["type"], "enum lạ")

    # --- B: số chương in -> seq ---
    pm = None
    def to_seq(v):
        nonlocal pm
        if not isinstance(v, int) or a <= v <= b:
            return v
        pm = pm or printed_map(a, b)
        return pm.get(v, v)
    for sec in ("characters", "creatures", "locations", "factions", "items", "techniques", "realms", "concepts"):
        for i, o in enumerate(d.get(sec, [])):
            v = o.get("first_chapter"); nv = to_seq(v)
            if nv != v:
                o["first_chapter"] = nv; rec(lot, sec, i, "first_chapter", v, nv, "số chương in -> seq")
    for i, o in enumerate(d.get("plot_threads", [])):
        for f in ("opened_chapter", "resolved_chapter"):
            v = o.get(f); nv = to_seq(v)
            if nv != v:
                o[f] = nv; rec(lot, "plot_threads", i, f, v, nv, "số chương in -> seq")
        if o.get("status") == "open" and o.get("resolved_chapter"):
            rec(lot, "plot_threads", i, "resolved_chapter", o["resolved_chapter"], None, "mạch open không được có resolved_chapter")
            o["resolved_chapter"] = None
    for i, o in enumerate(d.get("relations", [])):
        if o.get("start_chapter") is None and a == b:
            o["start_chapter"] = a; rec(lot, "relations", i, "start_chapter", None, a, "lô 1 chương, start_chapter rỗng")

    # --- A': sửa tay ---
    for (l, sec, idx, name, upd, why) in TARGETED:
        if l != lot:
            continue
        lst = d[sec]
        cand = [idx] if idx is not None else [j for j, o in enumerate(lst) if o.get("name") == name]
        for j in cand:
            o = lst[j]
            if name and o.get("name") != name:
                raise SystemExit(f"TARGETED lệch tên {lot} {sec} {j}: {o.get('name')}")
            for f, v in upd.items():
                if f == "__shift_tm_methods":
                    if not o.get("methods") and o.get("time_marker"):
                        rec(lot, sec, j, "methods", o.get("methods"), o["time_marker"], why)
                        rec(lot, sec, j, "time_marker", o["time_marker"], "", why)
                        o["methods"], o["time_marker"] = o["time_marker"], ""
                    continue
                if o.get(f) != v:
                    rec(lot, sec, j, f, o.get(f), v, why); o[f] = v

    # --- H: tiêu đề ---
    for i, c in enumerate(d.get("chapters", [])):
        t = TITLE_FIX.get((lot, c.get("seq")))
        if t and c.get("title") != t:
            rec(lot, "chapters", i, "title", c.get("title"), t, "tiêu đề tự đặt, lấy theo dòng đầu file"); c["title"] = t

    # --- D/E/F: quote ---
    for sec, chf in (("state_changes", "chapter"), ("relations", "start_chapter")):
        for i, o in enumerate(d.get(sec, [])):
            q = o.get("quote") or ""
            if not toks(q):
                continue
            ch = o.get(chf)
            found = [s for s in seqs if exact_in(q, s)]
            if found:
                if sec == "state_changes" and ch not in found and len(found) == 1:
                    rec(lot, sec, i, chf, ch, found[0], "D: quote nằm ở chương khác trong lô"); o[chf] = found[0]
                elif sec == "relations" and isinstance(ch, int) and min(found) < ch:
                    rec(lot, sec, i, chf, ch, min(found), "E: quote xuất hiện trước start_chapter"); o[chf] = min(found)
                continue
            # quote lược bằng '...' nhưng từng đoạn đều đúng nguyên văn -> giữ
            seg = [s for s in seqs if segments_ok(q, s)]
            if seg:
                if sec == "state_changes" and ch not in seg and len(seg) == 1:
                    rec(lot, sec, i, chf, ch, seg[0], "D: quote nằm ở chương khác trong lô"); o[chf] = seg[0]
                elif sec == "relations" and isinstance(ch, int) and min(seg) < ch:
                    rec(lot, sec, i, chf, ch, min(seg), "E: quote xuất hiện trước start_chapter"); o[chf] = min(seg)
                continue
            # không khớp nguyên văn ở đâu trong lô
            order = ([ch] if isinstance(ch, int) and a <= ch <= b else []) + [s for s in seqs if s != ch]
            bw = best_window(q, order)
            if bw and bw[0] >= MIN_SCORE:
                sc, s, text = bw
                rec(lot, sec, i, "quote", q, text, f"F: thay bằng câu nguyên văn (điểm {sc:.2f}, seq {s})")
                o["quote"] = text
                if sec == "state_changes" and ch != s:
                    rec(lot, sec, i, chf, ch, s, "F: chương theo câu nguyên văn"); o[chf] = s
                if sec == "relations" and isinstance(ch, int) and s < ch:
                    rec(lot, sec, i, chf, ch, s, "F: chương theo câu nguyên văn"); o[chf] = s
            elif o.get("kind") == "explicit":
                note = (o.get("note") or "").strip()
                newnote = (note + " | " if note else "") + f"[trích không khớp nguồn: {q}]"
                rec(lot, sec, i, "kind", "explicit", "inferred", f"F: không tìm thấy câu gần đúng (điểm {bw[0]:.2f})" if bw else "F: không tìm thấy câu gần đúng")
                o["kind"] = "inferred"; o["quote"] = ""; o["note"] = newnote

    if WRITE and len(log) > n0:
        p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf8")


def main():
    lots = sorted(manifest)
    for lot in lots:
        if lot in SKIP_LOTS:
            continue
        fix_lot(lot)
    from collections import Counter
    c = Counter(r["reason"].split(":")[0] if r["reason"][:2] in ("D:", "E:", "F:") else r["reason"] for r in log)
    for k, v in c.most_common():
        print(f"{v:5d}  {k}")
    print("lô bị sửa:", len({r["lot"] for r in log}), "| tổng thay đổi:", len(log), "| ghi file:" , WRITE)
    out = ROOT / ("data/audit/fix_log.json" if WRITE else "data/audit/fix_log.dryrun.json")
    out.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf8")


if __name__ == "__main__":
    main()
