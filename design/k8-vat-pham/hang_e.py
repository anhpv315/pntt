"""Hạng E: dựng hình từ bảng khai báo hang-e/*.tsv, không viết hàm riêng từng món. Chạy: python3 hang_e.py kiem|khung|soi <tsv> [từ] [số]|tat_ca
Mỗi dòng tsv, 10 cột: id, khung, than, phu, aura, so, hieu, muc, can_cu, hoi. Quy ước đầy đủ: hang-e/huong-dan.md."""
import colorsys, csv, pathlib, re, sys
import khung_vat as K, khung_moi as KM, khung_phu as KP
from khung_vat import P, L, C, E, R, G, Mau, o, xuat, NET
from hang_a import nho, hao
from hang_b1 import chau as chau_phang
from hang_b2 import suong
from hang_c2 import TR
from hang_d1 import set4
D = pathlib.Path(__file__).parent; DE = D / 'hang-e'; COT = 'id khung than phu aura so hieu muc can_cu hoi'.split()
def chu(m): return K.chu(m).replace(L('M30 138 h50 M96 144 h40', m.p, 5), '')
CHINH = {f'{i:02d}': v for i, v in enumerate([f for _, d in K.KHUNG for _, f in d], 1)}
_moi = [f for _, d in KM.KHUNG_MOI for _, f in d]; CHINH |= {f'{34 + i + (i >= 13)}': f for i, f in enumerate(_moi)}
_KIEU = [0]
def ngoc_gian(m):   # khung 48: bộ chữ giả và cách xếp đổi theo từng món (user vòng 15); thân tối thì chữ sáng
    from hang_c3 import CHU_GIAN
    k = _KIEU[0]; bo = (((66, 65, .8), (94, 65, .8), (66, 90, .8), (94, 90, .8), (80, 113, .7)), tuple((a, b, .55) for b in (59, 76, 93) for a in (62, 80, 98)) + ((80, 111, .55),), ((80, 62, 1), (80, 88, 1), (80, 112, .8)))[k % 3]
    mau = NET if m.c[0] != '#' or sang_(m.c) > 100 else '#EDE6D2'
    ch = ''.join(G(L(CHU_GIAN[(i*(1 + k % 2*2) + k*3) % 8], mau, 2.7/z), f'translate({a} {b}) scale({z})') for i, (a, b, z) in enumerate(bo))
    return K.quay(KM.the(m, L('M47 47 H113 V111 L80 133 L47 111 Z', m.p, 3) + ch), 14)
def la_phu(m):      # khung 44, giấy tối thì nét phù sáng
    s = KM.phu(m); return s if m.c[0] != '#' or sang_(m.c) > 90 else s.replace('stroke-width="4"', 'stroke-width="4" data-net="1"').replace(f'stroke="{NET}" stroke-width="4" data-net="1"', 'stroke="#F6E3B0" stroke-width="4"')
CHINH |= {'12': chau_phang, '32': chu, '48': ngoc_gian, '44': la_phu}
KHUNG = CHINH | {k: v[0] for k, v in KP.PHU.items()}
TEN = {f'{i:02d}': t for i, t in enumerate([t for _, d in K.KHUNG for t, _ in d], 1)} | {f'{34 + i + (i >= 13)}': t for i, t in enumerate([t for _, d in KM.KHUNG_MOI for t, _ in d])} | {k: v[1] for k, v in KP.PHU.items()}
XEP = {'1': ((0, 0, 1),), '2': ((-8, -4, .68), (59, 55, .68)), '3': ((40, -2, .54), (-4, 74, .54), (78, 74, .54)), '4': ((0, 0, .5), (80, 0, .5), (0, 80, .5), (80, 80, .5)), 'n': ((0, 0, .46), (86, 0, .46), (43, 43, .46), (0, 86, .46), (86, 86, .46))}
CHEO = set('01 02 03 04 05 06 07 08 09 54 55 go sao ten mot_cham vo_kiem tram xuong long cuoc riu con'.split())   # vật dài đặt chéo: xếp song song, không xếp nối đuôi
_ch = lambda n, b, k: tuple((round(80 + (i - (n-1)/2)*b - 80*k, 1), round(80 + (i - (n-1)/2)*b - 80*k, 1), k) for i in range(n))
XEP_CHEO = {'2': _ch(2, 44, .78), '3': _ch(3, 34, .7), '4': _ch(4, 28, .66), 'n': _ch(5, 23, .62)}
def xep(k, so):
    if '+' in k: return XEP[so]   # nhiều khung trong một hình (khung ghi dạng 30+50): xếp lưới
    if k == 'lien': return tuple((x, round(160 - y - 160*z, 1), z) for x, y, z in XEP_CHEO[so])
    if k in ('05', '07', '09', 'riu'): return _ch({'2': 2, '3': 3, '4': 4, 'n': 5}[so], {'2': 56, '3': 40, '4': 32, 'n': 27}[so], {'2': .68, '3': .56, '4': .5, 'n': .44}[so])
    return (XEP_CHEO if k in CHEO else XEP)[so]
