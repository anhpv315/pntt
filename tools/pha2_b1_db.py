"""Pha 2 - B1: tạo data/pntt.db, nạp chương + tìm toàn văn FTS5.

Đầu vào: data/pha2/chapters_ordered.json (B0), data/chapters/NNNN.txt.
Bảng:
  chapters(seq PK, read_order UNIQUE, title, label_num, goc_min, goc_max, goc_est,
           goc_conf, merged, inserted, chars, text)
  chapter_goc(seq, goc)                      -- một seq có thể gồm nhiều chương gốc
  chapters_fts      FTS5, giữ dấu   (unicode61 remove_diacritics 0)
  chapters_fts_ascii FTS5 contentless, văn bản gấp về không dấu (fold(): bỏ dấu + đ→d),
                     cho người gõ không dấu; truy vấn cũng phải qua fold().
chapters_fts là external content trỏ vào chapters (không nhân đôi văn bản).
Chạy lại thì dựng lại bảng chương; các bảng của bước sau không bị đụng.
"""
import json
import os
import sqlite3
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "pntt.db")


def fold(s):
    """Bỏ dấu tiếng Việt, đ→d, chữ thường. Dùng cho cả văn bản lẫn truy vấn không dấu."""
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if unicodedata.category(ch) != "Mn").lower()


def main():
    with open(os.path.join(ROOT, "data/pha2/chapters_ordered.json"), encoding="utf-8") as f:
        chs = json.load(f)["chapters"]

    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.executescript("""
    DROP TABLE IF EXISTS chapters_fts;
    DROP TABLE IF EXISTS chapters_fts_ascii;
    DROP TABLE IF EXISTS chapter_goc;
    DROP TABLE IF EXISTS chapters;
    CREATE TABLE chapters(
      seq INTEGER PRIMARY KEY,
      read_order INTEGER NOT NULL UNIQUE,
      title TEXT, label_num INTEGER,
      goc_min INTEGER, goc_max INTEGER, goc_est INTEGER NOT NULL, goc_conf TEXT,
      merged INTEGER NOT NULL DEFAULT 0, inserted INTEGER NOT NULL DEFAULT 0,
      chars INTEGER, text TEXT NOT NULL);
    CREATE TABLE chapter_goc(seq INTEGER NOT NULL REFERENCES chapters(seq), goc INTEGER NOT NULL,
      PRIMARY KEY(seq, goc));
    CREATE INDEX chapter_goc_goc ON chapter_goc(goc);
    CREATE VIRTUAL TABLE chapters_fts USING fts5(title, text, content='chapters', content_rowid='seq',
      tokenize='unicode61 remove_diacritics 0');
    CREATE VIRTUAL TABLE chapters_fts_ascii USING fts5(title, text, content='',
      tokenize='unicode61 remove_diacritics 2');
    """)
    total = 0
    for c in chs:
        with open(os.path.join(ROOT, "data", c["file"]), encoding="utf-8") as f:
            text = unicodedata.normalize("NFC", f.read())
        total += len(text)
        goc = c["goc"]
        cur.execute("INSERT INTO chapters VALUES(?,?,?,?,?,?,?,?,?,?,?,?)", (
            c["seq"], c["read_order"], c["title"], c["label_num"],
            min(goc) if goc else None, max(goc) if goc else None, c["goc_est"], c["goc_conf"],
            int(c["merged"]), int(c["inserted"]), len(text), text))
        cur.executemany("INSERT INTO chapter_goc VALUES(?,?)", [(c["seq"], g) for g in goc])
        cur.execute("INSERT INTO chapters_fts_ascii(rowid, title, text) VALUES(?,?,?)",
                    (c["seq"], fold(c["title"] or ""), fold(text)))
    cur.execute("INSERT INTO chapters_fts(chapters_fts) VALUES('rebuild')")
    con.commit()

    n = cur.execute("SELECT count(*) FROM chapters").fetchone()[0]
    print(f"chapters: {n}, ký tự: {total:,}")
    for q, tbl in [('"Hư Thiên Đỉnh"', "chapters_fts"), (fold('"hu thien dinh"'), "chapters_fts_ascii")]:
        rows = cur.execute(f"""SELECT c.read_order, c.seq, c.goc_est FROM {tbl} JOIN chapters c ON c.seq={tbl}.rowid
                              WHERE {tbl} MATCH ? ORDER BY c.read_order LIMIT 3""", (q,)).fetchall()
        cnt = cur.execute(f"SELECT count(*) FROM {tbl} WHERE {tbl} MATCH ?", (q,)).fetchone()[0]
        print(f"{tbl} {q}: {cnt} chương, đầu tiên (read_order, seq, goc) {rows}")
    con.execute("VACUUM")
    con.close()
    print(f"-> data/pntt.db {os.path.getsize(DB) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
