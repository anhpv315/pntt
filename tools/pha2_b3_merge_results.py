"""Pha 2 - B3: gộp kết quả pntt-audit B3 (data/audit/b3/result_*.json) -> data/audit/char_merges.json.

Kiểm schema tối thiểu, gắn nguồn (part), thống kê theo kind/confidence. B3 (pha2_b3_characters.py) chỉ áp
dụng merge/split/split_at/keep_separate có confidence high|medium, và mọi pseudonym/same_person/death_wrong.
"""
import glob
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KINDS = {"merge": ["names"], "split": ["from_character", "names"], "split_at": ["name", "from_seq"],
         "pseudonym": ["name", "of"], "keep_separate": ["names"], "possibly_same_as": ["names"],
         "same_person": ["name"], "death_wrong": ["name"]}


# Quyết định của phiên chính (không phải subagent).
MANUAL = [
    {"kind": "pseudonym", "name": "Nguyệt tiên tử", "of": "Nam Cung Uyển", "seq_from": 2380, "seq_to": 2446,
     "evidence": "p2/p5: seq 2385-2387 'Nguyệt tiên tử' là Nam Cung Uyển; Văn Tư Nguyệt cũng gọi vậy ở seq 423-623",
     "part": "manual"},
]


def main():
    out, bad, stat = [], [], Counter()
    for p in sorted(glob.glob(os.path.join(ROOT, "data/audit/b3/result_*.json"))):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        part = d.get("part") or os.path.basename(p)
        for x in d.get("decisions", []):
            k = x.get("kind")
            if k not in KINDS or any(not x.get(f) for f in KINDS[k]):
                bad.append({"part": part, "decision": x})
                continue
            x["part"] = part
            out.append(x)
            stat[(k, x.get("confidence", "-"))] += 1
    out += MANUAL
    # mâu thuẫn: cặp tên vừa merge vừa keep_separate/split -> bỏ merge (giữ riêng an toàn hơn)
    def n(x):
        return " ".join((x or "").lower().split())
    apart = set()
    for x in out:
        if x["kind"] == "keep_separate" and x.get("confidence") in ("high", "medium"):
            ns = [n(a) for a in x["names"]]
            apart |= {frozenset((a, b)) for a in ns for b in ns if a != b}
        if x["kind"] == "split" and x.get("confidence") in ("high", "medium"):
            apart |= {frozenset((n(x["from_character"]), n(b))) for b in x["names"]}
    conflicts = []
    for x in out:
        if x["kind"] == "merge":
            ns = [n(a) for a in x["names"]]
            bad_pairs = [sorted(p) for p in {frozenset((a, b)) for a in ns for b in ns if a != b} & apart]
            if bad_pairs:
                x["conflict"] = bad_pairs
                x["confidence_original"] = x.get("confidence")
                x["confidence"] = "conflict"
                conflicts.append({"names": x["names"], "pairs": bad_pairs, "part": x["part"]})
    with open(os.path.join(ROOT, "data/audit/char_merges.json"), "w", encoding="utf-8") as f:
        json.dump({"_doc": "Quyết định ghép/tách nhân vật (pntt-audit B3, subagent Sonnet đọc chương gốc). "
                           "Pha 2 B3 áp dụng high|medium. confidence='conflict' = merge mâu thuẫn với "
                           "keep_separate/split nên không áp dụng.", "decisions": out, "conflicts": conflicts,
                   "invalid": bad},
                  f, ensure_ascii=False, indent=1)
    print(f"hợp lệ {len(out)}, lỗi schema {len(bad)}, merge mâu thuẫn bị bỏ {len(conflicts)}")
    for c in conflicts:
        print("   mâu thuẫn:", c["part"], c["names"], c["pairs"])
    for (k, c), n in sorted(stat.items()):
        print(f"  {k:17s} {c:7s} {n}")


if __name__ == "__main__":
    main()
