---
name: pntt-linh-thu
description: Vẽ linh thú, linh trùng, yêu thú, khôi lỗi cho truyện Phàm Nhân Tu Tiên trên 25 khung dáng user chốt (SVG sinh bằng Python): tra chương gốc, lập phiếu từng con, ghép bộ phận đúng logic hình thể, render rồi soi phóng to. Dùng khi user muốn vẽ thêm linh thú, "vẽ lô/đợt N linh thú", sửa một con đã vẽ, rà soát hình linh thú, hoặc bàn về khung thú.
---

# Vẽ linh thú PNTT

Mọi file ở `design/k7-linh-thu/`:
- `ke-hoach.md`: các bước B1–B9, mục **Phong cách** và **Nguyên tắc dùng khung** (đọc trước khi vẽ; không chép sang đây).
- `danh-sach.md` / `.json`: danh sách theo đợt và dáng, sinh từ `lap_ds.py` (sửa phân loại ở đó).
- `mau-user/khung-roi/NN-*.svg`: 21 khung user vẽ/duyệt; `khung.py`: bảng 25 khung (09 rắn, 10 giao cuộn, 24 tằm, 25 cá vẽ bằng mã: `K.ran(M(...))`, `t.giao_cuon` + `dot1.nhuom`, `K.tam`, `K.ca`).
- `ghep.py`: công cụ ghép: `doc` (lấy khung), `to` (đổi màu fill + stroke), `bo` (bỏ bộ phận theo mốc d), `sau`/`truoc` (chèn quanh một phần tử), `duong` (lấy d để cắt), `cat` (hoa văn cắt theo đường bao), `lua`, `bang` (bảng PNG), `soi` (chụp riêng từng con gấp đôi).
- `dot1.py` (đợt 1, khung cũ), `dot2.py` (đợt 2, 3); `ra-soat-dot2.md`: phiếu và lỗi đã gặp.
- Web: `tools/xuat_linh_thu.py` (bảng `HINH`, cần mốc hiện hình chống lộ truyện).

## Bài học (2026-12-25, user chê "làm rất ẩu")
Bản đầu đợt 2 đổi màu khung rồi dán chi tiết: đầu thứ hai đặt rời sau lưng, lửa/bọt/cánh/mắt bay lơ lửng, vũ khí đứng cạnh tay, đầu hổ mình ưng vẽ thành mèo dán cánh, mô tả chương gốc không đọc (mộc viên thú lông trắng cầm gậy vàng mà vẽ nâu cắm lá). Mọi bước dưới đây để tránh lặp lại.
- `cat()` kẻ lại viền của CẢ đường bao (thân khung 01 gồm cả đuôi mảnh): bộ phận phủ lên (đuôi xù, cánh) phải chèn SAU lớp cat, nếu không viền cũ hiện đè lên.
- Mắt/chi tiết thêm vào đầu: chèn ở cuối nhóm đầu, không chèn trước mõm (mắt khung vẽ sau mõm sẽ đè mất).
- Số chương ở phiếu là read_order, file `data/chapters/NNNN.txt` là seq: tìm file bằng `grep -l "<tên>" data/chapters/*.txt`.

## Kinh nghiệm từ góp ý duyệt đợt 2 (user, 2026-12-25; cả đợt 2, lô 2-1 đến 2-5, đã duyệt)
Đọc hết mục này trước khi vẽ hoặc sửa. Đặc tả và trạng thái duyệt từng con: `duyet-dot2.md`.

### Mẫu đã chốt, dùng lại hàm trong `dot2.py`, không vẽ lại từ đầu
| Nhóm | Hàm | Nét bắt buộc |
|---|---|---|
| Lân | `lan()` (`co_lua=False` là dạng chuẩn) | 2 sừng, 2 răng nhô, ngực sáng có ngấn cong, lông mày, 2 tai nhỏ vểnh ngang, bờm và râu. Bờm khác màu ở má thì mặt trơn, không gai lông. Chân sau khuất tách ra một khoảng nhỏ. Chỉ con hệ hỏa mới có lửa, và khi đó bờm, đuôi, từng chân nhìn thấy đều có lửa; lửa chân nhỏ, chĩa ra ngoài |
| Lang, sói, khuyển | `lang()` | Mõm dài, đầu và cằm gọn, lông gai theo viền mặt xuống cằm, nửa dưới mặt và chóp đuôi cùng màu yếm, mõm không viền, dải sống mũi hẹp không dính mắt |
| Ưng | `dau_ung()` | Mày lá dày xếch, nối gốc mỏ, đè phần trên của mắt; mỏ trên vàng có lỗ mũi, nửa dưới đen; cằm thuôn trơn; mỗi bên ba chóp lông ngang đuôi mày, hất lên |
| Vuốt sắc của chim | `vuot_liem(màu)` | Song thủ vụ đen, Song đầu ưng bạc kim |
| **Hình mẫu rồng** (khung 11), user chốt 2026-12-25 | `rong(màu, móng, may)` | Mặt trán rộng, má vuốt nhọn về cằm (`MAT_RONG`), mắt nhỏ so với mặt (`mat_nho()`, 68% mắt khung gốc), lông mày dáng lửa cùng màu bờm, hất ra ngoài, tách hẳn khỏi mắt (`MAY_RONG`), sừng nhánh, bờm, râu mảnh võng xuống rồi cuộn lên, chân trảo ưng, lông đuôi ngọn lửa hai lọn (lọn chính ngọn ở giữa chùm, lọn phụ thấp hơn). Chỉ dùng cho rồng, không dùng cho giao. Xem hình: Chân Long trong `dot1-2.png` |
| **Dáng giao chung** (khung 10), user chốt 2026-12-25 | `giao_()`; thân rất dài: `cuon_ba()` | Cuộn tròn, một sừng giữa trán, vây má, không bờm, không chân. Tên "giao long" vẫn là giao. Không dùng mẫu cũ hai sừng nhánh, ngọc trán, có tay (user nhắc 2026-12-25); nhiều đầu thì mỗi đầu `dau_giao(b, sung_giua=True)` |
| Chân, móng rồng và giao long (khung 11), user chốt 2026-12-25 | `vuot_giao(s, màu)` | Thay cả bàn chân bằng trảo ưng (ngón và vuốt liềm lớn), không chỉ đổi móng; vuốt móc cùng chiều, gốc sát nhau, mũi chỉ giãn nhẹ, vuốt thấp nhất nằm trên cùng (không bị vuốt giữa che), ba vuốt nhỏ và sát nhau; mặt dưới chân gần phẳng từ thân tới bàn chân, chỉ khấc nhẹ trước gót, khấc lùi về phía thân để gót đủ to (không thắt sâu, cũng không phẳng lì); chân trước chếch về trước, chân sau vuốt xoay ra phía đuôi, mũi cong về phía đuôi (không cắm xuống đất, không lật chiều cong); cẳng chân thon hơn bàn chân; riêng chân sau dùng đúng bộ móng chân trước (không vẽ kiểu móng khác), cẳng, bàn chân và móng cùng lật trên dưới, gót và khấc nằm mặt trên, gốc ba móng chồng lên nhau nhiều, móng dưới cùng nằm lớp ngoài cùng, móng trên cùng nằm trong cùng (giống chân trước), ba móng xếp bậc thang cách đều, móng dưới lùi về phía thân, gốc dồn sát còn mũi vẫn xòe ("sát lại" là sát gốc, không kéo mũi theo); bàn chân nhỏ gọn, đè lên chỉ che gốc móng, để lộ phần lớn móng (khác chân trước, nơi móng đè lên bàn chân), mũi móng xòe nhẹ; nét chân phía xa phải chạy khuất vào sau thân, không để hở |
| Râu rồng (khung 11), user chốt 2026-12-25 | `rau_rong(s, màu)` | Không vẽ râu bằng nét đen mảnh trên bờm (lẫn vào viền bờm): râu có thân sáng màu và viền, mảnh (không to, dày), thuôn hai đầu, đi giữa hai chóp bờm, dáng gần như râu gốc của khung: chếch xuống từ gốc, võng sâu xuống rồi mới cuộn lên, vòng cuộn nằm ngoài mép bờm |
| Mặt người trên thân thú | `nhan_dien()` | Lấy khung mặt của bộ nhân vật (`design/k6-nhan-vat/ve_nhan_vat.py`, hàm `head`, kiểu mắt trong `mat_rieng`): cằm tròn, mắt người có mí. Không tự vẽ cằm nhọn, không dùng mắt tròn của thú |
| **Khôi lỗi**, **vật trên mai quy** (user hướng dẫn 2026-12-25) | xem hai mục riêng bên dưới | Bắt buộc cho mọi con cùng loại, cả khi vẽ mới lẫn khi sửa |
| **Mọi con "thi"** (thi lang, luyện thi, yêu thi, cương thi; user 2026-12-25) | `vet_khau(x, y, k, r, màu)` | Bắt buộc có vết khâu: MỘT đường cong dài + 3 gạch vuông góc, không vẽ hai đường cong kép. User đã chốt: vết NHỎ (dài khoảng 1/5 bề ngang mặt), nằm chéo ở trán bên phải hình, màu tối hơn da; k = .6 trên khung 01, .8–.88 trên `dau_nguoi()`. Đội mũ kín thì đặt trên mũ |
| Hào quang | `quang(s, màu)` | Ôm sát dáng, không phải bầu tròn |

