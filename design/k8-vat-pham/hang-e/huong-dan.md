# Hạng E: hướng dẫn khai báo và audit

Mỗi món là một dòng trong `hang-e/khai/NN.tsv`; script `hang_e.py` tự dựng hình. Không viết SVG, không sửa file .py, không sửa DB.

## Định dạng: 10 cột cách nhau bằng TAB, không có dòng tiêu đề
`id  khung  than  phu  aura  so  hieu  muc  can_cu  hoi`
- khung: mã trong bảng cuối file. Giữ số 0 đầu (`01`).
- than: màu thân. Mảng tối tự tính từ màu này. phu: màu phần phụ ghi ở bảng. aura: quầng quanh vật, cùng tông với vật nhưng sáng hơn. Cả ba dạng `#RRGGBB` chữ HOA.
- so: `1`, `2`, `3`, `4` (bộ đúng bốn món), `n` (năm hình nhỏ, cho bộ từ 5 món). Mặc định là `1`. Vật liệu, khoáng, đan, phù được nhắc như một thứ thì vẽ một hình lớn, dù truyện có nhiều viên hay nhiều khối; chỉ dùng 2, 3, n khi bản thân vật là một bộ (đôi câu, bộ năm cờ, mấy cây trụ). Khung 10, 11, 34, 46 và dong_da, vay, hat, vai_giot đã là nhiều món sẵn nên để `1`.
- Bộ có nhiều màu (đôi kiếm một trắng một đen): nối màu bằng dấu `+` trong cột than hoặc phu, ví dụ `#F2F4F6+#3E3E4A` với so = 2.
- Một vật nhiều màu (ngũ sắc, thất sắc, bảy màu, nửa đỏ nửa đen): cột than nối các màu bằng `+` với so = 1, thân sẽ loang đều các màu đó. Cột phu khi đó chỉ một màu.
- hieu: `-` là mặc định. `set`, `lua`, `suong` chỉ khi truyện tả vật đang có sét, lửa, sương khói quanh nó.
- muc: `CH` truyện tả màu hoặc dáng; `SL` suy luận từ tên, chất liệu, chủ nhân; `BONG` bóng vật; `BO` không phải đồ vật.
- can_cu: tối đa khoảng 90 ký tự tiếng Việt. CH thì ghi số chương và ý truyện tả, ví dụ `ch.1024: hộp gỗ tím dán phù vàng`. SL thì ghi suy từ đâu. Không dùng TAB hay xuống dòng.
- hoi: `-`, hoặc một câu hỏi ngắn cho user khi thật sự lưỡng lự giữa hai cách hiểu cho ra hình khác hẳn. Vẫn phải điền phương án tốt nhất.

