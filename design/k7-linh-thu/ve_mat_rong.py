"""Ba phương án viền mặt cho khung 11 (rồng), thử trên rồng trắng. User chốt phương án 3 ngày 2026-12-25 (dùng trong dot2.rong()). Chỉ thay viền mặt; sừng, bờm, ngọc trán, mắt, mày, mũi, miệng, nanh, râu giữ nguyên.
Chạy: python3 -B ve_mat_rong.py -> mat-rong.svg / .png"""
import pathlib
import sys
import dot2 as D
import ghep as G

CU = 'M0 304C104 304 180 362 184 462C188 580 120 657 0 657C-120 657 -188 580 -184 462C-180 362 -104 304 0 304Z'


def doi_xung(dau, doan):
    """dau: (x, y) đỉnh trán; doan: các đoạn cong (x1, y1, x2, y2, x, y) nửa phải từ trán xuống cằm; nửa trái lấy đối xứng."""
    diem = [dau] + [(c[i], c[i + 1]) for c in doan for i in (0, 2, 4)]
    trai = [(-x, y) for x, y in diem[::-1]]
    f = lambda ds: ''.join('C' + ' '.join(f'{x} {y}' for x, y in ds[i:i + 3]) for i in range(0, len(ds), 3))
    return f'M{dau[0]} {dau[1]}' + f(diem[1:]) + f(trai[1:]) + 'Z'


MAT = {
    'Mặt cũ': CU,
    '1. Thon cằm': doi_xung((0, 304), [(98, 304, 176, 350, 182, 436), (186, 500, 160, 540, 128, 584), (100, 624, 66, 664, 0, 664)]),
    '2. Gò má, mõm nở': doi_xung((0, 304), [(88, 304, 164, 340, 176, 424), (180, 452, 188, 474, 196, 500), (180, 524, 142, 534, 124, 564), (114, 584, 126, 600, 120, 622), (110, 650, 56, 660, 0, 660)]),
    '3. Má vuốt nhọn': doi_xung((0, 302), [(82, 302, 158, 332, 172, 404), (178, 434, 192, 452, 216, 462), (206, 492, 186, 512, 160, 522), (150, 580, 84, 672, 0, 672)]),
}


# Bảng màu trắng bạc lúc user duyệt mẫu (khi đó còn là Giao Long trắng; con đó nay vẽ dáng giao)
TRANG = {'#4F7DAE': '#F4F6FA', '#3E6893': '#B8C2D0', '#EFE3C2': '#DCE7F1', '#F0E3BC': '#DCE7F1', '#CBB98A': '#A3B5C8', '#E2B24A': '#AFC1D6', '#F2D27A': '#8FBBE0'}


def con(d):
    s = D.T(D.rong(TRANG))
    assert s.count(D.MAT_RONG) == 1
    return s.replace(D.MAT_RONG, d)


DS = [(n, D.phong(lambda d=d: con(d), 1.28)) for n, d in MAT.items()]

if __name__ == '__main__':
    if sys.argv[1:2] == ['soi']:
        G.soi(sys.argv[2], DS)
    else:
        G.bang(pathlib.Path(__file__).parent, 'mat-rong', DS)
