"""Pha 2 - B10 (bổ sung ngoại hình, G-067): dựng gói việc cho subagent trích ngoại hình.

Đối tượng: vật phẩm / sinh vật xuất hiện >= MIN_BATCHES lô (bỏ cờ generic) + nhân vật tên riêng chưa có
`appearance` trong character_profiles. Với mỗi đối tượng lấy tối đa MAX_SNIPS đoạn văn quanh tên (ưu tiên
chương xuất hiện sớm nhất, nơi truyện thường tả hình dáng, rồi rải đều phần sau).

Đọc data/pntt.db. Ghi data/audit/appearance/task_NN.json (mỗi file giao một subagent).
Dùng: python tools/pha2_b10_tasks.py [số_phần=16]
"""
import json
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data/pntt.db")
OUT = os.path.join(ROOT, "data/audit/appearance")
MIN_BATCHES = 3
MAX_SNIPS = 5
EARLY = 3              # số đoạn lấy ở các chương đầu
BEFORE, AFTER = 250, 450


def names_of(con, rid, main, is_char):
    if is_char:
        rows = con.execute("SELECT name FROM character_names WHERE char_id=?", (rid,)).fetchall()
    else:
        rows = con.execute("SELECT name FROM entity_names WHERE entity_id=?", (rid,)).fetchall()
    ns = {main} | {r[0] for r in rows}
    # tên quá ngắn dễ trùng chữ thường: chỉ giữ tên >= 2 âm tiết hoặc >= 4 ký tự
    ns = {n.strip() for n in ns if n and (len(n.split()) >= 2 or len(n) >= 4)}
    return sorted(ns, key=len, reverse=True)


def cand_chapters(con, names, ro0, ro1):
    """Các chương (ro, seq) trong [ro0, ro1] có nhắc một trong các tên (lọc bằng FTS5, cụm từ chính xác)."""
    seqs = set()
    for n in names:
        q = '"' + n.replace('"', '') + '"'
        try:
            seqs |= {r[0] for r in con.execute("SELECT rowid FROM chapters_fts WHERE chapters_fts MATCH ?", (q,))}
        except sqlite3.OperationalError:
            pass
    if not seqs:
        return []
    rows = con.execute(f"SELECT read_order, seq FROM chapters WHERE seq IN ({','.join(map(str, seqs))}) "
                       "AND read_order BETWEEN ? AND ? ORDER BY read_order", (ro0, ro1)).fetchall()
    return rows


def snippets(con, names, ro0, ro1):
    cands = cand_chapters(con, names, ro0, ro1)
    if not cands:
        return []
    pick = cands[:EARLY]
    rest = cands[EARLY:]
    k = MAX_SNIPS - len(pick)
    if rest and k > 0:
        step = len(rest) / k
        pick += [rest[min(len(rest) - 1, int(step * (i + 1)) - 1)] for i in range(k)]
    pat = re.compile("|".join(re.escape(n) for n in names))
    out = []
    for ro, seq in dict.fromkeys(pick):
        text = con.execute("SELECT text FROM chapters WHERE seq=?", (seq,)).fetchone()[0]
        m = pat.search(text)
        if not m:
            continue
        # chương đầu tiên: lấy thêm lần nhắc thứ hai nếu cách xa (hình dáng hay được tả ngay sau)
        spans = [(max(0, m.start() - BEFORE), min(len(text), m.end() + AFTER))]
        if not out:
            m2 = pat.search(text, spans[0][1])
            if m2:
                spans.append((max(spans[0][1], m2.start() - BEFORE), min(len(text), m2.end() + AFTER)))
        out.append({"seq": seq, "text": re.sub(r"\s+", " ", " … ".join(text[a:b] for a, b in spans)).strip()})
    return out


def main():
    parts = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    con = sqlite3.connect(DB)
    max_ro = con.execute("SELECT max(read_order) FROM chapters").fetchone()[0]
    targets = []
    for eid, etype, name, f, l in con.execute(
            "SELECT id, etype, name, first_ro, last_ro FROM entities WHERE etype IN ('item','creature') "
            "AND n_batches>=? AND coalesce(flags,'') NOT LIKE '%generic%' ORDER BY first_ro", (MIN_BATCHES,)):
        targets.append((eid, etype, name, f or 1, l or max_ro, False))
    for cid, name, f, l in con.execute(
            "SELECT w.id, w.name, c.first_ro, c.last_ro FROM web_char w JOIN characters c ON c.id=w.id "
            "WHERE NOT EXISTS(SELECT 1 FROM character_profiles p WHERE p.char_id=w.id AND p.appearance<>'') "
            "ORDER BY c.first_ro"):
        targets.append((cid, "character", name, f or 1, l or max_ro, True))

    jobs, empty = [], 0
    for rid, etype, name, f, l, is_char in targets:
        ns = names_of(con, rid, name, is_char)
        if not ns:
            empty += 1
            continue
        sn = snippets(con, ns, f, l)
        if not sn:
            empty += 1
            continue
        jobs.append({"id": rid, "type": etype, "name": name, "names": ns[:6], "snippets": sn})

    os.makedirs(OUT, exist_ok=True)
    for fn in os.listdir(OUT):
        if fn.startswith("task_"):
            os.remove(os.path.join(OUT, fn))
    # chia theo tổng độ dài cho đều
    buckets = [[] for _ in range(parts)]
    size = [0] * parts
    for j in sorted(jobs, key=lambda j: -sum(len(s["text"]) for s in j["snippets"])):
        i = size.index(min(size))
        buckets[i].append(j)
        size[i] += sum(len(s["text"]) for s in j["snippets"])
    for i, b in enumerate(buckets, 1):
        with open(os.path.join(OUT, f"task_{i:02d}.json"), "w", encoding="utf-8") as fh:
            json.dump(b, fh, ensure_ascii=False, indent=1)
    by = {}
    for j in jobs:
        by[j["type"]] = by.get(j["type"], 0) + 1
    print(f"{len(jobs)} đối tượng {by}, bỏ {empty} không tìm thấy tên trong văn bản; "
          f"{parts} phần, mỗi phần ~{max(size) // 1000}k ký tự")


if __name__ == "__main__":
    main()
