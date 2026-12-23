# Khung nhân vật chibi (hình tĩnh)

date: 2026-12-23
state: IN_PROGRESS
commit: cdde527

## Mục tiêu
Bộ nhân vật vẽ đơn giản, dùng chung một khung, khác nhau ở màu da, tóc, râu, áo. Làm hình tĩnh trước, chưa làm hình động.

## Phát hiện
- Hàn Lập: da hơi ngăm, thanh bào, tướng mạo bình thường (ch. 1035, 1712, 2179).
- Ngân Nguyệt: tóc bạc, da trắng (ch. 1020, 1962); từng ở trong thân bạch hồ (ch. 598–602), bản thể là Ngân Nguyệt Lang.
- Nam Cung Uyển: cung trang trắng như tuyết (ch. 1167).
- Man Hồ Tử: áo lam, râu vàng cong, bước nặng ngàn cân (ch. 426). Chưa thấy đoạn tả màu tóc.

## Quyết định
- User tạm chốt khung A (Búp bê); giữ mọi phương án B–G trong `ve_nhap.py`, C và F đủ 4 nhân vật trong `ve_nhan_vat.py`.
- Hàn Lập để tóc xoã. Nam và nữ đều vai xuôi (đã thử vai rộng và cầu vai, user không chọn, bảng thử đã xoá).
- Ngân Nguyệt có nét hồ ly: tai, ria, mắt xếch, đuôi, cổ lông trắng. Man Hồ Tử vóc lớn, râu tóc cùng màu vàng.
- Tay áo khung A: nét trong dừng ở nách, không kẻ lên vai; đai kín hai bên hông.

## Thay đổi quan trọng
- `design/k6-nhan-vat/ve_nhan_vat.py`: thêm nhân vật bằng cách khai báo trong `NV` (màu, kiểu tóc, râu, `vai` vóc lớn, `tran` tay trần, `ho` nét hồ ly) → `khung-a.svg`, `nhan-vat.svg`.
- Render PNG: `google-chrome --headless --screenshot`.
- Khung C, F chưa sửa phần tay và đai như khung A.
- Skill `pntt-ve` (`.claude/skills/pntt-ve/`): quy trình vẽ, `phieu.py` tra gốc gác từ DB (in số file chương, vì `ro` lệch `seq`), `render.sh`.
- `khung-a.svg` tự xuống hàng khi quá 4 người.
- Vẽ xong đợt 1 (8 người) trên khung A → `khung-a.svg/png` có 12 người. Thêm khoá `phu`, `mat`, `rau_kieu`, `co`. Vẽ xong chờ user góp ý.
- User góp ý đợt 1: Cực Âm bỏ tím, dùng lửa đen và hắc khí (ch. 400, 442, 463); Nguyên Dao đổi sang cung trang lục (ch. 1789), bỏ lửa quỷ; Khúc Hồn nón thấp; Băng Phượng thay đuôi (nhầm đuôi công) bằng cánh băng (ch. 1055, 1077). Quy tắc màu theo phe ghi ở skill.
- Theo ảnh phim user đưa: Cực Âm áo trùm xanh đậm, lửa xanh lá; vẽ thêm Huyền Cốt (thiếu niên, lửa xanh lam).
- User: hai người vẽ theo ảnh phim quá nhiều chi tiết → lược choàng vảy, khóa xương, khói, khuyên tai, giáp cổ. Ảnh phim chỉ lấy màu và dáng chính.
- Thêm khoá `co_ao` (8 kiểu cổ, chọn theo thân phận); Băng Phượng cánh một lớp, bỏ ngọc trán.
- User chọn Nguyên Dao áo đỏ, cổ chữ V (thay cung trang lục).
- Vẽ xong đợt 2 (7 người) → bảng 20 người. Quy tắc mới của user: ai thiếu thông tin hoặc không có điểm nhấn từ truyện thì ghi vào mục "Cần ảnh phim" của `ke-hoach.md` và hỏi user.
- Góp ý đợt 2: Lâm Ngân Bình theo ảnh phim (khăn trùm xanh ngọc, vương miện bạc); Nghiên Lệ chững chạc hơn Nguyên Dao; tách hai sắc vàng Mộ Phái Linh và Hướng Chi Lễ.
- Mộ Phái Linh theo ảnh phim: búi cao cài vàng, dây chuyền; màu áo giữ theo truyện (user dặn).
- Cực Âm thêm hình xăm trên trán, râu tóc xám (ảnh phim); Lâm Ngân Bình đổi sang ngân bào; user duyệt Tân Như Âm và Ngao Khiếu.
- Mộ Phái Linh bớt trang sức: bỏ dây chuyền, mão vàng thành một vòng cài trơn.
- Vẽ xong đợt 3, Linh giới (8 người) → bảng 28 người.
- Góp ý đợt 3: tai Mạc Giản Ly thu nhỏ; Thanh Nguyên Tử râu tóc bạc một phần.

