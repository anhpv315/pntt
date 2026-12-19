# K5 — Thiết kế 2 theme Ngọc giản & Ma hoá

date: 2026-12-19
state: DONE
commit: 5fdfbde

## Mục tiêu
Đổi giao diện PNTTWIKI theo không khí phim: theme sáng **Ngọc giản** (mặc định) và theme tối **Ma hoá**, chuyển bằng switch trên thanh menu. Thiết kế trước trên canvas để user góp ý, rồi mới áp vào code.

## Quyết định (user đã duyệt)
- Canvas: https://claude.ai/artifact/BarW7tySfP1Mk4z9Mqhytw — nguồn: `design/k5-theme/` (`Page.dc.html` chứa toàn bộ token trong object `t`, hiệu ứng trong `<helmet>`).
- **Ngọc giản**: nền giấy cũ khô `#f4f1ea` + texture SVG feTurbulence 3 lớp (loang lớn/vừa/hạt, màu nâu khô, mờ) + bóng viền inset nâu khô (100px .50 / 26px .38) đặt ở vùng dưới header; thẻ `#fcfbf8` viền kép `#cfc3ad`; menu lục mực `#17372f`; chữ `#15302a`/`#2f4c45`/`#3f5a52`/`#4a655e`; tiêu đề mục lục đậm `#1d5550`; nhấn ngọc bích `#23735a`; ánh lục `#3fcf8e`. Nền có 2 khóm trúc màu Thanh Trúc Phong Vân Kiếm + sét vàng bám thân; 7 tia sét nhỏ vàng nhạt đánh chéo, rẽ nhánh, chớp lệch nhịp.
- **Ma hoá**: nền đen ám đỏ `#0a0809`, giữa gần đen thuần, sát viền đỏ thẫm (inset 160px đen .75 / 46px đỏ .45); khói rất nhẹ 7%; ánh dung nham đáy .22; header + thẻ **tối trung tính** (header `#15161c→#0d0e12`, thẻ `#18191f→#111216`, viền `#26272e`); chữ bạc `#ece6e2`; tiêu đề vàng sáng `#ffde70` không phát quang; logo `#ffd25a`; nhấn huyết hoả `#ff4a2a`; liên kết `#ff7a5a`; nền có 2 vết chém Huyết Ma Kiếm (lõi trắng vàng thẳng, lửa cuộn, ít sợi đỏ); tàn lửa bay.
- **Cảnh giới** (chung 2 theme, mỗi bậc 1 màu đặc + ánh mặt ngọc + viền sáng + quầng, mọi bậc đủ màu): `#f4f6f4` `#1fb35a` `#0c9a88` `#0a7fc8` `#1d4ce0` `#6a1fd6` `#b80f8e` `#d8121c` `#f5b000`.
- **Switch theme**: track bo tròn, nút tròn trắng chứa icon tô màu primary (mặt trời ngọc bích / trăng huyết hoả), trượt phải khi bật Ma hoá; track Ngọc giản gradient xanh nhạt, Ma hoá đỏ sẫm; quầng sáng cùng màu; `role="switch"`.
- **Menu đang chọn**: viên bo tròn, chữ màu nhấn (Ngọc giản `#bff3da`, Ma hoá `#ffde70`), nền + viền nhạt cùng màu; hover chỉ nền rất nhạt.
- Tiêu đề mục có gạch chân sáng sát chữ; vệt dưới tên nhân vật `margin-top:-7px`; nút "Quay lại" nền đặc màu thẻ.
- Mọi chuyển động tắt khi `prefers-reduced-motion`. Chữ đạt WCAG AA ở cả 2 theme.
- K1 (logo, icon) để sau; chỗ logo trên menu để trống.

## Thay đổi quan trọng (áp vào code)
- `web/static/site.css`: mọi màu qua biến; 2 bộ token theo `<html data-theme="ngoc|ma">`; nhóm biến dữ liệu: quan hệ `--su/--than/--dong/--thu/--other`, thực thể `--t-item/tech/beast/bug/place` (+`-bg`), giới `--w-*`, cảnh giới `--r0..--r9` (chung). Thêm switch `.theme-sw`, lớp nền `.tex` (texture cố định theo khung nhìn), `.stage` (bọc main + footer, bóng viền vào trong), `.fx` (trúc + 7 tia sét / 2 vết chém, dạng background-image nên chỉ tải ảnh của theme đang bật), `.motes` (tàn lửa, chỉ Ma hoá). Tắt chuyển động khi `prefers-reduced-motion`, ẩn khi in.
- `web/app.py::page`: `theme` lấy từ cookie (`ma` hoặc mặc định `ngoc`). `base.html`: `data-theme`, `meta theme-color`, font Noto Serif cho logo, switch `role="switch"` ghi cookie 400 ngày.
- `graph.css`, `graph.js`, `journey.js`, template `ladder/timeline/chain/graph/home`: bỏ màu ghi cứng; SVG trong `graph.js` tô bằng `style` (thuộc tính `fill/stroke` không nhận `var()`).
- `design/k5-theme/build_fx.py`: tách trúc, sét, vết chém, texture từ `Page.dc.html` ra `web/static/fx/*.svg` (CSS animation nằm trong SVG).

