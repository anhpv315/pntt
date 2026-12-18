"""Pha 2 - B0: thứ tự đọc chương.

Đầu vào: data/index.json, data/audit/overrides.json (skip_seq, inserted_chapters,
merged_chapters), data/audit/goc_map.json.
Đầu ra: data/pha2/chapters_ordered.json

- Bỏ các seq trong skip_seq.
- read_order = thứ tự truyện (1..N): theo seq, trừ các seq chèn thêm
  (inserted_chapters) được đặt ngay sau after_seq.
- goc: số chương gốc (Qidian) của seq; goc_est dùng cho chống spoiler theo số gốc:
  seq không có số gốc (conf none) kế thừa số gốc lớn nhất của chương đứng trước.
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return json.load(f)


def main():
    index = load("data/index.json")
    ov = load("data/audit/overrides.json")
    goc_map = load("data/audit/goc_map.json")

    skip = set(int(s) for s in ov.get("skip_seq", {}))
    inserted = {int(k): int(v["after_seq"]) for k, v in ov.get("inserted_chapters", {}).items()}
    merged = {int(k): v for k, v in ov.get("merged_chapters", {}).items()}

    by_seq = {c["seq"]: c for c in index}
    base = [s for s in sorted(by_seq) if s not in skip and s not in inserted]
    after = {}
    for s, a in inserted.items():
        if s in skip:
            continue
        after.setdefault(a, []).append(s)

    order = []
    for s in base:
        order.append(s)
        for ins in sorted(after.get(s, [])):
            order.append(ins)
    missing_anchor = [a for a in after if a not in base]
    if missing_anchor:
        sys.exit(f"after_seq không nằm trong danh sách giữ lại: {missing_anchor}")

    out = []
    last_goc = 0
    problems = []
    for ro, s in enumerate(order, 1):
        c = by_seq[s]
        g = goc_map.get(str(s))
        if g is None:
            problems.append(s)
            g = {"goc": [], "conf": "none"}
        goc = g.get("goc") or []
        if goc:
            last_goc = max(last_goc, max(goc))
            goc_est = min(goc)
        else:
            goc_est = last_goc
        out.append({
            "read_order": ro,
            "seq": s,
            "title": c.get("title", ""),
            "label_num": c.get("label_num"),
            "goc": goc,
            "goc_est": goc_est,
            "goc_conf": g.get("conf", "none"),
            "chars": c.get("chars"),
            "file": c.get("file"),
            "merged": s in merged,
            "inserted": s in inserted,
        })

    if problems:
        sys.exit(f"seq thiếu trong goc_map: {problems[:20]} (tổng {len(problems)})")

    os.makedirs(os.path.join(ROOT, "data/pha2"), exist_ok=True)
    dst = os.path.join(ROOT, "data/pha2/chapters_ordered.json")
    with open(dst, "w", encoding="utf-8") as f:
        json.dump({
            "_doc": "Pha 2 B0. read_order = thứ tự truyện; khoá chương vẫn là seq. "
                    "goc_est: số chương gốc dùng cho chống spoiler (seq không có số gốc kế thừa chương trước).",
            "count": len(out),
            "skipped": sorted(skip),
            "chapters": out,
        }, f, ensure_ascii=False, indent=1)

    gocs = sorted({n for c in out for n in c["goc"]})
    print(f"giữ {len(out)} chương, bỏ {len(skip)} seq; chèn {sorted(inserted)}")
    print(f"số gốc phủ {len(gocs)} (min {gocs[0]}, max {gocs[-1]}); seq không số gốc: "
          f"{[c['seq'] for c in out if not c['goc']]}")
    non_mono = [(a["seq"], b["seq"]) for a, b in zip(out, out[1:])
                if a["goc"] and b["goc"] and min(b["goc"]) < max(a["goc"])]
    print(f"cặp kề có số gốc đi lùi: {len(non_mono)} {non_mono[:10]}")
    print("->", os.path.relpath(dst, ROOT))


if __name__ == "__main__":
    main()
