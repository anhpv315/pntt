"""Pha 2 - B11: dựng gói việc cho subagent rà nhãn phân loại (G-069).

Chọn thực thể có nhãn yếu ở bảng entity_class (lineage rỗng / suy từ owner, world suy từ arc,
sinh vật ckind 'khác'), lọc theo số lô xuất hiện, chia thành data/audit/b11/tasks_<đợt><NN>.json.

Dùng: python3 tools/pha2_b11_tasks.py A   # n_batches >= 2 (đợt A)
      python3 tools/pha2_b11_tasks.py B   # n_batches == 1 (đợt B)
"""
import glob
import json
import os
import sqlite3
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "audit", "b11")
SIZE = {"A": 150, "B": 400}
KINDS = {"items": "item", "techniques": "technique", "creatures": "creature"}


def main():
    wave = (sys.argv[1] if len(sys.argv) > 1 else "A").upper()
    con = sqlite3.connect(os.path.join(ROOT, "data", "pntt.db"))
    cond = "e.n_batches >= 2" if wave == "A" else "e.n_batches <= 1"
    rows = con.execute(f"""
        select e.id, e.etype, e.name, e.type, e.n_batches, e.flags, e.description, e.extra,
               c.lineage, c.lineage_src, c.world, c.world_src, c.tier, c.ckind
        from entities e join entity_class c on c.entity_id = e.id
        where ({cond}) and (c.lineage is null or c.lineage_src = 'owner' or c.world_src = 'arc'
               or (c.etype = 'creature' and c.ckind = 'khác'))
        order by e.etype, e.n_batches desc, e.id""").fetchall()

    ment = defaultdict(list)
    for eid, batch, name, fc in con.execute("select entity_id, batch, name, first_chapter from entity_mentions"):
        ment[eid].append((fc or 0, batch, name))

    # mô tả gốc theo (lô, tên) từ Pha 1
    raw = {}
    for p in glob.glob(os.path.join(ROOT, "data", "extract", "*.json")):
        b = os.path.basename(p)[:-5]
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        for key, et in KINDS.items():
            for x in d.get(key) or []:
                txt = " · ".join(str(x.get(k) or "") for k in ("description", "effects", "abilities", "grade", "levels")
                                 if x.get(k))
                raw[(b, et, (x.get("name") or "").strip())] = txt[:220]

    cards = []
    for (eid, et, name, typ, nb, flags, desc, extra, lin, lsrc, world, wsrc, tier, ck) in rows:
        ms = sorted(ment[eid])
        notes = []
        for fc, b, n in ms:
            t = raw.get((b, et, n))
            if t and t not in notes:
                notes.append(t)
            if len(notes) >= 4:
                break
        owners = [p.partition(":")[2] for p in (extra or "").split("|") if p.startswith("owner:")][:4]
        cards.append({
            "id": eid, "etype": et, "name": name, "type": typ, "n_batches": nb,
            "generic": "generic" in (flags or ""),
            "chapters": sorted({fc for fc, _, _ in ms if fc})[:6],
            "owners": owners, "notes": notes or [desc or ""],
            "cur": {"lineage": lin, "lineage_src": lsrc, "world": world, "world_src": wsrc, "tier": tier,
                    "ckind": ck},
        })

    os.makedirs(OUT, exist_ok=True)
    for f in glob.glob(os.path.join(OUT, f"tasks_{wave}*.json")):
        os.remove(f)
    n = SIZE[wave]
    parts = [cards[i:i + n] for i in range(0, len(cards), n)]
    for i, part in enumerate(parts, 1):
        with open(os.path.join(OUT, f"tasks_{wave}{i:02d}.json"), "w", encoding="utf-8") as f:
            json.dump(part, f, ensure_ascii=False, indent=0)
    print(f"đợt {wave}: {len(cards)} thực thể, {len(parts)} gói ({n}/gói)")


if __name__ == "__main__":
    main()
