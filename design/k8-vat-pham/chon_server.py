"""Trang chọn mẫu khung, chỉ nghe trên máy này. Chạy: python3 chon_server.py [cổng] -> http://127.0.0.1:8765
Lựa chọn và góp ý tự lưu vào chon-khung.json: {"34": {"chon": "A", "gop_y": "..."}}; chon có thể là "cu" (khung cũ), "chua" (chưa mẫu nào đạt), "bo" (bỏ khung)."""
import html, json, os, sys, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import khung_chon
from khung_chon import CHON, CU, CHU_CU, GHI_CHU, NHAN, TIEU_DE
from khung_vat import D, Mau

F = D / 'chon-khung.json'; KHOA = threading.Lock()
HOP_LE = {str(so): {a for a, _, _ in ds} | {'', 'cu', 'chua', 'bo'} for so, _, _, ds in CHON} | {'chung': {''}}
doc = lambda: json.loads(F.read_text(encoding='utf-8')) if F.exists() else {}
svg = lambda b, c: f'<svg class="{c}" viewBox="-4 -4 168 168" aria-hidden="true">{b}</svg>'

CSS = """:root{color-scheme:light}*{box-sizing:border-box}body{margin:0;background:#EFE9DC;color:#2A2E33;font:16px/1.5 system-ui,sans-serif}
header{position:sticky;top:0;z-index:2;background:#2A2E33;color:#FBF8F1;padding:12px 24px;display:flex;gap:8px 24px;align-items:center;flex-wrap:wrap}
h1{font-size:18px;margin:0}#tt{margin-left:auto}#tt.loi{background:#B3261E;padding:2px 10px;border-radius:6px}
main{max-width:1240px;margin:0 auto;padding:20px 24px 60px}section{padding:20px 0 26px;border-bottom:1px solid #CFC6B2;scroll-margin-top:60px}
h2{font-size:20px;margin:0}p{margin:4px 0 12px;max-width:75ch}.luoi{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
label.the{position:relative;display:block;background:#FBF8F1;border:2px solid #DDD5C3;border-radius:10px;padding:10px;cursor:pointer}label.the:hover{border-color:#98A4AF}
label.the:has(:checked){border-color:#14634C;box-shadow:0 0 0 2px #14634C}label.the:has(:focus-visible){outline:3px solid #D9B45B;outline-offset:3px}
label.the input{position:absolute;top:12px;left:12px;width:18px;height:18px;accent-color:#14634C}.to{display:block;width:100%;max-width:190px;margin:34px auto 0}.nho{position:absolute;top:8px;right:8px;width:40px}
.cu{opacity:.75}.ten{display:block;font-size:14px;line-height:1.35;margin-top:6px}.khac{display:flex;gap:8px 22px;flex-wrap:wrap;margin:14px 0 10px}.khac label{cursor:pointer}.khac input{accent-color:#14634C}
textarea{width:100%;min-height:62px;font:inherit;padding:8px 10px;border:1px solid #98A4AF;border-radius:8px;background:#fff;color:inherit;resize:vertical}"""
JS = """const tt=document.getElementById('tt'),dem=document.getElementById('dem');let hen={},cho=0;
function demLai(){let n=0;document.querySelectorAll('section[data-so]').forEach(s=>{if(s.querySelector('input:checked'))n++});dem.textContent=n+'/'+document.querySelectorAll('section[data-so]').length+' mục đã chọn'}
function bao(t,l){tt.textContent=t;tt.className=l?'loi':''}
async function luu(s){const so=s.dataset.so||'chung',c=s.querySelector('input:checked');cho++;bao('Đang lưu…');
try{const r=await fetch('/luu',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({so,chon:c?c.value:'',gop_y:s.querySelector('textarea').value})});if(!r.ok)throw 0;cho--;if(!cho)bao('Đã lưu')}
catch(e){cho--;bao('Chưa lưu được. Kiểm tra server còn chạy rồi sửa lại mục vừa nhập.',1)}}
document.querySelectorAll('section').forEach(s=>{const k=s.dataset.so||'chung';
s.addEventListener('change',e=>{if(e.target.type=='radio'){demLai();luu(s)}});
s.querySelector('textarea').addEventListener('input',()=>{bao('Đang nhập…');clearTimeout(hen[k]);hen[k]=setTimeout(()=>{delete hen[k];luu(s)},500)})});
addEventListener('beforeunload',e=>{if(cho||Object.keys(hen).length)e.preventDefault()});demLai();"""

