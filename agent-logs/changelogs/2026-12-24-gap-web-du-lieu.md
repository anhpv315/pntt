# Xử lý gap nhóm Web, vận hành và Dữ liệu hiển thị

date: 2026-12-24
state: DONE
commit: 8b6890f

## Mục tiêu
Làm lần lượt các gap G-059, G-108, G-054, G-080 và G-055, G-067/076/077, G-119, G-095, G-116, G-125.

## Phát hiện
- Mạng quan hệ sai do ba nguyên nhân: vai trò nằm trong ghi chú của bản ghi "khác"; một số bản ghi chủ - tớ ngược chiều; luật chọn nhóm bỏ qua chủ - tớ nên một dòng "kẻ thù" át hàng chục dòng.
- "huynh đệ" luôn xếp vào Sư môn, kể cả anh em ruột (Hàn Chú).
- G-095, G-116 đã hết trên web từ trước, chỉ còn nguồn hoặc ghi chú cũ.

## Quyết định
- Sửa quan hệ ở `relations_fix.json`, khoá theo (batch, tên, chương, ghi chú) chứ không theo id, để dựng lại DB vẫn áp được.
- 82/83 cạnh thêm là suy từ sự kiện chung nên ghi `kind: inferred`.
- Giữ cache trình duyệt 1 ngày, đếm bù bằng beacon chỉ gửi khi trang lấy từ cache.

## Thay đổi quan trọng
- Công cụ mới: `tools/db_sync.sh`, `deploy/compose.rieng.yml`, `web/static/dem.js`, khoá `hinh-id.json`.
- `pha2_b16_curate.py hidden` áp thêm `relations_fix.json` và `looks_add`. Dựng lại từ `data/pntt.db.bak-g055` ra đúng DB hiện tại.
- Tạo `.venv` cố định để chạy web ở máy.
- Đã deploy 2026-12-24, kiểm web thật đạt; DB ở máy và trên web trùng hash.

## Bổ sung: Đệ nhị Nguyên Anh Hàn Lập (commit e241331, đã deploy)
- User đổi quyết định "không vẽ Ma Anh": đổi tên c00225 và dùng hình bản sao Hàn Lập, áo giản dị.
- Hình hiện từ ch. 1253, lúc nó điều khiển khôi lỗi mang dung mạo Hàn Lập; cơ sở: "giống Hàn Lập như đúc" (seq 1890).
