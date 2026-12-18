# Nạp hai chương mất (in 2247, 2285)

date: 2026-12-18
state: DONE
commit: 4f81978, f9d51ca, 65da42f, 4eb7634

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

## Chương in 2427 (seq 2442)
- User cung cấp bản gốc; nạp `data/chapters/2442.txt`, `inserted_chapters` after_seq 2419, lô `2442-2442` (trích xuất tay, không subagent): 4 nhân vật, 8 state_changes, 4 sự kiện. `check_extract`: 407/407, 0 lỗi; B1/B2 xong, 0 mâu thuẫn. Chưa commit phần này.

## Khôi phục chương in 2144 (seq 2138)
- File chỉ có link ảnh (G-046); thay bằng văn bản user cung cấp, sao lưu bản cũ, ghi `overrides.json` → `restored_chapters`, cập nhật lô 2134-2140 thủ công (không subagent). `check_extract`: 407/407, 0 lỗi; 4 quote >15 từ là có sẵn từ trước.

## Bổ sung nguồn ngoài (agent tìm nguồn, bao-cao.md)
- Chương in 15 (seq 15): nối phần thiếu từ hoathinh3d.vn (3.869 → 7.203 ký tự), lô 0010-0019 cập nhật: tóm tắt, +3 key_points, +5 nhân vật (Vạn Kim Bảo, Trương Đại Lỗ, Mã Vân, Tôn Lập Tùng, Lưu thiết đầu), +1 sự kiện, +1 state_change; Vương đại bàn first_chapter 16→15.
- Chương in 1229 (seq 1222): chèn câu hỏi lại của Hàn Lập sau câu hỏi Kim Cương Quyết. Chương in 2225 (seq 2219): sửa "thơm n" → "thơm ngon". Chương in 2223 (seq 2217): vá "Cổ Đạo h/uynh…am" → "Cổ Đạo huynh, bảo sao lại am hiểu"; còn cụt "Bảo Hoa liếc m".
- Đối chiếu 4F: các tiêu đề nguồn ngoài ở gốc 1814-1875 đều có sẵn ở seq 1750-1807 (in 1756-1813); không mất nội dung, G-036 giữ nguyên. In 2247, 2285, 2200 đã xác minh đủ.

- Đợt 3: hetushu (bản Trung) xác nhận 1229, 2144, 15, 2223, 2225, 2247, 2285, 2200; ghi `overrides.json` → `goc_numbers` (số gốc cho 17 seq gộp/lệch). Kiểm trên bản in: Hắc la/Tề Thiên La (seq 1749-1750), Ma Dơi (2) trong seq 1871, Thí dược thỏ (seq 22), Kích Đấu gộp trong seq 262: đều có, không thiếu.
- Số gốc cho mọi seq: `tools/build_goc_map.py` (DP căn chỉnh tên với `muc_luc_goc.txt`, mốc cứng `goc_numbers`) → `data/audit/goc_map.json`; thêm mốc seq 430 = gốc 439-443 (Quỷ Vương 1-5); mọi số gốc 1-2446 đều có seq nhận. Không cần agent ngoài cho seq 1323-1325 (= gốc 1385-1387). Còn 4 seq conf none (445, 446, 1404, 1513).
- Đợt 2 (bao-cao-2.md): lưu `data/audit/muc_luc_goc.txt`; chương in 2223 đã đủ câu "Bảo Hoa liếc mắt về phía lão già rồi lạnh nhạt trả lời."; xác nhận Ma Dơi gộp 1876-1877, Kinh hồn định = gốc 24, Chiến huống = gốc 265+266. Số gốc các chương gộp D1-D11 có tên và câu đầu trong báo cáo (chưa nạp vào overrides).

## Kế hoạch Pha 2
- Đã lập kế hoạch B0-B6 (chi tiết ở current-state.md); chưa bắt đầu.

## Còn lại
- Bản dán có thể thiếu vài dòng cuối. Còn thiếu một câu ở chương in 1229 (seq 1222). Pha 2: chuẩn hoá 'Tử Sắc'/'Ngũ Sắc Khổng Tước', sắp thứ tự theo `inserted_chapters`.
