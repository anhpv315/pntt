"""Pha 2 B9: chuẩn bị data/pntt.db cho web wiki (web/).

- Thêm index cho các truy vấn của web (lọc theo nhân vật/thực thể + read_order).
- Bảng `web_char`: nhân vật có tên riêng (không generic) kèm chương tử vong (ro) suy theo
  đúng quy tắc của B7 (DEATH/NOT_DEATH, bỏ audit death_wrong).
- Cờ `heirloom` trên `entities.flags` từ `data/pha2/heirlooms.json` (vật truyền thừa: độc nhất, đổi tay thật);
  trang /truyen-thua chỉ dựng chuỗi cho vật có cờ này.
- ANALYZE.

Chạy sau B7/B8 (B1 dựng lại DB thì phải chạy lại B9):
    python tools/pha2_b9_web.py
"""
import json
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pha2_b7_export import DEATH, NOT_DEATH, death_low  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, 'data', 'pntt.db')

INDEXES = [
    "CREATE INDEX IF NOT EXISTS web_ep_event ON event_participants(event_id, ref_id)",   # thiếu thì journey() quét cả bảng
    "CREATE INDEX IF NOT EXISTS web_rel_src_ro ON relations(source_id, start_ro)",
    "CREATE INDEX IF NOT EXISTS web_rel_tgt_ro ON relations(target_id, start_ro)",
    "CREATE INDEX IF NOT EXISTS web_sc_ent_attr ON state_changes(entity_id, attribute, ro)",
    "CREATE INDEX IF NOT EXISTS web_sc_value ON state_changes(value_id, attribute, ro)",
    "CREATE INDEX IF NOT EXISTS web_prof_char_ro ON character_profiles(char_id, ro)",
    "CREATE INDEX IF NOT EXISTS web_chap_goc ON chapters(goc_est)",
    "CREATE INDEX IF NOT EXISTS web_chap_arc ON chapters(arc_id, read_order)",
    "CREATE INDEX IF NOT EXISTS web_chap_ro ON chapters(read_order)",
    "CREATE INDEX IF NOT EXISTS web_ev_loc ON events(location_id, start_ro)",
    "CREATE INDEX IF NOT EXISTS web_ent_parent ON entities(parent_id)",
    "CREATE INDEX IF NOT EXISTS web_ent_etype_ro ON entities(etype, first_ro)",
    "CREATE INDEX IF NOT EXISTS web_char_names_id ON character_names(char_id)",
    "CREATE INDEX IF NOT EXISTS web_ent_names_id ON entity_names(entity_id)",
]


def mark_heirlooms(con):
    """Gắn cờ 'heirloom' (chạy lại được: gỡ cờ cũ rồi gắn theo danh sách)."""
    path = os.path.join(ROOT, 'data', 'pha2', 'heirlooms.json')
    names = set(json.load(open(path, encoding='utf-8'))['names'])
    con.execute("UPDATE entities SET flags = trim(replace(',' || flags || ',', ',heirloom,', ','), ',') "
                "WHERE flags LIKE '%heirloom%'")
    hit = set()
    for eid, flags in con.execute(
            "SELECT e.id, coalesce(e.flags,'') FROM entities e WHERE e.etype='item' AND (SELECT count(*) FROM state_changes s "
            "WHERE s.entity_id=e.id AND s.attribute='owner') >= 1").fetchall():
        al = {r[0] for r in con.execute("SELECT name FROM entity_names WHERE entity_id=?", (eid,))}
        al.add(con.execute("SELECT name FROM entities WHERE id=?", (eid,)).fetchone()[0])
        if al & names:
            con.execute("UPDATE entities SET flags=? WHERE id=?", (flags + ',heirloom' if flags else 'heirloom', eid))
            hit |= al & names
    n = len(hit)
    con.commit()
    print('heirloom:', n, '/', len(names), 'tên; thiếu:', sorted(names - hit))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    con = sqlite3.connect(DB)
    for s in INDEXES:
        con.execute(s)
    mark_heirlooms(con)
    # id nhân vật đã gộp -> id hiện tại (B3 ghi data/pha2/char_redirects.json), web chuyển hướng 301
    con.executescript("DROP TABLE IF EXISTS char_redirect; CREATE TABLE char_redirect(old_id TEXT PRIMARY KEY, new_id TEXT);")
    rp = os.path.join(ROOT, 'data', 'pha2', 'char_redirects.json')
    if os.path.exists(rp):
        con.executemany("INSERT INTO char_redirect VALUES(?,?)",
                        json.load(open(rp, encoding='utf-8'))['redirects'].items())
    # id thực thể đã gộp -> id hiện tại (B4 ghi data/pha2/ent_redirects.json)
    con.executescript("DROP TABLE IF EXISTS ent_redirect; CREATE TABLE ent_redirect(old_id TEXT PRIMARY KEY, new_id TEXT);")
    rp = os.path.join(ROOT, 'data', 'pha2', 'ent_redirects.json')
    if os.path.exists(rp):
        con.executemany("INSERT INTO ent_redirect VALUES(?,?)",
                        json.load(open(rp, encoding='utf-8'))['redirects'].items())
    con.commit()

    con.executescript("""
    DROP TABLE IF EXISTS web_char;
    CREATE TABLE web_char(
      id TEXT PRIMARY KEY, name TEXT, first_ro INTEGER, last_ro INTEGER, n_mentions INTEGER,
      gender TEXT, race TEXT, flags TEXT, death_ro INTEGER, death_note TEXT, death_low INTEGER);
    """)
    chars = con.execute("SELECT id, name, first_ro, last_ro, n_mentions, gender, race, flags FROM characters "
                        "WHERE flags NOT LIKE '%generic%'").fetchall()
    named = {c[0] for c in chars}
    death = {}
    for eid, ro, nv, audit, kind in con.execute(
            "SELECT entity_id, ro, new_value, audit, kind FROM state_changes WHERE attribute='status' "
            "AND entity_type='character' ORDER BY ro, id").fetchall():
        if (eid in named and eid not in death and nv and DEATH.search(nv) and not NOT_DEATH.search(nv)
                and not (audit and 'death_wrong' in audit)):
            death[eid] = (ro, nv, kind)
    rows = []
    for cid, name, f, l, m, g, r, fl in chars:
        d = death.get(cid)
        low = 1 if d and death_low(con, cid, d[0], d[2]) else 0      # không chắc chắn: xem death_low (B7)
        rows.append((cid, name, f, l, m, g, r, fl, d[0] if d else None, d[1] if d else None, low))
    con.executemany("INSERT INTO web_char VALUES(?,?,?,?,?,?,?,?,?,?,?)", rows)
    con.execute("CREATE INDEX web_char_first ON web_char(first_ro)")
    con.commit()
    con.execute("ANALYZE")
    con.commit()
    print(f"web_char: {len(rows)} nhân vật, {len(death)} có chương tử vong; {len(INDEXES)} index.")


if __name__ == '__main__':
    main()
