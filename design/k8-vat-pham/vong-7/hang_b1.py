"""Hạng B, lô 2a: 18 món binh khí, châu, hoàn, kính trên khung K8. ch. = số file data/chapters, đã mở chương gốc. Chạy: python3 hang_b1.py -> hang-b1.png"""
import math, random
import khung_vat as K, khung_moi as KM
from khung_vat import P, L, C, E, R, G, Mau, quay, o, xuat, NET
from hang_a import phu, nho, dien, hao, PHU, quang_lua
from khung_moi import cat, tron

LUOI = 'M80 8 L91 28 L89 108 L71 108 L69 28 Z'      # lưỡi khung 01, chưa xoay
def nhieu(ds, s): return ''.join(G(s, f'translate({x} {y}) rotate({a} {80*k} {80*k}) scale({k})') for x, y, a, k in ds)
def vien(x, y, r, c, t):      # viên châu nhỏ rời, không đế
    return C(x, y, r, c, 0) + cat(tron(x, y, r), P(f'M{x+r*.62:.1f} {y-r:.1f} Q{x+r*.75:.1f} {y+r*.6:.1f} {x-r*.7:.1f} {y+r*.8:.1f} L{x+r} {y+r*1.3:.1f} L{x+r*1.3:.1f} {y-r} Z', t, 0)) + C(x, y, r, 'none', 3.2)
def chau(m):                  # khung 12 bỏ vệt bóng
    b = E(62, 52, 11, 8, '#fff', 0); s = K.chau(m); assert b in s
    return s.replace(b, '')

def huyet_ma():
    """Khung 01. ch.815: dài vài tấc, toàn thân đỏ như máu, trong thân kiếm có một tia hắc khí không ngừng di chuyển; ch.697: huyết quang chói mắt."""
    khi = quay(cat(LUOI, L('M80 20 Q72 32 80 44 T80 66 T80 88 T80 108', '#2A0A10', 5)))
    s = K.kiem(Mau('#E03A3F', '#B01E2C', '#5B1A24')).replace(L('M80 26 L80 102'), '')
    return nho(hao(s + khi, ('#E0202C', 10, 6, .7), ('#FF9A94', 3, 2.5, .9)), .9)
def luc_hoang():
    """Khung 01. ch.339: tiểu kiếm dài một tấc màu xanh, lưu quang lấp lánh, tỏa hàn khí, khắc hai chữ cổ nhỏ "Lục hoàng". Hai ký tự vẽ nét giả."""
    s = K.kiem(Mau('#58BE8A', '#2F9467', '#CFE9D8')).replace(L('M80 26 L80 102'), '') + quay(phu(((0, 80, 78, 1.15), (3, 80, 94, 1.15)), '#F1FFF6', 2))
    return nho(hao(s, ('#7FE3C0', 10, 7, .7), ('#E2FFF5', 4, 3, 1)), .9)
def kim_kiem():
    """Khung 01, bộ ba. ch.1248, 1306: từng thanh vàng dài hơn một thước; thường phóng ra cả bộ, tới 36 khẩu (ch.1120). Vẽ ba thanh thay cả bộ."""
    k = K.kiem(Mau('#F6CB4E', '#D39C28', '#A8701C'))
    return hao(nhieu(((-6, 6, 0, .6), (32, 32, 0, .6), (70, 58, 0, .6)), k), ('#FFC21F', 7, 5, .7), ('#FFF0B8', 3, 2, 1))
def thien_a():
    """Khung 01. ch.1021: phát đạo đạo kiếm quang vàng đậm; DB ch.1015: trùng trùng kiếm ảnh. Là cổ kiếm, chuyên khắc yêu ma (ch.994). Màu thân đồng cổ: suy luận."""
    bong = lambda a, d: f'<g opacity="{d}">' + G(quay(P(LUOI, '#F2B632', 0)), f'rotate({a} 46 114)') + '</g>'
    s = K.kiem(Mau('#D9C08A', '#A98B4E', '#7A5A2C'))
    return nho(bong(-34, .35) + bong(34, .35) + bong(-17, .6) + bong(17, .6) + hao(s, ('#E8A317', 8, 6, .75), ('#FFE9A6', 3, 2.5, 1)), .9)
