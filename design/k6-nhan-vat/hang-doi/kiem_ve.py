"""Gom cờ audit hình vẽ (skill pntt-ve-audit, quy-tac.md) cho cả bộ.
Chạy: python3 -B design/k6-nhan-vat/hang-doi/kiem_ve.py [--giong] -> hang-doi/audit/co.json + co.md
--giong: đo thêm cặp giống < 8 (cần bang-*.png mới render)."""
import re, sys, json, sqlite3, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent; D = H.parent; R = D.parents[1]
sys.path.insert(0, str(D))
import luot_lon as L, ve_nhan_vat as v

def khoa(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', re.sub(r'\(.*?\)', '', s.replace('đ', 'd'))).strip()

# ---- người đã vẽ
NG = []
for c in v.NV: NG.append(dict(c=c, bang=0))
for k, (_, ds) in sorted(L.BANG.items()):
    for c in ds: NG.append(dict(c=c, bang=k))

# ---- nguồn: nguon-luot-lon.md (truyện tả + chương), phiếu (tu_them)
NGUON = {}
for l in (D / 'nguon-luot-lon.md').read_text(encoding='utf8').splitlines():
    if l.startswith('| ') and not l.startswith('| Nhân vật'):
        o = [x.strip() for x in l.strip('|').split('|')]
        if len(o) >= 3: NGUON[o[0]] = dict(ta=o[1], ve=o[2])
TU = {}
for f in sorted(H.glob('phieu-L*.md')):
    cur = None
    for l in f.read_text(encoding='utf8').splitlines():
        if l.startswith('### '): cur = l[4:].strip()
        elif cur and l.startswith('tu_them:'): TU[cur] = l[8:].strip()
        elif cur and re.match(r"\s+[MF]\('", l):
            m = re.match(r"\s+[MF]\('([^']+)'", l)
            if m and m.group(1) != cur and cur in TU: TU[m.group(1)] = TU[cur]

# ---- DB: id theo tên, quan hệ, số lần nhắc
db = sqlite3.connect(R / 'data/pntt.db')
ID = {}
for cid, n in db.execute('select id, name from characters'): ID.setdefault(khoa(n), cid)
for cid, n in db.execute('select char_id, name from character_names'): ID.setdefault(khoa(n), cid)
for x in json.loads((H / 'hang-doi.json').read_text(encoding='utf8')): ID[khoa(x['ten'])] = x['id']
MEN = dict(db.execute('select id, coalesce(n_mentions,0) from characters'))
REL = {}
for s, si, r, g, t, ti in db.execute('select source, source_id, relation, rel_group, target, target_id from relations'):
    REL.setdefault(si, []).append((ti, t, r, g)); REL.setdefault(ti, []).append((si, s, r, g))
ten2id = {}
for n in NG:
    t = n['c'].ten; cid = ID.get(khoa(t)) or ID.get(khoa(re.sub(r'\s*\(.*', '', t)))
    n['id'] = cid; ten2id[t] = cid
id2ten = {}
for t, i in ten2id.items():
    if i: id2ten.setdefault(i, t)

def chuong(s): return sorted({int(x) for x in re.findall(r'\b(\d{1,4})\b', s or '') if 1 <= int(x) <= 2500})
SAM = lambda h: sum(int(h[i:i+2], 16) for i in (1, 3, 5)) / 3 if isinstance(h, str) and h.startswith('#') and len(h) == 7 else 255
GIA = re.compile(r'(^|\s)(lão|tổ|bà lão|lão giả|lão tổ|lão quái|lão ma|lão già|lão bà|lão đạo|lão tăng)(\s|$)', re.I)
YEU = re.compile(r'\b(yêu|ma tộc|ma nhân|ma vật|ma đầu|ma thi|thi yêu|thi|quỷ|dạ xoa|yêu thú|linh thú|giao long|tà long|cá sấu|thú|răng nanh|nanh|mắt trắng|trắng dã|không đồng tử|khôi lỗi|tu la|huyết ma|hung ma|ma vương|ma tôn|ma tướng)\b', re.I)
NHO_TUOI = re.compile(r'nữ đồng|nam đồng|đồng tử|tiểu đồng|ấu đồng|trẻ con|bé|tuổi|tiểu nha|hài|mặt trẻ', re.I)
TU_GIA = re.compile(r'tóc (bạc|trắng|hoa râm|xám|lốm đốm)|râu tóc|bạc phơ|hạc phát', re.I)
TRE_DM = re.compile(r'dung mạo trẻ|trông trẻ|mặt trẻ|như thanh niên|như thiếu niên|thanh niên|trung niên|tóc đen|mỹ phụ|thiếu phụ|thiếu nữ|tóc (đen|xanh|đỏ|vàng|tím|lam)', re.I)
def tre_nho(s):  # truyện tả trẻ nhỏ (< ~15 tuổi) hoặc rõ "mặt trẻ con"
    if re.search(r'nữ đồng|nam đồng|đồng tử|tiểu đồng|ấu đồng|trẻ con|bé gái|bé trai|hài đồng|tiểu hài|non nớt', s, re.I): return True
    return any(int(a) < 15 for a in re.findall(r'(\d{1,2})\s*(?:[-–]\s*\d{1,2}\s*)?tuổi', s))

# QT0.1: màu áo / tóc truyện tả so với màu khai báo
MAU = {'trắng': 'trang', 'bạch': 'trang', 'tuyết': 'trang', 'đen': 'den', 'hắc': 'den', 'huyền': 'den', 'đỏ': 'do', 'xích': 'do', 'huyết': 'do',
       'hồng': 'hong', 'vàng': 'vang', 'hoàng': 'vang', 'kim': 'vang', 'lam': 'lam', 'thanh': 'thanh', 'lục': 'luc', 'bích': 'thanh', 'xanh lá': 'luc',
       'xanh lục': 'luc', 'xanh lam': 'lam', 'xanh': 'thanh', 'tím': 'tim', 'tử': 'tim', 'xám': 'xam', 'tro': 'xam', 'ngân': 'bac', 'bạc': 'bac', 'nâu': 'nau', 'hoa râm': 'xam'}
MW = '|'.join(sorted(MAU, key=len, reverse=True))
AO = r'(?:áo|bào|y phục|trường bào|đạo bào|cẩm bào|váy|sam|cung trang|cà sa|giáp|y)'
RE_AO = [re.compile(rf'\b{AO}\s+(?:màu\s+)?({MW})\b', re.I), re.compile(rf'\b({MW})\s*(?:y|bào|sam|sắc trường bào|sắc y|giáp)\b', re.I)]
RE_TOC = [re.compile(rf'\btóc\s+(?:dài\s+|ngắn\s+)?(?:màu\s+)?({MW}|hoa râm)\b', re.I), re.compile(rf'\b({MW})\s*phát\b', re.I), re.compile(r'\b(râu tóc bạc|đầu bạc)', re.I)]
def lop(h):  # lớp màu của mã hex
    import colorsys
    r, g_, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5)); hh, l, s = colorsys.rgb_to_hls(r, g_, b); hh *= 360
    if l > .86: return {'trang', 'bac'}
    if l < .2: return {'den'}
    if s < .16: return {'xam', 'bac', 'trang' if l > .7 else 'den' if l < .3 else 'xam'}
    if hh < 15 or hh >= 340: return {'do', 'hong'} if l < .7 else {'hong'}
    if hh < 45: return {'nau', 'do', 'vang'} if l < .5 else {'vang', 'nau', 'hong'}
    if hh < 70: return {'vang'}
    if hh < 165: return {'luc', 'thanh'}
    if hh < 200: return {'thanh', 'luc', 'lam'}
    if hh < 255: return {'lam', 'thanh'}
    if hh < 300: return {'tim', 'lam'}
    return {'tim', 'hong', 'do'}
