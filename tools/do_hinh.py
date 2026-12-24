"""Đo khoảng hở trên/dưới của hình nhân vật để căn giữa theo chiều dọc trong khung (cần Google Chrome).

  python -B tools/do_hinh.py     -> design/k6-nhan-vat/can-giua.json {id: số đơn vị nâng hình lên}

Thứ tự khi thêm/sửa hình: xuat_hinh.py -> do_hinh.py -> xuat_hinh.py. Hình chưa đo thì không nâng.
Nâng tối đa NANG_MAX để người thấp vẫn thấy là thấp và chân không lơ lửng giữa khung.
"""
import http.server
import json
import re
import shutil
import subprocess
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HINH = ROOT / 'web/static/nhanvat'
OUT = ROOT / 'design/k6-nhan-vat/can-giua.json'
NANG_MAX = 36
TRANG = '''<script>(async()=>{const L=await(await fetch('/list')).json(),R={},c=document.createElement('canvas');c.width=204;c.height=277;
const x=c.getContext('2d',{willReadFrequently:true});for(const n of L){const i=new Image();i.src='/h/'+n;await i.decode();x.clearRect(0,0,204,277);
x.drawImage(i,0,0,204,277);const d=x.getImageData(0,0,204,277).data;let a=-1,b=0;for(let p=0;p<204*277;p++)if(d[p*4+3]>120){const y=p/204|0;if(a<0)a=y;b=y}
R[n]=[a*2,(276-b)*2]}await fetch('/xong',{method:'POST',body:JSON.stringify(R)})})()</script>'''


def main():
    kq, xong = {}, threading.Event()

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def gui(self, b, t):
            self.send_response(200)
            self.send_header('Content-Type', t)
            self.end_headers()
            self.wfile.write(b)

        def do_GET(self):
            if self.path == '/list':
                self.gui(json.dumps(sorted(f.name for f in HINH.glob('*.svg'))).encode(), 'application/json')
            elif self.path.startswith('/h/'):
                self.gui((HINH / Path(self.path).name).read_bytes(), 'image/svg+xml')
            else:
                self.gui(TRANG.encode(), 'text/html')

        def do_POST(self):
            kq.update(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
            self.gui(b'', 'text/plain')
            xong.set()

    sv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=sv.serve_forever, daemon=True).start()
    tam = tempfile.mkdtemp()
    p = subprocess.Popen(['google-chrome', '--headless', '--no-sandbox', f'--user-data-dir={tam}', '--remote-debugging-port=0',
                          f'http://127.0.0.1:{sv.server_port}/'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ok = xong.wait(300)
    p.terminate()
    p.wait()
    shutil.rmtree(tam, ignore_errors=True)
    if not ok:
        raise SystemExit('Chrome không trả kết quả đo')
    ra = {}
    for n, (tren, duoi) in kq.items():
        da_nang = float(re.search(r'viewBox="-204 (-?[\d.]+)', (HINH / n).read_text(encoding='utf8'))[1]) + 514
        ra[n[:-4]] = max(0, min(NANG_MAX, round((tren + da_nang - (duoi - da_nang)) / 2)))
    OUT.write_text(json.dumps(ra, indent=0) + '\n', encoding='utf8')
    print(len(ra), 'hình; nâng Hàn Lập', ra['c00001'], '; chạm trần', sum(v == NANG_MAX for v in ra.values()))


if __name__ == '__main__':
    main()