def kim_nhan():
    """Khung 03, cả bộ. ch.198: một mẫu nhận trên tay điều khiển bảy thanh tử nhận bay ra thành kim mang; ch.195: mũi nhọn ngắn, kim quang lập lòe."""
    k = K.nhan(Mau('#F3C64A', '#CC9526', '#8A5A1E'))
    tu = ''.join(G(G(k, 'scale(.27)'), f'translate({80+58*math.sin(math.radians(a))-21.6:.1f} {88-58*math.cos(math.radians(a))-21.6:.1f}) rotate({a-30} 21.6 21.6)') for a in range(-99, 100, 33))
    return hao(tu + G(k, 'translate(38 52) scale(.55)'), ('#FFC21F', 6, 5, .7), ('#FFF0B8', 2, 2, 1))
def ma_long():
    """Khung 03. ch.1006: đoản nhận đỏ tươi như máu, dài chừng nửa thước, bao quanh là một đoàn huyết vụ nhàn nhạt."""
    vu = '<filter id="hv" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="11"/></filter><g filter="url(#hv)" opacity=".7">' + ''.join(C(x, y, r, '#D8323C', 0) for x, y, r in ((52, 104, 26), (104, 100, 26), (62, 60, 26), (108, 52, 26), (82, 80, 38))) + '</g>'
    return nho(vu + hao(K.nhan(Mau('#E8323A', '#A91626', '#3A1218')), ('#FF6A66', 3, 3, .8)), .92)
def hang_ma():
    """Khung 09. DB ch.1033, 1036: trượng màu thổ hoàng, dài một thước; DB ch.1066: hoàng quang chói mắt, phủ Phật quang bảy màu."""
    quang = '<filter id="pq" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.6"/></filter><g filter="url(#pq)" opacity=".8">' + ''.join(C(88, 48, r, 'none', 5, c) for r, c in zip(range(62, 27, -5), ('#EE6A63', '#F5A25A', '#F6D55E', '#86C97A', '#62C2C4', '#6E95DC', '#A783D2'))) + '</g>'
    return nho(quang + hao(K.truong(Mau('#D9A441', '#B07C2A', '#F7DE96')), ('#FFC84A', 6, 5, .85)), .88)
def ma_tuy_toan():
    """Không phải cái dùi mà là tinh thạch (ch.843: đen như mực, như tinh thạch, lớn bằng ngón cái, long lanh; ch.920: hai khỏa, tản hắc khí nhàn nhạt). Khung 41, hai viên."""
    k = KM.khoi(Mau('#474B5E', '#262936', '#6E7490'))
    return hao(G(k, 'translate(4 6) rotate(-14 56 56) scale(.74)') + G(k, 'translate(72 46) rotate(18 44 44) scale(.62)'), ('#3A3F55', 8, 6, .7))
def loi_hoa_cung():
    """Khung 11. DB ch.1063: tiểu cung có xích diễm bao quanh; ch.1011: hồng quang đại thịnh, gắn tiễn kim lôi trúc, thân tiễn ánh chớp lóe. Luyện từ gân cốt Xích Hỏa Giao."""
    s = K.cung(Mau('#E2483B', '#B02A28', '#F2C14A'))
    return nho(hao(s, ('#FF3B30', 10, 6, .65), ('#FFB057', 4, 3, 1)) + dien(((118, 66, 92, 46, 2.4), (96, 120, 128, 112, 2.4)), 31, '#FFD84A'), .88)
def tuyet_tinh():
    """Khung 12. ch.858: viên châu trong suốt như tuyết; hàn vụ trắng; ch.930 (DB): trắng bạch."""
    mu = '<filter id="tt" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5"/></filter><g filter="url(#tt)" opacity=".6">' + ''.join(E(x, y, a, b, '#CFE8F7', 0) for x, y, a, b in ((38, 112, 34, 14), (122, 116, 34, 14), (80, 138, 58, 13))) + '</g>'
    return nho(mu + hao(chau(Mau('#F4FAFE', '#CFE3F1', '#A9C6DB')), ('#9FD4F5', 10, 7, .8), ('#FFFFFF', 4, 3, 1)), .9)
