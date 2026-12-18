"""Pha 2 - B3: dựng gói việc duyệt ghép nhân vật cho pntt-audit chế độ B3.

Đọc data/pha2/characters.json, data/pha2/b3_review.json, data/extract/*.json.
Ghi data/audit/b3/tasks_<phần>.json (mỗi phần giao một subagent).
"""
import glob
import json
import os
import unicodedata
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data/audit/b3")


def fold(s):
    s = (s or "").replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower().strip()


def main():
    chars = json.load(open(os.path.join(ROOT, "data/pha2/characters.json"), encoding="utf-8"))["characters"]
    review = json.load(open(os.path.join(ROOT, "data/pha2/b3_review.json"), encoding="utf-8"))
    by_id = {c["id"]: c for c in chars}

    # mô tả theo (batch, name)
    desc = {}
    for p in glob.glob(os.path.join(ROOT, "data/extract/*.json")):
        d = json.load(open(p, encoding="utf-8"))
        for c in d.get("characters", []):
            desc[(d.get("batch"), (c.get("name") or "").strip())] = (
                (c.get("description") or "")[:200], [h[:120] for h in (c.get("identity_hints") or [])[:3]])

    name_index = defaultdict(list)
    for c in chars:
        for n in c["names"]:
            name_index[n.lower()].append(c["id"])

    def card(cid, max_m=8):
        c = by_id[cid]
        ms = sorted(c["mentions"], key=lambda m: m["first_chapter"])
        pick = ms if len(ms) <= max_m else ms[:max_m // 2] + ms[-max_m // 2:]
        return {"id": cid, "name": c["name"], "names": c["names"], "aliases": c["aliases"][:10],
                "n_batches": c["n_batches"], "first_seq": ms[0]["first_chapter"], "last_seq": ms[-1]["first_chapter"],
                "flags": c["flags"],
                "samples": [{"batch": m["batch"], "name": m["name"], "seq": m["first_chapter"],
                             "description": desc.get((m["batch"], m["name"]), ("", []))[0],
                             "hints": desc.get((m["batch"], m["name"]), ("", []))[1]} for m in pick]}

    def ids_for(name):
        return name_index.get(name.lower(), [])

    os.makedirs(OUT, exist_ok=True)
    tasks = {}

    tasks["p1_multi_name"] = [{"task": "multi_name", "character": card(m["id"], 12)} for m in review["multi_name"]]

    p2 = []
    seen = set()
    for r in review["alias_cooccur"]:
        a, b = r["clash"]
        k = tuple(sorted((a, b)))
        if k in seen:
            continue
        seen.add(k)
        ia, ib = ids_for(a)[:2], ids_for(b)[:2]
        if ia and ib:
            p2.append({"task": "alias_cooccur", "pair": [a, b], "same_batches": r["same_batches"],
                       "a": [card(i) for i in ia], "b": [card(i) for i in ib]})
    proper = [c for c in chars if "generic" not in c["flags"]]
    by_fold = defaultdict(list)
    for c in proper:
        by_fold[fold(c["name"])].append(c["id"])
    for ids in by_fold.values():
        if len(ids) > 1:
            p2.append({"task": "spelling_variant", "candidates": [card(i) for i in ids]})
    tasks["p2_alias_spelling"] = p2

    tasks["p3_reappear"] = []
    for r in review["reappear_after_death"]:
        ids = [c["id"] for c in proper if fold(c["name"]) == fold(r["key"]) or r["key"] in [n.lower() for n in c["names"]]]
        if ids:
            tasks["p3_reappear"].append({"task": "reappear_after_death", "key": r["key"],
                                         "death_seq_approx": r["death_read_order"],
                                         "reappear_seq_approx": r["reappear_read_order"], "character": card(ids[0], 14)})

    gaps_note = ("Đọc agent-logs/gaps.md, các mục {}. Mỗi cặp/nhóm tên được nêu là 'nghi trùng', '=' hay "
                 "'gộp/tách' thì tra trong data/pha2/characters.json (trường names/aliases) để biết hiện đang gộp "
                 "hay tách, rồi quyết định theo bằng chứng chương gốc.")
    tasks["p4_gaps_a"] = [{"task": "gaps_list", "instruction": gaps_note.format("G-011, G-018, G-024, G-025")}]
    tasks["p5_gaps_b"] = [{"task": "gaps_list", "instruction": gaps_note.format(
        "G-028, G-030, G-031, G-032, G-033, G-034, G-035 (bỏ qua khối seq 1808-1870 vì đã skip)")}]

    for k, v in tasks.items():
        with open(os.path.join(OUT, f"tasks_{k}.json"), "w", encoding="utf-8") as f:
            json.dump({"part": k, "items": v}, f, ensure_ascii=False, indent=1)
        print(k, len(v), "mục,", os.path.getsize(os.path.join(OUT, f"tasks_{k}.json")) // 1024, "KB")


if __name__ == "__main__":
    main()
