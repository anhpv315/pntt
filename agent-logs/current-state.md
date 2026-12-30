# Current State

<!-- STATUS:BEGIN -->
project: pntt
updated: 2026-12-30
branch: web-wiki
task: Vật phẩm K8: vẽ bảo vật theo hạng phổ biến, user duyệt từng vòng
state: PAUSED
stopped_at: Hạng E: chốt xong 18 câu hỏi (G-159), gộp 50 nhóm vật trùng (G-158); còn 968 món khung phụ chưa duyệt hẳn
next: Xuất hình vật phẩm K8 lên web (bước 7); DB đã gộp nhưng web chưa cập nhật
blocker: -
changelog: agent-logs/changelogs/2026-12-30-ve-bao-vat-hang-a-b-c.md
<!-- STATUS:END -->

### ✅ 2026-12-30 — Chốt câu hỏi hạng E và gộp vật trùng
- Gộp 50 nhóm (60 mục) trong data/pntt.db, mã K8-10…K8-59 ở data/audit/curate.json; id cũ chuyển hướng qua ent_redirects.json.
- Hạng E còn 3.122 mục: 2.864 có hình, 134 bóng vật, 124 không vẽ. Trang lướt tự ẩn id đã gộp.
- Khi xuất lên web: bỏ qua id có trong ent_redirects.json; cột khung có thể ghi nhiều khung dạng 30+50+07+09.

### 🚧 2026-12-30 — Bảo vật hạng E: vẽ và audit đủ 3.182 món
- Khai báo: design/k8-vat-pham/hang-e/khai/NN.tsv (27 lô), quy ước ở hang-e/huong-dan.md, kết quả audit ở hang-e/audit/NN.md. Sửa một món = sửa một dòng tsv, rồi `python3 hang_e.py kiem`.
- Trang lướt: cd design/k8-vat-pham && python3 luot_e.py 8765; góp ý lưu ở gop-y-hang-e.json. Sửa tsv thì tải lại trang là thấy; sửa mã Python thì chạy lại server.
- User "tạm vậy đi" (chấp nhận tạm); 18 câu hỏi và khung phụ còn mở ở G-159. `hang-e/phieu/` và `soi/` không commit, dựng lại phiếu bằng `hang-e/lap_phieu.py` trước khi chạy `kiem`.
- Góp ý vòng 17: khung phụ vẽ lại vật đã có hình duyệt. Đã trả về hình hạng A-D, xóa 10 khung phụ thừa; trang lướt có mục xem theo khung (/khung/K).
- Đã bỏ 9 dòng trùng (mục đã gộp trong DB) khỏi hang_c2, hang_c3, hang_d1, hang_d2 theo góp ý vòng 16; bản cũ ở vong-16/.

### 🚧 2026-12-30 — Bảo vật hạng D: vẽ 197 món
- hang_d1.py (67), hang_d2.py (57), hang_d3.py (73); 13 mục không vẽ ở hang_d3.BO; 3 khôi lỗi thuộc K7.
- Vòng 16: mã 812-1008 hạng D, 307.1-307.3 màu thuyền, 5 món hạng C đã sửa. Góp ý vòng 15 giữ ở vong-15/.

### 🚧 2026-12-30 — Bảo vật hạng C: vẽ đủ 111 món
- hang_c2.py (36 món), hang_c3.py (52 món); nguồn từng món ở cột mô tả của DS, SL = suy luận.
- Trang lướt: khung_chon.LUOT = True, chon_server.py hiện lưới gọn; mã 724-811, thuyền 307.1-307.3.
- Góp ý và mã nguồn vòng 14 giữ ở design/k8-vat-pham/vong-14/.

### 🚧 2026-12-30 — Vẽ bảo vật K8 hạng A, B, C (vòng 1-14)
- Trang duyệt: cd design/k8-vat-pham && python3 chon_server.py 8765; user nhắn "xong" thì đọc chon-khung.json.
- Mã món vòng 14: 307, 602, 610, 612, 619, 620, 621 (sửa lại, 3 mẫu) và 701-723 (hang_c1.py).
- Hạng C còn: lô 2 trên khung 25-33, rồi nhóm khung mới (dịch, đan, khoáng, quả, lửa, ngọc giản, phù); 3 khôi lỗi thuộc K7.
- Chưa đưa hình vật phẩm nào lên web; hạng E dùng hình khung chung là đề xuất, user chưa trả lời.

### ✅ 2026-12-30 — Bảo vật Hàn Lập và hoa văn cổ
- 8 món ở mau_han_lap.py; hoa văn ở van_may.py, hoa_la_song.py (design/k8-vat-pham).
- User đã duyệt bộ 8 món sau nhiều vòng sửa; chữ vàng trên Trảm Linh Kiếm chưa được xác nhận riêng.
- Chưa đưa hình vật phẩm nào lên web.

### ✅ 2026-12-30 — Khung bảo vật K8: user duyệt 33 khung
- - design/k8-vat-pham/khung_vat.py; quy tắc mảng tối ghi ở đầu file.
- - Còn hỏi user: mô tả chương gốc thắng chủ nhân; vật đổi chủ thì hình theo mốc chương.

### 🚧 2026-12-30 — Khung bảo vật K8: chốt ấn nghê
- - Ấn dùng đầu Lân (k7) trên thân liền đế; lô đỉnh 1B, đèn sen một lớp, cung tên một hình; chuyên tách riêng.

### 🚧 2026-12-29 — Khung bảo vật K8
- - design/k8-vat-pham/khung_vat.py: 33 khung (khung.png); chạy python3 khung_vat.py trong thư mục đó.
- - Đợt 1 bù ngoại hình: vũ khí/trang bị nhắc ≥ 3 lô, 30 thiếu + 44 mô tả mỏng; chưa chạy.
- - Chưa làm khung: đan dược, linh dược, ngọc giản, lệnh bài, phù, túi, ngọc bội; 15 Vòng/trạc giữ tạm.
- - web/ và design/k6-nhan-vat/ còn thay đổi chưa commit của phiên khác.

### ✅ 2026-12-29 — 2026-12-29 — Rà soát nội dung: chốt phiên
- Đóng phần lớn gap nội dung; Côn Bằng giữ song song x00042 và c00280; G-072 còn 920 nhãn low (hiện '?').
- Tiêu chí: có linh trí, sống theo tộc, tu luyện = nhân vật; danh tính suy luận không gộp.
- Phiên sau: vật phẩm (G-067, G-076, G-077). Dựng lại DB nhớ chạy data/audit/ra-soat/dong-gap.sql và tools/pha2_bu_lo.py --write.
- web/ và design/k6-nhan-vat/ có thay đổi chưa commit của phiên khác.

### ✅ 2026-12-29 — Bù dữ liệu nội dung
- B14 D2 97/97, D4 954/954; ngoại hình sinh vật qua curate.json looks_add; G-124 chờ user chốt; chưa deploy.

### ✅ 2026-12-29 — Linh thú đợt 4: duyệt và deploy
- 4 vòng góp ý (67 + 22 + 4 + 1 mục) đã sửa, user duyệt; deploy code (--no-db, DB máy và web giống nhau, 562 mục ẩn). G-147/148/149 đóng.
- Mẫu vẽ chốt thêm: cá voi (to_cu_kinh.kinh), ong (bo4.ong_mau), thú tám chân (dot4_25.bat_tuc); quy tắc ở SKILL.md pntt-linh-thu.

### ✅ 2026-12-28 — Linh thú đợt 4: vẽ đủ 51/51 lô (593 con), audit xong, đã xuất 721 hình vào web/ (chưa deploy)
- Công cụ: phieu4/, tra.py, bo4.py, an_muc.py, ghep_soi.py, chot_lo.py (cách dùng ở SKILL.md pntt-linh-thu)
- Thứ tự A bọ, B chim, C vượn gấu, D thú, E dáng riêng, F dáng người; chạy liền không dừng duyệt, hết đợt tự log và commit; xong 51 lô thì audit (ke-hoach-audit.md), push và deploy hỏi user
- Việc chờ user: G-147, G-148, G-149; deploy

### ✅ 2026-12-26 — Lô 4-02 linh thú hoàn tất
- 9 con trong dot4.py (LO['4-02']); ẩn 5 trùng hình/tên chung (G-146)
- Bài học ghi SKILL.md: mở chương khi phiếu chỉ có DB, đối chiếu HINH, gan_canh, mào dọc

### ✅ 2026-12-26 — Lô 4-01 linh thú hoàn tất
- dot4.py: cu_kinh_mau, di_thu_mau bọc to_cu_kinh.py, to_di_thu.py
- Trấn tông tam thú x00385 để sau (G-145)

### 🚧 2026-12-26 — Lô 4-01: dị thú đầu cá + cự kình tô trên SVG user (chưa commit)
- to_di_thu.py: tô mau-user/rong_ran_net_den.svg -> di-thu-dau-ca-mau.svg/png; đã chốt đường bụng đuôi (A,B,C), xóa 2 gai cuối, vẽ lại 2 gai nhỏ dần
- to_cu_kinh.py: tô mau-user/ky_lan_bien_net_den.svg -> cu-kinh-mau.svg/png, mặt cự kình cũ thay mặt dễ thương, xúc tu phải bịt đầu hở
- Bài học: nhờ user gửi SVG/ảnh mẫu sớm; giữ nét đen user; user nói 'đúng rồi' thì dừng; đo tâm nét đen trước khi đặt điểm

### 🚧 2026-12-26 — Đợt 4 linh thú: lô 4-01 rồng (để tạm, chưa commit vòng sửa cuối)
- design/k7-linh-thu/dot4.py -> dot4-4-01.png; phiếu và phân vân ở duyet-dot4-01.md
- Đã commit tới 6485e9b; các vòng sau (đuôi dị thú theo ảnh mẫu, mép bụng cự kình) CHƯA commit: user dặn không tự commit/push
- User duyệt phần lớn; để tạm: đuôi dị thú đầu cá (chóp đuôi thuôn, 9 xúc tu mảnh xòe ngôi sao, thân cong một chiều + móc ngọn ngược), mép bụng cự kình (uốn ngược dưới cằm)
- Trấn tông tam thú (x00385) để sau, chờ song đầu yêu sư (4-48) và bọ cạp đỏ (4-11)
- Bài học đã ghi vào SKILL.md pntt-linh-thu (aura lửa một ngọn lớn, liền khối kẻ viền trước tô sau, đuôi xúc tu, gộp so le chéo)
- Mẫu mới chờ chốt: đầu rồng mẫu trên thân khung 01 (dau_rong, thu_dau_rong), dải thuôn thuon()

### ✅ 2026-12-25 — Lọc đợt 4 linh thú (G-143)
- design/k7-linh-thu/loc4_goi.py: đóng gói (dò đoạn trích theo cụm hai chữ khi tên do máy đặt), --gop áp sua-tay.json -> loc4/ket-qua.md
- 25 worker Sonnet; lượt đầu sơ sài (không mở chương, lý do chung) đã bỏ, chạy lại với prompt chặt hơn (loc4/prompt.md)
- Kết quả: vẽ 758, ẩn 241; user chốt khôi lỗi hình người vẽ, nhân vật có hình thì ẩn
- Cột hinh trong kq-*.json là nét tả hình rút từ đoạn trích, dùng khi vẽ đợt 4