**Sét quấn chân** (user chốt cho Minh Lôi Thú 2026-12-25, kiểu 7; user nói rõ KHÔNG dùng chung cho mọi con hệ lôi): `set_nhanh()` và `SET_CHAN` trong `dot1_lai.py`. Một tia lớn quấn chéo quanh chân, đầu tia thò ra hai bên, rẽ 1–2 nhánh nhỏ liền khối, thêm một sợi mảnh sát bàn chân. Ruột trắng bạc, viền xanh. Đặt thấp, mỗi chân một dáng, chân khuất không có sét. User đã bỏ các kiểu tia nhỏ rời quanh chân (vụn khi thu nhỏ).

**Dáng tia chớp** (bài học Lôi Bằng 2026-12-25): cạnh thẳng, góc gắt không bo tròn (miter), bề dày đều, chỉ nhọn ở hai đầu mút, có đoạn gập ngược ngắn kiểu chữ Z. User đã chê: nhánh đối nhau (chữ thập), nhánh dài bằng thân (binh khí), thân phình có nhánh cong (củ sâm), tia đâm vào thân con vật. Hàm: `ve_tia()`, `dai_tia()`, `TIA_KHOI`, `TIA_MANH` trong `dot2.py`; mẫu đã chốt: `loi_bang()`.

**Con hệ lôi khác:** chưa có mẫu sét chung (user: kiểu 7 không dành cho tất cả). Gặp con hệ lôi thì đưa phương án cho user chọn.

### Bóng đất (user 2026-12-25)
Con lơ lửng (cưỡi mây, khối khói, đám mây, hình bóng không xác định) KHÔNG có bóng đất, và phải nâng cách mặt đất; "cao lên" là tăng khoảng cách với đất, không kéo dài hình. "Bỏ bóng" = xóa bóng. Con đứng đất giữ bóng như cũ.

### Cổ thú: hoa văn cổ để nhận diện (user, 2026-12-25)
Áp cho MỌI con truyện gọi là "cổ thú", vẽ mới hay sửa. Dùng `hoa_van_co.py` (`import hoa_van_co as HV`), không vẽ hoa văn kiểu khác.
- **Hình** (theo ba ảnh mẫu của user): móc xoáy `HV.moc()` đuôi nhọn uốn chữ S, thân dày dần, đầu cuộn xoắn ốc; xoáy ba nhánh `HV.ba_nhanh()`. Hai bên đối xứng thì bọc `HV.doi()`.
- **Màu**: vàng cổ xỉn (`VANG_CO`, `VANG_SANG`; user bảo làm xỉn đi, không dùng vàng tươi bóng), viền nâu mảnh, vệt sáng dọc lưng móc. Ảnh mẫu còn có bản lục, trắng xanh; đổi bằng `f`, `sang`, `vien` khi thân đã vàng.
- **Chỗ đặt**: ưu tiên mũi (cặp ria), chân, và đường viền có sẵn của bộ phận; cánh cũng được. Trán, má, mặt mai: user đã bỏ ở cả Hỏa Thiềm lẫn Thạch Nguyên Quy, đừng đặt lại. Ít và nhỏ, nghiêng xuôi theo chiều bộ phận, không rải đều. Nằm gọn trong bộ phận: không đè mắt, lông mày, viền thân; chi tiết truyện tả (đốm đồng tiền) giữ nguyên. Đốm, ngấn của khung mà truyện không tả thì bỏ để hoa văn rõ.
- **Hỏa Thiềm** (user chỉnh): chỉ bốn chân (mỗi chân một chữ S liền khối `HV.moc_s()`, cỡ nhỏ, nghiêng xuôi theo chiều chân) và một cặp dáng ria mép: đầu cuộn ôm vào lỗ mũi, đuôi vuốt sang hai bên; bỏ ở trán, má.
- **Dải sóng cổ mạ vàng** (user chốt từng bước, mẫu cho mọi đường viền kiểu cổ): `HV.dai_song(duong, x_cuoi, k, so)`. Mỗi sóng là MỘT khối chữ S liền viền (`HV.moc_s()`), hai đầu cuộn, thân cong; nghiêng 30 độ, xếp sát; đầu to đè lên nhưng không che đầu nhỏ; khoảng trống tô kín vàng sẫm, liền khối với đường viền chân, không có nét ngăn. Cỡ sóng vừa bề dày viền, cắt theo hình viền bằng `G.cat()`, không chờm sang bộ phận khác. Đang dùng: viền chân mai Thạch Nguyên Quy (con này còn hoa văn ở mũi như Hỏa Thiềm, không dán ở trán, mai, vây; viền mai đứt một đoạn trống dưới cằm, hai mút bo tròn; chân vòi có vòng vàng khép kín, không hở thành chữ U, `voi(..., vang=True)`).
- Hai cuộn ở mũi đặt sát nhau, chỉ chừa một khe nhỏ. Không thêm trang sức (kiềng cổ đã thử, user bỏ).
- Hoa văn ghép từ hai móc phải làm liền thành một khối, không để nét chồng ở chỗ nối.
- **Con nào là cổ thú**: tìm chữ "cổ thú" trong chương có con đó. Đã áp: Hỏa Thiềm (706, 784), Thạch Nguyên Quy (1688), Cự Tích Dịch (1298, 1300), Hắc Huyết Nghĩ (1328). Seq 1338 định nghĩa cổ thú là thú sinh trưởng ở Linh Giới; chưa áp rộng như vậy, chờ user chốt.