def mau_ta(res, s): return [MAU.get(m.group(1).lower(), 'trang' if 'bạc' in m.group(1) else m.group(1)) for r in res for m in r.finditer(s)]

out = []
for n in NG:
    c = n['c']; t = c.ten; ng = NGUON.get(t, {}); ta_truyen = ng.get('ta', ''); tu = TU.get(t, '')
    ta = f"{c.ta} {ta_truyen}"
    co = []
    g = lambda k, d=None: getattr(c, k, d)
    # QT5 nanh / mắt trắng
    if g('mieng') == 'nanh' or g('nhin') == 'trang':
        if not YEU.search(ta) and 'nanh' not in ta_truyen and 'trắng dã' not in ta_truyen and 'mắt trắng' not in ta_truyen:
            co.append(('🟠', 'QT5', f"mieng={g('mieng')} nhin={g('nhin')} nhưng nguồn không tả yêu/ma/thi/nanh/mắt trắng"))
    # QT6 lão mà tóc sẫm
    if GIA.search(t) or re.search(r'lão giả|lão tổ|lão già|bà lão|lão quái|lão ma|lão nhân|lão đạo|ông lão', ta, re.I):
        if SAM(g('toc')) < 110 and not g('tran') and not TRE_DM.search(ta_truyen + ' ' + c.ta) and not TU_GIA.search(ta):
            co.append(('🟠', 'QT6', f"tên/tả có 'lão/tổ' mà tóc sẫm {g('toc')}"))
    # QT7 mặt trẻ con
    if g('mai') in ('bang', 'tre') and g('nhin') in ('nu_to', 'to'):
        if not tre_nho(ta):
            co.append(('🔴', 'QT7', f"mặt trẻ con (mai={g('mai')}, nhin={g('nhin')}) mà nguồn không tả trẻ nhỏ"))
    # QT4 quang/khoi/phu không có nguồn
    if 'quang' in (g('phu') or ()) and not re.search(r'quang|sáng|khí|vụ|lửa|hỏa|diễm|hào', ta_truyen + ' ' + c.ta, re.I):
        co.append(('🟠', 'QT4', f"có quang {g('quang')} mà nguồn không tả hào quang/khí"))
    if 'khoi' in (g('phu') or ()) and not re.search(r'khí|vụ|khói|sương|mây', ta, re.I):
        co.append(('🟠', 'QT4', "phu khoi mà nguồn không tả khí/khói"))
    # QT6 râu khi không lão và nguồn không tả râu
    if g('rau') and not g('gia') and not re.search(r'râu|lão|trung niên|nho sinh|đạo', ta, re.I):
        co.append(('⚪', 'QT6', 'có râu mà nguồn không tả râu, không phải lão giả'))
    # QT0.1 màu đã tả: mọi màu áo/tóc truyện nhắc đều không khớp màu khai báo
    if ta_truyen:
        ma = mau_ta(RE_AO, ta_truyen); la = lop(g('ao')) | lop(g('vien')) | ({'den'} if g('ngoai') else set()) | (lop(g('ao2')) if g('ngoai') else set())
        if ma and not set(ma) & la: co.append(('🟠', 'QT0.1', f"áo truyện tả {'/'.join(dict.fromkeys(ma))} mà khai báo ao={g('ao')} vien={g('vien')}"))
        mt = mau_ta(RE_TOC, ta_truyen); lt = lop(g('toc')) if not g('tran') else {'trang', 'den', 'xam', 'bac'}
        if mt and not set(mt) & lt: co.append(('🟠', 'QT0.1', f"tóc truyện tả {'/'.join(dict.fromkeys(mt))} mà khai báo toc={g('toc')}"))
    # QT19 thiếu cơ sở
    if n['bang'] >= 13 and not tu: co.append(('⚪', 'QT19', 'thiếu dòng tu_them trong phiếu'))
    if 2 <= n['bang'] < 13 and not ta_truyen: co.append(('⚪', 'QT19', 'không có dòng nguồn trong nguon-luot-lon.md'))
    # quan hệ
    qh = []
    for ti, tt, r, gr in REL.get(n['id'], []):
        if ti == n['id']: continue
        qh.append(dict(ten=tt, id=ti, rel=r, nhom=gr, da_ve=id2ten.get(ti)))
    seen = set(); qh = [q for q in qh if not (q['id'] in seen or seen.add(q['id']))]
    out.append(dict(ten=t, bang=n['bang'], id=n['id'], nhac=MEN.get(n['id'], 0), gioi='nữ' if g('nu') else 'nam',
                    khai=dict(da=g('da'), toc=g('toc'), ao=g('ao'), vien=g('vien'), mai=g('mai'), nhin=g('nhin'), mieng=g('mieng'),
                              rau=bool(g('rau')), gia=g('gia'), co=g('co'), vai=g('vai'), phu=list(g('phu') or ()), quang=g('quang')),
                    ta_ve=c.ta, nguon=ta_truyen, chuong=chuong(ta_truyen), tu_them=tu, quan_he=qh[:12], co=co))

