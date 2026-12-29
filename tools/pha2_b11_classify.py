"""Pha 2 - B11: phân loại vật phẩm / công pháp / sinh vật (G-069) bằng luật từ khoá.

Ba trục, ghi vào bảng riêng `entity_class` (không sửa `entities`, nên chạy lại B4 không mất):
- lineage (hệ): Nhân | Ma | Yêu | Phật | Tiên | Quỷ | Chân linh | Dị tộc | (rỗng = không rõ / trung tính)
    · Dị tộc = tộc Linh giới khác. Không có hệ "Linh": linh thú -> Yêu, linh trùng/kỳ trùng -> trống
      (đã thể hiện ở trục ckind). Luật/LLM vẫn có thể ra "Linh" ở bước giữa, bước cuối quy đổi.
- world (giới xuất xứ): Nhân giới | Linh giới | Ma giới | Tiên giới | Minh giới
    · ưu tiên: nêu rõ trong dữ liệu > suy từ phẩm cấp/hệ > giới nơi xuất hiện lần đầu (arc).
- tier (chỉ vật phẩm, thang bảo vật): 1 Pháp khí, 2 Pháp bảo, 3 Cổ bảo, 4 Phỏng chế linh bảo,
  5 Linh bảo, 6 Thông thiên linh bảo, 7 Huyền thiên chi bảo, 8 Tiên khí, 9 Hỗn độn chí bảo.
  Kèm grade_sub (hạ/trung/thượng/cực phẩm, cấp 1-2) và natal (bản mệnh).
- ckind (chỉ sinh vật): yêu thú | ma thú | linh thú | linh trùng | chân linh | quỷ/thi | khôi lỗi | khí linh | khác.

Mỗi trục có cột *_src cho biết lớp bằng chứng: name | type | grade | desc | owner | tier | arc | default.
Sau luật, nhãn subagent ở data/audit/b11/result_*.json (sinh từ tools/pha2_b11_tasks.py) ghi đè (src = llm).

Đầu ra: DB bảng entity_class; data/pha2/entity_class.json (thống kê + mẫu).
"""
import glob
import json
import os
import re
import sqlite3
import unicodedata
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "pntt.db")
OUT = os.path.join(ROOT, "data", "pha2", "entity_class.json")

TIER_NAMES = {1: "Pháp khí", 2: "Pháp bảo", 3: "Cổ bảo", 4: "Phỏng chế linh bảo", 5: "Linh bảo",
              6: "Thông thiên linh bảo", 7: "Huyền thiên chi bảo", 8: "Tiên khí", 9: "Hỗn độn chí bảo"}

W = r"[^\W\d_]"  # một chữ cái (Unicode)


def norm(s):
    return unicodedata.normalize("NFC", s or "").lower()


def word(p):
    """Bọc pattern bằng ranh giới từ tiếng Việt."""
    return re.compile(rf"(?<!{W})(?:{p})(?!{W})")


# Từ phủ định đứng trước (trấn ma, khắc chế ma công...) -> không tính là thuộc hệ đó.
NEG_BEFORE = re.compile(r"(trấn|phục|hàng|khắc|diệt|trừ|phá|tru|chống|kháng|ngừa|đối phó|đối kháng|khắc chế|"
                        r"dụ|săn|bắt|đuổi|sát|giết|xua|tránh|phòng|trói buộc|đóng băng|phong ấn|giam|thu phục|chế ngự|"
                        r"không sợ|áp chế|trấn áp|dò|tìm|chém|đánh|đốt|luyện hóa|hút|trói|thiêu)\s+(\S+\s+){0,2}$")
CMP_BEFORE = re.compile(r"(sánh|ngang|như|gần|tựa|không kém|không thua|uy lực|tương đương|chẳng kém|vượt)\s+(\S+\s+){0,2}$")


def hits(rx, text, neg=NEG_BEFORE):
    for m in rx.finditer(text):
        if neg is not None and neg.search(text[max(0, m.start() - 30):m.start()]):
            continue
        return True
    return False


