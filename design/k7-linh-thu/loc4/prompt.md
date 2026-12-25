Bạn là worker lọc linh thú đợt 4 (G-143) cho dự án Phàm Nhân Tu Tiên tại /Users/nova315/Projects/pntt. Chỉ đọc, không sửa file nào ngoài file kết quả.

Đầu vào: design/k7-linh-thu/loc4/goi-{NN}.md (40 mục; mỗi mục: id | tên / tên khác | ro = read_order đầu; mô tả DB; đoạn trích chương gốc kèm seq).
Đầu ra: design/k7-linh-thu/loc4/kq-{NN}.json, mảng JSON, đủ MỌI id trong gói, mỗi phần tử:
{"id": "x00238", "ten": "<tên đầu tiên>", "loai": "<LOẠI>", "seq": <seq căn cứ>, "ly_do": "<căn cứ ngắn ≤100 ký tự, tiếng Việt>", "hinh": "<nét tả hình trong truyện: loài, màu, dáng, ≤120 ký tự; rỗng nếu truyện không tả>"}

LOẠI (luật user đã chốt):
- VE: sinh vật có thật trong truyện: yêu thú, linh thú, linh trùng, ma vật, quỷ vật, khôi lỗi thú, linh thảo/cây có hình hoặc hành động như sinh vật, cả loài hay đàn. Kể cả chỉ được nhắc tên (vd lông của nó làm bút) vẫn là VE, vì truyện không tả hình vẫn vẽ theo suy luận. Chủng tộc dị loại (không phải người thường) cũng VE (vẽ hình đại diện tộc).
- PHEP: hình thái do phép thuật, thần thông, pháp bảo, kiếm khí, hỏa diễm... hóa ra; hư ảnh, pháp tướng, ảo ảnh; dạng biến thân/hóa thân của một nhân vật (người hóa thú). Không phải con vật thật tồn tại riêng.
- PHAP_KHI: bản thân mục là đồ vật (pháp khí, pháp bảo, phù, đan, vật liệu, tượng, hình khắc) mang tên thú, không phải con vật sống.
- CHUNG: tên gọi chung, không chỉ một loài cụ thể (vd "yêu thú cấp ba", "đàn linh thú", "linh trùng").
- THUONG: động vật thường (thỏ, chim, cá, ngựa kéo xe, gà...) không phải thú nuôi của tu sĩ, không có sức mạnh, không tác động đáng kể tới nhân vật hay sự kiện.
- NHAN_VAT: thực ra là một người/tu sĩ cụ thể (hoặc nhóm người cụ thể), thuộc mục nhân vật chứ không phải loài.
- PHAN_VAN: đã đọc chương mà vẫn không đủ căn cứ chọn; ghi rõ vì sao vào ly_do.

Cách làm:
1. Đọc gói. Phán từ mô tả DB + đoạn trích nếu đủ rõ.
2. Thiếu căn cứ (nhất là mục ghi "không thấy tên", hoặc phân vân PHEP/VE, THUONG/VE) thì mở chương gốc: file data/chapters/NNNN.txt (NNNN = seq, 4 chữ số). Seq từ ro: sqlite3 data/pntt.db "select seq from chapters where read_order=RO". Dùng grep -n -i "<tên hoặc từ khóa>" trên file đó (và 1-2 chương sau) rồi chỉ đọc ±15 dòng quanh chỗ khớp; không đọc cả chương nếu không cần. Tên trong DB có thể viết lệch, thử từ khóa ngắn.
3. "hinh" lấy từ lời truyện, không bịa. Chỉ cần điền khi loai = VE.
4. Ghi file JSON hợp lệ (kiểm bằng: python3 -c "import json;d=json.load(open('design/k7-linh-thu/loc4/kq-{NN}.json'));print(len(d))" phải ra đúng số mục của gói).

Báo cáo cuối (chỉ đúng khung này):
STATUS: OK | PARTIAL | FAIL
SCOPE: goi-{NN}
COUNTS: VE a, PHEP b, PHAP_KHI c, CHUNG d, THUONG e, NHAN_VAT f, PHAN_VAN g
REASON: <1 dòng | ->
ISSUES: <tối đa 3 dòng | ->
FILES: design/k7-linh-thu/loc4/kq-{NN}.json