### Khôi lỗi: màu áp dụng cho MỌI khôi lỗi (user 2026-12-25, kèm ảnh mẫu khôi lỗi giáp đồng)
Áp cho mọi khôi lỗi, bất kể dáng thú hay dáng người. Hình mẫu: `quy_khoi_loi()`.
- **Kim loại sỉn**, kiểu vàng đồng xỉn màu. Không dùng kim loại sáng bóng, không dùng kim loại lam. Bảng `DONG`: `sam` nét khớp, `dam` mảng tối, `vua` mảng giữa, `sang` thân và mặt, `vien` viền, nẹp, đế.
- **Điểm nhấn xanh cyan neon** (`NEON`, lõi `NEON_SANG`): hai mắt phát sáng, không con ngươi; chấm nhỏ có quầng (`cham_neon()`) ở khớp, đinh tán, lõi trán hoặc ngực, chân. Chỉ là điểm xuyết, không tô mảng lớn; không đặt chấm ở chỗ bị bộ phận khác che.
- **Chất máy**: đường khớp, tấm ghép, đinh tán; không lông, không nếp da.
- **Aura** (nếu có): xanh nhạt, mép nhòe, `aura_khoi(s, (), (), '#9FEBF2', 1.7)`.
- **Phun quang** (nếu truyện tả): `quang_tru()`, miệng há, chùm sáng PHẢ XUỐNG DƯỚI (`goc=-90`), loang thành vũng sáng trước mặt; không bắn ngang vì che thân. Màu quang theo truyện.
- Truyện tả màu khác (thanh, huyết...): nền vẫn theo vàng đồng sỉn của mẫu, chỉ NGẢ NHẸ theo màu truyện (user 2026-12-25). Bảng có sẵn: `XANH_DONG` (ngả rêu), `HUYET` (ngả đồng đỏ). Mắt: `mat_neon()` cho khung 01, 04; `mat_neon_nguoi()` và `khop_nguoi()` cho dáng người. Khôi lỗi vượn: đầu là vỏ kim loại, bỏ viền lông. Khôi lỗi rắn: `khoi_loi_mang()`, thân ghép đốt.
- Một mục có nhiều dáng (khôi lỗi thú: trâu, rắn): vẽ riêng từng dáng, nhưng HÌNH ĐẠI DIỆN phải gộp đủ các dáng vào một ảnh, từng con nhỏ lại (user 2026-12-25). Mẫu: `khoi_loi_thu_gop()`; khi xuất web, x00012 dùng hàm này.
- Pháp bàn: `phap_ban()` (đĩa đồng, bát giác tám quẻ, linh châu sáng); không vẽ vạch giờ, kim vì trông như đồng hồ. Đĩa quay vào trong: nằm phía trong bàn tay, trước bụng, mặt nghiêng về phía mặt người cầm, có bề dày; tay nắm vành ngoài, không che giữa đĩa. Mẫu: `cu_thu()`.
- Người cầm đao (`dao_dai()`): lưỡi quay ra ngoài, sống đao phía người; bàn tay nắm cán có nét ngón nằm ngang so với đao, quay vào trong (`nguoi(..., nam=16)`). Vũ khí cán dài cũng chĩa ra ngoài, không ngả vào người. Thương, giáo dựng trước người thì đè lên giáp, đầu và lửa, chỉ bàn tay cầm che cán: `nguoi(..., cam_truoc=True)`, mẫu `am_giap()` (user 2026-12-25). Sừng trên trán: chân tròn, nằm hẳn trên mặt trán, không cắt phẳng ở mép đầu. Cánh sau lưng dáng người: hai gốc gần nhau, hơi chếch lên.

### Quy: gai, xúc tu, vật thể trên mai (user 2026-12-25)
**Gai, xúc tu, sừng mọc trên mai.** Hình mẫu: `thach_nguyen()`, `quy_khoi_loi()`.
- Chia hai lớp ĐAN XEN: lớp sau mai và lớp trước mai, góc xen kẽ nhau (mẫu 11 chiếc: 6 trước, 5 sau).
- Lớp sau: gốc ở viền mai, `tren_mai(góc)`, chèn trước `MAI` để mai che gốc. Ở xa nên NGẮN và mảnh hơn lớp trước.
- Lớp trước: gốc nằm trên mặt mai, `mat_mai(góc, lui)`, chèn trước `VIEN_MAI`. Phải hiện CHÂN TRÒN: xúc tu dùng `voi(..., tron=True)`, gai có đế tròn ôm gốc.
- Độ dài chênh nhau vừa phải và KHÔNG ĐỀU; góc và độ dài hai bên lệch nhau chút, không đối xứng cứng. Các chiếc không chạm nhau.

**Vật thể đặt trên mai** (thành, thùng xe, nhà). Hình mẫu: `thanh()` ở Tham Linh và Huyền Vũ, `cu_quy()`.
- Đứng TRƯỚC mai (chèn trước `VIEN_MAI`), thấy trọn chân đế; mép chân hơi cong theo mai.
- Chân đế nằm lọt trong mặt mai. Góc chân chạm đúng viền mai sẽ làm mai trông như bị cắt phẳng; hạ thấp thêm chút là hết. Chừa một khoảng mai phía trên đầu, sát quá trông như đội vương miện.
- Hình đơn giản, đúng loại vật của phim cổ trang, không thêm chi tiết truyện không tả. Thùng xe: mui vòm có nẹp viền, thân hộp có cột góc, cửa hai cánh; bệ ngồi phu xe chỉ là một thanh ngang với hai thanh chống xuống mai.
- Tỉ lệ thành đã chốt: `thanh(..., k=.8, thap=-2.4, chan=-165, rong=1.1)`; tường cao lên thì cổng cao theo.
- Vật phải đủ to so với công dụng trong truyện (thùng xe chứa hơn mười người).

**Mai và thân.**
- Tư thế nhìn thẳng này không thấy cổ: không vẽ mảng cổ, vòng vảy quanh cằm.
- Màu mai tra riêng, không mặc định giống màu da. Da vảy đen thì mai vẫn có thể khác (Huyền Vũ: nâu xám tối, không sáng quá). Mai trong truyện như đá thì tô màu đá.
- Truyện tả rãnh, nứt thì phải vẽ ra: `nut()`, khe gấp khúc thon hai đầu, đan xen, rải không đều.
- Hơi, quang phun từ miệng: hàn khí `han_khi()` phà ngang, mờ; quang trụ phả xuống dưới.

