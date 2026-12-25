# Duyệt lô 4-01: rồng (đợt 4)

Bảng: `dot4-4-01.png` (`python3 -B dot4.py 4-01`). Câu gốc và chi tiết tự chọn ghi ở docstring từng hàm trong `dot4.py`; số là seq chương.
17 ô cho 19 mục: Hắc Nghê và Hắc Nghê Thú dùng chung một hình; trấn tông tam thú để sau.

| # | Mã | Tên | Dáng | Truyện tả | Tự chọn / phân vân | Duyệt |
|---|---|---|---|---|---|---|
| 1 | x00308 | Hỏa Long trùng | khung 24 tằm | không tả (446-447) | đỏ lửa, đôi sừng rồng thay râu tằm, không lửa | chờ |
| 2 | x00367 | thổ long | rồng mẫu | hoàng long đất đá, đạn hoàn vàng trên trán phát hoàng mang (687) | vết nứt đá, quầng vàng ở ngọc trán; không coi là khôi lỗi kim loại | chờ |
| 3 | x00386 | long mã thú | khung 01 + đầu rồng mẫu | long giác, giáp lân, bạch quang (739) | thân trắng bạc, móng guốc, quầng trắng | chờ |
| 4 | x00434 | ngưu giao long | giao chung | thân đỏ đậm, bọc ánh sáng xanh (861) | đôi sừng trâu thay sừng giữa (theo tên), khói xanh mờ | chờ |
| 5 | x00502 | Thử Liệt thú | khung 01 | ba đầu, năm đuôi, đầu giữa một mắt (1136) | xám tím, mắt đỏ, mắt giữa vẽ đang mở | chờ |
| 6 | x00507 | Lục Giao | giao chung | xanh biếc, dài mấy trượng (1160) | không vẽ xe, dây cương | chờ |
| 7 | x00626 | hải long thú | rồng mẫu | không tả (1341) | màu biển xanh ngọc | chờ |
| 8 | x00715 | cự kình hải thú | khung 25 cá | thân đuôi cá voi; đầu nhiều vảy, sừng vàng, đôi xúc tua dài (1492) | xám lam; xúc tua mọc trên đỉnh đầu vươn ra sau | chờ |
| 9 | x00839 | mười hai dị thú | giao chung | trong 12 con, một con đầu cá mình giao long, kim quang, chín đuôi mảnh (1699) | chỉ vẽ con này làm đại diện; vẽ lúc sống, không khô quắt | chờ |
| 10 | x01106 | Hắc Giáp Thiên Long Thù | khung 15 nhện | chỉ nhắc tên (2260) | giáp đen ghép tấm, mắt đỏ, đôi sừng rồng nhỏ; bỏ sợi tơ | chờ |
| 11 | x01165 | Nghiệt Long | rồng mẫu | chỉ nhắc tên (2341) | xám tím đen, bờm đỏ sẫm, mắt đỏ | chờ |
| 12 | x01208 | Giao Long màu bạc | giao chung | vảy bạc (2380) | vẽ lành lặn, không vẽ ngân hà | chờ |
| 13 | x01216 | Chân Long Thiên Phượng | gộp | chỉ nhắc làm ví dụ (2389) | gộp hai hình đã duyệt | chờ |
| 14 | x01227, x01231 | Hắc Nghê / Hắc Nghê Thú | khung 01 + đầu rồng mẫu | đầu rồng mình sư, dài vài chục trượng (2407) | xám đen, mắt vàng | chờ |
| 15 | x01238 | Giao Long Ngũ Trảo | giao chung | dạng người có một sừng ngắn (2429) | xanh lam theo áo; sừng ngắn; không chân dù tên "ngũ trảo" (tiền lệ Mặc Giao) | chờ |
| 16 | x01239 | Nanh Mã | khung 01 + đầu rồng mẫu | bốn vó, long giác, vảy đỏ thẫm như lửa bao, khi thúc mọc nanh to, mắt vàng ròng (2430) | vẽ dạng khi thúc (nanh, mắt vàng), lửa mờ | chờ |
| 17 | x01240 | Long Mã | khung 01 + đầu rồng mẫu | chỉ so sánh với Nanh Mã (2430) | nâu, không lửa, không nanh | chờ |

## Để sau
- x00385 trấn tông tam thú: gộp long mã thú + song đầu yêu sư (x00387, lô 4-48) + bọ cạp đỏ (x00388, lô 4-11); vẽ sau khi hai con kia xong.

## Mẫu mới cần user chốt
- Đầu rồng mẫu trên thân thú khung 01 (`dau_rong()`, `thu_dau_rong()`): dùng cho long mã, Hắc Nghê.
- Dải thuôn `thuon()` cho xúc tua, đuôi mảnh.
