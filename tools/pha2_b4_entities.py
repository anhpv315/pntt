"""Pha 2 - B4: hợp nhất địa danh, thế lực, vật phẩm, công pháp, sinh vật.

- Gộp theo tên chuẩn hoá (norm). Vật phẩm/sinh vật tên chung (linh thạch, túi trữ vật, yêu thú…) gắn
  cờ 'generic': là một LOẠI, không phải một vật cụ thể (không dựng chuỗi đổi chủ cho nó).
- Địa danh: parent theo đa số phiếu (chỉ nhận parent là địa danh đã biết), cắt vòng lặp; world =
  tổ tiên thuộc danh sách giới.
- Sinh vật trùng tên nhân vật (B3) gắn cờ 'also_character'.
- Ghép/tách bổ sung: data/audit/entity_merges.json (tuỳ chọn): {"merge":[{"etype","names":[...]}],
  "generic":[{"etype","names":[...]}]} (generic: tên mô tả chung gom nhiều vật khác nhau).

ID ổn định: dùng lại id của DB hiện có; id bị gộp ghi vào data/pha2/ent_redirects.json.

Đầu ra: data/pha2/entities.json; DB: entities, entity_names, entity_mentions.
"""
import glob
import json
import os
import re
import sqlite3
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {"locations": "location", "factions": "faction", "items": "item", "techniques": "technique",
         "creatures": "creature"}
WORLDS = {"nhân giới": "Nhân giới", "linh giới": "Linh giới", "ma giới": "Ma giới", "tiên giới": "Tiên giới",
          "minh giới": "Minh giới", "linh giới (nhân tộc)": "Linh giới", "thiên ngoại": "Thiên ngoại"}
GENERIC_ITEM = re.compile(
    r"^((hạ|trung|thượng|cực|cao|đê|trung giai|cao giai|đê giai)\s?(phẩm |giai )?linh thạch|linh thạch|tiên ngọc|ma thạch|"
    r"(túi|vòng|vòng tay|nhẫn|giới chỉ|thủ trạc|trạc|đại|bao) trữ vật|trữ vật (túi|đại|giới chỉ|thủ trạc|trạc|vòng|nhẫn|hoàn)|"
    r"linh thú (đại|túi|hoàn)|ngọc giản|truyền âm phù|truyền tống phù|phù lục|đan dược|linh dược|pháp khí|pháp bảo|"
    r"phi kiếm|yêu đan|nội đan|tinh thạch|linh tửu|lệnh bài|trận kỳ|trận bàn|bình ngọc|hộp ngọc|ngọc hạp|ngọc bình|"
    r"túi da|lò luyện đan|đan lô|phi xa|thú xa|linh mễ|linh quả|linh dịch|phù bảo|cấm chế phù|hỏa cầu phù|kim cương phù)$")
GENERIC_CREATURE = re.compile(r"^(yêu thú|linh thú|linh trùng|ma thú|hải thú|yêu cầm|độc trùng|khôi lỗi|ma vật|quỷ vật|"
                              r"thi trùng|cổ trùng|yêu xà|cự xà|cự mãng|độc xà|yêu lang)$")


