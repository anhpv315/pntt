# Vẽ bảo vật K8: khung mới, hạng A, B và đầu hạng C

date: 2026-12-30
state: IN_PROGRESS
commit: -

## Mục tiêu
Phân loại vật phẩm theo độ phổ biến, bổ sung khung dáng còn thiếu, vẽ lần lượt hạng A, B, C và để user duyệt trên trang local.

## Quyết định (user)
- Không tự thêm hoa văn khi truyện không tả. Tra chương gốc trước, thiếu mới suy luận và phải nói rõ.
- Thân vật tô phẳng, hạn chế vệt bóng; aura quanh vật giữ rõ, không tràn ô, không đè lên nét.
- "Diễm" là quầng sáng nhòe dáng lửa, không vẽ ngọn lửa đặc. Sét mảnh, có nhánh, không chấm tròn ở gốc.
- Chắn phi kiếm là thanh thẳng ngắn, hai đầu bầu nhẹ (khung 01, áp cho mọi kiếm).
- Ưu tiên giữ khung gốc rồi tô màu; phù chỉ là lá phù với phù văn, không vẽ thêm hình; bỏ chi tiết rườm rà.
- Mẫu chưa đạt thì đưa tối thiểu 3 phương án trên trang local kèm ô góp ý.
- Bỏ khung 47 Linh khí (không phải đồ vật), để trống số.

## Phát hiện
- Tên gọi dễ gây vẽ sai: Phạm Thánh Chân Phiến là mảnh đồng, Hư Thiên tàn đồ là khăn gấm, Trấn Ma Tỏa là hộp gỗ, Kim Khuyết Ngọc Thư là trang rời, Tử Vân Đấu là lưới, Hỗn Nguyên Bát là pháp bảo tròn đạp dưới chân.
- Số chương trong DB có chỗ lệch số file; trong mã, "DB ch." là chi tiết chưa mở lại chương gốc.
- Mục nghi trùng hoặc không phải đồ vật: G-152, G-153, G-154.

- Hạng D: Hoa Lam là giỏ trúc, Ích Lôi Tán là dù bạc nhỏ, Lôi Giao Tiễn là kéo, Hoàng Lật Hoàn là viên thức ăn chim, Tu La Tâm là đá đỏ có lỗ. Mục trùng và không vẽ: G-155, G-156, G-157.

## Thay đổi quan trọng
- Vòng 14, 15: vẽ nốt hạng C (`hang_c2.py`, `hang_c3.py`), sửa theo góp ý; vòng 16: hạng D 197 món (`hang_d1.py` đến `hang_d3.py`). Trang lướt gọn: `khung_chon.LUOT`.
- `design/k8-vat-pham/`: `khung_moi.py` (khung 34-56), `hang_a.py`, `hang_a2.py`, `hang_b1.py` đến `hang_b5.py`, `hang_c1.py`; mỗi file sinh PNG và SVG cùng tên.
- `phan_loai.py` sinh `phan-loai.tsv` (3.703 món); `ke-hoach.md` là checklist các bước.
- `chon_server.py` + `khung_chon.py`: trang duyệt, lưu `chon-khung.json`; `vong-1/` đến `vong-13/` giữ góp ý và bản cũ từng vòng (`khung_chon.py` nạp bản cũ từ đây, không xoá).
- Hạng E: 3.182 món khai báo trong `hang-e/khai/*.tsv`, subagent vẽ, subagent khác audit; `hang_e.py` dựng hình, `khung_phu.py` thêm khung phụ, `luot_e.py` là trang lướt chia theo lô.
- Ngự Phong Xa: thuyền nâu cam (user chọn). Gộp 9 cặp trùng trong DB (K8-1 đến K8-9 ở `data/audit/curate.json`), bỏ dòng trùng khỏi danh sách vẽ hạng C, D.
- Vòng 17: user báo nhiều hình hạng E không theo khung đã có. Nguyên nhân: `khung_phu.py` vẽ dáng mới cho vật đã có hình duyệt, audit chỉ so với khung phụ. Đã lấy lại hình duyệt (mảnh đồng, truyền tống trận, bình phong, mai rùa, tên, vảy, cát, châm, dù, ao, tráo, tỳ bà), đưa phủ, lệnh bài, xa, quạt, cỏ, kim loại về khung chính.

## Gộp vật trùng hạng E (G-158)
- Đối chiếu 54 nhóm nghi trùng, gộp 48 nhóm (58 mục). Hư Thiên đỉnh, Càn Lam Đỉnh, Bạch Tê bội và hai tòa cực sơn gộp về mục chính ở hạng cao hơn.
- Thánh Sào (i02150) gộp vào Tiểu Thần Sào (i02134), không phải Thần Sào: ch.1456 nói rõ đó là vật phỏng chế.
- Không gộp vì khác vật hoặc chỉ cùng bộ: Hỏa xà phù (ch.189/850), Hám địa phù và Hãm Địa Phù, Thần Sào chính phẩm, ba khối và bốn khối Thánh Chuyên, cờ xanh và năm cờ nhỏ, núi ba màu (ch.2193 của người khác, ch.2420 của Hàn Lập).
- `luot_e.py` ẩn các id đã gộp theo `ent_redirects.json`; danh sách còn 3.124 món.

## Chốt 18 câu hỏi hạng E (G-159)
- Thêm khung phụ: canh_trung (cánh bọ), ky_tu (phù văn phát sáng), te (tượng tê giác), lan_giap (dáng Hoàng Lân Giáp). Cột khung nhận dạng `30+50+07+09` để vẽ nhiều vật khác loại trong một hình.
- Bỏ vẽ Bạch Liên (chiêu thức) và Chân linh bản nguyên (năng lượng). Thanh La chuyển thành bóng vật.
- Gộp thêm K8-58, K8-59 (DB trước khi gộp: `data/pntt.db.bak-k8g159`): Âm La phiến là Âm La Phiên (ch.843, 848); Huyền Thiên Như Ý tàn phiến là Huyền Thiên tàn nhận (ch.1952 gọi "Huyền Thiên Như Ý Nhận"), không phải quạt.
- Thanh La (i01747, ch.1160): user chốt giữ bóng vật có dấu hỏi. Người dịch chú nguyên văn 青镂 và không rõ là vật gì.
