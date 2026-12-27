# Kế hoạch đợt 4 (B9)

Sinh từ `lap_dot4.py`. 757 con, 51 lô. Dáng đoán theo từ khóa, sửa ở `SUA` khi đọc chương.
Trạng thái lô ghi ở cột cuối (chưa vẽ / đang vẽ / chờ duyệt / đã duyệt).

| Lô | Dáng | Số con | Trạng thái |
|---|---|---|---|
| 4-01 | rồng | 17 | đã duyệt |
| 4-02 | rắn, giao | 9 (ẩn 5) | đã duyệt |
| 4-03 | rắn, giao | 13 | chờ duyệt |
| 4-04 | rắn, giao | 13 | chờ duyệt |
| 4-05 | rắn, giao | 14 | chờ duyệt |
| 4-06 | rắn, giao | 13 | chờ duyệt |
| 4-07 | rắn, giao | 15 | chờ duyệt |
| 4-08 | rắn, giao | 12 | chờ duyệt |
| 4-09 | rùa | 14 | chờ duyệt |
| 4-10 | cóc, ếch | 5 | đã duyệt |
| 4-11 | nhện, cua, bọ cạp, thằn lằn, cá sấu | 9 | đã duyệt |
| 4-12 | nhện, cua, bọ cạp, thằn lằn, cá sấu | 11 | đã duyệt |
| 4-13 | nhện, cua, bọ cạp, thằn lằn, cá sấu | 11 | đã duyệt |
| 4-14 | rết, tằm, sâu, đỉa | 10 | chờ duyệt |
| 4-15 | bọ, kiến, ong, bướm, trùng | 9 | đã duyệt |
| 4-16 | bọ, kiến, ong, bướm, trùng | 11 | chờ duyệt |
| 4-17 | bọ, kiến, ong, bướm, trùng | 11 | chờ duyệt |
| 4-18 | bọ, kiến, ong, bướm, trùng | 13 | chờ duyệt |
| 4-19 | bọ, kiến, ong, bướm, trùng | 11 | chờ duyệt |
| 4-20 | bọ, kiến, ong, bướm, trùng | 14 | chờ duyệt |
| 4-21 | chim | 10 | chờ duyệt |
| 4-22 | chim | 13 | chờ duyệt |
| 4-23 | chim | 13 | chờ duyệt |
| 4-24 | chim | 13 | chờ duyệt |
| 4-25 | chim | 8 | chờ duyệt |
| 4-26 | chim | 12 | chờ duyệt |
| 4-27 | chim | 12 | chờ duyệt |
| 4-28 | chim | 12 | chờ duyệt |
| 4-29 | vượn, khỉ, gấu | 11 | chờ duyệt |
| 4-30 | vượn, khỉ, gấu | 11 | chờ duyệt |
| 4-31 | vượn, khỉ, gấu | 7 | chờ duyệt |
| 4-32 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 9 | chờ duyệt |
| 4-33 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 8 | chờ duyệt |
| 4-34 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 8 | chờ duyệt |
| 4-35 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 11 | chờ duyệt |
| 4-36 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 9 | chờ duyệt |
| 4-37 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 10 | chờ duyệt |
| 4-38 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 10 | chờ duyệt |
| 4-39 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 13 | chờ duyệt |
| 4-40 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 11 | chờ duyệt |
| 4-41 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 14 | chờ duyệt |
| 4-42 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 13 | chờ duyệt |
| 4-43 | dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) | 11 | chờ duyệt |
| 4-44 | dáng riêng (cá, cây, hoa, mực...) | 18 | chờ duyệt |
| 4-45 | dáng riêng (cá, cây, hoa, mực...) | 16 | chờ duyệt |
| 4-46 | thú bốn chân | 15 | chờ duyệt |
| 4-47 | thú bốn chân | 11 | chờ duyệt |
| 4-48 | thú bốn chân | 13 | chờ duyệt |
| 4-49 | thú bốn chân | 13 | chờ duyệt |
| 4-50 | thú bốn chân | 10 | chờ duyệt |
| 4-51 | thú bốn chân | 13 | chờ duyệt |

## Thứ tự vẽ phần còn lại (2026-12-27; 36 lô, 537 con)

User 2026-12-27: chạy nốt toàn bộ, không dừng duyệt giữa các đợt; hết mỗi đợt tự ghi log, gaps và commit (không push). Audit theo `ke-hoach-audit.md`. Phiên dài thì nối bằng phiên mới từ `next` của STATUS. Cách chạy một lô: SKILL.md, mục "Cách chạy một lô đợt 4".

- [x] User tạm duyệt 4-10 đến 4-15 (2026-12-27); đổi đầu ba con mặt người (4-04, 4-06, 4-07) sang `bo4.dau_k6()`: xong
- [x] A. Bọ, kiến, ong, bướm: 4-16 → 4-20 (60 con vẽ, 15 ẩn) ⏸ chờ user duyệt
- [x] B. Chim: 4-21 → 4-28 (117)
- [x] C. Vượn, khỉ, gấu: 4-29 → 4-31 (39); gấu chưa có khung, dựng mẫu trước
- [x] D. Thú bốn chân: 4-46 → 4-51 (93); xong 4-48 thì vẽ Trấn tông tam thú x00385 (G-145)
- [x] E. Dáng riêng: 4-44 → 4-45 (34 con vẽ, 2 ẩn)
- [x] F. Dáng người: 4-32 → 4-43 (xong 2026-12-28); đầu lấy từ nhân vật k6
- [x] Audit tầng 3 (xong 2026-12-28, `audit-dot4.md`; đã xuất web, chưa deploy) (`ke-hoach-audit.md`), rà chéo cả đợt (con na ná, cỡ trong ô) → xuất web (`tools/xuat_linh_thu.py`, mốc hiện hình) → deploy (user cho phép), kèm DB ẩn 562 mục

## Lô 4-01: rồng (19)

- x00308 **Hỏa Long trùng** (ro 446): trùng lửa như rồng (theo tên)
- x00367 **thổ long (Câu linh thú)** (ro 687): rồng đất đá dài vài chục trượng, đạn hoàn vàng trên trán
- x00385 **trấn tông tam thú** (ro 738): ba thú: long mã thú, song đầu yêu sư, bọ cạp đỏ
- x00386 **long mã thú** (ro 739): đầu sinh long giác, thân giáp lân, bạch quang lập lòe
- x00434 **ngưu giao long** (ro 861): yêu thú thân đỏ đậm dài 3-4 trượng
- x00502 **Thử Liệt thú** (ro 1136): Ba đầu, năm đuôi, đầu giữa một mắt
- x00507 **giao long kéo xe (Lục Giao)** (ro 1160): Giao long xanh biếc dài mấy trượng
- x00626 **hải long thú** (ro 1341): hải long thú đã hóa hình
- x00715 **cự kình hải thú** (ro 1491): cá voi to có vảy, sừng vàng, xúc tua, đầu như rồng
- x00839 **mười hai dị thú trong mật thất** (ro 1699): Dị thú nhiều hình: hai đầu sáu mắt bốn cánh, đầu cá mình giao long kim quang chín đuôi
- x01106 **Hắc Giáp Thiên Long Thù** (ro 2198): Nhện chân linh giáp đen
- x01165 **Nghiệt Long** (ro 2279)
- x01208 **Giao Long màu bạc** (ro 2318): giao long vảy bạc, mất đuôi và một chân trước, ngân hà quay quanh
- x01216 **Chân Long Thiên Phượng** (ro 2327): rồng và phượng Chân Linh
- x01227 **Hắc Nghê** (ro 2345): đầu rồng mình sư, dài vài chục trượng, màu đen
- ~~x01231 **Hắc Nghê Thú** (ro 2349): đầu rồng mình sư, màu đen~~ ẩn: x01227 Hắc Nghê, cùng bốn con (2345-2354), đã vẽ một hình ở 4-01
- x01238 **Giao Long Ngũ Trảo** (ro 2367): giao long ngũ trảo
- x01239 **Nanh Mã** (ro 2368): nửa ngựa nửa rồng, bốn vó, sừng rồng, vảy đỏ thẫm như bao lửa
- x01240 **Long Mã** (ro 2368): ngựa rồng, giống Nanh Mã kém thuần

## Lô 4-02: rắn, giao (9; ẩn 5 ngày 2026-12-26)

- x00244 **rắn xanh cánh thịt tím** (ro 181): rắn xanh biếc, đôi cánh thịt tím
- x00249 **Kim quang mãng** (ro 191): mãng xà ánh vàng
- ~~x00259 **Hắc lân mãng** (ro 201): mãng đen vảy, ở đầm lầy~~ ẩn (trùng hình/tên chung, G-146)
- ~~x00277 **Bạch tri trù** (ro 369): kỳ trùng màu trắng~~ ẩn (trùng hình/tên chung, G-146)
- x00288 **Kê quan giao** (ro 390): giao long mào gà (theo tên), yêu thú cấp sáu
- x00292 **Sí Ác** (ro 411): rắn lửa có cánh bay lượn phun lửa
- x00293 **Yêu Quan Xà** (ro 417): rắn đen, mào dài ba bốn thước trên đầu
- ~~x00297 **Hỏa mãng dị chủng** (ro 427): mãng đỏ lửa (theo tên)~~ ẩn (trùng hình/tên chung, G-146)
- x00314 **khôi lỗi xà vệ** (ro 463): hai đầu rắn đỏ, bốn tay cầm giáo xanh và roi đen
- ~~x00316 **Hoả Mãng** (ro 467): mãng đỏ như lửa dài bốn năm trượng, vòng hoa văn dưới đầu~~ ẩn (trùng hình/tên chung, G-146)
- x00372 **song vĩ phỉ thúy xà** (ro 714): rắn nhỏ xanh biếc hai đuôi, nọc độc mạnh
- ~~x00383 **cự thú của Âm La Tông** (ro 737): cự thú khổng lồ~~ ẩn (trùng hình/tên chung, G-146)
- x00402 **linh cầm trắng** (ro 770): linh cầm trắng như tuyết, to đủ cho người cưỡi
- x00414 **Phá Hồn xà** (ro 804): tiểu xà đen, đầu nhọn sừng trắng, không vảy, ánh xanh đen

## Lô 4-03: rắn, giao (15)

- x00433 **băng giáp mãng** (ro 860): cự mãng trắng thất cấp đỉnh bậc
- x00443 **lam giao bát cấp** (ro 928): giao long màu lam, bát cấp
- x00444 **ác giao thất cấp** (ro 928): ác giao, ẩn núp hải đảo, lặn biển
- ~~x00445 **xích hỏa giao thất cấp** (ro 930): giao vảy đỏ, phun hồng diễm~~ ẩn: xích hỏa giao = x00041 Xích Hỏa Giao đã vẽ
- x00453 **hoàng mãng** (ro 947): mãng xà vàng dài mấy trượng, miệng đỏ, đuôi cứng như roi thép
- x00466 **Ô ảnh xà** (ro 975): rắn yêu ẩn trong bóng, phun cát
- x00468 **quái xà bốn chân của Lâm Ngân Bình** (ro 976): rắn bốn chân, lân phiến thô dày, đôi nhục sí trên lưng
- ~~x00473 **Yêu hồ bốn đuôi** (ro 996): hồ nhỏ trắng, bốn đuôi~~ ẩn: thân bạch hồ Ngân Nguyệt ký gửi = hình x00037 (hồ 596)
- x00483 **Băng Nanh thú** (ro 1043): Giống Tuyết Hống thú, lông bạc, to gấp đôi
- x00492 **yêu vật băng hàn** (ro 1076): Trắng nõn, dài hơn mười trượng, có cánh băng
- x00505 **Độc Giác Khâu** (ro 1148): Giun lớn vàng sẫm, nhiều khối thịt, sừng vàng trên đầu
- x00510 **Ô Hắc Song Thủ Quái Mãng** (ro 1160): Mãng đen hai đầu dài khoảng ba trượng
- x00515 **Thái Dương Tinh Hoả** (ro 1191): Ngựa nhỏ trắng noãn cao vài tấc, cánh bạc
- x00516 **Tật Phong Mãng** (ro 1200): Mãng (truyện không tả)
- x00517 **Bích Linh Xà** (ro 1200): Rắn xanh biếc (suy từ tên)

## Lô 4-04: rắn, giao (15)

- ~~x00527 **Xích Mãng thú** (ro 1221): mãng xà đỏ, dài hơn trượng~~ ẩn: Xích Mãng thú = Xích Mãng x00533 cùng loài, cùng chương
- x00533 **Xích Mãng** (ro 1222): mãng xà đỏ dài hơn trượng, không độc
- x00534 **phi mãng biến dị** (ro 1222): mãng xà đỏ có đôi cánh
- x00535 **xà yêu đầu người thân rắn** (ro 1222): đầu người thân rắn, hai tay cầm cốt mâu
- x00536 **biến dị cự mãng** (ro 1222): mãng xà đỏ khổng lồ dài trên mười trượng
- ~~x00539 **Xà Yêu** (ro 1225): yêu xà đầu người thân ngựa, bắn cốt mâu~~ ẩn: Xà Yêu đầu người = x00535 (cùng con từng tập kích xa đội)
- x00541 **Tam Đầu Quái Xà** (ro 1227): rắn ba đầu tam giác, thân đen nhánh không vảy
- x00553 **quái xà** (ro 1237): rắn đỏ có mào, dài hơn ba mươi trượng
- x00554 **Xà Vương** (ro 1237): quái xà to hơn hẳn đồng loại
- x00574 **Man Thú** (ro 1270): cự thú trong suốt thủy tính
- x00588 **Đằng Vân Giao** (ro 1301)
- x00591 **ác giao** (ro 1302): giao long hung ác
- x00592 **quái thú song đầu rắn thân ếch** (ro 1304): hai đầu rắn thân ếch, dài hơn mười trượng, bốn mắt đỏ, lưỡi rắn dài
- x00598 **phong giao** (ro 1310): giao long hệ phong
- x00616 **ngũ thủ cầu giao** (ro 1333): giao dài hơn mười trượng, năm đầu năm màu khác nhau

## Lô 4-05: rắn, giao (14)

