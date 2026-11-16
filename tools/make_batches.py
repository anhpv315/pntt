"""Chia chương thành lô <= MAX ký tự (chương dài được giữ riêng) và ghi manifest."""
import json
from pathlib import Path
MAX = 70000
idx = json.load(open("data/index.json", encoding="utf-8"))
batches, cur, size = [], [], 0
for e in idx:
    if cur and size + e["chars"] > MAX:
        batches.append(cur); cur, size = [], 0
    cur.append(e["seq"]); size += e["chars"]
if cur: batches.append(cur)
out = []
for i, b in enumerate(batches, 1):
    name = f"{b[0]:04d}-{b[-1]:04d}"
    out.append({"batch": i, "name": name, "first": b[0], "last": b[-1], "count": len(b),
                "chars": sum(idx[s-1]["chars"] for s in b),
                "done": Path(f"data/summaries/{name}.json").exists()})
json.dump(out, open("data/batches/manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "lô; trung bình", sum(o["count"] for o in out)/len(out), "chương/lô")
