# Nạp hai chương mất (in 2247, 2285)

date: 2026-12-18
state: DONE
commit: -

## Mục tiêu
Lấp hai chỗ mất chương thật của G-043 bằng bản gốc user cung cấp, nạp như Pha 1.

## Quyết định
- Khoá `seq` là số file, không dùng số lẻ: gán seq 2440 (in 2247) và 2441 (in 2285), nối sau seq cuối; vị trí truyện ghi ở `data/audit/overrides.json` → `inserted_chapters` (`after_seq` 2240 và 2277).
- Giữ seq 2278 trong `skip_seq` (bản sao 2277).

## Thay đổi quan trọng
- Thêm `data/chapters/2440.txt`, `2441.txt`; cập nhật `data/index.json`, `data/batches/manifest.json` (+2 lô `2440-2440`, `2441-2441`).
- Trích xuất bằng 2 subagent Sonnet (skill pntt-extract): 2440 có 7 nhân vật, 6 state_changes; 2441 có 2 nhân vật, 3 creatures, 4 techniques, 4 state_changes. `check_extract.py`: 406/406, 0 lỗi nghiêm trọng.

## Còn lại
- Bản dán có thể thiếu vài dòng cuối. state_changes mỏng (chưa chạy bổ sung kiểu G-039). Seq 2420 (in 2427) vẫn mất, chưa có bản nguồn.