## Luật
1. Đọc trích đoạn trước, tên sau. Tên dễ đánh lừa: "tán" có thể là dù hoặc thuốc bột, "sa" là cát hoặc lụa, "hoàn" là vòng, nhẫn hoặc viên thuốc, "tiên" là roi, "xích" là thước hoặc dây xích, "chung" là chuông hoặc chén. Cột "gợi ý" do máy đoán theo tên, sai nhiều.
2. Trích đoạn chưa rõ mà có nhắc tới vật: mở `data/chapters/NNNN.txt` (số ch. = tên file) bằng grep quanh tên, không đọc cả chương. Không quá khoảng 15 món mỗi lô.
3. Trích đoạn có thể là của vật khác trùng chữ. Màu trong trích đoạn phải là màu của chính vật này, không lấy màu áo, màu da, màu độn quang của người bên cạnh.
4. Màu theo truyện nếu có tả; không có thì theo nghĩa tên và chất liệu: Kim vàng, Ngân bạc, Xích/Hồng/Huyết đỏ, Thanh/Bích xanh lục hoặc lam, Lam lam, Tử tím, Hắc/Huyền/Mặc đen, Bạch trắng, Băng/Hàn lam nhạt, Hỏa đỏ cam, Lôi tím hoặc lam, Độc lục, Ma/Quỷ tím đen. Ngọc giản và hộp ngọc không tả thì màu ngọc xanh nhạt hoặc trắng ngà; phù không tả thì giấy vàng nhạt.
5. Đen dùng khoảng `#3E3E4A`, không tối hơn, vì nét viền là `#2A2E33`. Trắng dùng khoảng `#F2F4F6`. Màu dịu như tranh minh họa, tránh màu nguyên chất kiểu `#FF0000`, `#00FF00`.
6. than và phu phải phân biệt được. Các món cùng loại trong một lô không được giống hệt nhau khi truyện không nói chúng giống nhau: đổi nhẹ sắc độ, màu phụ.
7. Như ý (ngọc như ý) dùng khung 09. Giữ khung gốc. Không có khung khớp hẳn thì chọn khung gần nhất trong bảng; không có khung nào gần thì BONG.
8. BONG: đồ vật có thật trong truyện nhưng không rõ hình dáng, hoặc là tên gọi chung không xác định ("bảo vật", "pháp bảo của X", "linh cụ"). Biết loại (kiếm, hộp...) thì ghi khung đó, hoàn toàn không biết thì ghi `mo`. Ba cột màu, so, hieu ghi `-`. Biết dáng mà chỉ thiếu màu thì KHÔNG dùng BONG, phải SL.
9. BO: công pháp, thần thông, thuật, chú, cảnh giới, phẩm cấp, bảng xếp hạng, khí hoặc lực vô hình, sinh linh, khôi lỗi, nhân vật, địa danh lớn. Cột khung, màu, so, hieu ghi `-`; can_cu ghi là gì. Trận pháp có trận bàn hay trận kỳ thì vẽ (33 hoặc tran_ban); chỉ là trận thế không có vật thì BO. Sách, ngọc giản ghi công pháp thì vẽ.
11. Phù, phù bảo luôn vẽ lá phù (khung 44), không vẽ vật mà phù hóa ra; màu giấy theo truyện.
10. Ngọn lửa, thần lôi, linh dịch, đoàn khí thu được như bảo vật thì vẽ (45, 46, 43, quang).

## Lỗi audit hay gặp, tránh trước
- so 2, 3, n cho vật liệu, linh dược, đan, phù: phải là 1.
- hieu set hoặc suong khi truyện chỉ nói vật phát quang (hàn quang, ngân quang, linh quang): phải là `-`.
- Cùng một vật mang hai id mà vẽ hai khung khác nhau: dùng cùng khung, cùng màu, ghi `trùng iXXXXX` trong can_cu.

- Tô màu theo tên trong khi truyện tả màu khác (chuông "Huyết Ma linh" thật ra màu bạc). Khai xong chạy `python3 hang-e/tra_mau.py NN`: nó in các đoạn có từ màu đứng gần tên của mọi món SL; đoạn nào tả đúng màu của vật thì đổi màu và chuyển thành CH kèm số chương. Người vẽ và người audit đều phải làm bước này.

## Người vẽ
Đọc phiếu `hang-e/phieu/NN.txt` cho hết (dài thì đọc từng phần), tự quyết từng món, ghi `hang-e/khai/NN.tsv`. Không dùng script đoán khung hay màu hàng loạt theo từ khóa. Chạy trong `design/k8-vat-pham`:
- `python3 hang_e.py kiem hang-e/khai/NN.tsv` tới khi ĐẠT.
- `python3 hang_e.py soi hang-e/khai/NN.tsv 0 60`, rồi `... 60 60`: xem hai ảnh trong `hang-e/soi/`, sửa hình sai màu, chìm nét, quá giống nhau.

