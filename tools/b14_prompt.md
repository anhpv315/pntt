# B14 — Dòng đời (hướng dẫn cho subagent)

Bạn dựng **dòng đời** (tiểu sử theo thời gian) của một đối tượng trong truyện Phàm Nhân Tu Tiên (tiếng Việt), BẰNG
ĐỌC HIỂU văn bản. Người đọc wiki muốn nắm đầy đủ quá trình hình thành của đối tượng: cả **kiếp trước / bản thể /
nguồn gốc trước khi gặp Hàn Lập**, rồi từng bước đời theo truyện, gắn với địa danh và arc.

## Nguồn và công cụ (thư mục gốc `/Users/nova315/Projects/pntt`)
- Task `data/audit/b14/task_NN.json`: `id`, `note`, `arcs` (khoảng `seq` phụ trách), `hints` (tên gọi + chương đầu,
  cảnh giới, thế lực, địa điểm theo arc, nháp B13 — **dựng tự động, có thể sai/thiếu**), `summary_mentions` (các chương
  mà tóm tắt có nhắc đối tượng).
- Tóm tắt chương: `sqlite3 data/pntt.db "SELECT seq, summary FROM chapter_summaries WHERE seq BETWEEN A AND B"`
  (đọc lướt để tìm mốc), hoặc lọc theo tên với `LIKE`.
- Văn bản chương: `data/chapters/NNNN.txt` (NNNN = seq, 4 chữ số). Grep tên/từ khoá để định vị, rồi Read đoạn quanh đó
  để xác nhận chi tiết và lấy trích dẫn. Có thể Grep toàn bộ `data/chapters/` khi tìm manh mối (vd "vương phi",
  "kiếp trước", "thành thục").
- **CẤM** dùng script/regex để tự sinh kết quả. Grep/sqlite chỉ để tìm; quyết định do bạn đọc hiểu. Chỉ ghi điều văn bản
  nói; không dùng kiến thức ngoài văn bản.

## Mốc cần ghi (`type`)
- `kiep_truoc`  kiếp trước, thân phận/bản thể trước khi vào truyện hoặc trước khi gặp Hàn Lập (vd từng là ai, ở đâu)
- `xuat_than`   xuất thân, nguồn gốc, nơi sinh / nơi có được (trứng, bảo vật luyện từ đâu)
- `dia_diem`    đến một vùng/đại lục/giới/tông môn mới, ở lại lâu (không ghi mọi lần di chuyển nhỏ)
- `canh_gioi`   đột phá đại cảnh giới (Luyện Khí, Trúc Cơ, Kết Đan, Nguyên Anh, Hoá Thần, Luyện Hư, Hợp Thể, Đại Thừa,
                phi thăng…) hoặc cấp của linh thú/bảo vật; kỳ nhỏ chỉ ghi khi là bước ngoặt
- `the_luc`     gia nhập / rời / lập thế lực, thân phận trong thế lực (đệ tử, trưởng lão, khách khanh…)
- `danh_xung`   danh xưng/biệt hiệu mới được thiên hạ gọi (vd "Hàn trưởng lão", "Hàn lão ma", "… Thiên Tôn")
- `bien_doi`    biến đổi lâu dài của chính đối tượng (tiến hoá, thành thục, đoạt xá, dung hợp, hoá hình, làm khí linh…).
                Với nhân vật: thân ngoại hoá thân, đệ nhị Nguyên Anh, phân thân là THỰC THỂ ĐI KÈM, không phải biến đổi
                của nhân vật — nếu quan trọng thì ghi `su_kien`.
- `su_kien`     sự kiện lớn định hướng đời (gặp người/vật quan trọng, được truyền thừa, đại chiến then chốt); tối đa vài mốc mỗi arc
- `ket_cuc`     kết cục / trạng thái cuối (chết, phi thăng, trở lại thân phận cũ…)

## Output: `data/audit/b14/result_NN.json`
```json
{"id": "<id trong task>", "items": [
  {"type": "canh_gioi", "pre": false, "at": 212, "reveal": 212,
   "title": "Trúc Cơ thành công", "desc": "1–2 câu: chuyện gì, ở đâu, nhờ gì (≤ 220 ký tự)",
   "place": "Hoàng Phong Cốc", "quote": "trích nguyên văn ≤ 25 từ từ chương reveal", "conf": "high"}
]}
```
- `at` = seq chương sự việc XẢY RA trong mạch truyện. Mốc trước truyện / kiếp trước: `"pre": true, "at": null`.
- `reveal` = seq chương mà văn bản CHO NGƯỜI ĐỌC BIẾT điều này (thường = `at`; với kiếp trước/bí mật lộ sau thì là
  chương lộ ra). Bắt buộc, dùng để chống spoiler.
- `title` ngắn như nhãn timeline (≤ 60 ký tự). `place` = tên địa danh như trong truyện (hoặc "").
- conf: high = văn bản nói rõ; med = rõ nhưng thời điểm hơi mơ hồ; low = ghép từ nhiều chỗ.
- Sắp theo thứ tự thời gian (mốc `pre` đầu tiên). Chỉ ghi mốc trong các arc của task (trừ mốc `pre`).
- Mật độ: nhân vật chính ~12–25 mốc mỗi phần; đối tượng khác đủ để thấy trọn quá trình (thường 8–25 mốc).

## Lưu ý theo đối tượng
- Kiểm tra kỹ thông tin kiếp trước / bản thể trước khi gặp Hàn Lập, và các lần đổi thân phận/dạng — người đọc coi đây
  là phần quan trọng nhất. Tìm cả ở các chương kể lại (hồi tưởng, lời kể của nhân vật) để lấy `pre` + `reveal`.
- Linh thú/linh trùng: nguồn gốc (trứng/ấu trùng có được ở đâu), nở, mỗi lần tiến hoá/đổi màu, lúc **thành thục /
  trưởng thành**, trùng vương, biến dị, số lượng đàn nếu văn bản nêu, kết cục.

## Trả lời cuối
Số mốc theo type, các mốc conf low, và điểm bạn không tìm được trong văn bản.

## Bổ sung (đợt D)
- `hints` / `summary_mentions` trong task được dò tự động theo TÊN nên LẪN người/vật cùng tên khác (vd sư tỷ cùng tên, kẻ giả dạng).
  Luôn đối chiếu với đoạn văn gốc; loại mốc không thuộc đúng đối tượng.
- Bảo vật / linh thú / linh trùng: đọc kỹ, ghi cả các lần sử dụng then chốt, lần đổi chủ, nâng cấp, hư hại, tái luyện, đại chiến.
  Nếu đối tượng có ≥ 40 lô nhắc tên thì mục tiêu ≥ 15 mốc (nếu văn bản đủ chất liệu).
- Mọi `quote` phải chép nguyên văn từ chương `reveal` (kiểm tra bằng grep trước khi ghi).
- Một số seq (seq 1808–1870, 63 chương) là CHƯƠNG BẢN TRÙNG, không có trong DB; nếu quote tìm thấy cả ở seq đó và seq khác thì dùng seq nằm trong DB:
  kiểm bằng `sqlite3 data/pntt.db "select 1 from chapters where seq=N"`.