CSS_LUOT = '''main{max-width:1500px;display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}main section{padding:10px;border:1px solid #DDD5C3;border-radius:10px;background:#FBF8F1}main section.rong{grid-column:1/-1}
main h2{font-size:15px;line-height:1.3}main .to{margin:0 auto 6px}main p{font-size:13px;line-height:1.35;margin:4px 0 8px;color:#555B62}summary{cursor:pointer;font-size:13px}section:has(textarea:not(:placeholder-shown)){border-color:#B3261E}'''
def trang_luot():   # lưới gọn để lướt; ô góp ý mở khi cần
    d = doc(); m = Mau(); s = ''
    for so, ten, gy, ds in CHON:
        g = html.escape(d.get(str(so), {}).get('gop_y', ''))
        s += f'<section data-so="{so}">{svg(ds[0][2](m), "to")}<h2>{html.escape(ten)}</h2><p>{html.escape(gy)}</p><details{" open" if g else ""}><summary>Góp ý</summary><textarea aria-label="Góp ý {html.escape(ten)}" placeholder="Cần sửa gì">{g}</textarea></details></section>'
    s += f'<section class="rong"><h2>Góp ý chung</h2><textarea aria-label="Góp ý chung" placeholder="Nhận xét cho cả bộ">{html.escape(d.get("chung", {}).get("gop_y", ""))}</textarea></section>'
    js = JS.replace("dem.textContent=n+'/'+document.querySelectorAll('section[data-so]').length+' mục đã chọn'", "dem.textContent=document.querySelectorAll('section[data-so]').length+' hình. SL = suy luận, truyện không tả'")
    return f'<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TIEU_DE}</title><style>{CSS}{CSS_LUOT}</style><header><h1>{TIEU_DE}</h1><span id="dem"></span><span id="tt" role="status">Góp ý tự lưu khi gõ</span></header><main>{s}</main><script>{js}</script></html>'

def trang():
    if getattr(khung_chon, 'LUOT', False): return trang_luot()
    d = doc(); m = Mau(); s = ''
    for so, ten, gy, ds in CHON:
        k = d.get(str(so), {}); ck = lambda v: ' checked' if k.get('chon') == v else ''
        the = lambda v, hinh, chu, c='': f'<label class="the {c}"><input type="radio" name="k{so}" value="{v}"{ck(v)}>{svg(hinh, "to")}{svg(hinh, "nho")}<span class="ten">{chu}</span></label>'
        s += (f'<section data-so="{so}"><h2>{so} {html.escape(ten)}</h2><p>{NHAN}: {html.escape(gy)}.' + (f'<br><b>Trả lời:</b> {html.escape(GHI_CHU[so])}' if so in GHI_CHU else '') + '</p><div class="luoi">'
              + ''.join(the(a, f(m), f'<b>{a}.</b> {html.escape(t)}') for a, t, f in ds) + the('cu', CU[so](m), CHU_CU, 'cu') + '</div><div class="khac">'
              + f'<label><input type="radio" name="k{so}" value="chua"{ck("chua")}> Chưa đạt</label><label><input type="radio" name="k{so}" value="bo"{ck("bo")}> Không vẽ món này</label></div>'
              + f'<textarea aria-label="Góp ý khung {so}" placeholder="Góp ý thêm, ví dụ: aura nhạt hơn, đổi màu chuôi">{html.escape(k.get("gop_y", ""))}</textarea></section>')
    s += f'<section><h2>Góp ý chung</h2><p>Nhận xét cho cả bộ.</p><textarea aria-label="Góp ý chung">{html.escape(d.get("chung", {}).get("gop_y", ""))}</textarea></section>'
    return f'<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TIEU_DE}</title><style>{CSS}</style><header><h1>{TIEU_DE}</h1><span id="dem"></span><span id="tt" role="status">Tự lưu khi chọn hoặc gõ</span></header><main>{s}</main><script>{JS}</script></html>'

class H(BaseHTTPRequestHandler):
    def tra(self, ma, b=b'', loai='text/html; charset=utf-8'):
        self.send_response(ma); self.send_header('Content-Type', loai); self.send_header('Content-Length', str(len(b))); self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        self.tra(200, trang().encode()) if self.path == '/' else self.tra(404)
    def do_POST(self):
        # bắt buộc JSON và đúng Host: trang web khác không ghi được vào đây
        n = int(self.headers.get('Content-Length') or 0)
        if self.path != '/luu' or self.headers.get('Content-Type') != 'application/json' or self.headers.get('Host') not in CHO_PHEP or n > 50000: return self.tra(400)
        try:
            v = json.loads(self.rfile.read(n)); so, chon, gy = v['so'], v['chon'], v['gop_y']
            assert chon in HOP_LE[so] and isinstance(gy, str)
        except (ValueError, KeyError, TypeError, AssertionError): return self.tra(400)
        with KHOA:
            d = doc(); d[so] = {'chon': chon, 'gop_y': gy.strip()}
            t = F.with_suffix('.tmp'); t.write_text(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True) + '\n', encoding='utf-8'); os.replace(t, F)
        self.tra(200, b'{}', 'application/json')
    def log_message(self, *a): pass

if __name__ == '__main__':
    cong = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    CHO_PHEP = {f'127.0.0.1:{cong}', f'localhost:{cong}'}
    print(f'http://127.0.0.1:{cong}', flush=True)
    ThreadingHTTPServer(('127.0.0.1', cong), H).serve_forever()
