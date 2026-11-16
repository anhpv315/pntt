"""Thống kê offline: mốc cảnh giới + ứng viên tên riêng theo chương."""
import json, re, collections
from pathlib import Path
idx = json.load(open("data/index.json", encoding="utf-8"))
REALMS = ["Luyện Khí","Trúc Cơ","Kết Đan","Ngưng Đan","Nguyên Anh","Hóa Thần","Luyện Hư","Hợp Thể","Đại Thừa",
          "Độ Kiếp","Chân Tiên","Kim Tiên","Thái Ất","Đại La","Âm Hư","Dương Thực","Không Minh","Tụ Linh","Phàm Nhân"]
PLACES = ["Thất Huyền Môn","Hoàng Phong Cốc","Loạn Tinh Hải","Thiên Nam","Đại Tấn","Linh Giới","Tiên Giới",
          "Thiên Lan","Ma Giới","Nguyên Vũ","Man Hoang","Thần Phong"]
first = {}; per = collections.defaultdict(list)
names = collections.Counter(); name_first = {}; name_ch = collections.defaultdict(set)
NAME = re.compile(r"(?<![\.\!\?”“\"]\s)(?<!^)\b([A-ZĐÀ-Ỹ][a-zà-ỹ]+(?:\s[A-ZĐÀ-Ỹ][a-zà-ỹ]+){1,2})\b")
for e in idx:
    t = Path("data", e["file"]).read_text(encoding="utf-8")
    for k in REALMS + PLACES:
        c = t.count(k)
        if c:
            first.setdefault(k, e["seq"]); per[k].append((e["seq"], c))
    for m in set(NAME.findall(t)):
        name_ch[m].add(e["seq"])
    for m in NAME.findall(t): names[m] += 1
top = [{"name": n, "count": c, "first": min(name_ch[n]), "last": max(name_ch[n]), "chapters": len(name_ch[n])}
       for n, c in names.most_common(600)]
Path("data/stats").mkdir(exist_ok=True)
json.dump({"first_seen": first, "top_names": top}, open("data/stats/stats.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print(first)
for t in top[:40]: print(t["name"], t["count"], t["first"], t["last"])
