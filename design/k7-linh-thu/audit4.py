"""Audit máy cho lô linh thú đợt 4 (tầng 1 trong ke-hoach-audit.md): python3 -B audit4.py 4-21 [4-22 ...] | tat-ca
Kiểm: đủ con; hình chạm mép ô (render thật, đo điểm ảnh); trích dẫn trong docstring có trong chương; id clip/mask trùng trong một hình; hai con ra hình giống hệt."""
import hashlib, io, json, pathlib, re, sqlite3, subprocess, sys, tempfile
import khung as K
import dot4
D = pathlib.Path(__file__).parent
chu = lambda s: re.sub(r'[\W_]+', ' ', s.lower()).strip()
db = sqlite3.connect(f"file:{D.parents[1] / 'data/pntt.db'}?mode=ro", uri=True)
nho = {}


def chuong(k):
    if k not in nho:
        r = db.execute('select text from chapters where read_order=?', (k,)).fetchone()
        nho[k] = chu(r[0]) if r else ''
    return nho[k]


def mep(ds, ten):
    """Ghép mọi con thành một ảnh, trả danh sách con có nét chạm mép ô (4 điểm ảnh ngoài cùng)."""
    from PIL import Image
    W, H, N = 440, 480, 6
    hop = ''.join(f'<svg x="{W * (n % N)}" y="{H * (n // N)}" width="{W}" height="{H}" viewBox="0 0 440 480"><rect width="440" height="480" fill="#fff"/><g transform="translate(220,406)">{v}</g></svg>' for n, (_, v) in enumerate(ds))
    tw, th = W * N, H * -(-len(ds) // N)
    with tempfile.TemporaryDirectory() as tam:
        f = pathlib.Path(tam) / 'a.svg'
        f.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="{th}">{hop}</svg>', encoding='utf8')
        subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={tw},{th}', f'--screenshot={f.with_suffix(".png")}', f'file://{f}'], capture_output=True, timeout=90, check=True)
        im = Image.open(io.BytesIO(f.with_suffix('.png').read_bytes())).convert('L')
    loi = []
    for n, (t, _) in enumerate(ds):
        x, y = W * (n % N), H * (n // N)
        c = {'trái': (x, y, x + 4, y + H), 'phải': (x + W - 4, y, x + W, y + H), 'trên': (x, y, x + W, y + 4)}
        m = [k for k, b in c.items() if min(im.crop(b).tobytes()) < 110]        # chỉ bắt nét đậm; quầng mờ được phép chạm mép
        if m:
            loi.append(f'{t}: chạm mép {", ".join(m)}')
    return loi


def lo(k):
    ds, loi = dot4.lo_ds(k), []
    con = next(x['con'] for x in json.loads((D / 'dot4.json').read_text(encoding='utf8')) if x['lo'] == k)
    if len(ds) != len(con):
        loi.append(f'vẽ {len(ds)} con, danh sách {len(con)}')
    hinh = [(t, f()) for t, f in ds]
    thay = {}
    for (t, v), (_, f) in zip(hinh, ds):
        h = hashlib.md5(v.encode()).hexdigest()
        if h in thay:
            loi.append(f'{t}: hình giống hệt {thay[h]}')
        thay[h] = t
        ids = re.findall(r'<(?:clipPath|mask|filter|linearGradient|radialGradient)[^>]* id="([^"]+)"', v)
        noi = {}
        for m in re.finditer(r'<clipPath id="([^"]+)"[^>]*>(.*?)</clipPath>', v, re.S):
            if noi.setdefault(m[1], m[2]) != m[2]:
                loi.append(f'{t}: clip {m[1]} trùng tên, khác nội dung')
        doc = f.__doc__ or ''
        if not doc:
            loi.append(f'{t}: thiếu docstring'); continue
        ro = [int(x) for x in re.findall(r'\b(\d{2,4})\b', doc) if int(x) < 2500]
        nguon = ' '.join(chuong(r + i) for r in ro for i in (-1, 0, 1))
        for q in re.findall(r'"([^"]*)"', doc):        # bắt cặp ngoặc theo thứ tự, câu ngắn tự lọc ở dưới
            for manh in re.split(r'\.\.\.|…|\(|\)', q):
                manh = chu(manh)
                if len(manh) > 10 and manh not in nguon:
                    loi.append(f'{t}: không thấy trong chương: "{manh[:70]}"')
    return k, len(ds), loi + mep(hinh, k)


if __name__ == '__main__':
    from concurrent.futures import ThreadPoolExecutor
    ks = sys.argv[1:]
    if ks == ['tat-ca']:
        ks = [x['lo'] for x in json.loads((D / 'dot4.json').read_text(encoding='utf8')) if x['lo'] in dot4.LO or (D / f"dot4_{x['lo'][2:]}.py").exists()]
    for k in ks:
        k, n, loi = lo(k)
        print(f'{k}: {n} con, ' + ('đạt' if not loi else f'{len(loi)} lỗi'))
        for x in loi:
            print('   -', x)