- x00621 **cự vượn lông trắng** (ro 1339): vượn lông trắng cao hai trượng, cầm mộc côn
- x00625 **Tam thủ thanh hoa cự mãng** (ro 1340): mãng ba đầu, một to hai nhỏ, vằn xanh
- x00634 **Hào mang thú** (ro 1361): thú nhỏ có cánh trắng, đầy gai dài mấy tấc như nhím
- x00649 **tứ sí phi xà** (ro 1389): Rắn bay bốn cánh
- x00652 **kim sắc tiểu xà** (ro 1391): Rắn nhỏ màu vàng
- x00674 **bạch ảnh** (ro 1418): Bóng trắng, cười như nữ
- x00675 **quái thú đầu giao thân sư tử** (ro 1419): Đầu giao, thân sư tử, mặc chiến giáp
- x00692 **Hạo thú** (ro 1457): đầu có cặp sừng trâu trắng, mặt xanh lét
- x00696 **đại trư yêu** (ro 1462): yêu heo lớn
- x00703 **linh điểu trắng mắt hồng** (ro 1474): linh điểu cỡ nắm tay giống anh vũ, lông trắng, mắt hồng
- x00705 **Song Đầu Viêm Giao** (ro 1476): giao thú hai đầu thuộc hỏa
- x00708 **thằn lằn cưỡi của xà nhân** (ro 1480): thằn lằn lớn cho xà nhân cưỡi
- x00181 **Kim Giao** (ro 1496): giao long dài hơn mười trượng, thân kim quang, đôi cánh ngũ sắc
- x00723 **khôi lỗi thân ngựa đầu giao** (ro 1508): thân ngựa đầu giao, hai cánh, thân phát thanh quang

## Lô 4-06: rắn, giao (15)

- x00739 **Nhân Diện Giao** (ro 1539): Giao mặt người
- x00760 **Linh thú trong tàn nhận** (ro 1562): Giao phượng hai đôi cánh lớn nhỏ, vảy tím, sừng vàng ở mũi
- x00765 **quái vật hắc quang** (ro 1571): Dài hơn nghìn trượng, thân hắc quang lôi điện, mặt trắng một trượng, hơn mười xúc tu
- x00774 **ma thú sói đầu mãng xà** (ro 1580): Thân sói, cổ có một đầu mãng xà
- ~~x00775 **Uyên mãng** (ro 1580): Ma thú dạng mãng xà~~ ẩn: Uyên mãng = ma thú sói đầu mãng x00774 (1580)
- x00788 **Thông linh khôi lỗi bạch xà** (ro 1594): Rắn trắng dài hơn một thước, khôi lỗi thông linh
- x00802 **Thanh Dạ mãng** (ro 1616): Mãng xà lớn vảy xanh, lưỡi tím
- x00804 **ngọc thử** (ro 1618): Chuột ngọc màu trắng dài hơn một trượng
- x00810 **Cửu Mục Thánh Kình** (ro 1626): Thánh kình chín mắt
- x00826 **rắn mối sáu chân của Thục Thử** (ro 1659): Giống rắn mối, vàng sẫm, sáu chân, hai đôi cánh thịt, dài hơn mười trượng
- ~~x00828 **tiểu bạch xà** (ro 1659): Rắn trắng nhỏ~~ ẩn: tiểu bạch xà của Hàn Lập = Thông linh khôi lỗi bạch xà x00788
- x00830 **dị thú đầu trư thân lam** (ro 1664): Dài trên mười trượng, đầu trắng như tuyết, thân xanh lam, đầu heo
- x00831 **Phá hư linh xà** (ro 1673): Kim mãng hai cánh, thân rắn rỏi
- x00843 **Khổng Tước trắng** (ro 1717): Khổng tước trắng như tuyết, lớn hơn mười trượng
- x01260 **Kim Giao (Thiên Nguyên Thánh Hoàng)** (ro 1728): Giao long ánh vàng, sừng bạc dài hơn mười trượng

## Lô 4-07: rắn, giao (15)

- x00852 **Giao Mãng cự thú** (ro 1748): cự thú dáng giao mãng, to như núi nhỏ
- x00857 **Vạn Linh** (ro 1763): tám đầu, thân sư đầu giao, mờ như hư ảnh
- x00876 **Địa giao trùng** (ro 1797): linh trùng màu lục, đầu như giao long thu nhỏ
- x00881 **hai con cự mãng đỏ sẫm** (ro 1803): hai cự mãng đỏ sẫm, lớn hơn 300 trượng, nhỏ 70-80 trượng, lưỡi tím đỏ
- x00887 **Tam Nhãn Ma Mãng** (ro 1810): mãng xà đen, mắt đỏ giữa trán, dài 20-100 trượng
- x00888 **bổn mạng thần mãng của Vệ huynh** (ro 1810): ma mãng đen khổng lồ, hai sừng đỏ như máu, cánh xanh, mắt đỏ giữa trán
- x00892 **ma vật đầu rắn thân ngựa** (ro 1811): Ma vật đầu rắn thân ngựa
- x00896 **Song đầu phi xà** (ro 1811): Rắn bay hai đầu, phun nọc độc
- x00898 **Oa Ngưu** (ro 1813): Ốc sên/ngưu trắng siêu đại như ngọn núi
- x00899 **Ma Xà** (ro 1813): Rắn tím ba đầu, thân to như núi
- x00917 **nhân diện tử giao** (ro 1842): Đầu mặt nam tử hoang dã dữ dằn, thân giao tím đậm khổng lồ phủ vảy
- x00918 **cự mãng hai đầu** (ro 1842): Mãng khổng lồ hai đầu
- x00958 **lam sắc phi xà** (ro 1897): Rắn bay xanh lam trong suốt, đầu tam giác, mào gà đen, rất độc
- x01010 **Sa Kim mãng** (ro 1986): trăn vàng dài năm sáu mươi trượng, miệng rộng như chậu máu
- x01025 **Tam Thủ Thanh Xà** (ro 2010): Rắn xanh ba đầu cao hơn một xích, sừng xanh/vàng/lam

## Lô 4-08: rắn, giao (15)

- ~~x01026 **Tam Thủ Cự Mãng** (ro 2010): Mãng ba đầu to lớn, phun hàn khí có tam sắc phù văn~~ ẩn: Tam Thủ Cự Mãng = dạng lớn của Tam Thủ Thanh Xà x01025 (2010)
- x01027 **Ma cầm trắng** (ro 2010): Chim trắng như tuyết, giống cự ưng, trán có yêu mục xanh biếc
- ~~x01031 **tam thủ hắc giao** (ro 2015): Giao long đen ba đầu dài hơn trăm trượng, mắt đỏ, móng đỏ máu, bốn chân, phun hắc diễm~~ ẩn: tam thủ hắc giao của Nguyên Yểm = x00217 Tam Thủ Ma Giao đã vẽ
- x01076 **bạch giao** (ro 2147): Giao trắng, bốn con kéo thú xa trắng như ngọc
- x01097 **sư tử lửa** (ro 2187): Cổ thú giống sư tử, toàn thân cháy lửa
- x01100 **con trăn xanh của Hoa Thạch** (ro 2190): Trăn xanh lớn
- x01104 **khỉ lông trắng** (ro 2196): Khỉ cao nửa thước, trắng như tuyết, mắt đỏ
- x01121 **rắn đen hai đầu** (ro 2208): Rắn đen hai đầu
- x01124 **Phi Hổ** (ro 2212): Hổ trắng như tuyết
- ~~x01258 **Bạch Hổ (Mạc Giản Ly)** (ro 2214): Hổ trắng như tuyết~~ ẩn: Bạch Hổ của Mạc Giản Ly = Phi Hổ x01124
- x01147 **Chân Linh Huyền Vũ** (ro 2234): rùa rắn Huyền Vũ, da dày phòng ngự mạnh
- x01156 **Hóa Huyết Luyện Xà** (ro 2248): rắn nhỏ màu hồng thẫm
- x01172 **Huyết Mang Xà** (ro 2284): rắn máu đỏ, dài bảy tấc, một trong thập đại độc trùng
- x01213 **Tuyết Tùng thú** (ro 2324): sóc trắng như tuyết, đuôi xù to, cao hơn một thước
- x01230 **Hỏa Tu Thú** (ro 2349): quái giao/thú lửa khổng lồ trong biển lửa

## Lô 4-09: rùa (18)

- x00064 **cự quy** (ro 506): Rùa khổng lồ gần ngàn trượng, mai đen, đầu như giao long xanh, đuôi bạc
- x00339 **Huyền quy** (ro 531): Rùa đen, thân kim cương bất hoại
- ~~x00400 **Khôi Lỗi Quy** (ro 768): khôi lỗi hình rùa~~ ẩn: Khôi Lỗi Quy của Hàn Lập = x00134 cự quy khôi lỗi
- ~~x00406 **Khôi lỗi thú cự quy** (ro 784): sáu khôi lỗi rùa cao ba trượng, mai mọc băng trùy~~ ẩn: Khôi lỗi thú cự quy (784) = x00134 cự quy khôi lỗi
- x00449 **linh miết** (ro 942): ba ba cự đại, bay trong cuồng phong
- x00462 **huyền nham quy** (ro 971): rùa đá núi (huyền nham quy), hóa người phụ nữ
- ~~x00525 **cự quy kéo Quy Xa** (ro 1216): rùa khổng lồ kéo xe~~ ẩn: cự quy kéo Quy Xa của Thiên Đông Thương Hào = x01253
- x00582 **Lôi Quy** (ro 1296): rùa khổng lồ, thân quấn lôi điện xanh lam
- ~~x00583 **Tham Linh Cự Quy** (ro 1296): rùa khổng lồ~~ ẩn: Tham Linh Cự Quy = x00150 Tham Linh
- x00659 **Độn Quy Thú** (ro 1402): Dài mười trượng, giáp xác như rùa, nhiều đầu, xúc tu, sừng đỏ tươi trên trán
- x00730 **khôi lỗi thú cự quy ba đầu** (ro 1514): Rùa khổng lồ ba đầu, khôi lỗi, mai bắn vật
- x01047 **rùa lam** (ro 2066): Rùa lam khổng lồ phình to như núi, phun khí trắng như dây
- x01102 **Huyền Thừ thú** (ro 2193): Thú nhỏ giống rùa mà không phải rùa, giống cóc, giáp gai đen vàng
- x01120 **rùa khổng lồ** (ro 2208): Rùa to như hòn đảo, rêu xanh
- x01190 **Hàn Vũ Huyền Quy** (ro 2298)
- x01206 **rùa lớn xanh biếc** (ro 2318): rùa lớn màu xanh biếc, mai thủng lỗ chảy máu xanh
- x01211 **con rùa khổng lồ** (ro 2320): rùa khổng lồ dùng làm vật cưỡi
- x01225 **Thổ Quy** (ro 2340): rùa vàng sáu bảy chục trượng, có sừng

## Lô 4-10: cóc, ếch (7)

- x00242 **Hàn băng thiềm** (ro 177): cóc/thiềm thừ lớn màu lam
- x00307 **Băng Tuyết thiềm** (ro 444): cóc băng tuyết (theo tên)
- x00347 **Bích Thiềm Thú** (ro 576): Như con cóc phóng to, xanh biếc, nhiều bướu, không độc
- x00610 **bích nhãn chân thiềm** (ro 1328): cóc cổ thú mắt xanh biếc
- ~~x00614 **Chân Thiềm Thú** (ro 1330): cóc cổ thú mắt xanh, có ấu thú~~ ẩn: Chân Thiềm Thú = x00610 bích nhãn chân thiềm
- ~~x00624 **Châm Thiềm thú** (ro 1339): cóc, tinh huyết trắng bạc~~ ẩn: Châm Thiềm thú (thi thể chín con) = x00610
- x01203 **Huyết Thiềm** (ro 2317): cóc lớn đỏ như máu

## Lô 4-11: nhện, cua, bọ cạp, thằn lằn, cá sấu (13)

- x00255 **Bích thủy ngạc** (ro 197): cá sấu đầm nước xanh biếc
- x00265 **cơ quan thú thằn lằn** (ro 261): thằn lằn vàng cơ quan dài hơn trượng
- x00267 **Huyết tri thù** (ro 265): nhện thân trong suốt chuyển đỏ máu, răng nhọn
- ~~x00269 **Huyết tri chu** (ro 304): nhện máu hung ác~~ ẩn: Huyết tri chu (nhắc lại) = x00267 Huyết tri thù
- ~~x00281 **Huyết bạch tri thù** (ro 379): nhện linh thú máu-ngọc, to hơn đầu người~~ ẩn: Huyết bạch tri thù của Hàn Lập = x00016 Huyết Ngọc Tri Chu
- x00388 **bọ cạp đỏ khổng lồ** (ro 739): bọ cạp đỏ đậm dài năm sáu trượng, nọc đen sau lưng
- x00404 **Phi Thiên Tử Vân hạt** (ro 782): bò cạp tím đen có cánh, dài hơn trượng
- ~~x00407 **Tử Vân Hạt** (ro 789): bò cạp tím đen có cánh (Tử Vân hạt)~~ ẩn: Tử Vân Hạt = x00404 Phi Thiên Tử Vân hạt
- ~~x00440 **nhện đen** (ro 897): nhện màu đen, trưởng thành~~ ẩn: nhện đen của tu sĩ che mặt = x00441 Hắc Huyết tri chu
- x00441 **Hắc Huyết tri chu** (ro 899): nhện yêu thú
- x00446 **biến dị Thiết Vĩ Hạt** (ro 938): bò cạp lớn vỏ đen nhánh, càng đuôi có độc
- x00447 **Thiết Vĩ Hạt** (ro 938): bò cạp vỏ đen nhánh, đuôi độc
- x00448 **Hồng Tuyến Hạt** (ro 938): bò cạp độc, vằn đỏ (suy từ tên)

## Lô 4-12: nhện, cua, bọ cạp, thằn lằn, cá sấu (13)

