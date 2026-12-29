"""Sinh trang lướt duyệt đợt 4: duyet-dot4.html (mở thẳng bằng trình duyệt, hình lấy từ web/static/linhthu).  ../../.venv/bin/python -B duyet_html.py
Không góp ý = đã duyệt (user chốt 2026-12-29). Góp ý ghi ở duyet-gop-y.json {id: {"gop_y": lời user, "sua": đã sửa gì, để trống nếu chưa, "vong": 1}}:
viền đỏ = chưa sửa, viền vàng = đã sửa chờ xem lại. Hình trước khi sửa chép vào duyet-cu/<id>.svg để hiện cạnh hình mới. Góp ý lại thì tăng vong."""
import html, json, pathlib, re
import dot4
D = pathlib.Path(__file__).parent; SVG = '../../web/static/linhthu/'
E = lambda s: html.escape(s or '')
fg = D / 'duyet-gop-y.json'; GY = json.loads(fg.read_text(encoding='utf8')) if fg.exists() else {}; dung = set()
VONG = max((g.get('vong', 1) for g in GY.values()), default=1)  # mục không góp ý ở vòng này: đánh dấu sẵn "Được"
def gy(i):
    """(thuộc tính, khối góp ý) của mục i."""
    if i not in GY: return f' data-duoc="{VONG}"', ''
    g = GY[i]; dung.add(i); h_ = 'x00386' if i == 'G-149' else i; cu = D / 'duyet-cu' / f'{h_}.svg'
    return (f' data-f="{"vang" if g.get("sua") else "do"}" data-r="{g.get("vong", 1)}"', '<div class="gy"><b>Bạn góp ý:</b> ' + E(g['gop_y']) + ('<br><b>Đã sửa:</b> ' + E(g['sua']) if g.get('sua') else '<br><b>Chưa sửa</b>')
            + (f'<br>Hình trước khi sửa:<img src="duyet-cu/{h_}.svg" alt="hình cũ">' if cu.exists() else '') + '</div>')
kh = (D / 'ke-hoach-dot4.md').read_text(encoding='utf8')
tt = {m[1]: (m[2].strip(), m[3].strip()) for m in re.finditer(r'^\| (4-\d\d) \| (.*?) \| [^|]* \| ([^|]*) \|$', kh, re.M)}
DOAN = re.compile(r'theo tên|chỉ có tên|chỉ nhắc|không tả|hình bóng|suy ra|suy luận|suy đoán|hiểu là|hiểu theo', re.I)
def co(i): return (D / SVG / f'{i}.svg').exists()
def hinh(i, t): return f'<img loading="lazy" src="{SVG}{i}.svg" alt="{E(t)}">' if co(i) else '<div class="khong">chưa có hình</div>'
def the(i, ten, phu, note, lop='', nhan='', ma=None):
    a, b = gy(ma or i)
    return (f'<article class="con {lop}" id="{ma or i}"{a} data-ten="{E(ten)}"><div class="h">{hinh(i, ten)}</div><h3>{E(ten)}</h3><p class="m">{i} · {phu}{nhan}</p>'
            f'<p class="g" title="Bấm để xem đủ">{note}</p>{b}<div class="nut"><button data-v="ok">Được</button><button data-v="sua">Cần sửa</button></div><input placeholder="Góp ý" hidden></article>')
nhom, tong, ndoan, thieu = {}, 0, 0, []
for lo in json.loads((D / 'dot4.json').read_text(encoding='utf8')):
    k = lo['lo']; ds = dot4.lo_ds(k); assert len(ds) == len(lo['con']), k
    r = ''
    for c, (_, ve) in zip(lo['con'], ds):
        doc = re.sub(r'\s+', ' ', ve.__doc__ or ''); d = bool(DOAN.search(doc)); tong += 1; ndoan += d
        if not co(c['id']): thieu.append(c['id'])
        r += the(c['id'], c['ten'], f"chương {c['ro']}", E(doc), 'doan' if d else '', ' · <b>đoán hình</b>' if d else '')
    dang, t = tt[k]
    nhom.setdefault(dang, []).append(f'<section class="lo {"xong" if t == "đã duyệt" else ""}" id="lo{k}"><h2>Lô {k} <small>{E(dang)} · {len(ds)} con · {E(t)}</small></h2><div class="luoi">{r}</div></section>')
