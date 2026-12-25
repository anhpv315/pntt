"""Đợt 4 linh thú (B9) theo ke-hoach-dot4.md. Số trong docstring là seq chương gốc (file data/chapters/NNNN.txt); "tự chọn" là chi tiết truyện không tả.
  python3 -B dot4.py [lô...]                     -> dot4-<lô>.png
  python3 -B dot4.py soi <thư mục> <lô> [số...]  -> chụp riêng từng con gấp đôi"""
import re
import sys

import dot1 as D1
import dot2 as d
import ghep as G
import khung as K
import ve_lua_chon as t

V = d.VIEN
p, e, n_ = d.p, d.e, d.n_


# ---------- tiện ích ----------
def thuon(goc, doan, day, mau, vien=3.4, ngon=.12):
    """Dải thuôn dần từ gốc tới ngọn (xúc tua, đuôi mảnh): goc (x, y), doan = [(c1x, c1y, c2x, c2y, x, y)...] các đoạn bezier bậc ba; day: bề ngang ở gốc."""
    x0, y0 = goc
    diem = []
    for a, b, c, d_, e_, g in doan:
        for i in range(14):
            u, w = i / 14, 1 - i / 14
            diem.append((w ** 3 * x0 + 3 * w * w * u * a + 3 * w * u * u * c + u ** 3 * e_, w ** 3 * y0 + 3 * w * w * u * b + 3 * w * u * u * d_ + u ** 3 * g))
        x0, y0 = e_, g
    diem.append((x0, y0))
    n, tren, duoi = len(diem) - 1, [], []
    for i, (x, y) in enumerate(diem):
        (xa, ya), (xb, yb) = diem[max(i - 1, 0)], diem[min(i + 1, n)]
        L = ((xb - xa) ** 2 + (yb - ya) ** 2) ** .5 or 1
        r = day / 2 * (1 - (1 - ngon) * i / n)
        tren.append((x + (yb - ya) / L * r, y - (xb - xa) / L * r))
        duoi.append((x - (yb - ya) / L * r, y + (xb - xa) / L * r))
    return G.p('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in tren + duoi[::-1]) + 'Z', mau, vien)


# ---------- rồng theo hình mẫu d.rong() (khung 11) ----------
THAN11 = 'M-34.5 -202.1'      # đường thân khung 11 (trong nhóm scale .7)


def tho_long():
    """687: "hai con hoàng long hoàn toàn do thổ thạch hình thành, trông rất sống động"; "đạn hoàn nằm trên trán thổ long, sáng lên lập lờ, phát ra yêu dị hoàng mang".
    Rồng mẫu màu vàng đất, thân có khe nứt như đá; ngọc trán thành đạn hoàn vàng sáng có quầng. Bờm nâu đất tự chọn. Không phải khôi lỗi kim loại: truyện tả làm bằng đất đá."""
    s = d.rong({'#4F7DAE': '#C9A04E', '#3E6893': '#9C7634', '#EFE3C2': '#E6D3A0', '#F0E3BC': '#E9D6A2', '#CBB98A': '#B08D52',
                '#E2B24A': '#8A6638', '#F2D27A': '#FFE14A', '#F0C24A': '#F6C43A'}, '#7A5A2A')
    nut = d.nut([(10, -78), (26, -90), (20, -104), (34, -116)], 6.5, '#5A3E18') + d.nut([(76, -112), (90, -126), (84, -142)], 6.5, '#5A3E18') \
        + d.nut([(118, -176), (132, -190), (128, -204)], 5.5, '#5A3E18') + d.nut([(-44, -96), (-30, -108), (-36, -122)], 6, '#5A3E18') + d.nut([(150, -222), (160, -238)], 4.6, '#5A3E18')
    # trên cả mảng bụng (đá nứt khắp thân); chỉ cắt theo thân, không kẻ lại viền (viền thân sẽ đè lên bụng)
    s = G.sau(s, 'M-70.3 -217.6', f'<clipPath id="tho-long"><path d="{G.duong(s, THAN11)}"/></clipPath><g clip-path="url(#tho-long)">{nut}</g>')
    # đạn hoàn phát hoàng mang: quầng vàng mờ quanh ngọc trán (ngọc trán khung 11 tâm (0,315) trong đầu)
    i = s.index('<path d="M0 255C18 275')
    s = s[:i] + f'<g opacity=".55"><circle cx="0" cy="315" r="92" fill="#FFE77A"/></g><g opacity=".5"><circle cx="0" cy="315" r="62" fill="#FFF3B0"/></g>' + s[i:]
    return s


def hai_long():
    """1341: "hải long thú mới Hóa Hình"; không tả hình. Rồng mẫu màu biển tự chọn: thân xanh ngọc, bụng trắng xanh, bờm và đuôi lục lam, mắt vàng."""
    return d.rong({'#4F7DAE': '#2F8C96', '#3E6893': '#226C76', '#EFE3C2': '#E6F2EE', '#F0E3BC': '#E2F1EA', '#CBB98A': '#93C2B6',
                   '#E2B24A': '#5CC6BC', '#F2D27A': '#BFEAF2', '#F0C24A': '#F2C23A'}, '#6E8F96')


def nghiet_long():
    """2341: chỉ nhắc "một con Nghiệt Long" đánh trọng thương Vô Cấu lão tổ; không tả hình. Nghiệt = tà ác: rồng mẫu xám tím đen, bờm đỏ sẫm, mắt đỏ (tự chọn).
    Thân để xám tím thay vì đen tuyền để nét viền không chìm."""
    return d.rong({'#4F7DAE': '#4E4458', '#3E6893': '#372F40', '#EFE3C2': '#C9BCA8', '#F0E3BC': '#9C8E92', '#CBB98A': '#6E6068',
                   '#E2B24A': '#9A2430', '#F2D27A': '#C8323A', '#F0C24A': '#F0442E'}, '#8A8090')


# ---------- giao theo dáng giao chung (khung 10) ----------
DAU_GIAO = 'translate(0,-254) rotate(0) scale(1.06)'
SUNG_GIUA = 'M0 446L32 410C27 352'


def ngoai_dau(y):
    """Toạ độ y trong đầu giao (dau_giao, b2) -> toạ độ khung 10."""
    return -254 + 1.06 * (-205 + .42 * y)


def ngu_giao():
    """861: "yêu thú ngưu giao long, thân thể đỏ đậm ... chỉ có ba bốn trượng, nhưng toàn thân lại gắn vào trong một tầng ánh sáng xanh mênh mông, có chút mơ hồ không rõ".
    Giao chung đỏ đậm; "ngưu" nên thay sừng giữa bằng đôi sừng trâu cong lên (theo tên); ánh sáng xanh là khói xanh mờ ôm thân."""
    s = d.giao_('#5E1A14', MUC='#8E2A20', MUC2='#6E1E16', MUC3='#4A120C', BUNG='#E8C29A', VAN='#B8765A', LUC='#F2C23A')
    s = re.sub(r'<path d="' + SUNG_GIUA + r'[^>]*/>', '', s)
    s = re.sub(r'<path d="M-13 356Q0 364 13 356[^>]*/>', '', s)
    y = ngoai_dau(330)
    sung = p('M18,6 C30,-10 52,-16 70,-16 C86,-18 96,-30 98,-48 C110,-32 108,-6 92,6 C76,16 50,14 30,20Z', '#E9DCC0', 3.6) + n_('M78,-6 C86,-10 92,-16 95,-26 M60,0 C66,-2 72,-4 76,-8', 2.6, '#B9A886')
    s = s.replace(f'<g transform="{DAU_GIAO}">', G.dat(0, y + 8, 1, sung + G.lat(sung)) + f'<g transform="{DAU_GIAO}">', 1)
    return G.dat(-17, 0, .92, d.aura_khoi(s, d.CUM_GIAO, d.DAI_GIAO, '#46C08A', 1.2) + s)


def luc_giao():
    """1160: "bốn yêu thú dài mấy trượng cũng đồng dạng xanh biếc"; thân giao long, tinh hồn Thâm hải Tinh mãng. Giao chung xanh biếc, bụng trắng lục, mắt vàng (tự chọn); không vẽ xe, dây cương."""
    return d.giao_('#1E6A4C', MUC='#2E9A6E', MUC2='#227A54', MUC3='#165238', BUNG='#DCF2E0', VAN='#7FBF96', LUC='#F2D04A')


def giao_bac():
    """2380: "một con Giao Long màu bạc"; "vảy bạc trên cơ thể"; hình thật của Nhân Diện Giao. Giao chung bạc xám, bụng trắng, mắt vàng (tự chọn).
    Vẽ lúc lành lặn: không vẽ chỗ mất đuôi, mất chân trước, mắt chảy máu, ngân hà (thần thông)."""
    s = d.giao_('#7E8A98', MUC='#B9C3CF', MUC2='#8E9AA8', MUC3='#6E7A88', BUNG='#F2F5F8', VAN='#A6B0BC', LUC='#F2C23A')
    return s.replace('#666D7E', '#E6EBF0').replace('#A6ABBE', '#9AA6B4')


def giao_ngu_trao():
    """2429: "một con Giao Long Ngũ Trảo lăng không hiện ra" rồi hóa nữ tử áo xanh, "trên đầu có một chiếc sừng ngắn" (Điền Phi Nhi, Chân Long tộc).
    Giao chung thân xanh lam theo màu áo, sừng giữa ngắn lại theo sừng ngắn của dạng người. Không chân như mọi con giao (tiền lệ Mặc Giao), dù tên có "ngũ trảo"."""
    s = d.giao_('#2C5E8E', MUC='#4A86C2', MUC2='#356AA0', MUC3='#244C76', BUNG='#E8F0F6', VAN='#9AB8D4', LUC='#F2C23A')
    s = s.replace('#666D7E', '#EDE3C6').replace('#A6ABBE', '#B9AC86')
    # sừng ngắn: co sừng giữa về gốc (gốc ở y 446 trong đầu)
    return re.sub(r'(<path d="' + SUNG_GIUA + r'[^>]*/>)', r'<g transform="translate(0,446) scale(1,.55) translate(0,-446)">\1</g>', s).replace('<path d="M-9 306Q0 313 9 306', '<path opacity="0" d="M-9 306Q0 313 9 306')


# ---------- ảnh gộp ----------
def chan_long_thien_phuong():
    """2389: chỉ nhắc "Thượng Cổ Chân Linh như Chân Long, Thiên Phượng" làm ví dụ. Gộp hai hình đã duyệt (dot1.chan_long, dot1.thien_phuong), mỗi con nhỏ lại."""
    return G.dat(-112, -30, .5, D1.chan_long()) + G.dat(108, 0, .54, D1.thien_phuong())


# ---------- trùng ----------
def hoa_long_trung():
    """446-447: Bặc Tự bỏ số tiền lớn mua "một con Hỏa Long trùng" để vượt Dung Nham lộ đoạt Hư Thiên đỉnh; không tả hình.
    Theo tên: trùng (khung 24 tằm) màu đỏ lửa, đốm cam, đầu có đôi sừng rồng nhỏ và râu rồng ngắn. Không thêm lửa vì truyện không tả."""
    s = K.tam(K.M('#E0482A', '#F28A5A', '#9A2414', v='#FFA23A', mat='#FFD23A'))
    s = G.bo(s, 'M22-50C24-66')      # bỏ đôi râu tằm, thay bằng sừng rồng
    # đôi sừng rồng nhỏ mọc trên đỉnh đầu (đầu trong nhóm translate(-62,-186)), vẽ sau đầu cùng để sừng nằm trên
    sung = p('M-7,4 C-9,-12 -4,-30 8,-46 C10,-36 14,-32 21,-32 C16,-25 13,-15 10,2Z', '#F6D27A', 3.2) + n_('M-1,-14 L10,-19', 2.4, '#C89A3A')
    return s + G.dat(-62, -186, 1, G.dat(-24, -50, 1, G.lat(sung), -12) + G.dat(24, -50, 1, sung, 12))


def thien_long_thu():
    """2260: chỉ nhắc "chân linh thời thượng cổ ... Hắc Giáp Thiên Long Thù" (huyết thống của Hắc Lân). Theo tên: nhện (khung 15) giáp đen.
    Thân xám đen có tấm giáp ghép, chân xám đen, mắt đỏ; "Thiên Long" nên thêm đôi sừng rồng vàng nhỏ trên đầu (tự chọn). Bỏ sợi tơ treo của khung."""
    s = G.to(G.doc('15'), {'#FAFAF8': '#4A505C', '#DEE0E3': '#2E323A', '#C3C7CC': '#2E323A', '#35B377': '#E8402E', '#FFF6E4': '#E6E0D2'})
    s = G.bo(s, 'M0,-335 L0,-190')
    giap = n_('M-80,-176 Q0,-150 80,-176 M-76,-134 Q0,-110 76,-134 M0,-236 L0,-86', 3, '#22252B') + ''.join(e(x, y, 4, 4, '#8A93A3', 0) for x, y in ((-40, -196), (40, -196), (-42, -152), (42, -152)))
    s = G.sau(s, 'cy="-160" rx="80"', G.cat('thu-giap', 'M-80,-160 A80,76 0 1 0 80,-160 A80,76 0 1 0 -80,-160Z', giap))
    sung = p('M-4,0 C-6,-14 0,-28 12,-38 C12,-28 16,-24 22,-24 C16,-18 12,-10 10,0Z', '#E8C24A', 3.2)
    return s.replace('<path d="M-70,-90', G.dat(30, -142, 1, sung, 10) + G.lat(G.dat(30, -142, 1, sung, 10)) + '<path d="M-70,-90', 1)


# ---------- thú bốn chân khung 01 mang đầu rồng ----------
def nhom(s, i):
    """Chuỗi nhóm <g> mở tại vị trí i, tới thẻ đóng tương ứng."""
    k = 0
    for m in re.finditer(r'<g\b|</g>', s[i:]):
        k += 1 if m.group() == '<g' else -1
        if k == 0:
            return s[i:i + m.end()]


def dau_rong(mau, mong='#93A1B5'):
    """Đầu rồng của hình mẫu d.rong() (mặt má vuốt nhọn, mắt nhỏ, mày lửa, sừng, bờm, râu), tâm mặt ở (0,0), cỡ như đầu khung 01."""
    s = d.rong(mau, mong)
    return f'<g transform="scale(.7)">{nhom(s, s.index("<g transform=\"translate(0,-205) rotate(0) scale(0.42)\">"))}</g>'


def tach01(mau):
    """Khung 01 tách (thân không đầu, đầu); cả hai trong toạ độ nhóm thân translate(-30,0); thân chưa đóng nhóm."""
    s = G.to(G.doc('01'), mau)
    s = G.bo(s, 'M101,-37', 'M-28,-100')      # như lân: chân sau khuất lùi sang trái, hở một khoảng nhỏ; bỏ túm lông ngực (râu, bờm đầu rồng che)
    s = re.sub(r'<path d="M90,-92[^>]*/>', lambda m: G.dat(-20, 0, 1, m[0]), s, count=1)
    i = s.index(d.DAU01)
    return s[:i], s[i:-4]


def mong_guoc(f='#3A3E48'):
    """Móng guốc bốn chân như lân (toạ độ nhóm thân)."""
    return ''.join(G.p(f'M{x - w},{y - 14} L{x + w},{y - 14} C{x + w + 4},{y - 6} {x + w + 2},{y} {x + w - 5},{y} L{x - w + 5},{y} C{x - w - 2},{y} {x - w - 4},{y - 6} {x - w},{y - 14}Z', f, 3.2)
                   for x, y, w in ((-41.5, 0, 19), (41.5, 0, 19), (131.5, -18, 16), (86.5, -28, 15)))


CHOP_DUOI = 'M133,-232 C122,-246 124,-264 140,-286 C142,-274 148,-270 154,-272 C152,-264 158,-258 164,-256 C160,-240 152,-228 142,-226Z'
BOM_CO = 'M-52,-150 C-60,-120 -56,-96 -40,-80 L40,-80 C56,-96 60,-120 52,-150Z'


def thu_dau_rong(than, dau, ma, *, vay=None, guoc=True, chop=None, them=''):
    """Thân khung 01 + đầu rồng (dau_rong) đặt đúng tâm đầu khung (0,-167). vay: màu vảy cá trên thân; chop: màu chỏm lông chóp đuôi."""
    s = than
    if vay:
        s = d.vay_than(f'vay-{ma}', s, vay)
    s += (mong_guoc() if guoc else '') + (G.p(CHOP_DUOI, chop) if chop else '') + them + G.dat(0, -172, 1.3, dau) + '</g>'
    return s


MA_RONG = lambda than, toi, sang, bom, sung, mat, ngoc: {'#4F7DAE': than, '#3E6893': toi, '#EFE3C2': sung, '#F0E3BC': sang, '#CBB98A': toi, '#E2B24A': bom, '#F2D27A': ngoc, '#F0C24A': mat}


def long_ma_thu():
    """739: "Một đầu sinh long giác, thân phi giáp lân, bạch quang lập lòe, là loại long mã thú hiếm thấy". Thân ngựa (khung 01, móng guốc) + đầu rồng mẫu, vảy giáp phủ thân, quầng bạch quang ôm dáng.
    Màu thân trắng bạc, bờm xám lam, mắt vàng tự chọn (truyện chỉ tả ánh sáng trắng)."""
    than, _ = tach01({'#F0B72F': '#E6EAF0', '#B9822A': '#B9C3D0', '#FFE08A': '#F6F8FB'})
    dau = dau_rong(MA_RONG('#E6EAF0', '#B9C3D0', '#F6F8FB', '#9DB2CC', '#F2E6C4', '#F2C23A', '#BFE3F6'), '#8A96A6')
    s = thu_dau_rong(than, dau, 'lmt', vay='#9AA8BA', chop='#9DB2CC')
    return d.T(d.quang(s, '#FFFFFF', ((40, .3), (22, .5))) + s)


def nanh_ma(thuan=True):
    """2430: kéo Phi Xa "là bốn đầu quái thú, từ thân sinh ra bốn vó, trên đầu mọc ra Long Giác, toàn thân là Lân Phiến màu đỏ thẫm, phảng phất như là bị một tầng hỏa diễm bao phủ lập lòe bên ngoài, đúng là bộ dáng nửa ngựa nửa rồng"; khi thúc thì "trong miệng mọc ra vài cái răng nanh thô to, hai mắt cũng thoáng cái biến thành màu vàng ròng".
    Thân khung 01, móng guốc, vảy đỏ thẫm, đầu rồng mẫu bờm đỏ cam; lửa mờ bao ngoài; răng nanh to, mắt vàng ròng (dạng khi thúc, để nhận ra tên Nanh Mã)."""
    than, _ = tach01({'#F0B72F': '#A82A22', '#B9822A': '#7A1C16', '#FFE08A': '#E07A4A'})
    dau = dau_rong(MA_RONG('#A82A22', '#7A1C16', '#E8A07A', '#E0562A', '#F2D69A', '#FFC21A', '#FFB02E'), '#5A2A1E')
    nanh = ''.join(G.p(f'M{x},-128 L{x + 3 * h},-104 L{x + 9 * h},-127Z', '#FFFFFF', 2.6) for x, h in ((10, 1), (-10, -1)))
    s = thu_dau_rong(than, dau, 'nm', vay='#5E140F', chop='#E0562A', them='')
    s = s[:-4] + nanh + '</g>'
    lua = ((-30, -258, 1, 0), (-78, -246, .85, -16), (18, -246, .85, 16), (-112, -196, .7, -34), (52, -196, .7, 30), (66, -150, .75, 8), (104, -168, .75, 10), (138, -170, .7, 16),
           (112, -282, .8, 6), (-112, -122, .6, -40), (150, -120, .6, 30))
    return d.T(d.aura_lua(s, lua) + s)


def long_ma():
    """2430: Hàn Lập "từng chứng kiến một ít gọi là Long Mã", kém thần tuấn hơn Nanh Mã; Nanh Mã ra ngoài Long Đảo thì huyết mạch nhạt dần, "so với Long Mã ở các địa phương khác cũng chẳng khác nhau là mấy".
    Không tả riêng: cùng dáng Nanh Mã (thân ngựa, móng guốc, đầu rồng, vảy) nhưng kém thuần: thân nâu đỏ sẫm, bờm nâu, không lửa, không nanh to (tự chọn)."""
    than, _ = tach01({'#F0B72F': '#8E5A3A', '#B9822A': '#64402A', '#FFE08A': '#D8B48A'})
    dau = dau_rong(MA_RONG('#8E5A3A', '#64402A', '#E0C49E', '#5A3A26', '#E6D4AE', '#F0C24A', '#D8A04A'), '#4A3020')
    return d.T(thu_dau_rong(than, dau, 'lm', vay='#64402A', chop='#5A3A26'))


def hac_nghe():
    """2407: "Bốn con thú này giống hệt nhau, thân chúng dài vài chục trượng, đầu rồng mình sư", "vươn cổ gầm vang như hổ"; Hắc = đen. 2411-2416 hóa thanh niên giáp đen, phun cầu lửa đen.
    Thân sư tử khung 01 (vuốt, đuôi có chỏm lông) + đầu rồng mẫu; bờm sư phủ cổ nối với bờm rồng; xám đen để nét không chìm, mắt vàng tự chọn. Dùng chung cho Hắc Nghê và Hắc Nghê Thú (cùng loài, cùng bốn con)."""
    than, _ = tach01({'#F0B72F': '#5A5F6B', '#B9822A': '#41454E', '#FFE08A': '#8A8F9A'})
    dau = dau_rong(MA_RONG('#5A5F6B', '#41454E', '#9A9EA8', '#3A3D46', '#D8D0BC', '#F2B42A', '#E04A3A'), '#C8C0AC')
    s = thu_dau_rong(than, dau, 'hn', guoc=False, chop='#3A3D46')
    return d.T(s, 1.08)


def thu_liet():
    """1136: "Thử Liệt hung thú ba mắt ... sinh ra có ba đầu, năm đuôi, đầu ở giữa chỉ có một con mắt, chính là Phá Diệt Pháp Mục"; tử địch trời sinh của chân long, ở Linh Giới.
    Thân thú khung 01, ba cổ mọc từ ngực, năm đuôi xòe từ hông. Đầu giữa một mắt to giữa mặt (vẽ đang mở để nhận ra); hai đầu bên hai mắt. Màu xám tím, mắt đỏ tự chọn."""
    mau = {'#F0B72F': '#6E5C80', '#B9822A': '#4E405E', '#FFE08A': '#B8A8C8', '#D3DBE6': '#F05A3A'}
    than, dau = tach01(mau)
    dau = dau.replace(d.DAU01, '<g transform="translate(0,167)">', 1)      # tâm đầu về (0,0)
    mot_mat = e(0, -164, 17, 20, '#FFD23A', 3.4) + e(0, -164, 4, 15, '#2A2E33', 0) + e(-4, -171, 3.6, 4.4, '#fff', 0) + G.p('M-26,-192 C-14,-198 14,-198 26,-192', 'none', 4.6)
    giua = G.bo(dau, 'cx="36" cy="-164"', 'cx="32.6" cy="-169"', 'M20,-184')
    giua = giua[:-4] + mot_mat + '</g>'      # mắt giữa nằm trong nhóm đầu
    # năm đuôi mảnh xòe từ hông (đuôi khung giữ làm đuôi thứ ba)
    duoi = ''.join(d.ong(f'M112,-150 C{112 + a},{-190 - b} {120 + a * 1.4},{-230 - b} {128 + a * 1.6},{-262 - b * 1.1}', 9, '#6E5C80') for a, b in ((-40, -6), (-18, 8), (22, 4), (44, -14)))
    co = ''.join(d.ong(f'M{x * .2:.0f},-110 Q{x * .7:.0f},-130 {x},{y + 20}', 30, '#6E5C80') for x, y in ((-84, -170), (84, -170)))
    s = than[:than.index('<path d="M-40,-128')] + duoi + than[than.index('<path d="M-40,-128'):]
    s += co + G.dat(-84, -170, .66, dau, -18) + G.dat(84, -170, .66, dau, 18) + G.dat(0, -190, .86, giua) + '</g>'
    return d.T(s, .96)


def cu_kinh():
    """1492: "hình thể của nó giống cá voi ... thân hình cùng cái đuôi đều giống như cự kình bình thường, cái khác duy nhất là trên đầu Hải thú này có rất nhiều vảy, phía trên đầu lại có một cái sừng màu vàng cùng một đôi xúc tua thật dài, dĩ nhiên có bảy tám phần giống như đầu rồng"; "một đôi mắt quái dị".
    Khung 25 cá màu cá voi xám lam (tự chọn), bỏ vây lưng trên đầu; vảy chồng phủ nửa trên đầu, sừng vàng giữa đỉnh đầu, đôi xúc tua dài như râu rồng mọc hai bên miệng."""
    s = K.ca(K.M('#5E7F96', '#DDE6EA', '#3E5A70', mat='#D8E84A'))
    s = G.bo(s, 'M-66-228C-50-282', 'M-24-240C-14-264')
    T = re.search(r'd="(M[^"]*C-128-56-166-96-166-148[^"]*)"', s)[1]
    v = ''.join(f'M{x - 11},{y} Q{x},{y + 12} {x + 11},{y} ' for i, y in enumerate(range(-238, -176, 13)) for x in range(-160 + (11 if i % 2 else 0), 10, 22))
    vay = G.cat('kinh-vay', T, G.n_(v, 2.6, '#3E5A70'))
    i = s.index('<path d="M8-134C42-140')
    s = s[:i] + vay + s[i:]
    sung = p('M-12,0 C-10,-24 -4,-44 0,-62 C4,-44 10,-24 12,0Z', '#F2C23A', 3.4) + n_('M-8,-16 Q0,-12 8,-16 M-5,-32 Q0,-29 5,-32', 2.4, '#C08A1E')
    xa = thuon((-50, -232), [(-40, -286, 6, -312, 60, -302), (96, -296, 108, -266, 90, -262), (78, -260, 78, -274, 88, -274)], 9, '#8FB0C6', 3)
    gan = thuon((-104, -228), [(-108, -296, -52, -340, 26, -334), (72, -330, 90, -300, 70, -292), (56, -288, 56, -304, 68, -304)], 10, '#8FB0C6', 3)
    return G.dat(14, 0, .98, xa + gan + s + G.dat(-80, -236, 1, sung))      # gốc xúc tua khuất sau đỉnh đầu


def di_thu_dau_ca():
    """1699: dưới kén có mười hai dị thú khổng lồ khô quắt: "có con có hai đầu, sáu mắt, bốn cánh, ba trảo, thậm chí trong đó còn có một con đầu cá mình giao long, toàn thân kim quang chói mắt thế nhưng lại có tới chín cái đuôi mảnh khảnh, bộ dáng xinh đẹp cực kỳ".
    Hình đại diện: con đầu cá mình giao long (con duy nhất tả đủ). Thân giao cuộn màu vàng kim có quầng kim quang; đầu giao bỏ sừng, thêm vây lưng cá trên đỉnh, miệng cá chu, mang cá; chín đuôi mảnh xòe từ chót đuôi. Vẽ lúc còn sống, không vẽ khô quắt."""
    s = d.giao_('#B8860F', MUC='#F0BE3A', MUC2='#D09A1E', MUC3='#9A6E10', BUNG='#FFF0B8', VAN='#D8A848', LUC='#3A9AD8')
    s = re.sub(r'<path d="' + SUNG_GIUA + r'[^>]*/>', '', s)
    s = re.sub(r'<path d="M-13 356Q0 364 13 356[^>]*/>', '', s)
    y = ngoai_dau(300)
    vay_ca = p('M-34,8 C-30,-22 -10,-44 18,-52 C12,-36 18,-20 30,-10 C24,0 12,8 -4,10Z', '#D09A1E', 3.4) + n_('M-16,0 C-12,-16 0,-30 12,-38 M4,2 C8,-8 14,-16 20,-20', 2.4, '#9A6E10')
    s = s.replace(f'<g transform="{DAU_GIAO}">', G.dat(0, y + 4, 1, vay_ca) + f'<g transform="{DAU_GIAO}">', 1)
    # miệng cá chu và mang cá (toạ độ khung 10), đè lên miệng giao
    mieng = G.dat(0, ngoai_dau(600), 1, p('M-14,-4 C-14,-12 14,-12 14,-4 C14,6 -14,6 -14,-4Z', '#F2A08A', 3) + n_('M-10,-3 L10,-3', 2.4))
    mang = n_('M-56,-232 C-64,-218 -64,-204 -56,-192 M56,-232 C64,-218 64,-204 56,-192', 3, '#9A6E10')
    s = re.sub(r'(</g></g>)$', lambda m: m[1], s) + mieng + mang
    import math
    duoi = ''
    for k in range(9):      # chín đuôi mảnh xòe quạt từ chót đuôi, cong nhẹ, ngọn thuôn
        a = math.radians(-150 + k * 18)
        L = 96 + (14 if k % 2 else 0)
        x1, y1 = 182 + L * math.cos(a), -126 + L * math.sin(a)
        b_ = a - .5
        duoi += thuon((182, -126), [(182 + L * .4 * math.cos(a), -126 + L * .4 * math.sin(a), 182 + L * .8 * math.cos(b_), -126 + L * .8 * math.sin(b_), x1, y1)], 15, '#F6CC52', 2.6, .3)
    for moc in ('M19 605L27 630L38 600Z', 'M-46 594Q0 626 46 594', 'M134 378C160', 'M211 357C190'):
        s = re.sub(r'<path d="' + re.escape(moc) + r'[^>]*/>', '', s)
    return G.dat(-17, 0, .9, d.quang(duoi + s, '#FFD84A', ((34, .18), (18, .3))) + duoi + s)


DS = [('Hỏa Long trùng', hoa_long_trung), ('thổ long', tho_long), ('long mã thú', long_ma_thu), ('ngưu giao long', ngu_giao), ('Thử Liệt thú', thu_liet),
      ('Lục Giao (kéo xe)', luc_giao), ('hải long thú', hai_long), ('cự kình hải thú', cu_kinh), ('dị thú đầu cá', di_thu_dau_ca), ('Hắc Giáp Thiên Long Thù', thien_long_thu),
      ('Nghiệt Long', nghiet_long), ('Giao Long màu bạc', giao_bac), ('Chân Long, Thiên Phượng', chan_long_thien_phuong), ('Hắc Nghê', hac_nghe),
      ('Giao Long Ngũ Trảo', giao_ngu_trao), ('Nanh Mã', nanh_ma), ('Long Mã', long_ma)]
LO = {'4-01': DS}

if __name__ == '__main__':
    if sys.argv[1:2] == ['soi']:
        G.soi(sys.argv[2], LO[sys.argv[3]], [int(x) for x in sys.argv[4:]] or None)
    else:
        for k in sys.argv[1:] or LO:
            G.bang(t.D, f'dot4-{k}', LO[k], 5)