### Lông cứng, gió, hố đen (user góp ý 2026-12-25, `dot_bu.py`, chờ duyệt)
- Lông dựng, lông cứng: mép răng cưa ngắn, liền với thân (`am_thu_bon_mat()`); lông nhện là nét phẩy trên lưng và chân (`tu_la()`). Không vẽ gai nhọn tua tủa.
- Bốn mắt trên một mặt: hai cặp hình hạnh nhân, cặp trên nhỏ hơn và lệch ra ngoài, không xếp chồng sát nhau.
- Gió: luồng thon nhọn hai đầu, cuộn đầu, kèm dải mờ (`liet_phong()`).
- "Giao" thì vẽ cả con giao (`giao_()`), kể cả khi truyện tả nó ở dạng người.

### Màu
- Hệ độc: lông tối (đen, xám), xanh lá hơi neon, mắt dáng mắt rắn.
- Khổng tước, chim đỏ: đỏ hơi cam nhẹ (bảng màu ở `hao_duong()`).
- Lông đen: để xám đen (như `ma_yen()`), nếu không nét viền và nét cánh chìm mất. Giáp cùng tông với lông thì tách sắc: lông trắng tinh, giáp trắng bạc.
- Đổi màu mỏ khung 06/07 (`#E2A448`) sẽ đổi luôn chân; tách riêng khi truyện chỉ tả mỏ.

### Hình
- Cỡ trong ô trên web phải cân nhau (user 2026-12-25: giao to quá, long bé quá): chỉnh ở bảng `CO_WEB` trong `tools/xuat_linh_thu.py`, không sửa hàm vẽ. Con mới dáng cuộn tròn hoặc to bè thường cần 0.84–0.9; con nằm ngang, mảnh thì phóng.
- Sừng nhiều nhánh: một khối liền, vẽ viền mọi nhánh trước rồi tô ruột sau (mẫu `chan_long()` trong `dot1.py`); không dán thêm nhánh lên sừng có sẵn (user chê chắp vá 2026-12-25).
- Lông má, tai, cánh thêm, đuôi: LIỀN với cơ thể. Lông má là một phần của đường viền mặt, không vẽ mảng rời. Tai có gốc khuất sau lông. Không tự bỏ tai.
- Nhiều mắt: tất cả nằm gọn trong mặt, tính cả mắt chính, nhỏ dần lên trên; hai cặp mắt sát nhau thì bỏ lông mày kẹt ở giữa.
- Thứ tự lớp: sừng trên cùng, nét mặt không đè lên sừng.
- Đồ vật trên lưng thú: dáng đơn giản, thấy chân đế, không thêm đồ trang trí truyện không tả (chi tiết ở mục Quy).
- Xa gần: bộ phận lặp (vòi, gai, chân) nằm phía sau phải ngắn và mảnh hơn cái phía trước; chênh vừa phải, độ dài không đều, hai bên không đối xứng cứng. Cái phía trước lộ gốc bo tròn, bám trên mặt thân.
- Hai nét hoặc hai mảng không chồng lên nhau: mảng màu ở chót cánh phải nằm dưới nét lông, mép cong song song với nét.
- Chi tiết lặp (tia, lông, đầu) phải thoáng: không dày dít, không chồng chéo, không xếp hàng đều, không sát mép. Đầu nhọn vẽ bằng mảng thon, không dùng nét đầu tròn.
- Vật ngậm phải thấy rõ đang bị kẹp: một nửa mỏ trước vật, một nửa sau, vật nằm ngoài cổ.
- Tay, vũ khí, giáp phải đọc ra ngay là gì khi nhìn bảng thu nhỏ. Yên cưỡi: chữ U rộng bám viền lưng, bị che một phần cũng được.
- Con truyện tả to thì tăng cỡ nhẹ (bảng `TO`).
- "Óng ánh, lấp lánh": thân giữ một màu phẳng, điểm sao bốn cạnh nhỏ và thưa (`sao4()`, khoảng 8–9 sao), không chuyển sắc, không phủ kín (góp ý giác mãng, phi xà).
- Cánh thêm cho rắn (phi xà): user chọn cánh trong của khung 23 rết (`canh_ret()`), không dùng cánh lông vũ, không tự chế phiến nhọn xòe quạt.
- Hơi lạnh, khói: mờ, màu tự nhiên (trắng sương), không xanh nước biển (`han_khi()`, `aura_khoi()`). Hoa văn tròn không vẽ có nan, trông như bánh xe.

### Khói, hơi thở, aura (user chốt ở lô 2-3)
- Khói mờ, mép nhòe, không kẻ nét đậm trong làn khói (Hỏa Thiềm: ba lần vẽ nét đều bị chê, chốt bản không nét). Khói thay cho mây đặc có viền.
- Con nhìn thẳng thì hơi thở phả thẳng về phía người xem, đối xứng, gốc đúng ở mũi hoặc miệng theo lời user.
- **Aura lửa quanh dáng người** (user chốt ở Tử Mẫu Chân Ma, `tu_mau()`): MỘT ngọn lửa lớn, mờ, mép nhòe, không viền, nằm phía sau người; không rải lưỡi lửa bám theo tóc, tay, chân. Lửa phun hay lửa bọc đầu cũng mờ, không viền (`phun_lua()`, `am_giap()`; ở Âm giáp lửa nằm trước đầu lâu).
- Aura chọn theo hệ: lửa có lưỡi lửa bám mép thân, khói thì nhòe, băng và khôi lỗi là quầng nhạt. Bỏ bớt vật bên cạnh thân thì kiểm lại lưỡi lửa có bị rời thân không.

### Góc nhìn, trùng, cá (user chốt ở lô 2-4)
- **Mặt nhìn thẳng thì thân không nằm ngang**: thân phải chéo, ngắn lại, ngực rộng ở trước, thon nhanh về đuôi ở xa. Hai cánh, hai vây xòe hai bên, đối xứng qua đầu; vây phía gần nằm TRƯỚC bụng, lộ gốc bo tròn, phía xa nằm sau. Mẫu: `phi_hong()`.
- Con nhìn nghiêng: hai sừng gần trùng nhau, chỉ lệch chút. Mẫu: `tich_dich()`.
- Thú bốn chân khung 01 có cánh: cánh mọc từ giữa lưng, xòe hai bên; cánh phải (phía gần) nằm TRƯỚC thân và đuôi, cánh trái sau thân. Mẫu: `xuong_no()` (user 2026-12-25). Góp ý về lớp trước sau thì chỉ đổi lớp, không dời hay đổi dáng.
- Cánh thò ra sau đầu dễ trông như cái tai: phải đủ to. Đuôi cá vẽ đối xứng quanh trục thân đuôi.
- Bọ mở cánh: hai mai phồng sát nhau, cánh trong nhạt màu ở sau, chân ngoài cùng ra sau, ngàm quặp về trước. Mẫu: `tam_sac()`.
- "Màu san hô" là màu, không phải hình dáng san hô. "Răng" của kiến là hai càng ngàm to.
- Tên có thể không phải con vật (ma phong là gió lốc): tra chương trước khi vẽ.
- Hoa văn cổ: Cự Tích Dịch ở mũi và phần dưới hai đùi; Hắc Huyết Nghĩ ba nhánh nhỏ trên cánh, chữ S sát viền hông.

