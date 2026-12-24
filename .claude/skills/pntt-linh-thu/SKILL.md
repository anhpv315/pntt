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
- Web: `tools/xuat_linh_thu.py` (bảng `HINH`, cần mốc hiện hình chống lộ truyện; cần Pillow, máy hiện chưa có).

## Bài học (2026-12-25, user chê "làm rất ẩu")
Bản đầu đợt 2 đổi màu khung rồi dán chi tiết: đầu thứ hai đặt rời sau lưng, lửa/bọt/cánh/mắt bay lơ lửng, vũ khí đứng cạnh tay, đầu hổ mình ưng vẽ thành mèo dán cánh, mô tả chương gốc không đọc (mộc viên thú lông trắng cầm gậy vàng mà vẽ nâu cắm lá). Mọi bước dưới đây để tránh lặp lại.
- `cat()` kẻ lại viền của CẢ đường bao (thân khung 01 gồm cả đuôi mảnh): bộ phận phủ lên (đuôi xù, cánh) phải chèn SAU lớp cat, nếu không viền cũ hiện đè lên.
- Mắt/chi tiết thêm vào đầu: chèn ở cuối nhóm đầu, không chèn trước mõm (mắt khung vẽ sau mõm sẽ đè mất).
- Số chương ở phiếu là read_order, file `data/chapters/NNNN.txt` là seq: tìm file bằng `grep -l "<tên>" data/chapters/*.txt`.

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
Trong file vẽ gọi `ghep.soi(<scratchpad>/soi, LO['<lô>'])` để chụp riêng từng con gấp đôi, rồi mở TỪNG ảnh bằng Read. Không báo xong khi mới nhìn bảng thu nhỏ. Với mỗi con kiểm:
- [ ] Đọc lại phiếu: đủ mọi chi tiết truyện tả (số đầu, đuôi, cánh, màu, vật cầm)?
- [ ] Mỗi bộ phận thêm có chỗ nối với thân? Che chỗ nối mà vẫn thấy khe hoặc viền thừa?
- [ ] Không có gì lơ lửng cách thân (lửa, bọt, mắt, tia, khói)?
- [ ] Hoa văn không tràn ra ngoài đường bao, không đè mắt, mặt?
- [ ] Vật cầm nằm trong tay?
- [ ] Màu khung cũ không sót (tay, bụng, chân stroke)?
- [ ] Che tên vẫn đoán được loài; đặt cạnh con cùng khung không lẫn?
- [ ] Tự hỏi: con vật thật/đúng truyện có vậy không?

### 5. Commit, gửi user
- Mỗi lô xong: commit + push ngay (user không kiểm được máy nhà).
- Gửi đường dẫn PNG, nêu chi tiết tự thêm, con thiếu mô tả (cần ảnh phim), chỗ phân vân.
- Góp ý một con: chỉ sửa con đó. Thử phương án: file riêng, không ghi đè bản chốt.
- Ghi lỗi mới gặp vào mục "Bài học" ở trên nếu là lỗi kiểu mới.

## Giới hạn hiện tại
- Chưa có khung dáng người cho quỷ thi, khôi lỗi người, cự nhân (G-132); đang chờ user chốt dùng khung chibi nhân vật (`design/k6-nhan-vat`, skill `pntt-ve`) hay làm khung riêng.
- Máy chưa có Pillow: `tools/xuat_linh_thu.py` không chạy được cho tới khi cài.
