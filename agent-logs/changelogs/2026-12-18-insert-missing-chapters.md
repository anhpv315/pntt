# Nạp hai chương mất (in 2247, 2285)

date: 2026-12-18
state: DONE
commit: 4f81978, f9d51ca, 65da42f

## Mục tiêu
Lấp hai chỗ mất chương thật của G-043 bằng bản gốc user cung cấp, nạp như Pha 1.

## Quyết định
- Khoá `seq` là số file, không dùng số lẻ: gán seq 2440 (in 2247) và 2441 (in 2285), nối sau seq cuối; vị trí truyện ghi ở `data/audit/overrides.json` → `inserted_chapters` (`after_seq` 2240 và 2277).
- Giữ seq 2278 trong `skip_seq` (bản sao 2277).

## Thay đổi quan trọng
- Thêm `data/chapters/2440.txt`, `2441.txt`; cập nhật `data/index.json`, `data/batches/manifest.json` (+2 lô `2440-2440`, `2441-2441`).
- Trích xuất bằng 2 subagent Sonnet (skill pntt-extract): 2440 có 7 nhân vật, 6 state_changes; 2441 có 2 nhân vật, 3 creatures, 4 techniques, 4 state_changes. `check_extract.py`: 406/406, 0 lỗi nghiêm trọng.

## Rà soát và bổ sung (không dùng subagent)
- `audit_extract.py`: 0 lỗi nghiêm trọng, 19 quote khớp chính xác; rút quote 16 từ ở 2440. `find_dup_chapters.py`: hai chương mới không trùng.
- Đọc mẫu đối chiếu nguồn, sửa lỗi agent ở 2440: xoá state_change bản đồ Khấp Linh đổi chủ (nguồn chỉ cho xem; seq 2243 Hàn Lập tự dùng bốn miếng gạch), bỏ `leader` Lam Dĩnh của Quảng Nguyên Trai (không có trong văn bản), điền `opened_chapter`, ghi note các state_change nhắc lại.
- B1 (`links.json` → `inserted_links`): nối 2440 với sự kiện seq 2240-2241; 2441 với trận lão già họ Dịch 2276-2283. B2 (`conflicts.json` → `inserted_chapters_review`): 0 mâu thuẫn thật.
- Bổ sung state_changes thủ công: 2440 thành 9 (Tử Linh được tự do, tặng bí thuật/đan dược, Bảo Hoa giữ kín tin, Hàn Lập tìm bí thuật), 2441 thành 9 (Chân Huyết Thánh Cầm, bị giam/thoát, năm kiếm, hai ngọn núi); thêm item 'Bí thuật ma công và đan dược'.

## Còn lại
- Bản dán có thể thiếu vài dòng cuối. Seq 2420 (in 2427) vẫn mất, chưa có bản nguồn. Pha 2: chuẩn hoá 'Tử Sắc'/'Ngũ Sắc Khổng Tước', sắp thứ tự theo `inserted_chapters`.
