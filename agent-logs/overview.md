# Overview: Bot bách khoa "Phàm Nhân Tu Tiên"

## Mục tiêu
Bot nắm bắt, xâu chuỗi, suy luận và giải đáp mọi thắc mắc về truyện *Phàm Nhân Tu Tiên*, dựa trên `Pham Nhan Tu Tien Full 2446c.txt` (chưa có nguồn phim). Hỏi đáp kiến thức + giải thích diễn biến; chống spoiler theo "đã đọc đến chương N".

## Kiến trúc dữ liệu
- `data/chapters/NNNN.txt` + `data/index.json`: 2439 chương (NFC). Khoá chính là `seq` (số file), KHÔNG dùng số in trong tiêu đề (lệch từ chương 25).
- `data/batches/manifest.json`: 404 lô (≤ 70.000 ký tự, TB 6 chương).
- `data/extract/<lô>.json`: kết quả Pha 1 (schema v3, định nghĩa ở `tools/extract_prompt.md` — không đổi giữa chừng).
- `data/audit/`: `overrides.json` (`merged_chapters`, `skip_seq`), `chapter_audit.json`, `agent_notes.md`.
- Cũ/thử, có thể xoá: `data/summaries/`, `data/extract/0001-0009_v2.json`, `data/extract_test/`. `data/stats/stats.json`: thống kê offline.

## Quy trình
1. **Pha 1** – trích xuất độc lập từng lô, song song (subagent Sonnet, skill `pntt-extract`). Giữ nguyên cách gọi nhân vật, ghi `identity_hints`.
2. **Rà soát nguồn** – skill `pntt-audit` (chế độ A: xác minh chia chương; B: nối ranh giới lô, mâu thuẫn, ghép nhân vật). Chỉ chạy SAU Pha 1.
3. **Pha 2** – hợp nhất tên/ID nhân vật, lần đầu/cuối xuất hiện, chuẩn hoá thang cảnh giới, nạp SQLite + FTS5.
4. **Lớp tổng hợp** – tóm tắt giai đoạn, Knowledge Card, dòng thời gian, bản đồ địa lý.
5. **Bot** – SQL + tìm toàn văn + dẫn chương, chống spoiler. Nền tảng chưa chọn.

## Công cụ (`tools/`)
`split_chapters.py`, `make_batches.py`, `next_batches.py [N]`, `check_extract.py`, `audit_chapters.py`; cũ: `check_summaries.py`, `build_stats.py`.
