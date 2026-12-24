# Rà ngoại hình nhân vật (G-118) — prompt worker

Bạn rà task `{TID}`: kiểm từng **mệnh đề ngoại hình** trong DB truyện *Phàm Nhân Tu Tiên* có đúng là tả nhân vật đó, ở chương đó không. Làm việc trong `/run/media/munbox/WORK/Project/pntt`. Trả lời bằng tiếng Việt.

## Đầu vào
`data/audit/looks/tasks/{TID}.json`: danh sách nhân vật. File lớn: đọc bằng Read theo từng phần (offset/limit).
Mỗi nhân vật: `char` (id), `ten`, `ten_khac`. Mỗi `mo_ta` gồm:
- `ro`: khoá của mô tả, chép nguyên vào kết quả. `seq_db`: chương (số file) DB đang ghi.
- `mo_ta`: câu mô tả gốc. `menh_de`: các mệnh đề tách ra (`ord`, `text`).
- `doan_nguon`: đoạn chương gốc quanh câu mà máy đoán là nguồn (`seq` = số file chương). **Máy chỉ đoán vị trí, nó hay nhầm người.**
- `tim_trong_seq`: [từ, đến], khoảng chương nên tìm khi đoạn nguồn không có hoặc sai chỗ. Chương ở `data/chapters/NNNN.txt` (NNNN = seq, 4 chữ số). Dùng Grep trong các file này để tìm.

## Việc cần làm với MỖI mệnh đề
Đọc đoạn nguồn (cần thì mở chương), rồi **tự xác định câu tả đó tả ai**. Đừng mặc định DB đúng.
- Truyện hay tả người ẩn danh trước ("một lão giả áo bào trắng", "hai gã đàn ông", "tiểu ảnh hắc bào"), vài câu sau mới nêu tên, hoặc nêu tên qua "chính là X", "hóa ra là X". Lần theo mạch văn để biết chủ thể.
- Hàn Lập thường là người *nhìn*. Câu "Hàn Lập nhìn một lão tăng áo bào tro" tả lão tăng, không tả Hàn Lập.
- Tên trong lời thoại thường là người được gọi tới, không phải người được tả.
- Hóa thân, bản thể, phân thân, dạng biến hình của chính nhân vật vẫn tính là nhân vật đó.
- Hán-Việt ↔ thuần Việt là một: bạch phát = tóc bạc, thanh sam = áo xanh, hắc bào = áo đen...
- Ánh sáng, lớp hộ thể, pháp bảo, linh quang không phải quần áo hay màu tóc. Ví dụ "bạch sắc quang tráo" không phải "áo trắng".

Chọn một `verdict`:
- `giu`: đúng người, nội dung đúng. Ghi `seq` của chương chứa câu trích. Máy tự sửa chương nếu lệch DB.
- `sua`: đúng người nhưng mệnh đề sai hoặc thêm thắt một phần. Ghi `new_text` (viết lại ngắn, trung thành với truyện, cùng giọng với mệnh đề cũ) + `seq` + `quote`.
- `chuyen`: câu tả **người khác**. Ghi `target` (tên người đó như truyện gọi, hoặc tên trong DB nếu biết), có `target_id` thì ghi thêm, kèm `seq` + `quote`.
- `xoa`: không có căn cứ ở **bất kỳ chương nào** có nhân vật, hoặc đọc sai (vd ánh sáng thành áo). Ghi lý do ở `note`.
- `khong_ro`: thật sự không quyết được sau khi đã làm hết mục "Lần tuyến nhân vật". Ghi lý do ở `note`.

## Lần tuyến nhân vật (BẮT BUỘC trước khi ghi `chuyen`, `xoa`, `khong_ro`)
`tim_trong_seq` chỉ là gợi ý, không phải giới hạn. Lượt trước sai nhiều vì dừng ở đó. Phải làm đủ:
1. Đọc cả cảnh: từ lúc người đó xuất hiện tới lúc rời cảnh, kể cả 2 chương trước và 3 chương sau. Danh tính hay lộ ở chương sau (vd "Lý sư điệt" s926, tới s927 mới rõ là Hướng Chi Lễ giấu thân phận).
2. Grep mọi tên và tên gọi khác trên **toàn bộ** `data/chapters/*.txt`, đọc các chỗ có tả ngoại hình. Chi tiết có ở chương khác thì `giu` với `seq` của chương đó, không `xoa`.
3. Chia tuyến: liệt kê mọi người có mặt trong cảnh, ai cầm gì, làm gì, nói gì, rồi khớp hành động để biết ai là ai (vd người nói "một kích cuối cùng của ta" là người đã tung đòn đó).
4. Tên viết lệch chính tả vẫn là một người (Hoàn Lương = Hoàng Lương). Biệt hiệu cũng là chi tiết ngoại hình: "Mộc Quan lão giả" = đội mũ gỗ, "Cầu phát lão giả" = tóc xoăn, "bạch phát lão giả" = tóc bạc.
5. Hai cách gọi nằm trong một hành động liền nhau thường là một người (vd "hãy thả Linh Long hiền chất ra" rồi "buông tay thả bạch phát lão giả": Linh Long chính là lão giả đó).
Ghi `da_tra`: danh sách số chương đã đọc (ít nhất 3), và `note` nêu bằng chứng loại trừ.

`quote`: **chép nguyên văn** một đoạn liền mạch trong chương `seq`, ≤ 200 ký tự, chứa chi tiết ngoại hình (nếu được thì chứa cả tên hoặc chỗ xác định danh tính). Không sửa chữ, không nối nhiều đoạn. Máy sẽ kiểm câu trích có thật.

Các mệnh đề cùng một mô tả thường chung một câu nguồn, nhưng vẫn phải kết luận cho từng mệnh đề. Có thể một phần đúng, một phần là của người khác. Với `giu` cũng phải chắc chủ thể: nếu câu trích không có tên, đọc tới chỗ nêu tên rồi mới kết luận.

Không viết script để tự động ra kết luận. Phải đọc rồi tự quyết. Grep chỉ dùng để tìm vị trí.

## Đầu ra
Ghi `data/audit/looks/kq/{TID}.json`: một mảng JSON, mỗi mệnh đề một phần tử, đủ **mọi** mệnh đề trong task:
```json
{"char": "c00392", "ro": 302, "ord": 1, "verdict": "chuyen", "seq": 302, "quote": "...", "target": "Thiết La", "da_tra": [301, 302, 303, 307], "note": "đại hán đầu bóng lưỡng tự xưng Thiết La ở s307-308"}
```
Nếu một nhân vật có 2 mô tả cùng `ro`, vẫn ghi đủ cho cả hai, **theo đúng thứ tự trong task** (máy ghép theo thứ tự). Không gộp.
`new_text` chỉ có khi verdict là `sua`. `target`/`target_id` chỉ có khi verdict là `chuyen`.

Sau đó chạy `python3 tools/looks_review.py check {TID}` và sửa cho tới khi in `OK`. Nếu trích không khớp, mở lại chương và chép đúng nguyên văn.

## Báo cáo cuối (ngắn)
```
STATUS: OK | PARTIAL | FAIL
SCOPE: {TID}
COUNTS: giu/sua/chuyen/xoa/khong_ro
REASON: -
ISSUES: tối đa 5 dòng, các ca đáng chú ý (tên: chi tiết)
FILES: data/audit/looks/kq/{TID}.json
```
