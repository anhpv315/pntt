# Vẽ hàng loạt nhân vật có tả + chữ ký phiến lá

date: 2026-12-23
state: DONE
commit: 2279cdb

## Mục tiêu
- Vẽ hết người có câu tả ngoại hình còn lại (368), tạo chữ ký chung cho nét vẽ cả bộ.

## Phát hiện
- Agent tả ít dễ ra cùng một khuôn (tóc đen dài, búi, áo trơn); lượt 1 có cặp giống tới 3,9 điểm, sau khi thêm quy tắc chia kiểu tóc thì các lượt sau hầu hết từ 6 trở lên.
- "Thiếu nữ" bị agent hiểu thành trẻ con (mái bằng + mắt to); đã sửa 10 người và thêm quy tắc tuổi.
- Chrome không chụp nổi ảnh cao hơn ~16.000 px.

## Quyết định
- Chữ ký bộ: phiến lá (hoa văn Chưởng Thiên Bình) giấu trên đai, lá to nghiêng trái, viền đen 4px, gân 3px (user chốt).
- Người không có tả: chưa vẽ.
- Cặp giống: sửa dưới 6 điểm, chấp nhận từ 6 cho nhân vật phụ.

## Thay đổi quan trọng
- `ve_nhan_vat.py`: `la_ky` trong `dai_eo`.
- `luot_lon.py` nạp `bang_them.py` (bảng 13–31); `gop_luot.py`, `hang-doi/` (hàng đợi, prompt, phiếu, báo cáo, `giong_bang.py`).
- Cốc Song Bồ tách khỏi Ngụy Vô Nhai (rắn phỉ thúy, áo lam, không xoã tóc).

## Bổ sung cuối phiên
- Quy tắc cho skill audit vẽ nhân vật: `design/k6-nhan-vat/quy-tac-audit.md` (17 quy tắc, 7 nhóm, có cách kiểm và ví dụ).
- Nhóm chỉ có hình thú, nhiều đầu/nhiều tay: để đợt linh trùng, linh thú (danh sách ở ke-hoach.md).
- Người không có câu tả (365): mẫu "bóng mực khói" ở `bong.py` → `thu-bong.png` (dáng khung A tô mực, không mặt, viền khói, mờ về chân, chỉ còn dải đai và lá chữ ký); chờ user duyệt để dựng bảng.