### Góp ý lô 4-01 (user 2026-12-25)
- Ảnh gộp hai con trở lên: đặt so le chéo (một con sau, cao, lệch trái; một con trước, thấp, lệch phải), không xếp hàng ngang.
- Sừng thêm vào đầu giao (sừng trâu...): nhỏ, gần nhau trên trán, thấy chân tròn nằm trước mặt; không thêm tai.
- Nhiều đuôi trên thú: dùng đuôi sói xù `d.duoi_bong()` xoay quanh hông, không vẽ que mảnh.
- Con biển bay (hải long): aura nước, không bóng đất. Cá voi: đuôi nằm ngang liền thân, không dùng đuôi cá đứng của khung 25.
- Đuôi mảnh nhiều chiếc: như xúc tu mảnh cùng mọc từ chót đuôi, chụm lại, chồng lên nhau, ngọn cuộn; không xòe quạt đều, không thẳng như tua rua. Hàm `dot4.thuon()` vẽ dải thuôn.
- Vây cá trên đầu: gốc giữa đầu, nằm phía trước mặt (đè lên đầu).
- **Aura lửa cho MỌI con (thú, trùng, người)**: một ngọn lửa lớn màu nhạt phía sau bao lấy cả thân, mép nhòe, không viền: `dot4.aura_ngon(id, x, y, kx, ky)`. Không dùng `d.aura_lua()` rải từng lưỡi lửa quanh mép (user chê "rất phèn"). Ngọn cao nhất nằm sau đầu (lật kx âm nếu đầu bên trái).
- **Một đuôi tõe thành nhiều sợi** (mẫu `dot4.di_thu_dau_ca()`, user 2026-12-26 sau 5 lần sửa): vẽ khúc đuôi nối + mọi sợi thành MỘT khối bằng `dot4.lien_khoi()` (kẻ viền mọi mảnh trước, nét chỉ stroke không tô ruột, rồi tô ruột mọi mảnh đè lên): chỉ một viền bao ngoài, chỗ tõe không có nét ngăn. Cắt chóp đuôi gốc bằng clipPath; mép khúc nối bám đúng tọa độ mép đuôi gốc (`t.ong`), thu vào nửa độ dày viền để hai viền trùng; vùng clip của khối chồng 1–2 đơn vị qua đường cắt. Các sợi vừa ra khỏi đuôi đã tách rồi chạy gần song song, không bắt chéo, không xòe quạt. Không ghép sợi rời vào đuôi (phủ mảng, giấu gốc sau chóp đều sai).
- **Đuôi xúc tu** (theo ảnh mẫu user, `dot4.di_thu_dau_ca()`): chóp đuôi phình thành núm; xúc tu tỏa nan quạt rộng từ núm, gốc to thuôn tới ngọn nhọn, mỗi sợi đặt tay hướng, độ cong, hướng uốn ngọn; hai lớp màu (sau sẫm xen giữa, trước nhạt đè lên). Không sinh dáng bằng công thức ngẫu nhiên (ra giống nhau hoặc rối); sửa mò hai lần không đạt thì xin ảnh mẫu.
- (Cũ, user chê) Sợi dáng xúc tu (`dot4.sosi()`): một đường cong liền, các sợi cùng chùm uốn cùng nhịp (lệch nhẹ) để không bắt chéo, thuôn dần tới ngọn mảnh, chỉ khoảng 30% cuối cuộn lỏng; không dùng gợn sóng vụn, không cuộn xoắn ốc chiếm nửa sợi (thành móc gậy, dương xỉ).
- Muốn nhiều bộ phận liền khối (sừng nhánh, đuôi tõe, gạc): luôn dùng cách kẻ viền trước, tô ruột sau, không ghép mảnh có viền riêng.
- Nhiều đầu trên thú bốn chân: đầu gắn thẳng vào vai, thấp, không vẽ cổ (user 2026-12-26).

### Bài học lô 4-02 (2026-12-26)
- Phiếu chỉ có dòng DB thì PHẢI mở chương (tìm tên trong `data/chapters/` bằng Python, đọc ±300 ký tự): vòng 1 sai 6/14 con vì vẽ theo DB (xà vệ có lân giáp đen + giáo ngắn + roi móc câu; mào Yêu Quan Xà là nụ sen Thất Hà Liên; Sí Ác là hỏa xà do quang hóa thành; rắn cánh tím là một cặp).
- Trước khi vẽ, đối chiếu tên và chương với `HINH` trong `tools/xuat_linh_thu.py`: cùng con (cùng chương, "thực ra là X", chủ nhân giống nhau) thì đề xuất ẩn TRUNG, không vẽ lại.
- Cánh trên rắn khung 09: `dot4.gan_canh()` đặt gốc cánh trong cổ, chèn sau đuôi trước cổ (`chen_sau_duoi`); không đặt sau khoanh (cánh lơ lửng).
- Mào gà nhìn thẳng: dựng đứng, hẹp, các thùy xếp dọc; không vẽ ngang trán.
- Thân đen trên khung rắn: viền xanh xám để các khoanh không dính thành một khối.

### Góp ý lô 4-03 đến 4-08 (user 2026-12-27)
- Thú nhìn thẳng có cánh lông vũ: hai cánh BẰNG NHAU, đối xứng qua đầu (mẫu `phi_ho()`); không để cánh xa bị đầu che còn một mẩu. Con nằm ngang (`ran_chan()`): cánh xa cùng chiều với cánh gần, lệch ra trước. Cánh trên lưng ngựa phải đủ to.
- Hai đầu trên thân thú, ếch: gắn đầu thẳng vào thân, không vẽ cổ.
- Gió: `bo4.gio_quanh()` dải lụa thon hai đầu lượn quanh thân, nửa xa sau thân, nửa gần trước thân; không dùng luồng cuộn móc `gio()`.
- Rắn vẽ theo khung 09 cuộn; không tự dựng thân uốn sóng. Đàn nhiều con: vẽ hai con so le, không thêm con đang chui đất.
- Râu: `bo4.dai_thon()` thuôn nhọn hai đầu mọc từ mép; không chấm tròn ở gốc. Đồ bưng thì cầm ở tay, không đội đầu (khỉ dâng trà).

### Góp ý lô 4-09 (user 2026-12-27)
- Không tự thêm vật trên lưng, trên mai (bệ, mảng đất): truyện không tả thì bỏ, nhìn như đội mũ.
- Đếm chi: thêm vây, xúc tu, cánh thay chân thì phải bỏ chân của khung; thêm đuôi mới thì bỏ đuôi khung (`M96,-40` ở khung 12). Đuôi to có gốc dày, có vảy, nằm sau chân.
- Mặt nước `nuoc()`: không viền kín (trông như cái thuyền), mép nước cắt qua vành mai hoặc bụng để con vật thật sự ngâm trong nước.
- Tra HẾT chương có con đó, không dừng ở câu tả đầu: Độn Quy Thú câu đầu không nói số đầu, mấy đoạn sau mới ghi "ba cái đầu lâu", "đuôi thô to".