## Người audit
Không phải người đã vẽ lô đó. Đọc phiếu và bản khai của lô, đối chiếu từng món: khung có đúng vật không, màu có đúng của vật không, CH có thật sự được truyện tả không, BONG và BO đúng luật không. Xem ảnh soi: màu hợp, rõ nét, aura cùng tông, không lệch khung.
Sai rõ thì sửa thẳng trong `khai/NN.tsv`. Lưỡng lự thì ghi vào cột hoi, không tự đổi. Xóa câu hỏi mà truyện đã trả lời. Sau khi sửa, chạy lại `kiem` và soi lại.
Ghi `hang-e/audit/NN.md`: mỗi dòng một món đã sửa `id | cũ -> mới | lý do`, cuối file là số món đã đối chiếu, số đã sửa, số câu hỏi còn lại.

## Có hình đã duyệt thì dùng hình đó (user 2026-12-30)
Khung số 01-56 và hình hạng A-D là gốc. Vật thuộc loại đã có thì chỉ đổi màu, không vẽ dáng khác, kể cả khi thấy dáng khác hợp hơn. Phủ, việt, búa dùng 07; mọi lệnh bài, ngọc bài dùng 50 (trừ khi truyện ghi hình tam giác); xa dùng 32; quạt dùng 26; mảnh đồng, thạch phiến dùng manh; quặng dùng dong_da, tảng đá dùng tang_bang, kim loại dùng 41. Khung phụ chỉ cho vật chưa có ở đâu.

