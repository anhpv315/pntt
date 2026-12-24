# G-118: rà toàn bộ ngoại hình trong DB bằng worker

date: 2026-12-24
state: DONE
commit: 6b255ce

## Mục tiêu
Kiểm từng mệnh đề ngoại hình (`appearance_parts`, 5.373 mệnh đề / 1.780 nhân vật) có tả đúng người, đúng chương; áp bản sửa vào DB và web; vẽ lại người đã vẽ bị ảnh hưởng.

## Phát hiện
- Bộ lỗi chuẩn (`data/audit/looks/loi-chuan.json`): phần lớn "lỗi đã biết" trong kế hoạch thật ra là DB đúng người, chỉ lệch chương (Triệu lão, Liễu nhi, Thiên Phong, Huyết Nhiên/Hắc Lân). Audit hình vẽ 12-23 kết luận sai 2 chỗ: Bích Ảnh bản thể đúng là lão già nhăn nheo áo xanh lục (s2332), Húc Thiên đúng là tiểu ảnh hắc bào (s1240).
- Máy định vị được câu nguồn cho 96% mệnh đề, nhưng xác định chủ thể bằng máy chỉ đạt recall 44% (truyện tả người ẩn danh rồi mới nêu tên). Vì vậy chuyển sang cách AI rà toàn bộ, máy chỉ định vị.
- `ro` của mô tả là chương đầu nhân vật xuất hiện trong lô, nên rất nhiều mệnh đề lệch 1–6 chương (lượt 1: 265/460).
- Lỗi gộp tên (G-119): Nam Cung Bình, "Nguyệt tiên tử" (Nghiễm Hàn Giới), "Đại trưởng lão Yểm Nguyệt Tông" là tên gọi khác của Nam Cung Uyển trong DB.

## Quyết định
- Gói việc rà mù: worker chỉ thấy tên, tên gọi khác, mệnh đề và đoạn nguồn ±1.500 ký tự, không thấy kết luận của máy. Mỗi task khoảng 75 mệnh đề, 76 task, người đã vẽ nằm ở t001–t045.
- Mục chuyển chỉ tự gán id khi khớp tên chính của nhân vật. Trùng alias hoặc trùng chính nhân vật thì đưa vào `chuyen-chua-ro.md` để chốt tay (`chuyen-chot.json`). Chưa chốt thì chỉ gỡ mệnh đề khỏi người sai.

## Thay đổi quan trọng
- `tools/audit_looks.py`: định vị câu nguồn (từ quy về lớp nghĩa + IDF), có `--gold`.
- `tools/looks_review.py`: pack / check (câu trích có thật) / status / fixes → `data/audit/looks/look_fixes.json`.
- `tools/pha2_b12_looks.py`: `apply_fixes` (gọi cuối `load`, hoặc chạy riêng bằng `fixes`) + bảng `look_src_hidden`. `web/db.py looks()` ẩn mô tả gốc đã gỡ và vẫn hiện nhân vật chỉ có mệnh đề được chuyển sang.

