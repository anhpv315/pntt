"""Rà soát liên kết giữa các lô (bước 2 của đợt rà soát toàn bộ).

A. Ranh giới: với mỗi cặp lô kề (A, B):
   - A.ends_mid_scene vs B.opens_mid_scene lệch nhau;
   - sự kiện open_at_end ở A không có sự kiện open_at_start tương ứng ở B (và ngược lại).
B. Thực thể xuyên lô:
   - nhóm tên chỉ khác dấu/viết hoa (nghi biến thể chính tả);
   - tên xuất hiện ở characters ở lô này nhưng creatures ở lô khác.
C. Dòng thời gian:
   - cảnh giới (state_changes attribute=cultivation) của nhân vật chính tụt lùi theo thứ tự cảnh giới chuẩn;
   - chuỗi đổi chủ vật phẩm: old_value của lần sau không khớp new_value của lần trước;
   - nhân vật được ghi chết (status) nhưng sau đó còn tham gia sự kiện / state_changes ở lô sau.

Ghi data/audit/continuity_audit.json và in tổng hợp.
"""
import json, re, unicodedata
from pathlib import Path
from collections import defaultdict, Counter

manifest = json.load(open("data/batches/manifest.json", encoding="utf-8"))
LOTS = [b["name"] for b in manifest]
D = {n: json.load(open(f"data/extract/{n}.json", encoding="utf-8")) for n in LOTS}
# Loại dữ liệu thuộc chương bản sao (overrides.skip_seq) khỏi kiểm tra dòng thời gian
SKIP = {int(k) for k in json.load(open("data/audit/overrides.json", encoding="utf-8")).get("skip_seq", {})}
for _d in D.values():
    for _sec, _f in (("state_changes", "chapter"), ("events", "chapter_start"), ("relations", "start_chapter")):
        _d[_sec] = [o for o in _d.get(_sec, []) or [] if not (isinstance(o, dict) and o.get(_f) in SKIP)]


def nfc(s):
    return unicodedata.normalize("NFC", str(s or ""))


def key(s):
    return " ".join(re.sub(r"[^\w\s]", " ", nfc(s).lower()).split())


