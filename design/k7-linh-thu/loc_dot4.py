"""Lọc sơ đợt 4 (linh thú chỉ có trong 1 lô) theo luật user 2026-12-25 -> loc-dot4.md. Chạy: python -B design/k7-linh-thu/loc_dot4.py
Dò bằng từ khóa trên tên + mô tả trong DB, chưa đọc chương gốc: chỉ để chia thứ tự làm, không phải kết luận cuối."""
import re
import sqlite3
from pathlib import Path

D = Path(__file__).parent
LOAI = ('xà|rắn|mãng|giao|long|rồng|hổ|sư|báo|lang|sói|khuyển|chó|hầu|viên|vượn|khỉ|gấu|hùng|ngưu|trâu|bò|tê|mã|ngựa|lộc|hươu|dê|dương|heo|lợn|trư|thử|chuột|'
        'thỏ|miêu|mèo|hồ|cáo|chồn|điêu|tượng|voi|lân|điểu|chim|ưng|hạc|phượng|hoàng|tước|nha|quạ|yến|bằng|thứu|bức|dơi|quy|rùa|miết|ba ba|thiềm|cóc|ếch|ngạc|cá|ngư|'
        'giải|cua|tôm|trai|bạng|ốc|nhện|thù|chu|yết|hạt|bọ cạp|ngô công|rết|phong|ong|nghĩ|kiến|điệp|bướm|nga|tằm|tàm|trùng|sâu|bọ|đường lang|thằn lằn|tích dịch|giáp|'
        'khôi lỗi|con rối|rối|thi|dạ xoa|quỷ|khô lâu|nhân|hoa|thụ|cây|sâm|chi|lừa|đà|kê|gà|vịt|anh|mực|bạch tuộc|chương|đỉa|cầm|kỳ lân|muỗi|ruồi|ve|châu chấu|nhím|cọp|thỏ')
MAU = 'đỏ|đen|trắng|xanh|vàng|tím|bạc|lam|lục|xám|hồng|nâu|hắc|bạch|huyết|kim|ngân|thanh|hỏa|băng|lôi|tử|ngọc|đồng'
HINH = 'sừng|đầu|mắt|cánh|vảy|đuôi|chân|lông|dài|cao|trượng|thước|hình|giống|mặt|răng|móng|vuốt|thân|to|nhỏ'
NHOM = {'du': 'Đủ loài, màu và nét dáng: vẽ được', 'suy': 'Biết loài, thêm màu hoặc nét dáng: vẽ được, phần thiếu suy ra',
        'it': 'Chỉ có một manh mối: đọc chương rồi quyết', 'khong': 'Chưa thấy manh mối: đọc chương, vẫn không có gì thì dùng hình bóng không xác định'}


def co(mau, s):
    return bool(re.search(rf'(?<!\w)(?:{mau})(?!\w)', s.lower()))


db = sqlite3.connect(f"file:{D.parents[1] / 'data/pntt.db'}?mode=ro", uri=True)
ra = {k: [] for k in NHOM}
for i, ten, ro, mt in db.execute("""select id, name, first_ro, coalesce(description,'') from entities where etype='creature' and n_batches<2
        and flags not like '%hidden%' and flags not like '%generic%' order by first_ro, id"""):
    a, b, h = co(LOAI, f'{ten} {mt}'), co(MAU, f'{ten} {mt}'), co(HINH, mt)
    ra['du' if a and b and h else 'suy' if a and (b or h) else 'it' if a or b or h else 'khong'].append(f'- {i} **{ten}** (ro {ro}): {mt}')
md = ['# Lọc sơ đợt 4', '', 'Sinh từ `loc_dot4.py`, dò từ khóa, chưa đọc chương gốc.', '']
for k, v in ra.items():
    md += [f'## {NHOM[k]} ({len(v)})', '', *v, '']
    print(k, len(v))
(D / 'loc-dot4.md').write_text('\n'.join(md), encoding='utf8')
