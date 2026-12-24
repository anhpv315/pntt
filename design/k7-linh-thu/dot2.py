"""Đợt 2, 3 linh thú trên 25 khung mới (B6, B7). Chạy `python3 -B dot2.py [lô]` -> dot2-<lô>.svg/png.
Mỗi con = khung đổi màu (bảng map hex cũ->mới) + lớp chi tiết riêng (sừng, cánh, mắt, aura) theo mô tả DB."""
import re
import subprocess
import sys

import khung as K
import ve_lua_chon as t
from khung import dat, bong
from net import NET, But

R = t.D / 'mau-user' / 'khung-roi'
VIEN = '#2A2E33'


def khung(ma, mau=None, tren='', duoi='', k=1):
    """Lấy thân khung user chốt, đổi màu tô (không đổi viền), chèn lớp dưới/trên."""
    f = next(R.glob(f'{ma}-*.svg'))
    x = f.read_text(encoding='utf8')
    i = x.index('>', x.index('<g id="khung-')) + 1
    body = x[i:x.rindex('</g></g></svg>')]
    for a, b_ in (mau or {}).items():
        body = body.replace(f'fill="{a}"', f'fill="{b_}"')
    return lambda: f'<g transform="scale({.96 * k})">{duoi}{body}{tren}</g>'


B = But('d2', VIEN, NET)
p, e, n_ = B.p, B.e, B.n_


def sung(x, y, h=40, w=10, f='#EDE6D2', r=0):
    return dat(x, y, 1, p(f'M{-w} 0Q{-w * .4:.0f} {-h * .6:.0f} 0 {-h}Q{w * .4:.0f} {-h * .6:.0f} {w} 0Z', f, 3.2), r)


def lua(x, y, k=1, f='#F2662B', g='#FFD05A', r=0):
    s = p('M0 0C-22-8-20-34-6-50C-8-34 2-30 6-44C20-26 24-8 0 0Z', f, 3) + p('M0-2C-10-8-8-22 0-30C8-20 8-8 0-2Z', g, 0)
    return dat(x, y, k, s, r)


def canh(x, y, f, d, k=1, tr=False):
    s = p('M0 0C30-40 90-60 140-48C132-28 112-18 120-6C96 0 70 10 40 14Z', f) + p('M22-6C54-30 90-40 118-36C100-20 84-12 70-4Z', d, 0)
    return dat(x, y, k, s if not tr else f'<g transform="scale(-1,1)">{s}</g>')


def mat3(x, y, c='#FFE24A', k=1):
    return dat(x, y, k, e(0, 0, 11, 9, c, 3) + e(0, 0, 3, 7, '#17191F', 0))


# ---------- lô 1: thú, vượn ----------
def hoa_lan():
    """565: quái thú dài vài trượng, vảy đỏ sậm, răng nhọn. Khung thú đứng, vảy, sừng lửa."""
    vay = ''.join(n_(f'M{x - 9} {y}Q{x} {y + 11} {x + 9} {y}', 3, '#5E1410') for x, y in ((40, -170), (70, -160), (100, -150), (30, -140), (60, -130), (90, -120), (20, -110), (50, -100)))
    return khung('01', {'#F0B72F': '#A3231A', '#B9822A': '#5E1410', '#FFE08A': '#E8693A', '#D3DBE6': '#FFD05A'}, vay + sung(-48, -208, 30, 8, '#2B2729') + sung(-12, -208, 30, 8, '#2B2729') + lua(150, -240, 1))()


def thien_ho():
    """739: đầu hổ mình ưng phủ lông vũ, phi hành. Thú đứng vằn hổ + đôi cánh lông vũ."""
    van = ''.join(p(f'M{x} {y}l10 6l-4-18Z', '#2B2729', 0) for x, y in ((60, -170), (84, -150), (104, -178), (46, -140), (120, -150)))
    return khung('01', {'#F0B72F': '#E9A93C', '#FFE08A': '#FFF3D0', '#B9822A': '#3D3A44'}, van, canh(20, -125, '#F4E7C6', '#C6A86A', .75))()


def tuyet_hong():
    """1042: yêu thú sống bầy, canh vạn năm huyền băng. Thú đứng trắng lam, mõm gầm, tinh thể băng trên lưng."""
    bang = ''.join(p(f'M{x} {y}L{x + 9} {y - 34}L{x + 18} {y}Z', '#BFE6FA', 3) for x, y in ((50, -168), (76, -178), (102, -176)))
    return khung('01', {'#F0B72F': '#EEF5FA', '#B9822A': '#7FA6C8', '#FFE08A': '#BFE6FA', '#D3DBE6': '#5AB8E8'}, bang)()


def cu_lang():
    """1227: tọa kỵ của thành chủ, sói lớn lông xám. Thú đứng xám tro."""
    return khung('01', {'#F0B72F': '#8A8F99', '#B9822A': '#4C5058', '#FFE08A': '#D8DCE2', '#D3DBE6': '#E8D24A'})()


