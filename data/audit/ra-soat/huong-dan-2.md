# Dòng đời + phiếu vẽ (hướng dẫn cho subagent)
Thư mục gốc: `/run/media/munbox/WORK/Project/pntt` (đường dẫn /Users/... trong các hướng dẫn cũ là thư mục này). Dùng `python3`. KHÔNG sửa DB, code, log; chỉ tạo các file kết quả nêu dưới. Không tạo subagent. Script nháp đặt trong thư mục con của scratchpad mang tên nhóm của bạn (vd nhom_3).
Đầu vào: `data/audit/ra-soat/nhom_N.json`: [{id, ten, dong_doi, phieu_ve}]. Các id này vừa được gộp/mở trang: xem mọi tên và chỗ nhắc trong DB (`character_names`, `character_mentions.first_chapter` = seq, `character_profiles`), rồi ĐỌC chương gốc `data/chapters/NNNN.txt` quanh các chỗ đó. Cột `_ro` là read_order, không phải seq (đổi qua bảng `chapters`).

## Việc 1: dòng đời (người có `dong_doi: true`)
Theo `tools/b14_prompt.md` (loại mốc, trường, quy tắc `at`/`reveal`). Không có file task: tự lấy phạm vi từ chỗ nhắc. Nhân vật phụ nên 2–8 mốc, đủ thấy vai trò; không thêm thắt. Quote nguyên văn ≤ 25 từ có trong chương `reveal`.
Ghi `data/audit/b14/result_R2_<id>.json`: {"id": "...", "items": [...]}. Người không đủ mốc nào vẫn ghi items rỗng.

## Việc 2: phiếu vẽ (mọi người)
Theo `design/k6-nhan-vat/hang-doi/prompt.md` (đọc các file nó dặn). Tên trong khai báo M()/F() phải ĐÚNG bằng `ten` trong đầu vào. Ghi mọi người vào `design/k6-nhan-vat/hang-doi/phieu-L6-N.md`. Chương gốc không tả gì và bối cảnh không đủ suy ra thì ghi `BỎ: <lý do>` (web sẽ dùng hình bóng). Màu/kiểu suy đoán phải ghi ở tu_them.

## Tự kiểm rồi trả lời
Kiểm bằng script: đủ file, quote có thật, dòng khai báo eval được. Trả lời cuối đúng mẫu STATUS / SCOPE / COUNTS (số mốc, số vẽ, số bỏ) / REASON / ISSUES (≤ 5 dòng) / FILES.
