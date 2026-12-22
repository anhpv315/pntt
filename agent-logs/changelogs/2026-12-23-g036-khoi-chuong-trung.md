# G-036: dọn dữ liệu khối chương trùng seq 1808-1870

date: 2026-12-23
state: IN_PROGRESS
commit: -

## Mục tiêu
Làm nốt G-036 theo kế hoạch `2026-12-23-ke-hoach-g036-k3.md`: DB không còn dấu vết khối trùng, rà G-027/028/030, deploy DB.

## Phát hiện
- Ngoài 2 event #2246, #2247 (`end_seq` 1808), còn plot_thread #1627 (lô 1864-1869, "Cuộc truy sát Hàn Lập")
  lọt lọc vì `opened_chapter` null — các bảng khác không có mục không ghi chương từ lô trong khối.
- Quét mọi cột số/văn bản/JSON: chỉ còn nhãn lô 1807-1812, 1870-1875 (hợp lệ), số in trong tiêu đề chương,
  `extra_ro` là read_order (seq 1871 = ro 1808) nên không phải lỗi.
- Nhân vật của G-028/030 (Thiết Long, Phi Nha, Lực tôn giả, huyết bào thiếu niên…) chỉ còn lần nhắc từ lô ≥1882.

## Quyết định (tự quyết, đã ghi gaps)
- Chương kết thúc rơi vào skip → lùi về seq hợp lệ gần nhất (1807), không quy đổi sang chương tương ứng ở khối 1871+.
- Lô nằm trọn trong `skip_seq` bị bỏ cả lô trong B5.

## Thay đổi quan trọng
- `tools/pha2_b5_facts.py`: `clamp()` cho `end_seq` của events/relations; bỏ lô nằm trọn trong skip.
- DB local (sửa trực tiếp, không chạy lại B5 để giữ B14/B16): #2246/#2247 `end_seq/end_ro` = 1807; xoá plot_thread #1627.
  Sao lưu trước khi sửa ở scratchpad (tạm). B6 nghiệm thu không lỗi; web local 200.
- gaps: G-036 → 🟡 chờ deploy; ghi chú G-027 (còn phần 1785), G-028, G-030.
- Deploy DB: chưa chạy được (bị chặn quyền trong phiên), chờ user cho phép chạy `deploy/deploy.sh`.
