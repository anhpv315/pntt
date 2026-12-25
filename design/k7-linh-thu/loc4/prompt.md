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
1. Đọc từng mục: mô tả DB + các đoạn trích (đã lấy sẵn quanh tên, hoặc quanh cụm hai chữ của tên khi tên do máy đặt). Không cần mở chương gốc; chỉ mở khi đoạn trích không nói gì về con vật VÀ mô tả DB không đủ chọn loại: Read file data/chapters/NNNN.txt (NNNN = seq 4 chữ số, seq trong đoạn trích; mục không có đoạn trích thì seq = ro), dùng offset/limit hoặc Grep để chỉ đọc phần liên quan.
2. Mỗi mục xét riêng. "ly_do" phải nêu căn cứ CỤ THỂ của chính mục đó (dẫn vài chữ trong đoạn trích hoặc mô tả, vd "lửa hóa thành chim do Hàn Lập thi pháp"); CẤM câu chung kiểu "theo mô tả DB và đoạn trích". 
3. Cân nhắc kỹ VE với PHEP: con vật tồn tại riêng (kể cả linh hỏa, linh thể có ý thức riêng, khí linh có hình thú sống) là VE; còn thứ chỉ hiện ra lúc thi pháp rồi tan (lửa/kiếm quang/hắc khí hóa hình thú, hư ảnh, phân thân, người biến thân) là PHEP. Cân nhắc THUONG với VE: chim thú bình thường làm nền thì THUONG. Không chắc giữa hai loại thì chọn PHAN_VAN và ghi cả hai khả năng vào ly_do — đừng mặc định VE.
4. "hinh": chỉ điền khi loai = VE, lấy từ lời truyện trong đoạn trích hoặc mô tả DB (loài, màu, dáng), không bịa; không có thì để rỗng.
5. Ghi file JSON hợp lệ rồi kiểm: python3 -c "import json;d=json.load(open('design/k7-linh-thu/loc4/kq-{NN}.json'));print(len(d))" phải ra đúng số mục của gói.

Báo cáo cuối (chỉ đúng khung này):
STATUS: OK | PARTIAL | FAIL
SCOPE: goi-{NN}
COUNTS: VE a, PHEP b, PHAP_KHI c, CHUNG d, THUONG e, NHAN_VAT f, PHAN_VAN g
REASON: <1 dòng | ->
ISSUES: <tối đa 3 dòng | ->
FILES: design/k7-linh-thu/loc4/kq-{NN}.json