- x00491 **quái trùng nửa rết nửa bọ cạp** (ro 1072): Nửa rết nửa bọ cạp, vàng nhạt, to bằng ngón chân cái
- x00543 **Phi Hạt** (ro 1230): bò cạp hai cánh, vân vụ ngũ sắc, phun độc
- x00544 **Hạt Vương** (ro 1230): bò cạp khổng lồ, đuôi cao gần mười trượng, lục mang
- x00548 **Hai thú giữ cửa Khung Vũ Cát** (ro 1233): thằn lằn đỏ hồng
- x00590 **Hỏa Ngạc** (ro 1302): cá sấu lửa chân linh
- x00637 **Âm Chu phong** (ro 1376): to bằng ngón tay, nửa trước như nhện, nửa sau có độc châm, cánh hoa văn vàng
- x00645 **băng tri chu** (ro 1386): nhện phun tơ, loài lớn mọc cánh bay
- x00646 **tích dịch khôi lỗi** (ro 1386): Khôi lỗi gỗ hình thằn lằn lớn, phun lục quang
- x00650 **hắc sắc độc hạt** (ro 1390): Bọ cạp đen, búng người lên không, phun độc dịch
- ~~x00704 **thằn lằn** (ro 1475): thằn lằn lớn kéo xe, nhảy xa hai mươi trượng~~ ẩn: thằn lằn kéo xe Hỏa Dương Tộc = x00708
- x00858 **Hàn Đàm Ma Chu** (ro 1773): nhện ma (chu), yêu đan hắc lục
- x00939 **bọ cạp xanh lam có cánh** (ro 1871): Bọ cạp xanh lam trong suốt hơn một thước, lưng có đôi cánh chim
- ~~x00943 **phi hạt xanh lam** (ro 1873): Bọ cạp xanh lam thủy tinh, đuôi câu bắn độc~~ ẩn: phi hạt xanh lam của Hắc Vũ thượng nhân = x00939

## Lô 4-13: nhện, cua, bọ cạp, thằn lằn, cá sấu (14)

- x00991 **Băng Bào thú** (ro 1961)
- x01105 **Huyết Diễm Lục Thủ Thù** (ro 2198): Nhện chân linh sáu tay, lửa máu
- x01107 **Thiên Mục Ta Thù** (ro 2198): Nhện nhiều mắt
- ~~x01108 **Tu La chu** (ro 2200): Nhện Tu La~~ ẩn: Tu La chu = x00225 Tu La Thù
- x01112 **Ngân Cương chu** (ro 2203): Nhện hai đầu màu bạc nhạt
- x01113 **quái thú đầu hổ đuôi bọ cạp** (ro 2203): Đầu hổ, đuôi bọ cạp
- x01114 **nhện gai xanh** (ro 2203): Nhện bằng đầu người, gai xanh
- ~~x01138 **hai linh sủng của Mạc Giản Ly** (ro 2223)~~ ẩn: hai linh sủng Mạc Giản Ly = Phi Hổ x01124 và Hỏa Điểu
- ~~x01141 **Nhện cực lớn** (ro 2224): nhện khổng lồ, bản thể Tu La Thù~~ ẩn: nguyên hình Tu La Thù = x00225
- x01142 **Nhện nhỏ của Tộc mẫu** (ro 2226): nhện nhỏ màu ngọc bích dài hơn thước, mắt lửa tím
- x01144 **quái thú giống lang** (ro 2229): quái thú giống sói nhưng không phải sói
- x01175 **bọ cạp đen** (ro 2287): bọ cạp đen khổng lồ làm tọa kỵ
- x01200 **con chồn** (ro 2311): chồn có hai cánh, hồ quang màu bạc lượn quanh
- x01201 **thằn lằn hai đầu** (ro 2311): thằn lằn khổng lồ hai đầu, đỏ sẫm, lửa đỏ và hắc khí trong miệng

## Lô 4-14: rết, tằm, sâu, đỉa (17)

- x00253 **con rết bảo vệ Tử hầu hoa** (ro 194): rết dài hơn trượng, da đen bóng, xúc tu dài
- x00113 **Phi thiên ngô công** (ro 262): rết sọc vàng đen, cánh xanh
- ~~x00298 **Kim Ti tàm** (ro 427): tằm tơ vàng (theo tên)~~ ẩn: Kim Ti tàm (nhắc tên) = x00019 Kim Ti Tằm
- x00380 **Băng Tuyết tằm** (ro 732): đôi nhộng tằm bán trong suốt, tỏa bạch khí
- ~~x00381 **Thanh Vương tằm** (ro 732): nhộng tằm bán trong suốt, tỏa bạch khí~~ ẩn: Thanh Vương tằm = tên thật của Băng Tuyết tằm x00380
- ~~x00428 **Hàn tuyết ngô công** (ro 851): hai con rết trắng, linh trùng~~ ẩn: Hàn tuyết ngô công cải tên = Lục Dực Sương Công x00004
- x00458 **ngô công ngàn chân** (ro 958): rết dài hơn mười trượng, phun lục khí, hào quang vàng nhạt
- x00476 **Cẩm Mạt Ngân Tằm** (ro 1007): tằm phun ngân ti (sợi bạc)
- ~~x00493 **Tứ Sí Ngô Công** (ro 1078): Rết trắng nõn bốn cánh, dài chừng một trượng~~ ẩn: Tứ Sí Ngô Công = Lục Dực Sương Công x00004 lúc bốn cánh
- x00599 **cự tàm trong suốt** (ro 1310): trùng như tằm to trong suốt, cánh ve, dài ba bốn thước
- ~~x00856 **Tuyết Bạch Ngô Công** (ro 1759): rết trắng dài năm sáu trượng, sáu cánh ve trong suốt, mắt đỏ~~ ẩn: hư ảnh rết trắng sáu cánh = Lục Dực Sương Công x00004
- x00860 **Cự tằm** (ro 1775): tằm khổng lồ dài hơn trăm trượng, máu xanh lục
- x00878 **Sát Tàm** (ro 1797): linh trùng tằm, hào quang ngũ sắc
- ~~x00882 **Cự đại Ngô Công** (ro 1803): rết trắng như tạc từ băng, sáu cánh, mắt đỏ tươi~~ ẩn: bản thể Lục Dực (bạch y thanh niên) = x00004
- ~~x01082 **xác Minh Trùng mặt người trong hố sâu** (ro 2155): Xác trùng giáp bóng, cổ nhỏ dài, đầu mặt đàn ông xấu xí tóc xanh bù xù, chân da thịt trắng ba ngón~~ ẩn: x01081 Nhân Diện Trùng (4-20), cái xác cùng loài (2156: rất giống với nhau)
- x01088 **con sâu trong suốt nhiều mắt** (ro 2165): Sâu to như trâu, dài mấy chục trượng, thân trong suốt như nước ngưng, đầy mắt, hai xúc tua dài
- x01174 **con rết khổng lồ** (ro 2287): rết khổng lồ làm tọa kỵ

## Lô 4-15: bọ, kiến, ong, bướm, trùng (14)

- x00243 **bươm bướm cảnh giới** (ro 178): bướm đổi màu theo cảnh vật
- x00262 **Hắc Ti Cổ** (ro 227): cổ trùng đen, độc
- x00272 **Toàn tâm trùng** (ro 333): trùng nhỏ như sợi lông
- ~~x00278 **Cự Đường Lang** (ro 372): bọ ngựa khổng lồ~~ ẩn: Cự Đường Lang (nhắc lại) = Kim Bối Yêu Lang x00114
- ~~x00282 **Kim Bối Đao Lang** (ro 381): kỳ trùng, lưng vàng (theo tên)~~ ẩn: Kim Bối Đao Lang = Kim Bối Yêu Lang x00114
- x00289 **Kim Thiền** (ro 398): ve sầu vàng, đi thành đàn
- x00296 **hắc trùng giống dế mèn** (ro 422): trùng đen giống dế mèn, kêu to
- x00311 **Thiên Tinh Kiến** (ro 449): kiến có cánh
- ~~x00333 **Giáp trùng ba màu** (ro 511): Giáp trùng ba màu, đàn dày đặc~~ ẩn: Giáp trùng ba màu của Hàn Lập = Tam Sắc Phệ Kim Trùng đã vẽ
- x00365 **Tu Di Trùng** (ro 669): ấu trùng dài sáu trượng, bốn cánh bạc, nanh sắc
- ~~x00368 **đàn tam sắc phi trùng** (ro 699): đàn phi trùng ba màu, kêu bén nhọn, tụ thành thuẫn~~ ẩn: tam sắc phi trùng = Tam Sắc Phệ Kim Trùng đã vẽ
- ~~x00395 **Phệ Kim Trùng biến dị tam sắc** (ro 746): phi trùng ba màu, giống Phệ Kim Trùng, tụ thành thuẫn~~ ẩn: = Tam Sắc Phệ Kim Trùng đã vẽ
- x00399 **độc nga** (ro 766): bướm đêm to bằng bàn tay, hàng trăm con, phun độc phấn năm màu
- x00419 **Ma điệp** (ro 814): bướm ma của Thánh giới

## Lô 4-16: bọ, kiến, ong, bướm, trùng (15)

- ~~x00420 **Phệ Kim Trùng tam sắc** (ro 815): trùng vân ba màu, Phệ Kim Trùng~~ ẩn: = x00128 Tam Sắc Phệ Kim Trùng (815 gọi đích danh tam sắc Phệ Kim trùng)
- x00442 **Nhuyễn trùng thú** (ro 911): giống sên phóng to, cỡ nắm tay, xanh biếc, râu xúc giác dài nhỏ, chậm chạp
- x00459 **hổ phong** (ro 970): ong bắp cày đầu hổ, vàng vằn, kim châm đuôi dài ba tấc
- x00561 **Huyền Diễm Nga** (ro 1247): bướm đêm lớn hơn trượng, mắt bích lục
- x00570 **Khuê Trùng** (ro 1268): quái trùng thân nhiều đốt như rết, dài trượng, phun khói độc
- x00577 **thiết phong** (ro 1286): ong sắt đen to cỡ nắm tay, hồ quang quanh mình, cánh vỗ vù vù
- x00585 **Tiểu trùng xích hồng** (ro 1297): đàn trùng nhỏ đỏ, tụ thành cơn gió
- x00612 **Huyền Qua Thú** (ro 1330): trùng thú dài hai trượng như nhộng lớn, da dày
- ~~x00613 **Cổ Minh Thú** (ro 1330): trùng thú như nhộng lớn, da dày thịt béo~~ ẩn: = x00612 Huyền Qua Thú (1330: tên gọi khác)
- x00631 **linh phong** (ro 1348): ong độc màu vàng lớn vài tấc
- x00640 **Hắc Uyên Phi Nghĩ** (ro 1379): kiến bay màu đen
- x00644 **Kim Minh Nga** (ro 1384): phi nga màu vàng kim
- x00651 **phi nghĩ** (ro 1391): Kiến bay ánh bạc
- ~~x00655 **kim trùng** (ro 1393): Linh trùng màu vàng~~ ẩn: = x00001 Phệ Kim Trùng của Hàn Lập
- ~~x00690 **linh trùng giáp trùng kim sắc** (ro 1449): giáp trùng sắc vàng kim, to bằng nắm tay~~ ẩn: = x00001 Phệ Kim Trùng của Hàn Lập

## Lô 4-17: bọ, kiến, ong, bướm, trùng (15)

- x00691 **Thánh trùng** (ro 1455): trùng giống rết có cánh, móc đuôi, dài ba bốn thước
- x00712 **Ngân quang sa** (ro 1488): linh thú của Ngân Sa cư sĩ
- x00732 **khôi lỗi phi nghĩ pha lê** (ro 1514): Kiến bay màu trắng pha lê, phun sương lục
- x00749 **quái trùng của Việt Tông** (ro 1554): Trùng mập như tằm, ngân điểm, đỉnh đầu mặt quỷ
- ~~x00759 **Kim Giáp Trùng** (ro 1561): Trùng giáp vàng, dạng Phệ Kim Trùng~~ ẩn: = x00001 Phệ Kim Trùng của Hàn Lập
- x00773 **thanh phong** (ro 1579): Ong (phong) khổng lồ màu xanh, ma phong
- x00792 **Man hoang viêm điệp** (ro 1601): Bướm lửa, trứng ánh hồng
- ~~x00813 **ngân trùng triều** (ro 1627): Trùng bay màu bạc, thành đàn như thủy triều~~ ẩn: = x00816 ngân sắc phi trùng
- ~~x00814 **quái điệp lục** (ro 1627): Bướm cỡ nắm tay, phấn lục, dữ tợn, bay thành đám mây~~ ẩn: = x00815 Hoá Huyết Điệp
- x00815 **Hoá Huyết Điệp** (ro 1628): Bướm lục, bay thành lục vân, vỗ cánh phát độc phong
- x00816 **ngân sắc phi trùng** (ro 1628): Trùng bay màu bạc, thân cứng, răng xé bảo vật, hợp cự trùng
- ~~x00817 **dị thú (đàn thú trong Nghiễm Hàn Giới)** (ro 1628): Đàn dị thú nhiều loài, linh trí cao~~ ẩn: đàn dị thú nhiều loài, không tả hình
- x00834 **Đường Lang** (ro 1679): Bọ ngựa khổng lồ có cánh
- x00840 **Huyết Sắc Độc Phong** (ro 1715): Ong đỏ máu, bay thành đoàn huyết vân
- x00847 **Hỏa trùng** (ro 1734): Sâu lửa sống trong dung nham

## Lô 4-18: bọ, kiến, ong, bướm, trùng (15)

- x00848 **Phụ Tâm Ti** (ro 1738): Sợi tơ đen, khi luyện thành thì trong suốt vô ảnh; trứng to cỡ đũa
- x00859 **Phệ Kim Trùng biến dị** (ro 1774): bọ cánh cứng to bằng nắm tay, cánh vằn ngũ sắc
- x00864 **Độc Phong** (ro 1781): ong độc
- x00872 **bọ cánh cứng của Hư Linh** (ro 1793): bọ cánh cứng đen tuyền dài hơn trăm trượng, phun tơ trắng
- x00873 **Vạn khôn trùng** (ro 1794): trùng (không tả)
- ~~x00874 **Phệ kim trùng của Hư Linh** (ro 1797): giáp trùng kim sắc to bằng nắm tay, như vàng ròng~~ ẩn: = x00001, 1797: đàn thành thục thể này là của Hàn Lập, không phải của Hư Linh
- x00875 **Tử điện trùng** (ro 1797): linh trùng ẩn lôi điện tím
- x00877 **Kim cương trùng** (ro 1797): linh trùng đốm vàng, thân cứng
- x00879 **Huyết Đường Lang** (ro 1797): bọ ngựa (đường lang) sắc huyết
- x00889 **Quái trùng bọ ngựa tím (thú cưỡi của Hồn Châu)** (ro 1810): bọ ngựa dài hơn hai trượng, gai tua tím, răng nanh, chân trước như lưỡi dao
- x00901 **Độc Dịch Ma Trùng** (ro 1813): Giống tằm lớn xanh biếc, thân mập, to gấp đôi Song Đầu Ma Tích
- x00915 **bọ ngựa cự hình** (ro 1842): Ma thú giống bọ ngựa khổng lồ
- x00920 **Hỏa Phong** (ro 1843): Ong lửa cỡ ngón tay, hóa thành đoàn Hỏa Vân
- x00923 **Hoả Phong Vương** (ro 1846): Ong rất lớn phun hỏa diễm ba loại khác nhau
- ~~x00925 **tử văn linh trùng** (ro 1848): Linh trùng có vằn tím~~ ẩn: = x00093 Tử Văn Phệ Kim Trùng