### Râu tóc cùng màu, đợt 4
- User: râu và tóc phải cùng màu → `rau` = `toc` cho cả 7 người có râu.
- Vẽ đợt 4 (8 người Ma tộc, dị tộc), tổng 36. Nguồn từng chi tiết ở `design/k6-nhan-vat/ke-hoach.md`.
- Giữ nét bản thể khi vẽ dạng người (càng cua, đuôi cá sấu, cánh trùng), giống cách làm với Ngân Nguyệt; chờ user duyệt.
- User duyệt cách giữ nét bản thể; dặn để ý số chi tiết và tầm vóc. Thu chênh lệch chiều cao cả bộ từ 74–118% về khoảng 80–112% (Man Hồ Tử, Khúc Hồn, Đại Diễn, Hắc Ngạc, Lục Túc, Đoạn Thiên Nhận, Minh Trùng Mẫu); bỏ búa Hắc Ngạc, răng nanh và đinh tán Đoạn Thiên Nhận, gân cánh Minh Trùng Mẫu.

### Lượt lớn 100 người
- User yêu cầu chạy một lượt khoảng 100 nhân vật. Vẽ hết nhóm từ 10 lô, nhóm 7–9 lô và 13 người 6 lô → tổng 136 hình, chia 5 bảng mới. 36 người cũ giống hệt từng byte SVG.
- Tách `bo_phan.py` (tóc, mặt, râu, lớp áo ghép tự do) để 100 người không trùng nhau; nguồn ở `nguon-luot-lon.md`.
- 7 người không vẽ vì truyện không tả; 15 người thiếu điểm nhấn, ghi ở mục "Cần ảnh phim".
- Phong Hi: tóc bạc → tóc xanh. DB ghi "đầu bạc" do hiểu nhầm mũ quan bạc (ch. 528); ch. 1195 tả rõ "mái tóc xanh". Hồ sơ ngoại hình trong DB có thể sai, cần mở chương gốc khi màu tóc mâu thuẫn.

### Rà lại lượt lớn (user: "chú ý 1 số nhân vật bị giống nhau")
- Đối chiếu chương gốc, sửa: Hắc Phượng (áo đen, cao; trước là áo trắng, nhỏ), Càn lão ma (tóc hoa râm, khí che mặt), Lục Cực (mặt giáp kín), Địa Huyết (mặt tối, huyết vụ), Thạch Côn (giáp vàng), Thiết Long (chuỳ đen), Vạn Thiên Minh (bỏ ria), Lý Hóa Nguyên (DB gán nhầm câu tả của Hồng Phất). Mộc Thanh da đen là đúng (ch. 1408).
- Tách các nhóm giống nhau, chủ yếu nữ tu áo sáng tóc đen và nam tu chải ngược: kiểu tóc, tay áo, váy hai màu, hoa văn gấu áo, ba dáng cánh. 36 người đầu không đổi.
- User chê đầu bị bóp méo ở 14 người → bỏ hẳn phép kéo giãn đầu (`bop`), mọi người dùng lại tỉ lệ đầu chuẩn của khung A.
- Ngụy Vô Nhai (user góp ý): tóc râu xám hoa râm, thêm độc xà đen xanh rêu (độc công, ch. 782, 813).

### Lượt 50 người (tổng 186)
- User yêu cầu "50 người tiếp theo": chọn người từ 3 lô trở lên có tả ngoại hình, đối chiếu chương gốc; chi tiết chỉ có trong DB được ghi rõ ở `nguon-luot-lon.md`. Bảng 2, 3, 5, 6 không đổi.
- Thêm bộ phận ở cuối `luot_lon.py` (sừng đơn, song kiếm, phất trần, quải trượng, mặt khô lâu, mặt nạ sói, tay cụt, đuôi và tai thú...). Tách lại Thanh Tiểu, Bạch Mộng Hinh, Phùng Chẩm vì giống người khác.
- Diệu Hạc (user góp ý quá trẻ): vẽ lại dạng trung niên ở ch. 544, trước khi đoạt xá; dạng trẻ là ch. 1099.
- Ô Sửu (user muốn man rợ hơn): tóc xù, mắt đỏ, hàm xương che cằm; làm thêm bản chuỗi xương để user so.
- Báo Lân thú: bản thể là báo vàng hai sừng xanh biếc (ch. 1968), hoá nữ đồng sau độ kiếp (ch. 1967).
- DB gán nhầm ngoại hình thêm vài chỗ: G-116.
