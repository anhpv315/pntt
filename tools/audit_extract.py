"""Rà soát chi tiết từng lô data/extract/<lô>.json theo schema v3 (bước 1 của đợt rà soát toàn bộ).

Kiểm (mỗi lô):
- Cấu trúc: đủ khoá cấp 1, không có khoá lạ (cấp 1 và trong từng mục), chapters đúng seq của lô.
- Chương: title khớp dòng đầu file chương; summary >=130 ký tự; key_points không rỗng.
- Tham chiếu chương: first_chapter, chapter, start/end_chapter, chapter_start/end, opened/resolved_chapter nằm trong lô;
  chapter_start <= chapter_end.
- Enum: kind, attribute, entity_type, relation, plot_threads.type/status, creatures.type, concepts.category.
- Quote (state_changes, relations): khớp CHÍNH XÁC (chuỗi từ liên tục, bỏ dấu câu/hoa thường) / chỉ khớp MỜ / KHÔNG khớp;
  quote > 15 từ; explicit mà quote rỗng.
- Tham chiếu thực thể: state_changes.entity, relations.source/target có mục tương ứng trong lô.
- Trùng: tên trùng trong cùng nhóm; tên vừa ở characters vừa ở creatures.
- Ranh giới: open_at_start/open_at_end của sự kiện chỉ ở mép lô; nhất quán với boundary.opens/ends_mid_scene.
- plot_threads: resolved mà thiếu resolved_chapter (và ngược lại).
- Mật độ: số mục / 10KB văn bản.

Dùng: python tools/audit_extract.py [tên_lô ...]   -> ghi data/audit/extract_audit.json, in tổng hợp.
"""
import json, re, sys, unicodedata
from pathlib import Path
from collections import Counter

ROOT = Path(".")
manifest = {b["name"]: b for b in json.load(open("data/batches/manifest.json", encoding="utf-8"))}
overrides = json.load(open("data/audit/overrides.json", encoding="utf-8"))
SKIP = {int(k) for k in overrides.get("skip_seq", {})}

TOP = ["batch", "chapters", "boundary", "characters", "creatures", "locations", "factions", "items",
       "techniques", "realms", "concepts", "events", "state_changes", "relations", "plot_threads"]
FIELDS = {
    "chapters": {"seq", "title", "summary", "key_points", "time_marker"},
    "boundary": {"opens_mid_scene", "opening_note", "ends_mid_scene", "ending_note"},
    "characters": {"name", "aliases", "gender", "race", "origin", "age_note", "appearance", "personality",
                   "description", "identity_hints", "named", "first_chapter"},
    "creatures": {"name", "type", "description", "abilities", "owner", "first_chapter"},
    "locations": {"name", "type", "parent", "description", "first_chapter"},
    "factions": {"name", "type", "leader", "description", "first_chapter"},
    "items": {"name", "type", "grade", "effects", "owner", "first_chapter"},
    "techniques": {"name", "type", "levels", "effects", "owner", "first_chapter"},
    "realms": {"name", "path", "description", "first_chapter"},
    "concepts": {"term", "category", "definition", "first_chapter"},
    "events": {"name", "type", "chapter_start", "chapter_end", "location", "participants", "cause", "outcome",
               "consequences", "winner", "methods", "time_marker", "open_at_start", "open_at_end", "kind"},
    "state_changes": {"entity", "entity_type", "attribute", "old_value", "new_value", "chapter", "note", "quote", "kind"},
    "relations": {"source", "relation", "target", "start_chapter", "end_chapter", "note", "quote", "kind"},
    "plot_threads": {"title", "type", "description", "opened_chapter", "resolved_chapter", "resolution", "status"},
}
ENUM = {
    ("state_changes", "entity_type"): {"character", "creature", "item", "faction", "location"},
    ("state_changes", "attribute"): {"cultivation", "owner", "affiliation", "status", "location", "other"},
    ("relations", "relation"): {"sư phụ", "đệ tử", "huynh đệ", "đạo lữ", "kẻ thù", "đồng minh", "thành viên",
                                "chủ sở hữu", "cha mẹ", "con", "khác"},
    ("plot_threads", "type"): {"bí ẩn", "phục bút", "lời hứa", "mối thù", "mục tiêu", "khác"},
    ("plot_threads", "status"): {"open", "resolved"},
    ("creatures", "type"): {"yêu thú", "linh trùng", "linh thú", "khác"},
    ("concepts", "category"): {"quy tắc", "thuật ngữ", "lịch sử", "địa lý", "xã hội", "khác"},
}
KIND = {"explicit", "inferred"}


