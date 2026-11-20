# Nhật ký tiến độ: Bot bách khoa toàn thư "Phàm Nhân Tu Tiên"

Cập nhật lần cuối: 2026-11-16 (cuối phiên 1).

## Mục tiêu
Xây bot nắm bắt, xâu chuỗi, suy luận và giải đáp mọi thắc mắc về truyện/phim *Phàm Nhân Tu Tiên*, dựa trên file `Pham Nhan Tu Tien Full 2446c.txt` (chưa có nguồn phim). Phục vụ cả hỏi đáp kiến thức lẫn giải thích diễn biến; có chế độ chống spoiler theo "đã đọc đến chương N".

## Quyết định đã chốt
- Không giới hạn hạn mức, được chia nhiều ngày/tuần. Dùng subagent trong gói Claude Code (không dùng API key).
- Khoá chính của chương là `seq` (số file `data/chapters/NNNN.txt`), KHÔNG dùng số in trong tiêu đề (lệch từ chương 25).
- Trích xuất theo 2 pha: Pha 1 trích xuất độc lập từng lô (chạy song song hoàn toàn), Pha 2 hợp nhất xuyên lô sau khi xong hết.
- Trong lô: giữ nguyên cách truyện gọi nhân vật (không đoán tên), ghi `identity_hints` để Pha 2 ghép.
- Lưu trữ đề xuất: SQLite + FTS5 (không Postgres/Neo4j/Qdrant). Hồ sơ nhân vật/thế lực (Knowledge Card) sinh sau từ dữ liệu.
- Subagent trích xuất dùng model Sonnet. Mỗi lô khoảng 90-110 nghìn token, 1,5-3 phút.
- Rà soát nguồn (skill `pntt-audit`) chỉ làm SAU KHI trích xuất hết, không làm giữa chừng.

## Hiện trạng (cuối phiên 1)
- Đã chia nguồn thành 2439 chương (NFC đã chuẩn hoá): `data/chapters/`, `data/index.json`.
- Đã chia 404 lô trích xuất: `data/batches/manifest.json` (mỗi lô ≤ 70.000 ký tự, TB 6 chương).
- **Pha 1: 94/404 lô đã xong, phủ chương 1-663 (khoảng 27%)**, 0 lỗi cấu trúc (cập nhật 2026-11-17). Kết quả ở `data/extract/<lô>.json`. Lô cuối đã xong: 0657-0663. Lô tiếp theo: 0664-... (chạy `python tools/next_batches.py 20`). Toàn bộ 94 lô do Sonnet trích xuất.
- **Lỗi chia chương đã phát hiện:** tiêu đề gõ sai ("Chưong 404/434", "Ch428", "Chuơng 505", "Chươmg 1330", "Chương1331", "Chương1332") khiến nhiều chương nguồn bị gộp vào một file: seq 401, 424, 429, 499 (mỗi file 2 chương) và **seq 1270 (4 chương, 37KB)**. Giữ nguyên seq (không chia lại để khỏi lệch tham chiếu). Chi tiết ở `data/audit/overrides.json` mục `merged_chapters`. Khi giao lô chứa seq 1270 (lô gần 1265-1275) phải dặn agent file này gộp 4 chương (in 1277, 1330, 1331, 1332; nội dung ba chương sau khác seq 1323-1325 cùng số in, nguồn tự mâu thuẫn, cần rà soát). Một số chỗ "thiếu số in" (404, 428, 434, 505) hoá ra do chương bị gộp chứ không phải mất chương.
- Nguồn có dòng "Quyển N: <tên quyển>" lặp xen trong văn bản các chương cuối (nhãn quyển để chia giai đoạn ở Pha 2, đồng thời là nhiễu cần lọc).
- Đã thử Haiku trên 2 lô (0010-0019, 0040-0049; file ở `data/extract_test/`, không dùng trong sản xuất): bỏ sót vật phẩm/sinh vật, tốn nhiều token và chậm hơn Sonnet, nên chốt dùng Sonnet.
- Giới hạn 5 giờ của tài khoản đã bị chạm một lần khi chạy 10 lô cùng lúc; agent dừng giữa chừng, sau khi reset giao lại thì chạy bình thường. Nếu thấy lỗi `rate_limit` thì chờ reset rồi chạy lại các lô chưa có file.
- Ghi chú từ agent cho bước rà soát/hợp nhất: `data/audit/agent_notes.md` (chương gộp nghi ngờ như seq 262, tên viết lệch trong nguồn, mâu thuẫn "Tam/Tứ muội" ở seq 297...).
- Tóm tắt bản cũ (schema v1, không còn dùng): `data/summaries/0001-0010.json`; `data/extract/0001-0009_v2.json` (schema v2, bản thử). Có thể xoá.
- Thống kê offline: `data/stats/stats.json` (chương xuất hiện đầu của cảnh giới/địa danh; danh sách tên còn nhiễu).

