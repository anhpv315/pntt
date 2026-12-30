# Bảo vật Hàn Lập và bộ hoa văn cổ

date: 2026-12-30
state: DONE
commit: 7ba74f45

## Mục tiêu
Vẽ 8 bảo vật của Hàn Lập trên khung K8; dựng bộ hoa văn cổ dùng chung cho vật phẩm.

## Quyết định (user)
- Aura luôn ôm theo dáng vật và cùng tông với vật (hàm `hao()`), không dùng đĩa tròn. Ngoại lệ: Bát Linh Xích có vầng sen nhạt phía sau.
- Phong Lôi Sí theo cánh Hàn Lập Lạc Vân Tông: tách hai cánh, lớp nâu đè lên lông xanh, lông xanh ngắn, sét phóng từ gốc cánh.
- Thanh Trúc Phong Vân Kiếm là bộ kiếm, sống giữa là cây trúc. Hư Thiên Đỉnh màu đồng xỉn, aura vàng đồng (truyện tả thanh quang, không sửa ngược về xanh).
- Tam Diễm Phiến ba màu vàng, bạc, hồng (seq 956), ký tự phù ngẫu nhiên. Chưởng Thiên Bình nửa trên thuôn dài, hoa văn cuộn.
- Hoa văn: khối liền một màu, ít nét, phải rõ khi thu nhỏ. Hoa: sen, cúc xoay. Sóng: cuộn liên tiếp chân đặc, vảy nước. Đã loại: hoa năm cánh, sóng lớn đơn, lá đầu tròn.

## Phát hiện
- Huyền Thiên Trảm Linh Kiếm có hai dạng: gậy gỗ vàng hoa văn xanh (seq 1341-1469) và kiếm xanh có hàng phù văn (seq 1568, 1656 trở đi); đang vẽ dạng kiếm.

## Thay đổi quan trọng
- `design/k8-vat-pham/`: `mau_han_lap.py` (8 món, `hao()`, bộ ký tự `PHU`), `van_may.py` (6 mẫu mây), `hoa_la_song.py` (2 hoa, 4 lá, 2 sóng); mỗi file sinh ra PNG và SVG cùng tên.

Các vòng sửa sau và quyết định thay thế: xem `2026-12-30-ve-bao-vat-hang-a-b-c.md`.