### ✅ 2026-12-25 — Mặc Giao thân trắng và deploy (phương án A)
- dot2.mac_giao_trang() theo chương 203; x00014.svg; G-129 đóng sau deploy
- Máy Mac: DB cũ để ở data/pntt.db.mac-1223; DB máy chủ trước khi sửa: data/pntt.db.server-1225; áp curate hidden (150 -> 157), 5 lệnh curate khác không đổi
- Deploy từ Mac cần PNTT_KEY=~/.ssh/thuyengiay_ed25519, shim sha256sum (shasum -a 256) và google-chrome cho xuat_linh_thu.py (G-144)

### 🚧 2026-12-25 — Xếp lại mục linh thú theo luật mới của user
- Đã ẩn thêm 45 mục khỏi danh sách linh thú trong DB tại máy (23 nhân vật đã có hình, 14 hình thái phép, 8 tên chung); còn hiện 1.138 mục. DB trên máy chủ chưa đổi
- Đã vẽ 19 mục bù và hình bóng không xác định: `design/k7-linh-thu/dot_bu.py` -> dot-bu-1.png, dot-bu-2.png; câu gốc và chi tiết tự chọn ghi ở docstring từng hàm; user đã duyệt
- 2026-12-25: xuất thêm 83 hình (64 con đợt 2, 3 và 19 mục bù) vào web tại máy, tổng 129; mốc hiện hình đặt theo số chương ghi ở docstring (`DOT_SAU` trong `tools/xuat_linh_thu.py`), chưa đối chiếu lại từng chương; chưa push, deploy
- Còn: hình bóng không xác định gắn vào web cùng đợt 4 (chưa mục nào dùng), đọc chương lọc đợt 4 (B9, `loc-dot4.md`)

### ✅ 2026-12-25 — Vẽ lại 5 con linh thú đợt 1
- design/k7-linh-thu/dot1_lai.py -> dot1-lai.png; user duyệt cả 5 con (duyet-dot1-lai.md), đã xuất vào web/static/linhthu, chưa deploy
- Mặc Giao, Chân Long, Thiên Long có bản vẽ mới nhưng web giữ bản cũ, chờ user quyết

### 🚧 2026-12-25 — Duyệt từng con linh thú đợt 2
- Đặc tả và trạng thái duyệt từng con: design/k7-linh-thu/duyet-dot2.md (64 con)
- Mẫu user đã chốt, có hàm trong dot2.py: lan(), lang(), dau_ung(); kinh nghiệm góp ý ghi trong SKILL.md pntt-linh-thu và memory
- Lôi Bằng điểu: sét chốt lại 2026-12-25 (tia khối trộn tia mảnh có nhánh)
- Đợt 2 đã duyệt đủ 64 con (lô 2-1 đến 2-5)
- Hoa văn cổ thú: hoa_van_co.py, đã áp 4 con, user đã duyệt cả 4
- Chờ user chốt: màu và số móng Thiên Long; Hỏa Thiềm đợt 1 trên web có thay bằng hình mới không; hoa văn cổ chỉ cho con gọi đích danh "cổ thú" hay mọi thú Linh Giới; sửa DB x00186 ma phong thành gió, tách đàn trùng 1579–1581 (G-138); sửa DB x00114 thành Kim Bối Yêu Lang (lộ tên sớm: xuất hiện 336, gọi tên 340); hai chân dài của cự linh hoa (seq 1377, hình không vẽ)
- Chưa xuất web (G-133)
- Đề xuất chờ user trả lời: x00114 chỉ hiện tên Kim Bối Yêu Lang từ chương 340; sửa x00186 thành gió; cự linh hoa giữ hình không chân; push nhánh web-wiki (hơn 100 commit chưa lên GitHub)
- Điểm bắt đầu phiên sau: vẽ lại 5 con đợt 1 (G-135): Minh Lôi Thú, Toan Lang Thú, Ám thú vương theo `lang()`; Mặc kỳ lân, Báo Lân Thú theo `lan()`. Minh Lôi Thú cần đưa phương án sét cho user chọn (G-136)

### ✅ 2026-12-25 — Vẽ lại linh thú đợt 2 lô 1–4
- 48 con ghép đúng logic hình thể: bộ phận mọc từ thân, hoa văn cắt theo đường bao, vật cầm trong tay, không chi tiết lơ lửng
- Phiếu ra-soat-dot2.md bổ sung mô tả chương gốc (ám thú, Từ Quang, Hàn Thủy Tê); bài học mới ghi trong SKILL.md

### 🚧 2026-12-25 — 2026-12-25 — Linh thú đợt 2, 3 trên khung mới
- - dot2.py: khung user chốt đổi màu (map hex) + lớp chi tiết riêng từng con theo DB; 5 lô, mỗi lô 1 commit + push
- - Lô 1 thú/vượn 11, lô 2 chim 14, lô 3 rắn/giao/rùa/cóc 14, lô 4 giáp xác/trùng/hoa/cá 11, lô 5 khôi lỗi/quỷ thi/dáng người 14
- - Chưa xuất web (cần đặt mốc hiện hình theo chương gốc), chưa B8, B9

### ✅ 2026-12-25 — 2026-12-25 — Dựng lại bộ khung linh thú (user chốt)
- 25 khung: 21 đọc từ mau-user/khung-roi (19 user gửi + thú đứng, rồng bay vẽ theo mẫu); rắn, giao cuộn, tằm, cá còn vẽ bằng mã
- Nguyên tắc: khung chỉ là dáng và tỉ lệ; màu, mặt, chi tiết thêm, aura theo mô tả từng con (ke-hoach.md, memory khung-linh-thu-nguyen-tac)
- Mặc Giao web chưa xuất lại: sẽ thành một sừng giữa trán, liên quan G-129

### 🚧 2026-12-24 — Linh thú, linh trùng — B1–B4 xong, B5 chờ duyệt
- design/k7-linh-thu/: ke-hoach.md (B1–B9), danh-sach.md, lap_ds.py (sửa phân loại ở đây)
- User chốt làm hết, lần lượt từng bước
- B2: phong cách bản 3 (dáng tự nhiên, mảng phẳng); bảng 8 con là bang-mau.png từ linh_thu.py; user đã cho sang B3
- Các chốt về màu, dáng, hướng nhìn: mục "Phong cách" trong ke-hoach.md, đọc trước khi vẽ
- B3: khung.py -> khung.png, 25 dáng (17 mới); màu trên khung mới chỉ là màu thử
- Luật bỏ user chốt: hình thái phép; nhân vật đã có hình; không tả hình và tên không gợi dáng. Đã áp trong lap_ds.py (BO)
- Đã sửa theo góp ý: khổng tước đuôi dài vắt một bên; kiến nhìn thẳng, chân đối xứng; ong và cá thân một khối liền, không ghép mảng; ong bụng bầu; cua thêm 3 gai mỗi bên mai (linh thú nên có nét dữ hơn con vật thường); răng bọ cạp và rết là lưỡi liềm cong ít, khép gần miệng; sừng rết cong quặp (đã đổi kiểu răng và sừng cho nhau); thằn lằn, cá sấu mặt thuôn, mõm dài (cute vẫn phải giữ đặc trưng loài); đầu cá sấu hạ thấp, thân chếch ra sau cho gọn khung; kiến bỏ eo, bụng nối thẳng vào ngực; khổng tước chỉ thân lượn về phía đuôi, đầu và cánh thẳng, chân gắn dưới hông; rồng bay hai chân trước vươn về phía đầu, hai chân sau duỗi về phía đuôi
- User chốt 25 khung, nét 4 (NET trong net.py), viền trắng khi xuất; mắt vẽ theo mô tả từng con
- B4: tools/xuat_linh_thu.py (bảng HINH: id, hàm vẽ, mốc) -> web/static/linhthu, web/linh-thu.json; db.hinh_vat; macro khung_hinh trong _m.html dùng chung với trang nhân vật. 8 con đã lên web tại máy, chưa deploy
- Mốc phải đọc chương gốc: dữ liệu ghi sai được (G-130). Trước mốc thì không hiện gì, kể cả hình bóng
- B5: dot1.py (38 con, 3 lượt) -> dot1-1/2/3.png; mốc trong xuat_linh_thu.py; khung.py có tham số thay đầu, đuôi, cánh
- Chờ user: duyệt đợt 1; Mặc Giao lệch truyện (G-129); deploy

### ✅ 2026-12-24 — Lục sư huynh, chip nhận diện, khung hình nhân vật (đã deploy)
- c00154 đổi tên, gộp c00872; bản lưu data/pntt.db.bak-a184
- Hình căn giữa: thêm/sửa hình thì chạy xuat_hinh.py -> tools/do_hinh.py -> xuat_hinh.py
- Nền động khung: .khung trong site.css; theme sáng phải trong suốt (user chốt)

### ✅ 2026-12-24 — Thiết kế lại các trang lỗi (đã deploy)
- Nguồn chung: web/errors.py (section, medal, _trang); CSS .err trong site.css; msg.html, trang khoá mốc và trang nhẹ của guard cùng bố cục
- Trang lúc app sập: tools/xuat_trang_loi.py sinh ngoc.html, ma.html tự chứa; deploy.sh tự sinh và chép vào caddy-sites/pntt-loi/; theme chọn theo cookie
- Trang bế quan tự tải lại mỗi 30 giây; trang hết lượt trong ngày và máy cào không có nút vì bấm gì cũng bị chặn
- Gốc trúc có mô đất nhỏ, đá, rêu, cỏ, búp măng (user duyệt): hàm goc() trong design/k5-theme/build_fx.py; hiện trên mọi trang theme Thanh Trúc
- Trang lỗi không bật hộp hỏi chương (hộp che thông báo với người mới vào); các trang khác vẫn hỏi
- Web thật: 404 và trang bế quan đều đạt; mỗi lần deploy gián đoạn khoảng 20 giây (G-128)

### ✅ 2026-12-24 — Đệ nhị Nguyên Anh Hàn Lập (c00225, trước gọi Ma Anh), đã deploy
- User chốt: bản sao Hàn Lập, áo giản dị hơn, không hắc hoá. Khai báo: design/k6-nhan-vat/de_nhi_nguyen_anh.py; mốc hiện hình read_order 1199 (ch. 1253)
- Đổi tên qua mục U1 trong merge của curate.json; khoá mới `tim` thêm tên do user đặt vào tên gọi để tìm kiếm ra
- Ngoại hình trên trang giữ lời truyện (đen như mực, cao một tấc), khác hình vẽ theo ý user
- Bản lưu DB trước khi sửa: data/pntt.db.bak-u1. Vật phẩm trùng tên i03290 chưa gộp: G-127

### ✅ 2026-12-24 — Gap nhóm Web và Dữ liệu hiển thị (đã deploy)
- Kiểm ở máy: 1.096 trang không lỗi, không cạnh quan hệ nào lộ sau mốc, 14 kịch bản hạn mức đạt
- Bản lưu DB trước khi sửa: data/pntt.db.bak-g055
- Đóng: G-055, G-057, G-080, G-095, G-116, G-125; G-108; còn mở: G-054, G-059, G-067, G-076, G-077, G-119, G-126

### ✅ 2026-12-24 — Dọn phần còn dở bằng subagent (đã deploy 2026-12-24)
- Kết quả: 1.079 trang nhân vật, 10.718 mốc đời, 733 hình. Kiểm web ở máy: mọi trang 200, 284 link cũ chuyển hướng đúng, 82 trang mới không lộ mốc về sau
- Bản lưu DB: bak-g123b (trước lượt gộp), bak-g123c (trước khi nạp dòng đời)
- 36 cặp hình cũ giống nhau nhất đã soi, không sửa vì bảng đã duyệt
- Hướng dẫn + dữ liệu: data/audit/ra-soat/ (huong-dan.md, g123_1..8, vat_1..4); kết quả kq_*.json cùng thư mục
- Chỉ áp conf high/med đã kiểm quote; ca mơ hồ gom lại cho user chốt; deploy hỏi user trước
- User duyệt 8 hình theo phim; râu Lý Hóa Nguyên vẽ lại (rau_kieu quai_ngan)

