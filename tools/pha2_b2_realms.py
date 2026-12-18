"""Pha 2 - B2: thang cảnh giới.

Phân tích mọi chuỗi cảnh giới (realms[].name và state_changes cultivation new_value/old_value)
thành: path (hệ tu luyện), realm (bậc chính), rank, stage (tầng), flags.
Không quy đổi chéo giữa các hệ khi truyện không nói rõ.

Đầu ra:
  data/pha2/realm_aliases.json  (chuỗi gốc -> kết quả phân tích, kèm số lần gặp)
  DB: realms(id, path, name, rank, world), realm_alias(raw, realm_id, stage, stage_rank, flags)
"""
import glob
import json
import os
import re
import sqlite3
import unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (id, path, tên chuẩn, rank trong path, giới, mẫu nhận diện)
SCALE = [
    ("pham", "tu tiên", "Phàm nhân", 0, "Nhân giới", [r"phàm nhân", r"người thường"]),
    ("luyen_khi", "tu tiên", "Luyện Khí", 1, "Nhân giới", [r"luyện khí"]),
    ("truc_co", "tu tiên", "Trúc Cơ", 2, "Nhân giới", [r"trúc cơ"]),
    ("ket_dan", "tu tiên", "Kết Đan", 3, "Nhân giới", [r"kết đan", r"kim đan", r"giả đan"]),
    ("nguyen_anh", "tu tiên", "Nguyên Anh", 4, "Nhân giới", [r"nguyên anh"]),
    ("hoa_than", "tu tiên", "Hóa Thần", 5, "Nhân giới", [r"hóa thần"]),
    ("luyen_hu", "tu tiên", "Luyện Hư", 6, "Linh giới", [r"luyện hư"]),
    ("hop_the", "tu tiên", "Hợp Thể", 7, "Linh giới", [r"hợp thể"]),
    ("dai_thua", "tu tiên", "Đại Thừa", 8, "Linh giới", [r"đại thừa"]),
    ("do_kiep", "tu tiên", "Độ Kiếp", 9, "Linh giới", [r"độ kiếp kỳ"]),
    ("chan_tien", "tu tiên", "Chân Tiên", 10, "Tiên giới", [r"chân tiên"]),
    ("huyen_tien", "tu tiên", "Huyền Tiên", 11, "Tiên giới", [r"huyền tiên"]),
    ("kim_tien", "tu tiên", "Kim Tiên", 12, "Tiên giới", [r"kim tiên"]),
    ("thai_at", "tu tiên", "Thái Ất", 13, "Tiên giới", [r"thái ất"]),
    ("dai_la", "tu tiên", "Đại La", 14, "Tiên giới", [r"đại la"]),
    ("tien_nhan", "tu tiên", "Tiên nhân (chung)", 10, "Tiên giới", [r"tiên nhân"]),
    ("nguy_tien", "tu tiên", "Ngụy Tiên", 9, "Linh giới", [r"ngụy tiên"]),
    # Ma tộc
    ("ma_tuong", "ma tộc", "Ma tướng", 1, "Ma giới", [r"ma tướng"]),
    ("ma_soai", "ma tộc", "Ma soái", 2, "Ma giới", [r"ma soái"]),
    ("ma_vuong", "ma tộc", "Ma vương", 3, "Ma giới", [r"ma vương"]),
    ("ma_ton", "ma tộc", "Ma tôn", 4, "Ma giới", [r"ma tôn"]),
    ("thanh_to", "ma tộc", "Thánh Tổ", 5, "Ma giới", [r"thánh tổ", r"thủy tổ", r"ma tổ"]),
    # Linh tộc / dị tộc Linh giới
    ("thuong_toc", "linh tộc", "Thượng tộc (giai)", 1, "Linh giới", [r"thượng tộc"]),
    ("thanh_giai", "linh tộc", "Thánh giai", 2, "Linh giới", [r"thánh giai", r"thánh tộc"]),
    # Linh binh / thần tướng (Linh giới)
    ("linh_tuong", "linh binh", "Linh Tướng", 1, "Linh giới", [r"linh tướng", r"linh tương", r"thần tướng"]),
    ("linh_suat", "linh binh", "Linh Suất", 2, "Linh giới", [r"linh suất"]),
    # Luyện thể
    ("luyen_the", "luyện thể", "Luyện thể", 1, "", [r"luyện thể"]),
    # Huyết mạch linh thú (bậc dòng máu, không phải cảnh giới tu luyện)
    ("chan_linh", "huyết mạch", "Chân Linh", 3, "", [r"chân linh"]),
    ("thanh_linh", "huyết mạch", "Thánh Linh", 2, "", [r"thánh linh"]),
    ("huyen_linh", "huyết mạch", "Huyền Linh", 1, "", [r"huyền linh"]),
    # Yêu thú theo cấp
    ("yeu_cap", "yêu thú", "Yêu thú (cấp)", 1, "", [r"(\S+) cấp yêu", r"yêu thú (?:cấp|bậc) (\S+)", r"yêu (?:thú|tộc)? ?(\S+) cấp", r"^(nhất|nhị|tam|tứ|ngũ|lục|thất|bát|cửu|thập) cấp"]),
    ("yeu_vuong", "yêu thú", "Yêu vương", 2, "", [r"yêu vương"]),
    ("hoa_hinh", "yêu thú", "Hóa Hình", 1, "", [r"hóa hình"]),
]

