"""Bộ hàm chim cho lô 4-21 đến 4-28 (khung 05-08 user vẽ). from chim4 import * ; mọi hàm trả chuỗi đã qua d.T, gốc giữa chân."""
from bo4 import *

CANH2 = 'M30,-140 C50,-184'          # lớp cánh trong khung 06
MAO = 'M0,4 C-13,-8'                 # ba lông mào khung 06, 07


def dau_chim(kh, F, D, mat, mo, *, ung=False, mao=None, yem=None, them=''):
    """Đầu chim tâm (0,0), rộng ±62, đỉnh -55, mỏ (0,27). ung: đầu ưng chuẩn; mao: None giữ mào cùng màu, False bỏ, chuỗi màu đổi màu; yem: màu nửa dưới mặt."""
    _, s = d.tach_dau(kh, {'#A9BBCD': F, '#6F849B': D, '#E0A63A': mat, '#E2A448': mo})
    if mao is False:
        s = G.bo(s, MAO)
    elif mao:
        s = re.sub(r'(<path d="M0,4 C-13,-8[^>]*fill=")[^"]*', rf'\g<1>{mao}', s)
    if yem:
        v = G.duong(s, 'M-62,-198')
        _dem[0] += 1
        i = s.index('/>', s.index(v)) + 2
        s = s[:i] + G.cat(f'yem{_dem[0]}', v, G.p('M-70,-176 C-40,-196 -16,-184 0,-196 C16,-184 40,-196 70,-176 L70,-120 L-70,-120Z', yem, 0), 3.6) + s[i:]
    if ung:
        s = d.dau_ung(s).replace('#F0A02A', mat).replace('#E8B83A', mo)
    return s + them


_dem = [0]


def chim(kh, F, D, B, mat, mo='#E2A448', *, chan=None, canh=None, canh2=None, dau=None, dau_mau=None, k_dau=1, vuot=None, sau='', them='', sau_dau='', long_canh=None, **kw):
    """Chim khung 06 (xòe) hoặc 07 (đậu). F lông, D đuôi và nét lông, B bụng (và cánh trong); chan màu chân; canh, canh2: màu cánh ngoài, cánh trong khác thân;
    dau: đầu thay (chuỗi, tâm (0,0)); dau_mau (F, D): đầu khác màu thân; vuot: màu vuốt liềm; sau / them / sau_dau: lớp sau thân, trên cùng, giữa thân và đầu."""
    than, _ = d.tach_dau(kh, {'#A9BBCD': canh or F, '#6F849B': D, '#EDF2F7': B, '#E2A448': chan or mo})
    if canh2:
        than = re.sub(r'(<path d="M30,-140 C50,-184[^>]*fill=")[^"]*', rf'\g<1>{canh2}', than)
    if long_canh:
        than = re.sub(r'(<path d="M124,-206[^>]*stroke=")[^"]*', rf'\g<1>{long_canh}', than)
    f, g_ = dau_mau or (F, D)
    h = dau if dau is not None else dau_chim(kh, f, g_, mat, mo, **kw)
    return d.T(sau + than + (vuot_ and d.vuot_liem(vuot_) if (vuot_ := vuot) else '') + sau_dau + G.dat(0, -201, k_dau, h) + them)


def phuong(F, DM, LUA, LUA2, mat='#F2B03A', mo='#E8A43A', *, canh=None, canh2=None, nguc=None, them='', bo_mao=False):
    """Phượng khung 05: F thân đầu, DM nét, LUA/LUA2 mào và đuôi (ngoài, trong); canh, canh2: cánh ngoài, trong."""
    s = G.doc('05')
    a, b, c = s.index('M30,-140'), s.index('<g transform="translate(-22,-238)'), s.index('M-62,-198')
    a, c = s.rindex('<path', 0, a), s.rindex('<path', 0, c)
    l = {'#BCC7D4': LUA, '#FAFCFE': LUA2, '#E3E9F0': LUA}
    giua = G.to(s[a:b], {'#BCC7D4': canh or F, '#FAFCFE': canh2 or LUA2, '#8E9DAF': DM, '#E3E9F0': nguc or F, '#98A6B6': DM})
    dau = G.to(s[c:], {'#E3E9F0': F, '#FAFCFE': LUA, '#8FA9C9': mat, '#7E8C9E': mo})
    return d.T(G.to(s[:a], l) + giua + ('' if bo_mao else G.to(s[b:c], l)) + dau + them)


def cong(canh, canh2, than, dam, mat, *, mo='#E2A448', mat_long=None):
    """Khổng tước khung 08: canh cánh và lông đuôi, canh2 cánh trong và mắt lông, than, dam nét."""
    s = G.to(G.doc('08'), {'#3FA088': canh, '#EBBB45': canh2, '#2E86AB': than, '#1C5575': dam, '#F0A92B': mat, '#E2A448': mo})
    return d.T(s)


def canh_sau(F, D, k=.94, goc=26, y=8):
    """Đôi cánh thứ hai (con bốn cánh): cánh khung 06 xoay xuống, đặt sau thân."""
    s = G.doc('06')
    v = G.p(CANH06, F, 3.6) + n_('M124,-206 C130,-214 137,-224 141,-234 M116,-166 C130,-170 142,-178 150,-187 M104,-126 C120,-128 134,-134 143,-143', 3, D)
    return d.doi_(f'<g transform="translate(0,{y}) rotate({goc} 30 -130) translate(30,-130) scale({k}) translate(-30,130)">{v}</g>')