### Góp ý lô 4-13 đến 4-15 (user 2026-12-27)
- Hai đầu nhìn nghiêng: đầu thứ hai chếch nhẹ lên sau đầu thứ nhất, gần đè lên nhau, không vẽ cổ riêng (`than_lan_hai_dau()`).
- Trùng, rắn mảnh: đầu là phần phình của chính đường bao thân, không gắn hình tròn vào ngọn (`toan_tam_trung()`).
- Thú, trùng có đầu người: lấy nguyên đầu từ nhân vật k6 đã vẽ bằng `bo4.dau_k6(tên, x, y, r, toc=..., da=..., phu=...)`, gắn thẳng vào thân, không vẽ cổ dài, không tự vẽ mặt riêng, không thêm tay người (user chốt ở `minh_trung_mat_nguoi()`, kể cả khi truyện tả cổ dài và chân da thịt). Con "khá giống" một con đã duyệt thì dựng trên dáng con đó.

### Côn trùng (lô 4-16 đến 4-20, 2026-12-27, chờ user duyệt)
- Dùng hàm cuối `bo4.py`: `ong_chinh`, `ong_ben`, `muoi`, `sen`, `ngua`, `canh_ve`, `trung_nho` (đàn), `chop` (quầng sáng); Nhân Diện Trùng: `dot4_20._nhan_dien`.
- Lỗi hay gặp: con nhỏ trong đàn bị cánh, râu con chính che; cánh ong nghiêng cao, dễ chạm mép trên; tia sét phải nằm trên thân.

### Gốc bộ phận gắn thêm (user 2026-12-28, chồn bạc 4-28 cánh rời thân)
- Cánh cắm vào VAI (thân), không cắm vào má hay tai (user chỉnh năm lần, chốt 2026-12-29). Thú khung 01 dùng `thu4.canh_vai(cánh, k, góc, x=, y=)` với `canh_vu(màu, viền, CANH_VAI)` hoặc `canh_mang()`: (1) hai cánh là hai nửa gương qua trục thân, cùng cỡ, cùng góc; (2) gốc cánh thuôn lại, vết nối NGẮN, sát cổ, gần thẳng, vát chéo nhẹ ra lưng; (3) cánh xoay nhẹ lên, không dựng đứng áp vào má, đuôi vẫn thấy; (4) cánh phải nằm trên thân; cánh trái dịch vào trong (`nap=16`) để vai trái che một phần gốc cánh, không để gốc chỉ chạm mép vai. Đầu to có lông má thì đặt vết nối thấp hơn (mặc định y=-103), đầu nhỏ y=-110. Không dùng cánh gốc rộng rồi cắt bớt (vết cắt dài, hở viền). Mẫu: `chon_bac()`, tiểu thú mang sí 4-26. Phải phóng to hai gốc cánh để soi.
- Chùm lông ngực của khung 01 (`M-28,-100`): là râu thì phải dính liền cằm, không có râu thì bỏ (`bo_nguc=True` hoặc `G.bo(s, 'M-28,-100')`) (user 2026-12-28). Thay đầu nhỏ hơn đầu khung (chồn, lửng), nhiều đầu hoặc có cánh thì bỏ luôn. Khôi lỗi có cánh: bỏ đinh neon dưới cánh (`kl_than(..., canh=True)`).
- `d.mot_canh` và `canh_thit` có gốc ở (57,-124): đặt bằng `canh_o()`, không tự bù tọa độ.
- Chân dưới bụng: vẽ trước thân để bụng che gốc, không dán đầu phẳng lên bụng.
- Xong lô phải phóng to từng con có cánh, sừng, chân, tay gắn thêm và lần theo gốc xem mọc từ đâu.

### Cách chạy một lô đợt 4 (từ 4-03)
1. Đọc `phieu4/<lô>.md`; thiếu câu tả thì `python3 -B tra.py <ro> 'từ khóa|...'` (số ro, không phải tên file). Mục trùng, tên chung: `an_muc.py`.
2. Viết `dot4_NN.py`, `from bo4 import *`; xem `bo4.py` trước khi tự vẽ bộ phận (đầu giao, rắn, heo, chuột, trâu; cổ nhiều đầu; cánh lông vũ dáng khung 06 `canh_vu`; cánh màng `canh_thit`; thú khung 01 thay đầu `thu`; vượn; rắn có chân; cá voi). Chim: `chim4.py` (`chim`, `phuong`, `cong`, `hac`, `hac_bay`, `dau_chim`, `luong_lua`). Dơi, thú đứng hai chân, đầu thú, bộ xương chim, cánh ngũ sắc, nhiều đầu chim, thú có cánh: `thu4.py` (`doi_bay`, `dung`, `dau_gau/ngua/de/hoan/chon/huou/cu`, `chim_xuong`, `chim_ngu`, `nhieu_dau_chim`, `thu_canh`, `vuon_dau`, `dau_vuon`, `long_xu` lông rủ); lô mới `from thu4 import *` là có hết.
3. `ghep_soi.py <lô> <thư mục>` rồi mở một ảnh, rà từng con: đúng câu gốc, gốc bộ phận liền thân, không chạm mép ô, không khói rời thành cục; sửa rồi soi lại (user 2026-12-26: vẽ xong phải tự rà kỹ và sửa).
4. `audit4.py <lô>` phải "đạt", rồi `chot_lo.py <lô>`: render bảng, ghi kế hoạch và STATUS.
5. `chot_lo.py` và `an_muc.py` cùng ghi `dot4.json`: chạy lần lượt, không song song; tối đa 2-3 Chrome cùng lúc.
6. Hàm dùng chung theo loài: `chim4.py` chim, `thu4.py` vượn gấu, `thu5.py` sói, tê, hồ ly, `thu6.py` cá, bạch tuộc, cây, `thu7.py` người, quỷ, bộ xương, khôi lỗi. `from thu7 import *` có cả các file trước.
5. Thú bốn chân, tôm, thỏ, hồ ly, tê giác: `from thu5 import *` (gồm cả thu4, chim4, bo4). Hoa văn, giáp, yên, vảy lưng dùng `tren_minh()`; đầu thêm chi tiết dùng `trong_dau()`; nhiều đầu sói `soi_nhieu()` (tâm đầu y khoảng -120 đến -178, cằm phải đè lên thân). Đuôi ngắn: `duoi_cut()`.
6. Render: tối đa 2-3 tiến trình Chrome cùng lúc, nhiều hơn sẽ hết giờ và audit4 báo "chạm mép" sai cả lô.

### Trước khi đưa user xem
- Đối chiếu từng màu, từng bộ phận với CÂU GỐC trong chương, không chỉ với docstring hay DB. Câu tả hay nằm ở lần xuất hiện đầu, không phải chương ghi trong phiếu (Ma Yên Điểu: phiếu ghi ch.1559, câu tả ở ch.1520, nên bản đầu vẽ sai mắt và mỏ).
- Phiếu ghi "không có mô tả" thì vẫn quét cả tên gọi chung (cự quy, cự mãng, phi xà) trong `data/chapters/` bằng script Python (grep kèm ngữ cảnh tiếng Việt bị lỗi độ phức tạp): lô 2-3 có 3 con vẽ sai mắt hoặc thiếu bộ phận vì tin phiếu (hỏa mãng, Hỏa Thiềm, cự quy Linh giới).
- Từ Hán Việt phải hiểu đúng: "lợi trảo" là móng sắc, "chỉ sáo" là bao móng, "hỏa hồng" là đỏ lửa.
- Không thêm lửa, quang, chi tiết hệ khi truyện không tả con đó.
- Mở ảnh phóng to VÀ bảng nhỏ. Sửa một chỗ xong nhìn lại cả con: cằm có bị bè, hai đầu có chạm nhau, bộ phận khác có đổi màu theo không.