def strip_dia(s):
    s = unicodedata.normalize("NFD", key(s)).replace("đ", "d")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def as_int(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


R = {"boundary": [], "variants": [], "char_vs_creature": [], "cultivation": [], "owner_chain": [], "dead_reappear": []}

# ---------------- A. ranh giới
STOP = {"hàn", "lập", "và", "với", "của", "đại", "chiến", "trận", "các", "bị", "tại", "trong"}


def ev_words(e):
    return {w for w in key(e.get("name", "")).split() if len(w) > 1} - STOP


for a, b in zip(LOTS, LOTS[1:]):
    A, B = D[a], D[b]
    ba, bb = A.get("boundary") or {}, B.get("boundary") or {}
    ends, opens = bool(ba.get("ends_mid_scene")), bool(bb.get("opens_mid_scene"))
    oae = [e for e in A.get("events", []) if e.get("open_at_end") is True]
    oas = [e for e in B.get("events", []) if e.get("open_at_start") is True]
    issue = []
    if ends != opens:
        issue.append(f"cờ lệch: {a}.ends_mid_scene={ends}, {b}.opens_mid_scene={opens}")
    # ghép sự kiện mở mép theo từ khoá + người tham gia
    unmatched = []
    for e in oae:
        pe = {key(p.get("name", "")) for p in e.get("participants", []) if isinstance(p, dict)}
        if not any((ev_words(e) & ev_words(f)) or (pe & {key(p.get("name", "")) for p in f.get("participants", []) if isinstance(p, dict)} - {"hàn lập"})
                   for f in B.get("events", [])):
            unmatched.append(e.get("name"))
    if unmatched:
        issue.append(f"{a} open_at_end không thấy tiếp ở {b}: {unmatched[:3]}")
    if issue:
        R["boundary"].append({"pair": f"{a}|{b}", "issues": issue,
                              "ending_note": ba.get("ending_note", ""), "opening_note": bb.get("opening_note", "")})

# ---------------- B. thực thể xuyên lô
SECS = ("characters", "creatures", "locations", "factions", "items", "techniques", "realms")
forms = defaultdict(lambda: defaultdict(list))  # (sec, stripped) -> form -> [lots]
where = defaultdict(lambda: defaultdict(set))  # key -> sec -> lots
for n, d in D.items():
    for sec in SECS:
        for o in d.get(sec, []) or []:
            nm = nfc(o.get("name", "")).strip()
            if not nm:
                continue
            forms[(sec if sec in ("characters", "creatures") else "other", strip_dia(nm))][nm].append(n)
            where[key(nm)][sec].add(n)
for (sec, sk), fm in forms.items():
    keys_ = {key(f) for f in fm}
    if len(keys_) > 1:
        R["variants"].append({"group": sec, "stripped": sk,
                              "forms": {f: sorted(set(l))[:4] for f, l in fm.items()},
                              "n_lots": len({l for ls in fm.values() for l in ls})})
for k, m in where.items():
    if m.get("characters") and m.get("creatures"):
        R["char_vs_creature"].append({"name": k, "characters": sorted(m["characters"])[:4],
                                      "creatures": sorted(m["creatures"])[:4]})

# ---------------- C. dòng thời gian
REALMS = ["luyện khí", "trúc cơ", "kết đan", "nguyên anh", "hóa thần", "luyện hư", "hợp thể", "đại thừa",
          "độ kiếp", "chân tiên"]
REALMS_ALT = {"hoá thần": "hóa thần", "anh biến": "hóa thần", "luyện thần": "hóa thần"}


def realm_rank(v):
    k = key(v)
    for alt, std in REALMS_ALT.items():
        k = k.replace(alt, std)
    best = None
    for i, r in enumerate(REALMS):
        if r in k:
            best = i if best is None else max(best, i)
    return best


MAIN = {"hàn lập"}
cult = defaultdict(list)
owner = defaultdict(list)
dead = {}
appear = defaultdict(list)  # name -> [(chapter, lot)]
for n in LOTS:
    d = D[n]
    for s in d.get("state_changes", []) or []:
        ent = key(s.get("entity", ""))
        ch = as_int(s.get("chapter")) or 0
        attr = s.get("attribute")
        nv = s.get("new_value", "")
        if attr == "cultivation":
            r = realm_rank(nv)
            if r is not None:
                cult[ent].append((ch, r, nfc(nv)[:40], n, s.get("kind")))
        elif attr == "owner":
            owner[ent].append((ch, key(s.get("old_value", "")), key(nv), n))
        elif attr == "status" and re.search(r"\b(chết|tử vong|vẫn lạc|bỏ mạng|thân tử|hồn phi phách tán|bị giết|tử trận)\b", key(nv)) \
                and not re.search(r"giả chết|suýt|gần chết|tưởng|không chết|chết hụt", key(nv) + " " + key(s.get("note", ""))):
            dead.setdefault(ent, (ch, n, nfc(nv)[:50]))
        appear[ent].append((ch, n))
    for e in d.get("events", []) or []:
        ch = as_int(e.get("chapter_start")) or 0
        for p in e.get("participants", []) or []:
            if isinstance(p, dict):
                appear[key(p.get("name", ""))].append((ch, n))

# cảnh giới tụt lùi (bỏ qua mục inferred và nhân vật xuất hiện < 3 lần)
for ent, lst in cult.items():
    lst.sort()
    best = -1
    for ch, r, nv, n, kind in lst:
        if r < best - 0 and kind == "explicit":
            R["cultivation"].append({"entity": ent, "chapter": ch, "lot": n, "new_value": nv,
                                     "previous_max": REALMS[best], "main": ent in MAIN})
        best = max(best, r)
# chuỗi chủ sở hữu
for item, lst in owner.items():
    lst.sort()
    for (c1, o1, n1, l1), (c2, o2, n2, l2) in zip(lst, lst[1:]):
        if l1 != l2 and o2 and n1 and o2 != n1 and o2 not in n1 and n1 not in o2:
            R["owner_chain"].append({"item": item, "prev": {"chapter": c1, "new_owner": n1, "lot": l1},
                                     "next": {"chapter": c2, "old_owner": o2, "lot": l2}})
# chết rồi xuất hiện lại ở lô sau
for ent, (dch, dlot, dv) in dead.items():
    later = sorted({(ch, n) for ch, n in appear.get(ent, []) if n > dlot and ch > dch})
    if later:
        R["dead_reappear"].append({"entity": ent, "died": {"chapter": dch, "lot": dlot, "value": dv},
                                   "later": later[:5], "n_later": len(later)})

json.dump(R, open("data/audit/continuity_audit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("A. cặp lô có vấn đề ranh giới:", len(R["boundary"]), "/", len(LOTS) - 1)
print("   trong đó cờ lệch:", sum(any(i.startswith("cờ lệch") for i in x["issues"]) for x in R["boundary"]),
      "; open_at_end không thấy tiếp:", sum(any("không thấy tiếp" in i for i in x["issues"]) for x in R["boundary"]))
print("B. nhóm tên nghi biến thể chính tả:", len(R["variants"]),
      "(characters:", sum(v["group"] == "characters" for v in R["variants"]), ")")
print("   tên vừa characters vừa creatures:", len(R["char_vs_creature"]))
print("C. cảnh giới tụt lùi:", len(R["cultivation"]), "(Hàn Lập:", sum(x["main"] for x in R["cultivation"]), ")")
print("   chuỗi đổi chủ không nối:", len(R["owner_chain"]))
print("   chết rồi xuất hiện lại:", len(R["dead_reappear"]))