def toi(h, k=.68): r, g, b = (int(h[i:i+2], 16) / 255 for i in (1, 3, 5)); hh, l, s = colorsys.rgb_to_hls(r, g, b); return '#' + ''.join(f'{round(x*255):02X}' for x in colorsys.hls_to_rgb(hh, l*k, s*.95))
def ve(r):
    _KIEU[0] = int(re.sub(r'\D', '', r['id'])[-3:] or 0)
    fs = [KHUNG.get(k) for k in r['khung'].split('+')]; f = fs[0]; bong = r['muc'] == 'BONG'
    if bong:
        q = suong('b' + r['id'], ((80, 84, 58, 58),), '#8B90A0', .5, 11)
        if r['khung'] == 'mo': than = suong('m' + r['id'], ((80, 60, 34, 30), (52, 92, 32, 28), (110, 94, 32, 28), (80, 108, 44, 26)), '#4A4F5E', 1, 5)
        else: than = re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{3,6}"', lambda m: m[1] + '="#4A4F5E"', f(Mau()))
        return nho(q + than + '<text x="80" y="99" text-anchor="middle" font-size="54" font-weight="bold" fill="#E9ECF3">?</text>', .9)
    mt, mp = r['than'].split('+'), r['phu'].split('+'); hinh = lambda i: fs[i % len(fs)](Mau(mt[i % len(mt)], toi(mt[i % len(mt)]), mp[i % len(mp)]))
    if r['so'] == '1' and len(mt) > 1:   # một vật nhiều màu: thân loang đều các màu
        g = f"mau{r['id']}"; n = len(mt) - 1; dai = ''.join(f'<stop offset="{i/n:.2f}" stop-color="{h}"/>' for i, h in enumerate(mt))
        nen = f'<linearGradient id="{g}" gradientUnits="userSpaceOnUse" x1="24" y1="24" x2="136" y2="136">{dai}</linearGradient>'
        goc, mt = mt, [mt[0]]; hinh = lambda i: nen + f(Mau(f'url(#{g})', toi(goc[-1], .8), mp[0]))
    s = hinh(0) if r['so'] == '1' else ''.join(G(hinh(i), f'translate({x} {y}) scale({k})') for i, (x, y, k) in enumerate(xep(r['khung'], r['so'])))
    h, a = r['hieu'], r['aura']; sau, truoc = '', ''
    if h == 'lua': sau = suong('l' + r['id'], ((80, 30, 40, 30), (44, 56, 24, 34), (116, 56, 24, 34)), a, .8, 9)
    if h == 'suong': sau = suong('s' + r['id'], ((40, 104, 38, 26), (122, 60, 34, 28), (92, 134, 44, 18)), a, .75, 9)
    if h == 'set': truoc = set4(int(r['id'][1:]), a, toi(a, .55))
    return nho(sau + hao(s, (a, 8, 6, .8), TR) + truoc, .88)