STAGES = [("đại viên mãn", 4), ("viên mãn", 4), ("đỉnh phong", 4), ("đỉnh giai", 4), ("đại thành", 4),
          ("đỉnh", 4), ("hậu kỳ", 3), ("trung kỳ", 2), ("sơ kỳ", 1)]

# Cờ khiến mục không được tính là "đã thực sự đạt" (dùng cho dòng thời gian, lần đầu đạt bậc).
UNRELIABLE = {"disguise", "sealed", "part", "hearsay", "near", "uncertain", "min"}

NUM = {"nhất": 1, "nhị": 2, "tam": 3, "tứ": 4, "ngũ": 5, "lục": 6, "thất": 7, "bát": 8, "cửu": 9, "thập": 10}


def norm(s):
    s = unicodedata.normalize("NFC", s or "").lower().strip()
    for a, b in [("hoá", "hóa"), ("thuỷ", "thủy"), ("nguỵ", "ngụy"), ("kì", "kỳ")]:
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s)


TECH = re.compile(r"(công|quyết|khẩu quyết|thần quang|kinh)\b.*tầng|tầng.*(công|quyết|khẩu quyết)|^(đỉnh phong )?tầng (thứ )?\w+$|^đệ \w+ tầng")
NOISE = {"-", "không rõ", "chưa rõ", "có pháp lực", "bản thể", "đã tiến giai", "chưa tiến giai", "giấu tu vi"}


def classify_other(raw):
    s = norm(raw)
    if s in NOISE:
        return "noise"
    if TECH.search(s):
        return "technique_level"
    return None


def parse(raw):
    s = norm(raw)
    flags = []
    if re.search(r"\(giả|giả dạng|giả trang|giả lộ|^giả |che giấu|giấu|ngụy trang|vẻ ngoài|bề ngoài|lộ ra ngoài", s):
        flags.append("disguise")
    if re.search(r"phong ấn|mất pháp lực|mất tu vi|tự tán|bị cấm|tổn hại|rớt cảnh giới|tụt", s):
        flags.append("sealed")
    if re.search(r"phân hồn|phân thân|hóa thân|pháp tướng|nguyên anh trưởng thành|nguyên anh (?:bị|ngưng tụ|thứ hai)|ngưng tụ lại|khôi lỗi", s):
        flags.append("part")
    if re.search(r"tin đồn|theo lời|tự xưng|nghe nói|tưởng", s):
        flags.append("hearsay")
    if "trở lên" in s or "ít nhất" in s:
        flags.append("min")
    if "?" in s or "có thể" in s or "khoảng" in s or "tương đương" in s:
        flags.append("uncertain")
    if re.search(r"gần|sắp|chuẩn bị|bán bộ|trùng kích|đánh vào|đánh sâu|đột phá (?:lên|tới)|bế quan|kết đan thất bại|thất bại", s):
        flags.append("near")
    hits = []
    for rid, path, name, rank, world, pats in SCALE:
        for p in pats:
            m = re.search(p, s)
            if m:
                hits.append((m.start(), rid, m))
                break
    if not hits:
        return None
    hits.sort(key=lambda h: h[0])
    pos, rid, m = hits[0]
    if len(hits) > 1:
        flags.append("multi")
    stage, stage_rank = None, None
    m_tang = re.search(r"tầng (\d+|\w+)", s)
    for txt, r in STAGES:
        if txt in s:
            stage, stage_rank = txt, r
            break
    if stage is None and m_tang and rid == "luyen_khi":
        stage = "tầng " + m_tang.group(1)
    level = None
    if rid in ("yeu_cap",) and m.groups():
        level = NUM.get(m.group(1)) or (int(m.group(1)) if m.group(1).isdigit() else None)
    if rid == "thuong_toc":
        mg = re.search(r"(\S+) giai", s)
        if mg:
            level = NUM.get(mg.group(1)) or (int(mg.group(1)) if mg.group(1).isdigit() else None)
    return {"realm_id": rid, "stage": stage, "stage_rank": stage_rank, "level": level, "flags": flags}


