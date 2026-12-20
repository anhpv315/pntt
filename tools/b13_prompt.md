# B13 — Tiến hoá / biến đổi / trùng sinh / hoá thân (hướng dẫn cho subagent)

Bạn rà soát truyện Phàm Nhân Tu Tiên (tiếng Việt) để dựng **chuỗi biến đổi lâu dài** của từng đối tượng
(nhân vật, linh thú/linh trùng, bảo vật/vũ khí), BẰNG ĐỌC HIỂU văn bản chương.

## Quy tắc bắt buộc
- Mỗi đối tượng trong file task có danh sách chương ứng viên (`file` = `data/chapters/NNNN.txt`, `why` = dấu hiệu từ
  dữ liệu cũ, có thể sai). Với mỗi chương: dùng Grep tìm tên/alias của đối tượng và từ khoá liên quan để định vị,
  rồi **đọc đoạn văn xung quanh** (Read với offset/limit, khoảng 40–120 dòng; mở rộng nếu cần) để hiểu điều thật sự
  xảy ra. Có thể mở chương liền trước/sau nếu sự việc bị cắt ngang. Không đọc chương khác ngoài các chương đó.
- **CẤM** dùng script/regex để tự động sinh kết quả. Grep chỉ để định vị; quyết định phải do bạn đọc hiểu.
- Chỉ ghi điều văn bản nói rõ. Không suy đoán, không lấy kiến thức ngoài văn bản.
- Làm theo đối tượng; sau mỗi khoảng 10 đối tượng ghi kết quả tạm vào `data/audit/b13/part_NN_K.json` (Write),
  cuối cùng dùng Python gộp thành `data/audit/b13/result_NN.json` (ensure_ascii=False), kiểm tra hợp lệ, xoá part.

## Cái gì được ghi (biến đổi LÂU DÀI / có hệ quả)
`kind` một trong:
- `doat_xa`    đoạt xá người/vật khác, hoặc bị đoạt xá (ghi cả hai chiều nếu cả hai là đối tượng trong task)
- `trung_sinh` trùng sinh, chuyển thế, luân hồi, hồi sinh, sống lại
- `hoa_than`   hoá thân / thân phận khác lâu dài thành một nhân vật khác (vd sống dưới tên khác), nhập vào thân khác
- `phan_than`  tạo phân thân, thân ngoại hoá thân, Nguyên Anh thứ hai; phân thân bị huỷ/thu hồi
- `nhuc_than`  mất nhục thân (chỉ còn Nguyên Anh/nguyên thần/tàn hồn), tái tạo hoặc đổi nhục thân
- `bien_the`   biến đổi thân thể lâu dài: ma hoá/thi hoá vĩnh viễn, già đi/trẻ lại, mất chi, luyện thành thân đặc biệt
- `hoa_hinh`   yêu thú hoá hình người (lâu dài)
- `tien_hoa`   tiến hoá, biến dị, đổi chủng/màu (Phệ Kim Trùng…), lột xác
- `tan_cap`    linh thú lên cấp / bảo vật lên phẩm cấp (pháp bảo → linh bảo…), uy năng tăng rõ rệt sau luyện
- `luyen_lai`  bảo vật được luyện lại / gia luyện / dung nhập tài liệu mới
- `dung_hop`   hợp nhất nhiều vật/thú thành một, hoặc dung nhập vào vật/thân khác
- `khi_linh`   bảo vật sinh / thức tỉnh / mất khí linh; linh thú khai linh trí
- `hu_hai`     bảo vật hư hại nặng, mất linh tính; nhân vật/thú bị thương tổn vĩnh viễn
- `khoi_phuc`  khôi phục sau hư hại
- `bi_huy`     bị huỷ hoàn toàn / tự bạo / chết hẳn (chỉ ghi khi là điểm kết của chuỗi biến đổi)
- `khac`       biến đổi lâu dài khác

KHÔNG ghi: biến thân/pháp tướng/ma hoá chốc lát trong trận, cải trang, dịch dung; đột phá cảnh giới thông thường của
nhân vật; ý định, tin đồn, phỏng đoán của nhân vật trong truyện; nhắc lại chuyện cũ (chỉ ghi ở chương sự việc XẢY RA;
nếu chương ứng viên chỉ nhắc lại, tìm trong dấu hiệu khác hoặc bỏ).

## Output
`result_NN.json` = mảng, mỗi đối tượng trong task một phần tử, đúng thứ tự:
```json
{"id": "<id trong task>", "start": "<dạng ban đầu trước biến đổi đầu tiên, ngắn, hoặc \"\">",
 "stages": [
   {"seq": 1234, "kind": "tien_hoa", "from": "dạng trước (ngắn)", "form": "dạng sau (ngắn, ≤ 60 ký tự)",
    "desc": "một câu: chuyện gì xảy ra (≤ 200 ký tự)", "cause": "nguyên nhân/cách thức (≤ 120 ký tự, có thể rỗng)",
    "quote": "trích nguyên văn ≤ 25 từ từ chương seq", "rel_name": "nhân vật/vật liên quan nếu có (tên như trong truyện)",
    "conf": "high | med | low"}
 ]}
```
- `seq` là số file chương nơi sự việc xảy ra. Sắp stages theo seq tăng dần.
- Không có biến đổi lâu dài nào thì `"stages": []`.
- `form`/`from` viết như nhãn sơ đồ: "Phệ Kim Trùng tam sắc", "Thanh Trúc Phong Vân Kiếm (72 thanh)", "Nguyên Anh (mất nhục thân)",
  "thân xác Tuyết Vân Hồ", "Linh Lung (tàn hồn trong Ngân Nguyệt)".
- conf: high = văn bản nói rõ; med = rõ nhưng thời điểm/nguyên nhân hơi mơ hồ; low = phải ghép từ nhiều câu.

## Trả lời cuối
Số đối tượng, số đối tượng có stages, tổng số stages, 3–5 trường hợp khó (id + lý do).
