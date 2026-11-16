"""In N lô chưa trích xuất xong (chưa có data/extract/<lô>.json), theo thứ tự.
Dùng: python tools/next_batches.py [N=10]
Mỗi dòng: <tên_lô> <chương_đầu> <chương_cuối>
"""
import json, sys
from pathlib import Path

n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
manifest = json.load(open("data/batches/manifest.json", encoding="utf-8"))
todo = [b for b in manifest if not Path(f"data/extract/{b['name']}.json").exists()]
print(f"# còn {len(todo)}/{len(manifest)} lô chưa làm", file=sys.stderr)
for b in todo[:n]:
    print(b["name"], b["first"], b["last"])
