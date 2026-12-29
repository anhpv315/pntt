# Bù dữ liệu nội dung tồn đọng

date: 2026-12-29
state: DONE
commit: 46e5438a

## Mục tiêu
Xử lý tồn đọng về nội dung trong gaps.md bằng subagent.

## Phát hiện
- G-039, G-065 đã xong/không phải lỗi nhưng còn để mở.
- Web dùng khía cạnh `mat2` cho mắt, không có `mau`/`dau` (prompt giao việc ghi sai, đã quy đổi khi gộp).

## Quyết định
- Bỏ mục x00155 seq 1250 (sói trắng của người khác).

## Thay đổi quan trọng
- B14: thêm dòng đời cho 9 đối tượng.
- curate.json looks_add: +70 mục; b13/result_06.json: Lục Dực Sương Công mốc 1157 bốn cánh.
- Chưa deploy.

## Đợt 2: rà soát và đóng gap
- Sửa 230 quote/số chương, viết lại 48 tóm tắt, xoá 3 quan hệ sai, gộp/tách thực thể, sửa 119 sự kiện có consequences lưu sai dạng (pha2_b5_facts.py).
- Rà độc lập ngoại hình: bỏ 6, sửa 4 (khớp quote chưa đủ, phải kiểm đúng đối tượng).
- SQL ngoài curate: data/audit/ra-soat/dong-gap.sql (chạy lại nếu dựng DB từ B5).
- Vật phẩm (G-067, G-076, G-077) để phiên sau. Chưa deploy.

## Đợt 3: quyết định của user
- Gộp: Thiên Hỏa vào Hỏa Điểu, quả thực vào Trảm Linh Kiếm, Sơn Nhạc vào Kim Mao; gỡ Lâm Hiên; ẩn Huyền Thiên chi bảo. Quy tắc: danh tính suy luận không gộp.
- Nạp phần bù vào DB (tools/pha2_bu_lo.py), nối place_id cho dòng đời, hồ sơ ca chờ chốt.

## Đợt 4
- Áp các ca chốt (U-4 đến U-12, U-S1, U-S2), bỏ A171, G-049 không tính tầng công pháp; còn Côn Bằng.
- Côn Bằng gộp về c00280. Tiêu chí: có linh trí, sống theo tộc, tu luyện = nhân vật; còn lại là linh thú/trùng.

## Đợt 5: G-072, G-014
- 8 subagent đối chiếu 1.544 nhãn; chỉ áp high/med (624). Loader B11 áp đủ kết quả có cờ `soat`.
- check_extract.py kiểm tiêu đề chương. Đề Hồn gộp vào x00002, ẩn "Ô Long" (vật phẩm trích nhầm).
- Khôi phục linh thú Côn Bằng (x00042) song song với nhân vật c00280 (user: giữ cả hai).
