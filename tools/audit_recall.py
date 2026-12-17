"""Ước lượng độ phủ tên riêng: cụm từ viết hoa (>=2 chữ) xuất hiện >=2 lần trong lô
có nằm trong JSON trích xuất (bất kỳ chỗ nào) không. Ghi data/audit/recall.json."""
import json, re, unicodedata, sys
from collections import Counter
from pathlib import Path
nfc = lambda s: unicodedata.normalize("NFC", s)
manifest = json.load(open("data/batches/manifest.json", encoding="utf8"))
skip = {int(k) for k in json.load(open("data/audit/overrides.json", encoding="utf8"))["skip_seq"]}
CAP = r"[A-ZÀ-Ỹ][\wà-ỹ]*"
PAT = re.compile(rf"(?<![\w.!?“\"]\s)(?<!^)\b({CAP}(?:\s+{CAP}){{1,3}})")
STOP = {"Hàn Lập", "Lập", "Chương"}
res = []
for b in manifest:
    p = Path(f"data/extract/{b['name']}.json")
    if not p.exists():
        continue
    blob = nfc(p.read_text(encoding="utf8")).lower()
    cnt = Counter()
    for s in range(b["first"], b["last"] + 1):
        if s in skip:
            continue
        raw = nfc(Path(f"data/chapters/{s:04d}.txt").read_text(encoding="utf8"))
        for line in raw.splitlines()[1:]:
            toks = re.findall(r"[\w]+|[^\w\s]", line)
            run, prev = [], "."
            for t in toks + ["."]:
                if t[:1].isalpha() and t[:1].isupper() and prev not in (".", "!", "?", "“", '"', ":", "…"):
                    run.append(t)
                else:
                    if 2 <= len(run) <= 4:
                        cnt[" ".join(run)] += 1
                    run = []
                    if t[:1].isalpha() and t[:1].isupper():
                        pass
                prev = t if not run else prev
    names = [n for n, c in cnt.items() if c >= 2 and n not in STOP and not n.startswith(("Dịch", "Biên", "Nguồn"))]
    if not names:
        continue
    miss = [n for n in names if n.lower() not in blob]
    res.append({"lot": b["name"], "first": b["first"], "names": len(names), "miss": len(miss),
                "recall": round(1 - len(miss) / len(names), 2),
                "top_miss": sorted(miss, key=lambda n: -cnt[n])[:8]})
Path("data/audit/recall.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf8")
bands = {}
for r in res:
    k = r["first"] // 200 * 200
    bands.setdefault(k, []).append(r["recall"])
for k in sorted(bands):
    v = bands[k]; print(f"seq {k:4d}-{k+199:4d}: {len(v):3d} lô, recall TB {sum(v)/len(v):.2f}, thấp nhất {min(v):.2f}")
low = sorted(res, key=lambda r: r["recall"])[:12]
for r in low:
    print(r["lot"], r["recall"], r["names"], r["top_miss"])