### ✅ 2026-12-24 — Vẽ 8 hình theo ảnh phim và lời user
- Bảng xem: design/k6-nhan-vat/theo-phim.png; khai báo ở cuối bang_them.py; đã chạy xuat_hinh.py (627 hình), chưa deploy
- Thiên Hận theo phim (truyện ch. 738: đầu trọc); Mai Ngưng áo lục theo phim (truyện: áo vàng); Vân Lộ thêm dấu đỏ dọc giữa trán, đổi sang rẽ ngôi giữa
- Thiên Khuê Lang Vương tự thiết kế, hiện từ mốc 1026 (MOC trong xuat_hinh.py); truyện không tả hình dạng
- User chốt: 5 người còn lại của nhóm 7 giữ nguyên hoặc để bóng

### ✅ 2026-12-24 — G-123: nhân vật bị ẩn nhầm vì cờ generic
- Trọng thần sư: 6 id (thêm c01419, seq 739), đã đối chiếu chương gốc, cùng một người. Còn được nhắc ở seq 827 (chém một đầu Cổ ma) và 862
- Hồ sơ c00199 ở seq 747 ghi 'cường giả phe Thiên Nam' là SAI: chương gốc cho thấy ông về phe Mộ Lan; sửa qua mục `profiles` của curate.json
- c01513 (824) gom chung nhiều thần sư/thượng sư, không gộp nguyên vào c00199
- Web thử ở máy: 39 trang mở được, 59 id cũ chuyển hướng, không lộ nội dung khi đặt mốc đọc 500
- Còn sót: c00485 "Mộc phu nhân" (1012–1015) gần như chắc là c00162, chưa gộp (dòng đời c00162 đã có đoạn này)
- Còn rà: 28 danh xưng riêng ở 1 lô; 175 id "họ + chức danh"/mô tả từ 2 lô (tính cả c00485). Cách làm: đọc chương, lập danh sách gộp / mở trang / giữ ẩn, user duyệt rồi mới sửa DB. Khoảng 2.266 id còn lại ở 1 lô: đề nghị không rà
- Đã gộp A118–A156 trong curate.json; bản lưu DB trước khi gộp: data/pntt.db.bak-g123. Nhóm C chốt: Linh Vương là một người (trừ c02766), Huyết Linh đại nhân = Huyết Phách, c00484/c01804 = phân thần Nguyên Sát

### ✅ 2026-12-24 — Gạch chân tiêu đề dài bằng chữ (chưa deploy)
- web/static/site.css .ph h1: width fit-content, gạch 100% bề rộng chữ, nét đậm tới 55% rồi mờ dần (trước: 60%, tối đa 260px)
- Đã xem bằng trang mẫu theme sáng (tiêu đề ngắn, dài, 2 dòng); chưa xem trên web chạy thật và theme tối

### ✅ 2026-12-24 — Gắn hình nhân vật lên web (đã deploy)
- tools/xuat_hinh.py xuất web/static/nhanvat/<id>.svg + web/hinh.json (id -> read_order bắt đầu hiện); chạy lại sau mỗi lần sửa hình hoặc gộp/tách nhân vật
- Hình hiện ở đầu trang nhân vật và thẻ /nhan-vat, chỉ khi mốc đọc đã tới (db.hinh); người chưa có hình giữ nguyên giao diện cũ
- Đã kiểm ở máy: 584 trang mở được, không hình nào hiện trước khi nhân vật xuất hiện, không hình nào tràn khung; xem 2 theme, desktop và 500px
- Script đổi nét non-scaling-stroke sang nét theo tỉ lệ, nếu không ảnh nhỏ bị đen kịt

### ✅ 2026-12-24 — Vẽ lại theo G-118/G-119
- Bảng xem: design/k6-nhan-vat/ve-lai-g118.png (21 hình); khai báo ở cuối bang_them.py
- User chốt 2026-12-24: Bích Ảnh, Húc Thiên, Linh Long theo truyện; Triệu Vô Quy giáp vàng (can-chot.md, mục Lật lại)
- Lỗi DB nhỏ và người chưa có hình: G-121

### ✅ 2026-12-24 — G-118 rà ngoại hình, G-119 tách/gộp nhân vật
- G-118 xong 76/76 task, 5.373 mệnh đề, đã áp DB: 1.287 sửa chương, 26 sửa lời, 37 chuyển người, 17 xoá, 2 không rõ.
- G-119 áp DB: tách 11, gộp 63 nhóm (nhân vật 3.620 còn 3.538). Nam Cung Bình chính là Nam Cung Uyển cải trang (s693), không tách.
- Nạp lại khi đổi curate/luot2: `pha2_b16_curate.py split|merge|cross|strip|hidden --write` → `looks_review.py fixes` → `pha2_b12_looks.py load` → `pha2_b16_curate.py hidden --write` (ngoại hình chốt tay).
- Vẽ lại chắc chắn cần: Bích Ảnh (lão già áo xanh lục), Húc Thiên (hắc bào). Người khác: lập danh sách bằng cách so ngoại hình với `data/pntt.db.bak-g118`.
- Trước khi deploy: xem trang web thật (máy này thiếu `fastapi`). Thiếu dòng đời 10 người: G-120. Push cần user đăng nhập GitHub.

### 🚧 2026-12-23 — Audit hình vẽ nhân vật
- Skill .claude/skills/pntt-ve-audit/ (quy trình + quy-tac.md 20 mục); kế hoạch design/k6-nhan-vat/ke-hoach-audit.md (P0–P5).
- User chốt chạy tự động cả bộ (bỏ P1 chạy thử L5). Đợt 1 xong: `hang-doi/kiem_ve.py --giong` gom cờ; 8 worker Sonnet rà chương gốc 40 người; sửa 44 người (cuối bang_them.py, mục `# ---- audit 2026-12-23`).
- Kết quả: 0 cờ 🔴/🟠, không cặp giống < 6; báo nhầm đã rà ghi `hang-doi/audit/da-ra.json` (kiem_ve bỏ qua). Báo cáo `hang-doi/audit/bao-cao.md`.
- User đã chốt 11 dòng can-chot (đã áp dụng, chuyển xuống mục "Đã chốt"); Hợp Hoan lão ma: user chốt giữ đại hán hắc bào; Vân Lộ lão ma = lão tổ Hợp Hoan Tông, cha Đổng Huyên Nhi (đã vẽ đúng trẻ, âm nhu). can-chot.md hết dòng chờ. Quy tắc mới QT21–24.
- Lỗi DB gán nhầm ngoại hình: G-118, kế hoạch docs/ke-hoach-kiem-ngoai-hinh.md (chưa chạy).
- Còn: 86 cặp giống 6–8 chưa soi hết bằng mắt. Chạy kiem_ve cần numpy/pillow (venv scratchpad) và Chrome.app trực tiếp (G-117).
- Quan hệ lấy từ DB relations: vừa xét cặp giống (QT9b), vừa làm cơ sở suy đoán (QT18.2b).
- User đã duyệt 2026-12-24: mẫu bóng thu-bong.png và các bảng 13–31.

### ✅ 2026-12-23 — Hình bóng cho người không có câu tả (gắn web 2026-12-24)
- Mẫu: design/k6-nhan-vat/bong.py -> thu-bong.png (bóng mực khói, nam đội quan, nữ búi đuôi, giữ dải đai + lá chữ ký)
- Còn 365 người không có tả (46 nữ); cần lọc thú, nhóm, pháp bảo sang đợt linh thú trước khi dựng
- Quy tắc audit hình vẽ: skill pntt-ve-audit (.claude/skills/pntt-ve-audit/)

### ✅ 2026-12-23 — Lượt lớn 368 người có tả
- Vẽ 350, bỏ 18 (lý do ở hang-doi/bao-cao-L1..5.md); tổng bộ 585 người, bảng 2–31; tat-ca.png chụp nửa cỡ
- Hàng đợi: design/k6-nhan-vat/hang-doi/hang-doi.json; phiếu agent: hang-doi/phieu-L<n>-<k>.md; ghép: gop_luot.py <n> -> bang_them.py (bảng 13+); sửa sau soi: _sua() cuối bang_them.py; đo giống: hang-doi/giong_bang.py
- Chữ ký phiến lá trên đai (la_ky trong ve_nhan_vat.py), user chốt: lá to nghiêng trái, viền đen 4px, gân 3px
- User chốt: Dạ Xoa Vương ≠ Bất Diệt Thiên Tôn; Phúc Thiên Cư Sĩ = lão tổ Bạch gia; Tần Mị Nhi giữ mặt trẻ

### 🚧 2026-12-23 — Khung nhân vật chibi (tạm chốt khung A)
- Đã vẽ 186 người: 36 ở khung-a (ve_nhan_vat.py), 150 ở bang-2..9 (luot_lon.py + bo_phan.py); gộp ở design/k6-nhan-vat/tat-ca.png; cách vẽ ở skill pntt-ve
- Lượt lớn đã rà với chương gốc và tách nhóm giống nhau (đo bằng giong.py của skill); không kéo giãn đầu
- Chờ ảnh phim: 7 người chưa vẽ, 17 người thiếu điểm nhấn (mục "Cần ảnh phim" trong ke-hoach.md)
- Thêm nhân vật: khai báo trong NV của ve_nhan_vat.py; tra ngoại hình trong truyện trước khi vẽ
- Quy tắc user chốt: mức chi tiết đồng đều (tối đa 3 dấu nhận diện), phe thiện sáng màu, ma/yêu trầm tối, cổ áo theo thân phận; ảnh phim chỉ lấy màu và dáng chính
- User chọn khác truyện: Nguyên Dao áo đỏ cổ V (truyện: lục, ch. 1789), Cực Âm lửa xanh lá (truyện: đen, ch. 400)
- User chốt: Tử Linh chưa cần bản áo trắng; Ngụy Vô Nhai tóc hoa râm, kèm độc xà. User sẽ tự rà và góp ý dần những người còn lại
- Lượt 50 (bang-7 Nhân giới, bang-8 Linh giới, bang-9 Ma giới) chờ user góp ý; nguồn ở nguon-luot-lon.md
- User chốt 2026-12-24: Ô Sửu giữ cả hàm xương và chuỗi xương. Báo Lân thú vẽ lại theo dạng thú, làm ở giai đoạn sau (web tạm giữ hình nữ đồng)
- Còn 782/969 người chưa vẽ, khoảng 366 có câu tả; nhóm từ 3 lô còn 120, trong đó 81 có tả. Đã đề xuất vẽ thêm khoảng 50 người nhóm này rồi dừng, user chưa trả lời

### ✅ 2026-12-23 — Footer + chú thích (đã deploy)
- Footer: chữ hiệu + tên đầy đủ + lời giới thiệu, 2 cột liên kết (Về trang, Quy định), dòng MunBox team
- Chú thích: `<li>` trong `{% block notes %}`, base.html render `ul.page-notes` cuối main, mỗi ý 1 dòng, CSS thêm `** `. Thay `.page-note` cũ. Trang thông tin/lỗi bỏ `notes_common`
- Kiểm: 17 đường dẫn đúng mã; chụp 4 trang (2 theme, desktop + mobile) không tràn ngang
- Deploy `--no-db` (DB không đổi); prod kiểm 12 đường dẫn đúng mã, đúng footer mới

