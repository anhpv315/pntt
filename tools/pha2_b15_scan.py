"""Pha 2 - B15 (rà ngoại hình G-076): dựng gói việc cho subagent từ MỌI đoạn có nhắc tên đối tượng.

Khác B10 (chỉ 5 đoạn mẫu): với mỗi đối tượng THIẾU ngoại hình, lấy các đoạn văn nhắc tên (FTS5 theo tên/tên gọi khác,
bỏ tên 1 âm tiết ngắn và tên trùng đối tượng khác) kèm đoạn kề; nếu vượt trần ký tự thì giữ đoạn có từ khoá ngoại hình
(điểm cao) rồi xếp lại theo thứ tự đọc.

Chạy:
  python tools/pha2_b15_scan.py list  <tier>            -> thống kê đối tượng của tier (không ghi file)
  python tools/pha2_b15_scan.py tasks <tier> [n_pilot]  -> data/audit/appearance/task_<tier>_NN.json
    tier: 1a = thiếu & nhắc >=3 lô | 1b = thiếu & nhắc đúng 2 lô | 2 = đối tượng chính đã có mô tả (task có `existing`)
    n_pilot > 0 -> chỉ ghi task_<tier>_P.json gồm n_pilot đối tượng rải đều theo loại (chạy thử)
Kết quả subagent: out_<tier>_NN.json ([{id, seq, text}], như B10) -> nạp bằng tools/pha2_b10_appearance.py.
"""
import json
import os
import re
import sqlite3
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data/pntt.db")
OUT = os.path.join(ROOT, "data/audit/appearance")
CAP = 12000          # ký tự tối đa cho 1 đối tượng
PARA_MAX = 650       # cắt mỗi đoạn
TASK_CHARS = 90000   # ký tự tối đa 1 file task
KW = re.compile(
    r"(hình dáng|dáng vẻ|bề ngoài|diện mạo|dung mạo|khuôn mặt|gương mặt|mặt mày|tướng mạo|đôi mắt|ánh mắt|mái tóc|tóc|"
    r"râu|làn da|da dẻ|thân hình|vóc dáng|cao chừng|cao khoảng|dài chừng|dài khoảng|to bằng|to chừng|lớn bằng|nhỏ bằng|"
    r"màu (?:xanh|đỏ|vàng|trắng|đen|tím|bạc|hồng|lục|lam|xám|nâu)|trông như|giống như|hình thù|hình tròn|hình chữ|"
    r"mặc|áo|bào|váy|đeo|sừng|cánh|vảy|móng|răng|đuôi|lông|đầu lâu|thân thể|khắc|hoa văn|lấp lánh|lóng lánh|"
    r"ánh sáng|toả|tỏa|bóng loáng|nhẵn|thô ráp|cổ kính|tuổi|thiếu nữ|thanh niên|trung niên|lão giả|tuấn tú|xinh đẹp|"
    r"dung nhan|mỹ nữ|béo|gầy|cao lớn|thấp bé)", re.I)


def fold(s):
    s = (s or "").replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower().strip()


def all_names(con):
    """name_fold -> {id} cho mọi đối tượng, để loại tên trùng."""
    owner = {}
    for rid, nm in con.execute("SELECT id, name FROM web_char"):
        owner.setdefault(fold(nm), set()).add(rid)
    for rid, nm in con.execute("SELECT char_id, name FROM character_names"):
        owner.setdefault(fold(nm), set()).add(rid)
    for rid, nm in con.execute("SELECT id, name FROM entities"):
        owner.setdefault(fold(nm), set()).add(rid)
    for rid, nm in con.execute("SELECT entity_id, name FROM entity_names"):
        owner.setdefault(fold(nm), set()).add(rid)
    # chỉ tính trùng giữa nhân vật / vật phẩm / sinh vật (c, i, x); trùng với công pháp, khái niệm... để agent tự phân biệt
    return {k: {i for i in v if i[:1] in "cix"} for k, v in owner.items()}


def good_names(con, rid, main, is_char, owner):
    if is_char:
        rows = con.execute("SELECT name FROM character_names WHERE char_id=?", (rid,)).fetchall()
    else:
        rows = con.execute("SELECT name FROM entity_names WHERE entity_id=?", (rid,)).fetchall()
    ns = {main} | {r[0] for r in rows}
    ns = {n.strip() for n in ns if n and (len(n.split()) >= 2 or len(n) >= 4)}
    ns = {n for n in ns if owner.get(fold(n), {rid}) <= {rid}}
    return sorted(ns, key=len, reverse=True)


