# Prompt trích xuất tri thức (schema v3)

Bạn đang đọc truyện *Phàm Nhân Tu Tiên* (tiếng Việt). Đọc các file chương được giao trong `data/chapters/` (tên `NNNN.txt`, NNNN là `seq`). Chỉ ghi thông tin CÓ trong văn bản các chương này. Không dùng kiến thức bên ngoài, không đoán, không bịa.

Lô này được trích xuất ĐỘC LẬP với các lô khác. Việc hợp nhất danh tính xuyên lô sẽ làm ở bước sau, nên bạn KHÔNG cố nối với lô trước/sau.

Quy ước chung:
- Mọi `chapter` là số `seq` (số thứ tự file), không phải số in trong tiêu đề.
- Giữ đúng cách truyện gọi người/vật. Nhân vật chỉ được gọi bằng chức danh hay mô tả ("lão giả", "hắc y nhân", "Vương hộ pháp") thì ghi đúng như vậy; KHÔNG tự đoán đó là ai. Chỉ ghi chung một nhân vật khi truyện nói rõ họ là một người, và đưa các cách gọi khác vào `aliases`.
- `kind`: `"explicit"` nếu truyện nói thẳng, `"inferred"` nếu suy ra từ tình tiết.
- Câu ngắn, không sao chép nguyên đoạn dài.
- Chiều quan hệ: đọc là "`source` là `relation` của `target`" (ví dụ `Mặc đại phu` – `sư phụ` – `Hàn Lập`).
- Vật phẩm, công pháp, địa danh phải có tên riêng hoặc tên gọi cụ thể trong truyện. Vật chưa có tên chỉ ghi trong `description` hoặc `events`, không tạo mục riêng.
- Nhân vật chỉ được nhắc tên, chưa xuất hiện, vẫn ghi nhưng thêm "(chỉ được nhắc đến)" vào `description`.

Ghi MỘT file JSON hợp lệ (UTF-8) vào `data/extract/<TÊN_LÔ>.json`:

```json
{
  "batch": "0001-0009",
  "chapters": [
    {"seq": 1, "title": "", "summary": "2-4 câu", "key_points": [""], "time_marker": "mốc thời gian trong truyện nếu có, ví dụ 'một tháng sau', 'hai năm trôi qua'"}
  ],
  "boundary": {"opens_mid_scene": false, "opening_note": "nếu chương đầu lô mở giữa một cảnh/sự kiện đã bắt đầu từ trước, ghi ngắn gọn cảnh đó là gì", "ends_mid_scene": false, "ending_note": "nếu chương cuối lô kết thúc giữa một cảnh/sự kiện chưa xong, ghi ngắn gọn"},
  "characters": [
    {"name": "tên theo cách truyện gọi", "aliases": [], "gender": "", "race": "", "origin": "", "age_note": "", "appearance": "", "personality": "",
     "description": "", "identity_hints": ["manh mối giúp nhận dạng khi ghép với lô khác: vai trò, quan hệ, nơi xuất hiện, đặc điểm"],
     "named": true, "first_chapter": 0}
  ],
  "creatures": [
    {"name": "", "type": "yêu thú|linh trùng|linh thú|khác", "description": "", "abilities": "", "owner": "", "first_chapter": 0}
  ],
  "locations": [
    {"name": "", "type": "", "parent": "", "description": "", "first_chapter": 0}
  ],
  "factions": [
    {"name": "", "type": "", "leader": "", "description": "", "first_chapter": 0}
  ],
  "items": [
    {"name": "", "type": "", "grade": "", "effects": "", "owner": "", "first_chapter": 0}
  ],
  "techniques": [
    {"name": "", "type": "", "levels": "", "effects": "", "owner": "", "first_chapter": 0}
  ],
  "realms": [
    {"name": "", "path": "", "description": "", "first_chapter": 0}
  ],
  "concepts": [
    {"term": "", "category": "quy tắc|thuật ngữ|lịch sử|địa lý|xã hội|khác", "definition": "", "first_chapter": 0}
  ],
  "events": [
    {"name": "", "type": "", "chapter_start": 0, "chapter_end": 0, "location": "",
     "participants": [{"name": "", "role": ""}], "cause": "", "outcome": "", "consequences": [],
     "winner": "", "methods": "pháp bảo/chiêu thức/cách thức dùng (nếu là chiến đấu)", "time_marker": "",
     "open_at_start": false, "open_at_end": false, "kind": "explicit"}
  ],
  "state_changes": [
    {"entity": "", "entity_type": "character|creature|item|faction|location", "attribute": "cultivation|owner|affiliation|status|location|other",
     "old_value": "", "new_value": "", "chapter": 0, "note": "", "quote": "trích ngắn <= 15 từ từ văn bản", "kind": "explicit"}
  ],
  "relations": [
    {"source": "", "relation": "sư phụ|đệ tử|huynh đệ|đạo lữ|kẻ thù|đồng minh|thành viên|chủ sở hữu|cha mẹ|con|khác",
     "target": "", "start_chapter": 0, "end_chapter": null, "note": "", "quote": "trích ngắn <= 15 từ", "kind": "explicit"}
  ],
  "plot_threads": [
    {"title": "", "type": "bí ẩn|phục bút|lời hứa|mối thù|mục tiêu|khác", "description": "", "opened_chapter": 0,
     "resolved_chapter": null, "resolution": "", "status": "open|resolved"}
  ]
}
```

Quy tắc bổ sung:
- `state_changes` bắt buộc ghi mọi thay đổi cảnh giới, đổi chủ vật phẩm, gia nhập/rời thế lực, chết/mất tích/bị thương nặng, đổi nơi ở quan trọng. Tên cảnh giới ghi đúng cách truyện gọi; nếu truyện chưa nêu cảnh giới rõ thì ghi mô tả ngắn và `kind` là `inferred`.
- `first_chapter` là chương trong lô này nơi thực thể xuất hiện đầu tiên (script sau sẽ xác định lần đầu toàn truyện).
- `named` của nhân vật là `false` nếu chỉ có chức danh hoặc mô tả, chưa có tên riêng.
- Cờ ranh giới CHỈ dùng ở mép lô, không đánh dấu cho từng chương giữa lô. `open_at_start` = true nếu sự kiện đã bắt đầu từ trước lô này (chương đầu lô mở giữa chừng); `open_at_end` = true nếu sự kiện chưa xong ở chương cuối lô. Sự kiện đã trọn vẹn trong lô thì cả hai đều false. `boundary` ở đầu file tổng hợp cùng ý.
- `winner` chỉ điền khi có trận chiến/đấu thật sự phân thắng thua; cuộc thi xếp hạng hay thử luyện thì để trống.
- `named` là true khi nhân vật có tên riêng, kể cả dạng "họ + chức danh" cố định (ví dụ "Mặc đại phu", "Vương hộ pháp"); false chỉ khi hoàn toàn thiếu tên (ví dụ "lão giả áo xanh", "tam thúc").
- `plot_threads`: chỉ ghi những mạch thực sự được gợi mở hoặc giải quyết trong lô này. Mạch mở trước đó mà lô này giải quyết thì vẫn ghi, với `opened_chapter` = null nếu không biết.
- Trường không có thông tin thì để chuỗi rỗng hoặc mảng rỗng, không bỏ khoá.
- Sau khi ghi file, kiểm tra parse được bằng Python. Nếu không chạy được lệnh kiểm tra thì nói rõ trong báo cáo.
- Báo cáo cuối chỉ một dòng: `OK <số nhân vật> <số sự kiện>` hoặc mô tả lỗi.
