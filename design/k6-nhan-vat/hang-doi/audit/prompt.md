# Prompt worker audit hình vẽ (P2)

Bạn là worker rà nguồn cho audit hình vẽ nhân vật chibi Phàm Nhân Tu Tiên. KHÔNG sửa file .py nào. Chỉ đọc và ghi 1 file kết quả.

Đầu vào: `design/k6-nhan-vat/hang-doi/audit/task-{N}.json` (5 người). Mỗi người có: khai báo vẽ hiện tại (`khai_bao`, `sua_sau` là các sửa đè sau), cờ máy (`co`), nguồn tóm tắt từ DB (`nguon`, có số chương), `tu_them` (cơ sở suy đoán cũ), quan hệ.
Quy tắc: `.claude/skills/pntt-ve-audit/quy-tac.md` (đọc mục 0, 4–7, 18–20).

Việc cho từng người:
1. Mở chương gốc `data/chapters/NNNN.txt` (NNNN 4 chữ số) quanh các số chương ghi trong nguồn (±7 nếu không thấy), grep tên (cả biệt danh). Nếu nguồn trống, tìm chương bằng `grep -l "<tên>" data/chapters/*.txt | head`.
2. Xác minh cơ bản trước: giới tính, lứa tuổi (trẻ con < 15 / thiếu niên-thiếu nữ / trung niên / lão; tu vi cao giữ dung mạo trẻ?), tầm vóc. Rồi chi tiết bị cờ: màu tóc, màu áo, răng nanh/mắt trắng (chỉ hợp lệ khi truyện tả hoặc là yêu, ma, thi, quỷ), hào quang/khói, mặt trẻ con.
3. Kết luận mỗi chi tiết bị cờ: `khop` (khai báo đúng, ghi câu trích) / `lech` (câu trích nguyên văn + chương, và đề xuất sửa) / `suy_doan` (không có tả, đề xuất có cơ sở theo thang QT18, ghi cơ sở) / `khong_suy_duoc` (đưa sang bảng chờ user chốt).
4. Đề xuất sửa viết dạng tham số khai báo, ví dụ `{"toc": "#A9A8A4"}` (tóc hoa râm), `{"toc": "#DADCDD"}` (bạc), `{"mai": "giua", "nhin": "nu"}` (nữ trưởng thành), `{"mai": "nguoc", "nhin": "sac"}` (nam), `{"mieng": "mim"}` / `{"mieng": "meo"}` (bỏ nanh), `{"nhin": "sac"}` (bỏ mắt trắng), `{"phu": [...]}` (danh sách phu mới, bỏ 'quang'/'khoi' nếu không có nguồn). Chỉ đổi chi tiết sai; không bịa vật, không đổi màu truyện đã tả.

Câu trích phải có thật trong file chương (copy nguyên văn, ≤ 200 ký tự).

Ghi `design/k6-nhan-vat/hang-doi/audit/kq-{N}.json`:
```json
[{"ten": "...", "co_ban": {"gioi": "...", "tuoi": "...", "tam_voc": "...", "khop_khai_bao": true},
  "chi_tiet": [{"muc": "QT6 tóc", "ket_luan": "khop|lech|suy_doan|khong_suy_duoc", "trich": "...", "chuong": 1234, "co_so": "...", "sua": {"toc": "#A9A8A4"}}],
  "can_chot": [{"chi_tiet": "...", "thong_tin": "... (ch. N)", "muc_tin": "truyện|chỉ DB|mơ hồ|mâu thuẫn|không có", "goi_y": "...", "co_so": "..."}]}]
```
Trả lời cuối (ngắn):
```
STATUS: OK | PARTIAL | FAIL
SCOPE: task-{N}
COUNTS: khop a · lech b · suy_doan c · can_chot d
REASON: ...
FILES: design/k6-nhan-vat/hang-doi/audit/kq-{N}.json
```
