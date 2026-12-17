"""Quét trùng lặp nội dung giữa các chương (shingle 8 từ, lấy mẫu theo hash).
Ghi data/audit/dup_chapters.json: các cặp (a, b) không kề nhau có tỉ lệ shingle chung cao."""
import json, re, unicodedata, zlib
from pathlib import Path
from collections import defaultdict
K, MOD = 8, 6
sh = {}
for p in sorted(Path("data/chapters").glob("*.txt")):
    s = int(p.stem)
    w = re.sub(r"[^\w\s]", " ", unicodedata.normalize("NFC", p.read_text(encoding="utf-8")).lower()).split()
    hs = {zlib.crc32(" ".join(w[i:i + K]).encode()) for i in range(len(w) - K + 1)}
    sh[s] = {h for h in hs if h % MOD == 0}
inv = defaultdict(list)
for s, hs in sh.items():
    for h in hs:
        inv[h].append(s)
cnt = defaultdict(int)
for h, ss in inv.items():
    if len(ss) > 20:
        continue
    for i in range(len(ss)):
        for j in range(i + 1, len(ss)):
            cnt[(ss[i], ss[j])] += 1
pairs = []
for (a, b), c in cnt.items():
    if b - a < 2:
        continue
    fa, fb = c / max(1, len(sh[a])), c / max(1, len(sh[b]))
    if max(fa, fb) >= 0.3:
        pairs.append({"a": a, "b": b, "share_a": round(fa, 2), "share_b": round(fb, 2)})
pairs.sort(key=lambda x: (x["a"], x["b"]))
Path("data/audit/dup_chapters.json").write_text(json.dumps(pairs, indent=1), encoding="utf-8")
print(len(pairs), "cặp")
# gom khối: cặp có hiệu b-a gần giống nhau và a liên tiếp
pairs2 = sorted(pairs, key=lambda x: (x["b"] - x["a"], x["a"]))
blocks = []
for p in sorted(pairs, key=lambda x: x["a"]):
    for bl in blocks:
        if abs((p["b"] - p["a"]) - bl["off"]) <= 8 and p["a"] - bl["a1"] <= 3:
            bl["a1"] = max(bl["a1"], p["a"]); bl["b0"] = min(bl["b0"], p["b"]); bl["b1"] = max(bl["b1"], p["b"]); bl["n"] += 1
            break
    else:
        blocks.append({"a0": p["a"], "a1": p["a"], "b0": p["b"], "b1": p["b"], "off": p["b"] - p["a"], "n": 1})
for bl in blocks:
    print(f"seq {bl['a0']}-{bl['a1']}  ~  seq {bl['b0']}-{bl['b1']}  ({bl['n']} cặp)")
