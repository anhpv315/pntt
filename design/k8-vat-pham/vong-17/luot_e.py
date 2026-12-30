"""Trang lướt hạng E, chia trang theo lô, chỉ nghe trên máy này. Chạy: python3 luot_e.py [cổng] -> http://127.0.0.1:8765
/ : món còn câu hỏi. /lo/NN : cả lô. Góp ý tự lưu vào gop-y-hang-e.json, dạng {"i01234": {"chon": "", "gop_y": "..."}}."""
import html, sys
import chon_server as S, hang_e as E
LO = sorted(p.stem for p in (E.DE / 'khai').glob('*.tsv'))
S.F = E.D / 'gop-y-hang-e.json'
S.HOP_LE = {r['id']: {''} for n in LO for r in E.doc(E.DE / 'khai' / f'{n}.tsv')} | {'chung': {''}}
MUC = {'CH': 'truyện tả', 'SL': 'SL', 'BONG': 'bóng', 'BO': 'không vẽ'}
CSS = 'nav{display:flex;flex-wrap:wrap;gap:4px;width:100%}nav a{color:#FBF8F1;padding:2px 8px;border-radius:6px;text-decoration:none}nav a[aria-current]{background:#D9B45B;color:#2A2E33}nav a:hover{text-decoration:underline}main p.hoi{color:#8A2A1E;font-weight:600}'
hoi = lambda r: r['hoi'].strip() not in ('', '-') and not r['hoi'].strip().lower().startswith('trùng')
def trang(lo):
    d = S.doc(); tm = E.ten_mon(); ds = [r for n in ([lo] if lo else LO) for r in E.doc(E.DE / 'khai' / f'{n}.tsv') if lo or hoi(r)]; s = ''
    ds.sort(key=lambda r: (r['muc'] == 'BO', not hoi(r)))
    for r in ds:
        g = html.escape(d.get(r['id'], {}).get('gop_y', '')); t = html.escape(tm.get(r['id'], r['id']))
        h = S.svg(E.ve(r), 'to') if r['muc'] != 'BO' else ''
        s += (f'<section data-so="{r["id"]}">{h}<h2>{t}</h2><p>{MUC[r["muc"]]}: {html.escape(r["can_cu"])}</p>' + (f'<p class="hoi">{html.escape(r["hoi"])}</p>' if hoi(r) else '')
              + f'<details{" open" if g or not lo else ""}><summary>Góp ý</summary><textarea aria-label="Góp ý {t}" placeholder="Cần sửa gì">{g}</textarea></details></section>')
    s += f'<section class="rong"><h2>Góp ý chung</h2><textarea aria-label="Góp ý chung" placeholder="Nhận xét cho cả bộ">{html.escape(d.get("chung", {}).get("gop_y", ""))}</textarea></section>'
    nav = ''.join(f'<a href="{u}"{" aria-current=page" if n == lo else ""}>{c}</a>' for n, u, c in [('', '/', 'Câu hỏi')] + [(n, f'/lo/{n}', n) for n in LO])
    js = S.JS.replace("n+'/'+document.querySelectorAll('section[data-so]').length+' mục đã chọn'", "document.querySelectorAll('section[data-so]').length+' món. SL = suy luận'")
    ten = f'Hạng E, lô {lo}' if lo else 'Hạng E, món cần hỏi'
    return f'<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{ten}</title><style>{S.CSS}{S.CSS_LUOT}{CSS}</style><header><h1>{ten}</h1><span id="dem"></span><span id="tt" role="status">Góp ý tự lưu khi gõ</span><nav>{nav}</nav></header><main>{s}</main><script>{js}</script></html>'
class H(S.H):
    def do_GET(self):
        lo = self.path[4:] if self.path.startswith('/lo/') else ''
        if self.path != '/' and lo not in LO: return self.tra(404)
        self.tra(200, trang(lo).encode())
if __name__ == '__main__':
    cong = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    S.CHO_PHEP = {f'127.0.0.1:{cong}', f'localhost:{cong}'}
    print(f'http://127.0.0.1:{cong}', flush=True)
    S.ThreadingHTTPServer(('127.0.0.1', cong), H).serve_forever()