### ✅ 2026-12-23 — Trung tâm giám sát trên munbox + deploy K2, G-112
- deploy/hub chạy ở munbox:~/pntt-monitor sau NPM; kiểm web 1 phút/lần, kéo /api/monitor 5 phút/lần; vận hành xem deploy/SERVER.md
- Prod: K2, G-112, DB mới và /api/monitor đã lên; DB prod khớp local (thay cho ghi chú 'chưa deploy' ở mục dưới)
- Deploy từ máy Linux: bash deploy/deploy.sh (file không có quyền chạy)
- Tuỳ chọn còn lại: Telegram (TG_TOKEN, TG_CHAT trong .env trên munbox); G-114, G-115

### ✅ 2026-12-23 — K2 + G-112 + soát Opus (đã deploy cùng mục trên)
- K2: /gioi-thieu (/about), /dieu-khoan, /quyen-rieng-tu, /dmca sửa, footer
- G-112: load B14 tự áp gộp/tách; DB local 10224 mốc, khớp bản đã duyệt + D4. Đã deploy.
- uptime.yml: commit ở nhánh uptime-main, user push `git push origin uptime-main:main`
- Còn: mốc pre không được split chuyển (i00509 → i03915); ngưỡng 150/3 trong resplit_life là heuristic; kiểm log lỗi Caddy có ghi IP
- Chờ: G-055/G-076/G-067 (lập kế hoạch), G-001/002/015/016 (cần văn bản), số 429, Telegram, chỗ đặt dashboard

### ✅ 2026-12-23 — Deploy prod: K3 đợt 2 + K4 + G-059 + dữ liệu D4/G-036
- Kiểm sau deploy: các trang 200, trang chủ 0,4–0,8 s (gồm mạng), RAM container 63/320 MB, cron giám sát ghi metrics, 0 lỗi 5xx
- Máy Linux: khoá SSH ở /run/media/munbox/HDD/backup/.ssh/id_ed25519 (quyền 755, phải chép tạm quyền 600, đặt PNTT_KEY); chạy `bash deploy/deploy.sh`
- Còn: xem số 429 sau 1–2 ngày; uptime.yml chưa gộp vào main; Telegram chưa cấu hình

### ✅ 2026-12-23 — G-059: journey(N) 1,6 s → 0,03 s (chưa deploy)
- web/db.py CROSS JOIN; index web_ep_event trong pha2_b5_facts.py, pha2_b9_web.py, đã thêm vào DB local
- Code cần index trong DB: khi deploy phải đẩy cả DB (deploy.sh đã làm)

### ✅ 2026-12-23 — B14 D4 nốt 4 đối tượng (938/938)
- i03896, x01253, x01254, x01255: check_b14 bad=0; đã nạp DB local và áp lại B16 → 10225 mốc / 1195 đối tượng; bản sao trước khi áp lại: data/pntt.db.bak-d4
- Lỗi load đè gộp/tách: G-112. Chưa deploy.

### ✅ 2026-12-23 — K4 theo dõi dịch vụ + thống kê (không deploy)
- Chặng 0 dd log · 1 /healthz sâu · 2 .github/workflows/uptime.yml · 3 deploy/monitor/collect.py+sh (cron 5 phút, 10 luật cảnh báo) · 4 stats_build.py → stats.db · 6 stats_html.py + tools/stats_pull.sh · 7 docs/k2-quyen-rieng-tu.md · 8 SERVER.md
- Bỏ chặng 5 beacon (G-109c). Tự quyết: G-109, G-110; trang quyền riêng tư chưa gắn web: G-111; đếm thiếu do cache: G-108
- Khi deploy: deploy.sh tự cài cron; gộp uptime.yml vào main; Telegram tuỳ chọn (secret TG_TOKEN/TG_CHAT, monitor/data/.env)
- Chi tiết + checklist: changelog 2026-12-23-ke-hoach-k4.md

### ✅ 2026-12-23 — K3 đợt 2 (không deploy, thứ tự 3→1→2→4→5)
- [x] 3 bắt lỗi: web/errors.py (MSG), handler 404/405/422/500 trong app, guard 403/429/503, Caddy 502/504; test TestClient OK
- [x] 1 giới hạn giây/phút/ngày (guard LIMITS page/heavy/ip, cookie vid, ip_hash)
- [x] 2 cache 1 ngày + ETag (web/cache.py, 304 trước render, 304 không CSP)
- [x] 4 log JSON 1 dòng/request (guard, IP băm) + tools/log_report.py; uvicorn --no-access-log
- [x] 5 giả lập tools/k3_sim.py: 14 kịch bản + 5 kiểm tra app thật, 0 FAIL
- Test: .venv/bin/python + TestClient (đã cài httpx); port 8000 đang có server chạy code cũ (khởi động lại để thấy thay đổi); deploy: deploy/deploy.sh khi user cho phép

### ✅ 2026-12-23 — G-036 khối chương trùng (deploy bỏ qua, lên prod cùng lần deploy kế tiếp)
- DB local: event #2246/#2247 end_seq 1808→1807; xoá plot_thread #1627 (lô 1864-1869 lọt lọc vì không ghi chương).
- B5: clamp end_seq vào seq hợp lệ, bỏ lô nằm trọn trong skip_seq; quét mọi cột số/văn bản/JSON sạch; B6 không lỗi.
- G-027 chỉ còn phần 1785; G-028/G-030 hết phần ghép chéo do khối trùng.
- G-036 đã đóng; deploy bỏ qua theo user.

### 🚧 2026-12-23 — 2026-12-23 — Kế hoạch G-036 + K3 đợt 2
- G-036 (~1 giờ): DB chỉ còn 2 event #2246, #2247 end_seq=1808 → sửa 1807 (qua curate.json); quét cột văn bản/JSON; rà G-027/028/030; deploy DB; đóng gap.
- K3 đợt 2 (~6 giờ): bắt lỗi giọng đồng môn → giới hạn giây/phút/ngày (2/s burst 20, 60/phút, 500/ngày; trang nặng 0,5/s burst 5, 15, 150; trần IP ~3000/ngày) → cache 1 ngày + ETag → log + log_report → test + deploy.
- Nguyên tắc user chốt, bảng ngưỡng và câu thông báo: xem changelog 2026-12-23-ke-hoach-g036-k3.md.

### 🚧 2026-12-22 — Gộp/tách/ẩn thực thể (user duyệt phần đã rõ, làm theo mốc nhỏ)
Danh sách: data/audit/entity_review_2026-12-22.md. Quy tắc: ghi log TRƯỚC mỗi mốc; mốc đang dở thì khôi phục từ bản sao lưu của mốc đó rồi làm lại.
Cách làm: script hậu xử lý `tools/pha2_b16_curate.py` + `data/audit/curate.json` (đổi id trên mọi bảng, chạy lại được), không chạy lại B3/B4.
- [x] M0 sao lưu DB → data/pntt.db.bak-b16
- [x] M1 viết script, chạy thử trên bản sao (gộp cùng loại)
- [x] M2 áp dụng B1–B8 (tách rõ chỗ cắt), trước khi gộp
- [x] M3 áp dụng A ✓ (34 nhóm), khử mốc dòng đời trùng
- [x] M4 áp dụng C (khác loại, trừ C10, C13)
- [x] M5 cờ ẩn D + web bỏ khỏi danh sách/tìm kiếm
- [x] M6 kiểm tra web local, đóng gaps, commit
- [x] M7a đọc + áp dụng A35–A45 (bảo vật)
- [x] M7b đọc + áp dụng A46–A52, C10, C13
- [x] M7c tách B9 (nhân vật)
- [x] M7d tách B10 (vật/sinh vật)

### ✅ 2026-12-22 — K1 logo PNTTWIKI gắn web
- Chốt chữ phương án A + logo full ở header; favicon bản thu nhỏ; chưa deploy
- Bản nháp: design/k1-logo/drafts/k1-logo-ban-nhap.pdf (tạo lại: export_pdf.py); chi tiết: changelog 2026-12-21-k1-logo.md
- Chạy local: ~/.venvs/pntt/bin/python -m uvicorn web.app:app --port 8000

### ✅ 2026-12-22 — Dòng đời B14 xong toàn bộ (D4 934/934)
- Lượt 39 đã nạp; DB local 10790 mốc, bỏ 0 mốc low; G-104.
- Lượt 38 đã nạp; DB local 10598 mốc, bỏ 1 mốc low; G-103.
- Lượt 37 đã nạp; DB local 10441 mốc, bỏ 2 mốc low; G-102.
- Lượt 36 đã nạp; DB local 10305 mốc, bỏ 1 mốc low; G-101.
- Lượt 35 đã nạp; DB local 10185 mốc, bỏ 0 mốc low; G-100.
- Lượt 34 đã nạp; DB local 10057 mốc, bỏ 3 mốc low; G-099.
- Lượt 33 (i00533–i00557) đã nạp; DB local 9930 mốc, bỏ 1 mốc low; G-098.
- Lượt 32 (i00509–i00532) đã nạp; DB local 9779 mốc, bỏ 4 mốc low; G-097.
- Lượt 31 (i00484–i00508) đã nạp; DB local 9649 mốc, 0 lỗi, chưa deploy; bỏ 1 mốc low i00501 ch.1606; vấn đề: G-096.
- DB local 10790 mốc / 1267 đối tượng, lỗi 0, chưa deploy; lượt 39 commit `4641051`. Một số đối tượng thiếu mốc do giới hạn arc (xem gaps).
- Đề xuất, chờ user chốt: gộp/tách thực thể trùng (G-094, G-096–G-104) bằng phiên mới (Opus) trước khi deploy.

### ✅ 2026-12-22 — Gộp nhánh web-wiki từ remote
- Merge ab747bc (K1 logo) vào bản local (B14 D3 + tối ưu token); chỉ xung đột khối STATUS, đã giữ thông tin cả hai việc
- Số liệu B14 lấy theo tools/status.py; dòng 'tạm dừng ở D2 48/95' từ phía remote đã cũ nên bỏ
- K1: chi tiết và quyết định ở changelog 2026-12-21-k1-logo.md; B14/token: changelog 2026-12-21-token-optimization.md
- ~4.500 file báo đổi chỉ do CRLF, không commit (G-093)

### ✅ 2026-12-21 — Tối ưu token: luật + workflow
- CLAUDE.md rule 18–24 (việc hàng loạt ngoài hội thoại, quy đổi thói quen, checkpoint, 1 phiên 1 chủ đề, model, định dạng báo cáo) + bảng model/quy đổi ở Ghi chú dự án
- W1 tools/status.py, W4 skill /wrap + tools/set_status.py, W2 tools/run_batches.py (b14/extract, checkpoint, dừng khi hết hạn mức, report ở data/runs/), W3 tools/ingest_inbox.py + data/inbox/
- Mặc định "tiếp tục" = chạy trong phiên (run_batches --dry/--post, ≤ 8 agent × 3 đối tượng, checkpoint mỗi lượt); runner `claude -p` chỉ là tuỳ chọn terminal ngoài (G-092)

