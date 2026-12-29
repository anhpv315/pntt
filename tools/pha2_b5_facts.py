"""Pha 2 - B5: nạp quan hệ, sự kiện, state_changes, mạch truyện, khái niệm, tóm tắt chương.

Chạy sau B3 (characters) và B4 (entities). Bỏ mọi mục có chương trong skip_seq.
Nối tên -> id: ưu tiên (batch, tên) trong character_mentions/entity_mentions; sau đó theo tên chuẩn hoá,
chọn thực thể có khoảng xuất hiện gần chương nhất.
Sự kiện: nối các phần bị cắt ở ranh giới lô theo data/audit/links.json (high; medium khi chương liền kề).
Quan hệ: gom 4 nhóm cho visualization: su (sư môn), than (thân tình), dong (đồng minh), thu (kẻ thù);
ngoài ra member, owner, other.
"""
import glob
import json
import os
import re
import sqlite3
import unicodedata
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REL_GROUP = {"sư phụ": "su", "đệ tử": "su", "huynh đệ": "su", "đạo lữ": "than", "cha mẹ": "than", "con": "than",
             "kẻ thù": "thu", "đồng minh": "dong", "thành viên": "member", "chủ sở hữu": "owner"}
ETYPE_TABLE = {"character": "character", "creature": "creature", "item": "item", "faction": "faction",
               "location": "location"}


def as_list(v):
    """Vài lô ghi consequences là chuỗi "a|b" thay vì list."""
    return [t.strip() for t in v.split('|') if t.strip()] if isinstance(v, str) else v or []


def clamp(e, skip):
    """Chương kết thúc rơi vào skip_seq (vd khối trùng 1808-1870, G-036) -> lùi về seq hợp lệ gần nhất."""
    while e is not None and e in skip:
        e -= 1
    return e


