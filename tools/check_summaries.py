"""Kiểm tra file tóm tắt: JSON hợp lệ, đủ seq, đủ trường."""
import json, sys
from pathlib import Path
KEYS = {"seq","title","summary","characters","locations","realms","items","events"}
m = json.load(open("data/batches/manifest.json", encoding="utf-8"))
bad = 0
for b in m:
    p = Path(f"data/summaries/{b['name']}.json")
    if not p.exists(): continue
    try:
        d = json.load(open(p, encoding="utf-8"))
        seqs = [x["seq"] for x in d]
        assert seqs == list(range(b["first"], b["last"]+1)), "thiếu/lệch seq"
        assert all(KEYS <= set(x) for x in d), "thiếu trường"
    except Exception as e:
        bad += 1; print("LỖI", p.name, e)
print("đã xong", sum(Path(f"data/summaries/{b['name']}.json").exists() for b in m), "/", len(m), "lô; lỗi", bad)