def targets2(con):
    """Tier 2: đối tượng chính ĐÃ có mô tả (NV >=10 lô trừ Hàn Lập; SV/VP >=5 lô), bỏ đối tượng đã có Dòng đời."""
    skip = {r[0] for r in con.execute("SELECT DISTINCT subj_id FROM life_looks")}
    skip |= {r[0] for r in con.execute("SELECT DISTINCT subj_id FROM life_events")}
    skip.add("c00001")
    out = []
    for eid, et, name, f, l, nb in con.execute(
            "SELECT id, etype, name, first_ro, last_ro, n_batches FROM entities WHERE etype IN ('item','creature') "
            "AND coalesce(flags,'') NOT LIKE '%generic%' AND n_batches>=5 ORDER BY first_ro"):
        if eid not in skip:
            out.append((eid, et, name, f, l, False))
    for cid, name, f, l in con.execute(
            "SELECT w.id, w.name, c.first_ro, c.last_ro FROM web_char w JOIN characters c ON c.id=w.id ORDER BY c.first_ro"):
        nb = con.execute("SELECT count(DISTINCT batch) FROM character_mentions WHERE char_id=?", (cid,)).fetchone()[0]
        if nb >= 10 and cid not in skip:
            out.append((cid, "character", name, f, l, True))
    have = {r[0] for r in con.execute("SELECT DISTINCT ref_id FROM appearances WHERE trim(text)<>''")}
    have |= {r[0] for r in con.execute("SELECT DISTINCT char_id FROM character_profiles WHERE appearance<>''")}
    return [t for t in out if t[0] in have]


def existing(con, rid):
    ro_seq = dict(con.execute("SELECT read_order, seq FROM chapters"))
    rows = [(r[0], r[1]) for r in con.execute("SELECT ro, appearance FROM character_profiles WHERE char_id=? AND appearance<>'' ORDER BY ro", (rid,))]
    rows += [(r[0], r[1]) for r in con.execute("SELECT ro, text FROM appearances WHERE ref_id=? AND trim(text)<>'' ORDER BY ro", (rid,))]
    seen, out = set(), []
    for ro, t in sorted(rows):
        k = t.strip().lower()
        if k not in seen:
            seen.add(k)
            out.append({"seq": ro_seq.get(ro), "text": t.strip()[:300]})
    return out[:12]


def targets(con, tier):
    if tier == "2":
        return targets2(con)
    lo, hi = (3, 10 ** 6) if tier == "1a" else (2, 2)
    have = {r[0] for r in con.execute("SELECT DISTINCT ref_id FROM appearances WHERE trim(text)<>''")}
    have |= {r[0] for r in con.execute("SELECT DISTINCT subj_id FROM life_looks")}
    out = []
    for eid, et, name, f, l, nb in con.execute(
            "SELECT id, etype, name, first_ro, last_ro, n_batches FROM entities WHERE etype IN ('item','creature') "
            "AND coalesce(flags,'') NOT LIKE '%generic%' ORDER BY first_ro"):
        if eid not in have and lo <= (nb or 0) <= hi:
            out.append((eid, et, name, f, l, False))
    for cid, name, f, l in con.execute(
            "SELECT w.id, w.name, c.first_ro, c.last_ro FROM web_char w JOIN characters c ON c.id=w.id "
            "WHERE NOT EXISTS(SELECT 1 FROM character_profiles p WHERE p.char_id=w.id AND p.appearance<>'') "
            "ORDER BY c.first_ro"):
        nb = con.execute("SELECT count(DISTINCT batch) FROM character_mentions WHERE char_id=?", (cid,)).fetchone()[0]
        if cid not in have and lo <= nb <= hi:
            out.append((cid, "character", name, f, l, True))
    return out


