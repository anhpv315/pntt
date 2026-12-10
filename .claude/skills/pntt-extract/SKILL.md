---
name: pntt-extract
description: Chạy một đợt trích xuất tri thức truyện Phàm Nhân Tu Tiên (pha 1): tìm các lô chương chưa làm, giao subagent trích xuất song song theo schema v3, rồi kiểm tra kết quả. Dùng khi người dùng muốn "chạy tiếp", "đợt tiếp theo" hoặc trích xuất thêm lô.
---

# Trích xuất tri thức truyện (pha 1)

Tham số tuỳ chọn: số lô mỗi đợt (mặc định 10).

## Các bước
1. Chạy `python tools/next_batches.py <N>` để lấy N lô chưa xong. Nếu không còn lô nào, báo "đã xong pha 1" và dừng.
2. Với MỖI lô, giao một subagent riêng, chạy nền song song, `model: sonnet`, `subagent_type: general-purpose`, prompt đúng mẫu:

   > Làm việc trong d:\Project\pntt. Đọc kỹ hướng dẫn và schema trong tools/extract_prompt.md (v3). Lô được giao: TÊN_LÔ = <tên>, gồm các file data/chapters/<đầu>.txt đến <cuối>.txt. Đọc đủ rồi ghi data/extract/<tên>.json đúng schema. Tạo mục riêng cho MỌI nhân vật, vật phẩm, linh dược, tài liệu, công pháp, thần thông, cảnh giới, địa danh, thế lực được nêu tên, kể cả chỉ nhắc qua; ghi state_changes cho mọi lần lộ/đổi cảnh giới, đổi chủ vật phẩm; mục explicit phải có quote đúng chương. Không thêm khoá ngoài schema. Kiểm tra parse bằng Python (PYTHONIOENCODING=utf8, tên file script tạm duy nhất). Báo cáo cuối theo mẫu trong hướng dẫn.

   Gửi tất cả lệnh giao việc trong cùng một lượt để chạy song song.
3. Khi mọi agent xong (đợi thông báo hoàn thành, không poll), chạy `python tools/check_extract.py`.
4. Báo người dùng: số lô đã xong/tổng, lỗi nghiêm trọng (nếu có), tỉ lệ quote lệch bất thường, và lô cần chạy lại. Lô lỗi nghiêm trọng: xoá file hỏng rồi giao lại ở đợt sau.

## Lưu ý
- Các chương liệt kê trong `data/audit/overrides.json` mục `skip_seq` (bản sao nội dung) phải được dặn agent bỏ qua khi trích xuất, ví dụ thêm vào prompt: "Bỏ qua chương seq N, là bản sao của chương trước". Cũng báo agent nếu lô của nó nằm cạnh điểm `gap` trong `data/audit/chapter_audit.json` để ghi chú nghi mất chương.
- Số in trong tiêu đề chương lệch số file; luôn dùng `seq` (số file) làm khoá chính.
- Không đổi schema giữa chừng (sẽ phải chạy lại các lô cũ). Muốn đổi thì sửa tools/extract_prompt.md và báo người dùng trước.
- Mỗi lô khoảng 100 nghìn token; nếu chạm giới hạn hạn mức thì dừng, tiến độ đã lưu theo từng lô.
- Pha 2 (hợp nhất tên và nạp SQLite) chỉ làm sau khi hết lô.
