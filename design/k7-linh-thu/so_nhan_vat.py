"""So khung linh thú với hình nhân vật thật trên web -> so-nhan-vat.png. Chỉ để so, không sửa khung.
Hàng 1: khung hiện tại. Hàng 2: thêm viền trắng, nét 4 như nhân vật. Hàng 3: như hàng 2, mắt nhỏ kiểu nhân vật."""
import re
import subprocess

import khung as K

D = K.t.D
WEB = D.parents[1] / 'web/static/nhanvat'
CON = ['Thú ngồi *', 'Vượn đứng *', 'Bọ cạp *', 'Chim đậu *', 'Rắn *']
HAO = '<filter id="hao" filterUnits="userSpaceOnUse" x="-215" y="-400" width="430" height="440" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="7"/><feGaussianBlur stdDeviation="1" result="b"/><feFlood flood-color="#F1ECE0" flood-opacity=".95"/><feComposite in2="b" operator="in" result="h"/><feMerge><feMergeNode in="h"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'


def mat_nho(b, mau, k=1, x=0, y=0, doc=True):
    s = K.doi(b.e(36, 0, 11, 14, mau, 3)) + ''.join(b.e(q, 0, 6, 9, K.CON, 0) + b.e(q - 3, -5, 3, 4, '#FFF', 0) for q in (-36, 36))
    return K.dat(x, y, k, s + K.doi(b.n_('M22-20Q36-28 50-21', 4)))


def nhan_vat(i, x, y):
    s = re.sub(r'\bhao\b', 'h' + i, (WEB / f'{i}.svg').read_text(encoding='utf8'))
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s)[1].split()]
    return f'<svg x="{x - 204}" y="{y + vb[1]}" width="{vb[2]}" height="{vb[3]}" ' + s[s.index('viewBox'):]


def vien(s):
    """Tách bóng dưới chân ra khỏi viền trắng, đổi nét 3.6 thành 4."""
    bong, than = re.match(r'(<ellipse[^>]*/>|<g[^>]*><ellipse[^>]*/></g>)?(.*)', s, re.S).groups()
    return (bong or '') + f'<g filter="url(#hao)">{than}</g>'.replace('stroke-width="3.6"', 'stroke-width="4"').replace('#22262C', '#2A2E33')


def main():
    W, H, ds, o = 420, 540, dict(K.KHUNG), ''
    for r, nhan in enumerate(('1. Hiện tại', '2. Thêm viền trắng, nét dày 4', '3. Như 2, mắt nhỏ kiểu nhân vật')):
        cu = K.mat
        if r == 2:
            K.mat = mat_nho
        y = r * H + 510
        o += f'<text x="24" y="{r * H + 40}" font-size="30" font-weight="700" fill="#15302A">{nhan}</text>' + nhan_vat(('c00001', 'c00002', 'c00006')[r], W / 2, y)
        for c, ten in enumerate(CON):
            s = ds[ten]()
            o += f'<g transform="translate({W * (c + 1) + W / 2},{y})">{vien(s) if r else s}</g>'
        K.mat = cu
    TW, TH = W * (len(CON) + 1), H * 3
    svg = D / 'so-nhan-vat.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}" font-family="sans-serif"><defs>{HAO}</defs><rect width="100%" height="100%" fill="#DAD5C8"/>{o}</svg>', encoding='utf8')
    subprocess.run(['google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={D / "so-nhan-vat.png"}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == '__main__':
    main()