### 🚧 2026-12-21 — Dòng đời B14: D3 lượt thử + lượt 2..6 (130/232)
- [x] D3 lượt 10 (20 đối tượng, bị ngắt): DB 4780 → 4947 mốc, quote 2175/2175; để rỗng i00162 Huyền Thiên tàn bảo, i00167 Ngụy Tiên Bảo (tên chung); bỏ file dở i00139 (agent bị dừng, 1 quote sai); còn 8 đối tượng: i00139–i00144, i00153, i00154
- [x] D3 lượt 9 (24 đối tượng): DB 4629 → 4780 mốc, quote 2008/2008; để rỗng x00031 Hỏa Điểu, x00032 Anh Lý Thú, x00034 Ngân Lang, x00038 hỏa giao, x00042 Côn Bằng, x00044 Ngũ Sắc Khổng Tước, x00046 Thải Phượng, x00048 Minh Trùng, i00138 ngân câu (tên chung/chủng loài)
- [x] D3 lượt 8 (24 đối tượng): DB 4373 → 4629 mốc, quote 1857/1857, không có đối tượng rỗng
- [x] D3 lượt 7 (24 đối tượng): DB 4108 → 4373 mốc; để rỗng `c00150` Lý thị (≥3 người), `i00125` Lang Nha Bổng (nhiều chủ; agent chỉ grep); bỏ 1 mốc low i00128
- [x] D3 lượt 6 (24 đối tượng): DB 3939 → 4108 mốc; để rỗng `x00026` Minh Lôi Thú, `x00027` Ám thú vương, `x00028` Bát Túc Ma Tích, `i00111` Ngân chung (tên chung/chủng loài; x00026/x00027 chưa đọc sâu, cần kiểm lại); xóa 2 file result_D3 cũ nằm nhầm ở thư mục gốc
- [x] D3 lượt 4 (24 đối tượng): DB 3486 → 3744 mốc; bỏ ket_cuc c00128 (low), ket_cuc c00121 (chỉ bế quan); `x00023` Chân Long để rỗng (tên chung); x00016/x00017 là cùng một cặp linh thú (G-086)
- [x] D3 lượt 3 (24 đối tượng): DB 3224 → 3486 mốc; rà tay bỏ 8 mốc (conf low c00110/c00111/i00069/i00078/i00079/x00014, c00112 ch.1531 là người khác + ch.310 low, c00108 ch.2177 ảo cảnh); `i00073` Truyền Tống Trận để rỗng (tên chung)
- [x] D3 lượt thử (12) + lượt 2 (24): 452 mốc, ~13 mốc/đối tượng; DB 2772 → 3224
- [x] Rà tay: bỏ 1 mốc conf low mơ hồ danh tính (c00089 ch.874, c00100 ch.1297); i00063 remap 3 reveal chương bản trùng (1815→1884, 1833→1914, 1834→1915) — agent vẫn có thể ghi nhầm chương bản trùng, luôn chạy `load` để bắt
- [x] Đối tượng tên chung/trùng: `i00046` (D2), `x00013` Minh Trùng Mẫu trùng c00070, `x00012`/`i00055`/`i00060` gộp theo tên — đã ghi chú trong `note`/gaps
- Server local: `python -m uvicorn web.app:app --port 8000` (Windows, không `.venv`)

### ✅ 2026-12-21 — Dòng đời B14: xong D2 (máy Windows)
- [x] Đồng bộ DB: máy Windows có DB 18/12 → sao lưu `data/pntt.db.bak-1218`, kéo DB prod, nạp lại B10/B12/B14 (G-080)
- [x] D2 lượt 3 (24) + lượt 4 (23), 24 agent Sonnet; quote 0 sai; DB 1916 → 2772 mốc
- [x] Rà tay: bỏ mốc bản phỏng chế khỏi Thất Diễm Phiến, ket_cuc "chưa rõ" của Mộc Thanh, mốc "hơn mười khôi lỗi" khỏi Cự Viên (x00011); `i00046` pháp bàn để rỗng (thực thể gộp, G-078)
- [x] Sửa: reveal chương bản trùng 1808→1871, 1813→1877; `tier` nhận đúng result rỗng; prompt ghi vùng bản trùng 1808–1870
- Máy Windows: dùng `python` hệ thống + `PYTHONUTF8=1 PYTHONIOENCODING=utf-8`; không có `.venv`, `sqlite3` CLI (G-081)

### 🚧 2026-12-20 — B15 rà ngoại hình đợt 1a + kế hoạch Dòng đời đầy đủ
- [x] Công cụ: `tools/pha2_b15_scan.py` (list/tasks), `tools/b15_prompt.md`, `tools/check_b15.py`; kết quả `data/audit/appearance/{task,out}_1a_*.json`, nạp bằng `pha2_b10_appearance.py` rồi `pha2_b12_looks.py tasks` → agent gắn nhãn (ghi `result_N01..N06`, không đè result cũ) → `load`
- [x] Đợt 1a: 163 đối tượng, 68 có mô tả, quote 130/130 khớp; B12 +127 mô tả; DB local đã nạp (chưa deploy)
- [x] 1b: 409 đối tượng, 201 có mô tả, quote 282/282; B12 +282 mô tả (result_M01..M12)
- [x] 2: 210 đối tượng, 152 có thông tin mới, quote 287/287; B10 đã nạp. B12 xong sau khi hết giới hạn 5 giờ (result_P01..P14, 285 mô tả), đã nạp → Dòng đời D1 (>=20 lô, ~40) → D2 (10–19, 95) → D3 (5–9, 232) → D4 (2–4, 934); mỗi đợt chạy thử 3–5 đối tượng trước; user chốt làm Dòng đời đầy đủ, ưu tiên đối tượng nhắc nhiều
- Lưu ý: B12 `tasks` ghi đè task_01..06 cũ (git giữ bản cũ); đặt tên result mới khác result_NN

### 🚧 2026-12-20 — G-071, K3, ngoại hình, menu, Dòng đời, tab, nhóm danh sách (đã deploy, chưa commit)
Chi tiết: changelog `2026-12-20-g071-k3-bao-mat.md`. Tóm tắt trạng thái để làm tiếp:
- [x] G-071 tên nhân vật theo mốc (B3 `character_names.first_ro`, `Meta.cname`) · dọn log, `.venv` Python 3.12 (chạy local: `.venv/bin/python -m uvicorn web.app:app --port 8000`)
- [x] K3/G-059 phần trong app: `web/guard.py` (chặn UA, rate limit, giới hạn mốc, giới hạn đồng thời, CSP nonce), `/robots.txt`, `/healthz`, healthcheck, HSTS, `deploy.sh --rollback`, API 428 khi chưa chọn mốc; user chốt: không Cloudflare, giữ email DMCA hiện tại
- [x] G-073 ngoại hình tổng hợp (B12, `appearance_parts`) · menu 3 góc nhìn (Hàn Lập / Phàm Nhân Tu Tiên / Tra cứu) · phiên khác đã bỏ tìm toàn văn
- [x] G-074 B13 biến đổi (`transforms`) — user đánh giá CHƯA ĐẠT, thay bằng B14 cho đối tượng quan trọng
- [x] G-075 B14 Dòng đời THỬ 3 đối tượng (Hàn Lập 172 mốc, Ngân Nguyệt 25, Phệ Kim Trùng 47) + ngoại hình theo giai đoạn Phệ Kim Trùng (`life_looks`, 16 giai đoạn); timeline zigzag theo arc, thẻ gập/mở, công tắc sự kiện
- [x] Trang chi tiết: tab trượt ngang (Dòng đời / Sự kiện / Mô tả…), `static/tabs.js`
- [x] Tra cứu: bỏ tab loại, nhóm khi xem (khối riêng, 4 màu tự nhiên: xanh tre / nâu gỗ / nước biếc / đỏ lửa, chip chữ trắng), 4 hàng + "Xem thêm", không phân trang, bấm ngoài/Esc thu gọn (`static/groups.js`); test tương tác bằng Chrome CDP OK
- [x] User duyệt Dòng đời (G-075); chốt cách rà ngoại hình: thiếu trước, chính sau, chỉ đọc đoạn nhắc tên, Hàn Lập ưu tiên thấp, phần chưa rà → G-077
- [ ] ⏸ Chờ user đồng ý chạy subagent đợt rà ngoại hình (1a 209 / 1b 441 / 2 204 đối tượng) + mở rộng Dòng đời
- [x] Ngân Nguyệt: đối chiếu văn bản — không trở lại vương phi (từ chối Lang Vương ch. 2298, Đại Thừa, tiễn Hàn Lập phi thăng); +2 mốc sửa tay, DB local đã nạp lại (chưa deploy)
- [x] Chú thích trang (user yêu cầu 2026-12-20): đặt cuối trang, in nghiêng, bắt đầu bằng `**` — class `.page-note` (CSS thêm `** ` bằng `::before`); áp ở Tra cứu, Dòng thời gian (chuyển từ hàng chú giải màu), Tìm kiếm (chuyển từ dưới ô tìm). Từ 2026-12-23 thay bằng `{% block notes %}`, xem mục Footer + chú thích
- [x] Deploy prod 2026-12-20 (code + DB): trước đó kiểm tra CDP 12 trang × 2 theme không lỗi CSP/JS; bỏ `interest-cohort` khỏi Permissions-Policy (Chrome báo lỗi header). Prod: HSTS, CSP nonce, API 428 khi chưa chọn mốc OK
- [x] Commit toàn bộ phiên (user yêu cầu 2026-12-20)
- [x] Tra cứu (user góp ý 2026-12-20, commit 2fd096f): nền nhóm trong suốt (màu chip phủ 11%/17%); bộ lọc xuống dưới Nhóm theo/Sắp xếp, 1 dòng "Lọc theo" với icon phễu, bấm tiêu đề mới xổ lựa chọn (không nền), bấm ngoài/Esc ẩn; icon ↺ bỏ lọc cuối dòng
- [x] Deploy prod 2026-12-20: code 2fd096f + DB (2 mốc Ngân Nguyệt); prod có bộ lọc mới, icon bỏ lọc, mốc Ngân Nguyệt
- Chạy lại dữ liệu nếu cần: `tools/pha2_b3_characters.py` → `pha2_b12_looks.py load` → `pha2_b13_transforms.py load` → `pha2_b14_life.py load` (kết quả subagent ở `data/audit/b12|b13|b14/`). Nhớ khởi động lại server sau khi thêm bảng mới (`_has_table` cache).

