# Kế hoạch vẽ vật phẩm (K8)

Lập 2026-12-30. Số liệu: `python3 phan_loai.py` (danh sách từng món: `phan-loai.tsv`). Xếp khung tự động theo tên, rà tay lại khi mở từng lô.

## Phân loại theo độ phổ biến (số lô truyện nhắc tới)

| Hạng | Số lô nhắc | Tổng | Có khung | Chưa có khung / chưa rõ dáng | Có khung nhưng thiếu mô tả |
|---|---|---|---|---|---|
| A rất phổ biến | ≥ 10 | 49 | 21 | 28 | 3 |
| B phổ biến | 5–9 | 98 | 45 | 53 | 4 |
| C thỉnh thoảng | 3–4 | 117 | 37 | 80 | 12 |
| D ít | 2 | 213 | 68 | 145 | 28 |
| E chỉ một lần | 1 | 3.226 | 1.213 | 2.013 | hầu hết |

## Nguyên tắc vẽ (user đã chốt)
- Gọi hàm khung K8, không dựng dáng mới khi đã có khung.
- Tra chương gốc trước, ghi seq vào docstring; thiếu mới suy luận và nói rõ.
- Không tự thêm hoa văn khi truyện không tả. Màu phẳng, hạn chế vệt bóng; aura quanh vật giữ rõ, cùng tông vật.
- Nét chữ, hoa văn trên thân: mảnh, đọc được khi thu nhỏ.

## Các bước
- [x] Bước 0: 33 khung + 8 món mẫu của Hàn Lập
- [x] Bước 1: hạng A có khung, 14 món `hang_a.py`, đã chốt hết
  - Huyền Thiên tàn nhận, Ma Tủy Phi Đao, Hỗn Nguyên Xích, Ngọc Như Ý, Minh Hồn Châu, lôi châu, Kim Cương Tráo, Nguyên Hợp Ngũ Cực Sơn, Quỷ La Phiên, Hắc Phong Kỳ, Thất Diễm Phiến, Thiên ngoại ma giáp, Thần Phong Chu, Mặc Linh Thánh Thuyền
- [ ] Bước 2: hạng B có khung, 45 món, 3 lô đã vẽ hết (`hang_b1.py`, `hang_b2.py`, `hang_b3.py`); chốt 44/45, Ngự Phong Xa chờ vòng 14 ⏸
  - 2a binh khí + châu + hoàn + kính; 2b đỉnh, chung, bát, bình, sơn, phiên, phiến, đồ; 2c sa, thuẫn, áo, chu, trận
- [x] Bước 3 (làm trước theo yêu cầu user): khung mới 34-56 đã chốt và gộp vào `khung.png`, bỏ 47 Linh khí
  - Linh dược / cây quả 55, khoáng / vật liệu 55, đan dược 39, phù lục 26, dịch / tửu / trà 25, lửa / lôi 23, ngọc giản / sách 21, lệnh bài 8, dây / khóa 8, yêu đan 6; Phong Lôi Sí làm khung đôi cánh
- [ ] Bước 4: vẽ hạng A, B chưa có khung (81 món, trừ khôi lỗi đã làm ở K7 và mục khái niệm không vẽ); hạng A `hang_a2.py` chốt đủ 23; hạng B `hang_b4.py` chốt đủ 25, `hang_b5.py` chốt 19/25; chờ vòng 14 ⏸
- [ ] Bước 5: hạng C, D (330 món), bù mô tả trước cho món thiếu; lô 15 món; hạng C: lô 1 chốt 23 món (`hang_c1.py`), 88 món còn lại đã vẽ (`hang_c2.py`, `hang_c3.py`), user đã lướt vòng 15, sửa 4 góp ý; hạng D vẽ 197 món (`hang_d1.py`, `hang_d2.py`, `hang_d3.py`), 13 mục không vẽ (`hang_d3.BO`), 3 khôi lỗi thuộc K7; chờ user lướt vòng 16 ⏸
- [ ] Bước 6: hạng E dựng từ bảng khai báo `hang-e/khai/01-27.tsv` bằng `hang_e.py`: 3.182 món đã vẽ và audit (2.926 hình, 133 bóng vật, 123 mục không phải đồ vật), 44 khôi lỗi thuộc K7; ⏸ chờ user lướt (`luot_e.py`) và trả lời 18 câu hỏi
- [ ] Bước 7: xuất web, đặt mốc chương hiện hình, deploy (user duyệt)

Mỗi lô: tra chương và lập phiếu, vẽ, soi phóng to, user duyệt, rồi ghi log.

## Không vẽ thành vật (đề xuất, chờ user)
Thông Thiên Linh Bảo (tên cấp bậc), Hỗn Độn Vạn Linh Bảng (bảng xếp hạng), Nguyên Từ Thần Quang, Phá Diệt Pháp Mục (thần thông).

## Cần rà trước
- Kiền Lam Băng Diễm và Kiềm Lam Băng Diễm là hai mục trong DB, nghi cùng một vật.