## Tiến độ
- Lượt 1 (t001–t008: Hàn Lập, Ngân Nguyệt, Nam Cung Uyển, Tử Linh, Đại Diễn Thần Quân): 460 mệnh đề, giữ 443 (265 trong đó lệch chương), sửa 2, chuyển 10, xoá 3, không rõ 2.
- Đợt t009-t016 xong. task 17/76 có kq; còn 59: t018 t019 t020 t021 t022 t023 t024 t025 t026 t027 t028 t029 .... Tổng look_fixes: {'giu': 605, 'sua_ro': 440, 'xoa': 6, 'khong_ro': 2, 'sua': 5, 'chuyen': 22} ; chuyển chưa có id 15 (chuyen-chua-ro.md)  — phần lớn giữ; chuyển: Lý Hóa Nguyên (nho sinh áo trắng 1215), Hướng Chi Lễ (Lý sư điệt 926), Nguyên Yểm (thanh niên = Hàn Lập 2239)
- Đợt t017-t024 xong. task 26/76 có kq; còn 50: t025 t028 t029 t030 t031 t032 t033 t034 t035 t036 t037 t038 .... Tổng look_fixes: {'giu': 1024, 'sua_ro': 618, 'xoa': 9, 'khong_ro': 2, 'sua': 8, 'chuyen': 27} ; chuyển chưa có id 20 (chuyen-chua-ro.md)  — chuyển: Diệp Dĩnh (thiếu nữ vũ y = lão tổ Diệp gia), Hắc Phượng Yêu Vương (Tiêu tiên tử là người khác, G-119)
- Đợt t025-t032 xong. task 32/76 có kq; còn 44: t033 t034 t035 t036 t037 t038 t039 t040 t041 t042 t043 t044 .... Tổng look_fixes: {'giu': 1308, 'sua_ro': 773, 'xoa': 12, 'khong_ro': 2, 'sua': 9, 'chuyen': 30} ; chuyển chưa có id 22 (chuyen-chua-ro.md)  — chuyển: Lôi Lan (Lan nhi), Hoàng Lương Linh Quân; xoá: Kim lão quái tóc xoăn (khớp bộ chuẩn G02); thêm 3 ca gộp tên vào G-119
- Dừng 2026-12-24 vì hết hạn mức 5 giờ: 43/76 task (2.945 mệnh đề). Giữ nguyên 1.932; sửa chương 938 (32%); sửa lời 11; chuyển 40 (27 chưa có id người nhận); xoá 18; không rõ 6. Lỗi nội dung (chuyển + xoá + sửa) khoảng 2,3%, chủ yếu ở nhân vật phụ và do tên gọi khác bị gộp nhầm (G-119). Nhân vật chính hầu như đúng.
- Task bị cắt chưa ghi kết quả (không có dữ liệu dở): t040, t045–t049. Các task t001–t044 đã có trong `kq/`, trừ t040.