def mention_paras(con, names, ro0, ro1):
    seqs = set()
    for n in names:
        q = '"' + n.replace('"', "") + '"'
        try:
            seqs |= {r[0] for r in con.execute("SELECT rowid FROM chapters_fts WHERE chapters_fts MATCH ?", (q,))}
        except sqlite3.OperationalError:
            pass
    if not seqs:
        return []
    pat = re.compile("|".join(re.escape(n) for n in names), re.I)
    paras = []
    rows = con.execute(f"SELECT seq, read_order, text FROM chapters WHERE seq IN ({','.join(map(str, seqs))}) "
                       "AND read_order BETWEEN ? AND ? ORDER BY read_order", (ro0 or 1, ro1 or 10 ** 9)).fetchall()
    for seq, ro, text in rows:
        ps = [p.strip() for p in text.split("\n") if p.strip()]
        i = 0
        while i < len(ps):
            if pat.search(ps[i]):
                chunk = ps[i][:PARA_MAX]
                if i + 1 < len(ps) and len(ps[i]) < 300:
                    chunk += " ⏎ " + ps[i + 1][:PARA_MAX]
                    i += 1
                paras.append((seq, ro, chunk))
            i += 1
    return paras


def pick(paras):
    if sum(len(p[2]) for p in paras) <= CAP:
        return paras
    ranked = sorted(range(len(paras)), key=lambda i: (-len(KW.findall(paras[i][2])), i))
    keep, used = set(), 0
    for i in ranked:
        n = len(paras[i][2])
        if used + n > CAP:
            continue
        keep.add(i)
        used += n
    return [paras[i] for i in sorted(keep)]


def build(con, tier):
    owner = all_names(con)
    jobs, skipped = [], []
    import glob
    done = set()
    for fn in glob.glob(os.path.join(OUT, f"out_{tier}*.json")):
        done |= {r.get("id") for r in json.load(open(fn, encoding="utf-8"))}
    for rid, et, name, f, l, is_char in targets(con, tier):
        if rid in done:
            continue
        ns = good_names(con, rid, name, is_char, owner)
        if not ns:
            skipped.append((rid, name, "không có tên dò được"))
            continue
        paras = mention_paras(con, ns, f, l)
        if not paras:
            skipped.append((rid, name, "không thấy đoạn nhắc tên"))
            continue
        chosen = pick(paras)
        by = {}
        for seq, ro, ch in chosen:
            by.setdefault(seq, []).append(ch)
        job = {"id": rid, "type": et, "name": name, "names": ns[:6], "n_paras_total": len(paras),
               "snippets": [{"seq": s, "text": " … ".join(v)} for s, v in by.items()]}
        if tier == "2":
            job["existing"] = existing(con, rid)
        jobs.append(job)
    return jobs, skipped


def size(j):
    return sum(len(s["text"]) for s in j["snippets"])


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("list", "tasks"):
        print(__doc__)
        return
    cmd, tier = sys.argv[1], sys.argv[2]
    con = sqlite3.connect(DB)
    jobs, skipped = build(con, tier)
    by = {}
    for j in jobs:
        by[j["type"]] = by.get(j["type"], 0) + 1
    tot = sum(size(j) for j in jobs)
    print(f"tier {tier}: {len(jobs)} đối tượng {by}, ~{tot // 1000}k ký tự; bỏ {len(skipped)}")
    for s in skipped[:8]:
        print("  bỏ:", s)
    if cmd == "list":
        return
    os.makedirs(OUT, exist_ok=True)
    pilot = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    for fn in os.listdir(OUT):
        if fn.startswith(f"task_{tier}_") and fn != f"task_{tier}_P.json":
            os.remove(os.path.join(OUT, fn))
    if pilot:
        groups = {}
        for j in jobs:
            groups.setdefault(j["type"], []).append(j)
        sel = []
        while len(sel) < pilot and any(groups.values()):
            for t in list(groups):
                if groups[t] and len(sel) < pilot:
                    g = groups[t]
                    sel.append(g.pop(len(g) // 2))
        json.dump(sel, open(os.path.join(OUT, f"task_{tier}_P.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"pilot: {[(j['id'], j['name'], size(j)) for j in sel]}")
        return
    parts, cur, cs = [], [], 0
    for j in sorted(jobs, key=lambda j: j["id"]):
        if cur and cs + size(j) > TASK_CHARS:
            parts.append(cur)
            cur, cs = [], 0
        cur.append(j)
        cs += size(j)
    if cur:
        parts.append(cur)
    for i, p in enumerate(parts, 1):
        json.dump(p, open(os.path.join(OUT, f"task_{tier}_{i:02d}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(parts)} file task")


if __name__ == "__main__":
    main()
