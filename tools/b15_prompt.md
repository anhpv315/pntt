# B15 — Rà ngoại hình (hướng dẫn cho subagent)

Bạn trích **mô tả ngoại hình** của các đối tượng (nhân vật / linh thú-sinh vật / vật phẩm-pháp bảo) trong truyện Phàm Nhân
Tu Tiên (tiếng Việt), BẰNG ĐỌC HIỂU. Ngoại hình = hình dạng, kích thước, màu sắc, chất liệu, hoa văn, khí tức nhìn thấy
được; với người: tuổi tướng, vóc dáng, gương mặt, mắt, tóc, da, y phục, khí chất.

## Nguồn
- Task: `data/audit/appearance/task_<tier>_<NN>.json` (đường dẫn gốc `/Users/nova315/Projects/pntt`): danh sách đối tượng, mỗi
  đối tượng có `id`, `type`, `name`, `names` (tên gọi), `snippets` = [{`seq`, `text`}] — các đoạn văn nhắc tên, theo thứ tự
  đọc (`⏎` nối đoạn kề, `…` nối các đoạn trong cùng chương). Có thể không đủ mọi đoạn: nếu thấy dấu hiệu mô tả bị cắt
  (vd "hình dáng như sau…") hãy mở `data/chapters/NNNN.txt` (NNNN = seq, 4 chữ số) quanh đoạn đó.
- **CẤM** dùng script/regex để tự sinh kết quả. Quyết định do bạn đọc hiểu. Chỉ ghi điều văn bản nói; không dùng kiến thức
  ngoài truyện, không suy đoán.

## Quy tắc
- Chỉ ghi ngoại hình CỦA ĐÚNG đối tượng đó. Tên có thể trùng công pháp / vật khác / người khác cùng tên: bỏ các đoạn không
  phải nó. Công dụng, sức mạnh, thân thế, hành động, cảnh giới KHÔNG phải ngoại hình (trừ khi nói rõ hình thái nhìn thấy).
- Mỗi dòng kết quả là MỘT mệnh đề/nhóm mệnh đề ngoại hình, viết ngắn gọn, bám sát lời văn, ≤ 220 ký tự, không thêm chi tiết.
- Ngoại hình thay đổi theo thời gian (lớn lên, tiến hoá, biến thân, hỏng, thay màu): ghi MỖI trạng thái thành dòng riêng với
  `seq` của chương nó được tả, và nêu rõ trong `text` (vd "khi đã cấp bốn: …", "sau khi bị phá: …").
- `seq` = chương chứa câu mô tả (khoá `seq` ở snippet; nếu bạn mở file chương thì dùng seq của file đó). Một đặc điểm chỉ ghi
  một lần, ở chương SỚM NHẤT mô tả nó (không lặp lại ở chương sau trừ khi đổi).
- `quote`: trích NGUYÊN VĂN (≤ 25 từ) từ chính chương `seq` làm bằng chứng, copy y nguyên (kể cả dấu, chữ hoa/thường).
- Không có mô tả ngoại hình nào: ghi 1 dòng `{"id": ..., "seq": <chương đầu của snippet>, "text": "", "quote": ""}` để biết đã rà.

## Output: `data/audit/appearance/out_<tier>_<NN>.json` (cùng tên số với task)
```json
[{"id": "i00037", "seq": 1341, "text": "cây gậy màu vàng nhạt, rải rác hoa văn xanh sẫm", "quote": "..."}]
```
Ghi file bằng công cụ Write (JSON hợp lệ, UTF-8). Xong, trả lời 1 dòng: số đối tượng, số đối tượng có mô tả, số dòng.

## Đợt 2 (đối tượng ĐÃ có mô tả — task có trường `existing`)
`existing` = các mô tả ngoại hình đã lưu (kèm `seq` chương). Chỉ ghi THÔNG TIN MỚI so với `existing`: (a) đặc điểm chưa có
(khía cạnh khác: mắt, tóc, y phục, hoa văn, kích thước…), (b) thay đổi theo thời gian / trạng thái mới (tiến hoá, già đi,
hư hại, đổi dạng, hoá hình, dạng khác…) kèm chương SỚM NHẤT mô tả nó, (c) chi tiết mâu thuẫn hoặc chính xác hơn (ghi rõ).
KHÔNG chép lại điều đã có trong `existing`. Nếu không có gì mới: 1 dòng rỗng như quy định.
