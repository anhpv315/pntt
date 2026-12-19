# B11 — Phân loại vật phẩm, công pháp, sinh vật

date: 2026-12-19
state: DONE
commit: ba6c508, 6cc3f7e, d573089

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
- Đợt B (user cho chạy hết): 5043 thực thể 1 lô, 13 subagent, chỉ theo mô tả; high 1151 / med 2554 / low 1338.
- Quyết định ghép: chỉ `conf high` được nâng `tier` so với luật (soi mẫu thấy subagent gán Linh bảo cho pháp bảo thường của tu sĩ cấp cao: Linh bảo 106 → 20 sau khi siết); item/technique không nhận hệ "Linh".
- Kết quả LLM khoá theo (etype, tên) thay vì id (id B4 tuần tự, đổi khi gộp). Thêm luật gộp Chưởng Thiên Bình vào `entity_merges.json` (G-070), chưa chạy lại B4.
- Việc tiếp: giao diện (nhãn/lọc hệ, giới, phẩm cấp); chạy lại B4→B10 khi web rảnh.

## Phần 2 — chạy lại B4→B11 và giao diện (2026-12-19)
- B4 id ổn định + `ent_redirects.json`/`ent_redirect` (B9) + web 301; `entities.extra_ro` (mốc lộ từng ghi chú). Gộp Chưởng Thiên Bình (G-070 đóng). So với DB trước: relations/events/state_changes/participants/appearances/chapter_summaries không đổi số dòng; 39 heirloom giữ nguyên.
- Chống spoiler: B11 `*_ro` theo trục; web lọc tên gọi khác theo từng tên, `extra` theo mốc. Kiểm tra: ở ch. 30 trang "bình nhỏ thần bí" không lộ "Chưởng Thiên"/"chí bảo"/"Hỗn độn"; tìm "chuong thien" ở ch. 100 rỗng.
- Giao diện: bộ lọc 4 trục (đếm theo các trục còn lại), nhãn trên thẻ và trang chi tiết; ảnh chụp 2 theme OK (Hệ Nhân dùng màu trung tính để không lẫn Ma ở theme tối).
- Phát hiện: G-071 (tên gọi khác của nhân vật vẫn lộ theo first_ro cả nhân vật).
- Chưa deploy (cần DB): chờ user.
- Góp ý user: bộ lọc chỉ ở đúng tab (c825422); bỏ hệ "Linh" — trùng trục Nhóm và dễ lẫn Chân linh: linh thú → Yêu, linh trùng/kỳ trùng → trống hệ (bước cuối B11).
- Deploy prod 2026-12-19 (`deploy/deploy.sh`, có DB; macOS: `PNTT_KEY=~/.ssh/thuyengiay_ed25519` + shim `sha256sum`). Kiểm tra prod: bộ lọc đúng tab, `pham=6` 13 mục, 301 i00338→i00097, ch. 30 không lộ "Chưởng Thiên"/"chí bảo"/"Hỗn độn".
