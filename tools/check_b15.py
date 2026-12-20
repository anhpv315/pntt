"""Kiểm tra out_<tier>_*.json của B15: quote khớp văn bản chương, id/seq hợp lệ, đủ đối tượng, độ dài text.
Dùng: python tools/check_b15.py <tier>   (vd 1a, hoặc 1a_P cho đợt chạy thử)"""
import glob, json, os, re, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data/audit/appearance")
norm = lambda s: re.sub(r"\s+", " ", unicodedata.normalize("NFC", s or "")).strip().lower()

def main():
    tier = sys.argv[1]
    tasks = {}
    for f in glob.glob(f"{D}/task_{tier}*.json"):
        for j in json.load(open(f, encoding="utf-8")):
            tasks[j["id"]] = j
    got, rows, bad_q, nq, long_ = {}, 0, [], 0, 0
    for f in sorted(glob.glob(f"{D}/out_{tier}*.json")):
        for r in json.load(open(f, encoding="utf-8")):
            rows += 1
            got.setdefault(r.get("id"), []).append(r)
            if len(r.get("text") or "") > 260:
                long_ += 1
            if (r.get("text") or "").strip():
                nq += 1
                p = os.path.join(ROOT, "data/chapters", f"{int(r.get('seq', 0)):04d}.txt")
                body = norm(open(p, encoding="utf-8").read()) if os.path.exists(p) else ""
                q = norm(r.get("quote"))
                if not q or q not in body:
                    bad_q.append((r.get("id"), r.get("seq"), (r.get("quote") or "")[:70]))
    miss = [i for i in tasks if i not in got]
    unk = [i for i in got if i not in tasks]
    withtext = sum(1 for i, v in got.items() if any((x.get("text") or "").strip() for x in v))
    print(f"task {len(tasks)} đối tượng; out {rows} dòng cho {len(got)}; có mô tả {withtext}; thiếu {len(miss)}; id lạ {len(unk)}; "
          f"quote lệch {len(bad_q)}/{nq}; text >260: {long_}")
    for b in bad_q[:10]: print("  lệch:", b)
    for i in miss[:10]: print("  thiếu:", i, tasks[i]["name"])

main()
