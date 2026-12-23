# Kế hoạch kiểm và sửa ngoại hình gán nhầm trong DB (G-118)

Lập 2026-12-23 sau audit hình vẽ đợt 1. Chưa chạy.

## Vấn đề
Audit hình vẽ có 22 cờ báo nhầm. Nguyên nhân chia làm hai nhóm:

1. **DB gán nhầm hoặc ghi lệch** (khoảng 1/3). Ví dụ:
   - Câu tả của người khác cùng cảnh bị gán cho nhân vật: tóc bạc của Linh Long (ch. 957), bản thể "lão già áo lục" của Bích Ảnh (chương gốc không có), lửa lam của Huyền Cốt (ch. 421 không có), "nhỏ nhắn áo trắng" của Hắc Phượng Yêu Vương, áo trắng của Triệu lão, thủ trạc của Liễu nhi, tóc xoăn của Kim lão quái.
   - Số chương lệch 1–10: Huyết Nhiên và Hắc Lân ghi ch. 2257, thật ra ở 2259. Thiên Phong chân quân thật ra ở 884.
   - Danh hiệu dùng chung: "Hợp Hoan lão ma" là danh hiệu đại trưởng lão Hợp Hoan Tông. Người trẻ âm nhu đi cùng Đổng Huyên Nhi là Vân Lộ lão ma (lão tổ Hợp Hoan Tông, cha Đổng Huyên Nhi theo user), dễ bị lẫn. DB đang ghi quan hệ Vân Lộ ↔ Đổng Huyên Nhi là "khác", và "Vân Lộ huynh đệ hắc bào đại hán" cần kiểm lại; P3 nên kèm sửa `relations` cho các trường hợp user đã chốt.
2. **Công cụ audit đọc cả câu ngữ cảnh** (khoảng 2/3). Nguồn tóm tắt (`nguon-luot-lon.md`, phiếu) có nhắc người khác trong cảnh, ví dụ cha của Đồng Cảnh hay lão chủ tiệm cạnh Tiểu Hắc. Regex của `kiem_ve.py` bắt nhầm những câu đó. Đây không phải lỗi DB.

Đo nhanh: 414/2545 câu tả ngoại hình (16%) nằm ở chương không có tên hay tên khác của nhân vật. Trong đó 314 câu thì cả ±1 chương cũng không có tên. Đây chỉ là tín hiệu, chưa chắc là sai, vì truyện hay gọi "lão giả", "nữ tử". Dữ liệu này hiện lên web (mục ngoại hình, `db.looks`) nên lỗi ảnh hưởng cả web lẫn hình vẽ.

## Các pha
### P0. Công cụ `tools/audit_looks.py` (Sonnet, phiên chính)
Mỗi mệnh đề ngoại hình (theo cách tách của B12, gồm `character_profiles.appearance` và `appearances.text`):
- Tìm cụm từ khoá của mệnh đề (danh từ + màu, vd "tóc bạc", "áo xanh") trong chương `ro` và ±7 chương.
- Ở chỗ tìm thấy, lấy tên riêng gần nhất phía trước trong cùng đoạn (theo `character_names` của mọi nhân vật), xét cả đại từ nối tiếp ("hắn", "lão", "nàng").
- Phân loại:
  - `OK`: gần nhất là chính nhân vật.
  - `NGUOI_KHAC`: gần nhất là tên người khác.
  - `LECH_CHUONG`: chỉ thấy ở chương khác, ghi số chương đúng.
  - `KHONG_THAY`: diễn đạt lại, không tìm được nguyên văn.
- Ghi kết quả vào `data/audit/looks/co.json` kèm thống kê theo nhóm.

### P1. Chạy máy
Chạy trước cho 585 người đã vẽ, sau đó cho cả 1.716 nhân vật có ngoại hình. Báo số lượng theo từng loại.

### P2. Rà bằng AI, chỉ các mục bị cờ (rule 18)
- Chỉ rà `NGUOI_KHAC` và `KHONG_THAY`. Mỗi lượt ≤ 8 worker Sonnet, mỗi worker khoảng 20 mệnh đề.
- Worker mở chương gốc và trả về: `giu` / `chuyen` (sang nhân vật nào) / `xoa` / `sua_ro`, kèm câu trích.
- Máy kiểm câu trích có thật trong chương (như `check_b14.py`).

### P3. Áp dụng
- Ghi bảng sửa `look_fixes(char_id, ro, clause, action, target_id, new_ro, quote)`. B12 đọc bảng này khi dựng, nên dựng lại DB vẫn giữ được bản sửa. Không sửa file Pha 1, không đổi schema `extract_prompt.md`.
- `LECH_CHUONG` thì máy sửa `ro` luôn, không cần AI.
- Dựng lại B12 và kiểm web (trang nhân vật, mục ngoại hình) trước khi deploy.

### P4. Đưa về hình vẽ
- `kiem_ve.py` đọc mệnh đề ngoại hình đã gán nhãn (khía cạnh `toc` / `y`) từ DB, thay cho tìm regex trên `nguon-luot-lon.md`, để bớt cờ báo nhầm do câu ngữ cảnh.
- Nhân vật đã vẽ mà có chi tiết lấy từ mệnh đề bị `chuyen`/`xoa` thì rà lại theo skill `pntt-ve-audit`.

## Ước lượng
- P0–P1: 1 phiên Sonnet.
- P2: phụ thuộc số cờ. Nếu khoảng 300–400 mệnh đề thì cần 2–3 lượt × 8 worker.
- P3–P4: 1 phiên.

## Checklist
- [ ] P0 viết `tools/audit_looks.py`
- [ ] P1 chạy cho 585 người đã vẽ, rồi cả bộ
- [ ] P2 rà các mục bị cờ
- [ ] P3 bảng `look_fixes` + B12 + kiểm web + deploy
- [ ] P4 `kiem_ve.py` đọc mệnh đề DB, rà lại hình bị ảnh hưởng
