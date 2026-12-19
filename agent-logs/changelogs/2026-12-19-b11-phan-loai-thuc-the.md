# B11 — Phân loại vật phẩm, công pháp, sinh vật

date: 2026-12-19
state: IN_PROGRESS
commit: ba6c508

## Mục tiêu
Bổ sung phân loại còn thiếu từ Pha 1 (G-069): hệ (ma/yêu/nhân/tiên…), giới xuất xứ, thang phẩm cấp bảo vật. Không trích xuất lại Pha 1, không đổi schema v3.

## Phát hiện
- `entities.world` chỉ có ở địa danh; `type` vật phẩm/công pháp/sinh vật là chữ tự do (~100 giá trị); `grade` nằm lẫn trong `extra` nhưng chứa nhiều tín hiệu phẩm cấp ("Thông Thiên Linh Bảo", "phỏng chế linh bảo", "bản mệnh"…).
- Lớp mô tả rất nhiễu khi dò hệ (đối tượng bị tác động: "trấn áp cổ ma", "đóng băng quỷ vật"), nên chỉ nhận cụm chỉ nguồn gốc.

## Quyết định
- User chốt: làm cả 2 trục `lineage` (hệ) và `world` (giới xuất xứ).
- Ban đầu chỉ luật từ khoá (user có session song song); sau đó user cho phép subagent Sonnet cho đợt A.
- Lưu bảng riêng `entity_class` để chạy lại B4 không mất kết quả.
- Thang `tier`: 1 Pháp khí, 2 Pháp bảo, 3 Cổ bảo, 4 Phỏng chế linh bảo, 5 Linh bảo, 6 Thông thiên linh bảo, 7 Huyền thiên chi bảo (gồm tàn bảo), 8 Tiên khí, 9 Hỗn độn chí bảo. "Phỏng chế" luôn là 4; cụm so sánh ("uy lực sánh…") bỏ qua.
- Vật phẩm không nhận hệ "Linh" (linh thú hoàn là đồ chứa); tier ≥ 7 không suy hệ từ chủ sở hữu.

## Thay đổi quan trọng
- Mới: `tools/pha2_b11_classify.py`, bảng `entity_class`, `data/pha2/entity_class.json` (thống kê + 150 mẫu nổi bật).
- Kết quả: item 3895 (hệ "?" 888, tier gán 1128), technique 1278 ("?" 308), creature 1248 ("?" 348; ckind: yêu thú 360, linh thú 160, linh trùng 121, ma thú 111, khôi lỗi 82, quỷ/thi 68, chân linh 61, khác 282).
- Đợt A LLM: `tools/pha2_b11_tasks.py` (gói việc), `data/audit/b11/README.md` (hướng dẫn subagent), 7 kết quả `result_A*.json` (1028 thẻ, high 300/med 496/low 232); script phân loại ghi đè nhãn luật bằng nhãn LLM. Vật trung tính (linh thạch, túi trữ vật, đan dược, độn thuật…) bỏ hệ thay vì "Nhân" theo chủ.
- Sửa tay: Chưởng Thiên Bình (5 thực thể bị tách, G-070) → Tiên / Tiên giới / Hỗn độn chí bảo.
- Sau đợt A: hệ có 2804/3895 item, 955/1278 technique, 940/1248 creature.
- Việc tiếp: đợt B (thực thể 1 lô) chờ user; rồi hiển thị/lọc trên web.