def norm(s):
    s = unicodedata.normalize("NFC", s or "").lower().strip()
    for a, b in [("hoá", "hóa"), ("thuỷ", "thủy"), ("nguỵ", "ngụy"), ("kì", "kỳ"), ("uý", "úy")]:
        s = s.replace(a, b)
    s = re.sub(r"\(.*?\)", "", s)
    s = re.sub(r"[\"'“”‘’.,;:!?]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def rel_group(r):
    r = norm(r)
    for k, v in REL_GROUP.items():
        if k in r:
            return v
    if re.search(r"thù|địch|đối thủ|truy sát", r):
        return "thu"
    if re.search(r"bằng hữu|bạn|hợp tác|minh hữu|giúp", r):
        return "dong"
    if re.search(r"vợ|chồng|phu thê|tình|huynh muội|tỷ muội|ca ca|muội muội|cháu|ông|bà|thân", r):
        return "than"
    if re.search(r"sư|đồ|môn hạ|truyền", r):
        return "su"
    return "other"


class Linker:
    def __init__(self, con, ro):
        self.ro = ro
        self.by_bn = {}
        self.by_key = defaultdict(list)  # key -> [(id, kind, first_ro, last_ro)]
        for cid, b, n in con.execute("SELECT char_id, batch, name FROM character_mentions"):
            self.by_bn[(b, norm(n), "character")] = cid
        span = {r[0]: (r[1], r[2]) for r in con.execute("SELECT id, first_ro, last_ro FROM characters")}
        for cid, k in con.execute("SELECT char_id, key FROM character_names"):
            self.by_key[k].append((cid, "character") + span[cid])
        espan = {r[0]: (r[1], r[2], r[3]) for r in con.execute("SELECT id, etype, first_ro, last_ro FROM entities")}
        for eid, b, n in con.execute("SELECT entity_id, batch, name FROM entity_mentions"):
            self.by_bn[(b, norm(n), espan[eid][0])] = eid
        for eid, et, k in con.execute("SELECT entity_id, etype, key FROM entity_names"):
            self.by_key[k].append((eid, et) + espan[eid][1:])
        self.stats = Counter()

    def link(self, name, batch, seq, prefer=None):
        k = norm(name)
        if not k:
            return None
        kinds = [prefer] if prefer else ["character", "creature", "item", "technique", "faction", "location"]
        for kd in kinds:
            hit = self.by_bn.get((batch, k, kd))
            if hit:
                self.stats["batch"] += 1
                return hit
        cands = [c for c in self.by_key.get(k, []) if not prefer or c[1] == prefer] or self.by_key.get(k, [])
        if not cands:
            self.stats["none"] += 1
            return None
        r = self.ro.get(seq, seq or 0)
        best = min(cands, key=lambda c: 0 if c[2] <= r <= c[3] else min(abs(r - c[2]), abs(r - c[3])))
        self.stats["key"] += 1
        return best[0]


FIXES = []


def apply_fixes(scs, batch):
    """Áp data/audit/owner_fixes.json lên danh sách state_changes của một lô (set/drop/replace/insert)."""
    out = []
    for f in FIXES:
        if f["op"] == "insert" and f["batch"] == batch:
            FIXES_USED.add(id(f))
            out.extend({"entity": f["entity"], "entity_type": "item", "attribute": "owner", "chapter": f["seq"], **r}
                       for r in f["records"])
    for sc in scs:
        hit = [f for f in FIXES if f["op"] != "insert" and norm(f["entity"]) == norm(sc.get("entity") or "") and f["seq"] == sc.get("chapter")
               and unicodedata.normalize("NFC", f["new_contains"]).lower() in unicodedata.normalize("NFC", sc.get("new_value") or "").lower() and sc.get("attribute") == f.get("attribute", "owner")]
        if not hit:
            out.append(sc)
            continue
        f = hit[0]
        FIXES_USED.add(id(f))
        if f["op"] == "set":
            out.append({**sc, **f["fields"]})
        elif f["op"] == "replace":
            out.extend({**sc, **r} for r in f["records"])
    return out


FIXES_USED = set()


def main():
    with open(os.path.join(ROOT, "data/audit/overrides.json"), encoding="utf-8") as f:
        skip = set(int(s) for s in json.load(f)["skip_seq"])
    fp = os.path.join(ROOT, "data/audit/owner_fixes.json")
    if os.path.exists(fp):
        with open(fp, encoding="utf-8") as f:
            FIXES[:] = [{"new_contains": "", **x} for x in json.load(f)["fixes"]]
    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
    ro = dict(con.execute("SELECT seq, read_order FROM chapters"))
    alias = {r[0]: r[1:] for r in con.execute("SELECT raw, realm_id, stage_rank, reliable FROM realm_alias")}
    L = Linker(con, ro)

    con.executescript("""
    DROP TABLE IF EXISTS relations; DROP TABLE IF EXISTS event_participants; DROP TABLE IF EXISTS events;
    DROP TABLE IF EXISTS state_changes; DROP TABLE IF EXISTS plot_threads; DROP TABLE IF EXISTS concepts;
    DROP TABLE IF EXISTS chapter_summaries;
    CREATE TABLE chapter_summaries(seq INTEGER PRIMARY KEY, read_order INTEGER, batch TEXT, summary TEXT,
      key_points TEXT, time_marker TEXT);
    CREATE TABLE relations(id INTEGER PRIMARY KEY, batch TEXT, source TEXT, source_id TEXT, relation TEXT,
      rel_group TEXT, target TEXT, target_id TEXT, start_seq INTEGER, end_seq INTEGER, start_ro INTEGER,
      end_ro INTEGER, note TEXT, quote TEXT, kind TEXT);
    CREATE INDEX relations_src ON relations(source_id); CREATE INDEX relations_tgt ON relations(target_id);
    CREATE TABLE events(id INTEGER PRIMARY KEY, batch TEXT, name TEXT, type TEXT, start_seq INTEGER,
      end_seq INTEGER, start_ro INTEGER, end_ro INTEGER, location TEXT, location_id TEXT, cause TEXT,
      outcome TEXT, consequences TEXT, winner TEXT, methods TEXT, time_marker TEXT, kind TEXT, group_id INTEGER);
    CREATE INDEX events_ro ON events(start_ro); CREATE INDEX events_group ON events(group_id);
    CREATE TABLE event_participants(event_id INTEGER REFERENCES events(id), name TEXT, ref_id TEXT, role TEXT);
    CREATE INDEX event_participants_ref ON event_participants(ref_id);
    CREATE INDEX web_ep_event ON event_participants(event_id, ref_id);
    CREATE TABLE state_changes(id INTEGER PRIMARY KEY, batch TEXT, entity TEXT, entity_type TEXT, entity_id TEXT,
      attribute TEXT, old_value TEXT, new_value TEXT, seq INTEGER, ro INTEGER, note TEXT, quote TEXT, kind TEXT,
      realm_id TEXT, stage_rank INTEGER, reliable INTEGER, value_id TEXT, audit TEXT);
    CREATE INDEX state_changes_ent ON state_changes(entity_id, ro);
    CREATE TABLE plot_threads(id INTEGER PRIMARY KEY, batch TEXT, title TEXT, type TEXT, description TEXT,
      opened_seq INTEGER, opened_ro INTEGER, resolved_seq INTEGER, resolved_ro INTEGER, resolution TEXT, status TEXT);
    CREATE TABLE concepts(id INTEGER PRIMARY KEY, batch TEXT, term TEXT, category TEXT, definition TEXT,
      first_seq INTEGER, first_ro INTEGER);
    """)

    ev_key = {}  # (batch, norm(name)) -> event id
    n = Counter()
    for p in sorted(glob.glob(os.path.join(ROOT, "data/extract/*.json"))):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        b = d.get("batch") or os.path.basename(p)[:-5]
        lo, _, hi = b.partition("-")
        if lo.isdigit() and hi.isdigit() and all(x in skip for x in range(int(lo), int(hi) + 1)):
            n["batch_skipped"] += 1  # lô nằm trọn trong skip_seq: bỏ cả mục không ghi chương (G-036)
            continue
        for c in d.get("chapters", []):
            s = c.get("seq")
            if s in ro and s not in skip:
                con.execute("INSERT OR REPLACE INTO chapter_summaries VALUES(?,?,?,?,?,?)", (
                    s, ro[s], b, c.get("summary", ""), json.dumps(c.get("key_points") or [], ensure_ascii=False),
                    c.get("time_marker", "")))
                n["summaries"] += 1
        for r in d.get("relations", []):
            s = r.get("start_chapter")
            if s in skip:
                continue
            e = clamp(r.get("end_chapter"), skip)
            con.execute("INSERT INTO relations(batch,source,source_id,relation,rel_group,target,target_id,start_seq,"
                        "end_seq,start_ro,end_ro,note,quote,kind) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                            b, r.get("source"), L.link(r.get("source"), b, s), r.get("relation"),
                            rel_group(r.get("relation")), r.get("target"), L.link(r.get("target"), b, s), s, e,
                            ro.get(s), ro.get(e) if e else None, r.get("note"), r.get("quote"), r.get("kind")))
            n["relations"] += 1
        for ev in d.get("events", []):
            s, e = ev.get("chapter_start"), ev.get("chapter_end") or ev.get("chapter_start")
            if s in skip:
                continue
            e = clamp(e, skip)
            cur = con.execute(
                "INSERT INTO events(batch,name,type,start_seq,end_seq,start_ro,end_ro,location,location_id,cause,outcome,"
                "consequences,winner,methods,time_marker,kind) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                    b, ev.get("name"), ev.get("type"), s, e, ro.get(s), ro.get(e), ev.get("location"),
                    L.link(ev.get("location"), b, s, "location") if ev.get("location") else None, ev.get("cause"),
                    ev.get("outcome"), json.dumps(as_list(ev.get("consequences")), ensure_ascii=False), ev.get("winner"),
                    ev.get("methods"), ev.get("time_marker"), ev.get("kind")))
            eid = cur.lastrowid
            ev_key[(b, norm(ev.get("name")))] = eid
            for pt in ev.get("participants") or []:
                if isinstance(pt, dict) and pt.get("name"):
                    con.execute("INSERT INTO event_participants VALUES(?,?,?,?)",
                                (eid, pt["name"], L.link(pt["name"], b, s), pt.get("role")))
            n["events"] += 1
        for sc in apply_fixes(d.get("state_changes", []), b):
            s = sc.get("chapter")
            if s in skip or s not in ro:
                continue
            et = sc.get("entity_type") or ""
            realm = (None, None, None)
            if sc.get("attribute") == "cultivation":
                realm = alias.get((sc.get("new_value") or "").strip(), (None, None, None))
            value_id = None
            if sc.get("attribute") == "owner" and sc.get("new_value"):
                value_id = L.link(sc["new_value"], b, s)
            elif sc.get("attribute") in ("location", "affiliation") and sc.get("new_value"):
                value_id = L.link(sc["new_value"], b, s, "location" if sc["attribute"] == "location" else "faction")
            con.execute("INSERT INTO state_changes(batch,entity,entity_type,entity_id,attribute,old_value,new_value,seq,"
                        "ro,note,quote,kind,realm_id,stage_rank,reliable,value_id) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                            b, sc.get("entity"), et, L.link(sc.get("entity"), b, s, ETYPE_TABLE.get(et)),
                            sc.get("attribute"), sc.get("old_value"), sc.get("new_value"), s, ro[s], sc.get("note"),
                            sc.get("quote"), sc.get("kind"), realm[0], realm[1], realm[2], value_id))
            n["state_changes"] += 1
        for t in d.get("plot_threads", []):
            s, rs = t.get("opened_chapter"), t.get("resolved_chapter")
            if s in skip:
                continue
            con.execute("INSERT INTO plot_threads(batch,title,type,description,opened_seq,opened_ro,resolved_seq,"
                        "resolved_ro,resolution,status) VALUES(?,?,?,?,?,?,?,?,?,?)", (
                            b, t.get("title"), t.get("type"), t.get("description"), s, ro.get(s), rs,
                            ro.get(rs) if rs else None, t.get("resolution"), t.get("status")))
            n["plot_threads"] += 1
        for c in d.get("concepts", []):
            s = c.get("first_chapter")
            if s in skip:
                continue
            con.execute("INSERT INTO concepts(batch,term,category,definition,first_seq,first_ro) VALUES(?,?,?,?,?,?)",
                        (b, c.get("term"), c.get("category"), c.get("definition"), s, ro.get(s)))
            n["concepts"] += 1

    # nối sự kiện qua ranh giới lô
    with open(os.path.join(ROOT, "data/audit/links.json"), encoding="utf-8") as f:
        links = json.load(f)
    parent = {}

    def find(x):
        while parent.get(x, x) != x:
            x = parent[x]
        return x

    joined = Counter()
    for pr in links.get("pairs", []) + links.get("inserted_links", []):
        a_b = pr.get("a") or (pr.get("context_batches") or [None])[0]
        b_b = pr.get("b") or pr.get("batch")
        for m in pr.get("merges") or []:
            ia = ev_key.get((a_b, norm(m.get("ev_a"))))
            ib = ev_key.get((b_b, norm(m.get("ev_b"))))
            if not ia or not ib:
                joined["not_found"] += 1
                continue
            conf = m.get("confidence")
            if conf == "medium":
                ea = con.execute("SELECT end_ro FROM events WHERE id=?", (ia,)).fetchone()[0] or 0
                sb = con.execute("SELECT start_ro FROM events WHERE id=?", (ib,)).fetchone()[0] or 0
                if abs(sb - ea) > 2:
                    joined["medium_rejected"] += 1
                    continue
            elif conf != "high":
                joined["low_skipped"] += 1
                continue
            parent[find(ib)] = find(ia)
            joined[conf] += 1
    for (eid,) in con.execute("SELECT id FROM events").fetchall():
        con.execute("UPDATE events SET group_id=? WHERE id=?", (find(eid), eid))
    con.commit()

    # cái chết ghi sai (pntt-audit B3: death_wrong) -> audit='death_wrong'
    cm = os.path.join(ROOT, "data/audit/char_merges.json")
    if os.path.exists(cm):
        with open(cm, encoding="utf-8") as f:
            dw = [d for d in json.load(f)["decisions"] if d["kind"] == "death_wrong"]
        hit = 0
        for d in dw:
            mm = re.search(r"\d+", str(d.get("seq") or d.get("evidence") or ""))
            seq = int(mm.group(0)) if mm else None
            for sid, ent, sq, nv in con.execute(
                    "SELECT id, entity, seq, new_value FROM state_changes WHERE attribute='status'").fetchall():
                if norm(ent) == norm(d["name"]) and (seq is None or abs(sq - seq) <= 3) and \
                        re.search(r"chết|vẫn lạc|tử vong|bị giết|bị diệt|hồn phi phách tán|bỏ mạng", norm(nv)):
                    con.execute("UPDATE state_changes SET audit='death_wrong' WHERE id=?", (sid,))
                    hit += 1
        con.commit()
        print("đánh dấu death_wrong:", hit, "dòng /", len(dw), "quyết định")

    q = lambda sql: con.execute(sql).fetchone()[0]
    print("nạp:", dict(n))
    print("owner_fixes áp:", len(FIXES_USED), "/", len(FIXES), "| KHÔNG khớp:", [f["entity"] + "@" + str(f["seq"]) for f in FIXES if id(f) not in FIXES_USED])
    print("nối tên:", dict(L.stats))
    print("nối sự kiện qua ranh giới:", dict(joined))
    print("quan hệ theo nhóm:", dict(con.execute("SELECT rel_group, count(*) FROM relations GROUP BY 1").fetchall()))
    print("tỉ lệ có id: relations src", q("SELECT avg(source_id IS NOT NULL) FROM relations"),
          "tgt", q("SELECT avg(target_id IS NOT NULL) FROM relations"),
          "| state_changes", q("SELECT avg(entity_id IS NOT NULL) FROM state_changes"),
          "| participants", q("SELECT avg(ref_id IS NOT NULL) FROM event_participants"))


if __name__ == "__main__":
    main()