### Khi user góp ý
- Trước khi sửa, tách góp ý thành: con nào, bộ phận nào, đổi gì (lớp trước sau, vị trí, hướng, cỡ, màu hay dáng). Chỉ đổi đúng loại đó. Chưa rõ con nào hoặc đổi gì thì hỏi một câu, không đoán rồi sửa chồng nhiều vòng (cánh Xương Nô: user chỉ nói sai lớp mà bị đổi cả chỗ lẫn dáng).
- User bảo "đưa về trước" thì trả đúng bản đó, không kèm chỉnh sửa nào khác. Lưu bản sao hàm trước mỗi lần đổi dáng lớn.
- User chốt quy tắc cho một loại (khôi lỗi, thi, cổ thú): rà ngay mọi con cùng loại ở các lô chưa duyệt, sửa trước khi đưa xem.
- User nói sửa một chi tiết thì mọi thứ khác giữ y nguyên, kể cả khoảng cách, cỡ, dáng khói. Muốn đổi thêm để đạt yêu cầu thì hỏi trước (đã bị nhắc: bảo cuộn nhỏ lại mà tự giãn khoảng cách; bảo sửa nét hồng mà đổi cả làn khói).
- Hoa văn, chi tiết khó: tách ra vẽ thử phóng to trên nền phẳng, chốt từng bước với user, xong mới đặt vào con vật. Sửa mù hai lần không đạt thì đưa 2–3 phương án cạnh nhau.
- Chỉ sửa đúng chỗ được nói; phần user bảo "giữ nguyên" thì trả đúng đường nét cũ, không vẽ gần giống.
- "1 chút", "nhẹ" là đổi ít nhưng nhìn ra được. Lông, tia, lửa: hỏi mình ngay về hướng (hất lên hay xuống, ra ngoài hay vào trong), cỡ, độ cao, vì user thường phải sửa mấy điểm này.
- User gửi ảnh mẫu: phóng to ảnh, liệt kê nét đặc trưng rồi mới vẽ; giữ màu theo truyện.
- Được chốt thì tách thành hàm dùng lại, ghi `duyet-dot2.md`, bảng mẫu ở trên và memory. "Để tạm" thì ghi rõ là tạm.

## Con nào được vẽ (user chốt 2026-12-25)
Xem "Phạm vi mục linh thú" trong `ke-hoach.md`. Tóm tắt: nhân vật đã có hình, hình thái phép, tên chung, động vật thường thì ẩn, không vẽ; truyện không tả hình vẫn vẽ theo suy luận từ tên, mô tả, nơi sống; chủng tộc vẽ một hình đại diện; chỉ khi không suy ra được gì mới dùng hình bóng không xác định.

## Quy trình

### 1. Tra chương gốc
```
python3 .claude/skills/pntt-linh-thu/phieu_thu.py "Thiên Hổ Thú" x00163
python3 .claude/skills/pntt-linh-thu/phieu_thu.py --dot 2 > <scratchpad>/mota.md
```
Đọc HẾT phần A (câu tả đã trích) và C (trích chương). Mô tả DB một dòng thường thiếu hoặc lệch (Hàn Thủy Tê: "tám đầu" là tám con kéo thuyền, không phải tám đầu). Thiếu thì mở `data/chapters/NNNN.txt` quanh `first_ro`. Tên gọi cũng là mô tả: "Tê" = tê giác, "Điệp Vĩ" = đuôi bướm, "Nhân diện" = mặt người.

### 2. Lập phiếu (bảng trong `ra-soat-*.md` hoặc kế hoạch lô)
Mỗi con một dòng:
1. **Chương gốc**: câu tả kèm số ro.
2. **Khung**: số khung; có đổi đầu không (đầu hổ, đầu báo, đầu vượn, đầu sói...).
3. **Bộ phận và chỗ mọc**: số đầu, cổ, đuôi, cánh, chân, tay; mọc ra từ đâu.
4. **Màu**: thân, bụng, đậm, mắt; nêu cái nào tự chọn vì truyện không tả.
5. **Hiệu ứng**: lửa, băng, sét, hào quang; bám vào đâu.
6. **Tự thêm**: chỉ thứ trung tính (yên cưỡi cho tọa kỵ); không bịa phép, lửa, vật quỷ dị.

### 3. Ghép trên khung (logic hình thể)
- **Mọi bộ phận thêm phải MỌC từ thân**: cổ nối ngực/vai, cánh nối lưng, đuôi nối hông, tai nối đầu, sừng mọc từ trán. Hai đầu = hai cổ tách từ ngực; chín đầu = chín cổ xòe quạt. Không đặt đầu, cánh, mắt rời.
- **Hoa văn** (vảy, vằn, đốm, đá, nếp da) vẽ bằng `cat(id, duong(khung, mốc), ...)` để nằm gọn trong đường bao thân/đầu. Mỗi con một id clip riêng.
- **Hiệu ứng bám thân**: lửa là bờm, chóp đuôi, lưỡi lửa mọc từ lưng; hào quang là mảng sau lưng ôm hình. Không chấm lửa, bọt, tia lơ lửng cách thân.
- **Vật cầm** chèn sau bàn tay (lớp dưới) để bàn tay che như đang nắm; trục đi qua tâm bàn tay.
- **Đổi đầu**: bỏ đầu khung, đặt đầu mới đúng tâm đầu khung, cỡ đủ che chỗ nối cổ.
- **Đổi màu** bằng `to()` cả fill lẫn stroke; kiểm hết màu của khung (tay vượn vẽ bằng stroke, bụng vượn `#757983`, tóc `#6B6F79`).
- Giữ bộ nét: viền `#2A2E33` 3,6–4, mảng phẳng, không đánh sáng, đổ bóng.