# Thứ tự = ưu tiên khi cùng một lớp bằng chứng có nhiều hệ.
LINEAGE_RX = [
    ("Tiên", word(r"tiên giới|tiên khí|tiên gia|chân tiên|tiên nhân|tiên thuật|tiên phù|tiên linh lực|"
                  r"kim khoa|ngân khoa|tiên thú|tiên cầm|tiên quyết|tiên pháp")),
    ("Phật", word(r"phật|phật môn|phật tông|phật gia|la hán|bồ tát|xá lợi|thiền tông|tăng nhân|kim cương phật|"
                  r"minh vương|phạn văn|phật quang")),
    ("Quỷ", word(r"quỷ(?! dị| quyệt| kế| thần)|âm hồn|u hồn|oán hồn|oán linh|lệ quỷ|cương thi|luyện thi|thi khôi|"
                 r"nguyệt thi|ma thi|thi vương|thi độc|thi khí|thiết thi|đồng thi|minh giới|dạ xoa")),
    ("Ma", word(r"ma(?! kiếp)|ma công|ma tộc|ma đạo|ma tu|thiên ma|ma khí|ma giới|ma diễm|ma hỏa|ma thú|ma trùng|"
                r"ma vật|ma tôn|ma đầu|tà ma|huyết ma|ma anh")),
    ("Yêu", word(r"yêu(?! cầu| thích| mến| thương| quý| dấu| kiều)|yêu thú|yêu tộc|yêu đan|yêu cầm|yêu thuật|"
                 r"yêu pháp|yêu khí|yêu vương|yêu tu|yêu hồn|yêu mục|yêu viên|yêu xà|yêu hồ|yêu lang|yêu ma")),
    ("Chân linh", word(r"chân linh|chân long|chân phượng|thiên phượng|kỳ lân|kì lân|côn bằng|bạch trạch|"
                       r"thanh long|bạch hổ|chu tước|huyền vũ|ngũ sắc khổng tước|chân thánh")),
    ("Linh", word(r"linh thú|linh trùng|kỳ trùng|kì trùng|linh cầm|linh vật|thiên địa linh vật")),
]
# Lớp mô tả: chỉ nhận cụm chỉ nguồn gốc, không nhận chữ đơn ma/yêu/quỷ (hay là đối tượng bị tác động).
DESC_LINEAGE_RX = [
    ("Tiên", LINEAGE_RX[0][1]),
    ("Phật", word(r"phật môn|phật tông|phật gia|phật quang|la hán|bồ tát|xá lợi")),
    ("Quỷ", word(r"quỷ đạo|quỷ tu|quỷ tộc|luyện thi|cương thi|thi độc|âm hồn|minh giới")),
    ("Ma", word(r"ma công|ma đạo|ma tộc|ma tu|ma diễm|ma hỏa|thiên ma|chân ma|ma giới|chứa ma khí|ma khí tràn|"
                r"của ma|ma hạch|ma tôn|thánh tổ")),
    ("Yêu", word(r"yêu tộc|yêu thuật|yêu pháp|yêu tu|yêu vương|của yêu|yêu mục|yêu đan|yêu hạch")),
]
# "tâm ma" là tâm ma kiếp của tu sĩ, không phải hệ Ma.
STRIP_FIRST = re.compile(r"tâm ma|dụ yêu|đáng yêu|tình yêu")

WORLD_RX = [
    ("Tiên giới", word(r"tiên giới|tiên khí|chân tiên|tiên gia|kim khoa|ngân khoa|tiên phù|tiên linh lực")),
    ("Ma giới", word(r"ma giới")),
    ("Minh giới", word(r"minh giới")),
    ("Linh giới", word(r"linh giới")),
    ("Nhân giới", word(r"nhân giới")),
]

