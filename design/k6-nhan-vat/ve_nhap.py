"""Vẽ nháp Hàn Lập trên các khung thân A–G, 2 kiểu tóc. Lưu mọi phương án; khung chốt tạm là A, bản mới nhất ở ve_nhan_vat.py -> han-lap-khung-than.svg. Gốc toạ độ mỗi hình: giữa hai chân, y âm là lên."""
import pathlib
SKIN, SKIN_D = '#D9A673', '#B98352'
HAIR, LINE = '#2B2A33', '#2A2E33'
ROBE, ROBE_D, TRIM = '#5FA08F', '#3E7569', '#DCEBDD'
BELT, SHOE, POUCH = '#2F4F4A', '#34363D', '#C99A4B'
S = f'stroke="{LINE}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"'
def p(d, f, extra=S): return f'<path d="{d}" fill="{f}" {extra}/>'
def el(x, y, rx, ry, f, extra=S): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {extra}/>'
def both(s): return s + f'<g transform="scale(-1,1)">{s}</g>'
def at(cy, r, s): return f'<g transform="translate(0,{cy}) scale({r/100})">{s}</g>'

BUI = False  # True: tóc búi gọn, không xoã sau lưng
def back_hair(cy, r, n):  # n: độ dài tóc sau, theo đơn vị đầu = 100
    if BUI: return ''
    return at(cy, r, p(f'M-100,-20 C-112,40 -104,{n-40} -78,{n} Q0,{n+22} 78,{n} C104,{n-40} 112,40 100,-20Z', HAIR))
def head(cy, r):
    s = el(0, -138, 36, 33, HAIR)
    s += both(el(93, 16, 13, 17, SKIN))
    s += p('M-92,-10 C-92,58 -52,92 0,92 C52,92 92,58 92,-10 C92,-70 50,-100 0,-100 C-50,-100 -92,-70 -92,-10Z', SKIN)
    if BUI:
        s += p('M-91,14 C-100,-4 -104,-24 -101,-44 C-92,-92 -52,-116 0,-116 C52,-116 92,-92 101,-44 C104,-24 100,-4 91,14 '
               'C86,-2 84,-14 78,-28 C50,-34 12,-46 -14,-72 C-26,-50 -50,-34 -78,-28 C-84,-14 -86,-2 -91,14Z', HAIR)
    else:
        s += p('M-90,64 C-104,30 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,30 90,64 '
               'C82,40 82,10 74,-12 C48,-18 10,-34 -16,-66 C-26,-38 -50,-18 -74,-10 C-82,10 -82,40 -90,64Z', HAIR)
    s += f'<path d="M-56,-122 L56,-130" stroke="{POUCH}" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
    s += f'<rect x="-25" y="-122" width="50" height="17" rx="6" fill="{ROBE}" {S}/>'
    s += both(el(35, 20, 9, 13, LINE, '') + el(38, 15, 3, 4, '#fff', '')
              + f'<path d="M20,-6 L50,-9" {S}/>')
    s += f'<path d="M-11,54 Q1,60 13,53" fill="none" {S}/>'
    return at(cy, r, s)