# QT18.2b: họ hàng đã vẽ mà tóc lệch hẳn (sẫm vs sáng)
by = {x['ten']: x for x in out}
for x in out:
    for q in x['quan_he']:
        if q['nhom'] == 'than' and q['da_ve'] and q['da_ve'] in by and x['ten'] < q['da_ve']:
            y = by[q['da_ve']]; a, b = SAM(x['khai']['toc']), SAM(y['khai']['toc'])
            if abs(a - b) > 120 and not (x['khai']['gia'] or y['khai']['gia']):
                x['co'].append(('⚪', 'QT18.2b', f"họ hàng {y['ten']} ({q['rel']}) tóc lệch hẳn {x['khai']['toc']} / {y['khai']['toc']}"))

# bỏ cờ đã rà là báo nhầm hoặc đã chuyển sang can-chot.md (audit/da-ra.json)
_dr = H / 'audit/da-ra.json'
DA_RA = json.loads(_dr.read_text(encoding='utf8')) if _dr.exists() else {}
for x in out: x['co'] = [c for c in x['co'] if f"{x['ten']}|{c[1]}" not in DA_RA]

# QT9 giống (tuỳ chọn)
GI = []
if '--giong' in sys.argv:
    import numpy as np
    from PIL import Image
    A = []; anh = {}
    for n in NG:
        f = 'khung-a' if n['bang'] == 0 else f"bang-{n['bang']}"
        if f not in anh: anh[f] = [Image.open(D / f'{f}.png').convert('RGB'), 0]
        im, i = anh[f]; anh[f][1] += 1
        x0, y0 = i % 4 * 380, i // 4 * 620
        A.append(np.asarray(im.crop((x0, y0, x0 + 380, int(y0 + 620 * .88))).resize((38, 54), Image.BOX), float))
    A = np.stack(A).reshape(len(A), -1); N = len(A)
    for i in range(N):
        d = np.abs(A[:i] - A[i]).mean(1) / 3 * 3  # cùng thang với giong_bang.py
        for j in np.nonzero(d < 8)[0]:
            a, b = out[i], out[j]
            rel = next((q['rel'] for q in a['quan_he'] if q['id'] and q['id'] == b['id']), None) or next((q['rel'] for q in a['quan_he'] if q['da_ve'] == b['ten']), None)
            GI.append(dict(d=round(float(d[j]), 1), a=a['ten'], b=b['ten'], quan_he=rel, nhac=(a['nhac'], b['nhac'])))
            muc = '🔴' if d[j] < 6 and not rel else '🟠' if d[j] < 6 else '⚪'
            for x, y in ((a, b), (b, a)): x['co'].append((muc, 'QT9', f"giống {y['ten']} ({d[j]:.1f}){' · quan hệ ' + rel if rel else ''}"))
    GI.sort(key=lambda g: g['d'])