CANH06 = G.duong(G.doc('06'), 'M30,-140 C50,-200')


def nhieu_mat(cap, mau, ria='#2A2E33'):
    """Thêm cặp mắt trên đầu chim tâm (0,0): cap = [(x, y, k)]."""
    return ''.join(d.doi_(G.dat(x, y, k, e(0, 0, 12, 13, mau, 3.2 / k) + e(0, 1, 5.6, 7, '#17191F', 0) + e(-3, -5, 3, 3.4, '#FFFFFF', 0))) for x, y, k in cap)


def mo_nhon(mau, dai=1.0, toi='#2A2E33'):
    """Mỏ nhọn dài cho đầu chim tâm (0,0), đè lên mỏ khung."""
    y = 15 + 46 * dai
    return p(f'M-16,13 C-6,6 6,6 16,13 C14,{y * .55:.0f} 5,{y * .85:.0f} 0,{y:.0f} C-5,{y * .85:.0f} -14,{y * .55:.0f} -16,13Z', mau) + n_(f'M-12,20 Q0,26 12,20', 2.6, toi)


def mao_do(F='#D8322A', k=1):
    """Mào thịt dựng giữa đỉnh đầu chim tâm (0,0)."""
    return G.dat(0, -50, k, p('M-16,8 C-22,-10 -16,-24 -8,-20 C-8,-38 8,-42 8,-24 C18,-30 24,-12 16,8 Q0,14 -16,8Z', F, 3.6))


def hac(than='#FFFFFF', chot='#2A2A30', mao='#D8322A', chan='#4A4A52', *, nam='#D8C89A', dam='#C8CED8', dau=None, sau=''):
    """Hạc đứng (dáng bach_hac đã duyệt, không ngậm hộp): chân dài, cổ dài, mào đỏ, chót cánh sẫm."""
    s = d.bach_hac()
    a = s.index(G.p('M-14,-272 L0,-268 C-18,-250 -40,-236 -60,-230Z', '#B8A676', 3))
    b = s.index(G.p('M-20,-283 C-14,-288 -2,-282 1,-272 C-20,-256 -42,-240 -66,-232 C-56,-250 -38,-270 -20,-283Z', '#D8C89A', 3))
    s = s[:a] + G.p('M-14,-272 L0,-268 C-18,-250 -40,-236 -60,-230Z', '#B8A676', 3) + s[b:]
    for x, y in (('#FFFFFF', than), ('#F6F7F9', than), ('#C8CED8', dam), ('#2A2A30', chot), ('#D8322A', mao), ('#4A4A52', chan), ('#D8C89A', nam)):
        s = s.replace(x, y)
    return sau + s


def hac_bay(than='#FFFFFF', chot='#2A2A30', mao='#D8322A', chan='#4A4A52', dam='#C8CED8', mo='#D8C89A', mat='#17191F'):
    """Hạc đang bay nhìn chính diện: cánh khung 06 chót sẫm, cổ dài, chân duỗi sau dưới."""
    than_, _ = d.tach_dau('06', {'#A9BBCD': than, '#6F849B': dam, '#EDF2F7': than, '#E2A448': chan})
    _dem[0] += 1
    chot_ = G.p('M146,-256 L200,-256 L200,-60 L128,-60 C146,-90 150,-130 140,-150 C152,-176 138,-190 130,-206Z', chot, 0)
    i = than_.index(CANH06)
    j = than_.index('/>', i) + 2
    k_ = than_.index(CANH06, j)
    l = than_.index('/>', k_) + 2
    c = G.cat(f'hb{_dem[0]}', CANH06, chot_, 3.6)
    than_ = than_[:j] + c + than_[j:l] + c.replace(f'hb{_dem[0]}', f'hc{_dem[0]}') + than_[l:]
    co = d.ong('M0,-150 C-16,-196 14,-222 0,-262', 24, than)
    dau = G.e(0, -276, 34, 31, than, 3.6) + G.cat(f'mh{_dem[0]}', 'M-34,-276 A34,31 0 1 1 34,-276 A34,31 0 1 1 -34,-276Z', G.e(0, -306, 20, 14, mao, 0)) + G.e(-14, -278, 4.8, 6, mat, 0) + G.e(14, -278, 4.8, 6, mat, 0)
    dau += p('M-9,-268 C-4,-272 4,-272 9,-268 C7,-250 3,-234 0,-224 C-3,-234 -7,-250 -9,-268Z', mo, 3)
    return d.T(than_ + co + dau)


def luong_lua(ma, y0, dai=90, rong=40, F='#FF7A3A', S='#FFE08A'):
    """Lửa phun từ miệng con nhìn thẳng, phả xuống trước mặt, mờ, không viền; gốc (0, y0)."""
    l = lambda w, h, m: G.p(f'M-5,{y0} C-{w},{y0 + h * .4:.0f} -{w * 1.1:.0f},{y0 + h * .8:.0f} -{w * .3:.0f},{y0 + h} C-{w * .2:.0f},{y0 + h * .86:.0f} {w * .1:.0f},{y0 + h * .9:.0f} {w * .2:.0f},{y0 + h * 1.08:.0f} C{w},{y0 + h * .8:.0f} {w},{y0 + h * .4:.0f} 5,{y0}Z', m, 0)
    return nhoe(ma, l(rong, dai, F), .88, 4) + nhoe(ma + 't', l(rong * .5, dai * .66, S), .95, 2.6)