TIER_RX = [
    (9, word(r"hỗn độn chí bảo")),
    (8, word(r"tiên khí|tiên bảo")),
    (7, word(r"huyền thiên (chi |tàn )?bảo|huyền thiên")),
    (4, word(r"phỏng chế")),
    (6, word(r"thông thiên linh bảo|thông thiên bảo")),
    (5, word(r"(hậu thiên )?linh bảo")),
    (3, word(r"cổ bảo")),
    (2, word(r"pháp bảo|bản mệnh|bổn mạng|bổn mệnh|bản mạng")),
    (1, word(r"pháp khí")),
]
NATAL_RX = word(r"bản mệnh|bổn mạng|bổn mệnh|bản mạng")
SUB_RX = [("cực phẩm", word(r"cực phẩm")), ("thượng phẩm", word(r"thượng phẩm")),
          ("trung phẩm", word(r"trung phẩm")), ("hạ phẩm", word(r"hạ phẩm"))]
# Vật phẩm tiêu hao/nguyên liệu: không xếp thang bảo vật trừ khi ghi rõ "chi bảo/tàn bảo".
NON_TREASURE = re.compile(r"đan|dược|thảo|quả|hoa|tài liệu|vật liệu|nguyên liệu|linh thạch|ngọc giản|thạch|"
                          r"dịch|tửu|rượu|trà|gỗ|mộc|hạt|giống|xương|da|huyết|thịt|sách|kinh|thư")

CKIND = [  # (ckind, pattern trên name+type), theo ưu tiên
    ("khôi lỗi", word(r"khôi lỗi|cơ quan thú")),
    ("khí linh", word(r"khí linh")),
    ("quỷ/thi", LINEAGE_RX[2][1]),
    ("chân linh", LINEAGE_RX[5][1]),
    ("ma thú", word(r"ma thú|ma trùng|ma vật|ma cầm|ma(?! kiếp)")),
    ("linh trùng", word(r"linh trùng|kỳ trùng|kì trùng")),
    ("linh thú", word(r"linh thú|linh cầm|linh vật")),
    ("yêu thú", word(r"yêu thú|yêu cầm|yêu(?! cầu| thích| mến| thương| quý| dấu| kiều)")),
]
CKIND_LINEAGE = {"yêu thú": "Yêu", "ma thú": "Ma", "linh thú": "Linh", "linh trùng": "Linh",
                 "chân linh": "Chân linh", "quỷ/thi": "Quỷ"}

RACE_MAP = [
    (re.compile(r"^(người|nhân|nhân tộc|nhân loại|người phàm|phàm nhân|tu sĩ)$"), "Nhân"),
    (re.compile(r"ma tộc|thiên ma|ma nhân|cổ ma"), "Ma"),
    (re.compile(r"yêu tộc|yêu thú|yêu"), "Yêu"),
    (re.compile(r"quỷ|minh|thi"), "Quỷ"),
    (re.compile(r"tiên"), "Tiên"),
    (re.compile(r"tộc|nhân$"), "Dị tộc"),
]


def race_lineage(race):
    r = norm(race).strip()
    if not r:
        return None
    for rx, lin in RACE_MAP:
        if rx.search(r):
            return lin
    return None


def parse_extra(extra):
    d = {"owner": [], "grade": [], "levels": []}
    for part in (extra or "").split("|"):
        k, _, v = part.partition(":")
        if k in d and v.strip():
            d[k].append(v.strip())
    return d


def lineage_in(text, table=None):
    text = STRIP_FIRST.sub(" ", text)
    for lin, rx in (table or LINEAGE_RX):
        if hits(rx, text):
            return lin
    return None


WORLD_DESC_RX = [(w, word(w)) for w in ("tiên giới", "ma giới", "minh giới", "linh giới", "nhân giới")]


def world_in(text, table=None):
    for w, rx in (table or WORLD_RX):
        if hits(rx, text, neg=None):
            return w
    return None


NOT_TREASURE_NAME = re.compile(r"quả|thụ|linh căn|hoa|sách|điển tịch|linh vực|thuật|bảng")
TREASURE_TYPE = re.compile(r"pháp bảo|pháp khí|bảo vật|thánh bảo|linh bảo|cổ bảo|chi bảo|tàn bảo|tiên khí|dị bảo|kỳ bảo")


