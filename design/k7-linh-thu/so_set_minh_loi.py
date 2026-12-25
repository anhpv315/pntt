"""Bảng so các bản sét của Minh Lôi Thú; bản cũ lấy từ git -> so-set-minh-loi.svg/png."""
import subprocess
import types

import dot1_lai as nay
import ghep as G


def cu(ma):
    m = types.ModuleType(f'cu_{ma}')
    exec(subprocess.run(['git', 'show', f'{ma}:./dot1_lai.py'], cwd=nay.d.t.D, capture_output=True, text=True, check=True).stdout, m.__dict__)
    return m


dau, nhieu = cu('2aa4ef6').minh_loi, cu('d4d226c')
G.bang(nay.d.t.D, 'so-set-minh-loi', [('1. Quấn chéo quanh chân', lambda: dau('A')), ('2. Leo dọc chân', lambda: dau('B')), ('3. Tỏa hai bên, cao', cu('d4ec643').minh_loi),
                                      ('4. Tỏa hai bên, thấp', cu('edc66ac').minh_loi), ('5. Hai tia, mỗi chân một kiểu', nhieu.minh_loi), ('6. Nhiều tia nhỏ', lambda: nhieu.minh_loi(nhieu.TIA_NHIEU)), ('7. Hiện tại: kiểu 1 rẽ nhánh', nay.minh_loi)], 3)