## Lô 4-19: bọ, kiến, ong, bướm, trùng (15)

- ~~x00979 **yêu trùng** (ro 1945)~~ ẩn: các loại yêu trùng trong hắc khí, không tả hình
- x00994 **Hắc Cốt Ma Trùng** (ro 1967): ma trùng to ngón cái, đen như mực, lưng hoa văn trắng hình khô lâu
- x00995 **Hấp Ma Nghĩ** (ro 1970): ma kiến tím hình chiếc đũa, hút linh lực ma khí
- x00996 **Cự Nghĩ biến dị** (ro 1972): ma kiến xanh ngắt lớn gần trượng, cánh trong suốt, răng nanh, phun dịch tím
- x01002 **muỗi hút máu** (ro 1974): muỗi hút máu lớn gấp trăm lần thường
- x01011 **Lạc Hồn Phong** (ro 1987): ong ma sa mạc
- x01015 **Huyết La Phong** (ro 1989): Ong ma đỏ như máu, mỗi con lớn bằng bàn tay, hai cánh vỗ không ngừng
- x01019 **kiến chúa** (ro 1998): Kiến chúa đầu đàn, tiết kịch độc
- x01024 **Truy Ảnh Trùng** (ro 2005): Linh trùng nhỏ bằng hạt đậu, xanh biếc, thân lúc sáng lúc mờ
- x01067 **Hậu Tuyển Trùng Vương** (ro 2111): Giáp trùng to lớn màu tím trong đàn Kim trùng to cỡ nắm tay, có cánh
- ~~x01070 **bọ cánh cứng vàng sọc tím (ba con)** (ro 2118): Bọ cánh cứng màu vàng, thân phủ sọc vằn tím, dữ tợn, to bằng vòng tròn lớn~~ ẩn: = x00106 Ngụy Phệ Kim Trùng Vương (ba con)
- ~~x01071 **bán trùng vương** (ro 2120): Linh trùng màu vàng thân to dị thường, hung tợn, trên lưng vằn tím sậm hình tia sét, có cánh~~ ẩn: = x00106 Ngụy Phệ Kim Trùng Vương (ba con)
- x01073 **Huyết Cổ Trùng** (ro 2137): Trùng giống ốc sên màu đỏ tươi, đầu có bảy tám vòi, thân vô hình hòa trong máu
- x01074 **quái trùng hai đầu** (ro 2142): Quái trùng màu xám dài gần một trượng, hai đầu, hai cánh
- ~~x01075 **Minh Trùng đỏ rực** (ro 2146): Minh Trùng toàn thân đỏ, dài chưa đến một thước~~ ẩn: = x00223 minh trùng tự bạo (cùng câu tả 2146)

## Lô 4-20: bọ, kiến, ong, bướm, trùng (15)

- x01079 **Minh Trùng cao cấp** (ro 2152): Côn trùng xanh biếc to hơn mười trượng, chân trước như gọng kìm, miệng đầy răng nhọn
- ~~x01080 **côn trùng xanh biếc khổng lồ** (ro 2152): Côn trùng xanh biếc hơn mười trượng, chân trước gọng kìm, răng nhọn~~ ẩn: = x01079 (cùng đàn 2152)
- x01081 **Nhân Diện Trùng** (ro 2155): Trùng giáp bóng, cổ nhỏ dài mang mặt đàn ông xấu xí, tóc xanh, chân ba ngón, cầm côn
- x01083 **Nhân Diện Trùng đầu đàn màu lam** (ro 2156): Nhân Diện Trùng giáp lam nhạt, mặt người, cầm cặp côn
- x01085 **trùng mặt người** (ro 2159): Trùng toàn thân đen thui, mặt người
- x01086 **cái xác của Minh Trùng Mẫu** (ro 2161): Xác sâu khổng lồ trắng như ngọc
- x01090 **Phó Thốn Điệu** (ro 2165)
- x01091 **hài cốt Minh Trùng Mẫu** (ro 2165): Xác sâu trắng như ngọc dài vạn trượng, cằm dày trắng, hai chân trước, sau thành sâu ba đầu bốn cánh
- x01101 **loài ong độc Mật Vân** (ro 2191): Ong nhỏ rất độc, sinh từ khí độc lục nhạt
- x01109 **quái vật bò tót ong** (ro 2203): Nửa trùng nửa thú dài mấy trăm trượng, thân hình quái dị
- x01171 **ba cự trùng** (ro 2283): rết lớn điện lam, bọ cạp hắc khí, mãng đầu dẹp
- x01178 **Thôn Cốt Điệp** (ro 2287): bướm nhỏ bằng ngón cái, thân xương trắng như ngọc, lửa xanh chớp động
- x01189 **Vô Trần Cổ** (ro 2296): phi trùng gần như trong suốt, dài nửa tấc
- x01214 **Chân Linh Bách Đầu Trùng** (ro 2325): Chân Linh dạng trùng nhiều đầu
- x01215 **cự trùng giống bọ ngựa** (ro 2326): cự trùng giống bọ ngựa, đàn đông; thủ lĩnh mặt người cánh ve

## Lô 4-21: chim (14)

- ~~x00238 **quái ưng hai đầu** (ro 118): ưng khổng lồ hai đầu, bề ngoài kinh khủng~~ ẩn: = x00109 Song thủ vụ (244: chính là Song thủ vụ, cùng đôi nam nữ)
- x00252 **Phi linh khổng tước** (ro 193): khổng tước, lông vũ tự tách truy kích
- x00258 **bạch điêu của cô gái áo lục Linh Thú sơn** (ro 197): điêu nhỏ màu trắng
- x00112 **Hỏa Nha** (ro 219): quạ lửa, phun yêu hỏa
- x00263 **Phong khiếu ưng** (ro 252): ưng ma thú bậc một
- ~~x00279 **Lôi Vân Hạc** (ro 377)~~ ẩn: Lôi Vân Hạc là tu sĩ Lôi Vạn Hạc, không phải thú
- x00294 **Chi Dương điểu** (ro 418): chim lửa như yến, toàn thân bốc lửa chói mắt
- x00303 **Linh Cầm Thử Hổ** (ro 435): con vật biết bay, chuột-hổ-chim (theo tên)
- x00325 **Tử Vân Ưng** (ro 500): Chim ưng thổ thuộc tính, thân cứng như sắt, lợi trảo
- x00328 **Ngân Dực Điểu** (ro 503): Chim cánh bạc (suy từ tên)
- x00334 **Ưng Diên Thú** (ro 516): Quái điểu lam dài một trượng, mào đỏ, mỏ nhọn móng sắc, cánh phát thanh quang
- x00342 **quái điểu sáu mắt bốn cánh** (ro 555): Quái điểu xanh, sáu mắt bốn cánh, dữ tợn
- ~~x00344 **Giảo Tranh Thú** (ro 567): Cự viên xám cao vài chục trượng, bốn mắt đỏ, cánh khổng lồ, cầm cây gỗ~~ ẩn: = x00124 Âm thú (567-568 cùng một trận)
- ~~x00345 **Tranh Giảo Thú** (ro 568): Âm thú khổng lồ bốn mắt đỏ, cầm bổng, lông cứng như mũi nhọn~~ ẩn: = x00124 Âm thú (567-568 cùng một trận)

## Lô 4-22: chim (15)

- x00350 **Hinh Nha Thú** (ro 581): Hải thú dài ba bốn trượng, lân giáp xanh, mắt lớn, sừng xương gấp khúc dưới tai
- x00355 **Dị chủng thanh quang điêu** (ro 610): Chim điêu khổng lồ, lông thanh quang, đổi lớn nhỏ
- x00358 **bạch điểu của Hạm Vân Chi** (ro 645): Linh cầm trắng noãn to lớn, cưỡi được
- x00363 **phượng hoàng của Nam Lũng Hầu** (ro 653): phượng hoàng to, lông lửa ánh vàng
- x00366 **bạch vũ linh hạc** (ro 670)
- x00370 **Thiết Sí Điêu** (ro 704): chim điêu cánh sắt, yêu thú thất cấp
- x00379 **chim nhỏ màu đỏ** (ro 720): chim nhỏ màu đỏ
- x00408 **biên bức bạc** (ro 790): đám dơi lớn ánh bạc
- x00409 **ô sí điêu** (ro 792): linh cầm ngũ cấp
- x00431 **cự bức** (ro 858): con dơi lớn cỡ vài trượng
- ~~x00438 **Hạo Dương điểu nhỏ** (ro 896): linh cầm cấp bảy dài một trượng, đuôi hơn nửa, giống khổng tước đỏ rực~~ ẩn: = x00135 Hạo Dương Điểu (897-898)
- ~~x00439 **Hạo Dương điểu lớn** (ro 896): linh cầm cấp tám, to hơn con nhỏ~~ ẩn: = x00135 Hạo Dương Điểu (con lớn chỉ được nhắc)
- x00460 **hấp huyết bức** (ro 970): dơi hút máu màu đỏ, thân cực cứng
- x00467 **thanh đồng sư** (ro 976): sư tử đồng đen cao gần một trượng, thanh quang chói mắt, phun quang trụ
- x00487 **thử linh thú** (ro 1066): Giống chuột to bằng nắm tay

## Lô 4-23: chim (14)

- x00488 **băng thú** (ro 1070): Tượng thú huyền băng trong suốt như tuyết
- x00489 **yêu thú hai sừng mặt ngựa** (ro 1070): Hai sừng, mặt ngựa, đứng hai chân, cầm xoa xanh nhạt, bờm đen
- x00501 **quái điểu hóa linh thảo** (ro 1129): Chim hơn trượng bọc hồng quang, hóa thảo tím
- x00506 **Xích Ngỗ Đại Linh điểu** (ro 1160): Trắng như tuyết, mắt xanh ngọc, mỏ đỏ, móng đen bóng
- x00513 **hỏa sát linh** (ro 1190): Quang đoàn đỏ biến hình hổ, sói, yêu cầm, hỏa quỷ
- x00519 **Hắc Sắc quái điểu đầu ưng** (ro 1208): Chim đen đầu ưng cỡ bốn năm thước, cánh thịt đen, lợi trảo
- x00521 **Xích Linh tước** (ro 1212): Chim nhỏ màu hồng
- x00522 **hổ thú đỏ** (ro 1212): thân hổ, da lông đỏ tươi như máu, mắt hung quang
- x00529 **Ngân Lang thú** (ro 1221): lang bạc, to mạnh hơn Thanh Lang
- ~~x00537 **Lục Vụ Yêu Cầm** (ro 1223): chim yêu cầm (lục vụ)~~ ẩn: = x00152 Báo Cầm Thú (1222: yêu cầm trong lục vụ)
- x00538 **hai đầu yêu cầm** (ro 1224): yêu cầm to lớn, hai đầu, thân ánh lam
- x00547 **lão nha thú** (ro 1232): quạ yêu thú già, có móng trước
- x00552 **tiểu thú** (ro 1237): giống báo gấm nhỏ, móng vuốt sắc, rất nhanh
- x00556 **mộc điểu khôi lỗi** (ro 1241): chim gỗ màu xanh lục, bắn lông như mộc tiễn

## Lô 4-24: chim (15)

- ~~x00563 **Hỏa Linh** (ro 1249): chim lửa màu bạc, thanh nhã, vỗ cánh bắn hỏa cầu~~ ẩn: = x00006 Phệ Linh Hỏa Điểu (1249: Hỏa Linh hình ngân sắc hỏa điểu của Hàn Lập)
- x00580 **Cổ thú quái điểu** (ro 1295): chim to hơn trượng, bốn cánh, thân như dơi, đầu sơn dương, sừng cong, nanh nhọn
- x00584 **Cốt Phượng** (ro 1297): khung xương chim phượng sặc sỡ, phóng to hơn trăm trượng
- x00595 **quái điểu đầu có bướu thịt** (ro 1307): chim lớn như tiên hạc, đầu có bướu thịt, đầu màu vàng
- x00597 **trường mao thú** (ro 1308): thú như cự viên, lông dài, ba mắt, bản đỏ lửa cầm lang nha bổng
- x00611 **bạch sắc quái điểu** (ro 1329): phi cầm trắng, móng vuốt xanh lục sắc bén
- ~~x00617 **Chuế Man** (ro 1334)~~ ẩn: 1334: chỉ là hư ảnh thanh sắc đại điểu lôi điện sau lưng Hàn Lập (Lôi Bằng)
- x00619 **quái điểu xích hồng** (ro 1338): chim màu đỏ, mỏ dài, móng sắc, bắt cá trên biển
- x00628 **lê thú** (ro 1347)
- x00635 **Xích hống cầm** (ro 1369): cầm điểu màu đỏ
- x00639 **Kim Nha Thú** (ro 1379): bóng đen dưới Phi Linh tộc đuổi; răng vàng (theo tên)
- x00648 **Bích Mộc Yêu** (ro 1387): Nửa trên người nửa dưới lộc, đầu xanh như cự mộc, cầm đôi cự chùy
- x00660 **Linh Thị** (ro 1402): Bóng người mờ như linh mà không phải linh
- x00669 **dơi máu** (ro 1416): Dơi đỏ máu, một số thân dơi mặt người
- x00693 **tiểu thú đầu trâu** (ro 1461): yêu thú nhỏ đầu trâu

## Lô 4-25: chim (15)