### Điểm neo khung (toạ độ trong phần `doc()`, gốc giữa chân)
| Khung | Đầu | Điểm khác | Màu khung |
|---|---|---|---|
| 01 thú đứng | nhóm thân `translate(-30,0)`; đầu = `<g transform="translate(0,-6)">` tới hết, tâm (0,-167) trong nhóm thân; viền đầu `M0,-232 C46`; tai `M34,-222`/`M50,-224`; mõm ellipse cy -126; mắt cy -164; mày `M20,-184`; mũi `M-9,-141`; miệng `M0,-131`; nanh `M9,-117`; ria cy -128/-124; hình thoi trán `M-11,-232` | thân `M-40,-128` (gồm cả chân); chóp đuôi (142,-250); lưng từ (48,-140) lên (118,-168) | F0B72F thân · B9822A chân xa · FFE08A ngực, mõm · D3DBE6 mắt · 2B2729 tai trong, mày, mũi |
| 04 vượn đứng | đầu = `<g transform="translate(0,-66) scale(.86)">` tới hết, tâm ~(0,-212) | bàn tay phải (88,-50), trái (-88,-50); tay là nét stroke từ (58,-150) | 53565F lông · B3A299 da · CDBDB3 mõm · 757983 bụng · 6B6F79 tóc trong · 7FD26A mắt |
| 06 chim xòe, 07 chim đậu | đầu = `<g transform="translate(0,-246) rotate(-32)">` tới hết (mào, đầu, mắt, mỏ), tâm (0,-210), rộng ±62 | cánh 06 nối thân từ (30,-140); chân là stroke E2A448 | A9BBCD lông · 6F849B đuôi · EDF2F7 bụng · E0A63A mắt · E2A448 mỏ, chân |
| 05 chim lửa | | | FAFCFE · BCC7D4 · E3E9F0 · 8FA9C9 · 7E8C9E |
| 08 khổng tước | | | EBBB45 cánh · 3FA088 · 2E86AB thân · 1C5575 · F0A92B |
| 11 rồng bay | | | EFE3C2 bụng · 4F7DAE thân · 3E6893 · F0C24A, E2B24A bờm · D5DAE3 mây |
| 12 rùa | | | 8DAF8C thân · 587A5E mai · 7C9A78 vảy mai · D9E6C6 viền mai · E3B23C mắt |
| 13 cóc | | | D23A28 thân · A32619 · F6A53C đốm · F0805A bụng · 54C779 mắt |
| 14 thằn lằn | | | 3F5732 · 66864A · DCE3B0 bụng · F0B83A mắt |
| 15 nhện | | | FAFAF8 · 35B377 mắt · DEE0E3 |
| 16 cua, 17 bọ cạp | | | D9B563 thân · 94702F đậm · F6E7B8 · C9503A mắt |
| 18 bọ cánh cứng | | | F4F6FA · B9822A · F3D06A · D8392F mắt |
| 19 kiến | | | C65D33 thân · 7D321B chân · F3CB97 bụng · F0A92B mắt |
| 20 ong | | | EDB52F · 3D3430 sọc · EAF4F8 cánh · C9503A mắt |
| 21 ngài | | | F6E7B8 · D9B563 · 94702F · C9503A |
| 22 bọ ngựa | | | 466F2A · 7FAA45 · DAE6A6 · F0A92B mắt |
| 23 rết | | | FBFDFF · E4F5FC · 9AD3EA · 2F7FC4 |

Ô trống: chưa dò, dò bằng cách in cây phần tử của khung (xem phần tử nào là đầu) rồi bổ sung bảng này.

### 4. Render và soi
```
python3 -B design/k7-linh-thu/dot2.py <lô>          # bảng dot2-<lô>.png
```
Chụp riêng từng con gấp đôi: `python3 -B dot2.py soi <scratchpad>/soi <lô> [số thứ tự...]` (chạy trong `design/k7-linh-thu`), rồi mở TỪNG ảnh bằng Read. Không báo xong khi mới nhìn bảng thu nhỏ. Với mỗi con kiểm:
- [ ] Đọc lại phiếu: đủ mọi chi tiết truyện tả (số đầu, đuôi, cánh, màu, vật cầm)?
- [ ] Mỗi bộ phận thêm có chỗ nối với thân? Che chỗ nối mà vẫn thấy khe hoặc viền thừa?
- [ ] Không có gì lơ lửng cách thân (lửa, bọt, mắt, tia, khói)?
- [ ] Hoa văn không tràn ra ngoài đường bao, không đè mắt, mặt?
- [ ] Vật cầm nằm trong tay?
- [ ] Màu khung cũ không sót (tay, bụng, chân stroke)?
- [ ] Con "thi" có vết khâu `vet_khau()` chưa?
- [ ] Khôi lỗi: nền vàng đồng sỉn, mắt và khớp neon cyan, màu truyện chỉ ngả nhẹ?
- [ ] Vũ khí chĩa ra ngoài, lưỡi đao ra ngoài, nét ngón tay ngang cán và quay vào trong?
- [ ] Lớp trước sau đúng chỗ mọc (cánh từ giữa lưng thì cánh gần che thân và đuôi)?
- [ ] Lửa mờ, không viền; aura là một ngọn lớn sau người?
- [ ] Xúc tu cuộn đầu, không giống lưỡi dài; đồ vật cổ không giống vật hiện đại (đồng hồ, bánh xe)?
- [ ] Đúng mẫu đã chốt nếu là lân, lang, ưng, mặt người? Không nét, mảng nào chồng lên nhau?
- [ ] Che tên vẫn đoán được loài; đặt cạnh con cùng khung không lẫn?
- [ ] Tự hỏi: con vật thật/đúng truyện có vậy không?

### 5. Commit, gửi user
- KHÔNG tự commit, push (user nhắc 2026-12-26). Ngoại lệ (user 2026-12-27): chạy nốt đợt 4 và audit thì hết mỗi đợt tự ghi log, commit; push, deploy vẫn hỏi.
- Trước khi chốt lô chạy `.venv/bin/python -B audit4.py 4-NN` (trong ngoặc kép ở docstring chỉ để câu trích nguyên văn).
- Gửi đường dẫn PNG, nêu chi tiết tự thêm, con thiếu mô tả (cần ảnh phim), chỗ phân vân.
- Góp ý một con: chỉ sửa con đó. Thử phương án: file riêng, không ghi đè bản chốt.
- Ghi lỗi mới gặp vào mục "Bài học" ở trên nếu là lỗi kiểu mới.

## Giới hạn hiện tại
- Khung dáng người (quỷ thi, khôi lỗi người, cự nhân): dùng `nguoi()`, `dau_nguoi()` trong `dot2.py`, mặt theo khung nhân vật k6; user đã duyệt cả lô 2-5 vẽ bằng khung này (2026-12-25).
- `tools/xuat_linh_thu.py` chạy bằng `.venv/bin/python` (đã có Pillow). Chạy xong xem `git status`: hình ngoài phạm vi bị đổi theo thì trả lại bản cũ, hỏi user trước (Mặc Giao, Chân Long, Thiên Long đang như vậy).

### Góp ý duyệt cả đợt 4 (user 2026-12-29)
- Cá voi, cá lớn, cá mập: dùng mẫu cự kình nét user vẽ, `to_cu_kinh.kinh()` (đặt chi tiết bằng `tai()`, `vay_lung()`, `ham_rang()`), không dùng `ca_voi`/`ca25`.
- Mọi loài ong: dùng mẫu đàn ong đỏ khung 20, `bo4.ong_mau()`, đổi màu và thêm chi tiết; không dùng ong nhìn nghiêng `ong_ben`.
- Đầu nhân vật gắn lên thú, trùng: `dau_k6(..., manh=True)` để nét co theo đầu, không đậm hơn thân.
- Nhiều đầu: kéo sát nhau, lún xuống thân; đầu, chân, tay không được hở khỏi thân.
- Bóng đất nằm ngoài viền sáng web (`ruot()` trong `tools/xuat_linh_thu.py` tự tách).
- Duyệt cả đợt: `duyet_html.py` -> `duyet-dot4.html`; không góp ý = đã duyệt; góp ý ghi `duyet-gop-y.json`.