def nfc(s):
    return unicodedata.normalize("NFC", s or "")


def toks(s):
    return re.sub(r"[^\w\s]", " ", nfc(s).lower()).split()


def key(s):
    return " ".join(toks(s))


_text = {}


def chap_tokens(seq):
    if seq not in _text:
        p = ROOT / f"data/chapters/{seq:04d}.txt"
        raw = nfc(p.read_text(encoding="utf-8")) if p.exists() else ""
        _text[seq] = (" " + " ".join(toks(raw)) + " ", raw)
    return _text[seq]


def quote_match(q, seq):
    """'exact' | 'fuzzy' | 'none'"""
    t, _ = chap_tokens(seq)
    w = toks(q)
    if not w:
        return "empty"
    if " " + " ".join(w) + " " in t:
        return "exact"
    if len(w) < 3:
        return "none"
    grams = [" ".join(w[i:i + 2]) for i in range(len(w) - 1)]
    return "fuzzy" if sum(g in t for g in grams) / len(grams) >= 0.7 else "none"


def as_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def first_line(seq):
    _, raw = chap_tokens(seq)
    for ln in raw.splitlines():
        if ln.strip():
            return ln.strip()
    return ""


def audit(name):
    b = manifest[name]
    lo, hi = b["first"], b["last"]
    rng = range(lo, hi + 1)
    R = {"lot": name, "errors": [], "warns": [], "quotes": {}, "stats": {}}
    E, W = R["errors"].append, R["warns"].append
    try:
        d = json.load(open(f"data/extract/{name}.json", encoding="utf-8"))
    except Exception as e:
        E(f"JSON lỗi: {e}")
        return R
    # --- cấu trúc
    miss = [k for k in TOP if k not in d]
    if miss:
        E(f"thiếu khoá {miss}")
    extra = [k for k in d if k not in TOP]
    if extra:
        W(f"khoá lạ cấp 1: {extra}")
    for sec, allowed in FIELDS.items():
        objs = [d.get(sec)] if sec == "boundary" else d.get(sec) or []
        bad = Counter()
        for o in objs:
            if isinstance(o, dict):
                for k in o:
                    if k not in allowed:
                        bad[k] += 1
            else:
                E(f"{sec}: phần tử không phải object")
                break
        if bad:
            W(f"khoá lạ trong {sec}: {dict(bad)}")
    seqs = [as_int(c.get("seq")) for c in d.get("chapters", [])]
    if seqs != list(rng):
        E(f"chapters seq {seqs} != {lo}..{hi}")
    # --- chương
    title_bad, short, nokp = [], [], []
    for c in d.get("chapters", []):
        s = as_int(c.get("seq"))
        if s is None or s not in rng:
            continue
        if s in SKIP:
            continue
        fl = first_line(s)
        t = c.get("title", "")
        if key(t) and key(t) not in key(fl) and key(fl) not in key(t):
            title_bad.append(s)
        if not key(t):
            title_bad.append(s)
        if len(c.get("summary", "")) < 130:
            short.append(s)
        if not [k for k in c.get("key_points", []) if str(k).strip()]:
            nokp.append(s)
    if title_bad:
        W(f"title không khớp dòng đầu file ở seq {title_bad}")
    if short:
        W(f"tóm tắt <130 ký tự ở seq {short}")
    if nokp:
        W(f"key_points rỗng ở seq {nokp}")
    # --- tham chiếu chương
    out = Counter()

    def chk(sec, field, v, allow_null=False):
        if v is None and allow_null:
            return
        if as_int(v) not in rng:
            out[f"{sec}.{field}"] += 1

    for sec in ("characters", "creatures", "locations", "factions", "items", "techniques", "realms", "concepts"):
        for o in d.get(sec, []):
            chk(sec, "first_chapter", o.get("first_chapter"))
    for e in d.get("events", []):
        chk("events", "chapter_start", e.get("chapter_start"))
        chk("events", "chapter_end", e.get("chapter_end"))
        a, z = as_int(e.get("chapter_start")), as_int(e.get("chapter_end"))
        if a is not None and z is not None and a > z:
            out["events.start>end"] += 1
    for o in d.get("state_changes", []):
        chk("state_changes", "chapter", o.get("chapter"))
    for o in d.get("relations", []):
        chk("relations", "start_chapter", o.get("start_chapter"))
        chk("relations", "end_chapter", o.get("end_chapter"), allow_null=True)
    for o in d.get("plot_threads", []):
        chk("plot_threads", "opened_chapter", o.get("opened_chapter"), allow_null=True)
        chk("plot_threads", "resolved_chapter", o.get("resolved_chapter"), allow_null=True)
        st, rc = o.get("status"), o.get("resolved_chapter")
        if st == "resolved" and rc is None:
            out["plot_threads.resolved_thiếu_chương"] += 1
        if st == "open" and rc is not None:
            out["plot_threads.open_có_resolved_chapter"] += 1
    if out:
        W(f"tham chiếu chương sai: {dict(out)}")
    # --- enum
    en = Counter()
    for (sec, f), vals in ENUM.items():
        for o in d.get(sec, []):
            v = o.get(f)
            if v not in vals:
                en[f"{sec}.{f}={v!r}"] += 1
    for sec in ("events", "state_changes", "relations"):
        for o in d.get(sec, []):
            if o.get("kind") not in KIND:
                en[f"{sec}.kind={o.get('kind')!r}"] += 1
    for o in d.get("characters", []):
        if not isinstance(o.get("named"), bool):
            en[f"characters.named={o.get('named')!r}"] += 1
    if en:
        W(f"enum lạ: {dict(en)}")
    # --- quote
    qs = Counter()
    bad_quotes = []
    for sec in ("state_changes", "relations"):
        for o in d.get(sec, []):
            q = (o.get("quote") or "").strip()
            ch = as_int(o.get("chapter" if sec == "state_changes" else "start_chapter"))
            if not q:
                qs["rỗng_explicit" if o.get("kind") == "explicit" else "rỗng_inferred"] += 1
                continue
            if len(toks(q)) > 15:
                qs["dài>15"] += 1
            if ch not in rng:
                qs["chương_ngoài_lô"] += 1
                continue
            m = quote_match(q, ch)
            qs[m] += 1
            if m != "exact":
                # quote có nằm ở chương khác trong lô không?
                elsewhere = [s for s in rng if s != ch and quote_match(q, s) == "exact"]
                if elsewhere:
                    qs["sai_chương"] += 1
                bad_quotes.append({"sec": sec, "chapter": ch, "match": m, "kind": o.get("kind"),
                                   "quote": q[:120], "found_in": elsewhere[:3],
                                   "what": o.get("entity") or f"{o.get('source')} –{o.get('relation')}– {o.get('target')}"})
    R["quotes"] = dict(qs)
    R["bad_quotes"] = bad_quotes
    # --- tham chiếu thực thể
    names = set()
    for sec in ("characters", "creatures", "locations", "factions", "items", "techniques", "realms"):
        for o in d.get(sec, []):
            names.add(key(o.get("name", "")))
            for a in o.get("aliases", []) or []:
                names.add(key(a))
    names.discard("")

    def known(n):
        k = key(n)
        if not k:
            return False
        return k in names or any(k in x or x in k for x in names if len(x) >= 4 and len(k) >= 4)

    unk_sc = [o.get("entity") for o in d.get("state_changes", []) if not known(o.get("entity", ""))]
    unk_rel = sorted({n for o in d.get("relations", []) for n in (o.get("source"), o.get("target")) if not known(n or "")})
    if unk_sc:
        W(f"state_changes.entity không có mục: {len(unk_sc)} ({unk_sc[:5]})")
    if unk_rel:
        W(f"relations source/target không có mục: {len(unk_rel)} ({unk_rel[:5]})")
    # --- trùng
    for sec in ("characters", "creatures", "locations", "factions", "items", "techniques", "realms"):
        c = Counter(key(o.get("name", "")) for o in d.get(sec, []))
        dup = [n for n, k in c.items() if k > 1 and n]
        if dup:
            W(f"tên trùng trong {sec}: {dup[:5]}")
    both = {key(o.get("name", "")) for o in d.get("characters", [])} & {key(o.get("name", "")) for o in d.get("creatures", [])}
    both.discard("")
    if both:
        W(f"vừa characters vừa creatures: {sorted(both)[:5]}")
    # --- ranh giới
    bd = d.get("boundary") or {}
    ev = d.get("events", [])
    oas = [e for e in ev if e.get("open_at_start")]
    oae = [e for e in ev if e.get("open_at_end")]
    mis = [e.get("name") for e in oas if as_int(e.get("chapter_start")) != lo]
    mie = [e.get("name") for e in oae if as_int(e.get("chapter_end")) != hi]
    if mis:
        W(f"open_at_start nhưng chapter_start != {lo}: {mis[:3]}")
    if mie:
        W(f"open_at_end nhưng chapter_end != {hi}: {mie[:3]}")
    R["boundary"] = {"opens_mid_scene": bool(bd.get("opens_mid_scene")), "ends_mid_scene": bool(bd.get("ends_mid_scene")),
                     "n_open_at_start": len(oas), "n_open_at_end": len(oae),
                     "opening_note": bd.get("opening_note", ""), "ending_note": bd.get("ending_note", "")}
    if bd.get("ends_mid_scene") and not oae:
        W("ends_mid_scene=true nhưng không sự kiện nào open_at_end")
    if bd.get("opens_mid_scene") and not oas:
        W("opens_mid_scene=true nhưng không sự kiện nào open_at_start")
    # --- mật độ
    kb = sum((ROOT / f"data/chapters/{s:04d}.txt").stat().st_size for s in rng if s not in SKIP) / 10240
    n = sum(len(v) for k, v in d.items() if isinstance(v, list) and k != "chapters")
    R["stats"] = {"density": round(n / kb, 1) if kb else 0, "items": n,
                  **{k: len(d.get(k, [])) for k in TOP[3:]}}
    if kb and n / kb < 10:
        W(f"mật độ thấp {n / kb:.1f}/10KB")
    return R


def main():
    names = sys.argv[1:] or sorted(manifest)
    res = [audit(n) for n in names if Path(f"data/extract/{n}.json").exists()]
    Path("data/audit").mkdir(exist_ok=True)
    if not sys.argv[1:]:
        json.dump(res, open("data/audit/extract_audit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # tổng hợp
    qt = Counter()
    for r in res:
        qt.update(r["quotes"])
    cat = Counter()
    for r in res:
        for w in r["warns"]:
            cat[re.sub(r"[:(\[].*", "", w).strip()] += 1
    print(f"Số lô: {len(res)}; lỗi nghiêm trọng: {sum(len(r['errors']) for r in res)}")
    for r in res:
        for e in r["errors"]:
            print(f"  LỖI {r['lot']}: {e}")
    print("Quote:", dict(qt))
    print("Cảnh báo theo loại (số lô):")
    for k, v in cat.most_common():
        print(f"  {v:4d}  {k}")


if __name__ == "__main__":
    main()