- x00699 **bạch cốt quái điểu chín đầu (Cửu đầu cốt điểu)** (ro 1466): cốt điểu trắng khổng lồ chín đầu, mấy trăm trượng, âm khí đen
- ~~x00700 **cốt điểu chín đầu** (ro 1467): cốt điểu chín đầu khổng lồ, hôi khí thôn phệ băng~~ ẩn: = x00699 bạch cốt quái điểu chín đầu
- ~~x00720 **Cự ưng** (ro 1500): cự ưng~~ ẩn: = x00180 Song đầu ưng của Giác Xi tộc
- ~~x00722 **song đầu cự ưng** (ro 1508): chim ưng hai đầu trắng như tuyết~~ ẩn: = x00180 Song đầu ưng
- ~~x00727 **cự ưng hai đầu** (ro 1510): Cự ưng hai đầu, giáp sĩ Giác Xi tộc cưỡi~~ ẩn: = x00180 Song đầu ưng
- ~~x00744 **ma nha** (ro 1551): Quạ đen, mỏ đỏ lửa, mắt vàng~~ ẩn: = x00189 Ma Yên Điểu (cùng tả: đen, mỏ đỏ lửa, mắt vàng)
- x00745 **Tam đầu hoan** (ro 1551)
- x00746 **chuột bay** (ro 1552): Giống sóc, cánh dơi sau lưng, răng nanh
- ~~x00750 **ma cầm cầm đầu** (ro 1555): Chim mặt nữ bốn mắt, lông trắng như tuyết~~ ẩn: = x00187 Nhân diện thứu (1555, con cầm đầu lông trắng)
- x00751 **Kim Ô** (ro 1556)
- x00753 **hắc sắc độc giác quái điểu** (ro 1558): Chim đen một sừng, đầu đàn dài hơn một trượng, mắt xanh biếc
- x00756 **con dơi kim văn** (ro 1558): Dơi lớn dài vài thước đầy kim văn
- ~~x00188 **Kỳ Lân hư ảnh** (ro 1559): Kỳ Lân to bằng nắm tay, hư ảnh~~ ẩn: 1559: hư ảnh Kỳ Lân bay từ người Tiêm Tiêm
- x00761 **Bát túc nguyên thú** (ro 1563)
- x00762 **Bất tử điểu** (ro 1563)

## Lô 4-26: chim (14)

- x00772 **Anh Đường** (ro 1579): Ma ưng đen, hóa hoàng bào nhân cầm cốt mâu, thuẫn tròn vàng
- x00797 **cự điểu tử sắc** (ro 1613): Đại điểu màu tím, thể hình khổng lồ
- ~~x00798 **linh cầm Vạn Cầm Lĩnh** (ro 1614): Đàn linh cầm~~ ẩn: gọi chung mấy vạn linh cầm ở Vạn Cầm Lĩnh
- x00811 **quái điểu phong nhận** (ro 1627): Chim lạ, miệng phun phong nhận, bay đàn
- x00821 **tiểu thú mang sí tiểu điêu của Liễu Thuý Nhi** (ro 1631): Tiểu thú như điêu nhỏ có cánh, ngũ sắc quang mang, độn tốc quỷ dị
- x00829 **tiểu điểu ngũ sắc** (ro 1659): Chim nhỏ ngũ sắc linh quang
- x00844 **Hắc Phượng Tộc** (ro 1718): Phượng đen
- x00853 **Huyết Diễm Ưng** (ro 1753): chim ưng cổ thú cánh hơn mười trượng, sắc đỏ máu
- ~~x00861 **ưng khổng lồ hai đầu màu bạc** (ro 1775): ưng khổng lồ hai đầu, màu bạc~~ ẩn: = x00180 Song đầu ưng (1775: ưng hai đầu màu bạc kéo xa)
- x00863 **Thiên Bằng chân linh** (ro 1777): chim bằng chân linh
- x00865 **yêu cầm đen giống quạ** (ro 1782): yêu cầm toàn thân đen, dáng quạ lớn
- x00866 **Lôi Vân Ưng** (ro 1783): ưng lôi vân
- x00869 **Quái Cầm hai đầu** (ro 1786): cự cầm hai đầu tám cánh
- x00883 **Ma Dơi** (ro 1808): dơi ma dài hơn trượng, lông đỏ tươi như máu, một sừng đen trên đầu

## Lô 4-27: chim (15)

- ~~x00884 **Huyết Ma Dơi (Ngũ Bức)** (ro 1809): dơi ma khổng lồ, cánh dài hơn mười trượng~~ ẩn: = x00883 Ma Dơi (năm con Huyết Ma Dơi lớn của Bức Liệt, 1809)
- ~~x00886 **Huyết Bức** (ro 1810): dơi ma lông đỏ máu, huyết quang quanh thân~~ ẩn: = x00883 Ma Dơi (cùng trận 1808-1810, dơi lông đỏ máu của Bức Liệt)
- x00895 **Bạch ưng** (ro 1811): Ưng khổng lồ màu trắng, cương trảo, quấn ngân hồ
- x00902 **cự hạc đen** (ro 1819): Hạc đen thân dài chừng mười trượng, biến thành bốn cánh đen
- x00916 **tiên diễm cự điểu** (ro 1842): Quái điểu khổng lồ lông ngũ sắc
- x00938 **bạo viêm điểu** (ro 1871): Chim lửa rực hơn mười trượng, có chút huyết mạch hỏa phượng
- ~~x00942 **hỏa cầm** (ro 1873): Chim lửa đỏ đậm, phun hỏa trụ, có tiếng phượng hót~~ ẩn: = x00938 bạo viêm điểu (cùng ba con chim lửa của tăng nhân, 1871-1873)
- x00968 **ma cầm mặt mỹ nữ** (ro 1926): Ma cầm toàn thân xanh biếc, mặt mỹ nữ, lưng sinh bốn cánh, phát âm ba chói tai
- x00988 **ngân thú** (ro 1955): thú màu bạc
- x00990 **Thiết Nha Thú** (ro 1955): ma thú thảo nguyên, nanh sắt
- x00997 **Quái điểu cưu diện lông đỏ** (ro 1972): chim mặt cú lông đỏ thẫm
- x01001 **Huyết Tuyến dơi ma** (ro 1974): dơi hai cánh đỏ như máu, to nửa trượng, ma văn đen, da dày
- x01003 **cự bức đầu lĩnh** (ro 1975): dơi ma cực lớn, đầu có cặp sừng tím nhạt, phóng hồ quang bạc
- x01034 **Thất Túc Chân Ô** (ro 2030): Chân Linh dạng ô (quạ), bảy chân
- x01049 **Nhiếp Linh Điêu** (ro 2070): Chim nhỏ trắng như tuyết

## Lô 4-28: chim (15)

- x01072 **Thất Thủ Kiêu** (ro 2121): Hung cầm nhiều đầu (bảy đầu), linh trí không cao
- x01110 **dơi đầu đàn** (ro 2203): Dơi khổng lồ, mắt thứ ba đỏ như máu trên trán, hoa văn vàng
- x01111 **bầy dơi đỏ** (ro 2203): Dơi đỏ máu to bằng đầu người, đông như biển
- ~~x01117 **quái cầm** (ro 2205): Chim lớn hơn mười trượng~~ ẩn: tên chung bảy tám quái cầm ở 2205; hai con có tả là x01118, x01119
- x01118 **quái cầm Hợp Thể đỏ rực** (ro 2206): Chim đỏ như lửa, to như trâu
- x01119 **quái cầm Hợp Thể xám tro** (ro 2206): Chim lông cứng xám tro, bướu thịt trên đầu
- x01150 **quái điểu chín đầu** (ro 2238): chim chín đầu, thân dài nghìn trượng, lông ngũ sắc
- x01158 **ưng khổng lồ** (ro 2253): ưng đen to lớn
- x01183 **quái thú đầu hươu thân người** (ro 2291): thân người đầu hươu, lân giáp đen, cầm dao khổng lồ màu bạc
- x01192 **chim gáy màu huyết sắc** (ro 2301): chim gáy khổng lồ màu huyết sắc
- x01194 **Chồn lớn màu bạc có hai cánh thịt** (ro 2305): chồn lớn màu bạc, hai cánh thịt sau lưng
- ~~x01217 **Ngũ Thải Thiên Phượng** (ro 2328): phượng năm màu~~ ẩn: = x00007 Thiên Phượng (2328 gọi Ngũ Thải Thiên Phượng)
- ~~x01218 **Thái Tước** (ro 2329): chim tước Chân Linh~~ ẩn: = x01220 Cự Tước màu xám (2329 triệu hồi ba Chân linh, 2331 hiện hình)
- x01220 **Cự Tước màu xám** (ro 2331): chim tước xám khổng lồ hơn mười trượng
- x01245 **quái điểu đen sì** (ro 2376): chim quái đen sì, to đủ chở người

## Lô 4-29: vượn, khỉ, gấu (13)

- x00240 **Kim Tình Viên** (ro 136): khỉ cấp hai, lông vàng
- x00256 **Thiết tí viên** (ro 197): vượn tay sắt
- x00280 **Hải Viên** (ro 379): yêu thú giống viên hầu, trí bằng trẻ 7-8 tuổi, lặn biển bắt cá
- ~~x00290 **thanh sắc cự hầu** (ro 401): khôi lỗi khỉ xanh cao hai trượng, bắn thanh quang từ mười ngón tay~~ ẩn: = x00018 khôi lỗi cự viên (cùng loại khôi lỗi vượn xanh của Hàn Lập, mười ngón bắn quang)
- x00318 **Hoá thạch thú** (ro 468): khỉ màu lam, nhanh như chớp, ẩn trong đá
- ~~x00357 **khôi lỗi cự vượn** (ro 637): Khôi lỗi hình vượn lớn, mười ngón bắn cột sáng~~ ẩn: = x00018 khôi lỗi cự viên
- x00362 **Thanh Lân Phi giáp** (ro 653): thú đầu một sừng như kỳ lân, vảy xanh, kéo xe
- x00376 **tứ nhĩ kim viên** (ro 718): vượn vàng bốn tai lông mao, cao năm sáu trượng, xấu xí hung ác
- x00452 **Nghiệt viên** (ro 946): thân rắn mặt vượn, tay dài, vảy đen, mắt đỏ ngầu, cầm cốt mâu
- x00455 **Bích Tình Linh Viên** (ro 951): vượn linh
- x00481 **tuyết vượn** (ro 1037): vượn sống ở cực hàn, cao lớn, yêu khí cấp bốn cấp năm
- x00482 **Kim Phong Ly thú** (ro 1039): Thú như mèo lớn, lông vàng kim quang, mắt hoàng quang
- x00512 **Thương Viên** (ro 1188): Vượn hắc quang, lớn hơn mười trượng

## Lô 4-30: vượn, khỉ, gấu (13)

- x00514 **hoả vượn** (ro 1190): Vượn dài cả trượng, đầu đồng tay sắt, hỏa thuộc tính
- x00549 **cự hùng một sừng** (ro 1235): gấu cao hai trượng, một sừng trên đầu
- x00550 **yêu hầu ba đầu** (ro 1235): khỉ yêu lông hồng, ba đầu
- x00551 **Viên hầu** (ro 1235): khỉ lông xanh, nanh dài khoảng hai tấc
- x00579 **Lục Ảnh** (ro 1288): bóng đen Ảnh Tộc; bị phong thành viên cầu lục sắc
- ~~x00596 **cự viên lục mao** (ro 1308): vượn khổng lồ lông xanh dài, ba mắt đen, khiêng đồng xiên~~ ẩn: = x00597 trường mao thú (1308: hai cự viên xanh biếc khiêng đồng xiên)
- x00601 **kim mao mộc viên** (ro 1312): vượn gỗ lông vàng ròng, khiêng búa đen lớn, quanh thân ngũ sắc hà quang
- x00647 **băng viên** (ro 1387): Vượn băng cao lớn cầm côn mộc thạch, máu bạc
- x00656 **yêu viên canh cửa** (ro 1395): Khỉ vượn thấp bé, nửa dưới là hoa lớn màu đen cắm đất
- x00694 **kim viên** (ro 1461): yêu viên lông vàng
- ~~x00726 **tiểu hầu** (ro 1509): khỉ nhỏ, hắc mang ngoài thân~~ ẩn: = x00002 Đề Hồn Thú (1510: tiểu hầu đen hóa cự viên, mũi phun hà quang)
- x00731 **khôi lỗi đầu hổ thân vượn** (ro 1514): Đầu hổ thân vượn, sừng vàng, khôi lỗi
- x00754 **ma thú gấu chó** (ro 1558): Cao mấy trượng, bốn tay vung trảo mang, dáng gấu chó

## Lô 4-31: vượn, khỉ, gấu (13)

- x00790 **Thánh giai ma viên** (ro 1599): Vượn ma Thánh giai
- x00796 **Trấn Hải Viên** (ro 1613): Cự viên phủ lông, một sừng trên đầu
- ~~x00849 **Kim Tí Viên** (ro 1740): yêu viên lông vàng~~ ẩn: = x00008 Kim Mao Cự Viên (1740: Hàn Lập khoác da Kim Tí Viên)
- ~~x00850 **Kim Cương Yêu Viên** (ro 1743): vượn khổng lồ lông vàng, ngân hỏa quanh thân~~ ẩn: = x00008 Kim Mao Cự Viên (1743: cự viên lông vàng hình dạng giống loài này)
- ~~x00953 **ma viên Hợp Thể Kỳ** (ro 1889)~~ ẩn: = x00790 Thánh giai ma viên (cùng con ở Ma Kim sơn mạch bị Hàn Lập giết)
- ~~x01045 **Thanh viên khôi lỗi** (ro 2060): Khôi lỗi vượn xanh cao hơn trượng, mười ngón phóng tia trắng~~ ẩn: = x00018 khôi lỗi cự viên (thanh viên khôi lỗi của Hàn Lập)
- x01056 **hổ vàng ba đầu** (ro 2087)
- x01057 **quái vật vượn sói đỏ** (ro 2087)
- ~~x01077 **rối vượn khổng lồ** (ro 2147): Rối hình vượn khổng lồ~~ ẩn: = x00018 khôi lỗi cự viên
- ~~x01094 **Con rối hình vượn** (ro 2179): Rối hình vượn cao hai trượng~~ ẩn: = x00018 khôi lỗi cự viên
- x01095 **Băng Giác Hùng** (ro 2180): Thú nhỏ trắng như gấu, sừng lam ở trán, tai dài, bốn chân
- x01116 **quái thú giống người gấu** (ro 2204): Giống người gấu, lông trắng
- x01170 **cự viên hai đầu** (ro 2283): vượn khổng lồ hai đầu cao trăm trượng

## Lô 4-32: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (14)