def norm(s):
    s = unicodedata.normalize("NFC", s or "").lower().strip()
    for a, b in [("hoá", "hóa"), ("thuỷ", "thủy"), ("nguỵ", "ngụy"), ("kì", "kỳ"), ("uý", "úy")]:
        s = s.replace(a, b)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[\"'“”‘’.,;:!?]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def main():
    with open(os.path.join(ROOT, "data/audit/overrides.json"), encoding="utf-8") as f:
        skip = set(int(s) for s in json.load(f)["skip_seq"])
    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
    ro = dict(con.execute("SELECT seq, read_order FROM chapters"))
    char_keys = {r[0] for r in con.execute("SELECT key FROM character_names WHERE kind='name'")}

    extra = defaultdict(dict)  # etype -> key -> canonical key
    gen_extra = set()  # (etype, key): tên mô tả chung gom nhiều vật khác nhau -> cờ generic
    ep = os.path.join(ROOT, "data/audit/entity_merges.json")
    if os.path.exists(ep):
        with open(ep, encoding="utf-8") as f:
            em = json.load(f)
            for m in em.get("merge", []):
                ks = [norm(n) for n in m["names"]]
                for k in ks[1:]:
                    extra[m["etype"]][k] = ks[0]
            for m in em.get("generic", []):
                for n in m["names"]:
                    gen_extra.add((m["etype"], norm(n)))

    ents = {}  # (etype, key) -> agg
    for p in glob.glob(os.path.join(ROOT, "data/extract/*.json")):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        b = d.get("batch") or os.path.basename(p)[:-5]
        for src, et in KINDS.items():
            for e in d.get(src, []):
                fc = e.get("first_chapter")
                if fc in skip or fc not in ro:
                    continue
                key = norm(e.get("name"))
                if not key:
                    continue
                key = extra[et].get(key, key)
                a = ents.setdefault((et, key), {"etype": et, "key": key, "names": Counter(), "types": Counter(),
                                                "parents": Counter(), "desc": [], "ro": [], "batches": set(),
                                                "mentions": [], "extra": Counter()})
                a["names"][e.get("name", "").strip()] += 1
                if e.get("type"):
                    a["types"][norm(e["type"])] += 1
                if et == "location" and e.get("parent"):
                    a["parents"][norm(e["parent"])] += 1
                txt = e.get("description") or e.get("effects") or e.get("abilities") or ""
                if txt:
                    a["desc"].append((ro[fc], txt))
                for f2 in ("grade", "levels", "leader", "owner"):
                    if e.get(f2):
                        a["extra"][f"{f2}:{e[f2]}"] += 1
                        xr = a.setdefault("extra_ro", {})
                        xr[f"{f2}:{e[f2]}"] = min(xr.get(f"{f2}:{e[f2]}", ro[fc]), ro[fc])
                a["ro"].append(ro[fc])
                a["batches"].add(b)
                a["mentions"].append((b, e.get("name", "").strip(), fc))

    # parent địa danh
    loc_keys = {k for (et, k) in ents if et == "location"}
    parent = {}
    for (et, k), a in ents.items():
        if et != "location":
            continue
        for pk, _ in a["parents"].most_common():
            if pk in loc_keys and pk != k:
                parent[k] = pk
                break
    cut = 0
    for k in list(parent):  # cắt vòng
        seen, x = set(), k
        while x in parent:
            if x in seen:
                parent.pop(k, None)
                cut += 1
                break
            seen.add(x)
            x = parent[x]

    def world_of(k):
        x, hops = k, 0
        while x and hops < 20:
            if x in WORLDS:
                return WORLDS[x]
            x = parent.get(x)
            hops += 1
        return ""

    out = []
    for (et, k), a in ents.items():
        flags = []
        if et == "item" and GENERIC_ITEM.search(k):
            flags.append("generic")
        if et == "creature" and GENERIC_CREATURE.search(k):
            flags.append("generic")
        if (et, k) in gen_extra and "generic" not in flags:
            flags.append("generic")
        if et == "creature" and k in char_keys:
            flags.append("also_character")
        if et == "location" and k in WORLDS:
            flags.append("world")
        desc = sorted(a["desc"])
        out.append({"etype": et, "key": k, "name": a["names"].most_common(1)[0][0],
                    "names": sorted(a["names"]), "type": a["types"].most_common(1)[0][0] if a["types"] else "",
                    "parent_key": parent.get(k, "") if et == "location" else "",
                    "world": world_of(k) if et == "location" else "",
                    "first_ro": min(a["ro"]), "last_ro": max(a["ro"]), "n_batches": len(a["batches"]),
                    "flags": flags, "description": desc[0][1][:400] if desc else "",
                    "extra": [x for x, _ in a["extra"].most_common(5)],
                    "extra_ro": {x: a.get("extra_ro", {}).get(x) for x, _ in a["extra"].most_common(5)},
                    "mentions": [{"batch": b, "name": n, "first_chapter": fc} for b, n, fc in a["mentions"]]})
    pref = {"location": "l", "faction": "f", "item": "i", "technique": "t", "creature": "x"}
    out.sort(key=lambda e: (e["etype"], -e["n_batches"], e["first_ro"]))
    # ID ổn định: dùng lại id của lần chạy trước (URL web, appearances, kết quả subagent đều trỏ theo id).
    # Thực thể gộp nhiều thực thể cũ -> lấy id của thực thể cũ có n_batches lớn nhất; thực thể mới -> số kế tiếp.
    old_id, old_nb = {}, {}
    try:
        oc = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
        for eid, nb in oc.execute("select id, n_batches from entities"):
            old_nb[eid] = nb or 0
        for eid, et, key in oc.execute("select entity_id, etype, key from entity_names"):
            old_id.setdefault((et, key), set()).add(eid)
        oc.close()
    except sqlite3.Error:
        pass
    rp = os.path.join(ROOT, "data/pha2/ent_redirects.json")
    redirects = json.load(open(rp, encoding="utf-8"))["redirects"] if os.path.exists(rp) else {}
    used, cnt = set(), Counter()
    nxt = Counter()
    for eid in old_nb:
        nxt[eid[0]] = max(nxt[eid[0]], int(eid[1:]))
    for e in out:
        cand = set()
        for n in [e["key"]] + [norm(x) for x in e["names"]]:
            cand |= old_id.get((e["etype"], n), set())
        cand = sorted(cand - used, key=lambda i: (-old_nb.get(i, 0), i))
        cnt[e["etype"]] += 1
        if cand:
            e["id"] = cand[0]
            for o in cand[1:]:              # id cũ bị gộp vào -> web chuyển hướng 301 (B9 nạp ent_redirect)
                redirects[o] = cand[0]
        else:
            p = pref[e["etype"]]
            nxt[p] += 1
            e["id"] = f"{p}{nxt[p]:05d}"
        used.add(e["id"])
    live = {e["id"] for e in out}
    redirects = {o: n for o, n in redirects.items() if o not in live}
    for o in list(redirects):               # rút gọn chuỗi a->b->c thành a->c
        seen = set()
        while redirects[o] in redirects and redirects[o] not in seen:
            seen.add(redirects[o])
            redirects[o] = redirects[redirects[o]]
    with open(rp, "w", encoding="utf-8") as f:
        json.dump({"_doc": "id thực thể đã bị gộp -> id hiện tại (B4, id ổn định)", "redirects": redirects},
                  f, ensure_ascii=False, indent=1)
    idk = {(e["etype"], e["key"]): e["id"] for e in out}
    for e in out:
        e["parent_id"] = idk.get(("location", e["parent_key"]), "") if e["parent_key"] else ""

    with open(os.path.join(ROOT, "data/pha2/entities.json"), "w", encoding="utf-8") as f:
        json.dump({"_doc": "B4. Xem tools/pha2_b4_entities.py.", "counts": dict(cnt), "entities": out},
                  f, ensure_ascii=False, indent=1)

    con.executescript("""
    DROP TABLE IF EXISTS entity_mentions; DROP TABLE IF EXISTS entity_names; DROP TABLE IF EXISTS entities;
    CREATE TABLE entities(id TEXT PRIMARY KEY, etype TEXT, name TEXT, type TEXT, parent_id TEXT, world TEXT,
      first_ro INTEGER, last_ro INTEGER, n_batches INTEGER, flags TEXT, description TEXT, extra TEXT,
      extra_ro TEXT);
    CREATE INDEX entities_etype ON entities(etype);
    CREATE TABLE entity_names(entity_id TEXT REFERENCES entities(id), etype TEXT, name TEXT, key TEXT);
    CREATE INDEX entity_names_key ON entity_names(etype, key);
    CREATE TABLE entity_mentions(entity_id TEXT REFERENCES entities(id), batch TEXT, name TEXT, first_chapter INTEGER);
    """)
    for e in out:
        con.execute("INSERT INTO entities VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            e["id"], e["etype"], e["name"], e["type"], e["parent_id"], e["world"], e["first_ro"], e["last_ro"],
            e["n_batches"], ",".join(e["flags"]), e["description"], "|".join(e["extra"]),
            json.dumps(e["extra_ro"], ensure_ascii=False)))
        con.executemany("INSERT INTO entity_names VALUES(?,?,?,?)",
                        [(e["id"], e["etype"], n, norm(n)) for n in e["names"]])
        con.executemany("INSERT INTO entity_mentions VALUES(?,?,?,?)",
                        [(e["id"], m["batch"], m["name"], m["first_chapter"]) for m in e["mentions"]])
    con.commit()

    print("thực thể:", dict(cnt))
    print("generic:", Counter(e["etype"] for e in out if "generic" in e["flags"]),
          "| sinh vật trùng tên nhân vật:", sum(1 for e in out if "also_character" in e["flags"]))
    locs = [e for e in out if e["etype"] == "location"]
    print(f"địa danh có parent: {sum(1 for e in locs if e['parent_id'])}/{len(locs)}, cắt vòng {cut}, "
          f"biết giới: {sum(1 for e in locs if e['world'])}", Counter(e["world"] for e in locs if e["world"]))
    for et in pref:
        top = [(e["name"], e["n_batches"]) for e in out if e["etype"] == et][:8]
        print(et, top)


if __name__ == "__main__":
    main()
