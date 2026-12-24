# Kế hoạch vẽ linh thú, linh trùng

User chốt 2026-12-24: làm hết, lần lượt từng bước. Danh sách: `danh-sach.md` (sinh bằng `lap_ds.py`).

- [x] B1. Lập danh sách từ 2 lô, phân đợt và dáng khung
- [x] B2. Vẽ thử 8 con: `bang-mau.png`, sinh từ `linh_thu.py` (Báo Lân Thú ở `bao_lan_b.py`, Mặc Giao ở `ve_lua_chon.py`). User cho sang B3 ngày 2026-12-24
- [x] B3. Khung thân theo dáng: `khung.png`, sinh từ `khung.py`, 25 dáng (17 dáng mới có dấu *), mỗi khung mới nhận bảng màu. User chốt 2026-12-24 (nét 4, thêm viền trắng khi xuất)
- [x] B4. Hình lên trang linh thú và thẻ danh sách, có mốc chống lộ truyện: thêm con vào `HINH` trong `tools/xuat_linh_thu.py` rồi chạy (`.venv/bin/python -B`). Chưa deploy
- [ ] B5. Đợt 1 (từ 3 lô): đã vẽ và soi đủ 46 con (`dot1.py`, `dot1-1/2/3.png`), ⏸ chờ user duyệt rồi deploy
- [ ] B6. Đợt 2 (2 lô): như B5
- [ ] B7. Đợt 3 (khôi lỗi, quỷ/thi từ 2 lô): như B5
- [ ] B8. Hình các giai đoạn tiến hóa (~10–15)
- [ ] B9. Đợt 4 (1 lô): lọc con có tên riêng, đọc chương bổ sung mô tả, rồi vẽ theo lô

## Phong cách (user góp ý 2026-12-24)
- Giữa hai cực: không thú bông (lần 1), không nhiều chi tiết (lần 2). Dáng theo phim, mảng phẳng + 1 mảng tối, viền 3,6, đầu và mắt hơi to, ít đốt và vân.
- Con nào user gửi hình phim thì theo hình phim; còn lại theo lời truyện.
- Phệ Kim Trùng: dạng trưởng thành mai mở đôi, đốm loang, cánh ánh cầu vồng, mắt đỏ. Phim có chuỗi: trứng → bạc → vàng dần → trưởng thành (dùng cho B8).
- User chốt màu 2026-12-24: Lục Dực Sương Công thân liền một dải, toàn thân màu băng; Phệ Kim Trùng toàn thân vàng (khác hình phim).
- Đề Hồn Thú: lông xám đen (user chốt 2026-12-24).
- Lục Dực Sương Công: 6 cánh mũi nhọn (không bầu như lá) trên lưng, 3 cánh trái trước thân, 3 cánh phải sau thân, không lẫn với chân; không gai lưng (user chốt 2026-12-24).
- Phệ Linh Hỏa Điểu: bản thể là ngọn lửa bạc có linh tính; cánh, mào, đuôi vẽ bằng lửa, lõi trắng.
- Mặc Giao (vẽ lại 2026-12-24, chờ user duyệt): đầu nhìn thẳng, thân cuộn chữ S, vảy đen bóng, bờm tím, sừng đen, mắt lục. Cả bộ linh thú đều nhìn thẳng ra trước, kể cả giao/rồng (user nhắc 2026-12-24).
- **Phong cách hiện hành (user chốt lại 2026-12-24): bản 3, dáng tự nhiên của loài.** Hướng chibi đứng thẳng (`mau-user/`, `bo_thu.py`, `thu-mau4.png`, `thu-mau5.png`) đã thử và không dùng; các góp ý dưới đây là cho hướng chibi đó, chỉ để tham khảo.
- User góp ý cho hướng mới (2026-12-24), áp dụng cho mọi con: tay chân tối giản như nhân vật, không chia ngón, không móng, không gai thừa; không đánh sáng, không đổ bóng, mỗi mảng một màu; đường mặt và bụng tròn trịa; thân nhiều đốt giữ bề ngang đều, không phình thắt.
- Góp ý vòng 2 (2026-12-24): bàn tay là một hình tròn chắp trước bụng như nhân vật; chân ngắn, chỉ ló bàn chân. Gai đầu tròn, thưa, chung viền ngoài với đuôi, không có đường ngăn (gai nhọn dày thành đuôi sói); đuôi Mặc Giao theo đúng ảnh mẫu, gai cùng màu thân (user chốt). Tai, mang có nét trong. Thân dài (rết, giao) uốn cong nhẹ. Cánh trùng có mạng gân, không chỉ một đường.
- Mặc Giao (2026-12-24): giữa đuôi và gai có một nét mờ; vai xuôi, khuỷu phồng, thắt nhẹ trước hông, nếp gập khuỷu theo ảnh mẫu.
- Phệ Kim Trùng (2026-12-24): hai mai đậm màu giơ ngang, mép dưới phía ngoài nhọn, hai đôi cánh mỏng chéo xuống phía dưới mai. Lục Dực Sương Công: chia đốt liên tục lên tới sát cổ.
- Chuẩn nét (user chọn Mặc Giao A vì nét hài hòa, không phải vì dáng, 2026-12-24), áp dụng cho mọi con: đầu tròn, đường cong liền, đầu nét bo tròn, ít góc gãy; chân thuôn liền với bàn, bàn tròn không vạch ngón; thân và chân gần vẽ một nét. Báo Lân Thú bản cũ bị chê ở nét, chân và đầu.
- "Đẹp hơn" nghĩa là hình khối, vị trí, tỉ lệ, đường nét đẹp hơn, KHÔNG phải thêm chi tiết (user nhắc 2026-12-24). Mắt một màu tròng, đốm chấm đơn, không đánh sáng, không chia sáng tối. Mức chi tiết ngang các con khác trong bộ.
- Thú bốn chân (user nhắc 2026-12-24, sau khi thân quá mỏng và chân sai phối cảnh): dựng khối trước rồi mới vẽ nét. Thân bầu dày gấp ~3,5 lần bề rộng chân, bụng hơi thon về sau; hai chân bên kia cùng lệch một hướng (về phía đầu) và cao hơn chân gần; chân đi thành cặp trước, cặp sau, chừa khoảng bụng ở giữa.
- Báo Lân Thú: đốm chấm đơn rải khắp thân, chân, đuôi, màu nâu nhạt, dẹt và nghiêng theo chiều lông; vàng cam tròn đều bị chê như thủy đậu (user chốt 2026-12-24).
- Báo Lân Thú (2026-12-24): má xù hai túm, ria hai sợi mỗi bên, bờm yếm kem nhiều túm, chân có vằn nâu nhạt; theo mặt báo ở bản 3 user gửi lại.
- Nét viền chung 4, bằng hình nhân vật (`NET` trong `net.py`; user bảo thử 2026-12-24).
- Mắt trên khung chỉ là mắt tạm: khi vẽ từng con thì theo mô tả của con đó (hình, màu, số mắt) (user chốt 2026-12-24).