- x00261 **khôi lỗi hổ khổng lồ** (ro 226): hổ khôi lỗi khổng lồ, người cưỡi ở đầu
- ~~x00266 **cự hổ khôi lỗi** (ro 261): hổ khôi lỗi khổng lồ~~ ẩn: khôi lỗi hổ khổng lồ x00261, cùng chủ Hoàng Long
- ~~x00291 **Thập Bát Thiên Đô Thi** (ro 402): yêu thi thiết giáp, mười tám cỗ~~ ẩn: Yêu thi (Cực Âm) x00116
- x00299 **Vĩ Ngô** (ro 430): quỷ vật đầu có sừng, mười ngón tay sắc nhọn, ảnh xám
- x00300 **yêu hổ ba đầu** (ro 431): hổ ba đầu khổng lồ, tay lông lá, phun hắc vụ
- ~~x00301 **Vĩ Ngô quỷ** (ro 431): quỷ có sừng, móng nhọn~~ ẩn: Vĩ Ngô x00299
- x00302 **Câu Hồn Phi Linh** (ro 434): quỷ linh bay thành đàn
- x00313 **khôi lỗi lang thủ** (ro 462): khôi lỗi đầu sói, màu vàng/bạc
- ~~x00315 **Thiên Đô Thi** (ro 466): yêu thi thiết giáp~~ ẩn: Yêu thi (Cực Âm) x00116
- ~~x00320 **Thiên Đô yêu thi** (ro 474): yêu thi thiết giáp~~ ẩn: Yêu thi (Cực Âm) x00116
- x00322 **yêu thi Tri Thù** (ro 477): Nhện Huyết Ngọc Tri Thù hóa xác, lục quang, yếu hơn lúc sống
- x00340 **Toan Nghê Thú** (ro 532): Yêu thú vương tộc, truyện không tả hình
- x00346 **La Ma thú** (ro 569): Ma thú khổng lồ ẩn đáy biển
- x00356 **Thiết Bối thánh thú** (ro 632): Truyện không tả hình

## Lô 4-33: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- x00361 **con tê thú** (ro 650): con tê thú, linh thú gia tộc, vẻ hung ác
- ~~x00392 **đồng giáp thi** (ro 740): xác luyện bọc giáp đồng~~ ẩn: đồng giáp luyện thi x00067
- x00396 **Ngưu giác quỷ đầu** (ro 754): đầu lâu lớn hai sừng trâu, ngũ quan như người, mắt lục quang
- x00397 **khô lâu quỷ đầu (từ Quỷ la phiên)** (ro 754): đầu lâu to nhiều mắt, quỷ hỏa bích lục, phun khói xanh
- ~~x00401 **Khôi Lỗi Hổ yêu** (ro 768): khôi lỗi hình hổ yêu~~ ẩn: Khôi Lỗi đầu hổ mình người x00415
- x00403 **Bích hổ cổ thú** (ro 780): cổ thú dạng tắc kè lớn ở thung lũng băng tuyết
- x00405 **Khôi lỗi bạch lang** (ro 783): khôi lỗi hình sói trắng, nhanh
- x00413 **yêu vật hai đầu bốn tay bị phong ấn** (ro 803): cao hơn 30 trượng, hai đầu bốn tay, một sừng, thân đen vảy lập lòe, răng nanh
- x00415 **Khôi Lỗi hồ yêu đầu hổ** (ro 808): khôi lỗi cao hai trượng, đầu hổ mình người, mười trảo nhọn
- ~~x00416 **hồ yêu Khôi Lỗi** (ro 810): khôi lỗi hồ yêu, bạch quang~~ ẩn: Khôi Lỗi đầu hổ mình người x00415
- ~~x00418 **ác quỷ Khôi Lỗi** (ro 811): khôi lỗi ác quỷ, xanh nhạt và đỏ đậm~~ ẩn: Khôi lỗi ác quỷ x00132
- x00421 **hỏa hồ** (ro 816): cáo lửa trân quý
- ~~x00423 **hai ác quỷ khôi lỗi** (ro 816): khôi lỗi ác quỷ xanh nhạt và đỏ đậm, phun âm khí~~ ẩn: Khôi lỗi ác quỷ x00132
- ~~x00425 **yêu ma bị diệt trong Trụy Ma cốc** (ro 824): yêu ma thả ra từ nội cốc~~ ẩn: truyện chỉ gọi yêu ma, không tả hình
- ~~x00138 **quỷ vương** (ro 941)~~ ẩn: ác quỷ tóc đỏ x00465 là phân thân của Quỷ Vương này (ro 975)

## Lô 4-34: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- ~~x00451 **luyện thi** (ro 945): xác chết luyện thành quỷ vật~~ ẩn: tên chung của luyện thi
- x00465 **ác quỷ tóc đỏ** (ro 975): quỷ tóc đỏ lõa thể, mặt hung tợn, màng trảo đen nhánh
- x00470 **Ngân Nguyệt lang yêu** (ro 977): sói hai đầu, một đầu bạc một đầu đen, phong ấn
- x00472 **ác quỷ trong Âm La Phiên** (ro 986): quỷ cao hơn trượng, chiến giáp đen, cầm Thác Thiên xoa lục hỏa
- ~~x00475 **khôi lỗi hình người** (ro 1001)~~ ẩn: nhân hình khôi lỗi x00490
- ~~x00486 **Phong Ly thú** (ro 1066): Thú ly (đôi), suy từ Kim Phong Ly thú~~ ẩn: Kim Phong Ly thú x00482 (đôi thú của Hàn Ly thượng nhân)
- x00490 **nhân hình khôi lỗi** (ro 1071)
- ~~x00496 **La Miên** (ro 1097): Ma vật bán linh bán ma~~ ẩn: La Miên Thú x00074
- x00497 **Âm Sát huyết thi** (ro 1103): Mặt tái nhợt, áo bào trắng
- ~~x00498 **đô thi** (ro 1105): Thi thể ma hóa, hắc âm khí~~ ẩn: Yêu thi (Cực Âm) x00116
- ~~x00499 **đô thi của Cực Âm** (ro 1105): Thi thể ma hóa, hắc âm khí~~ ẩn: Yêu thi (Cực Âm) x00116
- x00500 **Quỷ Cưu** (ro 1118): Chim hơn trượng, hắc khí quấn thân, mắt xanh biếc, mào đỏ như máu
- ~~x00504 **lạn nhục yêu thú** (ro 1136): Hình dáng cổ quái~~ ẩn: cổ thú vô danh ở hồ ốc đảo x00411, cùng yêu đan hắc bạch
- x00508 **Song giác ma vật** (ro 1160): Vảy hình đồng tiền, sừng dê, đuôi xanh
- x00509 **ma vật bốn mắt** (ro 1160): Đỏ máu, tay chân như bạc, đầu tam giác, bốn mắt

## Lô 4-35: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- x00511 **ô giáp thi vương** (ro 1174): Thi giáp đen, thân cứng như kim cương, vũ khí giáo/thương/lang nha bổng
- x00546 **Bán Yêu Nhân** (ro 1231): nửa người nửa yêu
- x00557 **thạch cự nhân khôi lỗi** (ro 1241): người khổng lồ bằng đá cao sáu bảy trượng
- ~~x00558 **Độc Nhãn Cự Nhân** (ro 1244): người khổng lồ một mắt cao mấy trăm trượng~~ ẩn: x00156 Thượng Cổ Cự Nhân, cùng con độc nhãn ở 1245-1247
- ~~x00559 **Cự Nhân** (ro 1247): người khổng lồ một mắt, cầm Thạch Bổng~~ ẩn: x00156 Thượng Cổ Cự Nhân, cùng con độc nhãn ở 1245-1247
- x00560 **Song Diện Cự Nhân** (ro 1247): người khổng lồ hai mặt
- x00572 **cổ thú ngụy trang Thúy trúc** (ro 1268): thú tròn phủ vảy đen, hơn chục nhục tu dài trượng trên lưng, không thấy miệng mũi
- x00576 **Ngọc Cốt Nhân Ma** (ro 1282): ma vật cốt trảo trắng như ngọc, dáng người
- x00578 **ảnh khôi lỗi** (ro 1286): khôi lỗi bóng xám
- ~~x00581 **Bách Mục Cự Nhân** (ro 1295): cự nhân nhiều mắt~~ ẩn: x00158 Thiên Mục Cự Nhân (1295 gọi Bách Mục, gặp ở 1297)
- x00586 **khôi lỗi người đầu rồng** (ro 1300): khôi lỗi màu bạc, mình người đầu rồng
- ~~x00594 **quái thú của Ảnh tộc** (ro 1306): hai đầu rắn thân ếch, bốn mắt đỏ, lưỡi dài~~ ẩn: x00592 song đầu rắn thân ếch (4-04), cùng cảnh 1304-1306
- x00605 **Vô tướng quỷ vương** (ro 1319): quỷ vương cao mười trượng, không mắt, chiến giáp, đôi cốt chùy, âm khí đen
- x00607 **ác quỷ đỏ đậm** (ro 1320): ác quỷ màu đỏ đậm
- x00615 **cổ thú dị tộc** (ro 1332): thú ba đầu hai cánh, đầu rồng đuôi quạ; phi xà cánh điện quang

## Lô 4-36: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (14)

- ~~x00654 **huyết quỷ khôi lỗi** (ro 1392)~~ ẩn: x00082 huyết khôi lỗi
- ~~x00657 **huyền quỷ** (ro 1396): Quỷ vật luyện từ âm khí~~ ẩn: x00176 Âm giáp huyền quỷ
- ~~x00658 **ngân giáp quỷ vương** (ro 1398): Quỷ vương mặc giáp bạc~~ ẩn: chỉ là dự định luyện, chưa thành
- x00661 **Phong Hỏa Thú** (ro 1405): Cổ thú da bạc bóng loáng
- ~~x00662 **Đại Âm Giáp Quỷ Vương** (ro 1410): Tám bóng đen cao mười trượng mặc chiến giáp~~ ẩn: x00676 tám quỷ vương âm giáp
- x00663 **Kinh Không Ma** (ro 1412): Đầu lâu bạc khổng lồ, trán vệt xanh, miệng rộng, tay mọc từ hai tai
- x00665 **kim chúc khôi lỗi** (ro 1413)
- ~~x00666 **Âm giáp Quỷ Vương** (ro 1414): Tám bóng đen mặc giáp~~ ẩn: x00676 tám quỷ vương âm giáp
- x00668 **khô lâu bạch cốt** (ro 1416): Bộ xương trắng, mắt hồng quang
- x00670 **cự nhân ba đầu** (ro 1416): Cự nhân thối rữa ba đầu, dùng thú cốt
- x00671 **cự thi độc nhãn** (ro 1416): Cự thi một mắt lông xanh cầm Lang Nha Bổng
- x00672 **lệ quỷ thống lĩnh** (ro 1416): Lệ quỷ, thả quỷ vụ
- x00673 **huyết hồng khô lâu** (ro 1417): Khô lâu đỏ máu
- x00676 **tám quỷ vương âm giáp** (ro 1419): Quỷ cao lớn giáp đen, sừng cong

## Lô 4-37: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- x00677 **tê ngưu** (ro 1420): Tê giác đỏ như máu, phun quang cầu xanh
- ~~x00680 **quỷ binh tinh nhuệ** (ro 1424): Quỷ binh cao lớn giáp đen~~ ẩn: x00176 Âm giáp huyền quỷ, cùng hắc giáp quỷ binh của Quỷ Bà
- x00681 **khung xương quỷ vật cao vài trượng** (ro 1424): Khung xương cao vài trượng
- x00685 **bảy khôi lỗi kim chúc** (ro 1435): Khôi lỗi kim chúc hình người, trùng, giun, kiến khắp phù văn
- ~~x00686 **tám âm giáp quỷ vương** (ro 1435): Quỷ vương giáp đen, hóa khô lâu~~ ẩn: x00676 tám quỷ vương âm giáp
- ~~x00687 **quỷ binh âm giáp** (ro 1437): quỷ binh cao lớn dị thường, võ trang đao kiếm, mặc âm giáp~~ ẩn: x00176 Âm giáp huyền quỷ, cùng hắc giáp quỷ binh của Quỷ Bà
- x00688 **quỷ vật mình người mặt ngựa** (ro 1437): mình người mặt ngựa, cầm đôi trường đao
- ~~x00689 **tám quỷ vương** (ro 1442): tám quỷ vương hình người dữ tợn đứng quanh mỹ phụ~~ ẩn: x00676 tám quỷ vương âm giáp
- ~~x01259 **quỷ vương (mỹ phụ đầu bạc)** (ro 1443): quỷ vương hình người, nhập thể hóa chiến giáp, âm khí~~ ẩn: x00676 tám quỷ vương âm giáp
- x00707 **Ô Giáp thú** (ro 1480): cự ngưu cao bảy tám trượng, mặc hắc lân giáp, lưng nhiều bành to
- x00713 **quái thú đầu trâu** (ro 1490): thân xanh dài ba bốn trượng, đầu trâu, dùng lôi độn
- x00718 **khôi lỗi thần tượng** (ro 1495)
- x00719 **Khôi lỗi kim giáp (Giáp Nguyên)** (ro 1498)
- x00721 **Bích hổ** (ro 1501): linh thú giống bích hổ vài trượng, hà quang vàng
- x00724 **khôi lỗi quái sư** (ro 1508): sư tử bảy đầu, hồng quang trên thân

## Lô 4-38: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- ~~x00086 **Thiên Ngoại Ma Đầu** (ro 1519): Ma vật tự sinh ma giáp, gần chân linh~~ ẩn: x01255 Thiên Ngoại Ma Đầu (kiếp số)
- ~~x00733 **Ma Yên Điều** (ro 1520): Quái điểu đen, miệng đỏ rực, mắt vàng~~ ẩn: x00189 Ma Yên Điểu
- ~~x00734 **thánh giai ma thú vô danh (ngủ say gần Ma Kim Sơn Mạch)** (ro 1520)~~ ẩn: chỉ nhắc có ma thú thánh giai ngủ say, không tên không tả
- x00735 **kim sắc cự sư** (ro 1526): Sư tử vàng khổng lồ bốn cánh
- x00737 **kim sí cự nhân** (ro 1531): Người khổng lồ cánh vàng
- x00741 **phi mã khôi lỗi** (ro 1542): Ngựa đen một sừng có cánh, bọc chiến giáp
- x00747 **Thiếu chủ (ma thú)** (ro 1552): Thân dưới mãng xà xanh, nửa trên thằn lằn, hai tay một lớn một nhỏ
- x00748 **Cự thủ (ma thú)** (ro 1553): Đầu to chiếm gần hết thân, xám trắng, cao vài tầng lầu
- x00755 **ma thú dạng báo** (ro 1558): Dáng báo
- ~~x00757 **thánh giai ma thú trong hang** (ro 1559)~~ ẩn: chỉ nhắc có ma thú thánh giai ngủ say, không tên không tả
- ~~x00767 **Huyệt linh** (ro 1572): Linh thể hóa Mặc kỳ lân, hắc bào nhân~~ ẩn: x00078 Mặc kỳ lân (huyệt linh hóa kỳ lân)
- x00770 **ma thú chuồn chuồn** (ro 1578): Ma thú to, dáng chuồn chuồn đỏ sẫm
- x00776 **ma thú lợn rừng** (ro 1580): Giống lợn rừng, tai dài
- x00777 **lưu ly tiểu thú** (ro 1580): Tiểu thú thân trong suốt như ngũ sắc lưu ly
- x00778 **ma thú vịt một sừng** (ro 1582): Dáng vịt, một sừng trên đầu

