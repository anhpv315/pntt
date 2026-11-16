---
name: pntt-audit
description: Rà soát nguồn truyện Phàm Nhân Tu Tiên: xác minh việc chia và đánh số chương (nhảy số, trùng số, chương bản sao, chương bị gộp), kiểm tra tính liền mạch giữa các chương kề nhau và nối các sự kiện bị cắt ở ranh giới lô trích xuất. Dùng khi nghi ngờ nguồn sai/thiếu chương hoặc trước khi hợp nhất dữ liệu (pha 2).
---

# Rà soát chương và kết nối nội dung

Nguyên tắc: khoá chính của chương luôn là `seq` (số file `data/chapters/NNNN.txt`), KHÔNG dùng số in trong tiêu đề. Số in chỉ để tham khảo (`label_num` trong `data/index.json`). Không sửa file chương gốc; mọi kết luận ghi ở `data/audit/`.

## Chế độ A: xác minh chia/đánh số chương
1. `python tools/audit_chapters.py` → `data/audit/chapter_audit.json`. Các loại điểm bất thường:
   - `gap` nhảy số in; `dup_label` hai chương liền nhau cùng số nhưng nội dung khác (gõ nhầm số); `typo_label` số in sai hẳn (vd 155 thay cho 1545); `dup_content` nội dung trùng ≥ 80% (bản sao); `split_part` chương chia (Thượng/Trung/Hạ) hoặc (1)(2)(3); `oversize` chương dài > 3 lần trung vị.
2. Với mỗi điểm `gap`, `dup_content`, `oversize` đọc `snippet_before` (cuối chương trước, đầu chương sau) và, khi cần, mở chương liên quan để xác định:
   - chương sau có nối liền mạch với chương trước không (nếu không → nghi mất chương giữa hai chương);
   - chương `oversize` có chứa nhiều chương gộp không (tìm chỗ đổi cảnh/chuyển nhịp lớn, nhưng không cắt file gốc);
   - bản sao có thật sự trùng, và phần nào bị mất (ví dụ phần (4) của một chuỗi (3)(4)(5)).
3. Ghi kết luận vào `data/audit/verdicts.json`, mỗi mục: `seq`, `type`, `verdict` (`typo`/`missing_chapter`/`merged`/`duplicate`/`ok`), `evidence` (ngắn), `action` (`ignore`/`skip_in_extraction`/`flag_for_merge`).
4. Bản sao nội dung phải được loại khỏi trích xuất và hợp nhất (ghi vào `data/audit/overrides.json` mục `skip_seq`), nhưng giữ file gốc.

## Chế độ B: kết nối nội dung giữa các chương/lô
Dùng sau pha 1 (dữ liệu `data/extract/*.json`), trước khi hợp nhất:
1. Ranh giới lô: với mỗi cặp lô kề nhau, đối chiếu `boundary.ends_mid_scene` của lô trước với `boundary.opens_mid_scene` của lô sau và các sự kiện có `open_at_end`/`open_at_start`. Nối các sự kiện thành một bản ghi (`chapter_start` của phần đầu, `chapter_end` của phần cuối, gộp người tham gia, lấy `outcome` của phần sau).
2. Liền mạch trạng thái: duyệt `state_changes` theo thứ tự chương cho từng thực thể; báo mâu thuẫn (cảnh giới tụt, chết rồi lại hành động, vật phẩm đổi chủ không có sự kiện, quan hệ kết thúc rồi còn hiệu lực).
3. Nối nhân vật: tên chỉ có chức danh (`named: false`) ở lô này, đối chiếu `identity_hints` với nhân vật ở lô lân cận để đề xuất ghép; chỉ ghép khi bằng chứng rõ, còn lại đánh dấu `possibly_same_as`.
4. Các điểm đã có verdict `missing_chapter`/`merged` ở chế độ A: ghi chú vào mục sự kiện/trạng thái liên quan rằng thông tin có thể thiếu.

Kết quả chế độ B ghi vào `data/audit/links.json` và danh sách mâu thuẫn `data/audit/conflicts.json`. Không tự sửa dữ liệu trích xuất gốc; việc hợp nhất ở pha 2 đọc các file này.

## Báo cáo
Cuối mỗi lần chạy báo người dùng: số điểm đã rà, số điểm có vấn đề thật theo từng loại, các chương nghi mất nội dung, và những điểm cần người quyết định.
