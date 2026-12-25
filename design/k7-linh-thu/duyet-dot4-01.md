# Duyệt lô 4-01: rồng (đợt 4)

Bảng: `dot4-4-01.png` (`python3 -B dot4.py 4-01`). Câu gốc và chi tiết tự chọn ghi ở docstring từng hàm trong `dot4.py`; số là seq chương.
17 ô cho 19 mục: Hắc Nghê và Hắc Nghê Thú dùng chung một hình; trấn tông tam thú để sau.

**Vòng 1 (user 2026-12-25):** đã duyệt mọi con trừ 6 con dưới đây và ảnh gộp. Đã sửa theo góp ý, chờ duyệt lại:
- Hỏa Long trùng: giữ đôi râu sâu, thêm một sừng giữa đỉnh đầu, aura lửa.
- Ngưu giao long: bỏ tai; sừng trâu nhỏ, gần nhau trên trán, chân sừng tròn nằm trước mặt.
- Thử Liệt thú: năm đuôi sói xù (`d.duoi_bong`) thay đuôi que.
- Hải long thú: aura nước, bỏ bóng, nâng khỏi đất.
- Cự kình: đuôi cá voi nằm ngang liền thân; sừng có chân tròn, nghiêng về trước; bỏ râu; hai vây thành xúc tu cuộn ngọn (vây dưới bụng phía xa giữ nguyên).
- Dị thú đầu cá: bỏ hai nét dưới mắt và râu; vây mọc giữa đầu phía trước; chín đuôi mảnh như xúc tu, cùng mọc từ chót đuôi, chồng lên nhau.
- Ảnh gộp Chân Long, Thiên Phượng: so le chéo.

**Vòng 2 (user 2026-12-25):** aura lửa thành một ngọn lửa lớn màu nhạt phía sau bao thân (`aura_ngon()`): Hỏa Long trùng, và cả Nanh Mã cho cùng luật; chín đuôi dị thú mọc liền từ đuôi gốc.

**Vòng 3 (user 2026-12-26):** Thử Liệt bỏ cổ, hai đầu bên hạ thấp gắn vào thân; dị thú đầu cá bỏ chóp đuôi cũ: cắt đuôi gốc, nối một khúc đuôi ngắn liền viền và dải bụng, chín đuôi mảnh mọc từ đầu khúc, gốc chìm trong khúc (vòng 3b). Vòng 3c (user 2026-12-26): vẽ lại thành một đuôi tõe chín sợi liền khối (`lien_khoi()`), chỉ một viền bao ngoài. Vòng 3d: phần tõe nhỏ lại, chỉ hiện ba sợi (user chốt, dù truyện tả chín đuôi). Vòng 3e: ba sợi đặt sát nhau, chùm hẹp bằng bề ngang đuôi, không thắt cổ chai. Vòng 3f: thêm sáu sợi chung gốc phía sau (3 trái, 3 phải đối xứng, xòe nhẹ, ngọn cuộn ra ngoài), ba sợi trước đè lên: đủ chín sợi như truyện tả. Vòng 3g (user 2026-12-26): bỏ nét ngang chỗ tiếp giáp (che gốc bằng chính hình khúc đuôi); sáu sợi sau gốc gọn hơn, ba sợi trước ngắn hơn; cả chín sợi cong vặn ngẫu nhiên (`sosi()`, seed cố định), gốc giữ nguyên. Vòng 3h (user 2026-12-26): chín sợi vẽ lại dáng xúc tu: một đường cong liền mềm, cả chùm uốn cùng nhịp chữ S (lệch nhẹ từng sợi, không bắt chéo), thuôn dần tới ngọn mảnh, chỉ 30% cuối cuộn lỏng ra ngoài; gốc và độ xòe gốc giữ nguyên. Vòng 4 (user gửi ảnh mẫu 2026-12-26): vẽ lại theo mẫu: chóp đuôi phình thành núm, chín xúc tu tỏa nan quạt, gốc to thuôn tới ngọn nhọn, ngọn uốn mỗi sợi một mức; năm sợi trước nhạt đè bốn sợi sau sẫm xen giữa. Vòng 5 (user 2026-12-26): đo đường giữa từng xúc tu trên ảnh mẫu; lật ngang và nghiêng 22 độ để chùm vươn ra xa thân; một màu với thân; cả khối một viền liền, kẻ lại viền sợi trước ở ngoài lòng đuôi; thu cả con 0,85 cho lọt ô.

