"""Bảng so các bản sét của Minh Lôi Thú; bản cũ lấy từ git -> so-set-minh-loi.svg/png."""
import subprocess
import types

import dot1_lai as nay
import ghep as G


def cu(ma):
    m = types.ModuleType(f'cu_{ma}')
    exec(subprocess.run(['git', 'show', f'{ma}:./dot1_lai.py'], cwd=nay.d.t.D, capture_output=True, text=True, check=True).stdout, m.__dict__)
    return m.minh_loi


dau = cu('2aa4ef6')
G.bang(nay.d.t.D, 'so-set-minh-loi', [('1. Quấn chéo quanh chân', lambda: dau('A')), ('2. Leo dọc chân', lambda: dau('B')), ('3. Tỏa hai bên, cao', cu('d4ec643')),
                                      ('4. Tỏa hai bên, thấp', cu('edc66ac')), ('5. Hai tia, mỗi chân một kiểu', lambda: nay.minh_loi(nay.TIA_CHAN, 1)), ('6. Mới: nhiều sét hơn', lambda: nay.minh_loi(nay.TIA_NHIEU, 1))], 3)
