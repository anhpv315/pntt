"""Pha 2 - B3: hợp nhất nhân vật (lớp tự động, chỉ gộp chắc chắn).

Luật:
 R1 Tên riêng (sau chuẩn hoá) giống nhau ở các lô khác nhau -> một nhân vật.
 R2 Trùng tên: chỉ tách cứng theo SPLIT (audit đã xác nhận hai người). Nhân vật chết (status
    explicit) mà tên lại xuất hiện sau > GAP chương chỉ gắn cờ 'reappear_after_death' để duyệt
    (thường là được nhắc lại, không tự tách).
 R3 aliases là tên riêng -> gộp với nhân vật mang tên đó, TRỪ KHI hai tên cùng là mục nhân vật
    riêng trong cùng một lô (hai người khác nhau, vd tên giả 'Lệ Phi Vũ' của Hàn Lập) -> review
    'alias_cooccur'.
 R4 Cách gọi chung (generic) chỉ gộp với cùng cách gọi ở lô liền kề (cùng cảnh kéo dài); không
    gộp với tên riêng, không suy đoán.

Đầu ra: data/pha2/characters.json, data/pha2/b3_review.json,
        DB: characters, character_names, character_mentions,
            character_profiles (hồ sơ từng lô: mô tả, ngoại hình, tính cách, xuất thân… theo ro; G-053).
"""
import glob
import json
import os
import re
import sqlite3
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAP = 30
BIG = 3

GENERIC = re.compile(
    r"lão giả|lão già|lão bà|lão phụ|lão ẩu|lão hán|lão đầu|lão nhân|thiếu nữ|thiếu niên|nữ tử|nam tử|thanh niên|"
    r"trung niên|đại hán|hán tử|tu sĩ|đạo hữu|đạo nhân$|sư huynh|sư tỷ|sư đệ|sư muội|sư thúc|sư bá|sư tổ|"
    r"tiền bối|trưởng lão|\bhọ \w+|\báo \w+|bào|người |\btên |\bgã |\bkẻ |\bvị |mỹ phụ|phụ nhân|thiếu phụ|"
    r"tiểu nhị|chưởng quầy|chưởng quỹ|hộ pháp|môn chủ|tông chủ|cốc chủ|đảo chủ|thành chủ|tộc trưởng|công tử|"
    r"cô nương|tiểu thư|phu nhân|hắc y|bạch y|thanh y|hồng y|hoàng y|tử y|\bmặt\b|râu|\btóc\b|nho sinh|"
    r"đại sư$|hòa thượng|ni cô|thị vệ|thủ vệ|đệ tử|nữ đồng|đồng tử|mỹ nữ|thiếu chủ|tộc nhân|ma tộc|dị tộc|"
    r"\bhuynh$|\bmuội$|\bđệ$|\btỷ$|\bmỗ$|nguyên anh$|hóa thân|phân thân|^cự |^hai |^ba |^các |^đám |^nhóm |"
    r"^cổ ma|^ma tượng|^thánh tổ$|^ma tôn$|^yêu vương$|^linh vương$|\bnhân$|pháp sĩ|thần sư$|chủ hồn|phân hồn|"
    r"^khí linh$|^thánh thú$|^thánh nữ$|^thiên ma$|^ma thú|^yêu thú|^tu la")

DEATH = re.compile(r"\bchết\b|vẫn lạc|tử vong|bị giết|bị diệt|hồn phi phách tán|tan thành|thân tử|bỏ mạng|mất mạng")
NOT_DEATH = re.compile(r"giả chết|được cho là|tưởng|suýt|thoát chết|gần chết|nguyên thần còn|hồn còn|chưa chết|"
                       r"không chết|sống lại|kể lại|hồi tưởng|nhắc lại|\?")

# Tách cứng (audit B2 xác nhận hai người khác nhau trùng tên): tên -> chương mốc, mục từ chương đó trở đi là người khác.
SPLIT = {"chu nho": 1000, "phong nhạc": 800, "kim trưởng lão": 2400, "đa nhãn ma": 1580, "phong huynh": 2100,
         "hoa đạo hữu": 1600, "huyết ảnh": 2300, "lưu ly thú": 1500, "vương sư huynh": 500, "nho sinh": 800,
         "hắc bào nữ tử": 900, "cự mãng ba đầu": 1400, "lão ẩu": 1100, "hán tử khôi ngô": 200}


