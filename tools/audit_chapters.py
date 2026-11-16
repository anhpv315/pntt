"""Rà soát việc chia/đánh số chương từ nguồn. Ghi data/audit/chapter_audit.json.

Phân loại mỗi điểm bất thường:
  gap            số in nhảy cách (thiếu số) -> chương có thể bị mất hoặc gộp vào chương dài
  dup_label      hai chương liền nhau cùng số in nhưng nội dung khác -> gõ nhầm số
  dup_content    hai chương có nội dung trùng >= 80% đoạn -> bản sao, có thể mất chương thật
  typo_label     số in nhỏ hơn số trước nhiều (vd 155 thay cho 1545)
  split_part     tiêu đề có (Thượng/Trung/Hạ) hoặc (1)(2)(3) -> một chương chia nhiều phần
  oversize       chương dài > 3 lần trung vị -> nghi gộp nhiều chương không có tiêu đề
Mỗi điểm kèm `head`/`tail`: 300 ký tự cuối chương trước và đầu chương sau để rà tính liền mạch.
"""
import json, re, statistics
from pathlib import Path

idx = json.load(open("data/index.json", encoding="utf-8"))
txt = {e["seq"]: Path("data", e["file"]).read_text(encoding="utf-8").split("\n\n", 1)[-1] for e in idx}
med = statistics.median(e["chars"] for e in idx)
SPLIT = re.compile(r"\((?:thượng|trung|hạ|\d+)\)|\(\s*\d+\s*\)\s*$", re.I)
out = []


def snippet(seq):
    t = txt.get(seq, "")
    return {"tail": t[-300:].replace("\n", " "), "head": txt.get(seq + 1, "")[:300].replace("\n", " ")}


for i, e in enumerate(idx):
    prev = idx[i - 1] if i else None
    items = []
    if prev:
        d = e["label_num"] - prev["label_num"]
        if d == 0:
            sa = set(txt[prev["seq"]].split("\n\n")); sb = set(txt[e["seq"]].split("\n\n"))
            ratio = len(sa & sb) / max(1, min(len(sa), len(sb)))
            items.append({"type": "dup_content" if ratio >= 0.8 else "dup_label",
                          "detail": f"cùng số {e['label_num']} với seq {prev['seq']}; trùng đoạn {ratio:.0%}"})
        elif d < 0 or d > 100:
            items.append({"type": "typo_label", "detail": f"số in {e['label_num']} sau {prev['label_num']}"})
        elif d > 1:
            items.append({"type": "gap", "detail": f"thiếu số in {prev['label_num'] + 1}..{e['label_num'] - 1}"})
    if SPLIT.search(e["title"]):
        items.append({"type": "split_part", "detail": e["title"]})
    if e["chars"] > 3 * med:
        items.append({"type": "oversize", "detail": f"{e['chars']} ký tự (~{e['chars'] / med:.1f}x trung vị)"})
    for it in items:
        out.append({"seq": e["seq"], "label_num": e["label_num"], "title": e["title"], **it, "snippet_before": snippet(e["seq"] - 1) if prev else None})

Path("data/audit").mkdir(exist_ok=True)
json.dump(out, open("data/audit/chapter_audit.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
from collections import Counter
print(Counter(o["type"] for o in out))
for o in out:
    if o["type"] in ("dup_content", "typo_label"):
        print(o["type"], o["seq"], o["label_num"], o["title"][:40], "|", o["detail"])
