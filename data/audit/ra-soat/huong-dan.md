# Rà soát thực thể (hướng dẫn cho subagent)
Thư mục gốc: `/run/media/munbox/WORK/Project/pntt`. Dùng `python3` (không có lệnh `python`). KHÔNG sửa DB, code hay file log; chỉ ghi đúng file kết quả của mình. Không tạo subagent.
Nguồn: chương gốc `data/chapters/NNNN.txt` (NNNN = `seq`, 4 chữ số; bỏ qua số in trong tiêu đề). DB chỉ đọc: `sqlite3.connect('file:data/pntt.db?mode=ro',uri=True)`: `characters(id,name,first_ro,last_ro,flags)`, `character_names`, `character_mentions(char_id,batch,name,first_chapter=seq)`, `character_profiles(char_id,ro,description)`, `entities`, `entity_mentions(entity_id,...)`, `life_events(subj_id,at_seq,title,descr,quote)`, `chapter_summaries(seq,summary)`, `chapters(seq,read_order)`. Các cột `_ro` là read_order, LỆCH với seq từ seq 1871: đổi qua bảng chapters.
Hồ sơ DB có thể sai: BẮT BUỘC đọc chương gốc quanh chỗ nhắc trước khi kết luận. Dùng script để tìm, nhưng quyết định phải do đọc hiểu. Chỉ dựa vào văn bản, không dùng trí nhớ về truyện. Người trùng họ/chức danh thường là người KHÁC: chỉ gộp khi có bằng chứng (cùng cảnh, tên riêng lộ ra, chi tiết trùng khớp). Người có thể là nhân vật đã có trang (flags không có generic): tìm theo tên trong cùng cảnh.
Mọi kết luận khác `giu` phải có `seq` và `quote` nguyên văn (≤ 25 từ, chép đúng từ chương). conf: high = văn bản nói rõ; med = nhiều chi tiết khớp; low = nghi ngờ.

## Loại A: nhân vật bị ẩn vì cờ generic (file g123_*.json)
Mỗi id chọn một `action`:
- `gop`: là cùng một người với `keep` (id có trang hoặc id generic khác); ghi `keep`.
- `mo_trang`: một cá nhân xác định, có danh xưng riêng hoặc vai trò rõ (nói, hành động, ảnh hưởng tình tiết ở ≥ 2 cảnh), nên có trang; kèm `ten` hiển thị (tên phân biệt được, vd "Lý trưởng lão (Tinh Cung)"), `gioi_tinh`, `ket_cuc` (seq chết + ghi chú, hoặc null). Nếu nhiều id là một người: chọn một id `mo_trang`, các id khác `gop` vào nó.
- `giu`: để ẩn (gom nhiều người, nhóm người, người qua đường, không đủ thông tin).
- `lan`: id này trộn nhiều người khác nhau mà có người quan trọng; ghi `tach`: [{"seqs":[...],"la":"id hoặc tên"}].

## Loại B: vật phẩm, sinh vật, nhân vật còn ghi chú trong gaps (file vat_*.json; `notes` là ghi chú cũ, có thể đã xử lý hoặc sai)
`action`: `gop` (kèm `keep`) · `tach` (kèm `tach`) · `an` (tên chung/khái niệm, không phải một vật cụ thể) · `sua` (kèm `sua`: mô tả ngắn việc cần sửa: đổi tên, bỏ tên gọi khác, chủ sở hữu sai, mốc đời sai/thiếu kèm seq) · `giu` (ổn, hoặc không đủ căn cứ).

## Kết quả
Ghi JSON vào file được giao: `[{"id","name","action",...trường kèm..., "seq":N,"quote":"...","ly_do":"1 câu","conf":"high|med|low"}]`, ĐỦ mọi id trong file đầu vào. Ghi dần sau mỗi ~5 id để không mất việc. Cuối cùng tự kiểm bằng script: đủ id, quote có thật trong chương `seq`.
Trả lời cuối đúng mẫu, không thêm gì:
STATUS: OK | PARTIAL | FAIL
SCOPE: ...
COUNTS: số id theo action
REASON: ...
ISSUES: tối đa 5 dòng
FILES: ...
