"""Kiểm tra các file data/extract/<lô>.json theo schema v3.
- JSON hợp lệ, đủ khoá, đủ chương trong lô.
- Số chương tham chiếu nằm trong khoảng lô.
- `quote` của state_changes/relations có xuất hiện trong văn bản chương (cảnh báo nếu không).
Dùng: python tools/check_extract.py [tên_lô ...]   (không tham số = kiểm tra tất cả file có sẵn)
"""
import json, re, sys, unicodedata
from pathlib import Path

REQ = ["batch", "chapters", "boundary", "characters", "creatures", "locations", "factions", "items",
       "techniques", "realms", "concepts", "events", "state_changes", "relations", "plot_threads"]
manifest = {b["name"]: b for b in json.load(open("data/batches/manifest.json", encoding="utf-8"))}


def norm(s):
    s = unicodedata.normalize("NFC", s).lower()
    return re.sub(r"[^\w\s]", " ", s).split()


def fuzzy_hit(q, text, thr=0.7):
    """Khớp mờ: tỉ lệ 2-gram của quote có trong chương >= thr (chịu được bỏ bớt từ)."""
    t = norm_join(text)
    w = norm(q)
    if len(w) < 3:
        return " ".join(w) in t
    grams = [" ".join(w[i:i + 2]) for i in range(len(w) - 1)]
    return sum(g in t for g in grams) / len(grams) >= thr


def norm_join(t):
    return t if isinstance(t, str) else " ".join(t)


def chapter_text(seq):
    return " ".join(norm(Path(f"data/chapters/{seq:04d}.txt").read_text(encoding="utf-8")))


def check(name):
    errs, warns = [], []
    b = manifest.get(name)
    p = Path(f"data/extract/{name}.json")
    if not b:
        return [f"{name}: không có trong manifest"], []
    try:
        d = json.load(open(p, encoding="utf-8"))
    except Exception as e:
        return [f"{name}: JSON lỗi: {e}"], []
    miss = [k for k in REQ if k not in d]
    if miss:
        errs.append(f"thiếu khoá {miss}")
    rng = range(b["first"], b["last"] + 1)
    seqs = [c.get("seq") for c in d.get("chapters", [])]
    if seqs != list(rng):
        errs.append(f"chapters seq lệch: có {len(seqs)}, cần {len(rng)}")
    texts = {}
    nq = bad = 0
    for sec, chkey in (("state_changes", "chapter"), ("relations", "start_chapter")):
        for r in d.get(sec, []):
            ch = r.get(chkey)
            if ch not in rng:
                warns.append(f"{sec}: chương {ch} ngoài lô")
                continue
            q = (r.get("quote") or "").strip()
            if not q:
                continue
            nq += 1
            texts.setdefault(ch, chapter_text(ch))
            if not fuzzy_hit(q, texts[ch]):
                bad += 1
    if nq and bad:
        warns.append(f"{bad}/{nq} quote không khớp (kể cả khớp mờ)")
    for e in d.get("events", []):
        for k in ("chapter_start", "chapter_end"):
            if e.get(k) not in rng:
                warns.append(f"event '{e.get('name')}': {k}={e.get(k)} ngoài lô")
    for c in d.get("chapters", []):  # G-014: agent đọc nhầm file chương
        seq = c.get("seq")
        if seq in rng and Path(f"data/chapters/{seq:04d}.txt").exists():
            head = Path(f"data/chapters/{seq:04d}.txt").read_text(encoding="utf-8").split("\n", 1)[0]
            h, t = (set(norm(re.sub(r"(?i)ch[uư][oơ]ng\s*\d+|\(.*?\)", " ", x or ""))) for x in (head, c.get("title")))
            same = "".join(norm(c.get("title") or "")) in "".join(norm(head))  # nguồn hay dính chữ: "Thứcphá"
            if h and t and not same and len(h & t) / min(len(h), len(t)) < 0.5:
                warns.append(f"TIÊU ĐỀ LỆCH seq {seq}: tóm tắt ghi '{c.get('title')}', file là '{head.strip()}'")
    nch = max(1, len(d.get("chapters", [])))
    if len(d.get("state_changes", [])) / nch < 0.3:
        warns.append(f"MỎNG: chỉ {len(d.get('state_changes', []))} state_changes cho {nch} chương (thường >= 0.3/chương)")
    if len(d.get("events", [])) / nch < 0.4:
        warns.append(f"MỎNG: chỉ {len(d.get('events', []))} events cho {nch} chương (thường >= 0.4/chương)")
    short = [c.get("seq") for c in d.get("chapters", []) if len(c.get("summary", "")) < 130]
    if short:
        warns.append(f"MỎNG: tóm tắt quá ngắn (<130 ký tự) ở seq {short}")
    counts = {k: len(d.get(k, [])) for k in REQ[3:]}
    return [f"{name}: {e}" for e in errs], [f"{name}: {w}" for w in warns] + [f"{name}: {counts}"]


names = sys.argv[1:] or sorted(p.stem for p in Path("data/extract").glob("*.json") if re.fullmatch(r"\d{4}-\d{4}", p.stem))
E = W = 0
for n in names:
    e, w = check(n)
    E += len(e)
    for line in e + w:
        print(("LỖI " if line in e else "     ") + line)
done = sum(Path(f"data/extract/{b}.json").exists() for b in manifest)
print(f"\nĐã có {done}/{len(manifest)} lô; lỗi nghiêm trọng: {E}")