def diet_tien():
    """ch.1180: viên cầu đỏ đậm; ch.1228: hai khối cầu một đỏ một đen, mặt ngoài ẩn hiện tia quang mang chớp động. Khung 12 bỏ đế vì là viên ném, hai viên."""
    cau = lambda x, y, r, c, t, n, sang: hao(vien(x, y, r, c, t), (sang, 7, 5, .7)) + cat(tron(x, y, r-3), ''.join(L(f'M{x+r*math.sin(a):.1f} {y-r*math.cos(a):.1f} L{x+r*.6*math.sin(a+.25):.1f} {y-r*.6*math.cos(a+.25):.1f} L{x+r*.45*math.sin(a-.2):.1f} {y-r*.45*math.cos(a-.2):.1f} L{x+r*.12*math.sin(a):.1f} {y-r*.12*math.cos(a):.1f}', n, 2.4) for a in (.4, 2.2, 3.9, 5.2)))
    return cau(56, 62, 37, '#B8232F', '#861523', '#FFB3A0', '#E0303A') + cau(110, 108, 33, '#3B3D49', '#22232C', '#B9BEDA', '#4A4F66')
def thien_loi_tu():
    """ch.162: hạt châu màu lam bé như viên thuốc, ngưng luyện từ lôi điện. Vẽ ba hạt rời, điện nhỏ quanh hạt lớn."""
    v = vien(62, 88, 27, '#3F86E0', '#2A60B4') + vien(114, 56, 18, '#3F86E0', '#2A60B4') + vien(118, 116, 21, '#3F86E0', '#2A60B4')
    return hao(v, ('#4C9BFF', 8, 6, .7)) + dien(((44, 68, 22, 40, 2.8), (76, 64, 86, 32, 2.8), (42, 106, 20, 126, 2.6), (72, 114, 84, 142, 2.6)), 17, '#6FB2FF')
def van_lung():
    """ch.1278: vô số tiểu ngọc châu nhiều màu, bề mặt mang ngân khoa văn (phù văn bạc)."""
    ds = ((80, 82, 25, '#5DBB8C', '#3A926A'), (36, 58, 17, '#E58B8B', '#BE6266'), (76, 32, 16, '#EBC25A', '#C2952F'), (122, 54, 18, '#6C9EDC', '#4676B4'), (126, 108, 17, '#A983D0', '#7F5BA8'), (84, 134, 15, '#E79A56', '#BC7232'), (36, 110, 18, '#66C3C9', '#3F969D'))
    return hao(''.join(vien(*d) for d in ds) + ''.join(phu(((i % 4, x, y, r/11),), '#F2F6FC', 2) for i, (x, y, r, _, _) in enumerate(ds)), ('#D9E2EE', 7, 5, .9))
def thien_thi():
    """Khung 12. ch.884, 885: kim châu, viên châu vàng; thoạt nhìn tầm thường (DB ch.885) nên aura rất nhẹ."""
    return nho(hao(chau(Mau('#E3B645', '#B98A26', '#6B5638')), ('#E9D08A', 5, 5, .6)), .92)
def nguy_ma():
    """Khung 12. Truyện không tả hình; ch.1768: luyện từ ma hạch Cổ Ma, chứa chân ma khí. Màu tím đen và hắc khí: suy luận."""
    return nho(hao(chau(Mau('#54446E', '#372A4C', '#2B2733')), ('#2E2440', 10, 7, .7), ('#8C6CC0', 3, 3, .8)), .9)
