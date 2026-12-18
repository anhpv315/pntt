"""Pha 2 - B8: bảng arcs (giai đoạn truyện).

Đọc data/pha2/arcs.json (định nghĩa tay, khoá theo số chương gốc), tính read_order đầu/cuối,
vùng đất chính (từ state_changes location của Hàn Lập, quy lên cấp ngay dưới "giới") và cảnh giới
Hàn Lập cao nhất trong arc (bản ghi reliable, hệ tu tiên, gặp ≥2 lần).

Đầu ra DB: arcs(...), cột chapters.arc_id. Chạy sau B5.
"""
import json
import os
import sqlite3
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HAN_LAP = "c00001"
WORLDS = {"Nhân giới", "Linh giới", "Ma giới", "Tiên giới", "Thánh giới"}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    arcs = json.load(open(os.path.join(ROOT, "data/pha2/arcs.json"), encoding="utf-8"))["arcs"]
    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))

    # kiểm liên tục 1..max goc
    max_goc = con.execute("select max(goc_est) from chapters").fetchone()[0]
    expect = 1
    for a in arcs:
        assert a["goc_start"] == expect, f"arc {a['id']} bắt đầu {a['goc_start']}, mong {expect}"
        assert a["goc_end"] >= a["goc_start"]
        expect = a["goc_end"] + 1
    assert expect == max_goc + 1, f"arc cuối kết thúc {expect - 1}, max goc {max_goc}"

    loc = {r[0]: r for r in con.execute(
        "select id, name, parent_id from entities where etype='location'")}

    def region(eid):
        chain = []
        while eid and eid in loc and len(chain) < 12:
            chain.append(loc[eid][1])
            eid = loc[eid][2]
        if chain and chain[-1] in WORLDS and len(chain) > 1:
            return chain[-2]
        return None

    realm_rank = {r[0]: (r[1], r[2]) for r in con.execute(
        "select id, rank, name from realms where path='tu tiên'")}

    con.execute("drop table if exists arcs")
    con.execute("""create table arcs(id TEXT PRIMARY KEY, ord INTEGER, name TEXT, world TEXT,
        goc_start INTEGER, goc_end INTEGER, ro_start INTEGER, ro_end INTEGER, n_chapters INTEGER,
        regions TEXT, hl_realm TEXT, anchor TEXT, summary TEXT)""")
    cols = [r[1] for r in con.execute("pragma table_info(chapters)")]
    if "arc_id" not in cols:
        con.execute("alter table chapters add column arc_id TEXT")

    for i, a in enumerate(arcs, 1):
        ro_start, ro_end, n = con.execute(
            "select min(read_order), max(read_order), count(*) from chapters where goc_est between ? and ?",
            (a["goc_start"], a["goc_end"])).fetchone()
        con.execute("update chapters set arc_id=? where goc_est between ? and ?",
                    (a["id"], a["goc_start"], a["goc_end"]))
        reg = Counter()
        for (vid,) in con.execute(
                "select value_id from state_changes where entity_id=? and attribute='location' "
                "and value_id is not null and ro between ? and ?", (HAN_LAP, ro_start, ro_end)):
            r = region(vid)
            if r:
                reg[r] += 1
        regions = [r for r, c in reg.most_common(5) if c >= 2]
        rc = Counter(r for (r,) in con.execute(
            "select realm_id from state_changes where entity_id=? and attribute='cultivation' "
            "and reliable=1 and realm_id is not null and ro between ? and ?", (HAN_LAP, ro_start, ro_end)))
        cand = [r for r, c in rc.items() if c >= 2 and r in realm_rank]
        hl = max(cand, key=lambda r: realm_rank[r][0]) if cand else None
        con.execute("insert into arcs values(?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (a["id"], i, a["name"], a["world"], a["goc_start"], a["goc_end"], ro_start, ro_end, n,
                     json.dumps(regions, ensure_ascii=False), hl, a.get("anchor"), a.get("summary")))
        print(f"{i:2} {a['name']:<32} gốc {a['goc_start']:>4}-{a['goc_end']:<4} ro {ro_start:>4}-{ro_end:<4} "
              f"{n:>4} ch  HL max={realm_rank[hl][1] if hl else '-'}  {regions}")

    miss = con.execute("select count(*) from chapters where arc_id is null").fetchone()[0]
    con.commit()
    print("chương chưa có arc:", miss)
    sys.exit(1 if miss else 0)


if __name__ == "__main__":
    main()
