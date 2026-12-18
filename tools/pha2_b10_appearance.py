"""Pha 2 - B10 (bổ sung ngoại hình, G-067): nạp kết quả subagent vào bảng `appearances`.

Đọc data/audit/appearance/out_*.json ([{id, seq, text}], text rỗng = văn bản không tả ngoại hình)
và task_*.json (để báo đối tượng thiếu kết quả). Ghi bảng appearances(ref_id, ro, text, source) vào
data/pntt.db; web (`db.looks`) đọc bảng này cùng character_profiles.appearance.

Chạy sau B9 (và chạy lại mỗi khi dựng lại DB từ B1).
"""
import glob
import json
import os
import sqlite3

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data/pntt.db")
SRC = os.path.join(ROOT, "data/audit/appearance")


def main():
    con = sqlite3.connect(DB)
    seq_ro = dict(con.execute("SELECT seq, read_order FROM chapters"))
    ids = {r[0] for r in con.execute("SELECT id FROM entities")} | {r[0] for r in con.execute("SELECT id FROM characters")}
    want = {}
    for f in sorted(glob.glob(os.path.join(SRC, "task_*.json"))):
        for j in json.load(open(f, encoding="utf-8")):
            want[j["id"]] = j["name"]
    rows, seen, bad, got = [], set(), [], set()
    for f in sorted(glob.glob(os.path.join(SRC, "out_*.json"))):
        src = os.path.basename(f)
        for r in json.load(open(f, encoding="utf-8")):
            rid, text = r.get("id"), (r.get("text") or "").strip()
            if rid not in ids:
                bad.append((src, rid))
                continue
            got.add(rid)
            if not text:
                continue
            ro = seq_ro.get(r.get("seq"))
            if ro is None:
                bad.append((src, rid, r.get("seq")))
                continue
            k = (rid, text.lower())
            if k in seen:
                continue
            seen.add(k)
            rows.append((rid, ro, text, src))
    con.execute("DROP TABLE IF EXISTS appearances")
    con.execute("CREATE TABLE appearances(ref_id TEXT, ro INTEGER, text TEXT, source TEXT)")
    con.execute("CREATE INDEX appearances_ref ON appearances(ref_id, ro)")
    con.executemany("INSERT INTO appearances VALUES (?,?,?,?)", rows)
    con.commit()
    missing = [i for i in want if i not in got]
    print(f"{len(rows)} mô tả cho {len({r[0] for r in rows})} đối tượng; {len(got)}/{len(want)} đối tượng có kết quả; "
          f"thiếu {len(missing)}; lỗi {len(bad)}")
    for b in bad[:10]:
        print("  lỗi:", b)
    for i in missing[:10]:
        print("  thiếu:", i, want[i])


if __name__ == "__main__":
    main()