an, lo = '', ''
nan = 0
for l in kh.splitlines():
    if m := re.match(r'^## Lô (4-\d\d)', l): lo = m[1]
    if m := re.match(r'^- ~~(x\d{5}) \*\*(.*?)\*\* \(ro (\d+)\)(?::? ?(.*?))~~ ẩn:? ?(.*)$', l):
        nan += 1
        g = next((x for x in re.findall(r'x\d{5}', m[5]) if co(x) and x != m[1]), None)
        a, b = gy(m[1])
        an += (f'<tr id="{m[1]}"{a} class="con" data-ten="{E(m[2])}"><td>{hinh(g, g) if g else ""}</td><td><b>{E(m[2])}</b><br><small>{m[1]} · chương {m[3]} · lô {lo}</small></td><td>{E(m[4])}</td><td>{E(m[5])}{b}</td>'
               '<td><div class="nut"><button data-v="ok">Ẩn đúng</button><button data-v="sua">Hiện lại</button></div><input placeholder="Góp ý" hidden></td></tr>')
assert nan == len(re.findall(r'^- ~~', kh, re.M)), 'sót mục ẩn'
CHUA = sum(not g.get('sua') for g in GY.values())
muc = ''.join(f'<div><b>{E(d)}</b> ' + ' '.join(f'<a href="#lo{k}">{k}</a>' for k in re.findall(r'id="lo(4-\d\d)"', ''.join(v))) + '</div>' for d, v in nhom.items())
hoi = the('x00124', 'G-148: Âm thú bốn mắt', 'chương 568', 'Chương 567 tả "một đôi cánh khổng lồ", hình đã duyệt không có cánh. "Được" = giữ nguyên, "Cần sửa" = thêm cánh.') + \
      the('x00386', 'G-149: viền bóng đất', 'ví dụ long mã thú', 'Bấm "Nền tối" để thấy viền sáng bọc bóng đất. "Được" = giữ nguyên, "Cần sửa" = sửa cho mọi hình, kể cả hình đã duyệt.', ma='G-149')
