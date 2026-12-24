"""Hình bóng cho người truyện không tả ngoại hình: bóng mực khói theo dáng khung A, không mặt,
viền nhoè như khói, mờ dần về chân; chỉ còn chiếc lá chữ ký trên đai (nét nhạt).
Xuất thu-bong.svg (mẫu, user chọn dùng 2026-12-24). Ba dáng: nam, nữ (theo giới tính trong DB), trùm áo (chưa rõ giới tính).
Web lấy qua tools/xuat_hinh.py."""
import pathlib
import ve_nhan_vat as v
import luot_lon as L

MUC = '#6E7480'  # màu mực: xám trung tính, đọc được trên cả nền đen và trắng
DEFS = ('<defs><filter id="khoi" x="-25%" y="-20%" width="150%" height="140%">'
        f'<feFlood flood-color="{MUC}" result="f"/><feComposite in="f" in2="SourceAlpha" operator="in" result="s"/>'
        '<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="7" result="n"/>'
        '<feDisplacementMap in="s" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G" result="d"/>'
        '<feGaussianBlur in="d" stdDeviation="2.2"/></filter>'
        '<filter id="mo" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>'
        '<linearGradient id="phai" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".92"/>'
        '<stop offset=".72" stop-color="#fff" stop-opacity=".8"/><stop offset="1" stop-color="#fff" stop-opacity=".15"/></linearGradient>'
        '<mask id="nhat" maskUnits="userSpaceOnUse" x="-200" y="-520" width="400" height="560"><rect x="-200" y="-520" width="400" height="560" fill="url(#phai)"/></mask></defs>')

_nam = L.M('bóng', '', '#888888', '#222222', '#555555', '#666666', '#444444', sau='khong', mai='nguoc', dinh='bui', cai='quan', tram='#333333')
_nu = L.F('bóng', '', '#888888', '#222222', '#555555', '#666666', '#444444', sau='duoi', dinh='cao', cai='tram', tram='#333333')
_trum = L.M('bóng', '', '#888888', '#222222', '#555555', '#666666', '#444444', kieu='trum', co_ao='choang')
DANG = {'nam': _nam, 'nu': _nu, 'trum': _trum}

def bong(dang):
    c = DANG[dang]
    a, b = v.x_hong(-95), v.x_hong(-70)
    dai = v.p(f'M{-a},-95 Q0,-86 {a},-95 L{b},-70 Q0,-61 {-b},-70Z', '#565B66', '')  # dải đai nhạt hơn bóng
    la = dai + v.la_ky(a, b, -95, -70).replace(f'stroke="{v.LINE}"', 'stroke="#D5D9E0"')
    khoi = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#5A606A" opacity=".35" filter="url(#mo)"/>'
                   for x, y, rx, ry in ((-70, -4, 60, 16), (60, -8, 70, 18), (0, 4, 90, 14)))
    return khoi + f'<g mask="url(#nhat)"><g filter="url(#khoi)">{v.A(c)}</g>{la}</g>'

def bang(ds, cot=4, W=380, H=620):  # ds: [(tên, dáng)]
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*cot} {H*-(-len(ds)//cot)}" font-family="Noto Sans, Arial, sans-serif" '
         f'text-anchor="middle"><rect width="100%" height="100%" fill="#F3EFE4"/>{DEFS}')
    for i, (ten, dang) in enumerate(ds):
        o += (f'<g transform="translate({W*(i%cot) + W/2},{H*(i//cot) + 520})"><ellipse rx="112" ry="14" fill="#D8D1BF"/>{bong(dang)}'
              f'<text y="62" font-size="26" font-weight="700" fill="#2A2E33">{ten}</text></g>')
    return o + '</svg>'

if __name__ == '__main__':
    mau = [('Mã Vinh', 'nam'), ('Hàn mẫu', 'nu'), ('Thiên Tước Tử', 'trum')]
    pathlib.Path(__file__).with_name('thu-bong.svg').write_text(bang(mau), encoding='utf8')
    print('thu-bong.svg')