## Công cụ (`tools/`)
- `split_chapters.py`: chia nguồn thành chương, chuẩn hoá NFC, ghi `index.json`.
- `make_batches.py`: chia lô, ghi manifest.
- `extract_prompt.md`: schema v3 + prompt trích xuất (nguồn chân lý của schema; KHÔNG đổi giữa chừng, sẽ phải chạy lại lô cũ).
- `next_batches.py [N]`: liệt kê N lô chưa làm.
- `check_extract.py`: kiểm tra file trích xuất (cấu trúc, chương trong lô, `quote` khớp mờ với văn bản).
- `audit_chapters.py`: phân loại bất thường chia/đánh số chương → `data/audit/chapter_audit.json`.
- `check_summaries.py`, `build_stats.py`: công cụ cũ.
- Skill (`.claude/skills/`): `pntt-extract` (chạy một đợt Pha 1), `pntt-audit` (rà soát nguồn + kết nối nội dung; chạy sau Pha 1). Skill mới tạo, có thể cần mở phiên mới để thấy trong danh sách.

## Vấn đề đã biết ở nguồn (`data/audit/`)
- Số in lệch từ chương 25; có chỗ nhảy số (thiếu 25, 264, 325, 404, 428, 434, 505, 746, 1545, 1877, 2061, 2247...), trùng số in (324, 1375, 1821: hai chương thật khác nội dung), số in sai (seq 1539 in "155" thay cho ~1545), chương chia Thượng/Trung/Hạ (seq 2054-2056).
- **Bản sao thật: seq 2278 trùng 100% với seq 2277** ("Cuộc chiến với Tu La Thù(3)"); phần (4) có thể mất. Đã ghi vào `data/audit/overrides.json` (`skip_seq`): dặn agent bỏ qua khi trích xuất lô chứa seq 2278.
- 12 chương rất dài (vd seq 430: 46 nghìn ký tự; seq 1160: 146 nghìn) có thể là chương bị gộp; chưa kết luận, để chế độ A của `pntt-audit`.
- `quote` trong `state_changes`/`relations` có khoảng 8-15% không khớp (agent bỏ bớt từ hoặc ghi sai chương): không coi là bằng chứng tuyệt đối; khi bot trả lời phải mở lại chương gốc.

## Cách tiếp tục (phiên sau)
1. Chạy `/pntt-extract 20` (hoặc làm tay: `python tools/next_batches.py 20`, giao subagent Sonnet nền song song cho từng lô theo mẫu trong SKILL, rồi `python tools/check_extract.py`). Lặp lại đến hết 404 lô (còn khoảng 19 đợt). Lô nào lỗi thì xoá file hỏng và giao lại.
2. Khi bộ kiểm tra an toàn báo "no verdict", đó là lỗi tạm thời: thử lại đúng lệnh một lần (đã gặp nhiều lần ở Bash/Agent/Write).
3. Sau khi hết lô: chạy `pntt-audit` chế độ A (xác minh nguồn), rồi chế độ B (nối ranh giới lô, mâu thuẫn trạng thái, ghép nhân vật).
4. Pha 2: hợp nhất tên/ID nhân vật (script ghép rõ ràng + mô hình xét cụm nghi ngờ trên bản ghi rút gọn), tính lại lần đầu/lần cuối xuất hiện, chuẩn hoá thang cảnh giới, nạp SQLite + FTS5.
5. Lớp tổng hợp: tóm tắt giai đoạn, Knowledge Card, dòng thời gian, bản đồ phân cấp địa lý.
6. Dựng bot hỏi đáp (truy vấn SQL + tìm kiếm toàn văn + dẫn chương) và chống spoiler theo chương. Chọn nền tảng (web/Discord/Telegram/CLI) khi tới bước này; chưa quyết.
7. Hỏi người dùng sau này: có nguồn phim để phân biệt truyện/phim không.