(H / 'audit').mkdir(exist_ok=True)
(H / 'audit/co.json').write_text(json.dumps(dict(nguoi=out, giong=GI), ensure_ascii=False, indent=1), encoding='utf8')
dem = {}
for x in out:
    for m, q, _ in x['co']: dem[(m, q)] = dem.get((m, q), 0) + 1
co_nguoi = [x for x in out if x['co']]
md = [f'# Cờ audit hình vẽ\n\n{len(out)} người · bị cờ {len(co_nguoi)} · cặp giống < 8: {len(GI)}\n', '| Mức | Quy tắc | Số |', '|---|---|---|']
md += [f'| {m} | {q} | {k} |' for (m, q), k in sorted(dem.items())]
md += ['', '## Theo người', '| Nhân vật | Bảng | Cờ |', '|---|---|---|']
md += [f"| {x['ten']} | {x['bang']} | {'; '.join(f'{m} {q} {s}' for m, q, s in x['co'])} |" for x in sorted(co_nguoi, key=lambda x: min('🔴🟠⚪'.index(m) for m, _, _ in x['co']))]
(H / 'audit/co.md').write_text('\n'.join(md) + '\n', encoding='utf8')
print(f'{len(out)} người, bị cờ {len(co_nguoi)}, giống<8: {len(GI)}'); [print(f'  {m} {q}: {k}') for (m, q), k in sorted(dem.items())]
print('không khớp id DB:', sum(1 for x in out if not x['id']))