def ngu_hanh():
    """Khung 14, năm vòng. ch.479: năm vòng đồng khóa cổ và tay chân; DB ch.491: hiện trong ánh sáng ngũ sắc; ch.545: hợp thành cự hoàn nhiều màu."""
    ring = 'M0 -24 a24 24 0 1 1 -.1 0 Z M0 -15.5 a15.5 15.5 0 1 0 .1 0 Z'
    s = ''
    for i, q in enumerate(('#F2C53D', '#5DB862', '#4F8FE0', '#E5533F', '#B98B52')):      # kim, mộc, thủy, hỏa, thổ
        a = math.radians(i * 72); x, y = 80 + 43*math.sin(a), 84 - 43*math.cos(a)
        s += hao(G(f'<path d="{ring}" fill="#C98A4B" fill-rule="evenodd" stroke="{NET}" stroke-width="3.2"/>', f'translate({x:.1f} {y:.1f})'), (q, 6, 4, .95))
    return s
def luong_nghi():
    """Khung 13. ch.705: chiếc nhẫn đen (âm hoàn); ch.978: trên nhẫn có các ký hiệu chớp động; DB ch.780: ô quang chớp động. Thay sóng vàng của khung bằng ký hiệu."""
    import re
    s = K.hoan(Mau('#4A4D59', '#2C2E38', '#ZZZZZZ'))
    s = re.sub(r'<path d="[^"]*" fill="none" stroke="#ZZZZZZ"[^>]*/>', '', s); assert 'ZZ' not in s
    ph = phu(((0, 34, 104, 1.4), (2, 56, 115, 1.5), (1, 80, 118, 1.5), (3, 104, 115, 1.4), (0, 125, 104, 1.2)), '#D3D9EA', 2)
    return nho(hao(s.replace('#EFE9DC', '#FBF8F1') + ph, ('#3C4054', 9, 6, .75), ('#A9B1CC', 3, 2.5, .8)), .88)
def thanh_ngung():
    """Khung 16. ch.266: tấm gương nhỏ, hào quang mênh mông; ch.200: thanh quang của kính vây khốn ngân kiếm. Vành bát quái là của khung."""
    s = K.kinh(Mau('#BFEDE2', '#6FBFB0', '#4E9C8C')).replace(L('M54 72 Q60 54 78 48', '#fff', 6), '')
    return nho(hao(s, ('#3FD0B8', 10, 7, .7), ('#D6FFF6', 4, 3, 1)), .84)

DS = [('01 Phi kiếm', K.kiem, 'Huyết Ma Kiếm', huyet_ma), ('01 Phi kiếm', K.kiem, 'Lục Hoàng Kiếm', luc_hoang), ('01 Phi kiếm', K.kiem, 'Kim Sắc Tiểu Kiếm', kim_kiem), ('01 Phi kiếm', K.kiem, 'Thiên A thần kiếm', thien_a),
      ('03 Phi đao / nhận', K.nhan, 'Kim nhận', kim_nhan), ('03 Phi đao / nhận', K.nhan, 'Ma Long Nhận (phỏng chế)', ma_long), ('09 Trượng', K.truong, 'Hàng Ma Trượng', hang_ma), ('41 Khối ngọc / kim', KM.khoi, 'Ma Tủy Toản', ma_tuy_toan),
      ('11 Cung tiễn', K.cung, 'Lôi Hỏa Cung', loi_hoa_cung), ('12 Châu', K.chau, 'Tuyết Tinh Châu', tuyet_tinh), ('12 Châu', K.chau, 'Diệt Tiên Châu', diet_tien), ('12 Châu', K.chau, 'Thiên lôi tử', thien_loi_tu),
      ('12 Châu', K.chau, 'Vạn Lung Châu', van_lung), ('12 Châu', K.chau, 'Thiên Thi Châu', thien_thi), ('12 Châu', K.chau, 'Ngụy Ma Châu', nguy_ma), ('14 Vòng / trạc', K.vong_tay, 'Ngũ Hành Hoàn', ngu_hanh),
      ('13 Hoàn (nhẫn)', K.hoan, 'Lưỡng Nghi Hoàn', luong_nghi), ('16 Kính', K.kinh, 'Thanh Ngưng Kính', thanh_ngung)]
if __name__ == '__main__':
    k = 1.35
    xuat('hang-b1', G(''.join(o(10 + i % 6 * 192, 10 + i // 6 * 208, t, f()).replace('font-size="14"', 'font-size="12.5"') for i, (_, _, t, f) in enumerate(DS)), f'scale({k})'), round(1170*k), round(634*k))
