"""Pha 2 - B7: xuất JSON cho visualization (5 góc nhìn) từ data/pntt.db.

Mọi bản ghi mang `ch` = số chương gốc (goc_est) để front-end lọc "đã đọc đến chương N".
Nhân vật cách gọi chung (flags generic) không xuất thành nút; chỉ còn tên chữ trong sự kiện.

Đầu ra data/viz/:
  meta.json        arcs, realms, chapters [ch, read_order, title, arc]
  journey.json     Hàn Lập: đoạn cảnh giới, vùng đất, thế lực; bạn đồng hành; vật phẩm sở hữu
  characters.json  nhân vật tên riêng: tên gọi, ch đầu/cuối, hồ sơ theo lô (profile), cảnh giới, thế lực, trạng thái, ch chết
  relations.json   cạnh quan hệ giữa hai nhân vật tên riêng
  events.json      sự kiện + mạch truyện
  items.json       chuỗi đổi chủ vật phẩm/sinh vật
  entities.json    chỉ mục tìm kiếm (nhân vật tên riêng + mọi thực thể)
Chạy sau B8.
"""
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data/viz")
HAN_LAP = "c00001"
WORLDS = {"Nhân giới", "Linh giới", "Ma giới", "Tiên giới", "Thánh giới"}
DEATH = re.compile(r"(chết|tử vong|vẫn lạc|bỏ mạng|thân tử|tọa hóa|bị giết|hồn phi phách tán|tự bạo)", re.I)
NOT_DEATH = re.compile(r"(giả chết|suýt|gần chết|thoát chết|tưởng|đồn|giả|sắp|không chết|chưa chết|tuyên bố|"
                       r"được cho là|cho rằng|nhận định|nghi|tin |có thể|dường như|thực ra|trọng thương|"
                       r"chỉ còn nguyên anh|nguyên thần|bị bắt)", re.I)
# trạng thái sau khi chết vẫn mang nghĩa đã chết / di hài (không phải dấu hiệu còn sống)
POST_DEATH = re.compile(r"(hài cốt|thi thể|di vật|tro|xác|vong hồn|tàn hồn|bị chôn|ngã xuống|bị diệt|diệt sát|sát diệt|"
                        r"bị hủy|bị huỷ|tàn thi|hồn phi|huyết sát thi|mất tin)", re.I)
REVIVE = re.compile(r"(hồi phục|sống lại|tỉnh lại|phục sinh|hồi sinh)", re.I)
PASSIVE_ROLE = re.compile(r"(^\s*$|bị |nạn nhân|hài cốt|thi thể|nhắc|hồi tưởng|chứa)", re.I)


_ovp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/audit/death_overrides.json")
DEATH_OVERRIDES = ({k: v for k, v in json.load(open(_ovp, encoding="utf-8")).items() if not k.startswith("_")}
                   if os.path.exists(_ovp) else {})


def death_low(con, cid, death_ro, kind, gap=10):
    """Cái chết 'không chắc chắn': bản ghi suy luận, hoặc >= 2 dấu hiệu còn sống cách mốc chết > gap chương
    (trạng thái không mang nghĩa chết, vị trí, cảnh giới, thế lực, vai trò chủ động trong sự kiện).
    Chỉ được nhắc tên về sau (hồi tưởng) KHÔNG tính."""
    ov = DEATH_OVERRIDES.get(cid)
    if ov is not None:                                          # kết luận sau khi đối chiếu chương
        return not ov["sure"]
    if kind == "inferred":
        return True
    for (nv,) in con.execute("select new_value from state_changes where entity_id=? and ro>? and attribute='status'",
                             (cid, death_ro)):
        if REVIVE.search(nv or ""):                             # chết rồi lại hồi phục: không chắc chắn
            return True
    n = 0
    for attr, nv in con.execute("select attribute, new_value from state_changes where entity_id=? and ro>? and "
                                "attribute in ('status','location','cultivation','affiliation')", (cid, death_ro + gap)):
        if attr == "status" and (DEATH.search(nv or "") or POST_DEATH.search(nv or "")):
            continue
        n += 1
    for (role,) in con.execute("select coalesce(p.role,'') from event_participants p join events e on e.id=p.event_id "
                               "where p.ref_id=? and e.start_ro>?", (cid, death_ro + gap)):
        if not PASSIVE_ROLE.search(role):
            n += 1
    return n >= 2


def compact(d):
    """Bỏ khoá rỗng để file nhỏ."""
    return {k: v for k, v in d.items() if v not in (None, "", [], {})}


