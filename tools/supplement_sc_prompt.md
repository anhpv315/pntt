# Lượt bổ sung `state_changes` (G-037)

Áp dụng cho một lô đã trích xuất (schema v3 trong `tools/extract_prompt.md`). Bản hiện có ghi thiếu khoảng một nửa số biến cố. Đọc TRỌN từng chương của lô và thêm vào mảng `state_changes` mọi biến cố còn thiếu.

## Cần ghi
- Đổi chủ vật phẩm/linh dược/pháp khí/linh thú/công pháp/bí tịch (nhận, mua, đổi, cướp, tặng, mất, bị lấy lại, trốn về chủ cũ…), kể cả vật không tên (entity là mô tả ngắn, vd "hộp ngọc chứa chủ hồn Thi Tiêu").
- Lộ/đổi cảnh giới, tầng công pháp (tự nói hay bị nhận ra). Cảnh giới che giấu ghi rõ "(giả)" trong `new_value` — chỉ khi truyện cho thấy đó là che giấu/nói dối thật.
- Gia nhập/rời thế lực, nhận sư phụ/đệ tử.
- Chết, bị thương nặng, mất tích, trúng độc/cấm chế, bị phong ấn.
- Đổi nơi ở/nơi tu luyện/nơi đến quan trọng của nhân vật.

## Không ghi (mục vụn)
- Vị trí của đồ trang trí, đồ vật không đóng vai trò gì về sau.
- Trạng thái nhỏ nhặt (vật đã dùng hết, cửa mở/đóng…) trừ khi ảnh hưởng cốt truyện.
- Sự kiện trong quá khứ được kể lại mà không liên quan nhân vật/vật phẩm hiện tại.

## Quy tắc
- CHỈ THÊM. Không xoá, không sửa mục đã có ở bất kỳ phần nào. Không thêm mục trùng nội dung với mục đã có (cùng entity, attribute, chapter VÀ cùng ý nghĩa `new_value`). Cùng entity/attribute/chapter nhưng là thay đổi khác thì vẫn ghi, đúng `attribute` (không đẩy sang `other` để né trùng).
- Entity có tên mà chưa có mục trong items/characters/creatures/locations thì thêm mục đó (đủ khoá theo schema).
- Mỗi state_change mới đủ khoá theo đúng thứ tự schema; `attribute` thuộc cultivation|owner|affiliation|status|location|other; `kind` "explicit" khi có quote, ngược lại "inferred" với quote rỗng.
- `quote` chép NGUYÊN VĂN ≤15 từ từ đúng chương ghi ở `chapter` (seq = số file, không dùng số in trong tiêu đề). Tự kiểm bằng script Python rằng mỗi quote mới là chuỗi con của file chương đó.
- Chương nằm trong `skip_seq` của `data/audit/overrides.json` thì bỏ qua.
- Ghi lại file JSON của lô (giữ nguyên các phần khác), `json.dump(..., ensure_ascii=False, indent=2)`, parse được.
- Chạy `PYTHONIOENCODING=utf8 python tools/audit_extract.py <lô>` TRƯỚC và SAU khi sửa: sau phải 0 lỗi nghiêm trọng, không "enum lạ"/"khoá lạ"/"tham chiếu chương sai", số quote "none" và "sai_chương" không tăng.
- Script tạm đặt tên duy nhất `_tmp_sc_<số đầu lô>.py` ở thư mục gốc dự án, xoá khi xong.

## Báo cáo ngắn
Số state_changes trước → sau; mục mới ở các phần khác (nếu có); kết quả audit trước/sau; 3 ví dụ biến cố mới.