def collect():
    with open(os.path.join(ROOT, "data/audit/overrides.json"), encoding="utf-8") as f:
        skip = set(int(s) for s in json.load(f)["skip_seq"])
    c = Counter()
    for p in glob.glob(os.path.join(ROOT, "data/extract/*.json")):
        with open(p, encoding="utf-8") as f:
            d = json.load(f)
        for r in d.get("realms", []):
            if r.get("first_chapter") not in skip:
                c[r.get("name", "").strip()] += 1
        for sc in d.get("state_changes", []):
            if sc.get("attribute") == "cultivation" and sc.get("chapter") not in skip:
                for k in ("new_value", "old_value"):
                    if sc.get(k):
                        c[sc[k].strip()] += 1
    c.pop("", None)
    return c


def main():
    raw = collect()
    out, unmapped, other = {}, Counter(), {}
    for s, n in raw.items():
        r = parse(s)
        if r is None:
            k = classify_other(s)
            if k:
                other[s] = {"kind": k, "count": n}
            else:
                unmapped[s] = n
        else:
            out[s] = dict(r, count=n)
    with open(os.path.join(ROOT, "data/pha2/realm_aliases.json"), "w", encoding="utf-8") as f:
        json.dump({"_doc": "B2: chuỗi cảnh giới -> realm_id/stage/flags. unmapped: chưa nhận diện.",
                   "scale": [{"id": a, "path": b, "name": c, "rank": d, "world": e} for a, b, c, d, e, _ in SCALE],
                   "aliases": out, "other": other, "unmapped": dict(unmapped.most_common())}, f, ensure_ascii=False, indent=1)

    con = sqlite3.connect(os.path.join(ROOT, "data/pntt.db"))
    con.executescript("""
    DROP TABLE IF EXISTS realm_alias; DROP TABLE IF EXISTS realms;
    CREATE TABLE realms(id TEXT PRIMARY KEY, path TEXT, name TEXT, rank INTEGER, world TEXT);
    CREATE TABLE realm_alias(raw TEXT PRIMARY KEY, realm_id TEXT REFERENCES realms(id),
      stage TEXT, stage_rank INTEGER, level INTEGER, flags TEXT, reliable INTEGER, count INTEGER);
    """)
    con.executemany("INSERT INTO realms VALUES(?,?,?,?,?)", [(a, b, c, d, e) for a, b, c, d, e, _ in SCALE])
    con.executemany("INSERT INTO realm_alias VALUES(?,?,?,?,?,?,?,?)",
                    [(k, v["realm_id"], v["stage"], v["stage_rank"], v["level"], ",".join(v["flags"]),
                      int(not (set(v["flags"]) & UNRELIABLE)), v["count"])
                     for k, v in out.items()])
    con.commit()

    tot = sum(raw.values())
    mapped = sum(v["count"] for v in out.values())
    by = Counter()
    for v in out.values():
        by[v["realm_id"]] += v["count"]
    print(f"chuỗi khác nhau: {len(raw)}, nhận diện {len(out)}; lượt: {mapped}/{tot} ({mapped / tot:.1%})")
    print("theo bậc:", dict(by.most_common()))
    print("cờ:", dict(Counter(f for v in out.values() for f in v["flags"] for _ in range(v["count"]))))
    oc = Counter()
    for v in other.values():
        oc[v["kind"]] += v["count"]
    print("không phải cảnh giới:", dict(oc))
    print(f"chưa nhận diện ({len(unmapped)} chuỗi, {sum(unmapped.values())} lượt):", list(unmapped.most_common(40)))


if __name__ == "__main__":
    main()