## Phát hiện / quyết định khi áp
- Trên web chữ nằm thẳng trên nền (canvas để trong thẻ) nên trúc/vết chém đè chữ khó đọc → giảm độ đậm (trúc .3/.22, vết chém ~.5) và ẩn ở trang Quan hệ. Chờ user xem (G-068).
- Thiết kế có 9 bậc; web còn bậc "Chân Tiên / Độ Kiếp trở lên" → tự chọn vàng sáng `#ffd84d` (G-068).
- Chữ trên thanh cảnh giới: trắng cho Nguyên Anh→Hợp Thể, đen cho bậc còn lại (Kết Đan đen thuần 4,88:1).
- Kiểm thử: venv tạm + Playwright dùng Chrome có sẵn; mọi route 200, không lỗi JS, chụp 2 theme các trang chính + mobile 390px; bấm switch → đổi ngay, cookie `theme=ma`, tải lại giữ theme.

## Sửa sau deploy (user góp ý trên prod)
- Theme bị nhảy về sáng khi chuyển trang (không tái hiện được trên Chrome): lưu thêm localStorage + áp trong `<head>` trước khi vẽ, cookie do server đặt (`POST /api/giao-dien`), đồng bộ lại khi trang lấy từ bộ nhớ đệm (`pageshow`).
- Switch ngắn lại 122px, chữ căn giữa phần trống, trượt chậm hơn (.55s).
- Vết chém Ma hoá mờ hơn (phải ~.32, trái ~.2).
- Ngọc giản: Phàm nhân `#dde1dc` (trắng xám) để không trùng nền trắng của Dòng thời gian; Ma hoá giữ `#f4f6f4`.
- Biểu đồ Cảnh giới: bỏ viền kép trong thẻ (dải nền xen kẽ che mất viền trong), chỉ còn viền ngoài (`--card-flat`).
- Thanh cuộn chung (`site.css`, biến `--sb-*`): rãnh gần như trong suốt, thanh nhạt, rê chuột đậm hơn, bấm giữ đậm hẳn (Ngọc giản nâu gỗ nhạt `#a8875f` theo ý user, Ma hoá xám nhạt `#8f8a88`, user chọn sau khi so với cam trầm). Bỏ `scrollbar-width/color` riêng ở `.tl`, `.detail`, `.chain-flow`, `.jarcs`, vì Chrome thấy thuộc tính chuẩn sẽ bỏ qua `::-webkit-scrollbar` và mất trạng thái bấm. Firefox chỉ nhận thuộc tính chuẩn: thanh mảnh, không đổi màu khi bấm.
- Đổi tên hiển thị theo ý user: Ngọc giản → **Thanh Trúc**, Ma hoá → **Huyết Ma** (switch, aria-label, title). Giá trị nội bộ giữ nguyên: `data-theme`/cookie `ngoc`, `ma`.
- Header gọn lại theo ý user: cụm "Đã đọc đến [ô số] / tổng [Lưu]" thay bằng 1 nút "Đã đọc đến **ch. N**", bấm mở hộp thoại sẵn có (điền sẵn N; nhập số + Enter hoặc chọn arc → khối → chương là lưu luôn). Ô tìm kiếm trên header có icon kính lúp ở đầu (đổi màu khi focus).
- Deploy prod lần 2 (2026-12-19, `--no-db`): gồm mọi sửa sau góp ý ở trên; kiểm tra prod: các trang 200, `POST /api/giao-dien` 204, bật Huyết Ma rồi chuyển trang vẫn giữ theme.
- Trúc nền Thanh Trúc có ngọn: thiết kế cắt thân ngang ở mép hình; `build_fx.py::tips` vẽ tiếp ngọn thuôn dài (đốt dưới hẹp dần vừa phải .5w → .34w theo góp ý user, đốt trên vuốt nhọn cong nhẹ) + vòng đốt + 4 lá non so le lệch một bên, theo hướng từng thân; giữ nguyên chi tiết trúc cũ; khung hình nới lên 160 đơn vị; CSS `.bb-r/.bb-l` chỉnh kích thước, vị trí (khóm phải dịch xuống để ngọn không bị header che).
- Deploy prod lần 3 (2026-12-19, `--no-db`): trúc có ngọn; kiểm tra prod: các trang 200, `fx/bamboo-*.svg` bản mới (viewBox -40 -200 440 700).
