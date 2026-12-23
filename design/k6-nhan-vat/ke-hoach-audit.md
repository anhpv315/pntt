# Kế hoạch audit hình vẽ nhân vật (585 người)

Quy tắc và quy trình: skill `pntt-ve-audit` (`.claude/skills/pntt-ve-audit/`). Lập 2026-12-23.

## Hiện trạng đầu vào
- 585 người: khung A (`ve_nhan_vat.py`), lượt lớn 150 người (`luot_lon.py`, nguồn ở `nguon-luot-lon.md`), lượt L1–L5 (`bang_them.py`, phiếu `hang-doi/phieu-L*.md`: 368 người, 350 có dòng `tu_them`).
- Một số người (khung A, lượt lớn) chưa có dòng cơ sở suy đoán: đếm chính xác ở bước P0.
- DB có `relations` (3.398 dòng, nhóm `su/than/dong/thu/member/owner`) → máy tra quan hệ, dùng hai việc: (1) cặp giống có được phép không (QT9b), (2) làm cơ sở suy đoán ngoại hình, trang phục theo người có quan hệ đã được tả (QT18.2b).
- `giong_bang.py` đo giống theo ảnh, mặc định chỉ in cặp có người ở bảng ≥ 13 → audit chạy với `0` (cả bộ).

## Các pha
### P0. Công cụ (phiên chính, Sonnet)
`hang-doi/kiem_ve.py` → `hang-doi/audit/co.json` + `co.md` (tóm tắt):
- Đọc khai báo của cả 3 nguồn, ghép số chương và `tu_them` từ phiếu/`nguon-luot-lon.md`.
- Mỗi người kèm danh sách quan hệ (tên, loại, đã vẽ chưa, tóm tắt khai báo màu tóc/áo của người kia) để agent dùng làm cơ sở suy đoán.
- Cờ QT18.2b: người có quan hệ họ hàng/đồng môn đã vẽ mà màu tóc, tông y phục lệch hẳn nhau và không ghi lý do → xem lại.
- Cờ: QT5 nanh/mắt trắng không phải yêu-ma-thi · QT6 tên "lão/tổ/bà" mà tóc sẫm · QT7 mặt trẻ con · QT4 `quang/khoi/phu` không có trong câu tả · QT14 số lá ≠ số người · QT19 thiếu dòng cơ sở · QT9/9b cặp giống < 8 kèm quan hệ tra từ DB (có/không, nhân vật phụ hay quan trọng theo số lần xuất hiện).
- Mức cờ: 🔴 sai cơ bản (giới, tuổi, tầm vóc) hoặc cặp giống không quan hệ · 🟠 chi tiết tả có thể lệch, suy đoán thiếu cơ sở · ⚪ hình thức (lá, phụ kiện).

### P1. Chạy thử 1 bảng (hiệu chỉnh)
Chạy cả quy trình trên lượt L5 (44 người): đo số cờ, chất lượng phán của agent, thời gian; chỉnh ngưỡng cờ và mẫu prompt. User xem kết quả trước khi chạy cả bộ.

### P2. Rà nguồn bằng agent (hàng loạt, rule 18)
- Chỉ giao người bị cờ 🔴/🟠. Mỗi lượt ≤ 8 subagent Sonnet nền, mỗi agent ~5 người, nhận: khai báo, cờ, số chương, danh sách quan hệ, câu hỏi cụ thể.
- Agent mở `data/chapters/NNNN.txt` (±7 chương), trả JSON mỗi chi tiết: `khop` / `lech` (câu trích + chương) / `suy_doan` (cơ sở theo thang QT18) / `khong_suy_duoc`. Không sửa khai báo.
- Kiểm máy kết quả: câu trích có thật trong chương (như `check_b14.py`).
- **Kiểm chéo**: mọi kết luận làm đổi chi tiết 🔴 (giới, tuổi, tầm vóc, màu truyện đã tả) giao thêm agent thứ 2 độc lập; hai bên khớp mới áp dụng, lệch thì vào bảng chờ chốt.

### P3. Sửa và kiểm lại (phiên chính)
Áp các kết luận đã thống nhất vào khai báo, render, Read PNG vùng sửa, chạy lại `kiem_ve.py` + `giong_bang.py 0`: cờ cũ phải mất, không phát sinh cờ mới. Ghi `hang-doi/audit/bao-cao-<lượt>.md`.

### P4. Bảng chờ user chốt
`hang-doi/can-chot.md` (mẫu cột QT20). User chốt → áp dụng → chuyển xuống "Đã chốt".

### P5. Checkpoint mỗi lượt
`set_status.py` + commit sau mỗi lượt P2–P3 (rule 20), để dừng giữa chừng vẫn tiếp được.

## Thứ tự xử lý
🔴 trước (sai giới/tuổi/tầm vóc → cặp giống không quan hệ → chi tiết tả bị lệch), rồi 🟠, cuối cùng ⚪ (máy sửa được, không cần agent).

## Checklist
- [x] P0 viết `kiem_ve.py`, chạy trên cả bộ, báo số cờ theo mức
- [x] P1 chạy thử L5: bỏ qua, user chốt chạy tự động cả bộ (2026-12-23)
- [x] P2–P3 các lượt 🔴
- [x] P2–P3 các lượt 🟠 (40 người, 8 worker; thêm lọc QT5 lần 2, râu QT6)
- [ ] Sửa ⚪: còn 86 cặp giống 6–8 chưa xem hết bằng mắt (đã soi 10 cặp thấp nhất)
- [ ] P4 user chốt bảng `can-chot.md` (11 dòng), áp dụng
- [x] Ghi log đợt 1 (báo cáo `hang-doi/audit/bao-cao.md`)
