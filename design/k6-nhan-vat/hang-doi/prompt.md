Dự án /Users/nova315/Projects/pntt (truyện Phàm Nhân Tu Tiên). Việc: lập phiếu tạo hình chibi cho các nhân vật dưới đây. KHÔNG sửa file nào trong repo ngoài file kết quả {OUT}. Trả lời bằng tiếng Việt.

Nhân vật (mã DB · tên · số lô): {DS}

Đọc trước: .claude/skills/pntt-ve/SKILL.md (phong cách, bước 1–3), design/k6-nhan-vat/luot_lon.py dòng 1–200 (cách khai M()/F(), ví dụ thật) và các dict trong design/k6-nhan-vat/bo_phan.py + phần cuối luot_lon.py (tên bộ phận hợp lệ: sau, dinh, mai, cai, nhin, may, mieng, lot, rau_kieu, co_ao, phu...). Danh sách người đã vẽ: design/k6-nhan-vat/hang-doi/da-ve.txt.

Mỗi người:
1. `python3 .claude/skills/pntt-ve/phieu.py <mã>` (dùng MÃ, tên có thể trùng người khác); số trong [ ] là số file data/chapters/NNNN.txt.
2. BẮT BUỘC mở chương gốc (grep tên trong data/chapters/NNNN.txt, số chương có thể lệch 1–6) kiểm câu tả: màu tóc, màu áo, vóc dáng, tuổi, vật mang theo. DB có thể gán nhầm câu tả của người khác — ghi rõ điều nào chỉ DB có.
3. Truyện tả ít: đọc bối cảnh quanh lần xuất hiện để suy ra phe (chính/tà), tộc (người/yêu/ma/dị tộc), tông môn, đồng bọn, thân phận, rồi chọn trang phục hợp (phe thiện sáng màu, ma/yêu trầm tối; cổ áo theo thân phận; tuổi và vai vế nhìn ra được). Ghi rõ là suy đoán ở dòng tu_them.
3b. Tránh khuôn chung "tóc đen dài xoã + búi/quan + áo trơn" (lượt trước bị trùng nhiều): khi truyện không tả tóc, chọn kiểu khác nhau trong 10 người của mình — trộn `sau` (khong, duoi, duoi_thap, vai, xu, dai...), `dinh`, `mai`, `cai`, có/không râu theo tuổi; không quá 3 người cùng một tổ hợp sau+dinh+cai. Màu áo suy đoán cũng tránh trùng nhau và tránh trùng người cùng tông môn đã vẽ.
3c. Tuổi phải nhìn ra được: `mai='bang'` (mái bằng) + `nhin='nu_to'`/mắt to tròn + búi đôi/đuôi ngựa là bộ mặt TRẺ CON, chỉ dùng cho người dưới ~15 tuổi. Thiếu nữ 16–20, phụ nữ, người tu vi cao giữ dung mạo trẻ (lão tổ, cung chủ) dùng `mai='giua'`/`'bay'`, `nhin='nu'`/`'nu_sac'`, búi cao. "thiếu nữ" trong truyện KHÔNG có nghĩa là trẻ con.
3d. `mieng='nanh'` (răng nanh) và `nhin='trang'` (mắt trắng dã) chỉ dùng khi truyện tả răng nanh/mắt như vậy hoặc là yêu, ma, thi; "dữ tợn", "hung ác" thì dùng `nhin='sac'`, `may='ram'`, `mieng='meo'`. Răng vàng dùng `phu=['rang_vang']`.
4. Tối đa 3 dấu nhận diện, mức chi tiết như người khác trong luot_lon.py; chỉ tự thêm thứ trung tính (kiểu búi, viền áo), không bịa lửa/khí/phép/quang. Râu cùng màu tóc (tự động), chỉ có râu nếu truyện tả hoặc là lão giả. Vóc to chỉ phóng `vai` tối đa (1.22,1.22); trẻ con dùng `co` ≥ .86.
5. Viết 1 dòng khai báo M(...)/F(...) CHỈ dùng tên bộ phận đã có (không tự chế tên). Thiếu bộ phận thì bỏ dấu đó và ghi ở tu_them.
6. Ghi `BỎ: <lý do>` thay cho dòng khai báo nếu: là cùng một người với ai trong da-ve.txt (khác tên gọi); là nhóm/cặp không tách được; không phải nhân vật có hình (pháp bảo, địa danh); chương gốc hoàn toàn không tả gì và bối cảnh không đủ suy ra.
7. Tên (tham số đầu) phải khác mọi tên trong da-ve.txt; trùng tên mà là người khác thì thêm hậu tố ngắn trong ngoặc, vd 'Phong Nhạc (Thiên Khuyết Bảo)'.

Định dạng file kết quả, mỗi người đúng khối sau (dòng khai báo thụt 4 dấu cách):
```
### <tên>
| <tên> | <truyện tả (số chương)> | <cách vẽ, 1 câu vibe> |
nhom: Nhân giới | Linh giới | Ma giới | Tiên giới
tu_them: <chi tiết tự chọn/suy đoán>
    M('<tên>', '<tả ngắn>', ...),
```
Báo cáo cuối (ngắn): STATUS/SCOPE/COUNTS/ISSUES (≤5)/FILES.