## Bảng khung
| khung | dùng cho | cột phu tô phần |
|---|---|---|
| 01 | Phi kiếm | chắn, chuôi |
| 02 | Đao | phụ kiện, đai, viền |
| 03 | Phi đao / nhận | phụ kiện, đai, viền |
| 04 | Thương | phụ kiện, đai, viền |
| 05 | Xoa | phụ kiện, đai, viền |
| 06 | Kích | phụ kiện, đai, viền |
| 07 | Chùy / phủ | phụ kiện, đai, viền |
| 08 | Thước / xích | phụ kiện, đai, viền |
| 09 | Trượng | phụ kiện, đai, viền |
| 10 | Châm / đinh (bộ) | phụ kiện, đai, viền |
| 11 | Cung tiễn | phụ kiện, đai, viền |
| 12 | Châu | đế |
| 13 | Hoàn (nhẫn) | phụ kiện, đai, viền |
| 14 | Vòng / trạc | phụ kiện, đai, viền |
| 15 | Luân | phụ kiện, đai, viền |
| 16 | Kính | viền bát quái |
| 17 | Ấn | bờm, đuôi, đế |
| 18 | Chuyên (gạch) | phụ kiện, đai, viền |
| 19 | Đỉnh / lô | phụ kiện, đai, viền |
| 20 | Chung (chuông) | phụ kiện, đai, viền |
| 21 | Bát / tráo | phụ kiện, đai, viền |
| 22 | Bình / hồ lô | phụ kiện, đai, viền |
| 23 | Tháp | phụ kiện, đai, viền |
| 24 | Sơn (núi nhỏ) | phụ kiện, đai, viền |
| 25 | Phiên / kỳ | phụ kiện, đai, viền |
| 26 | Phiến (quạt) | phụ kiện, đai, viền |
| 27 | Đồ / quyển trục | hai trục |
| 28 | Võng / sa / khăn | phụ kiện, đai, viền |
| 29 | Đăng (đèn sen) | lửa, đĩa |
| 30 | Thuẫn | phụ kiện, đai, viền |
| 31 | Áo bào | phụ kiện, đai, viền |
| 32 | Chu / xa (phi hành) | khoang |
| 33 | Trận kỳ bát quái | cờ |
| 34 | Đan dược | vân trên viên |
| 35 | Linh thảo | bông nhỏ, đất |
| 36 | Linh hoa | nhị |
| 37 | Linh quả | hai lá |
| 38 | Linh thụ / mộc | thân cây (than = tán lá) |
| 39 | Linh sâm | vân, quả |
| 40 | Tinh thể | đất dưới chân |
| 41 | Khối ngọc / kim | mặt sáng |
| 42 | Sợi tơ | dây buộc |
| 43 | Linh dịch | GIỌT CHẤT LỎNG (than = bình) |
| 44 | Phù lục | viền lá phù (than = giấy) |
| 45 | Linh hỏa | lõi lửa (than = lớp ngoài) |
| 46 | Lôi cầu | tia sét |
| 48 | Ngọc giản | viền |
| 49 | Sách | nhãn sách |
| 50 | Lệnh bài | viền, tua |
| 51 | Xích khóa | càng khóa |
| 52 | Lâu các / phủ | mái |
| 53 | Túi | dây rút |
| 54 | Thoi (toa) | lòng thoi |
| 55 | Bút | đai |
| 56 | Sí (đôi cánh) | gốc cánh |
| hop | hộp, hạp, rương | nắp |
| binh_ngoc | bình ngọc, lọ sứ cổ thon | nút, miệng |
| vo | vò, chum, vại, hũ rượu | vải bịt |
| chen | chén, ly, tách | nước trong chén |
| gio | giỏ, lẵng | quai |
| quan_tai | quan tài | nắp |
| lu_huong | lư hương | vành, que hương |
| huong | nén hương | đầu cháy |
| bot | thuốc bột, phấn, tán | giấy gói |
| boi | ngọc bội | dây tua |
| dai | dải lụa, đai, khăn quàng | đường viền |
| vai | tấm vải, sa, khăn trải phẳng, cẩm mạt | viền |
| giap_sat | chiến giáp, giáp sắt (không phải áo vải) | đai, hộ tâm |
| mat_na | mặt nạ | điểm trán |
| mu | mũ, quan, khôi | vành |
| giay | giày, ủng | cổ giày |
| gang | găng tay, bao tay | cổ tay |
| tram | trâm cài | hạt đầu trâm |
| day | dây, thừng, tác | đầu dây |
| roi | roi, tiên (鞭) | vành cán |
| lien | xiềng xích, tỏa liên không khóa | (bỏ) |
| keo | kéo, tiễn đao | vòng tay cầm |
| moc | móc, câu | khuyên treo |
| trao | vuốt, trảo đeo tay | đai |
| cuoc | cuốc, xẻng, cày | khớp cán |
| la_ban | la bàn, pháp bàn dò tìm | lòng bàn |
| tran_ban | trận bàn, pháp bàn không cờ; trận pháp | tâm bàn |
| tru | cột, trụ | đầu trụ |
| bia | bia đá | chữ khắc |
| tuong | tượng | đế |
| dai_da | tế đàn, đài, bệ | mặt đài |
| cua | cửa, cổng, môn | đinh cửa |
| giuong | giường, tháp nằm | lưng giường |
| ghe | ghế, bàn, tọa ỷ | lưng ghế |
| bo_doan | bồ đoàn | tâm |
| cam | đàn cầm, đàn tranh, đàn nói chung | dây đàn |
| sao | sáo, tiêu, địch | đai |
| trong | trống | mặt trống |
| oc | tù và, ốc, vỏ sò | vân |
| da | đá thô, khoáng thạch đục | vân đá |
| tang_bang | khối băng, huyền băng, khối lớn nhiều mặt | mặt sáng |
| vien_da | linh thạch, tinh thạch, ngọc: một viên | mặt sáng |
| dong_da | linh thạch, tinh thạch: nhiều viên | mặt sáng |
| cat | cát, sa, thổ | hạt |
| go | khúc gỗ, linh mộc làm vật liệu | mặt cắt |
| xuong | xương, cốt | (bỏ) |
| so | đầu lâu, sọ | đốm mắt |
| sung | sừng, giác | gốc sừng |
| nanh | nanh, răng, móng rời | gốc |
| vay | vảy, lân phiến, mai | vân |
| long | lông vũ | sống lông |
| bo_long | lông mao, gân, râu, tóc | sợi xen |
| da_thu | da thú, da giao | đốm |
| trung | trứng | đốm |
| thit | thịt, nội tạng, thi thể lấy làm vật liệu | mỡ |
| mat | mắt, nhãn châu | vành tròng |
| giot | một giọt: tinh huyết, linh nhũ | (bỏ) |
| vai_giot | vài giọt | (bỏ) |
| nuoc | ao, trì, suối | gợn sóng |
| tron | yêu đan, nội đan, tinh hạch tròn, viên cầu trơn | (bỏ) |
| nam | nấm, linh chi | cuống |
| truc | trúc | lá |
| sen | sen, liên | đài |
| la | lá | (bỏ) |
| canh | cành | lá |
| re | rễ, căn | lá mầm |
| hat | hạt giống, liên tử | (bỏ) |
| to_giay | thư, khế ước, đơn thuốc, tờ giấy | dấu ấn |
| tranh | tranh treo, chân dung | trục |
| ban_do | bản đồ, địa đồ | trục |
| quang | đoàn khí, quang cầu, ánh sáng | lõi sáng |
| du | dù, lọng, tán che | cán, chóp |
| dong_tien | đồng tiền, tiền cổ | viền trong |
| chieng | chiêng, cồng, la | dây treo, cán dùi |
| ong | ống trúc, ống đồng, ống đựng | đai |
| vo_kiem | vỏ kiếm, bao đao | đai, bịt đầu |
| con_quay | con quay | cán, đai |
| chia | chìa khóa | đai |
| long_nhot | lồng | vòng đai |
| ten | mũi tên rời, phi tiễn (không có cung) | đuôi tên |
| mot_cham | châm, đinh, dùi: một cái (10 là bộ ba) | đầu châm |
| con | côn, bổng, gậy thẳng (09 chỉ cho trượng đầu cong, như ý) | bịt hai đầu |
| no | nỏ | lẫy nỏ |
| lenh_tam_giac | lệnh bài tam giác | viền, tâm |
| san_ho | san hô | đế đá |
| vay1 | một phiến vảy, một mảnh lân | vân |
| xac_trung | xác trùng, vỏ côn trùng | vân lưng |
| nghien | nghiên mực | lòng mực |
| boi_vuong | ngọc bội vuông | dây tua |
| boi_trang | ngọc bội hình trăng khuyết, ngọc quyết | dây tua |
| boi_diep | ngọc bội hình bướm | dây tua |
| phat_tran | phất trần | cổ cán |
| cheo | mái chèo | đầu cán |
| yen | yên ngồi, yên thú | viền |
| non | vật hình nón, chóp | vòng đai |
| mai_rua | mai rùa | ô giữa |
| bat | phi bạt, chũm chọe (đã là cặp, so = 1) | dây cầm |
| chuoi_hat | phật châu, chuỗi hạt | hạt cái, tua |
| ban_co | bàn cờ | đường kẻ |
| truyen_tong | truyền tống trận | trận văn, đầu trụ |
| xac | thi thể, xác thú (phủ vải) | viền vải |
| binh_phong | bình phong | khung gỗ |
| guong_tam_giac | gương tam giác | viền |
| tran_mau | trận kỳ nhiều màu: năm cờ ngũ sắc cố định, than là màu bàn | âm dương |
| manh | mảnh, phiến đồng / đá / ngọc khắc chữ | chữ khắc |
| pham_thanh | Phạm Thánh Chân Phiến | (bỏ) |
| long_trao | tráo, lồng chắn | đường nối |
| xac_ret | xác rết | đầu |
| ty_ba | đàn tỳ bà | cần đàn |

Nhiều vật khác loại trong một hình: cột khung ghi `30+50+07+09`, cột so ghi đúng số vật (2, 3, 4).