CSS = '''*{box-sizing:border-box}:root{--n:#f5f3ee;--c:#fff;--t:#22252b;--m:#666b75;--v:#d9d5cb;--x:#1c6b57}body.toi{--n:#14171d;--c:#1e232c;--t:#e8e6e0;--m:#a0a6b2;--v:#363d49;--x:#6fcbb0}
body{margin:0;background:var(--n);color:var(--t);font:15px/1.45 system-ui,sans-serif}header{position:sticky;top:0;z-index:2;background:var(--c);border-bottom:1px solid var(--v);padding:8px 20px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
main{padding:12px 20px 60px}h1{font-size:18px;margin:0}h2{font-size:18px;margin:26px 0 10px;scroll-margin-top:70px}small,.m{color:var(--m);font-weight:400}a{color:var(--x)}.muc div{margin:3px 0}
.luoi{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}.con{scroll-margin-top:70px}article{background:var(--c);border:2px solid var(--v);border-radius:8px;padding:8px;display:flex;flex-direction:column}
article img{width:100%;aspect-ratio:1;display:block}h3{font-size:15px;margin:4px 0 0}p{margin:2px 0}.m{font-size:13px}.m b{color:#c0601c}.g{font-size:13px;cursor:pointer;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.g.mo{display:block}
button{font:inherit;font-size:13px;padding:4px 10px;border:1px solid var(--v);border-radius:6px;background:transparent;color:inherit;cursor:pointer}.nut{display:flex;gap:6px;margin-top:auto;padding-top:6px}.nut button{flex:1}input:not([type]){width:100%;margin-top:6px;padding:5px;font:inherit;font-size:13px;background:var(--n);color:inherit;border:1px solid var(--v);border-radius:6px}
[data-k=ok]{border-color:#3d9a7c}[data-k=ok] [data-v=ok]{background:#2c7d63;color:#fff}[data-k=sua],[data-f=do]{border-color:#e02424;outline:5px solid #e02424;box-shadow:inset 0 0 26px 6px #e0242480}[data-f=vang]:not([data-k=ok]):not([data-k=sua]){border-color:#e0a800;outline:5px solid #f2b800;box-shadow:inset 0 0 26px 6px #f2b80099}.gy{font-size:13px;margin-top:6px;padding-top:6px;border-top:1px solid var(--v)}.gy img{width:110px;height:110px;aspect-ratio:auto}[data-k=sua] [data-v=sua]{background:#b8501a;color:#fff}
table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid var(--v);padding:6px;text-align:left;vertical-align:top;font-size:14px}td img{width:90px;height:90px}
body.ld article:not(.doan),body.cd .lo.xong,body.ls .con:not([data-k=sua]):not([data-f]),body.ls .lo:not(:has([data-k=sua],[data-f])){display:none}body.ld #hoi article{display:flex}[hidden]{display:none!important}'''
JS = '''const K='duyet-dot4',S=JSON.parse(localStorage.getItem(K)||'{}'),$=s=>document.querySelectorAll(s);
function ve(c){const s=S[c.id]||{};c.dataset.k=s.k||'';const i=c.querySelector('input');i.hidden=s.k!='sua';i.value=s.g||''}
function luu(){localStorage.setItem(K,JSON.stringify(S));const v=Object.values(S);dem.textContent=v.filter(x=>x.k=='ok').length+' được, '+v.filter(x=>x.k=='sua').length+' cần sửa'}
$('.con').forEach(c=>{const o=S[c.id];if(o&&c.dataset.f=='vang'&&o.r!=c.dataset.r)delete S[c.id];if(c.dataset.duoc&&(S[c.id]||{}).r!=c.dataset.duoc)S[c.id]={k:'ok',r:c.dataset.duoc};ve(c);c.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>{const s=S[c.id]||{};s.k=s.k==b.dataset.v?'':b.dataset.v;if(c.dataset.f=='vang')s.r=c.dataset.r;if(c.dataset.duoc)s.r=c.dataset.duoc;if(s.k||s.g||c.dataset.duoc)S[c.id]=s;else delete S[c.id];ve(c);luu()});c.querySelector('input').oninput=e=>{(S[c.id]=S[c.id]||{}).g=e.target.value;luu()}});
$('.g').forEach(g=>g.onclick=()=>g.classList.toggle('mo'));$('[data-l]').forEach(i=>i.onchange=()=>document.body.classList.toggle(i.dataset.l,i.checked));
chep.onclick=async()=>{const d=[...$('.con')].filter(c=>(S[c.id]||{}).k=='sua').map(c=>'- '+c.id+' '+c.dataset.ten+(c.closest('#an')?' [hiện lại]':'')+': '+(S[c.id].g||'cần sửa'));
ra.value='Góp ý đợt 4:\\n'+(d.join('\\n')||'(không có)')+'\\nCòn lại: được';ra.hidden=false;ra.select();let r=false;try{await navigator.clipboard.writeText(ra.value);r=true}catch(e){r=document.execCommand('copy')}chep.textContent=r?'Đã chép':'Chép tay ô bên dưới';setTimeout(()=>chep.textContent='Chép góp ý',2500)};luu()'''
assert dung == set(GY), f'mã góp ý không có trên trang: {set(GY) - dung}'
(D / 'duyet-dot4.html').write_text(f'''<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Duyệt linh thú đợt 4</title><style>{CSS}</style><body>
<header><h1>Linh thú đợt 4</h1><label><input type="checkbox" data-l="toi"> Nền tối</label><label><input type="checkbox" data-l="ld"> Chỉ con đoán hình</label><label><input type="checkbox" data-l="cd"> Bỏ lô đã duyệt</label><label><input type="checkbox" data-l="ls"> Chỉ mục góp ý</label><span id="dem"></span><button id="chep">Chép góp ý</button></header>
<main><textarea id="ra" hidden rows="8" style="width:100%"></textarea><p>{tong} con, trong đó {ndoan} con được gắn nhãn "đoán hình" (ghi chú cho biết truyện không tả hoặc vẽ theo tên). Bấm vào ghi chú để đọc đủ. Không góp ý nghĩa là đã duyệt. Viền đỏ: cần sửa ({CHUA} mục đã nhận, chưa sửa). Viền vàng: đã sửa, chờ xem lại ({len(GY) - CHUA} mục).</p>
<div class="muc">{muc}<div><a href="#hoi">Hai câu hỏi đã chốt</a> · <a href="#an">{nan} mục đã ẩn</a></div></div>
<section id="hoi"><h2>Hai câu hỏi đã chốt</h2><div class="luoi">{hoi}</div></section>{''.join(''.join(v) for v in nhom.values())}
<section id="an"><h2>Mục đã ẩn <small>{nan} mục; hình là con được giữ lại thay cho nó</small></h2><table><tr><th>Hình giữ lại<th>Mục ẩn<th>Mô tả<th>Lý do<th></tr>{an}</table></section></main><script>{JS}</script></body></html>''', encoding='utf8')
print(f'{tong} con, {ndoan} đoán hình, {nan} mục ẩn, thiếu hình: {thieu}')
