"""Hai bản màu Thiên Long để user chọn: vàng (theo truyện, seq 2324) và lam trắng (màu tự chọn của bản cũ).
Chạy: python3 -B ve_thien_long.py -> thien-long.svg / .png"""
import pathlib
import dot1 as D
import ghep as G

DS = [('Vàng (theo truyện)', D.thien_long), ('Lam trắng (màu cũ)', lambda: D.thien_long(D.THIEN_LAM, '#4F86C6', '#33547F', '#1C2E48')), ('Chân Long (để so)', D.chan_long)]

if __name__ == '__main__':
    G.bang(pathlib.Path(__file__).parent, 'thien-long', DS)
