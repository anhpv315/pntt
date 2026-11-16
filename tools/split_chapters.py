"""Chia file truyện thành từng chương + tạo index.json."""
import json, re, sys, unicodedata
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "Pham Nhan Tu Tien Full 2446c.txt")
OUT = Path("data/chapters"); OUT.mkdir(parents=True, exist_ok=True)
HEAD = re.compile(r"^\s*Chương\s+(\d+)\s*:?\s*(.*)$")

lines = unicodedata.normalize("NFC", SRC.read_text(encoding="utf-8-sig")).splitlines()
starts = [(i, HEAD.match(l)) for i, l in enumerate(lines) if HEAD.match(l)]
index = []
for k, (i, m) in enumerate(starts):
    end = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
    body = [l.strip() for l in lines[i + 1:end]]
    text = "\n\n".join(l for l in body if l)
    seq = k + 1
    num, title = int(m.group(1)), m.group(2).strip()
    name = f"{seq:04d}.txt"
    (OUT / name).write_text(f"Chương {num}: {title}\n\n{text}\n", encoding="utf-8")
    index.append({"seq": seq, "label_num": num, "title": title, "file": f"chapters/{name}",
                  "src_line": i + 1, "chars": len(text)})

prev = 0
for e in index:
    if e["label_num"] != prev + 1:
        e["note"] = f"số chương gốc bất thường (trước đó {prev})"
    prev = e["label_num"]
Path("data/index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(index), "chapters;", sum("note" in e for e in index), "irregular")
