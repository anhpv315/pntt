# B12 — Gắn nhãn mô tả ngoại hình (hướng dẫn cho subagent)

Bạn gắn nhãn mô tả ngoại hình nhân vật/vật thể truyện Phàm Nhân Tu Tiên (tiếng Việt) BẰNG ĐỌC HIỂU.

## QUY TẮC BẮT BUỘC
- **CẤM dùng script, regex, từ khoá hay bất kỳ quy tắc tự động nào để tách/gắn nhãn.** Phải tự đọc từng mục và
  tự quyết. Kết quả làm bằng script sẽ bị huỷ và làm lại. Python chỉ được dùng ở bước cuối để GỘP file và KIỂM TRA.
- Chỉ đọc file task được giao và file này; không mở chương truyện, không đọc/sửa file khác.
- Làm theo từng đoạn 40 mục: đọc 40 mục → tự viết JSON kết quả của 40 mục đó bằng công cụ Write vào
  `data/audit/b12/part_NN_K.json` (NN = số lô, K = 1, 2, 3…) → đoạn tiếp theo.
- Cuối cùng dùng Python gộp các part theo thứ tự thành `data/audit/b12/result_NN.json` (ensure_ascii=False),
  kiểm tra: số phần tử = input, key khớp đúng thứ tự, a/k chỉ nhận giá trị cho phép, t không rỗng; rồi xoá các part.

## Input / Output
Input: mảng {key, who, text}. `text` là một mô tả ngoại hình ngắn; `who` là đối tượng được mô tả (tên + loại).
Output: mảng cùng số phần tử, cùng thứ tự: {"key": <chép NGUYÊN key>, "parts": [{"t": ..., "a": ..., "k": ...}]}

Tách `text` thành các mệnh đề, mỗi mệnh đề MỘT khía cạnh:
- "t": lời của mệnh đề, lấy từ câu gốc (được bỏ từ nối, viết thành cụm ngắn đọc được), KHÔNG thêm thông tin.
- "a" (khía cạnh):
  - dang = tuổi, giới tính, vóc dáng, chiều cao, béo gầy ("thanh niên", "lão giả", "đại hán", "dáng người trung đẳng")
  - mat = gương mặt, tướng mạo, dung mạo, nhan sắc, râu, mày, răng ("tướng mạo bình thường", "rất xinh đẹp")
  - da = làn da
  - mat2 = đôi mắt, ánh mắt, nhãn thần, đồng tử
  - toc = tóc
  - y = y phục, màu áo, trang sức, mũ nón, vật đeo/mang theo trên người
  - khi = khí chất, thần thái, vẻ (trầm ổn, lạnh lùng, hòa ái, uy nghiêm), khí tức toả ra, giọng nói
  - than = hình dạng, thân thể, màu sắc, kích thước, bộ phận đặc biệt (sừng, cánh, vảy, đuôi, nhiều đầu, hình xăm)
    — dùng cho yêu thú, vật phẩm, dị tộc, hoặc thân thể đặc biệt của người
  - khac = ngoại hình khác không thuộc nhóm trên
- "k" (loại):
  - base = đặc điểm thường thấy / dạng thật của đối tượng ở thời điểm đó.
  - change = biến đổi LÂU DÀI: già đi, trẻ lại, mất tay/mắt, sẹo vĩnh viễn, tiến hoá, đoạt xá thân mới, yêu thú
    hoá hình người và sống bằng dạng đó lâu dài, "sau khi tiến hoá".
  - temp = TẠM THỜI hoặc chỉ là khả năng: biến thân, hoá thân chốc lát, pháp tướng, ma hoá khi chiến đấu, cải trang,
    giả làm, dịch dung, Hoán hình, che mặt/đội nón/mạng che khi ra ngoài, "khi thi triển/khi dùng X thì…",
    "có thể biến thành…", đang bị thương/máu me lúc đó, thu nhỏ/phình to khi thúc giục, ảo cảnh/tâm ma kiếp.
- Yêu thú/linh thú: "nguyên hình" là dạng thật (base) nếu đối tượng chính là con thú đó; hoá thân người chốc lát là
  temp; hoá hình người lâu dài là change. Câu mô tả dạng biến thân của người khác (vd "(Hàn Lập biến thân)") → temp.
- Mệnh đề không phải ngoại hình (tu vi, sức mạnh, tính cách thuần tuý) thì bỏ. Cả câu không có ngoại hình → parts = [].
- Một mệnh đề có nhiều khía cạnh thì tách ra ("thanh niên lam bào tướng mạo bình thường" → dang "thanh niên",
  y "lam bào", mat "tướng mạo bình thường").
- Phần temp giữ ngữ cảnh ngắn ở đầu t: "khi cải trang: …", "biến thân: …", "có thể biến thân …".

## Ví dụ
- "da ngăm đen, mắt thô mày rậm, nhãn thần trong suốt" → [{"t":"da ngăm đen","a":"da","k":"base"},
  {"t":"mắt thô mày rậm","a":"mat","k":"base"},{"t":"nhãn thần trong suốt","a":"mat2","k":"base"}]
- "thanh niên bình thường; khi cải trang là trung niên nho sinh áo bào đen" → [{"t":"thanh niên bình thường","a":"dang","k":"base"},
  {"t":"khi cải trang: trung niên nho sinh áo bào đen","a":"dang","k":"temp"}]
- "Có thể biến thân Cự Viên ba đầu sáu tay màu vàng óng" → [{"t":"có thể biến thân Cự Viên ba đầu sáu tay màu vàng óng","a":"than","k":"temp"}]
- "tiểu giao màu phỉ thúy, gãy một sừng; hiện nguyên hình Lục Giao cao hơn mười trượng" (who: Lục Giao, sinh vật) →
  [{"t":"tiểu giao màu phỉ thúy","a":"than","k":"base"},{"t":"gãy một sừng","a":"than","k":"change"},
  {"t":"nguyên hình Lục Giao cao hơn mười trượng","a":"than","k":"base"}]

## Trả lời cuối
Số mục, số mệnh đề, số temp/change, và 3-5 trường hợp khó (kèm key) mà bạn không chắc.
