# Kế hoạch audit linh thú đợt 4 (lập 2026-12-27)

User giao tự quyết cách audit. Phạm vi: 51 lô, khoảng 670 con; con đã duyệt (4-01 đến 4-09) chỉ rà bằng máy, chỉ sửa khi sai câu gốc.

## Ba tầng
1. **Máy, chạy sau mỗi lô** (`audit4.py <lô>`): thiếu hoặc thừa con; hình chạm mép ô; trích dẫn trong docstring không có trong chương; mã clip, mask trùng nhau; hai con ra hình giống hệt. Lỗi thì sửa ngay trong lô.
2. **Mắt, chạy sau mỗi đợt**: mở lại bảng của đợt, rà từng con theo bảng kiểm bên dưới, đọc lại câu gốc trong docstring rồi mới nhìn hình. Sửa trước khi commit đợt.
3. **Rà chéo, sau khi xong 51 lô**: xếp mọi con theo dáng (không theo lô) thành bảng nhỏ, tìm con na ná, cỡ lệch, phong cách lệch giữa lô đầu và lô cuối; đối chiếu với hình đã lên web (đợt 1 đến 3) để bắt mục trùng còn sót.

## Bảng kiểm mỗi con
- Đúng số đầu, mắt, cánh, chân, đuôi, sừng; đúng màu truyện tả; đúng loài.
- Bộ phận mọc từ thân, đúng lớp trước sau; không có gì lơ lửng.
- Không phi logic: thêm cánh tay mà quên bỏ chân khung, vật cầm không nằm trong tay, con bay có bóng đất, lửa hay sét ở con không thuộc hệ đó.
- Đúng mẫu đã chốt (lân, lang, ưng, rồng, giao, khôi lỗi, thi, cổ thú, đầu người k6).
- Che tên vẫn đoán được loài; thu nhỏ vẫn đọc được.

## Xếp loại và xử lý
- **Sai câu gốc, phi logic**: sửa ngay, ghi vào changelog.
- **Na ná con khác**: tách bằng màu hoặc nét riêng truyện có tả; truyện không tả thì đổi tư thế, không bịa chi tiết.
- **Suy đoán**: gom vào `audit-dot4.md` cho user chốt một lần.
- Việc không tự sửa được: ghi `agent-logs/gaps.md`.

## Đầu ra
`audit-dot4.md`: số con đạt, đã sửa, chờ user chốt. Xong audit mới xuất web; deploy và push hỏi user.