### 🚧 2026-12-21 — K1 logo PNTTWIKI
- [x] Chốt: phiến ngọc giản (nắp có lỗ + 2 gờ mây, thân đáy nhọn), chữ 凡 nét sắc có thanh đậm, **bản có vòng tròn mảnh** quanh chữ (vòng = màu chữ pha 30% màu phiến, đặc)
- [x] Màu: Ngọc giản xanh `#1c8a6a` (chữ `#d6f2e4`); Ma hoá đỏ son `#d9341f` (chữ `#ffd9cf`, vệt sáng cam `#ff9a4d`). Bỏ vàng/hồng
- [x] Xuất `design/k1-logo/logo-{xanh,do}.svg` (nắp khoét lỗ thật, nền trong suốt) và `favicon-{xanh,do}.svg` (bỏ vòng + quầng cho cỡ nhỏ)
- [ ] Tên "PNTT" trắng + "wiki" viết thường vàng, dòng diễn giải "Bách Khoa Toàn Thư Phàm Nhân Tu Tiên" (Be Vietnam Pro). Không chữ có chân. ⏸ chờ user chọn PNTT: A vẽ riêng (đề xuất, `letters_pntt.py`), B Proza Libre, C Rosario, D Alegreya Sans; "wiki" đang thử Mali. Bảng: `canvas_pntt.py`, `canvas_brand.py`
- [x] 2026-12-21 Bản tinh chỉnh (premium), artboard "Bản tinh chỉnh" trên canvas: nguồn `design/k1-logo/build_logo.py` (+ `bamboo_alpha.svgfrag`, `bamboo_nodes.svgfrag`, `slash_veins.svgfrag`); chi tiết + các quyết định của user trong changelog `2026-12-21-k1-logo.md`
- [x] 2026-12-22 User chốt 3 logo: bạch ngọc `trang` / nền header xanh, ngọc xanh / nền trắng, ngọc đỏ / nền đen
- [x] 2026-12-22 Đã xuất lại `logo-{trang,xanh,do}.svg` và bản thu nhỏ `logo-nho-*.svg` (dùng từ 64px trở xuống) bằng `python3 design/k1-logo/build_logo.py`
- [ ] Sau khi chốt chữ: dọn các bảng font cũ trên canvas, xuất logo ngang (chữ thành đường nét), làm favicon cắt sát (`favicon-*.svg` vẫn là bản cũ; 16px chữ 凡 khó đọc)
- [ ] Gắn vào web + icon nhân vật/thực thể; canvas thiết kế: claude.ai/artifact/KWE1MVJnEbB1iPntBPpZKw

## Kế hoạch lớn (user giao 2026-12-19, chưa bắt đầu)
- [ ] **K1 — Thiết kế icon**: logo PNTTWIKI, icon nhân vật (theo giới tính/chủng tộc/vai trò), icon thực thể (5 loại: địa danh, thế lực, vật phẩm, công pháp, sinh vật; có thể chia nhỏ theo `type`). Dùng thống nhất ở menu, danh sách, đồ thị Quan hệ, Hành trình.
  - 2026-12-19 user giao: icon pháp bảo phải tái hiện màu **Thanh Trúc Phong Vân Kiếm** (theo ảnh phim): thân kiếm lục lam sẫm `#0f3a40`, đốt trúc tối `#16302b`, viền phát sáng ngọc lục neon `#2fe3a0` (lõi sáng `#9dffd6`), quầng sáng lục `#1fbf8a` mờ, tia lửa/chuôi vàng đồng `#d9b45a`, chuôi đồng sẫm `#3a2f1c`.
- [ ] **K2 — "Phòng thủ" (vỏ bọc hợp thức, tránh vi phạm bản quyền)**: thêm trang nội dung/giới thiệu (về dự án, mục đích bách khoa – phân tích – hỏi đáp, nguồn, liên hệ, điều khoản, quyền riêng tư), làm rõ site không đăng toàn văn; cơ chế khoá nội dung (chỉ tóm tắt/dữ kiện, giới hạn trích đoạn, khoá theo yêu cầu bản quyền). Gồm cả G-060 (nội dung `/dmca` chưa khớp site).
- [ ] 🚧 **K3 — An toàn, bảo mật** (2026-12-20 đã code phần trong app/deploy, chờ deploy; còn lại xem G-059): chống sao chép hàng loạt (crawl/scrape: rate limit theo IP, chặn bot, giới hạn API JSON), chống chỉnh sửa/giả mạo (site chỉ đọc, CSP, toàn vẹn tài nguyên tĩnh), chống tấn công (DoS, header bảo mật, cập nhật phụ thuộc, giám sát log). Nối tiếp G-059.
- [x] ✅ **K4 — Service monitor + thống kê** (code xong 2026-12-23, chờ deploy): theo dõi dịch vụ (uptime, lỗi 5xx, thời gian phản hồi, CPU/RAM container, cảnh báo khi sập) và thống kê tương tác người dùng (lượt xem theo trang/nhân vật/thực thể, tìm kiếm, bấm đồ thị Quan hệ, mốc "đã đọc đến", nguồn truy cập). Ưu tiên tự host, nhẹ (máy chủ 1 vCPU/1,4 GB, G-054), tôn trọng riêng tư (không lưu IP thô, có ghi ở trang quyền riêng tư của K2).
  - ✅ 2026-12-23 ĐÃ CODE (chưa deploy): uptime GitHub Actions, healthz sâu, cron collect/stats_build, dashboard + stats_pull.sh, bản nháp quyền riêng tư; beacon để sau. Trước đó: LÊN KẾ HOẠCH: checklist 9 bước, khoảng 10–12 giờ → `agent-logs/changelogs/2026-12-23-ke-hoach-k4.md`. Bắt đầu sau khi K3 đợt 2 đóng.
- [x] ✅ **K5 — Đổi theme theo không khí phim Phàm Nhân Tu Tiên**: thay bảng màu tối xanh-xám hiện tại bằng bộ màu gợi đúng vibe tu tiên: xanh lục (núi rừng, linh thảo), màu gỗ (đình đài, hộp gỗ, giá sách), ngà của giấy cũ / ngọc giản (nền nội dung, thẻ), tia sét vàng hoặc xanh (Thiên Lôi, điểm nhấn, trạng thái chọn/hover). Áp dụng nhất quán: biến màu trong `site.css`/`graph.css`, màu cảnh giới, màu nhóm quan hệ, nền Hành trình/Dòng thời gian; giữ độ tương phản đọc được (WCAG AA) và kiểm tra lại các màu dữ liệu. Liên quan K1 (icon, logo cùng phong cách).
  - 2026-12-19 user chốt: sáng Ngọc giản là mặc định + nút chuyển sang tối "Ma hoá" (cảm giác hắc hoá, không giữ nền xanh-xám cũ). K1 để sau. Thiết kế chờ góp ý: canvas BarW7tySfP1Mk4z9Mqhytw. Phải gom ~300 màu ghi cứng (site.css, graph.css, journey.js, template) về biến trước.
  - ✅ 2026-12-19 user DUYỆT màu cảnh giới (dùng chung 2 theme, mỗi bậc 1 màu đặc, ánh mặt ngọc trên sáng/dưới tối + viền sáng + quầng cùng màu; bậc chưa đạt mờ, không quầng): Phàm nhân `#f4f6f4` · Luyện Khí `#1fb35a` · Trúc Cơ `#0c9a88` · Kết Đan `#0a7fc8` · Nguyên Anh `#1d4ce0` · Hoá Thần `#6a1fd6` · Luyện Hư `#b80f8e` · Hợp Thể `#d8121c` · Đại Thừa `#f5b000`.
  - ✅ 2026-12-19 user TẠM CHỐT bộ Ngọc giản: Ngọc giản nền giấy cũ khô `#f4f1ea` + texture SVG (feTurbulence 3 lớp) + bóng viền inset nâu khô (100px .50 / 26px .38), thẻ `#fcfbf8`, menu lục mực `#17372f`, nhấn ngọc bích; nền trang có 2 khóm trúc màu Thanh Trúc + sét vàng bám thân.
  - ✅ 2026-12-19 Áp vào web, deploy prod cùng ngày (`deploy.sh --no-db`): token 2 theme ở đầu `web/static/site.css` (`:root,[data-theme=ngoc]` / `[data-theme=ma]`, cảnh giới `--r0..--r9` + chữ `--ri0..--ri9`); server đọc cookie `theme` (`web/app.py::page`) nên không nháy màu; switch + lớp nền (`.tex`, `.stage`, `.fx`, `.motes`) ở `base.html`; hình nền sinh bằng `python3 design/k5-theme/build_fx.py` → `web/static/fx/`. JS (Hành trình, Quan hệ) dùng `var(--…)` nên đổi theme không cần vẽ lại. Việc còn treo: G-068.
  - ✅ 2026-12-19 user DUYỆT thiết kế cả 2 theme — thông số cuối xem changelog `2026-12-19-k5-thiet-ke-theme.md`, nguồn `design/k5-theme/Page.dc.html` (object `t` = token mỗi theme).
  - (lịch sử) Ma hoá (theo ảnh phim Ma đạo tranh phong, 2026-12-19): nền lam đen `#0b0c11`, ánh dung nham đỏ từ đáy + xoáy vòng đỏ, khói lam tím (feTurbulence), tàn lửa bay; thẻ giáp sắt `#14151c`, chữ bạc `#ece6e2`, tiêu đề/logo vàng phù văn `#e8b04a`, nhấn huyết hoả `#ff4a2a`, liên kết `#ff7a5a`; trúc nền đổi sang huyết trúc viền đỏ + sét cam. Chờ góp ý.

### ✅ 2026-12-19 — B11 phân loại vật phẩm / công pháp / sinh vật (G-069)
- Chạy song song với K5 (session khác), không đụng file web. Script `tools/pha2_b11_classify.py` → bảng DB `entity_class` (riêng, không sửa `entities`) + `data/pha2/entity_class.json`.
- 3 trục: `lineage` (Nhân/Ma/Yêu/Phật/Tiên/Quỷ/Chân linh/Linh/Dị tộc), `world` (giới xuất xứ), `tier` 1–9 (Pháp khí → Hỗn độn chí bảo, + `grade_sub`, `natal`); sinh vật thêm `ckind`. Mỗi trục có `*_src` (name/type/grade/desc/owner/arc…) để biết độ tin cậy.
- Kết quả luật: hệ có ~77% item, ~76% công pháp, ~72% sinh vật (phần lớn item/công pháp dựa `owner`, yếu); `world` ~88% theo arc lần đầu xuất hiện; `tier` gán 1128 vật phẩm.
- Đợt A (LLM, user cho phép subagent): 1028 thực thể nhãn yếu có n_batches ≥ 2, 7 subagent Sonnet → `data/audit/b11/result_A01..A07.json` (high 300 / med 496 / low 232; subagent hầu như không mở chương, chỉ theo mô tả). Sửa tay Chưởng Thiên Bình (`result_Z_manual.json`, G-070). Đã ghép vào `entity_class` (`*_src = llm`, cột `conf`, `note`).
- Đã commit ba6c508 (script + kết quả; DB `pntt.db` không theo git — chạy lại `python3 tools/pha2_b11_classify.py` để dựng bảng `entity_class`).
- Đợt B: 5043 thực thể 1 lô, 13 subagent Sonnet (chỉ theo mô tả) → `result_B01..B13.json` (high 1151 / med 2554 / low 1338). Subagent hay đoán "pháp bảo tu sĩ cấp cao = linh bảo" → luật ghép: chỉ `conf high` được NÂNG `tier` so với luật (med/low giữ cấp luật, tối đa Pháp bảo); vật phẩm/công pháp không nhận hệ "Linh".
- Kết quả cuối (6421 thực thể, 6074 có nhãn LLM): item hệ 1913/3895 (còn lại phần lớn là vật trung tính = không hệ), tier 1587 (Pháp khí 480, Pháp bảo 933, Cổ bảo 64, Phỏng chế 26, Linh bảo 20, TTLB 13, Huyền thiên 44, Tiên khí 2, Hỗn độn 5); technique hệ 1066/1278; creature hệ 1003/1248.
- Kết quả LLM khoá theo (etype, tên) chứ không theo id → chạy lại B4 (id đổi) không mất nhãn. Luật gộp Chưởng Thiên Bình đã ghi vào `data/audit/entity_merges.json`, có hiệu lực ở lần chạy lại B4→B10 (G-070).
- Chạy lại B4→B11 (sau K5): B4 giờ cấp **id ổn định** (dùng lại id trong DB cũ; id bị gộp → `data/pha2/ent_redirects.json` → bảng `ent_redirect`, web 301). Gộp Chưởng Thiên Bình: 4 id (i00338, i03258, i03323, i03834) → i00097; mọi bảng khác giữ nguyên số dòng; B6 sạch. Ngoại hình i00338 chuyển sang i00097.
- Chống spoiler: B11 tính mốc lộ từng trục (`lineage_ro`, `world_ro`, `tier_ro`) — nhãn "nặng" chỉ hiện khi văn bản đã nói rõ (vd bình nhỏ thần bí: Hỗn độn chí bảo lộ ở ro 2356). Web: tên gọi khác lộ theo lần đầu TỪNG tên được nhắc (`Meta.name_first`; trước đây theo thực thể); ghi chú `extra` (phẩm cấp, chủ) lọc theo mốc (`entities.extra_ro`, B4 mới ghi).
- Web: `/thuc-the` có bộ lọc Phẩm cấp / Nhóm (sinh vật) / Hệ / Giới kèm số đếm, nhãn trên thẻ; trang chi tiết có nhãn bấm được (mở danh sách đã lọc); conf low hiện dấu "?". Theo góp ý user: bộ lọc phân loại chỉ hiện ở tab đúng loại (Vật phẩm: Phẩm cấp/Hệ/Giới; Công pháp: Hệ/Giới; Sinh vật: Nhóm/Hệ/Giới), không ở Tất cả/Địa danh/Thế lực. Bỏ hệ "Linh" (user chốt: là nhóm sinh vật, không phải đạo thống): linh thú → Yêu (tên có dấu hiệu chân linh → Chân linh), linh trùng/kỳ trùng/khác → trống hệ; sinh vật: Yêu 487, trống 386. Code: `web/db.py` (`cls_of`, `cls_filters`, `entities_list(flt=)`, `ent_redirects`), `web/app.py` (`ent_url`), `_m.html::cls_tags`, CSS cuối `site.css`.

