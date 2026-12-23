---
name: pntt-ve-audit
description: Rà soát (audit) hình vẽ nhân vật chibi Phàm Nhân Tu Tiên đã vẽ bằng skill pntt-ve: đối chiếu chi tiết với chương gốc, kiểm suy đoán có cơ sở (giới tính, tuổi, tầm vóc, bối cảnh, phe, màu), tìm cặp na ná không có quan hệ, lập bảng chờ user chốt. Dùng khi user nhắn "audit hình vẽ", "rà soát nhân vật đã vẽ", "rà lượt N", "kiểm bảng N", hoặc sau mỗi lượt vẽ lớn.
---

# Audit hình vẽ nhân vật PNTT

Quy tắc chi tiết: `quy-tac.md` (cùng thư mục). File này là quy trình.
Dữ liệu vẽ ở `design/k6-nhan-vat/` (xem skill `pntt-ve`); phiếu và báo cáo ở `design/k6-nhan-vat/hang-doi/`.

## Thứ tự ưu tiên (user chốt 2026-12-23)
1. Chi tiết truyện đã tả **phải giống**, trừ ngoại lệ user chủ động đưa ra.
2. Không giống → **rà lại chương gốc**, không chỉ dùng tư liệu tổng hợp (DB, `phieu.py`, `nguon-luot-lon.md`).
3. Thiếu mô tả → suy đoán **có cơ sở**: giới tính, lứa tuổi, tầm vóc trước; rồi bối cảnh (khu vực, cảnh giới, chính/tà, tộc) và **quan hệ** (họ hàng, đồng môn, thầy trò, chủ tớ đã được tả cho xu hướng rõ hơn: nét mặt, màu tóc, đồng phục, màu công pháp); rồi màu theo tính cách, hành động, aura, nền. Lão giả, lão tổ không tả tóc → tóc hoa râm hoặc bạc.
4. Hai người trùng cả chi tiết lẫn màu → chỉ chấp nhận nếu có quan hệ (họ hàng, thầy trò, đồng môn...) **và** đều là nhân vật phụ; còn lại phải rà.
5. Không suy được → không bịa; ghi vào bảng `hang-doi/can-chot.md` để user tìm hiểu và quyết định.

## Quy trình

### 1. Phạm vi
Xác định người cần rà: một lượt (`hang-doi/phieu-L<N>-*.md`), một bảng (`bang-N.svg`) hoặc cả bộ (`hang-doi/da-ve.txt`). Cả bộ là việc hàng loạt (> 10 người): chia nhóm cho worker theo rule 18 CLAUDE.md, phiên chính chỉ nhận báo cáo tổng.

### 2. Kiểm máy (lọc cờ trước, AI chỉ xem người bị cờ)
- Na ná: render `tat-ca.svg` → `python3 -B design/k6-nhan-vat/hang-doi/giong_bang.py` (đo **cả bộ**). Cặp < 6 phải xử lý; 6–8 xem mắt.
- Các cờ khai báo trong `quy-tac.md`: mặt trẻ con (`mai='bang'` + mắt to), `mieng='nanh'`/`nhin='trang'`, `quang`/`khoi`/`phu` không có nguồn, tên có "lão/tổ/bà" mà tóc đen, số lá `la_ky` ≠ số người.
- Gom cờ: `python3 -B design/k6-nhan-vat/hang-doi/kiem_ve.py --giong` → `hang-doi/audit/co.json`, `co.md` (cần numpy, pillow: venv riêng nếu python hệ thống thiếu; `--giong` đọc bang-*.png nên render trước). Cờ đã rà là báo nhầm ghi vào `hang-doi/audit/da-ra.json` (`"<tên>|<QT>": lý do`) để lần sau bỏ qua.
- Worker rà nguồn: prompt mẫu `hang-doi/audit/prompt.md` (task-N.json → kq-N.json); báo cáo đợt 2026-12-23 ở `hang-doi/audit/bao-cao.md`.

### 3. Rà từng người bị cờ
Mỗi người theo đúng thứ tự:
1. **Cơ bản**: giới tính, lứa tuổi, tầm vóc khớp nguồn chưa.
2. **Chi tiết đã tả**: tóc, áo, vóc, vật mang, nét mặt. Lệch → mở `data/chapters/NNNN.txt` (grep tên trong khoảng chương ±7 quanh số chương DB ghi) để xác nhận; DB hay gán nhầm câu tả người khác cùng cảnh.
3. **Chi tiết suy đoán**: có dòng cơ sở trong phiếu (`tu_them`) chưa; cơ sở theo thang mục 18 `quy-tac.md`. Xem danh sách quan hệ của người đó trước: người thân, đồng môn, thầy trò đã được tả là cơ sở mạnh cho chi tiết còn thiếu. Thiếu cơ sở → bổ sung cơ sở từ nguồn, hoặc chuyển sang bảng chờ chốt.
4. **Cặp na ná**: tra quan hệ (họ hàng, thầy trò, phu thê, đồng môn) bằng `phieu.py`/DB relations. Có quan hệ và đều là phụ → ghi lý do, giữ. Không → rà nguồn cả hai trước, rồi mới tách bằng chi tiết suy đoán (mục 10).

### 4. Sửa
- Sửa theo skill `pntt-ve` (khai báo trong `luot_lon.py`/`bang_them.py`), chỉ đụng chi tiết sai, giữ phần còn lại.
- Không đổi chi tiết truyện đã tả để tách người; không bịa vật; không kéo giãn đầu.
- Render lại, Read PNG soi đúng vùng đã sửa (xem memory "Soi kỹ khi thiết kế"), chạy lại `giong_bang.py`.

### 5. Bảng chờ user chốt
Ghi vào `design/k6-nhan-vat/hang-doi/can-chot.md` (mẫu cột ở mục 20 `quy-tac.md`). Mỗi dòng một chi tiết, có số chương của thông tin đã có, mức tin, phương án gợi ý kèm cơ sở. Không tự áp dụng phương án gợi ý cho tới khi user chốt.

### 6. Báo cáo
Ghi `hang-doi/audit-<phạm vi>.md`: mỗi người sửa gì, theo quy tắc số mấy, nguồn chương. Trả user theo rule 23:
```
✅|⚠️ Audit <phạm vi> — <số người rà / sửa / chờ chốt>
Lý do: ...
Hiện trạng: ...
Vấn đề: <mã gap> | -
Tiếp: <bảng chờ chốt: N dòng, đường dẫn PNG bảng đã sửa>
```
Góp ý mới của user trong lúc audit: thêm ngay vào `quy-tac.md` (đánh số tiếp, không đánh lại số cũ).