def dump(name, data):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    return os.path.getsize(path)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(OUT, exist_ok=True)
    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
    q = lambda s, *a: con.execute(s, a).fetchall()

    ro2ch = dict(q("select read_order, goc_est from chapters"))
    seq2ch = dict(q("select seq, goc_est from chapters"))
    ch = lambda ro: ro2ch.get(ro) if ro is not None else None
    sch = lambda s: seq2ch.get(s) if s is not None else None

    named = {r[0]: r for r in q("select id, name, first_ro, last_ro, n_batches, n_mentions, gender, race, flags "
                                "from characters where flags not like '%generic%'")}
    realms = {r[0]: r for r in q("select id, path, name, rank, world from realms")}
    ents = {r[0]: r for r in q("select id, etype, name, type, parent_id, world, first_ro, last_ro, n_batches, flags "
                               "from entities")}
    sizes = {}

    # ---------- meta ----------
    arcs = [compact(dict(id=a[0], ord=a[1], name=a[2], world=a[3], ch_start=a[4], ch_end=a[5],
                         n_chapters=a[8], regions=json.loads(a[9]), hl_realm=a[10], anchor=a[11], summary=a[12]))
            for a in q("select * from arcs order by ord")]
    chapters = [[g, ro, t, arc] for ro, g, t, arc in
                q("select read_order, goc_est, title, arc_id from chapters order by read_order")]
    sizes["meta.json"] = dump("meta.json", {
        "ch_max": max(ro2ch.values()),
        "arcs": arcs,
        "realms": [dict(id=r[0], path=r[1], name=r[2], rank=r[3], world=r[4]) for r in realms.values()],
        "chapters_fields": ["ch", "read_order", "title", "arc"],
        "chapters": chapters,
    })

    # ---------- characters ----------
    names = defaultdict(list)
    for cid, nm in q("select char_id, name from character_names"):
        if cid in named and nm not in names[cid] and nm != named[cid][1]:
            names[cid].append(nm)
    cult = defaultdict(list)
    for eid, ro, rid, st, nv in q("select entity_id, ro, realm_id, stage_rank, new_value from state_changes "
                                  "where attribute='cultivation' and reliable=1 and realm_id is not null "
                                  "and entity_id is not null order by ro, id"):
        if eid in named:
            cult[eid].append(compact(dict(ch=ch(ro), realm=rid, stage=st, raw=nv)))
    aff = defaultdict(list)
    for eid, ro, nv, vid in q("select entity_id, ro, new_value, value_id from state_changes "
                              "where attribute='affiliation' and entity_type='character' order by ro, id"):
        if eid in named:
            aff[eid].append(compact(dict(ch=ch(ro), value=nv, id=vid)))
    status = defaultdict(list)
    death = {}
    for eid, ro, nv, note, audit, kind in q("select entity_id, ro, new_value, note, audit, kind from state_changes "
                                            "where attribute='status' and entity_type='character' order by ro, id"):
        if eid not in named:
            continue
        status[eid].append(compact(dict(ch=ch(ro), value=nv)))
        if (eid not in death and nv and DEATH.search(nv) and not NOT_DEATH.search(nv)
                and not (audit and "death_wrong" in audit)):
            death[eid] = (ch(ro), nv, ro, kind)
    profile = defaultdict(list)
    seen = defaultdict(set)
    for cid, ro, d, ap, pe, og, age, hints in q(
            "select char_id, ro, description, appearance, personality, origin, age_note, identity_hints "
            "from character_profiles order by char_id, ro, batch"):
        if cid not in named:
            continue
        rec = compact(dict(ch=ch(ro), description=d, appearance=ap, personality=pe, origin=og, age=age,
                           hints=json.loads(hints) if hints else None))
        key = tuple((k, str(v)) for k, v in rec.items() if k != "ch")
        if key in seen[cid]:
            continue
        seen[cid].add(key)
        profile[cid].append(rec)
    chars = []
    for cid, r in named.items():
        chars.append(compact(dict(
            id=cid, name=r[1], aliases=names[cid], ch_first=ch(r[2]), ch_last=ch(r[3]), batches=r[4],
            mentions=r[5], gender=r[6], race=r[7], flags=r[8],
            death_ch=death[cid][0] if cid in death else None, death_note=death[cid][1] if cid in death else None,
            death_conf="low" if cid in death and death_low(con, cid, death[cid][2], death[cid][3]) else None,
            profile=profile[cid], realms=cult[cid], affiliations=aff[cid], status=status[cid])))
    chars.sort(key=lambda c: -c.get("batches", 0))
    sizes["characters.json"] = dump("characters.json", chars)

    # ---------- relations ----------
    rels = []
    for (rid, src, rel, grp, tgt, s_ro, e_ro, note, kind) in q(
            "select id, source_id, relation, rel_group, target_id, start_ro, end_ro, note, kind from relations "
            "where source_id like 'c%' and target_id like 'c%' and source_id != target_id order by start_ro"):
        if src in named and tgt in named:
            rels.append(compact(dict(id=rid, s=src, t=tgt, rel=rel, group=grp, ch=ch(s_ro), ch_end=ch(e_ro),
                                     note=note, kind=kind)))
    sizes["relations.json"] = dump("relations.json", rels)

    # ---------- events + threads ----------
    parts = defaultdict(list)
    for eid, nm, ref, role in q("select event_id, name, ref_id, role from event_participants"):
        p = {"name": nm}
        if ref and (ref in named or ref in ents):
            p["id"] = ref
        if role:
            p["role"] = role
        parts[eid].append(p)
    events = []
    for r in q("select id, name, type, start_ro, end_ro, location, location_id, cause, outcome, consequences, "
               "winner, kind, group_id from events order by start_ro, id"):
        events.append(compact(dict(id=r[0], name=r[1], type=r[2], ch=ch(r[3]), ch_end=ch(r[4]), location=r[5],
                                   location_id=r[6], cause=r[7], outcome=r[8], consequences=r[9], winner=r[10],
                                   kind=r[11], group=r[12], participants=parts[r[0]],
                                   hl=any(p.get("id") == HAN_LAP for p in parts[r[0]]) or None)))
    threads = [compact(dict(id=r[0], title=r[1], type=r[2], description=r[3], ch=ch(r[4]), ch_resolved=ch(r[5]),
                            resolution=r[6], status=r[7]))
               for r in q("select id, title, type, description, opened_ro, resolved_ro, resolution, status "
                          "from plot_threads order by opened_ro, id")]
    sizes["events.json"] = dump("events.json", {"events": events, "threads": threads})

    # ---------- items (truyền thừa) ----------
    chains = defaultdict(list)
    for eid, ro, ov, nv, vid, note, kind in q(
            "select entity_id, ro, old_value, new_value, value_id, note, kind from state_changes "
            "where attribute='owner' and entity_type in ('item','creature') and entity_id is not null "
            "order by ro, id"):
        chains[eid].append(compact(dict(ch=ch(ro), old=ov, new=nv, id=vid if vid in named else None,
                                        note=note, kind=kind)))
    item_status = defaultdict(list)
    for eid, ro, nv in q("select entity_id, ro, new_value from state_changes where attribute='status' "
                         "and entity_type in ('item','creature') and entity_id is not null order by ro, id"):
        if eid in chains:
            item_status[eid].append(dict(ch=ch(ro), value=nv))
    items = []
    for eid, ch_list in chains.items():
        e = ents.get(eid)
        if not e:
            continue
        items.append(compact(dict(id=eid, etype=e[1], name=e[2], type=e[3], ch_first=ch(e[6]), batches=e[8],
                                  flags=e[9], owners=ch_list, status=item_status[eid])))
    items.sort(key=lambda x: (-len(x["owners"]), x.get("ch_first") or 0))
    sizes["items.json"] = dump("items.json", items)

    # ---------- journey (Hàn Lập) ----------
    def region(eid):
        chain = []
        while eid and eid in ents and ents[eid][1] == "location" and len(chain) < 12:
            chain.append(eid)
            eid = ents[eid][4]
        if chain and ents[chain[-1]][2] in WORLDS:
            return ents[chain[-1]][2], (ents[chain[-2]][2] if len(chain) > 1 else None)
        return None, None

    def runs(points):
        """[(ch, value)] -> đoạn liên tiếp [{value, ch_start, ch_end, n}]."""
        out = []
        for c, v in points:
            if out and out[-1]["value"] == v:
                out[-1]["ch_end"] = c
                out[-1]["n"] += 1
            else:
                out.append({"value": v, "ch_start": c, "ch_end": c, "n": 1})
        return out

    # cảnh giới hệ tu tiên: lấy max lũy tiến để khử bản ghi lùi (giả tu vi, tụt tạm thời)
    best = -1
    realm_pts = []
    for c in cult[HAN_LAP]:
        r = realms.get(c["realm"])
        if r and r[1] == "tu tiên" and r[3] >= best:
            best = r[3]
            realm_pts.append((c["ch"], c["realm"]))
    realm_runs = runs(realm_pts)
    for i, seg in enumerate(realm_runs):  # đoạn kéo tới ngay trước đoạn sau
        seg["ch_end"] = realm_runs[i + 1]["ch_start"] - 1 if i + 1 < len(realm_runs) else max(ro2ch.values())

    loc_pts = []
    for ro, vid in q("select ro, value_id from state_changes where entity_id=? and attribute='location' "
                     "and value_id is not null order by ro, id", HAN_LAP):
        w, reg = region(vid)
        if w:
            loc_pts.append((ch(ro), f"{w}|{reg or ''}"))
    loc_runs = [dict(world=s["value"].split("|")[0], region=s["value"].split("|")[1] or None,
                     ch_start=s["ch_start"], ch_end=s["ch_end"], n=s["n"]) for s in runs(loc_pts)]

    fac_pts = [(a["ch"], a["id"]) for a in aff[HAN_LAP] if a.get("id")]
    fac_runs = [dict(id=s["value"], name=ents[s["value"]][2] if s["value"] in ents else None,
                     ch_start=s["ch_start"], ch_end=s["ch_end"], n=s["n"]) for s in runs(fac_pts)]

    # bạn đồng hành: nhân vật tên riêng cùng tham gia nhiều sự kiện với Hàn Lập
    co = Counter()
    co_first, co_last = {}, {}
    for ev in events:
        ids = {p.get("id") for p in ev.get("participants", [])}
        if HAN_LAP in ids:
            for i in ids:
                if i in named and i != HAN_LAP:
                    co[i] += 1
                    co_first.setdefault(i, ev.get("ch"))
                    co_last[i] = ev.get("ch")
    rel_to_hl = defaultdict(list)
    for r in rels:
        other = r["t"] if r["s"] == HAN_LAP else r["s"] if r["t"] == HAN_LAP else None
        if other and r.get("rel") not in rel_to_hl[other]:
            rel_to_hl[other].append(r.get("rel"))
    companions = [dict(id=i, name=named[i][1], events=n, ch_first=co_first[i], ch_last=co_last[i],
                       relations=[x for x in rel_to_hl[i] if x][:4],
                       death_ch=death[i][0] if i in death else None)
                  for i, n in co.most_common(60)]
    companions = [compact(c) for c in companions]

    hl_items = []
    for it in items:
        got = [o for o in it["owners"] if o.get("id") == HAN_LAP]
        if got:
            lost = [o for o in it["owners"] if o["ch"] > got[0]["ch"] and o.get("id") not in (None, HAN_LAP)]
            hl_items.append(compact(dict(id=it["id"], name=it["name"], etype=it["etype"], type=it.get("type"),
                                         ch_got=got[0]["ch"], ch_lost=lost[0]["ch"] if lost else None,
                                         batches=it.get("batches"), generic=("generic" in (it.get("flags") or "")) or None)))
    hl_items.sort(key=lambda x: -(x.get("batches") or 0))

    sizes["journey.json"] = dump("journey.json", {
        "character": HAN_LAP, "realms": realm_runs, "locations": loc_runs, "factions": fac_runs,
        "companions": companions, "items": hl_items[:150]})

    # ---------- search index ----------
    idx = [compact(dict(id=c["id"], k="character", name=c["name"], aliases=c.get("aliases"), ch=c.get("ch_first")))
           for c in chars]
    enames = defaultdict(list)
    for eid, nm in q("select entity_id, name from entity_names"):
        if eid in ents and nm != ents[eid][2] and nm not in enames[eid]:
            enames[eid].append(nm)
    for e in ents.values():
        idx.append(compact(dict(id=e[0], k=e[1], name=e[2], type=e[3], parent=e[4], world=e[5], ch=ch(e[6]),
                                aliases=enames[e[0]], flags=e[9])))
    sizes["entities.json"] = dump("entities.json", idx)

    # ---------- báo cáo ----------
    print(f"có hồ sơ {sum(1 for c in chars if c.get('profile'))}, mục hồ sơ {sum(len(c.get('profile', [])) for c in chars)}")
    print(f"nhân vật tên riêng {len(chars)}, có cảnh giới {sum(1 for c in chars if c.get('realms'))}, "
          f"có ch chết {len(death)}")
    print(f"quan hệ {len(rels)}, sự kiện {len(events)}, mạch truyện {len(threads)}, vật có chuỗi chủ {len(items)}")
    print(f"Hàn Lập: {len(realm_runs)} đoạn cảnh giới, {len(loc_runs)} đoạn vùng đất, {len(fac_runs)} đoạn thế lực, "
          f"{len(companions)} đồng hành, {len(hl_items)} vật phẩm")
    for seg in realm_runs:
        print("   ", seg["value"], seg["ch_start"], "-", seg["ch_end"])
    for k, v in sizes.items():
        print(f"  {k:<16} {v / 1024:8.0f} KB")


if __name__ == "__main__":
    main()