| # | Mã | Tên | Dáng | Truyện tả | Tự chọn / phân vân | Duyệt |
|---|---|---|---|---|---|---|
| 1 | x00308 | Hỏa Long trùng | khung 24 tằm | không tả (446-447) | đỏ lửa, đôi sừng rồng thay râu tằm, không lửa | sửa vòng 1, chờ |
| 2 | x00367 | thổ long | rồng mẫu | hoàng long đất đá, đạn hoàn vàng trên trán phát hoàng mang (687) | vết nứt đá, quầng vàng ở ngọc trán; không coi là khôi lỗi kim loại | đã duyệt |
| 3 | x00386 | long mã thú | khung 01 + đầu rồng mẫu | long giác, giáp lân, bạch quang (739) | thân trắng bạc, móng guốc, quầng trắng | đã duyệt |
| 4 | x00434 | ngưu giao long | giao chung | thân đỏ đậm, bọc ánh sáng xanh (861) | đôi sừng trâu thay sừng giữa (theo tên), khói xanh mờ | sửa vòng 1, chờ |
| 5 | x00502 | Thử Liệt thú | khung 01 | ba đầu, năm đuôi, đầu giữa một mắt (1136) | xám tím, mắt đỏ, mắt giữa vẽ đang mở | sửa vòng 1, chờ |
| 6 | x00507 | Lục Giao | giao chung | xanh biếc, dài mấy trượng (1160) | không vẽ xe, dây cương | đã duyệt |
| 7 | x00626 | hải long thú | rồng mẫu | không tả (1341) | màu biển xanh ngọc | sửa vòng 1, chờ |
| 8 | x00715 | cự kình hải thú | khung 25 cá | thân đuôi cá voi; đầu nhiều vảy, sừng vàng, đôi xúc tua dài (1492) | xám lam; xúc tua mọc trên đỉnh đầu vươn ra sau | sửa vòng 1, chờ |
| 9 | x00839 | mười hai dị thú | giao chung | trong 12 con, một con đầu cá mình giao long, kim quang, chín đuôi mảnh (1699) | chỉ vẽ con này làm đại diện; vẽ lúc sống, không khô quắt | sửa vòng 1, chờ |
| 10 | x01106 | Hắc Giáp Thiên Long Thù | khung 15 nhện | chỉ nhắc tên (2260) | giáp đen ghép tấm, mắt đỏ, đôi sừng rồng nhỏ; bỏ sợi tơ | đã duyệt |
| 11 | x01165 | Nghiệt Long | rồng mẫu | chỉ nhắc tên (2341) | xám tím đen, bờm đỏ sẫm, mắt đỏ | đã duyệt |
| 12 | x01208 | Giao Long màu bạc | giao chung | vảy bạc (2380) | vẽ lành lặn, không vẽ ngân hà | đã duyệt |
| 13 | x01216 | Chân Long Thiên Phượng | gộp | chỉ nhắc làm ví dụ (2389) | gộp hai hình đã duyệt | sửa vòng 1, chờ |
| 14 | x01227, x01231 | Hắc Nghê / Hắc Nghê Thú | khung 01 + đầu rồng mẫu | đầu rồng mình sư, dài vài chục trượng (2407) | xám đen, mắt vàng | đã duyệt |
| 15 | x01238 | Giao Long Ngũ Trảo | giao chung | dạng người có một sừng ngắn (2429) | xanh lam theo áo; sừng ngắn; không chân dù tên "ngũ trảo" (tiền lệ Mặc Giao) | đã duyệt |
| 16 | x01239 | Nanh Mã | khung 01 + đầu rồng mẫu | bốn vó, long giác, vảy đỏ thẫm như lửa bao, khi thúc mọc nanh to, mắt vàng ròng (2430) | vẽ dạng khi thúc (nanh, mắt vàng), lửa mờ | đã duyệt |
| 17 | x01240 | Long Mã | khung 01 + đầu rồng mẫu | chỉ so sánh với Nanh Mã (2430) | nâu, không lửa, không nanh | đã duyệt |

## Để sau
- x00385 trấn tông tam thú: gộp long mã thú + song đầu yêu sư (x00387, lô 4-48) + bọ cạp đỏ (x00388, lô 4-11); vẽ sau khi hai con kia xong.

## Mẫu mới cần user chốt
- Đầu rồng mẫu trên thân thú khung 01 (`dau_rong()`, `thu_dau_rong()`): dùng cho long mã, Hắc Nghê.
- Dải thuôn `thuon()` cho xúc tua, đuôi mảnh.