## Lượt hai (2026-12-24)
- User yêu cầu rà kĩ các ca khó. Đọc lại toàn bộ mục không giữ của 43 task (6 không rõ, 40 chuyển, 18 xoá, 11 sửa) theo mạch cảnh; ghi `luot2.json` (22 mục, ghi đè lượt một).
- Lật: 6 chuyển thành giữ (Hướng Chi Lễ ×3, Linh Long, Nghiêm tiên sinh, Hoàng Lương Linh Quân), 6 xoá thành giữ (Hải Đại Thiếu, Phong Hi, Kim lão quái, Hô lão ma ×2, Mạc Giản Ly). Không rõ: 6 còn 1 (Phù lão áo vàng).
- Nguyên nhân: prompt chỉ cho tìm trong khoảng 7 chương; ví dụ "chuyển" trong prompt và 2 mục bộ chuẩn (G01, G02) tự nó sai. Đã sửa prompt (mục "Lần tuyến nhân vật"), bộ chuẩn, và `check` bắt khai `da_tra` với t040, t045–t076. Thêm lệnh `luot2`, `nghi`.
- Kiểm mẫu 100 mục "giữ" (75 mục có câu trích không nêu tên): 0 sai người, 2 sai lời (Hàn Ly, Nguyên Yểm, đã sửa ở luot2.json), 3 trích thiếu chi tiết. Phiên chính đọc lại 10 mục: khớp. Kết luận: không cần rà lại nhóm giữ; chạy tiếp t040, t045–t076.
- Đợt lượt hai + kiểm mẫu xong. task 43/76 có kq; còn 33: t040 t045 t046 t047 t048 t049 t050 t051 t052 t053 t054 t055 .... Tổng look_fixes: {'giu': 1935, 'sua_ro': 944, 'xoa': 14, 'sua': 15, 'chuyen': 36, 'khong_ro': 1} ; chuyển chưa có id 19 (chuyen-chua-ro.md) 
- Đợt t040, t045-t051 xong. task 51/76 có kq; còn 25: t052 t053 t054 t055 t056 t057 t058 t059 t060 t061 t062 t063 .... Tổng look_fixes: {'giu': 2393, 'sua_ro': 1070, 'xoa': 14, 'sua': 19, 'chuyen': 39, 'khong_ro': 1} ; chuyển chưa có id 21 (chuyen-chua-ro.md)  — phiên chính đọc lại 7 mục không giữ: đều đúng
- Đợt t052-t059 xong. task 59/76 có kq; còn 17: t060 t061 t062 t063 t064 t065 t066 t067 t068 t069 t070 t071 .... Tổng look_fixes: {'giu': 2901, 'sua_ro': 1148, 'xoa': 14, 'sua': 23, 'chuyen': 39, 'khong_ro': 1} ; chuyển chưa có id 15 (chuyen-chua-ro.md)  — 4 mục sửa đọc lại đều đúng; mẫu 10 mục giữ không nêu tên: 10/10 đúng người
- Đợt t060-t067 xong. task 67/76 có kq; còn 9: t068 t069 t070 t071 t072 t073 t074 t075 t076. Tổng look_fixes: {'giu': 3425, 'sua_ro': 1215, 'xoa': 16, 'sua': 24, 'chuyen': 39, 'khong_ro': 1} ; chuyển chưa có id 15 (chuyen-chua-ro.md)  — 594 mệnh đề: 591 giữ, 1 sửa, 2 xoá; 3 mục không giữ đọc lại đều đúng, mẫu 8 mục giữ khớp nguồn
- Đợt t068-t076 xong. task 76/76 có kq; còn 0: . Tổng look_fixes: {'giu': 4005, 'sua_ro': 1283, 'xoa': 17, 'sua': 26, 'chuyen': 40, 'khong_ro': 2} ; chuyển chưa có id 15 (chuyen-chua-ro.md)  — đủ 76/76 task; mục không giữ của đợt đã đọc lại nguồn, mẫu 32 mục giữ khớp nguồn
- **Áp vào DB (P3):** sao lưu `data/pntt.db.bak-g118`, chạy `pha2_b12_looks.py fixes`: 1283 sửa chương, 26 sửa lời, 25 chuyển người, 17 xoá, 15 gỡ tạm (người nhận chưa có mục riêng, chờ tách ở G-119), 0 không khớp. appearance_parts 7047 còn 7015; integrity ok. Sửa `apply_fixes` tra id qua `char_redirect` (c02757 đã gộp vào c03108 nên lần đầu lệch 3 mục).
- **G-119 tách/gộp:** `pha2_b16_curate.py` thêm tách theo tên (`names`), chuyển tên gọi khác (`aliases`), lệnh `strip`; `pha2_b14_life.py load` tự chạy thêm `strip`. Áp T43–T53, A53–A115, S1–S5 (chạy lại không đổi gì). Kết luận "Nam Cung Bình là người khác" bị lật nhờ s693. Sửa kèm: c00295 Triệu lão bị ghi chết nhầm (của c03641).
- **Áp lại ngoại hình** bằng `pha2_b12_looks.py load` sau khi tách/gộp: 1287 sửa chương, 26 sửa lời, 37 chuyển, 17 xoá, 0 không khớp, 0 mục chưa có người nhận; vài ca tách cũ (Âu Dương, Tiểu Hắc, Kim sắc đồng tử...) nay ngoại hình mới về đúng id.
- Chưa thử trang web thật (máy thiếu `fastapi`), mới thử hàm `web/db.py looks()`.
- Tách/gộp làm 10 nhân vật thiếu dòng đời B14: ghi G-120.
- **Vẽ lại (P4):** so ngoại hình với `.bak-g118` cho cả bộ đã vẽ: 46 người có câu tả đổi, phần lớn không ảnh hưởng hình; thêm các ca audit 12-23 bỏ nhầm vì lệch chương (Bích Ảnh, Húc Thiên, Linh Long, Kim lão quái, Liễu nhi). Vẽ lại hoặc vẽ mới 17, đổi tên theo đúng chủ 4, gộp 2 hình trùng (Huyết Thị vào Thiết La, Bất Diệt vào Mộng Tường). Bộ còn 584 người. Khai báo: cuối `bang_them.py`; nguồn: cuối `nguon-luot-lon.md`.
- Ba người vẽ khác điều user chốt 12-23 vì thông tin lúc đó sai (Bích Ảnh, Húc Thiên, Linh Long): `can-chot.md`, mục "Lật lại".

