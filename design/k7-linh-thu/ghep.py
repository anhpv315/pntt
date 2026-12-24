"""Ghép linh thú trên 25 khung user chốt (mau-user/khung-roi). Dùng chung cho dot2.py và các đợt sau.

Luật (skill pntt-linh-thu): bộ phận thêm phải mọc từ thân; hoa văn cắt theo đường bao (cat); hiệu ứng bám thân;
vật cầm đặt sau bàn tay. Điểm neo từng khung: bảng trong .claude/skills/pntt-linh-thu/SKILL.md.
"""
import re
import subprocess

import khung as K
import ve_lua_chon as t
from net import But

R = t.D / 'mau-user' / 'khung-roi'
VIEN = '#2A2E33'
B = But('gh', VIEN, 3.6)
p, e, n_ = B.p, B.e, B.n_


def doc(ma):
    """Phần vẽ bên trong nhóm khung (gốc 0,0 giữa chân, y âm lên trên), chưa thu phóng."""
    x = next(R.glob(f'{ma}-*.svg')).read_text(encoding='utf8')
    i = x.index('>', x.index('<g id="khung-')) + 1
    return x[i:x.rindex('</g></g></svg>')]


def to(s, mau):
    """Đổi màu một lượt (cả fill lẫn stroke, không đổi chuỗi); khoá viết hoa."""
    if not mau:
        return s
    M = {k.upper(): v for k, v in mau.items()}
    return re.sub(r'#[0-9A-Fa-f]{6}\b', lambda m: M.get(m.group(0).upper(), m.group(0)), s)


def bo(s, *moc):
    """Bỏ mọi path/ellipse có chứa chuỗi mốc (vd 'M9,-117' là răng nanh khung thú)."""
    for k in moc:
        s = re.sub(r'<(?:path|ellipse)\b[^>]*' + re.escape(k) + r'[^>]*/>', '', s)
    return s


def sau(s, moc, chen):
    """Chèn ngay sau phần tử đầu tiên chứa mốc."""
    i = s.index(moc)
    j = s.index('/>', i) + 2
    return s[:j] + chen + s[j:]


def truoc(s, moc, chen):
    i = s.index(moc)
    return s[:i] + chen + s[i:]


def duong(s, moc):
    """Lấy d của path đầu tiên mà d bắt đầu bằng mốc."""
    return re.search(r'd="(' + re.escape(moc) + r'[^"]*)"', s).group(1)


def cat(ten, d, noi_dung, w=3.6):
    """Hoa văn cắt theo đường bao d, rồi kẻ lại viền (để hoa văn không đè mất nét)."""
    return f'<clipPath id="{ten}"><path d="{d}"/></clipPath><g clip-path="url(#{ten})">{noi_dung}</g><path d="{d}" fill="none" stroke="{VIEN}" stroke-width="{w}" stroke-linejoin="round"/>'


def dat(x, y, k, s, r=0):
    return f'<g transform="translate({x},{y}) rotate({r}) scale({k})">{s}</g>'


def lat(s):
    return f'<g transform="scale(-1,1)">{s}</g>'


def lua(x, y, k=1, f='#F2662B', g='#FFD05A', r=0):
    """Một lưỡi lửa, gốc tại (x,y), mũi hướng lên; đặt gốc chìm vào bộ phận nó mọc ra."""
    s = p('M0,0 C-16,-6 -18,-26 -8,-40 C-6,-30 0,-28 2,-36 C8,-48 4,-60 0,-68 C14,-58 20,-40 16,-24 C22,-26 24,-34 24,-38 C30,-24 22,-4 0,0Z', f)
    s += p('M2,-4 C-6,-8 -6,-20 0,-30 C6,-20 10,-10 2,-4Z', g, 0)
    return dat(x, y, k, s, r)


def bang(D, ten, ds, N=4):
    """Bảng ô 440x480, chụp PNG bằng Chrome."""
    W, H = 440, 480
    o = ''.join(f'<rect x="{W * (n % N) + 8}" y="{H * (n // N) + 8}" width="{W - 16}" height="{H - 16}" rx="14" fill="#E9E5DB"/><g transform="translate({W * (n % N) + W / 2},{H * (n // N) + 406})">{ve()}</g><text x="{W * (n % N) + W / 2}" y="{H * (n // N) + 455}" font-size="24" font-weight="700" fill="#15302A">{nhan}</text>' for n, (nhan, ve) in enumerate(ds))
    TW, TH = W * min(N, len(ds)), H * -(-len(ds) // N)
    svg = D / f'{ten}.svg'
    svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW}" height="{TH}" font-family="sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F4F1EA"/>{o}</svg>', encoding='utf8')
    subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={TW},{TH}', f'--screenshot={D / (ten + ".png")}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)


def soi(thu_muc, ds, chon=None, k=2):
    """Chụp riêng từng con cỡ gấp k để soi (mở PNG bằng Read). chon: danh sách số thứ tự (1-based) hoặc tên."""
    import pathlib
    out = pathlib.Path(thu_muc)
    out.mkdir(parents=True, exist_ok=True)
    W, H = 440, 480
    ra = []
    for n, (nhan, ve) in enumerate(ds, 1):
        if chon and n not in chon and nhan not in chon:
            continue
        svg = out / f'soi-{n:02d}.svg'
        svg.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * k}" height="{H * k}"><rect width="100%" height="100%" fill="#E9E5DB"/><g transform="translate({W / 2},406)">{ve()}</g></svg>', encoding='utf8')
        png = svg.with_suffix('.png')
        subprocess.run([K.CHROME, '--headless', '--disable-gpu', '--hide-scrollbars', '--timeout=5000', f'--window-size={W * k},{H * k}', f'--screenshot={png}', f'file://{svg.resolve()}'], capture_output=True, timeout=60, check=True)
        ra.append(f'{png}  {nhan}')
    print('\n'.join(ra))