def ky_lan():
    """1573: chân linh Kỳ lân: thân trắng ngà, một sừng, vảy lửa quanh chân."""
    return khung('01', {'#F0B72F': '#F4F0E4', '#B9822A': '#D9A441', '#FFE08A': '#F2C85A', '#D3DBE6': '#7FC8B4'}, sung(-30, -208, 52, 9, '#F2C85A') + lua(-60, -4, .6) + lua(60, -4, .6) + lua(150, -246, .9, '#F2B13A'))()


def am_thu():
    """1614: tộc dị thú ở Ám Thú sâm lâm, ban đêm mạnh lên. Thú đứng đen, mắt sáng."""
    return khung('01', {'#F0B72F': '#2E2B38', '#B9822A': '#17151D', '#FFE08A': '#5A4E78', '#D3DBE6': '#B66CFF'})()


def diep_vi():
    """1955: độc thú hiếm, tên đuôi bướm. Thú đứng xanh độc, đuôi mọc cánh bướm."""
    d = canh(118, -178, '#A56CD8', '#5A2E8A', .45)
    return khung('01', {'#F0B72F': '#5E9E4A', '#B9822A': '#2F5E2A', '#FFE08A': '#D6EE8A', '#D3DBE6': '#E86AD0'}, d)()


def han_thuy_te():
    """2013: thú da dày thịt béo, phun hàn khí, lam quang, giống bò biển. Thú ngồi lam, tai mỏ."""
    return khung('02', {'#F0B72F': '#5C90C8', '#B9822A': '#2F5A8E', '#FFE08A': '#C8E4F6', '#D3DBE6': '#BDEBFF'}, ''.join(lua(x, -228, .6, '#8FD2F4', '#E8F8FF') for x in (-40, 0)))()


def tu_quang():
    """2060: quái vật vàng sẫm khổng lồ, hơn mười mắt. Thú đứng vàng sẫm, hàng mắt dọc lưng."""
    ms = ''.join(mat3(x, y, '#FFE24A', .8) for x, y in ((40, -180), (70, -190), (100, -184), (120, -160), (54, -150), (86, -140), (-20, -220)))
    return khung('01', {'#F0B72F': '#B98A1E', '#B9822A': '#6A4A10', '#FFE08A': '#F2D56A'}, ms)()


def moc_vien():
    """1310: chiến thú hóa từ cây cối. Vượn đứng nâu, lá trên đầu, rêu."""
    la = ''.join(p(f'M{x} {y}C{x - 10} {y - 18} {x + 10} {y - 30} {x + 22} {y - 20}C{x + 20} {y - 4} {x + 6} {y + 2} {x} {y}Z', '#5FAE4A', 3) for x, y in ((-30, -260), (0, -270), (28, -262)))
    return khung('04', {'#53565F': '#7A5232', '#B3A299': '#A8CC7A', '#CDBDB3': '#C9E2A4'}, la)()


def oan_vien():
    """1377: yêu hầu cao vài thước, đầu bốn tai, cầm thạch mâu bạch quang. Vượn ngồi, thêm hai tai và cây mâu."""
    tai = ''.join(e(x, -204, 16, 18, '#6E5E56') for x in (-84, 84)) + ''.join(e(x, -226, 14, 16, '#6E5E56') for x in (-52, 52))
    mau = n_('M118 -20V-200', 8, '#9A8F80') + p('M118-200L106-232L130-232Z', '#F4F8FF', 3)
    return khung('03', None, tai + mau)()


LO = {'1': [('Hỏa Lân thú', hoa_lan), ('Thiên Hổ Thú', thien_ho), ('Tuyết Hống thú', tuyet_hong), ('cự lang', cu_lang), ('Chân linh Kỳ lân', ky_lan), ('ám thú', am_thu), ('Điệp Vĩ Thú', diep_vi),
            ('Hàn Thủy Tê', han_thuy_te), ('Từ Quang Thú', tu_quang), ('mộc viên thú', moc_vien), ('Oán viên thú', oan_vien)]}


def bang(ten, ds, N=4):
    W, H = 440, 480
    o = ''.join(f'<rect x="{W * (n % N) + 8}" y="{H * (n // N) + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * (n % N) + W / 2},{H * (n // N) + 406})">{ve()}</g><text x="{W * (n % N) + W / 2}" y="{H * (n // N) + 455}" font-size="24" font-weight="700" fill="#15302A">{nhan}</text>' for n, (nhan, ve) in enumerate(ds))
    TW, TH = W * min(N, len(ds)), H * -(-len(ds) // N)
    svg = t.D / f'{ten}.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={t.D / (ten + ".png")}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


if __name__ == '__main__':
    for k in sys.argv[1:] or LO:
        bang(f'dot2-{k}', LO[k])