## Gắn hình lên web
- Mỗi người 1 file SVG riêng, tải lười ở danh sách, thay vì nhúng vào trang.
- Mốc hiện hình tính theo câu tả: trải ≤ 10 chương lấy chương cuối, dài hơn lấy chương đầu; hình dùng chi tiết lộ muộn (chân thân, hoá hình) thì đặt tay trong `MOC` của `tools/xuat_hinh.py`.
- Nền hình gần trong suốt (user chọn, thay nền giấy sáng); mỗi SVG có sẵn viền sáng mảnh ôm quanh người (`HAO` trong `tools/xuat_hinh.py`) để dùng được trên nền đen lẫn trắng.
- Đã deploy prod 2026-12-24 (code + DB); trả lại bản trước: `deploy/deploy.sh --rollback`.

## Hình bóng chung
- User chốt dùng hình bóng cho người chưa có hình. Ba dáng: nam, nữ, trùm áo (chưa rõ giới tính).
- 332 người dùng bóng; 59 mục để trống vì không có dáng người (thú, nhóm người, pháp tướng...): danh sách `KHONG_BONG` trong `tools/xuat_hinh.py`.
- Người có hình nhưng chưa tới mốc cũng dùng bóng, trừ khi gốc không phải người (bóng người sẽ lộ trước chuyện hoá hình).
- Hình bóng và nền mới đã deploy prod 2026-12-24 (`--no-db`).

## G-120, G-121
- Dòng đời 10 người (5 worker Sonnet): B14 đủ 100%.
- `curate.json` thêm hai mục: `gender` (sửa giới tính) và `not_char` (gỡ khỏi web), áp bằng `pha2_b16_curate.py hidden --write`.
- Vẽ thêm 42 người có câu tả (bảng 32–34), bộ hình 626 người. Tên trùng hoặc chỉ khác dấu phải gán tay trong `ID` của `tools/xuat_hinh.py` (đã gặp: Bạch Anh bị gán sang Bạch Ảnh).
- G-118, G-120, G-121 đóng; DB và 42 hình mới đã deploy prod 2026-12-24.

## Gộp cổ ma và G-122 (cuối ngày 24)
- A117: gộp 9 mục rời (c00460, c01526, c01633, c01653, c01680, c01696, c01722, c00209, c01780) vào c01763 Huyết Diễm. Căn cứ: s943 và s958 nói thẳng thanh niên giống Hàn Lập ở Diệp gia là cổ ma hoá thân; s976–977 cổ ma đi cùng quái nhân Diệp gia được thánh tổ gọi là Huyết Diễm; s998 Hàn Lập nhận ra đó là cổ ma trốn từ Trụy Ma Cốc; s1003 bị diệt.
- Theo user, Hàn trưởng lão chỉ là hình dáng nhất thời: để ở tên gọi khác, mục biến hình / cải trang và một mốc dòng đời; ngoại hình chính là hai đầu bốn tay. c01525 (chủ hồn) là kẻ khác, không gộp.
- `pha2_b16_curate.py`: thêm `relations_add`, `looks`, `profiles`, `states`, `states_add`; `strip` có `to_alias` và ghi chương chết; `merge` giữ mốc lộ sớm nhất khi trùng tên. Sao lưu: `data/pntt.db.bak-g122`.

## Hàn Lập bản Lạc Vân Tông
- `design/k6-nhan-vat/han_lap_lvt.py`: vẽ theo hai ảnh phim, user duyệt từng chi tiết. Áo choàng không tay xanh cổ vịt viền vàng, vai nhọn vát xuống nách, tay áo xanh lam tối, áo trong xanh da trời nhạt, dây lưng vàng nằm trong áo choàng, tóc rẽ ngôi lệch phải với hai lọn mái.
- User chốt làm hình hiển thị của Hàn Lập: `THAY` trong `tools/xuat_hinh.py` thay hình khi xuất web, mốc hiện vẫn từ chương 1.
- Bài học: để hở da ở thái dương thì đầu chibi trông như hói; tóc phải phủ kín thái dương.
- Đã deploy prod 2026-12-24 cùng DB A117 và G-122.
