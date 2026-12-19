# B11 — Rà nhãn phân loại (G-069)

Gói việc: `tasks_<đợt><NN>.json` (sinh bởi `tools/pha2_b11_tasks.py`). Kết quả subagent: `result_<đợt><NN>.json`.
`tools/pha2_b11_classify.py` đọc mọi `result_*.json` và ghi đè nhãn luật (nguồn `llm`).

## Hướng dẫn cho subagent

Mỗi thẻ là một thực thể (vật phẩm `item`, công pháp `technique`, sinh vật `creature`) trong truyện
*Phàm Nhân Tu Tiên*. `cur` là nhãn do luật từ khoá gán (có thể sai); `notes` là mô tả trích từ Pha 1;
`chapters` là số file chương (`data/chapters/NNNN.txt`, 4 chữ số) nơi thực thể xuất hiện.

Với MỖI thẻ, trả về:

```json
{"id": "...", "lineage": "...", "world": "...", "tier": null, "grade_sub": null, "natal": 0,
 "ckind": null, "conf": "high|med|low", "note": "≤ 80 ký tự, lý do ngắn"}
```

- `lineage` (hệ / đạo thống — bản chất của nó, KHÔNG phải chủng tộc người đang giữ):
  `Nhân` (công pháp/bảo vật của tu sĩ nhân tộc, chính đạo hay phổ thông) · `Ma` (ma công, ma bảo, ma đạo, Ma tộc, ma thú)
  · `Yêu` (yêu thú, yêu tộc, yêu thuật) · `Phật` · `Tiên` (tiên giới, tiên gia, tiên khí) · `Quỷ` (quỷ đạo, âm hồn, luyện thi, Minh giới)
  · `Chân linh` (chân linh và huyết mạch chân linh) · `Linh` (CHỈ sinh vật: linh thú, linh trùng, kỳ trùng, linh vật — 2026-12-19: bước ghép quy đổi linh thú → Yêu, còn lại → trống hệ)
  · `Dị tộc` (tộc khác ở Linh giới: Thiên Bằng, Mộc tộc, Giác Xi, Linh tộc, Phi Linh, Nhung tộc, Đột Ngột nhân…)
  · `null` nếu là vật/thuật trung tính (vd linh thạch, túi trữ vật, thuật thông dụng mọi tộc đều dùng) hoặc không đủ dữ kiện.
  Lưu ý: Hàn Lập là nhân tộc nhưng tu cả ma công (Phạm Thánh Chân Ma Công → `Ma`); ma đạo tu sĩ nhân tộc ở Thiên Nam
  (Quỷ Linh Môn, Hợp Hoan Tông…) → công pháp của họ là `Ma` hoặc `Quỷ`.
- `world` (giới XUẤT XỨ, không phải nơi gặp): `Nhân giới` | `Linh giới` | `Ma giới` | `Tiên giới` | `Minh giới` | null.
  Mặc định theo arc chỉ đúng khi vật được tạo ra / sinh ra ở đó. Vật thượng cổ từ Linh giới rơi xuống nhân giới → `Linh giới`.
  Mốc tham chiếu (xấp xỉ theo số file chương): 1–1207 ở Nhân giới; 1208–1941 Linh giới; 1942–2073 Ma giới; 2074+ Linh giới.
- `tier` (CHỈ vật phẩm là bảo vật/vũ khí/pháp bảo; còn lại null): 1 Pháp khí · 2 Pháp bảo · 3 Cổ bảo · 4 Phỏng chế linh bảo
  · 5 Linh bảo (hậu thiên) · 6 Thông thiên linh bảo · 7 Huyền thiên chi bảo / tàn bảo · 8 Tiên khí · 9 Hỗn độn chí bảo.
  Đan dược, linh thảo, nguyên liệu, ngọc giản, phù lục, linh thạch → null.
  `grade_sub`: "hạ phẩm" | "trung phẩm" | "thượng phẩm" | "cực phẩm" | null (chỉ cho tier 1–2). `natal`: 1 nếu là bản mệnh pháp bảo.
- `ckind` (CHỈ sinh vật): "yêu thú" | "ma thú" | "linh thú" | "linh trùng" | "chân linh" | "quỷ/thi" | "khôi lỗi"
  | "khí linh" | "khác". Với item/technique để null.
- `conf`: `high` khi văn bản nói rõ; `med` khi suy luận hợp lý; `low` khi đoán.

Quy trình: đọc thẻ; nếu `notes` chưa đủ để quyết, mở 1–2 chương trong `chapters` và tìm tên (dùng grep, đọc vài dòng
quanh chỗ xuất hiện; KHÔNG đọc cả chương dài). Không bịa. Nếu tên là mô tả chung (`generic`: true) thì phân loại loại vật đó.
Ghi đúng một mảng JSON vào file kết quả, đủ mọi id của gói, theo đúng thứ tự.
