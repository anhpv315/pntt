# Kiểm mẫu mục "giữ" (G-118)

Làm việc trong `/run/media/munbox/WORK/Project/pntt`. Đầu vào `data/audit/looks/mau/{M}.json`: 25 mục, mỗi mục nói rằng câu `quote` ở chương `seq` (file `data/chapters/NNNN.txt`, 4 chữ số) tả nhân vật `ten` và chứng minh `menh_de`. Một worker khác đã kết luận như vậy. Nhiệm vụ của bạn là **tìm chỗ sai**, đừng tin sẵn.

Với mỗi mục: mở chương `seq`, đọc cả cảnh (từ lúc người được tả xuất hiện tới lúc nêu tên; cần thì sang 2 chương trước, 3 chương sau). Liệt kê ai có mặt, khớp hành động và lời nói để biết câu tả chỉ ai. Rồi xét `menh_de` có đúng nội dung câu tả không.
- Hán-Việt và thuần Việt là một (bạch phát = tóc bạc). Tên viết lệch chính tả vẫn là một người. Hóa thân, bản thể, dạng cải trang tính là nhân vật đó.
- Ánh sáng, lớp hộ thể, pháp bảo không phải áo hay màu tóc.
- Không viết script để tự kết luận; grep chỉ để tìm chỗ đọc. Không sửa file nào khác.

Ghi `data/audit/looks/mau/{M}-kq.json`: mảng 25 phần tử
`{"id": 1, "ket": "dung|sai_nguoi|sai_noi_dung|trich_yeu|khong_ro", "la_ai": "<người thật nếu sai_nguoi>", "da_tra": [các chương đã đọc], "bang_chung": "<1 câu, dẫn chữ trong truyện>"}`
- `trich_yeu`: kết luận đúng nhưng câu trích không chứa chi tiết của mệnh đề.

Trả lời cuối, tiếng Việt, ngắn: STATUS, COUNTS theo `ket`, và từng mục không phải `dung` (id, tên, lý do 1 dòng).
