# Kế hoạch vẽ linh thú, linh trùng

User chốt 2026-12-24: làm hết, lần lượt từng bước. Danh sách: `danh-sach.md` (sinh bằng `lap_ds.py`).

- [x] B1. Lập danh sách từ 2 lô, phân đợt và dáng khung
- [x] B2. Vẽ thử 8 con: `bang-mau.png`, sinh từ `linh_thu.py` (Báo Lân Thú ở `bao_lan_b.py`, Mặc Giao ở `ve_lua_chon.py`). User cho sang B3 ngày 2026-12-24
- [x] B3. Khung thân theo dáng: `khung.png`, sinh từ `khung.py`, 25 dáng (17 dáng mới có dấu *), mỗi khung mới nhận bảng màu. User chốt 2026-12-24 (nét 4, thêm viền trắng khi xuất)
- [x] B4. Hình lên trang linh thú và thẻ danh sách, có mốc chống lộ truyện: thêm con vào `HINH` trong `tools/xuat_linh_thu.py` rồi chạy (`.venv/bin/python -B`). Chưa deploy
- [x] B3b. Dựng lại bộ khung (user chốt 2026-12-25): 21 khung do user vẽ/duyệt ở `mau-user/khung-roi/` (01 thú đứng và 11 rồng bay sinh từ `khung_moi.py`), 09 rắn, 10 giao cuộn, 24 tằm, 25 cá vẫn vẽ bằng mã; danh sách `KHUNG` trong `khung.py` đã dùng bản mới. dot1.py vẫn dựng đợt 1 trên hàm khung cũ, chưa vẽ lại
- [ ] B5. Đợt 1 (từ 3 lô): đã vẽ và soi đủ 46 con (`dot1.py`, `dot1-1/2/3.png`), ⏸ chờ user duyệt rồi deploy
- [ ] B6. Đợt 2 (2 lô): như B5
- [ ] B7. Đợt 3 (khôi lỗi, quỷ/thi từ 2 lô): như B5
- [ ] B8. Hình các giai đoạn tiến hóa (~10–15)
- [ ] B7b. Đã vẽ (`dot_bu.py`, `dot-bu-1.png`, `dot-bu-2.png`), ⏸ chờ user duyệt, chưa xuất web. Vẽ bù 19 mục (mục "Đợt bù" trong `danh-sach.md`): con truyện không tả hình, đại diện các tộc, và 5 mục từng xếp nhầm
- [ ] B9. Đợt 4: lọc xong (G-143, `loc4/`), user chốt vẽ hết 757 con; kế hoạch 51 lô ở `ke-hoach-dot4.md` (sinh từ `lap_dot4.py`, dáng đoán theo từ khóa, sửa `SUA` khi đọc chương)

## Phạm vi mục linh thú (user chốt 2026-12-25)
- Đã có hình ở mục nhân vật: là nhân vật, không xếp vào linh thú. Hình thái phép, hư ảnh: không phải linh thú. Tên gọi chung: tạm ẩn. Cả ba ẩn bằng `hidden` trong `data/audit/curate.json`.
- Động vật thường (thỏ, chim, gấu, cá... không phải thú nuôi của nhân vật tu tiên, không có sức mạnh, không tác động hay tương tác đáng kể với nhân vật, sự kiện): ẩn, không vẽ, không bổ sung thông tin. Phân vân thì đọc chương gốc.
- Một loài hoặc nhóm nhiều con (Liệt Phong Thú, Tu La Thù) không phải là nhân vật dù có một cá thể đã vẽ.
- Truyện không tả hình: vẫn vẽ, suy từ tên, mô tả, môi trường sống. Nhóm người, chủng tộc: vẽ một hình đại diện cho tộc.
- Hình bóng không xác định chỉ dùng khi không suy ra được gì (dáng, giống loài, màu).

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

## Nguyên tắc dùng khung (user chốt 2026-12-25, đọc trước khi vẽ từng con)
- Khung chỉ là khung CƠ BẢN: các con cùng loại lấy từ khung dáng, tỉ lệ cơ thể và chi tiết cơ bản (đầu, thân, chân, đuôi, số chi).
- Phần PHẢI vẽ chi tiết theo mô tả riêng từng con (đọc DB và chương gốc, không dùng chung): màu sắc; chi tiết mặt (mắt, lông mày, răng nanh); chi tiết bổ sung (sừng, vằn, đốm, vảy, giáp, cánh thêm, mắt thêm); hiệu ứng xung quanh (lửa, băng, sấm, hào quang, aura).
- Khung có sẵn mắt, lông mày, nanh, màu: đó chỉ là chỗ giữ chỗ, đừng giữ lại nếu mô tả khác.
- Giữ nguyên bộ nét đã chốt (viền NET, mảng phẳng, không đánh sáng đổ bóng); chi tiết thêm vào chỉ làm kỹ hơn, không đổi phong cách.