def doc(p): return list(csv.DictReader(open(p, encoding='utf-8'), fieldnames=COT, delimiter='\t', quoting=csv.QUOTE_NONE))
def ten_mon(): return {r['id']: r['ten'] for r in csv.DictReader(open(D / 'phan-loai.tsv', encoding='utf-8'), delimiter='\t')}
def sang_(h): r, g, b = (int(h[i:i+2], 16) for i in (1, 3, 5)); return (r*299 + g*587 + b*114) / 1000
def kiem(p):   # trả danh sách lỗi của một file, so với phiếu cùng số
    ph = DE / 'phieu' / (pathlib.Path(p).stem + '.txt'); can = re.findall(r'^## (i\d+)', ph.read_text(encoding='utf-8'), re.M); loi, ds = [], doc(p); co = [r['id'] for r in ds]
    if sorted(co) != sorted(can): loi.append(f'thiếu {sorted(set(can) - set(co))} lạ {sorted(set(co) - set(can))} trùng {sorted({x for x in co if co.count(x) > 1})}')
    for r in ds:
        e = lambda t: loi.append(f"{r['id']}: {t}")
        if None in r or None in r.values(): e('sai số cột'); continue
        if r['muc'] not in ('CH', 'SL', 'BONG', 'BO'): e('muc'); continue
        if not r['can_cu'].strip(): e('thiếu căn cứ')
        if r['muc'] == 'BO': continue
        if any(k not in KHUNG for k in r['khung'].split('+')) and not (r['muc'] == 'BONG' and r['khung'] == 'mo'): e('khung ' + r['khung']); continue
        if r['muc'] == 'BONG': continue
        if any(not re.fullmatch('#[0-9A-F]{6}', h) for k in ('than', 'phu') for h in r[k].split('+')) or not re.fullmatch('#[0-9A-F]{6}', r['aura']): e('màu phải dạng #RRGGBB hoa'); continue
        if r['so'] == '1' and '+' in r['phu']: e('phu nhiều màu chỉ dùng khi so là 2, 3, 4, n')
        if r['so'] not in XEP: e('so')
        if r['hieu'] not in ('-', 'set', 'lua', 'suong'): e('hieu')
        if min(map(sang_, r['than'].split('+'))) < 48: e('thân quá tối, nét viền chìm (đen dùng khoảng #3E3E4A)')
        if sang_(r['aura']) < 90: e('aura quá tối, chọn cùng tông nhưng sáng hơn')
        if r['muc'] == 'CH' and not re.search(r'\d', r['can_cu']): e('CH phải ghi số chương')
    return loi
def luoi(ten, ds, N=10, k=.9):
    tm = ten_mon(); s = ''.join(o(10 + i % N * 192, 10 + i // N * 208, f"{r['id']} {tm.get(r['id'], '')}"[:27], ve(r)).replace('font-size="14"', 'font-size="12"') for i, r in enumerate(ds))
    xuat(ten, G(s, f'scale({k})'), round((18 + N*192)*k), round((12 + -(-len(ds)//N)*208)*k))
if __name__ == '__main__':
    lenh = sys.argv[1]
    if lenh == 'khung':
        for ten, kk in (('hang-e/khung-phu', list(KP.PHU)),):
            xuat(ten, ''.join(o(10 + i % 10 * 192, 10 + i // 10 * 208, k, KHUNG[k](Mau())) for i, k in enumerate(kk)), 1938, 12 + -(-len(kk)//10)*208)
    elif lenh == 'kiem':
        sai = 0
        for p in sys.argv[2:] or sorted(DE.glob('khai/*.tsv')):
            x = kiem(p); sai += len(x); print(pathlib.Path(p).stem, 'ĐẠT' if not x else '\n  '.join(['LỖI'] + x[:40]))
        sys.exit(bool(sai))
    elif lenh == 'soi':
        p = pathlib.Path(sys.argv[2]); a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; n = int(sys.argv[4]) if len(sys.argv) > 4 else 60
        ds = [r for r in doc(p) if r['muc'] != 'BO'][a:a+n]; (DE / 'soi').mkdir(exist_ok=True); luoi(f'hang-e/soi/{p.stem}-{a}', ds); print(DE / 'soi' / f'{p.stem}-{a}.png', len(ds))