def collar(w, y, d):  # vạt chéo trái đè phải
    b = w*.42
    band = lambda x1, y1, x2, y2: (f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{LINE}" stroke-width="{b+7}"/>'
                                   f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{TRIM}" stroke-width="{b}"/>')
    return band(-w, y, w*.1, y+d*.62) + band(w, y, -w*.42, y+d)
def pouch(x, y, k=1): return f'<g transform="translate({x},{y}) scale({k})">' + p('M-7,0 C-22,12 -18,34 0,34 C18,34 22,12 7,0Z', POUCH) + '</g>'
def belt(w, y, h): return f'<rect x="{-w}" y="{y}" width="{2*w}" height="{h}" rx="3" fill="{BELT}" {S}/>'
def fold(*ls): return ''.join(f'<path d="{d}" fill="none" stroke="{ROBE_D}" stroke-width="4" stroke-linecap="round"/>' for d in ls)

def A():
    sl = p('M46,-190 C92,-172 112,-122 92,-92 C70,-74 28,-80 0,-88 L0,-126 C24,-126 40,-134 48,-150Z', ROBE)
    return (back_hair(-280, 100, 190) + both(el(34, -6, 27, 13, SHOE))
        + p('M-46,-205 C-66,-180 -88,-70 -100,-16 Q0,8 100,-16 C88,-70 66,-180 46,-205Z', ROBE)
        + fold('M-34,-52 L-40,-20', 'M34,-52 L40,-20') + belt(78, -86, 20) + collar(32, -204, 74)
        + both(sl) + el(0, -106, 17, 14, SKIN) + pouch(52, -66, .9) + head(-280, 100))
def B():
    return (back_hair(-212, 116, 122) + both(el(32, -6, 25, 12, SHOE))
        + p('M-52,-138 C-84,-110 -92,-44 -72,-14 Q0,4 72,-14 C92,-44 84,-110 52,-138Z', ROBE)
        + collar(30, -134, 58) + belt(83, -64, 16)
        + both(p('M62,-116 C92,-104 104,-74 94,-58 C82,-50 68,-60 62,-78Z', ROBE) + el(90, -54, 12, 11, SKIN))
        + pouch(42, -48, .8) + head(-212, 116))
def C():
    arm = p('M44,-256 C76,-250 98,-190 106,-134 L62,-124 C60,-160 54,-190 44,-206Z', ROBE) + p('M106,-134 L62,-124 L63,-138 L104,-148Z', TRIM)
    return (back_hair(-334, 80, 210) + both(p('M12,-44 L12,-12 L46,-12 L44,-44Z', ROBE_D) + el(32, -9, 25, 13, SHOE))
        + both(el(85, -120, 15, 16, SKIN))
        + p('M-48,-262 C-58,-220 -54,-180 -54,-160 L-84,-34 Q0,-16 84,-34 L54,-160 C54,-180 58,-220 48,-262Z', ROBE)
        + fold('M-26,-122 L-40,-40', 'M26,-122 L40,-40') + both(arm) + collar(28, -260, 86)
        + belt(56, -164, 24) + pouch(34, -140) + head(-334, 80))
def D():
    arm = p('M44,-328 C70,-322 84,-250 88,-180 L54,-174 C54,-220 50,-250 42,-272Z', ROBE) + p('M88,-180 L54,-174 L54,-188 L87,-194Z', TRIM)
    return (back_hair(-386, 62, 230) + both(p('M10,-80 L10,-12 L40,-12 L42,-80Z', ROBE_D) + el(29, -9, 23, 12, SHOE))
        + both(el(72, -168, 13, 15, SKIN))
        + p('M-46,-332 C-52,-280 -42,-230 -44,-206 L-66,-52 Q0,-38 66,-52 L44,-206 C42,-230 52,-280 46,-332Z', ROBE)
        + fold('M-22,-170 L-32,-58', 'M22,-170 L32,-58') + both(arm) + collar(25, -330, 98)
        + belt(46, -214, 24) + pouch(28, -190) + head(-386, 62))
def E_():
    return (back_hair(-300, 90, 150) 
        + p('M-30,-236 Q0,-252 30,-236 L116,-14 Q118,0 104,0 L-104,0 Q-118,0 -116,-14Z', ROBE)
        + p('M-116,-14 Q-118,0 -104,0 L104,0 Q118,0 116,-14 L110,-28 L-110,-28Z', TRIM)
        + collar(26, -232, 88) + belt(66, -130, 20)
        + fold('M-74,-88 Q-60,-66 -64,-42', 'M74,-88 Q60,-66 64,-42') + pouch(30, -108) + head(-300, 90))
def tru(sword):  # khối trụ lùn, theo mô hình hiệp sĩ user gửi: đầu rộng bằng thân, không chân
    o = back_hair(-222, 112, 96)
    o += p('M-84,-140 C-94,-90 -96,-50 -96,-16 Q-96,0 -76,3 Q0,12 76,3 Q96,0 96,-16 C96,-50 94,-90 84,-140Z', ROBE)
    o += p('M-96,-20 Q0,-4 96,-20 L96,-14 Q96,0 76,3 Q0,12 -76,3 Q-96,0 -96,-14Z', TRIM)
    o += collar(34, -134, 62) + p('M-94,-60 Q0,-46 94,-60 L95,-42 Q0,-28 -95,-42Z', BELT)
    arm = p('M78,-122 C112,-112 118,-76 98,-62 C78,-52 48,-58 30,-66 L36,-92 C52,-88 66,-90 72,-98Z', ROBE)
    if sword:
        o += both(arm)
        o += (f'<g transform="translate(-8,-74) rotate(-16)">' + p('M-34,-8 L128,-8 L146,0 L128,8 L-34,8Z', '#A9D8A0')
              + f'<path d="M20,-8 L20,8 M62,-8 L62,8 M104,-8 L104,8" {S}/>' + p('M-44,-20 L-32,-20 L-32,20 L-44,20Z', POUCH)
              + p('M-88,-7 L-44,-7 L-44,7 L-88,7Z', BELT) + '</g>')
        o += el(-72, -56, 16, 15, SKIN) + el(34, -84, 16, 15, SKIN)
    else:
        o += both(arm) + el(0, -78, 32, 15, SKIN) + pouch(58, -42, .9)
    return o + head(-222, 112)
items = [('A', 'Búp bê', A), ('B', 'Hạt đậu', B), ('C', 'Chibi cân đối', C), ('D', 'Cao gầy', D), ('E', 'Khối nón', E_), ('F', 'Trụ lùn', lambda: tru(False)), ('G', 'Trụ lùn cầm kiếm', lambda: tru(True))]
W, H = 360, 640
o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*len(items)} {H*2}" font-family="Noto Sans, Arial, sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F3EFE4"/>'
for hang, (BUI, toc) in enumerate([(False, 'tóc xoã'), (True, 'tóc búi gọn')]):
    for i, (k, n, f) in enumerate(items):
        o += (f'<g transform="translate({W*i + W/2},{H*hang + 520})"><ellipse rx="112" ry="14" fill="#D8D1BF"/>{f()}'
              f'<text y="60" font-size="26" font-weight="700" fill="#2A2E33">{k}{hang+1}. {n}</text>'
              f'<text y="92" font-size="19" fill="#5C5F5E">{toc}</text></g>')
pathlib.Path(__file__).with_name('han-lap-khung-than.svg').write_text(o+'</svg>', encoding='utf8')
