# Tương tác 2 người + Ngoại hình

date: 2026-12-19
state: DONE
commit: aded8c6

## Mục tiêu
1. Trang Quan hệ: bấm đường nối giữa 2 người → xem mọi lần gặp, tương tác của 2 nhân vật.
2. Mục "Ngoại hình" cho nhân vật và vật thể; trống thì ghi "Không có mô tả".

## Phát hiện
- Tương tác 2 người dựng được từ DB sẵn có: `event_participants` (sự kiện cùng tham gia) + `relations` (note, quote). 1.140 cặp có quan hệ, 740 cặp có sự kiện chung.
- Nhân vật đã có `character_profiles.appearance` (603/969 tên riêng). Vật phẩm/sinh vật: schema Pha 1 không có trường ngoại hình → cần trích xuất bổ sung (G-067).
- Lỗi 404 khi bấm đường nối ở local: server cổng 8000 chạy từ trước khi thêm route; sửa `.py` phải khởi động lại uvicorn (G-058).

## Quyết định
- Panel cặp nằm ở cột chi tiết trang Quan hệ, cắt theo mốc chương đang xem (còn bao nhiêu mục sau mốc thì ghi chú); API `/api/cap.json?a=&b=` cắt theo cookie.
- Bổ sung ngoại hình bằng 16 subagent Sonnet (user đồng ý): đối tượng = vật phẩm/sinh vật ≥3 lô (bỏ cờ generic) + nhân vật tên riêng chưa có appearance; mỗi đối tượng ≤5 đoạn văn quanh tên (3 chương đầu + rải đều), lọc chương bằng FTS5.
- Kết quả lưu bảng riêng `appearances(ref_id, ro, text, source)`, không đổi schema Pha 1.

## Thay đổi quan trọng
- `web/db.py`: `pair()`, `looks()`, `_has_table()`, `LOOK_ETYPES`; đồ thị thêm trường `lk` (ngoại hình theo chương).
- `web/app.py`: route `/api/cap.json`.
- `web/static/graph.js/.css`: chọn đường nối bằng khoảng cách tới đoạn thẳng (≤9px, hover làm đậm), panel "Tương tác 2 người"; cột chi tiết có "Ngoại hình".
- `web/templates/_m.html`: macro `look_row` (mới nhất + "Các mô tả trước"), dùng ở `char.html`, `ent.html`.
- `tools/pha2_b10_tasks.py` → `data/audit/appearance/task_NN.json`; `tools/pha2_b10_appearance.py` nạp `out_NN.json` → bảng `appearances`. Kết quả: 771/771 đối tượng có trả lời, 350 mô tả cho 310 đối tượng (170 vật phẩm, 77 sinh vật, 63 nhân vật); phần còn lại văn bản không tả ngoại hình.
- Thứ tự chạy lại: … → B9 → B10 (`python tools/pha2_b10_appearance.py`).