def tier_in(text):
    # "phỏng chế ..." (không phải phép so sánh) -> luôn là cấp 4, không tính bản gốc.
    for m in TIER_RX[3][1].finditer(text):
        if not CMP_BEFORE.search(text[max(0, m.start() - 30):m.start()]):
            return 4
    best = None
    for rank, rx in TIER_RX:
        for m in rx.finditer(text):
            if CMP_BEFORE.search(text[max(0, m.start() - 30):m.start()]):
                continue
            # "phỏng chế thông thiên linh bảo" -> chỉ tính 4, không tính 6/5
            if rank in (5, 6) and re.search(r"phỏng chế\s*(thông thiên\s*)?$", text[max(0, m.start() - 25):m.start()]):
                continue
            if rank == 5 and re.search(r"thông thiên\s*$", text[max(0, m.start() - 15):m.start()]):
                continue
            best = max(best or 0, rank)
            break
    return best


# --- chống spoiler: mốc read_order từ đó mỗi nhãn được phép hiện ---
REVEAL_TIER = {3: word(r"cổ bảo|thượng cổ"), 4: word(r"phỏng chế"), 5: word(r"linh bảo"),
               6: word(r"thông thiên"), 7: word(r"huyền thiên"), 8: word(r"tiên khí|tiên bảo"),
               9: word(r"hỗn độn|chưởng thiên")}
REVEAL_LIN = {lin: rx for lin, rx in LINEAGE_RX}
HARMLESS_LIN = {"Nhân", "Dị tộc", "Linh"}


def reveal(con, out, arc_world):
    """Gán lineage_ro / world_ro / tier_ro cho mỗi bản ghi.

    Nhãn vô hại (Pháp khí/Pháp bảo, hệ Nhân/Dị tộc/Linh, giới trùng giới đang diễn ra ở lần nhắc) lộ ở lần nhắc
    đó; nhãn khác lộ ở lần nhắc sớm nhất mà văn bản Pha 1 của lần nhắc nói rõ (từ khoá); không thấy -> last_ro
    (người đọc đã qua lần xuất hiện cuối)."""
    s2ro = dict(con.execute("select seq, read_order from chapters"))
    span = {i: (a, b) for i, a, b in con.execute("select id, first_ro, last_ro from entities")}
    raw = {}
    for p in glob.glob(os.path.join(ROOT, "data", "extract", "*.json")):
        b = os.path.basename(p)[:-5]
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        for key, et in (("items", "item"), ("techniques", "technique"), ("creatures", "creature")):
            for x in d.get(key) or []:
                raw[(b, et, (x.get("name") or "").strip())] = norm(" ; ".join(
                    str(x.get(k) or "") for k in ("name", "type", "grade", "levels", "description", "effects",
                                                  "abilities", "owner")))
    ments = {}
    for eid, b, n, fc in con.execute("select entity_id, batch, name, first_chapter from entity_mentions"):
        ro = s2ro.get(fc)
        if ro is not None:
            ments.setdefault(eid, []).append((ro, b, n))
    for r in out:
        eid, et = r["entity_id"], r["etype"]
        first, last = span.get(eid, (None, None))
        ms = sorted(ments.get(eid, []))

        def first_hit(ok):
            for ro, b, n in ms:
                if ok(ro, raw.get((b, et, n), norm(n))):
                    return ro
            return last

        t = r["tier"]
        r["tier_ro"] = None if not t else first if t <= 2 else first_hit(
            lambda ro, txt: bool(REVEAL_TIER[t].search(txt)))
        lin = r["lineage"]
        r["lineage_ro"] = None if not lin else first if lin in HARMLESS_LIN else first_hit(
            lambda ro, txt: hits(REVEAL_LIN[lin], STRIP_FIRST.sub(" ", txt)))
        w = r["world"]
        wrx = word(norm(w)) if w else None
        r["world_ro"] = None if not w else first_hit(
            lambda ro, txt: arc_world(ro) == w or bool(wrx.search(txt))
            or (w == "Tiên giới" and hits(WORLD_RX[0][1], txt, neg=None)))