### ✅ 2026-12-19 — Tương tác 2 người + Ngoại hình
- [x] Quan hệ: bấm đường nối → cột chi tiết liệt kê mọi sự kiện cùng tham gia (`event_participants`, gộp `group_id`) + ghi nhận quan hệ (note, quote) theo chương, cắt theo mốc đang xem; API `/api/cap.json?a=&b=` (`db.pair`)
- [x] Ngoại hình: nhãn luôn hiện ("Không có mô tả" khi trống) ở trang nhân vật, trang vật phẩm/sinh vật, cột chi tiết Quan hệ; mới nhất + "Các mô tả trước" (`db.looks`, macro `look_row`)
- [x] Trích xuất bổ sung ngoại hình (16 subagent Sonnet, B10): 350 mô tả cho 310 đối tượng → bảng `appearances`; chạy lại sau B9
- [x] Deploy prod 2026-12-19. Từ macOS: `PNTT_KEY=~/.ssh/thuyengiay_ed25519`, và cần lệnh `sha256sum` (macOS không có; dùng shim `shasum -a 256`)

### ✅ 2026-12-18 — Sửa trang Truyền thừa (G-061)
- [x] Cờ `heirloom`: `data/pha2/heirlooms.json` (44 vật, Opus rà 232 vật) → B9 `mark_heirlooms` → `web/db.py::chain_order` chỉ lấy vật có cờ; `entity()` chỉ có `n_owner` cho vật có cờ
- [x] Nhãn độ chắc: "chắc chắn / không chắc chắn", bỏ " · suy ra" khỏi mũi tên (`web/templates/chain.html`)
- [x] Con trỏ `pointer` thay `help` ở Hành trình (`.j-reg/.j-seg`) và nút trung tâm biểu đồ Quan hệ (`.nd.c`)
- [x] 20 vật UNSURE: đã duyệt, đều loại (lý do trong `heirlooms.json`)
- [x] Lỗi dữ liệu Opus tìm: `data/audit/entity_merges.json` (5 cặp gộp, B4) + `data/audit/owner_fixes.json` (14 sửa, B5 `apply_fixes`); chạy lại B4→B5→B6→B8→B7→B9, B6 không lỗi; phần còn lại G-062
- [x] Rà kỹ G-062 theo văn bản chương: Hư Thiên Đỉnh đủ chuỗi, tách vật gộp nhầm, 5 tên `generic`, 9 bản ghi đảo chiều, 0 nút 'chưa rõ' giữa chuỗi, `_same_owner` bỏ ngoặc; `owner_fixes.json` 47 sửa; heirloom 44 tên (+Bình Sơn Ấn, −Đại Diễn Quyết)
- [x] Quy ước: truyền thừa chỉ tính đổi chủ hoàn toàn (bỏ mượn/giữ tạm), chủ không rõ hiện '?', chưa chắc → suy luận + 'không chắc chắn'; còn 36 chuỗi
- [x] G-063: quy tắc 'không chắc chắn' cho cái chết (`death_low`), sửa 3 phát hiện chết sai, 'Đã chết ở ch.', thẻ 'nhân vật'
- [x] Local chạy bằng `.venv` cố định (tạo 2026-12-20, Python 3.12, `web/requirements.txt`, có trong `.gitignore`)
- [x] Rà 139 mốc chết (Opus): 23 sửa, gộp 3 / tách 2 nhân vật; B3 id ổn định + chuyển hướng id đã gộp (G-064); còn 132 mốc chết
- [x] Menu: Hành trình · Quan hệ · Dòng thời gian · Cảnh giới; Truyền thừa vào Tra cứu
- [x] G-066: Quan hệ mở từ trang nhân vật nhảy đúng arc; file tĩnh có `?v=mtime`
- [x] Dòng thời gian: tiêu đề trục 'Chương (số gốc) →', ~10-12 vạch, lưới dọc; nền chia theo 10 arc (thay 22 dải vùng đất), rê chuột làm nổi cột arc + nhãn 'ch. X · arc · vùng đất Hàn Lập'
- [x] Deploy lại DB + code (2026-12-19)

### ✅ 2026-12-18 — Web wiki (SSR)
Quyết định: SSR bằng Python FastAPI + Jinja2, đọc thẳng `data/pntt.db` (mở `mode=ro&immutable=1`), 1 worker, cache trong tiến trình; không Redis/Postgres. "Đã đọc đến chương N" lưu cookie, máy chủ chỉ trả dữ liệu ≤ N. Đổi giao diện = sửa template/CSS + restart, không build. Máy chủ: `deploy/SERVER.md` (Docker, container riêng `pntt-wiki`, thêm `pntt.caddy`, nạp lại bằng `caddy reload`). Rủi ro: G-054.
- [x] B9 `tools/pha2_b9_web.py`: 13 index + bảng `web_char` (970 nhân vật, chương tử vong theo quy tắc B7); chạy lại sau B1/B7
- [x] Khung `web/`: `app.py` (route), `db.py` (truy vấn, mốc L = max read_order có goc_est ≤ N), `templates/`, `static/` (site.css theo mockup, graph.js/css chuyển từ mockup)
- [x] Trang: Hành trình, nhân vật (+ danh sách lọc không dấu), thực thể (5 loại), arc, chương (chỉ tóm tắt; toàn văn đọc ở trang ngoài qua `PNTT_READ_URL`), tìm kiếm (tên + FTS có/không dấu), Quan hệ (/api/quan-he.json cắt theo mốc)
- [x] Chạy thử local: `python -m uvicorn web.app:app --port 8000` (từ gốc dự án); mọi route 200, mục sau mốc hiện thông báo khoá + nút mở
- [x] Bố cục full-width; trang Hành trình dựng lại theo mockup (`static/journey.js`, `db.journey(N)`): vạch quét, zoom (Ctrl+lăn, nhấp đúp, kéo, chip arc, bản đồ thu nhỏ), vừa một màn hình, cuộn bắt điểm 0 → khít → Các arc
- [x] Nút "← Quay lại" ở mép phải hàng tiêu đề trang chi tiết; quay về Hành trình khôi phục đoạn zoom + vị trí cuộn
- [x] Đổi tên PNTTWIKI; menu Hành trình · Nhân vật · Quan hệ · Thực thể · Arc
- [x] Trang Nhân vật dựng lại theo mockup `timeline.html` (dòng thời gian); sửa mở `/quan-he#id` cho nhân vật khác Hàn Lập (G-057)
- [x] Menu theo mockup + nhóm "Tra cứu" (Nhân vật · Thực thể · Arc); trang `/canh-gioi`, `/truyen-thua`, `/dong-thoi-gian`, `/arc`; hộp thoại chọn chương khi chưa có cookie
- Chạy local: `.venv/bin/python -m uvicorn web.app:app --port 8000` (`python3` của máy là 3.14, không có uvicorn; không `--reload`: kẹt khi chạy nền, G-058); sửa `.py` thì khởi động lại
- [x] Deploy: `deploy/deploy.sh` (Dockerfile, compose, `pntt.caddy`) → https://pnttwiki.io.vn; `--no-db` chỉ code. Chi tiết máy chủ: `deploy/SERVER.md`
- [x] Công khai, không toàn văn (link ngoài `PNTT_READ_URL`), trang `/dmca`
- [ ] Bảo mật/tải/chống tấn công còn lại (G-059), nội dung DMCA chưa khớp site (G-060) ⏸ chờ user quyết

