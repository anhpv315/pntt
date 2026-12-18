"""Pha 2 - B6: nghiệm thu data/pntt.db.

Kiểm toàn vẹn (không còn seq bị skip, id trỏ đúng, read_order hợp lệ) và chạy truy vấn mẫu,
gồm chống spoiler "đã đọc đến chương gốc N". Thoát mã 1 nếu có lỗi toàn vẹn.
"""
import json
import os
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
    q = lambda sql, *a: con.execute(sql, a).fetchall()
    one = lambda sql, *a: con.execute(sql, a).fetchone()[0]
    with open(os.path.join(ROOT, "data/audit/overrides.json"), encoding="utf-8") as f:
        skip = [int(s) for s in json.load(f)["skip_seq"]]
    errors = []

    def check(name, bad):
        print(f"[{'OK ' if not bad else 'LỖI'}] {name}" + (f": {bad}" if bad else ""))
        if bad:
            errors.append(name)

    sk = ",".join(map(str, skip))
    check("không còn chương skip trong chapters", one(f"SELECT count(*) FROM chapters WHERE seq IN ({sk})"))
    for t, col in [("state_changes", "seq"), ("relations", "start_seq"), ("events", "start_seq"),
                   ("chapter_summaries", "seq")]:
        check(f"không còn mục skip trong {t}", one(f"SELECT count(*) FROM {t} WHERE {col} IN ({sk})"))
    check("read_order liên tục 1..N",
          one("SELECT count(*) FROM chapters") - one("SELECT count(DISTINCT read_order) FROM chapters")
          or (one("SELECT max(read_order) FROM chapters") != one("SELECT count(*) FROM chapters")))
    ids = {r[0] for r in q("SELECT id FROM characters UNION SELECT id FROM entities")}
    dangling = sum(1 for t, c in [("relations", "source_id"), ("relations", "target_id"),
                                  ("state_changes", "entity_id"), ("event_participants", "ref_id")]
                   for (v,) in q(f"SELECT {c} FROM {t} WHERE {c} IS NOT NULL") if v not in ids)
    check("id thực thể trỏ đúng", dangling)
    check("parent địa danh trỏ đúng", one("SELECT count(*) FROM entities e WHERE parent_id != '' AND "
                                          "parent_id NOT IN (SELECT id FROM entities)"))

    print("\n— Số lượng —")
    for t in ["chapters", "characters", "entities", "relations", "events", "state_changes", "plot_threads",
              "concepts", "realms", "realm_alias"]:
        print(f"  {t}: {one(f'SELECT count(*) FROM {t}')}")

    print("\n— Mốc cảnh giới Hàn Lập (mục reliable, số gốc) —")
    for name, goc in q("""SELECT r.name, min(c.goc_est) FROM state_changes s JOIN realms r ON r.id=s.realm_id
                          JOIN chapters c ON c.seq=s.seq WHERE s.entity_id='c00001' AND s.reliable=1
                          AND r.path='tu tiên' GROUP BY r.id ORDER BY r.rank"""):
        print(f"  {name}: ch. {goc}")

    print("\n— Chống spoiler: quan hệ của Nam Cung Uyển, đã đọc đến chương gốc 600 —")
    limit = one("SELECT max(read_order) FROM chapters WHERE goc_est <= 600")
    rows = q("""SELECT DISTINCT r.relation, CASE WHEN r.source_id=c.id THEN r.target ELSE r.source END, r.start_seq
                FROM relations r, characters c WHERE c.name='Nam Cung Uyển' AND (r.source_id=c.id OR r.target_id=c.id)
                AND r.start_ro <= ? ORDER BY r.start_ro""", limit)
    later = one("""SELECT count(*) FROM relations r, characters c WHERE c.name='Nam Cung Uyển'
                   AND (r.source_id=c.id OR r.target_id=c.id) AND r.start_ro > ?""", limit)
    print(f"  read_order ≤ {limit}: {len(rows)} quan hệ, ẩn {later} quan hệ về sau")
    for r in rows[:6]:
        print("   ", r)

    print("\n— Chuỗi chủ của Thanh Trúc Phong Vân Kiếm —")
    for r in q("""SELECT s.seq, s.old_value, s.new_value, s.kind FROM state_changes s JOIN entities e ON e.id=s.entity_id
                  WHERE e.name='Thanh Trúc Phong Vân Kiếm' AND s.attribute='owner' ORDER BY s.ro"""):
        print("   ", r)

    print("\n— Tìm toàn văn 'Chưởng Thiên Bình' (5 chương đầu, theo thứ tự đọc) —")
    print("   ", q("""SELECT c.seq FROM chapters_fts f JOIN chapters c ON c.seq=f.rowid
                     WHERE chapters_fts MATCH '"chưởng thiên bình"' ORDER BY c.read_order LIMIT 5"""))

    print("\n— Sự kiện nối qua ranh giới lô —")
    print("   nhóm nhiều phần:", one("SELECT count(*) FROM (SELECT group_id FROM events GROUP BY group_id HAVING count(*)>1)"))
    print("\n— Quan hệ theo nhóm visualization —",
          dict(q("SELECT rel_group, count(*) FROM relations GROUP BY 1")))
    if errors:
        print("\nLỖI:", errors)
        sys.exit(1)
    print("\nNghiệm thu: không có lỗi toàn vẹn.")


if __name__ == "__main__":
    main()