def main():
    con = sqlite3.connect(DB)
    arcs = con.execute("select ro_start, ro_end, world from arcs order by ro_start").fetchall()

    def arc_world(ro):
        if ro is None:
            return None
        for a, b, w in arcs:
            if a <= ro <= b:
                return w
        return None

    # tên -> chủng tộc nhân vật (để suy hệ từ chủ sở hữu)
    race_of = {}
    for name, race in con.execute(
            "select n.name, c.race from character_names n join characters c on c.id=n.char_id where c.race!=''"):
        race_of.setdefault(norm(name), race)

    # nhãn do subagent rà (data/audit/b11/result_*.json) ghi đè nhãn luật
    # Khoá theo (etype, tên chuẩn hoá), không theo id: id do B4 cấp tuần tự, đổi khi B4 gộp/tách thực thể.
    b11 = os.path.join(ROOT, "data", "audit", "b11")
    card_key = {}
    for f in glob.glob(os.path.join(b11, "tasks_*.json")):
        for c in json.load(open(f, encoding="utf-8")):
            card_key[c["id"]] = (c["etype"], norm(c["name"]))
    llm = {}
    for f in sorted(glob.glob(os.path.join(b11, "result_*.json"))):
        for r in json.load(open(f, encoding="utf-8")):
            key = (r["etype"], norm(r["name"])) if r.get("name") else card_key.get(r.get("id"))
            if key:
                llm[key] = r
    aliases = {}
    for eid_, et_, n_ in con.execute("select entity_id, etype, name from entity_names"):
        aliases.setdefault(eid_, []).append((et_, norm(n_)))
    LIN_OK = {"Nhân", "Ma", "Yêu", "Phật", "Tiên", "Quỷ", "Chân linh", "Linh", "Dị tộc"}
    WORLD_OK = {"Nhân giới", "Linh giới", "Ma giới", "Tiên giới", "Minh giới"}

    rows = con.execute("select id, etype, name, type, first_ro, n_batches, flags, description, extra from entities "
                       "where etype in ('item','technique','creature')").fetchall()
    out = []
    for eid, et, name, typ, first_ro, nb, flags, desc, extra in rows:
        ex = parse_extra(extra)
        L_name, L_type, L_grade, L_desc = norm(name), norm(typ), norm(" ; ".join(ex["grade"] + ex["levels"])), norm(desc)
        rec = {"entity_id": eid, "etype": et, "lineage": None, "lineage_src": None, "world": None, "world_src": None,
               "tier": None, "tier_src": None, "grade_sub": None, "natal": 0, "ckind": None}

        # --- ckind (sinh vật) ---
        if et == "creature":
            for ck, rx in CKIND:
                if hits(rx, STRIP_FIRST.sub(" ", L_name + " ; " + L_type)):
                    rec["ckind"] = ck
                    break
            if not rec["ckind"]:
                for ck, rx in CKIND:
                    if ck not in ("ma thú", "yêu thú") and hits(rx, STRIP_FIRST.sub(" ", L_desc)):
                        rec["ckind"] = ck
                        break
            rec["ckind"] = rec["ckind"] or "khác"

        # --- tier (vật phẩm) ---
        if et == "item":
            strong = L_name + " ; " + L_type + " ; " + L_grade
            consumable = (NON_TREASURE.search(L_type or "") and not TREASURE_TYPE.search(L_type)) \
                or NOT_TREASURE_NAME.search(L_name) or "bảng" in L_type
            t = tier_in(strong)
            if t and consumable and not re.search(r"chi bảo|tàn bảo|linh bảo|pháp bảo|pháp khí|cổ bảo|tiên khí",
                                                   L_type + " " + L_grade):
                t = None
            if t:
                rec["tier"], rec["tier_src"] = t, "type/grade"
            elif not consumable and TREASURE_TYPE.search(L_type or ""):
                t = tier_in(L_desc)
                if t and t >= 3:  # mô tả hay nhắc vật khác; chỉ nhận khi là cấp hiếm
                    rec["tier"], rec["tier_src"] = t, "desc"
            if rec["tier"] in (1, 2):
                for sub, rx in SUB_RX:
                    if hits(rx, L_grade + " ; " + L_name, neg=None):
                        rec["grade_sub"] = sub
                        break
            if hits(NATAL_RX, strong, neg=None):
                rec["natal"] = 1
                rec["tier"] = rec["tier"] or 2
                rec["tier_src"] = rec["tier_src"] or "type/grade"

        # --- lineage ---
        for src, text in (("name", L_name), ("type", L_type), ("grade", L_grade)):
            lin = lineage_in(text)
            if lin == "Linh" and et != "creature":  # linh thú hoàn, túi linh thú... là đồ chứa
                lin = None
            if lin:
                rec["lineage"], rec["lineage_src"] = lin, src
                break
        if not rec["lineage"] and rec["ckind"] in CKIND_LINEAGE:
            rec["lineage"], rec["lineage_src"] = CKIND_LINEAGE[rec["ckind"]], "ckind"
        if not rec["lineage"]:
            lin = lineage_in(L_desc, DESC_LINEAGE_RX)
            if lin:
                rec["lineage"], rec["lineage_src"] = lin, "desc"
        owner_lin = None
        for o in ex["owner"]:
            key = norm(re.split(r"[(;,]", o)[0]).strip()
            owner_lin = race_lineage(race_of.get(key, ""))
            if owner_lin:
                break
        if not rec["lineage"] and owner_lin and et != "creature" and (rec["tier"] or 0) < 7:
            rec["lineage"], rec["lineage_src"] = owner_lin, "owner"
        if not rec["lineage"] and rec["tier"] == 8:
            rec["lineage"], rec["lineage_src"] = "Tiên", "tier"

        # --- world ---
        for src, text in (("name", L_name), ("type", L_type), ("grade", L_grade), ("desc", L_desc)):
            w = world_in(text, WORLD_DESC_RX if src == "desc" else None)
            w = w and w[0].upper() + w[1:]
            if w:
                rec["world"], rec["world_src"] = w, src
                break
        if not rec["world"]:
            if rec["tier"] in (8, 9) or rec["lineage"] == "Tiên":
                rec["world"], rec["world_src"] = "Tiên giới", "tier/lineage"
            elif rec["tier"] in (5, 6, 7) or rec["lineage"] == "Chân linh":
                rec["world"], rec["world_src"] = "Linh giới", "tier/lineage"
            elif rec["lineage"] == "Ma" and owner_lin == "Ma":
                rec["world"], rec["world_src"] = "Ma giới", "owner"
        if not rec["world"]:
            w = arc_world(first_ro)
            if w:
                rec["world"], rec["world_src"] = w, "arc"
        rec["conf"], rec["note"] = None, None
        r = llm.get((et, norm(name))) or next(
            (llm[k] for k in aliases.get(eid, []) if k in llm), None)
        if r:
            lin = r.get("lineage")
            if lin == "Linh" and et != "creature":
                lin = None
            if lin is None or lin in LIN_OK:
                rec["lineage"], rec["lineage_src"] = lin, "llm"
            w = r.get("world")
            if w is None or w in WORLD_OK:
                rec["world"], rec["world_src"] = w, "llm"
            if et == "item":
                t = r.get("tier")
                t = t if t in TIER_NAMES else None
                # Chỉ conf high mới được NÂNG phẩm cấp so với luật (subagent hay đoán "pháp bảo của
                # tu sĩ cấp cao = linh bảo"); med/low giữ cấp luật, luật chưa có thì tối đa Pháp bảo.
                if not r.get("soat") and r.get("conf") != "high" and t and t > (rec["tier"] or 0):
                    t = rec["tier"] or min(t, 2)
                rec["tier"] = t
                rec["tier_src"] = "llm"
                rec["grade_sub"] = r.get("grade_sub") if rec["tier"] in (1, 2) else None
                rec["natal"] = 1 if r.get("natal") else 0
            if et == "creature" and r.get("ckind"):
                rec["ckind"] = r["ckind"]
            rec["conf"], rec["note"] = r.get("conf"), (r.get("note") or "")[:120]
        rec["_name"], rec["_type"], rec["_nb"] = name, typ, nb
        out.append(rec)

    # Bỏ hệ "Linh" (user chốt 2026-12-19): đó là NHÓM sinh vật (trục ckind), không phải đạo thống.
    # linh thú -> Yêu (yêu thú thuần dưỡng; tên mang dấu hiệu chân linh -> Chân linh); còn lại (linh trùng,
    # kỳ trùng, hỏa điểu từ linh hỏa, khí linh…) -> trống hệ.
    for r in out:
        if r["lineage"] != "Linh":
            continue
        if r["etype"] == "creature" and r["ckind"] == "linh thú":
            chan = hits(LINEAGE_RX[5][1], norm(r["_name"]) + " ; " + norm(r["_type"]))
            r["lineage"] = "Chân linh" if chan else "Yêu"
        else:
            r["lineage"] = None
        r["lineage_src"] = (r["lineage_src"] or "") + "+bo_linh"

    reveal(con, out, arc_world)

    con.executescript("""
    DROP TABLE IF EXISTS entity_class;
    CREATE TABLE entity_class(entity_id TEXT PRIMARY KEY REFERENCES entities(id), etype TEXT,
      lineage TEXT, lineage_src TEXT, world TEXT, world_src TEXT,
      tier INTEGER, tier_name TEXT, tier_src TEXT, grade_sub TEXT, natal INTEGER, ckind TEXT,
      conf TEXT, note TEXT, lineage_ro INTEGER, world_ro INTEGER, tier_ro INTEGER);
    CREATE INDEX entity_class_lin ON entity_class(etype, lineage);
    CREATE INDEX entity_class_tier ON entity_class(tier);
    """)
    con.executemany("insert into entity_class values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", [
        (r["entity_id"], r["etype"], r["lineage"], r["lineage_src"], r["world"], r["world_src"], r["tier"],
         TIER_NAMES.get(r["tier"]), r["tier_src"], r["grade_sub"], r["natal"], r["ckind"], r["conf"],
         r["note"], r["lineage_ro"], r["world_ro"], r["tier_ro"]) for r in out])
    con.commit()

    stats = {}
    for et in ("item", "technique", "creature"):
        rs = [r for r in out if r["etype"] == et]
        stats[et] = {
            "n": len(rs),
            "lineage": Counter(r["lineage"] or "?" for r in rs).most_common(),
            "lineage_src": Counter(r["lineage_src"] or "?" for r in rs).most_common(),
            "world": Counter(r["world"] or "?" for r in rs).most_common(),
            "world_src": Counter(r["world_src"] or "?" for r in rs).most_common(),
        }
        if et == "item":
            stats[et]["tier"] = Counter(TIER_NAMES.get(r["tier"], "?") for r in rs).most_common()
            stats[et]["natal"] = sum(r["natal"] for r in rs)
        if et == "creature":
            stats[et]["ckind"] = Counter(r["ckind"] for r in rs).most_common()
    top = sorted(out, key=lambda r: -(r["_nb"] or 0))[:150]
    sample = [{k: r[k] for k in ("_name", "_type", "etype", "lineage", "lineage_src", "world", "world_src",
                                 "tier", "grade_sub", "natal", "ckind")} for r in top]
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"_doc": "B11. Xem tools/pha2_b11_classify.py.", "stats": stats, "sample_top150": sample},
                  f, ensure_ascii=False, indent=1)
    for et, s in stats.items():
        print(et, s["n"])
        for k, v in s.items():
            if k != "n":
                print("  ", k, v)


if __name__ == "__main__":
    main()