### ✅ 2026-12-18 — Pha 2
Quy mô vào: 3.785 tên nhân vật, 1.861 địa danh, 942 thế lực, 4.521 vật phẩm, 1.575 công pháp/thần thông, 1.487 sinh vật, 323 cảnh giới, 3.175 sự kiện, 10.946 state_changes, 3.495 quan hệ, 2.118 mạch truyện.
Ý tưởng visualization (5 góc nhìn, mockup dữ liệu giả định): canvas https://claude.ai/artifact/Df1d1qqoptAKL1rQeTop4q — B7/B8 phục vụ phần này. Bản dựng lại từ file export (HTML thuần, không bundler, trang Quan hệ viết bằng JS thuần): `design/mockup/` → artifact https://claude.ai/artifact/CBeDzXU9PqRj2NHBgXWhfd. Màn Quan hệ đã chuyển sang dữ liệu thật: `tools/mockup_graph_data.py` (từ `data/viz/`) → `design/mockup/graph-data.json` (362 nhân vật liên thông với Hàn Lập, 1.254 quan hệ); bố cục 3 cột (dòng thời gian 10 arc · đồ thị cuộn hiện dần · chi tiết đối tượng giữa); bấm ai cũng ra đủ quan hệ tới hết arc đang xem. Vấn đề dữ liệu: G-055.
- [x] B0 `tools/pha2_b0_chapters.py` → `data/pha2/chapters_ordered.json`: 2.377 chương, số gốc phủ 1-2446, không đi lùi.
- [x] B1 `tools/pha2_b1_db.py` → `data/pntt.db` (không commit, có `.gitignore`): `chapters`, `chapter_goc`, FTS5 có dấu + không dấu (`fold()`: bỏ dấu, đ→d).
- [x] B2 `tools/pha2_b2_realms.py` → bảng `realms`, `realm_alias` (+ `data/pha2/realm_aliases.json`): 88,4% lượt nhận diện, cột `reliable` loại giả/phong ấn/phân thân/sắp đột phá/tin đồn.
- [x] B3 `tools/pha2_b3_characters.py`: 6.671 mục → 3.633 nhân vật (970 tên riêng, 2.663 cách gọi chung theo cảnh). User chọn duyệt ngay bằng subagent: `pntt-audit` B3, 5 agent Sonnet (`tools/pha2_b3_tasks.py` → `data/audit/b3/`), gộp bằng `tools/pha2_b3_merge_results.py` → `data/audit/char_merges.json` (204 quyết định; áp dụng high/medium; 1 mâu thuẫn bỏ merge).
- [x] B4 `tools/pha2_b4_entities.py` → bảng `entities` (8.708: 1.541 địa danh, 740 thế lực, 3.900 vật phẩm, 1.278 công pháp, 1.249 sinh vật); cây địa danh 1.074 có parent, 951 biết giới; 32 loại vật phẩm hàng hoá cờ `generic`.
- [x] B5 `tools/pha2_b5_facts.py`: relations (nhóm su/than/dong/thu/member/owner/other), events (+311 nhóm nối ranh giới lô), state_changes (gắn realm, value_id, audit death_wrong), plot_threads, concepts, chapter_summaries. Nối tên→id ≥97%.
- [x] B6 `tools/pha2_b6_check.py`: 0 lỗi toàn vẹn; truy vấn mẫu, chống spoiler theo số gốc chạy đúng.
- Chạy lại toàn bộ: B0 → B1 → B2 → B3 → B4 → B5 → B6 → B8 → B7 (B3 trước B4 vì B4 đọc tên nhân vật). Dùng `python` (không phải `python3`) + `PYTHONIOENCODING=utf-8`.
- [x] B7 `tools/pha2_b7_export.py` → `data/viz/` (không commit): meta, journey, characters, relations, events, items, entities; mọi bản ghi có `ch` = số gốc. Hạn chế: G-052.
- [x] B8 `tools/pha2_b8_arcs.py` + `data/pha2/arcs.json` (định nghĩa tay) → bảng `arcs` 10 arc + `chapters.arc_id`: Thất Huyền Môn 1-146, Hoàng Phong Cốc -349, Loạn Tinh Hải -593, Lạc Vân Tông -898, Đại Tấn và phi thăng -1261, Thiên Uyên Thành -1420, Các đại lục Linh giới -1749, Hợp Thể và Ma kiếp -2010, Ma giới -2142, Đại Thừa và phi thăng -2446.
- ✅ 2026-12-18: lọc rác diễn đàn ở B1 (`clean_text`, 2.736 dòng) và nạp hồ sơ nhân vật (`character_profiles`, `profile` trong characters.json) — G-006, G-053 đóng.
- Tồn đọng sau Pha 2: (2) có thể dời arc cuối theo Quyển 11 = gốc 2176 (G-052); (3) chuẩn hoá địa danh/vật phẩm, phân lại quan hệ "khác", duyệt `death_ch` (G-051, G-052); (4) đóng các gap Pha 2 đã xử lý nhưng còn mở: G-002, G-036, G-041, G-043, G-044, G-045, G-047, phần nhân vật của G-011/G-018.

### ✅ 2026-12-18 — Bổ sung nguồn ngoài: in 15, 1229, 2223, 2225 (+ số gốc)
- Ghi `goc_numbers` vào overrides.json; G-048 đóng. Pha 1 + bổ sung nguồn hoàn tất, sẵn sàng Pha 2.
- Nối phần thiếu chương in 15 (seq 15), chèn câu ở in 1229 (seq 1222), sửa in 2225, vá một phần in 2223 (còn cụt "Bảo Hoa liếc m"); lô 0010-0019 cập nhật; 407/407, 0 lỗi nghiêm trọng. Chưa commit.

### ✅ 2026-12-18 — Nạp chương mất 2247, 2285 và 2427
- Thêm 2026-12-18: seq 2442 (in 2427, after_seq 2419) nạp xong; không còn chương mất hoàn toàn. Còn có thể thiếu một câu ở chương in 1229 (seq 1222, dòng 299-301); nguồn user dùng số chương lệch (1228 của user = in 1182 của ta).
- Xong: `data/chapters/2440.txt` (in 2247, Tâm Tư Của Tử Linh) và `2441.txt` (in 2285, Cuộc chiến với Tu La Thù (4)); `overrides.json` → `inserted_chapters` (after_seq 2240 và 2277); thêm vào `index.json` và manifest; trích xuất 2 lô bằng Sonnet; `check_extract.py` 406/406, 0 lỗi.
- 2026-12-18: khôi phục chương in 2144 (seq 2138, từng chỉ có link ảnh) từ bản user dán; G-046 đóng. Còn nghi: chương in 1229 thiếu một câu, bản dán 2247/2285 có thể thiếu cuối; mục lục Việt/Trung xem G-047.
- Pha 2: thứ tự truyện của seq 2440 và 2441 lấy từ `inserted_chapters.after_seq`, không phải số seq.

### ✅ 2026-12-17 — Rà soát toàn bộ Pha 1
- Xong: kiểm máy móc, kiểm liên kết, sửa 365 mục, chạy lại 2105-2109/2348-2353/2354-2359, phát hiện và loại khối lặp seq 1808-1870 (G-036).
- Xong G-037: bổ sung state_changes 119 lô seq 1-799 (829→3104 mục).
- Bổ sung phần sau truyện (G-039): 6 lô thử (x2.6) + 50 lô seq 804-1082 (469→1.268, x2.7) + 30 lô seq 1083-1252 (394→841, x2.1) + 30 lô seq 1253-1442 (505→971, x1.92) + 50 lô seq 1443-1749 (691→1.480, x2.14); 0 lỗi nghiêm trọng. Đợt 5: 107 lô seq 1750-2439 (1.306→2.910, x2.23), 0 lỗi nghiêm trọng. Xong 273/273 lô.
- Xong 2026-12-17: G-041 (seq 2420 trùng 2419 → skip_seq; quote seq 2312 sửa theo nguyên văn).
- Xong 2026-12-17: G-042 (chạy lại 1467-1473, 1578-1583).
- Xong 2026-12-17: commit 6342b5a; pntt-audit chế độ A (G-043, data/audit/verdicts.json). B1 xong (G-044, links.json); B2 xong và đã sửa dữ liệu (G-045, conflicts.json). B3 để Pha 2.
- Việc kế (Pha 2, chưa bắt đầu): lọc `skip_seq` (G-036, 2278, 2420); tách thực thể trùng tên và chuẩn hoá tên (G-038, G-018, G-024, G-028, G-030, G-045); nối nhân vật B3; đọc `data/audit/links.json` (chỉ tin merge high) và `conflicts.json`; hai chỗ mất chương in 2247 và 2285 coi là thiếu thông tin (G-043); seq 718/739 nghi gộp, độ tin cậy thấp.

### ✅ 2026-12-17 — Pha 1 trích xuất (404/404 lô)
- Bước kế (chờ user chốt): bổ sung 2411-2416 (mật độ 8.3); chạy lại G-031/G-032 nếu cần; rồi `pntt-audit` chế độ A → B → Pha 2.
- 13 lô cuối 2371-2439 xong; 8 lô lệch nhiều đã chạy lại, 2 lô bổ sung độ phủ (G-034). Đợt 2256-2370 xong (20 lô). Đợt 2199-2255 xong (10 lô). Đợt 2110-2198 xong (15 lô). Đợt 1994-2109 xong (20 lô). Đợt 1658-1772, 1773-1875 và 1876-1993 xong (60 lô). Prompt đã thêm: tóm tắt ≥130 ký tự, ghi rõ nếu chương lặp (nên giữ). Máy này dùng `python3`. Phần dưới là quy trình chung, vẫn áp dụng.

- Kết quả ở `data/extract/`; lô chưa làm: `python tools/next_batches.py 20`. Lô lỗi thì xoá file hỏng và giao lại.
- Prompt agent nên thêm câu (G-017): "tạo mục riêng cho MỌI nhân vật, vật phẩm, linh dược, tài liệu, công pháp, thần thông, cảnh giới, địa danh, thế lực được nêu tên, kể cả chỉ nhắc qua; ghi state_changes cho mọi lần lộ/đổi cảnh giới, đổi chủ vật phẩm; mục explicit phải có quote đúng chương". Nhắc agent không thêm khoá ngoài schema.
- Sau mỗi đợt, đo mật độ (số mục/10KB văn bản); dưới khoảng 10 thì xem lại lô đó.
- Lô chứa seq 2278: bỏ qua (bản sao seq 2277). Xem `data/audit/overrides.json`.
- Prompt agent phải có câu: "Chỉ đọc đúng các file này; kiểm tra dòng đầu mỗi file và ghi đúng tiêu đề đó vào `title`." File >60KB: dặn đọc theo phần, ghi điểm nghi gộp chương (kèm số dòng) vào `boundary.ending_note`.
- Sau mỗi đợt: `PYTHONIOENCODING=utf-8 python tools/check_extract.py` + quét so số trong `title` với dòng đầu `data/chapters/NNNN.txt` (G-014, chưa đưa vào tool) → cập nhật STATUS, changelog, gaps.
- Gặp `rate_limit` (giới hạn 5 giờ): chờ reset rồi chạy lại các lô chưa có file.
- Bộ kiểm tra an toàn báo "no verdict": lỗi tạm thời, thử lại đúng lệnh một lần.
- Sau Pha 1: `pntt-audit` chế độ A → B → Pha 2 (xem overview.md).

### ✅ 2026-11-20 — Khởi tạo agent-logs
- Chuyển nội dung `PROGRESS.md` sang `agent-logs/` theo chuẩn trong `CLAUDE.md`.

### 🚧 2026-12-20 — Dòng đời D1 (công cụ + chạy thử)
- `tools/pha2_b14_life.py tier D1 [list|N]` dựng `task_D1_<id>.json` (D1 >=20 lô 40 đối tượng; D2 10–19, D3 5–9, D4 2–4); kết quả `result_D1_<id>.json`, nạp bằng `load` (rebuild life_events từ mọi result_*.json).
- Thử 3: Nam Cung Uyển 31 mốc (~121k token), Đề Hồn Thú 19 mốc (~78k), Phong Lôi Sí 8 mốc (~55k, mỏng). Ước D1 đầy đủ ~3,4 triệu token.
- Cảnh báo hints: `summary_mentions` lẫn nhân vật cùng tên khác (sư tỷ Nam Cung Uyển ở seq 770–813, Tần Tố Nhi giả dạng); agent đã tự loại, cần dặn rõ trong prompt D1.

### 🚧 2026-12-20 — Dòng đời B14: D1 + nửa D2
- [x] D1 (>=20 lô): 40 đối tượng gồm 3 thử; D2 lượt 1–2: 48 đối tượng. Kết quả `data/audit/b14/result_D1_*`, `result_D2_*`; kiểm quote bằng `tools/check_b14.py` (0 sai)
- Cách chạy: `pha2_b14_life.py tier D2 N` tạo task_D2_*; mỗi agent Sonnet làm 2 đối tượng, 12 agent/lượt (tránh giới hạn 5 giờ); xong → `check_b14.py` → `pha2_b14_life.py load`; resume bằng cách chạy `tier D2 list` (tự bỏ đối tượng đã có result)
- Prompt `tools/b14_prompt.md` đã thêm mục "Bổ sung (đợt D)": cảnh báo hint lẫn tên, bảo vật đọc kỹ, tránh chương trùng
- Chương trùng không có trong DB (vd 1829–1870, 1813, 2420): dùng seq có trong bảng chapters; đã sửa tay i00012 (1848→1929)
- Nhóm gộp "Huyền Thiên chi bảo", "Thông Thiên Linh Bảo", "Túi linh thú" là khái niệm chung, không phải 1 vật (xem G-079)