def norm(s):
    s = unicodedata.normalize("NFC", s or "").lower().strip()
    for a, b in [("hoá", "hóa"), ("thuỷ", "thủy"), ("nguỵ", "ngụy"), ("kì", "kỳ"), ("uý", "úy")]:
        s = s.replace(a, b)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[\"'“”‘’.,;:!?]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def is_generic(key, named=True):
    return (named is False) or bool(GENERIC.search(key)) or len(key) < 2


def batch_start(b):
    return int(b.split("-")[0])


PROFILE_FIELDS = ("description", "appearance", "personality", "origin", "age_note", "identity_hints")


def assign_stable_ids(chars):
    """Giữ id ổn định giữa các lần chạy: ghép nhân vật mới với id cũ (data/pha2/characters.json lần trước) theo số
    lượt nhắc (lô, tên) trùng nhiều nhất — gộp giữ id nhân vật chính, tách ra nhận id mới tiếp sau id lớn nhất.
    Không có file cũ thì đánh số theo thứ hạng như trước."""
    path = os.path.join(ROOT, "data/pha2/characters.json")
    old = []
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = json.load(f).get("characters", [])
    if not old:
        for k, c in enumerate(chars, 1):
            c["id"] = f"c{k:05d}"
        return
    owner = {}
    for oc in old:
        for m in oc.get("mentions", []):
            owner.setdefault((m["batch"], m["name"]), oc["id"])
    pairs = []
    for i, c in enumerate(chars):
        cnt = Counter(owner[(m["batch"], m["name"])] for m in c["mentions"] if (m["batch"], m["name"]) in owner)
        pairs += [(n, i, oid) for oid, n in cnt.items()]
    used_new, used_old = set(), set()
    for n, i, oid in sorted(pairs, key=lambda x: (-x[0], x[1], x[2])):
        if i in used_new or oid in used_old:
            continue
        chars[i]["id"] = oid
        used_new.add(i)
        used_old.add(oid)
    nxt = max(int(oc["id"][1:]) for oc in old) + 1
    for i, c in enumerate(chars):
        if i not in used_new:
            c["id"] = f"c{nxt:05d}"
            nxt += 1
    # id cũ không còn (nhân vật đã gộp) -> id nhận nhiều lượt nhắc của nó nhất; web chuyển hướng 301
    redir_path = os.path.join(ROOT, "data/pha2/char_redirects.json")
    redir = {}
    if os.path.exists(redir_path):
        with open(redir_path, encoding="utf-8") as f:
            redir = json.load(f).get("redirects", {})
    for oid in sorted({oc["id"] for oc in old} - used_old):
        best = max(((n, chars[i]["id"]) for n, i, o in pairs if o == oid), default=None)
        if best:
            redir[oid] = best[1]
    new_ids = {c["id"] for c in chars}
    redir = {k: v for k, v in redir.items() if k not in new_ids and v in new_ids}
    with open(redir_path, "w", encoding="utf-8") as f:
        json.dump({"_doc": "id nhân vật đã bị gộp -> id hiện tại (B3 assign_stable_ids)", "redirects": redir},
                  f, ensure_ascii=False, indent=1)
    print("id ổn định: giữ", len(used_new), "| id mới", len(chars) - len(used_new),
          "| id cũ không dùng", len({oc["id"] for oc in old} - used_old))


def main():
    with open(os.path.join(ROOT, "data/audit/overrides.json"), encoding="utf-8") as f:
        skip = set(int(s) for s in json.load(f)["skip_seq"])
    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
    ro = dict(con.execute("SELECT seq, read_order FROM chapters"))

    batches = sorted(glob.glob(os.path.join(ROOT, "data/extract/*.json")))
    order = {}
    mentions = []      # mỗi mục characters của mỗi lô
    deaths = defaultdict(list)
    for i, p in enumerate(sorted(batches, key=lambda p: batch_start(os.path.basename(p)))):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        b = d.get("batch") or os.path.basename(p)[:-5]
        order[b] = i
        for c in d.get("characters", []):
            fc = c.get("first_chapter")
            if fc in skip or fc not in ro:
                continue
            key = norm(c.get("name"))
            if not key:
                continue
            mentions.append({
                "batch": b, "bi": i, "name": c.get("name", "").strip(), "key": key,
                "generic": is_generic(key, c.get("named")), "first_chapter": fc, "ro": ro[fc],
                "aliases": [a for a in (c.get("aliases") or []) if isinstance(a, str) and a.strip()],
                "description": c.get("description", ""), "hints": c.get("identity_hints") or [],
                "gender": c.get("gender", ""), "race": c.get("race", ""),
                "profile": {k: c.get(k) for k in PROFILE_FIELDS}})
        for sc in d.get("state_changes", []):
            ch = sc.get("chapter")
            if sc.get("attribute") != "status" or ch in skip or ch not in ro or sc.get("kind") != "explicit":
                continue
            v = norm(sc.get("new_value"))
            if DEATH.search(v) and not NOT_DEATH.search(v + " " + norm(sc.get("note"))):
                deaths[norm(sc.get("entity"))].append(ro[ch])

    # --- quyết định duyệt (pntt-audit B3): data/audit/char_merges.json ---
    ov_path = os.path.join(ROOT, "data/audit/char_merges.json")
    decisions = []
    if os.path.exists(ov_path):
        with open(ov_path, encoding="utf-8") as f:
            decisions = [d for d in json.load(f).get("decisions", [])
                         if d.get("kind") in ("pseudonym", "same_person", "death_wrong")
                         or d.get("confidence") in ("high", "medium")]
    splits = dict(SPLIT)
    forbid = set()
    same_person = set()
    applied = Counter()
    for d in decisions:
        k = d.get("kind")
        if k == "pseudonym":
            nk, of = norm(d.get("name")), norm(d.get("of"))
            lo, hi = d.get("seq_from") or 0, d.get("seq_to") or 10 ** 6
            for m in mentions:
                if m["key"] == nk and lo <= m["first_chapter"] <= hi:
                    m["key"], m["generic"] = of, False
                    m["aliases"] = m["aliases"] + [d.get("name")]
                    applied["pseudonym_mention"] += 1
        elif k == "split_at" and d.get("from_seq"):
            splits[norm(d.get("name"))] = int(d["from_seq"])
            applied["split_at"] += 1
        elif k == "split":
            base = norm(d.get("from_character"))
            for n in d.get("names", []):
                forbid.add(frozenset((base, norm(n))))
            applied["split"] += 1
        elif k == "keep_separate":
            ns = [norm(n) for n in d.get("names", [])]
            for a in ns:
                for b in ns:
                    if a != b:
                        forbid.add(frozenset((a, b)))
            applied["keep_separate"] += 1
        elif k == "same_person":
            same_person.add(norm(d.get("name")))

    # --- R1 + R2: nhóm tên riêng, cắt chuỗi ---
    groups = {}          # gid -> dict
    gid_of = {}          # index mention -> gid
    by_key = defaultdict(list)
    for idx, m in enumerate(mentions):
        by_key[(m["key"], m["generic"])].append(idx)

    review = {"reappear_after_death": [], "alias_cooccur": [], "hard_split": []}
    keys_in_batch = defaultdict(set)
    for m in mentions:
        if not m["generic"]:
            keys_in_batch[m["key"]].add(m["batch"])
    next_id = [0]

    def new_group(key, generic, flags=()):
        next_id[0] += 1
        g = {"id": next_id[0], "key": key, "generic": generic, "mentions": [], "flags": set(flags)}
        groups[g["id"]] = g
        return g

    for (key, generic), idxs in by_key.items():
        idxs.sort(key=lambda i: (mentions[i]["ro"], mentions[i]["bi"]))
        if generic:
            g, last_bi = None, None
            for i in idxs:
                bi = mentions[i]["bi"]
                if g is None or bi - last_bi > 1:
                    g = new_group(key, True)
                g["mentions"].append(i)
                gid_of[i] = g["id"]
                last_bi = bi
            continue
        g = new_group(key, False)
        dlist = sorted(deaths.get(key, []))
        hard = splits.get(key)
        hard_ro = ro.get(hard) if hard else None
        if hard and hard_ro is None:
            hard_ro = min((r for s, r in ro.items() if s >= hard), default=None)
        for i in idxs:
            r = mentions[i]["ro"]
            if hard_ro and r >= hard_ro and "hard_split" not in g["flags"] and g["mentions"] and \
                    mentions[g["mentions"][0]]["ro"] < hard_ro:
                review["hard_split"].append({"key": key, "at_read_order": hard_ro})
                g = new_group(key, False, ["hard_split"])
            elif g["mentions"] and "reappear_after_death" not in g["flags"] and key not in same_person:
                first_r = mentions[g["mentions"][0]]["ro"]
                d_before = [d for d in dlist if first_r <= d < r - GAP]
                if d_before:
                    review["reappear_after_death"].append({"key": key, "death_read_order": d_before[-1],
                                                           "reappear_read_order": r, "batch": mentions[i]["batch"]})
                    g["flags"].add("reappear_after_death")
            g["mentions"].append(i)
            gid_of[i] = g["id"]

    # --- R3: alias tên riêng ---
    parent = {gid: gid for gid in groups}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    members = {gid: {groups[gid]["key"]} for gid in groups}

    proper_by_key = defaultdict(list)
    for gid, g in groups.items():
        if not g["generic"]:
            proper_by_key[g["key"]].append(gid)

    def nearest(gids, r):
        def dist(gid):
            rs = [mentions[i]["ro"] for i in groups[gid]["mentions"]]
            return 0 if min(rs) <= r <= max(rs) else min(abs(r - min(rs)), abs(r - max(rs)))
        return min(gids, key=dist)

    for gid, g in list(groups.items()):
        for i in g["mentions"]:
            m = mentions[i]
            for a in m["aliases"]:
                ak = norm(a)
                if not ak or ak == m["key"] or is_generic(ak) or ak not in proper_by_key:
                    continue
                other = nearest(proper_by_key[ak], m["ro"])
                ra, rb = find(gid), find(other)
                if ra == rb:
                    continue
                if any(frozenset((x, y)) in forbid for x in members[ra] for y in members[rb]):
                    continue
                if g["generic"]:
                    # cách gọi chung được truyện nói rõ là người có tên -> gộp vào người có tên
                    parent[ra] = rb
                    members[rb] |= members.pop(ra)
                    continue
                if any(frozenset((x, y)) in forbid for x in members[ra] for y in members[rb]):
                    continue
                clash = [(x, y) for x in members[ra] for y in members[rb] if keys_in_batch[x] & keys_in_batch[y]]
                if clash:
                    rec = {"a": g["key"], "b": ak, "clash": clash[0],
                           "same_batches": sorted(keys_in_batch[clash[0][0]] & keys_in_batch[clash[0][1]])[:5]}
                    if rec not in review["alias_cooccur"]:
                        review["alias_cooccur"].append(rec)
                    continue
                parent[ra] = rb
                members[rb] |= members.pop(ra)

    # --- gộp theo quyết định duyệt (ghi đè luật cùng lô) ---
    alias_gids = defaultdict(set)
    for gid, g in groups.items():
        for i in g["mentions"]:
            for a in mentions[i]["aliases"]:
                alias_gids[norm(a)].add(gid)

    def groups_for(key, seq_hint):
        gids = [gid for gid in groups if groups[gid]["key"] == key and gid in parent]
        if not gids and key in alias_gids:  # tên chỉ có trong aliases của nhóm khác
            return [find(g) for g in alias_gids[key]][:1] if len(alias_gids[key]) == 1 else \
                [nearest(list(alias_gids[key]), ro.get(seq_hint, seq_hint))] if seq_hint else []
        prop = [gid for gid in gids if not groups[gid]["generic"]]
        if prop:
            return [nearest(prop, ro.get(seq_hint, seq_hint))] if (key in splits and seq_hint) else prop
        if seq_hint:  # cách gọi chung: chỉ lấy nhóm gần seq được nêu
            r = ro.get(seq_hint, seq_hint)
            return [gid for gid in gids
                    if min(mentions[i]["ro"] for i in groups[gid]["mentions"]) - 50 <= r
                    <= max(mentions[i]["ro"] for i in groups[gid]["mentions"]) + 50]
        return []

    unmatched = []
    for d in decisions:
        if d.get("kind") != "merge":
            continue
        mm = re.search(r"seq\s*(\d+)", d.get("evidence") or "")
        hint = int(mm.group(1)) if mm else None
        gids = [g for n in d.get("names", []) for g in groups_for(norm(n), hint)]
        missing = [n for n in d.get("names", []) if not groups_for(norm(n), hint)]
        if missing:
            unmatched.append({"names": d.get("names"), "missing": missing})
        roots = {find(g) for g in gids}
        if len(roots) < 2:
            continue
        roots = list(roots)
        for r2 in roots[1:]:
            ra, rb = find(r2), find(roots[0])
            if ra != rb:
                parent[ra] = rb
                members[rb] |= members.pop(ra)
        applied["merge"] += 1
    review["override_unmatched"] = unmatched
    if decisions:
        print("áp dụng quyết định duyệt:", dict(applied), "| tên không khớp:", len(unmatched))

    # --- gom kết quả ---
    comps = defaultdict(list)
    for gid in groups:
        comps[find(gid)].append(gid)

    chars = []
    profiles = []      # song song với chars, chỉ ghi DB
    for root, gids in comps.items():
        idxs = [i for gid in gids for i in groups[gid]["mentions"]]
        ms = [mentions[i] for i in idxs]
        names = Counter(m["name"] for m in ms if not m["generic"]) or Counter(m["name"] for m in ms)
        alias = Counter(a for m in ms for a in m["aliases"])
        flags = set().union(*(groups[g]["flags"] for g in gids))
        generic = all(groups[g]["generic"] for g in gids)
        if generic:
            flags.add("generic")
        chars.append({
            "name": names.most_common(1)[0][0],
            "names": sorted(set(m["name"] for m in ms)),
            "aliases": [a for a, _ in alias.most_common(20)],
            "first_ro": min(m["ro"] for m in ms), "last_ro": max(m["ro"] for m in ms),
            "n_batches": len({m["batch"] for m in ms}), "n_mentions": len(ms),
            "gender": Counter(m["gender"] for m in ms if m["gender"]).most_common(1)[0][0] if any(m["gender"] for m in ms) else "",
            "race": Counter(m["race"] for m in ms if m["race"]).most_common(1)[0][0] if any(m["race"] for m in ms) else "",
            "flags": sorted(flags),
            # mốc lộ TỪNG tên gọi (G-071): lần đầu tên đó là tên mục hoặc alias trong một lô
            "name_ro": {n: min(m["ro"] for m in ms if m["name"] == n or n in m["aliases"])
                        for n in set(m["name"] for m in ms) | {a for a, _ in alias.most_common(20)}},
            "mentions": [{"batch": m["batch"], "name": m["name"], "first_chapter": m["first_chapter"]} for m in ms],
        })
        profiles.append(sorted(ms, key=lambda m: (m["ro"], m["batch"])))
    order_idx = sorted(range(len(chars)), key=lambda i: (-chars[i]["n_batches"], chars[i]["first_ro"]))
    chars = [chars[i] for i in order_idx]
    profiles = [profiles[i] for i in order_idx]
    assign_stable_ids(chars)

    os.makedirs(os.path.join(ROOT, "data/pha2"), exist_ok=True)
    with open(os.path.join(ROOT, "data/pha2/characters.json"), "w", encoding="utf-8") as f:
        json.dump({"_doc": "B3 lớp tự động. Xem tools/pha2_b3_characters.py.", "count": len(chars), "characters": chars},
                  f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "data/pha2/b3_review.json"), "w", encoding="utf-8") as f:
        json.dump(review, f, ensure_ascii=False, indent=1)

    con.executescript("""
    DROP TABLE IF EXISTS character_profiles;
    DROP TABLE IF EXISTS character_mentions; DROP TABLE IF EXISTS character_names; DROP TABLE IF EXISTS characters;
    CREATE TABLE characters(id TEXT PRIMARY KEY, name TEXT, first_ro INTEGER, last_ro INTEGER, n_batches INTEGER,
      n_mentions INTEGER, gender TEXT, race TEXT, flags TEXT);
    CREATE TABLE character_names(char_id TEXT REFERENCES characters(id), name TEXT, key TEXT, kind TEXT,
      first_ro INTEGER);
    CREATE INDEX character_names_key ON character_names(key);
    CREATE TABLE character_mentions(char_id TEXT REFERENCES characters(id), batch TEXT, name TEXT, first_chapter INTEGER);
    CREATE INDEX character_mentions_batch ON character_mentions(batch, name);
    CREATE TABLE character_profiles(char_id TEXT REFERENCES characters(id), batch TEXT, name TEXT, ro INTEGER,
      description TEXT, appearance TEXT, personality TEXT, origin TEXT, age_note TEXT, identity_hints TEXT);
    CREATE INDEX character_profiles_char ON character_profiles(char_id, ro);
    """)
    n_prof = 0
    for c in chars:
        con.execute("INSERT INTO characters VALUES(?,?,?,?,?,?,?,?,?)", (c["id"], c["name"], c["first_ro"], c["last_ro"],
                    c["n_batches"], c["n_mentions"], c["gender"], c["race"], ",".join(c["flags"])))
        nro = c.pop("name_ro")
        rows = [(c["id"], n, norm(n), "name", nro[n]) for n in c["names"]] + \
               [(c["id"], a, norm(a), "alias", nro[a]) for a in c["aliases"]]
        con.executemany("INSERT INTO character_names VALUES(?,?,?,?,?)", rows)
        con.executemany("INSERT INTO character_mentions VALUES(?,?,?,?)",
                        [(c["id"], m["batch"], m["name"], m["first_chapter"]) for m in c["mentions"]])
    for c, ms in zip(chars, profiles):
        for m in ms:
            pf = m["profile"]
            txt = lambda k: (pf.get(k) or "").strip() if isinstance(pf.get(k), str) else ""
            hints = [h.strip() for h in (pf.get("identity_hints") or []) if isinstance(h, str) and h.strip()]
            vals = (txt("description"), txt("appearance"), txt("personality"), txt("origin"), txt("age_note"))
            if not any(vals) and not hints:
                continue
            con.execute("INSERT INTO character_profiles VALUES(?,?,?,?,?,?,?,?,?,?)",
                        (c["id"], m["batch"], m["name"], m["ro"], *vals,
                         json.dumps(hints, ensure_ascii=False) if hints else None))
            n_prof += 1
    con.commit()
    print(f"character_profiles: {n_prof} dòng")

    gen = [c for c in chars if "generic" in c["flags"]]
    prop = [c for c in chars if "generic" not in c["flags"]]
    print(f"mục vào: {len(mentions)}; nhân vật ra: {len(chars)} (tên riêng {len(prop)}, cách gọi chung {len(gen)})")
    print(f"tên riêng ở >=2 lô: {sum(1 for c in prop if c['n_batches'] > 1)}; cách gọi chung gộp qua lô liền kề: "
          f"{sum(1 for c in gen if c['n_batches'] > 1)}")
    print(f"review: xuất hiện lại sau khi chết {len(review['reappear_after_death'])}, tách cứng {len(review['hard_split'])}, "
          f"alias không gộp vì cùng lô {len(review['alias_cooccur'])}")
    print("top:", [(c["name"], c["n_batches"], len(c["names"])) for c in chars[:15]])
    multi = [{"id": c["id"], "name": c["name"], "names": c["names"]} for c in chars
             if "generic" not in c["flags"] and len({norm(n) for n in c["names"]}) >= 4]
    review["multi_name"] = multi
    with open(os.path.join(ROOT, "data/pha2/b3_review.json"), "w", encoding="utf-8") as f:
        json.dump(review, f, ensure_ascii=False, indent=1)
    print(f"gộp >=4 tên khác nhau: {len(multi)}")
    print("alias không gộp (mẫu):", [(r["a"], r["b"]) for r in review["alias_cooccur"][:40]])
    big = [c for c in chars if len(c["names"]) >= 4 and "generic" not in c["flags"]]
    print("nhân vật gộp nhiều tên (mẫu):", [(c["name"], c["names"][:8]) for c in big[:25]])


if __name__ == "__main__":
    main()