## Lô 4-39: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- x00779 **ma thú hổ** (ro 1582): Dáng hổ
- ~~x00782 **ma thú ngọc lưu ly** (ro 1589): Ma thú thân ngọc lưu ly~~ ẩn: x00777 lưu ly tiểu thú, cùng con ở 1580-1591
- ~~x00786 **ma thú giống heo rừng** (ro 1591): Giống heo rừng~~ ẩn: x00776 ma thú lợn rừng, cùng nhóm ở 1580-1591
- x00791 **Vân thú** (ro 1600): Thú hình mây của Vân tộc
- x00801 **quái thú giống sư tử** (ro 1615): Dáng sư tử
- x00819 **ngưu thú (quái thú hình trâu) của Hắc Nho Tộc** (ro 1629): Hình trâu, giáp xanh, mắt đỏ như máu, mũi phun khói nóng
- x00825 **chín giáp sĩ khôi lỗi** (ro 1652)
- x00833 **thập nhị Vân thành chi vệ khôi lỗi** (ro 1678)
- x00835 **Cự Lang khôi lỗi thú** (ro 1687): Khôi lỗi hình sói, lưng mọc cặp cánh
- x00842 **quái thú đầu trâu thân hổ** (ro 1717): Đầu trâu thân hổ
- x00880 **song đầu cự nhân** (ro 1803): cự nhân hai đầu cao trăm trượng, tóc vàng rối, cầm đại bổng đen
- x00890 **Thạch Ma** (ro 1811): Ma vật da xám trắng như đá, hình người, bốn tay, cao hơn mười trượng
- x00891 **quỷ ảnh** (ro 1811): Bóng mờ vô hình bị hắc khí bao phủ, lướt như gió
- x00894 **Ma sư lam** (ro 1811): Sư màu lam nhạt, đầu có sừng ngắn đen, phun hỏa cầu
- x00897 **Thú khổng lồ xanh dưới đáy biển** (ro 1812): Thú xanh vạn trượng phủ rong biển và đá vụn, mắt đục, miệng khổng lồ

## Lô 4-40: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (14)

- x00900 **Song Đầu Ma Tích** (ro 1813): Thằn lằn hai đầu cỡ trâu nhỏ
- ~~x00908 **Vạn Trượng Ma Kỵ** (ro 1830)~~ ẩn: x00095 Vạn Tượng Ma Kỵ, cùng ma kỵ ở 1830-1831
- x00909 **ma thú tê giác** (ro 1830): Tê giác đen khổng lồ cao hơn trăm trượng, độc giác tối đen trên mũi
- x00913 **kim sắc khôi lỗi** (ro 1841)
- ~~x00914 **ma tê** (ro 1842): Ma thú giống tê giác khổng lồ~~ ẩn: x00909 ma thú tê giác (1842 ghi là loài đã gặp ở 1830)
- x00919 **Ma tộc mắt xanh lục bào** (ro 1842): Ma tộc cao bốn năm trượng, tay sắc nhọn, áo lục bào, mắt xanh trên trán
- x00924 **cự lang cánh điện** (ro 1847): Cự lang có ngân sắc điện hồ bao quanh, cánh điện bạc dài ba bốn trượng
- x00927 **khôi lỗi ngân sắc** (ro 1849)
- x00928 **khôi lỗi kim sắc** (ro 1849)
- x00929 **khôi lỗi lưu ly** (ro 1849)
- x00930 **khôi lỗi trong suốt Hợp Thể** (ro 1850)
- x00932 **Ma tộc huyết sắc bất tử** (ro 1852): Ma tộc thân huyết sắc lờ mờ, phun huyết quang trụ, bất tử hồi phục
- ~~x00956 **tê ngưu ma thú** (ro 1896): Ma thú giống tê ngưu, mắt đỏ, miệng phun quang trụ trắng, siêu cấp ma thú~~ ẩn: x00909 ma thú tê giác, cũng gọi ma tê (1896)
- x00957 **mộc nhân khổng lồ** (ro 1896): Cự nhân gỗ cao hơn mười trượng, tay hóa cự chùy, thân cứng cỏi

## Lô 4-41: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- x00959 **ma vật thân người đầu ngựa** (ro 1897): Thân người đầu ngựa, cao hơn mười trượng, khoác da thú, cầm mộc côn
- x00960 **ma thú hình cọp răng kiếm** (ro 1897): Ma thú màu đen, hình thái giống cọp răng kiếm
- x00969 **thi khôi lỗi** (ro 1926): Khôi lỗi mặt trắng bệch, mắt xanh biếc, mười ngón sắc nhọn, phóng lục quang
- x00975 **khôi lỗi đen mặt xanh nanh vàng** (ro 1930): khôi lỗi toàn thân đen, khắc kim ngân phù trận, mặt xanh nanh vàng, tứ chi dài, mắt huyết quang, sau đầu thêm mặt tím nhạt
- x00982 **Huyễn Khiếu ma phong** (ro 1949): ong ma ở sa mạc
- x00983 **ma thú một sừng có lân phiến** (ro 1952): ma thú đen thui, có lân phiến, đầu mọc một sừng
- x00984 **ma thú yêu lang** (ro 1953): ma thú dạng sói, một màu
- x00985 **Thú Vương** (ro 1953): ma thú đen thui, đầu mọc hai sừng năm màu, trên người đầy cục máu
- x00986 **Ngân Cảnh Thú** (ro 1953): ma thú màu bạc, thân cứng hơn pháp bảo
- x00987 **lục thú** (ro 1953): ma thú biến dị màu bích lục, lông sau lưng dựng bắn lục mang
- ~~x00989 **Hạo Lang Thú Vương** (ro 1955)~~ ẩn: x00985 Thú Vương, cùng con đầu đàn thú triều ở 1953-1955
- x00993 **Ma thú sơn dương hai đầu** (ro 1965): ma thú sơn dương hai đầu hai sừng, phun hồ quang lam
- x01000 **ma thú mặc giáp thú** (ro 1973): ma thú mặc giáp
- x01004 **Kim Hi Thử** (ro 1976): chuột lớn hơn mười trượng, lông ánh vàng
- x01005 **Dạ Yểm Sư** (ro 1976): sư tử ma hai đầu, đen nhánh, cao năm sáu trượng

## Lô 4-42: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- x01007 **cự lang song đầu** (ro 1982): sói lớn hai đầu, phủ giáp đen
- x01009 **bò cạp ma** (ro 1986): bò cạp xanh ngắt lớn một thước, đuôi cong phun độc xanh
- x01013 **Huyễn Khiếu Ma Lang** (ro 1987): Sói ma đi bầy, chạy nhanh như gió trong sa mạc
- ~~x01014 **ma thú Ma Tôn hậu kỳ trong mạch khoáng** (ro 1987): Ma thú to hai mươi trượng, bao lục diễm~~ ẩn: x01016 ma thú đầu lộc, cùng con trong mạch khoáng Bạch gia
- x01016 **ma thú đầu lộc** (ro 1991): Đầu nai, mình trâu, chân sư tử, sừng tím, bao lục diễm
- x01017 **ma linh** (ro 1992): Bạch quang mờ ảo vô hình, mọc đầu mờ trên thi thể
- x01018 **Lục Túc Ma Tích** (ro 1994): Ma tích sáu chân
- x01022 **Sa Ảnh thú** (ro 2002): Ma thú am hiểu ẩn nặc, xuất quỷ nhập thần
- x01030 **cự lang khôi lỗi** (ro 2014): Sói lớn toàn thân xanh biếc, có ban văn sọc vằn
- x01032 **Ngụy Tiên Khôi Lỗi** (ro 2019)
- ~~x01035 **khôi lỗi Thanh Lang** (ro 2032): Khôi lỗi sói xanh cao hơn một trượng, sống động~~ ẩn: x01030 cự lang khôi lỗi, cùng loại khôi lỗi sói xanh của Hàn Lập
- x01052 **Tinh Tượng Thú** (ro 2076): Ma thú trong suốt, thần thông băng lạnh
- x01059 **ba bộ xương cốt** (ro 2096)
- x01078 **giáp sĩ rối** (ro 2147)
- x01096 **Con rối Ma tinh** (ro 2182): Khôi lỗi người cao mấy chục trượng, giáp đen, lưỡi hái trong suốt, lửa đỏ bao thân, mắt tinh thạch đỏ

## Lô 4-43: dáng người (khôi lỗi người, thi, quỷ, cự nhân, tộc) (15)

- ~~x01125 **Ma Tinh Khôi Lỗi** (ro 2212): Khôi lỗi hung hãn, lấy từ Ma Giới~~ ẩn: x01096 Con rối Ma tinh, cùng loại lấy ở Ma giới
- x01126 **quỷ phong** (ro 2213): Ong ma có hình mặt quỷ
- ~~x01148 **Không Ngư Tộc nhân** (ro 2234): nửa người nửa cá~~ ẩn: x01115 Không Ngư (4-45), cùng tộc nửa người nửa cá
- x01162 **Hoàng Tuyền Quỷ Vương** (ro 2268)
- ~~x01163 **khôi lỗi sói** (ro 2272): khôi lỗi hình sói kéo xe~~ ẩn: x01030 cự lang khôi lỗi của Hàn Lập
- x01168 **quỷ đầu** (ro 2282): đầu ma mặt xanh nanh vàng
- x01169 **khôi lỗi cát vàng** (ro 2282): khôi lỗi cát vàng cầm binh khí
- x01173 **khôi lỗi cáo đỏ năm đuôi** (ro 2286): khôi lỗi cáo đỏ năm đuôi, quét đuôi ra màn sáng đỏ thẫm
- x01176 **Cự Nhân băng** (ro 2287): cự nhân màu lam to như núi nhỏ, giáp và vũ khí bằng băng tuyết
- x01184 **khôi lỗi huyết giáp** (ro 2291)
- x01187 **Huyết Sát Thi** (ro 2292): bộ xương khổng lồ buộc xích huyết sắc, hai mắt lửa xanh, phun huyết hà
- x01197 **năm quỷ yêu màu vàng** (ro 2308): tóc tím xõa ngang vai, mặt xanh nanh nhọn, mười ngón sắc, huyết diễm bao quanh, màu vàng
- ~~x01198 **năm quỷ yêu** (ro 2309): tóc tím, mặt xanh nanh nhọn, hóa đầu lâu vàng~~ ẩn: x01197 năm quỷ yêu của Hung Tư Vương
- x01224 **ác quỷ Hợp thể kỳ** (ro 2337): ác quỷ đàn, từ cờ trắng bay ra
- x01244 **ma lang song thủ** (ro 2372): sói hai tay kéo xe đen

## Lô 4-44: dáng riêng (cá, cây, hoa, mực...) (18)

- x00286 **Bích lân ngư yêu** (ro 388): quái ngư lớn 2-3 trượng, vảy xám, đầu dài như rắn, bụng có cặp trảo lớn
- x00326 **Mã Não thú** (ro 502): Sừng dài xoắn ốc trong suốt, lam quang
- x00327 **Thôn Hải Ngư** (ro 503): Cá to bằng ngón tay, không vảy, đầy gai xương bạc
- x00330 **Ô Long** (ro 509): Truyện không tả hình
- x00337 **Ngọa Hổ Sa** (ro 522): Cá mập (suy từ tên), cấp sáu
- x00411 **cổ thú vô danh ở hồ ốc đảo** (ro 799): dài sáu bảy trượng, thân như đống thịt đen nhiều lỗ, một mắt, hắc bạch nhị khí
- x00463 **yêu vật hóa đại thụ** (ro 971): gốc đại thụ có hai mắt xanh biếc, quanh thân lục quang
- x00471 **Mộc Khôi** (ro 980): dáng người đủ đầu tay chân phủ vỏ cây, mắt lục
- x00494 **Bạch Lộ Ngư Yêu** (ro 1090): Cá yêu (truyện không tả)
- x00524 **Hỏa Lang Thú** (ro 1215): lang thú (hỏa lang)
- x00602 **Mộc La Thụ** (ro 1314): cây Mộc Tộc giám thị
- x00609 **man ngư cự thú** (ro 1327): cự thú dạng cá sống dưới hồ lớn
- x00620 **yêu vật nửa người nửa mực** (ro 1338): nửa thân trên nam tử da ngăm, mặt dữ tợn, cầm cốt xoa; nửa dưới là mực
- x00627 **ngư yêu bụng sinh tứ chi** (ro 1341): đầu cá mặt người, bụng sinh tứ chi
- x00638 **hắc cự linh hoa** (ro 1377): hoa đen khổng lồ như núi, ghế bạc giữa tâm hoa
- x00653 **chương ngư** (ro 1392): Bạch tuộc yêu nâu, mắt xanh biếc, xúc tu cao mười trượng
- x00664 **Minh Hà quái ngư** (ro 1413): Cá dài nhỏ như kim châm, hóa tơ bạc
- x00716 **quái ngư một sừng** (ro 1492): quái ngư đen thui một sừng, miệng đầy răng

## Lô 4-45: dáng riêng (cá, cây, hoa, mực...) (18)

