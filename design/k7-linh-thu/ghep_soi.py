"""Ghép ảnh soi nhiều con vào một PNG (mỗi con cỡ 1,6) để rà một lượt: python3 -B ghep_soi.py <lô> <thư mục ra> [số...]"""
import pathlib, subprocess, sys
import khung as K
import dot4
ds, so = dot4.lo_ds(sys.argv[1]), [int(x) for x in sys.argv[3:]]
con = [ds[i - 1] for i in so] if so else ds
k, N = 1.6, 3
W, H = 440 * k, 480 * k
o = ''.join(f'<svg x="{W * (n % N)}" y="{H * (n // N)}" width="{W}" height="{H}" viewBox="0 0 440 480"><rect x="2" y="2" width="436" height="476" fill="#E9E5DB"/><g transform="translate(220,406)">{ve()}</g><text x="12" y="470" font-size="18">{ten}</text></svg>' for n, (ten, ve) in enumerate(con))
TW, TH = int(W * min(N, len(con))), int(H * -(-len(con) // N))
f = pathlib.Path(sys.argv[2]) / f'ghep-{sys.argv[1]}.svg'
f.parent.mkdir(parents=True, exist_ok=True)
f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{TW}" height="{TH}">{o}</svg>', encoding='utf8')
subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={f.with_suffix(".png")}', f'file://{f}'], capture_output=True, timeout=60, check=True)
print(f.with_suffix('.png'))