- x00793 **cự lang có cánh** (ro 1607): Sói lớn có cánh
- x00795 **bạch tuộc đen đầu người (hải thú tiểu đảo)** (ro 1610): Bạch tuộc đen khổng lồ, đầu người dữ, hai tay cầm thương, nhiều xúc tu
- x00799 **quái kình sáu mắt** (ro 1615): Cá kình khổng lồ, sáu mắt vàng
- x00800 **quỷ thụ** (ro 1615): Cây cao hơn mười trượng, thân có mặt ác quỷ
- ~~x00806 **ngân mục ám thú** (ro 1621): Ám thú ba mắt, mắt thứ ba ánh bạc~~ ẩn: Ngân sắc Tam nhãn ám thú x00197 (ngân mục ám thú, cùng bầy)
- x00812 **quái thú ngựa-cá** (ro 1627): Giống ngựa lai cá, to như núi nhỏ, phun cột nước
- x00827 **ốc sên truy tung** (ro 1659): Ốc sên vỏ sáng long lanh, hai xúc tu, hồng quang khi kích hoạt
- x00871 **ngư yêu** (ro 1791): cá yêu thân hình cực lớn
- x00885 **Lôi Ngưu** (ro 1809): cự ngưu xanh, hoa văn bạc, mắt đỏ
- x00978 **ma thú có cánh giống cá mập** (ro 1945): ma thú có cánh dáng giống cá mập, bay nhanh, phun thanh quang
- x00999 **quái ngư lam mang** (ro 1973): cá xanh nhỏ cỡ ngón cái, không vảy, đầu dài nhọn như đao
- x01028 **Hải thú kéo thuyền (cá voi)** (ro 2012): Hải thú dáng cá voi, kéo cự thuyền đen xanh
- x01050 **Thông linh thánh thụ** (ro 2074): Cây thánh to lớn của Mộc tộc
- x01115 **Không Ngư** (ro 2204): Nửa người nửa cá, bốn tay
- ~~x01135 **Không Ngư Tộc** (ro 2219): nửa người nửa cá~~ ẩn: Không Ngư x01115, cùng tộc
- x01207 **bạch tuộc khổng lồ** (ro 2318): bạch tuộc màu xanh đậm to như núi, nhiều xúc tu
- x01212 **Cổ Thụ Tổ Linh** (ro 2321): tổ linh cổ thụ khổng lồ
- x01243 **kim sắc cự kình** (ro 2371): cá voi vàng dài ngàn trượng

## Lô 4-46: thú bốn chân (15)

- x00239 **Tam vĩ miêu** (ro 127): mèo ba đuôi, râu dài
- x00241 **Cật kim thử** (ro 138): chuột nhỏ màu bạc
- x00245 **Xuyên sơn giáp** (ro 181): thú giống tê tê, vảy giáp
- x00246 **Hỏa lang ba mắt** (ro 188): sói lửa ba mắt
- x00247 **Hỏa diễm thử** (ro 191): chuột lửa
- x00248 **Truy phong thỏ** (ro 191): thỏ chạy nhanh như gió
- x00250 **Băng hỏa lang** (ro 191): sói băng và lửa
- x00251 **Thôi sơn thú** (ro 193): heo rừng cao hơn một trượng, da rám nắng
- x00254 **Chích giác lộc** (ro 195): hươu độc giác đỏ lửa
- x00257 **cự lang đỏ** (ro 197): sói khổng lồ màu đỏ
- x00260 **Song đồng thử** (ro 216): chuột vàng, mắt to ngũ sắc
- x00276 **thú xa quái thú nửa trâu nửa dê** (ro 364): quái thú nửa trâu nửa dê kéo xe
- x00287 **Thiên mục yêu** (ro 390): tròn phồng như nhím biển, mấy chục con ngươi xanh, bắn quang đỏ, tiếng rống như trâu
- x00304 **Xạ Lan Thú** (ro 437): linh thú sừng đỏ tỏa hương an thần
- x00309 **Viêm Linh thú** (ro 447): thú lửa sống trong dung nham

## Lô 4-47: thú bốn chân (16)

- x00310 **Hồng Ly thú** (ro 448): hồ ly đỏ, nhanh nhẹn, khứu giác thính
- x00312 **Ngân quang thử** (ro 452): chuột bạc có sừng bạc, phóng điện
- x00317 **báo ba mắt** (ro 468): báo đốm lớn gấp mấy lần báo thường, mắt thứ ba ở trán
- x00321 **Lôi Kình** (ro 475): Yêu thú lôi thuộc tính; truyện không tả hình
- x00324 **Yếm Não** (ro 498): Nhỏ như mèo con, tai dài như thỏ, mắt xanh lục
- x00331 **Cự hà** (ro 509): Tôm xanh cao ba bốn trượng, sáu mắt, hai càng lớn
- x00336 **Bàn Lê Dẫn** (ro 522): Trứng màu vàng nhỏ; thú cấp năm
- x00338 **Hỏa Hải thú** (ro 522): Thú biển hỏa (suy từ tên)
- ~~x00348 **cực âm thú** (ro 578): Âm thú cường đại; truyện không tả hình~~ ẩn: Âm thú x00124 (cực âm thú là âm thú mạnh)
- ~~x00354 **Yêu hồ** (ro 608): Hồ yêu thú cấp thấp; truyện không tả hình~~ ẩn: thân bạch hồ Ngân Nguyệt chiếm = hình x00037 (hồ 596)
- x00359 **Thiết Tê Thú** (ro 648): Giống thanh ngưu, lưng có lân giáp
- ~~x00364 **Âm minh yêu thú** (ro 663): yêu thú, trong cơ thể sinh Hồn Thạch~~ ẩn: Âm thú x00124 (thú âm minh có Hồn Thạch)
- ~~x00369 **man hoang cự thú** (ro 700): cự thú hoang dã khổng lồ~~ ẩn: cự thú Mộ Lan x00389
- x00373 **Xuyên Sơn Giác Bàn** (ro 715): linh thú màu đen, húc đầu
- x00374 **cự tê chiến thú** (ro 717): giống cự tê khổng lồ rám nắng, một sừng, chiến giáp đen, đạp mây
- ~~x00375 **Cự Tê Thú** (ro 718): cự tê giáp đen, sừng xanh, mắt xanh hóa đỏ~~ ẩn: cự tê chiến thú x00374, cùng con của Nhạc thượng sư

## Lô 4-48: thú bốn chân (16)

- x00387 **song đầu yêu sư** (ro 739): sư hai đầu lông xanh lục, phun tinh phong
- x00389 **hoang dã cự thú** (ro 739): cự thú to như núi nhỏ, mặc chiến giáp
- ~~x00390 **Tứ Đồng Linh Hồ** (ro 739): hồ ly bốn mắt, yêu khu~~ ẩn: yêu khu Ngân Nguyệt dùng = hình x00037 (hồ 596)
- x00410 **phi thử của Tử Linh** (ro 793): phi thử lông bạc
- x00426 **Hỏa Anh thú** (ro 832): yêu thú ấu, trứng rao bán
- ~~x00429 **Thánh thú** (ro 856): thánh thú (chỉ nhắc tên)~~ ẩn: ngưu giao long x00434, chính là Thiên Lan thánh thú (ngưu thủ giao thân, ro 1148)
- x00430 **Thiết Đề Thú** (ro 857): thú cấp thấp, mắt không tròng
- x00432 **Thanh Phong Ngưu** (ro 860): dã ngưu thất cấp đỉnh bậc, to như trái núi nhỏ
- x00437 **Thiết Giác tê** (ro 895): tê giác có linh giác sắt
- x00461 **thạch linh** (ro 970): tượng đá xanh có ký hiệu pháp trận, chứa hồn yêu thú
- x00464 **cự vật** (ro 972): khổng lồ như núi nhỏ, dán cấm phù, xiềng xích đen rỉ máu
- x00484 **Hàn mị** (ro 1052): Thân trong suốt như sữa, mắt đỏ hai bên đầu
- x00485 **Thương bối thanh lang** (ro 1057): Sói lưng xanh (suy từ tên)
- x00503 **Tam Mục Yêu Thú** (ro 1136): Yêu thú ba mắt, mắt chưa sinh hoàn toàn
- ~~x00518 **Lôi Kình Thú** (ro 1200): Thú lôi (truyện không tả)~~ ẩn: Lôi Kình x00321
- ~~x00520 **Thanh sắc Cự lang** (ro 1208): Sói xanh cao hai trượng, sừng đen trên đầu, mang giáp dày~~ ẩn: Toan Lang Thú x00148, cùng đội kỵ sĩ 1208-1209

## Lô 4-49: thú bốn chân (16)

- x00526 **Thanh Lang thú** (ro 1221): lang xanh nhạt, mắt bích lục, răng nanh
- x00530 **Hồng Lang** (ro 1221): lang lông đỏ
- x00531 **Hoàng Lang** (ro 1221): lang lông vàng
- ~~x00532 **Thanh Lang** (ro 1222): lang xanh, biến dị to gấp đôi, mắt xanh biếc~~ ẩn: Thanh Lang thú x00526, cùng thú triều 1221-1222
- x00542 **Chiến thú hình hươu** (ro 1229): chiến thú hình hươu
- x00555 **Phi Lang** (ro 1238): sói có cánh bay, phun phong nhận
- ~~x00568 **Yêu thú Đầu đồng Tay sắt** (ro 1261): yêu thú đầu đồng tay sắt~~ ẩn: chỉ là câu so sánh thân thể Hàn Lập
- x00571 **Ngân Đầu Thú** (ro 1268): cổ thú đầu bạc, chậm chạp, phân liệt thân thể
- x00573 **cự thú trong suốt** (ro 1269): thú trong suốt, mắt ngân sắc, miệng dài mấy trượng răng như băng nhận
- x00622 **hung thú đầu trâu mình sư tử** (ro 1339): đầu trâu thân sư tử, răng sắc, da dày
- x00641 **Bát Diện Thú** (ro 1380)
- x00642 **băng sát yêu vật** (ro 1383): yêu vật cấp thấp ẩn dưới băng đen
- x00643 **hắc tê yêu** (ro 1383): giống trâu, cao vài chục trượng, da cứng, màu đen
- x00667 **Minh Hà chi linh** (ro 1415): Quả cầu thịt không mặt, miệng lớn, 7-8 xúc tu
- ~~x00710 **cự thú phá truyền tống trận** (ro 1485): cự thú khổng lồ từ hải vực khác~~ ẩn: Hải Thú biến dị x00711, cùng con phá truyền tống trận
- x00711 **Hải Thú biến dị** (ro 1486): thú giống cự kình dưới đáy biển

## Lô 4-50: thú bốn chân (16)

- ~~x00714 **Ngân Quang Sa thú** (ro 1491): linh thú truy tung của Ngân Sa cư sĩ~~ ẩn: Ngân quang sa x00712, cùng chủ Ngân Sa cư sĩ
- x00717 **Huyết diễm tôm** (ro 1492): tôm khổng lồ dài hai trăm trượng, màu huyết hồng
- ~~x00725 **báo tử** (ro 1509): báo lân thú, quang mang vàng đen, móng vuốt sắc~~ ẩn: Báo Lân Thú x00003
- x00729 **Hiếu Hình thú** (ro 1513)
- ~~x00740 **Đề Hồ** (ro 1539)~~ ẩn: Đề Hồn Thú x00002
- ~~x00742 **Kỳ lân Chân linh** (ro 1545): Tiểu thú xanh có vảy, hai sừng, răng nanh~~ ẩn: Chân linh Kỳ lân x00191
- x00743 **Kỳ ảnh** (ro 1545): Kỳ lân xanh to cỡ nắm tay, thân hư ảnh
- x00752 **con vẹt huyết hồng** (ro 1558): Vẹt lớn toàn thân huyết hồng
- x00803 **Tam nhãn ám thú** (ro 1617): Ám thú có ba mắt, mắt xám
- ~~x00805 **ngân nhãn ám thú** (ro 1620): Ám thú ba mắt, mắt ánh bạc~~ ẩn: Ngân sắc Tam nhãn ám thú x00197
- x00807 **cự thú hai đầu** (ro 1622): Thú khổng lồ hai đầu, cao hai mươi trượng
- x00808 **cự thú bốn đầu** (ro 1622): Thú khổng lồ bốn đầu, bốn năm chục trượng
- ~~x00809 **Tam mục ám thú** (ro 1624): Thú ba mắt, cự thú, nội đan ngân châu~~ ẩn: Tam nhãn ám thú x00803
- x00832 **quái thú sáu cánh** (ro 1676): Quái thú sáu cánh, đồng tử xanh biếc, bạch quang
- x00838 **Lê Hống** (ro 1697): Thân tuấn mã vảy đỏ, ba đầu: một sừng, hổ đen, sư tử lam
- x00845 **Lam sắc cự lang** (ro 1727): Sói khổng lồ màu lam

## Lô 4-51: thú bốn chân (16)

- ~~x00846 **Lam sắc Phi lang** (ro 1732): Sói bay màu lam~~ ẩn: Lam sắc cự lang x00845, cùng tọa kỵ Lôi Vệ
- x00893 **Sói u âm** (ro 1811): Cự lang thân dài mấy trượng, mắt xanh biếc u quang
- x00912 **quái vật bị phong ấn** (ro 1835)
- x00952 **tử sắc cự sư** (ro 1887): Sư tử lớn màu tím, yêu thú Luyện Hư hậu kỳ
- ~~x00980 **cổ thú Hợp thể kỳ** (ro 1945)~~ ẩn: tên chung, chỉ nhắc xác để lấy máu
- x00992 **Thông Huyền Dược Linh** (ro 1964)
- x01008 **độc giác mã** (ro 1982): ngựa một sừng
- x01020 **Nhiếp Hồn thú** (ro 1999): Thú đi bầy, hút pháp lực
- ~~x01021 **Nhiếp Hồn thú biến dị** (ro 1999): Giống hệt Nhiếp Hồn thú thường, ẩn trong đàn~~ ẩn: Nhiếp Hồn thú x01020, giống hệt nhau
- x01098 **sư tử cổ thú** (ro 2188): Sư tử cổ thú toàn thân cháy rừng rực
- x01149 **thú đầu bò thân ngựa** (ro 2237): đầu bò thân ngựa, đàn đông
- x01159 **Tam Vĩ Mỵ Hồ** (ro 2257): yêu hồ ba đuôi phấn hồng
- x01160 **Hoàng Kim Lôi Sư** (ro 2258): sư tử vàng, lôi tím
- x01179 **Huyết Linh** (ro 2287): đầu lâu đầy máu, phình thành bánh xe khổng lồ, khí đen
- x01205 **hải mã Trấn Hải Cung** (ro 2318): ngựa biển lớn gấp trăm lần thường, nửa người bị vòng ánh vàng khóa
- x01237 **Bình Linh** (ro 2365): bình nhỏ màu vàng nhạt có đôi mắt đen
