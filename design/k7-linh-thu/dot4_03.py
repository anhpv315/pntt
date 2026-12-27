"""Lô 4-03 linh thú đợt 4. Số trong docstring là seq chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-03.md."""
import re

import dot1 as D1
import dot2 as d
import ghep as G
import khung as K
import ve_lua_chon as t
from dot4 import DAU_RAN, aura_ngon, canh_thit, chen_sau_duoi, e, gan_canh, n_, p, ran_mau, tach_ran

BONG = r'<ellipse[^>]*fill="#808080"[^>]*/>'


def bo_bong(s):
    return re.sub(BONG, '', s)


def nhoe(ma, x, mo, do=5):
    """Lớp mờ, mép nhòe (khói, hơi, sương)."""
    return f'<filter id="{ma}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{do}"/></filter><g filter="url(#{ma})" opacity="{mo}">{x}</g>'


def bang_giap_mang():
    """860: "thanh phong ngưu cùng băng giáp mãng ... man hoang dị chủng", thất cấp đỉnh bậc; DB: cự mãng trắng. "Băng giáp": mỗi đốm thoi thành một phiến giáp băng sáu cạnh xanh nhạt."""
    s = ran_mau('#EEF3F7', '#FFFFFF', '#9DB6CA', '#4FA8DC', v='#B9D8EC')
    phien = lambda x, y: p(f'M{x - 17},{y} L{x - 9},{y - 13} L{x + 9},{y - 13} L{x + 17},{y} L{x + 9},{y + 13} L{x - 9},{y + 13}Z', '#BFE0F2', 2.8) + n_(f'M{x - 8},{y - 6} L{x + 5},{y - 6}', 2.4, '#FFFFFF')
    return d.thoi(s, '#B9D8EC', phien)


def lam_giao():
    """928, 930: ác giao bát cấp màu lam. Giao chung xanh lam đậm, bụng xanh nhạt, mắt vàng (tự chọn)."""
    return d.giao_('#1F4E86', MUC='#3672B8', MUC2='#285C98', MUC3='#1B4270', BUNG='#D6E8F6', VAN='#8FB4D6', LUC='#F2C23A')


def ac_giao():
    """928: đàn ác giao thất cấp gần Lâm Giang phủ, "giảo hoạt", ẩn ở hải đảo; không tả màu. Giao chung xám rêu biển, mắt đỏ (tự chọn)."""
    return d.giao_('#37453F', MUC='#5F7268', MUC2='#4A5B53', MUC3='#33413B', BUNG='#D9DECB', VAN='#9DA894', LUC='#E2503A')


def hoang_mang():
    """947: hoàng mãng dài mấy trượng, "da bên ngoài bóng loáng", "há miệng đỏ lòm như chậu máu", "cự vĩ cứng rắn như roi thép". Mãng vàng đất trơn không đốm, há miệng đỏ."""
    s = ran_mau('#DDA63A', '#F8E6B4', '#A8761E', '#8FC63A', v='#C08C28', thoi=False)
    s = G.bo(s, 'M-46 44Q0', 'M0 56V82')
    mieng = p('M-36,34 C-16,28 16,28 36,34 C34,56 18,66 0,66 C-18,66 -34,56 -36,34Z', '#B3202A', 3.4) + p('M-26,33 L-20,48 L-14,31Z M14,31 L20,48 L26,33Z', '#FFFFFF', 2) + n_('M0,52 V80 M0,79 L-8,91 M0,79 L8,91', 4.2, '#E0606A')
    bong_ = n_('M-108,-52 C-80,-42 -40,-36 0,-35 M-72,-104 C-48,-98 -24,-95 0,-94', 4, '#F2CE7A')      # vệt sáng của da bóng
    t_, dau = tach_ran(s)
    return t_ + bong_ + dau + G.dat(0, -252, 1, mieng)


def o_anh_xa():
    """975: "ám ảnh phún sa của con Ô ảnh xà", yêu xà trốn được vào trong bóng. Rắn đen tím, nửa dưới tan vào vũng bóng tối trên đất (thay bóng đất), mắt trắng lạnh (tự chọn)."""
    s = bo_bong(d.thoi(K.ran(K.M('#2C2836', '#454055', '#1B1824', v='#2C2836', mat='#E8E4F6', vien='#0F0D16')), '#2C2836', lambda x, y: ''))
    vung = e(0, -6, 176, 22, '#17141F', 0)
    phu = 'M-172,-2 C-150,-40 -110,-22 -70,-30 C-30,-16 20,-38 60,-24 C100,-34 140,-20 184,-6 C160,18 -150,18 -172,-2Z'
    return nhoe('oax-1', vung, .75, 7) + s + nhoe('oax-2', G.p(phu, '#17141F', 0), .85, 6)


def quai_xa_bon_chan():
    """976: "một con quái xà bốn chân ... toàn thân đầy lân phiến thô dày, trên lưng có một đôi nhục sí (cánh bằng thịt), có vẻ da dày thịt béo". Thân rắn mập nằm ngang tự dựng (khung 14 ra cá sấu), đầu rắn khung 09, bốn chân ngắn; màu vàng đất (tự chọn)."""
    F, B, DM = '#B08A52', '#EBD9AE', '#7A5A34'
    b = K.But('qxb', '#22262C', K.NET)
    c = K.cong([(-66, -168, 32), (-62, -120, 40), (-26, -80, 50), (46, -72, 50), (112, -66, 38), (164, -60, 24), (196, -88, 13), (190, -130, 1)])
    than = t.dai(c, 1, -1)
    vc = lambda x: f'M{x - 17},-58 C{x - 22},-34 {x - 20},-22 {x - 24},-12 C{x - 32},-4 {x - 26},4 {x - 14},4 L{x + 16},4 C{x + 24},4 {x + 24},-8 {x + 18},-14 C{x + 17},-28 {x + 20},-40 {x + 19},-58'
    chan = lambda x, f: b.p(vc(x) + f' Q{x},-76 {x - 17},-58Z', f, 0) + b.n_(vc(x)) + b.n_(f'M{x - 14},4 V-4 M{x - 2},4 V-4', 2.6)      # mặt trên chân để hở nét cho liền thân
    vay = ''.join(b.n_(f'M{x - 13},{y - 6} Q{x - 12},{y + 11} {x},{y + 13} Q{x + 12},{y + 11} {x + 13},{y - 6}', 3, DM) for i, y in enumerate(range(-150, -50, 20)) for x in range(-110 + (13 if i % 2 else 0), 180, 26))
    bung = 'M-120,-64 C-84,-40 -20,-44 40,-42 C90,-40 140,-44 196,-74 L196,0 L-120,0Z'
    s = b.p(than, F) + G.cat('qxb-than', than, vay + G.p(bung, B, 0), 3.6)
    cx = canh_thit('#D08A74', '#A8604E')
    xa, gan = G.dat(-2 - 57 * .95, -112 + 124 * .95, .95, cx), G.dat(44 - 57 * .95, -98 + 124 * .95, .95, cx)      # user 2026-12-27: hai cánh cùng chiều
    dau = tach_ran(ran_mau(F, B, DM, '#E2503A'))[1]
    k = .8
    return '<ellipse cx="20" cy="2" rx="150" ry="13" fill="#808080" opacity=".28"/>' + chan(-20, DM) + chan(100, DM) + xa + s + chan(-52, F) + chan(66, F) + gan + G.dat(-66, -200 + 252 * k, k, dau)


def bang_nanh():
    """1043: "bộ dáng cùng những Tuyết Hống thú ... cực kỳ giống nhau, nhưng là da lông ngân quang rực rỡ, hình thể chừng gấp đôi". Dùng tuyet_hong() đổi lông bạc, thêm nanh băng theo tên, cỡ lớn hơn."""
    s = G.to(d.tuyet_hong(), {'#F2F6FA': '#C9D0DA', '#B5C8DC': '#8D97A6', '#C9DCEE': '#E4E9F0', '#8FB0CC': '#A3AEBD', '#FFFFFF': '#F4F6FA', '#46607A': '#4A5260'})
    return G.dat(0, 0, 1.08, s)


def yeu_vat_bang():
    """1076: con vật vượt quá mười trượng, "trắng nõn, cả thân hình được bao phủ một tầng Bạch mông hàn diễm", trên không trung; "băng phong lợi trảo từ cánh". Không tả loài: thân giao trắng (tự chọn), cánh có vuốt, ngọn hàn diễm trắng phía sau, lơ lửng."""
    s = bo_bong(d.giao_('#B9CBDA', MUC='#F6F9FC', MUC2='#DCE7F0', MUC3='#BCCDDC', BUNG='#FFFFFF', VAN='#C4D3E0', LUC='#4FA8DC'))
    co = t.dai(t.cong([(34, -70, 40), (40, -120, 40), (16, -168, 37), (0, -214, 34)]), 1, -1)
    i = s.index(f'<path d="{co}"')
    s = s[:i] + gan_canh(d.mot_canh('#8FB4D2', '#CFE4F4'), 1.24, (44, -128), (22, -128)) + s[i:]
    s = s.replace('#666D7E', '#A9CFE8').replace('#A6ABBE', '#FFFFFF')      # sừng băng
    return G.dat(-6, -26, .82, aura_ngon('yvb', 4, 0, 1.55, 1.02, '#8FCBEA', '#EAF7FF') + s)


def doc_giac_khau():
    """1148: "giống như một con giun thật lớn", vàng sẫm; "nửa người trên có vô số khối thịt lớn nhỏ không đồng nhất"; trên đầu "một cái sừng lớn màu vàng, tỏa ra ánh sáng dị thường". Khung 24 bỏ chân, râu; đốt có ngấn."""
    m = K.M('#B88A34', '#D2A850', '#8E6620', v='#B88A34', mat='#3A3024')
    s = K.tam(m)
    s = G.bo(s, 'M132-18V0', 'M96-18V0', 'M52-18V0', 'M8-18V0', 'M-84-92L', 'M-94-126L', 'M22-50C24-66')
    u = ''.join(e(x, y, r, r * .9, '#D9A08A', 2.8) + n_(f'M{x - r * .4:.1f},{y - r * .4:.1f} q{r * .3:.1f},{-r * .3:.1f} {r * .7:.1f},{-r * .1:.1f}', 2, '#F0C8B6')
                for x, y, r in ((-24, -146, 12), (-86, -112, 9), (-56, -106, 13), (-20, -112, 8), (-72, -74, 11), (-34, -72, 14), (0, -78, 9), (-6, -44, 11), (-52, -46, 8), (26, -56, 8)))
    sung = p('M-15,2 C-16,-26 -8,-56 6,-84 C12,-56 18,-26 15,2 Q0,10 -15,2Z', '#F6C832', 3.4) + n_('M-12,-14 Q0,-8 13,-15 M-9,-32 Q1,-27 12,-33 M-5,-50 Q2,-46 9,-51', 2.4, '#C08A1E')
    i = s.rindex('<g transform="translate(-62,-186)')
    return s[:i] + u + s[i:] + G.dat(-62, -236, 1, nhoe('dgk', e(2, -34, 26, 46, '#FFE27A', 0), .7, 8) + sung)


def song_thu_mang():
    """1160: "quái mãng hai đầu đen thui ... dài xấp xỉ ba trượng, nhưng hai cái đầu hình tam giác không ngừng phun ra lục khí". Hai cổ tách từ cùng thân, đầu tam giác, lục khí mờ phả xuống từ hai miệng."""
    F, V = '#30333C', '#6A7080'
    s = d.thoi(K.ran(K.M(F, '#555B68', '#1D1F26', v='#474C58', mat='#7CDB4A', vien='#14161B')), '#474C58', lambda x, y: n_(f'M{x - 9},{y - 5} L{x},{y + 5} L{x + 9},{y - 5}', 3, '#5E6474'))
    than, _ = tach_ran(s)
    i, j = than.index('<path', than.index('<path') + 1), than.index('<path d="M-84-122')
    b = K.But('stm', '#14161B', K.NET)

    def co(q):
        c = K.cong([(10 + q * 14, -80, 34), (10 + q * 34, -130, 33), (10 + q * 62, -176, 30), (10 + q * 80, -214, 27)])
        ngan = ''.join(b.n_(f'M{x - r * .56:.0f} {y:.0f}Q{x:.0f} {y + 8:.0f} {x + r * .56:.0f} {y:.0f}', 2.8, '#1D1F26') for x, y, r, _ in K.deu(c, .5)[2:])
        return b.p(t.dai(c, 1, -1), F) + b.p(t.dai(c, .58, -.58), '#555B68', 0) + ngan
    # đầu tam giác: hai hàm bạnh rộng, thuôn về mõm phía dưới
    dau = b.p('M0,-58 C36,-62 74,-52 92,-22 C98,-8 84,8 66,22 C46,42 26,68 0,70 C-26,68 -46,42 -66,22 C-84,8 -98,-8 -92,-22 C-74,-52 -36,-62 0,-58Z', F)
    dau += K.mat(b, '#7CDB4A', .96, 0, -4) + K.doi(b.e(7, 34, 2.6, 3.2, '#0B0C10', 0)) + b.n_('M-24 50Q0 62 24 50', 3.2, V)
    khi = 'M-8,0 C-20,24 -34,44 -30,70 C-14,86 18,84 30,68 C32,42 18,22 8,0Z'
    dat2 = lambda q: G.dat(10 + q * 84, -240, .76, dau) + G.dat(10 + q * 84, -196, 1, nhoe(f'stm-{q + 1}', G.p(khi, '#7ED25A', 0), .62, 5))
    return than[:i] + co(-1) + co(1) + than[j:] + dat2(-1) + dat2(1)


def thai_duong_hoa():
    """1191: "một con ngựa nhỏ toàn thân trắng noãn, chỉ cao khoảng vài tấc, trên lưng có một đôi tiểu sí ngân quang bao phủ"; linh hỏa. Dáng ngựa am_chi_ma, bờm bạc; đôi cánh nhỏ mọc giữa lưng, quầng bạc quanh cánh."""
    s = bo_bong(D1.am_chi_ma()).replace('#BFE0D2', '#D5DCE6').replace('#D5E3DC', '#E2E6EE').replace('#2FB08C', '#E8A02E').replace('#8FA9A0', '#A3ADBB').replace('#F3DDD6', '#EEF1F6')
    lg = 'M0,0 C6,-30 26,-62 62,-82 C66,-70 64,-60 58,-52 C68,-54 74,-52 78,-48 C74,-38 66,-32 56,-28 C64,-28 70,-24 72,-20 C60,-6 32,8 8,12 C0,10 -2,6 0,0Z'
    c = p(lg, '#E9EEF5', 3.4) + n_('M16,-14 C28,-34 40,-50 54,-60 M22,-6 C36,-20 50,-32 64,-40 M24,2 C38,-6 50,-14 60,-20', 2.4, '#A9B6C8')
    q = nhoe('tdh', G.dat(44, -168, 1.24, G.p(lg, '#FFFFFF', 0)) + G.dat(28, -166, 1.2, G.p(lg, '#FFFFFF', 0), -16), .9, 7)
    # user 2026-12-27: đầu và cánh dịch sang trái, cánh to lên (hai cánh cùng cỡ, mọc sau vai)
    dau_ = '<g transform="translate(-56,-222) rotate(0) scale(1)">'
    assert dau_ in s
    s = s.replace(dau_, '<g transform="translate(-80,-222) rotate(0) scale(1)">')
    i = s.index('<path', s.index('<path') + 1)
    s = s[:i] + G.dat(78, -166, 1.75, c, -20) + s[i:]
    q = nhoe('tdh', G.dat(-12, -164, 1.86, G.p(lg, '#FFFFFF', 0), -20) + G.dat(14, -150, 1.86, G.p(lg, '#FFFFFF', 0), 6), .9, 7)
    return G.dat(6, -12, .82, q + s + G.dat(14, -146, 1.75, c, 6))


def tat_phong_mang():
    """1200: chỉ có tên ("Tật Phong" = gió mạnh), muốn hóa giao. Mãng xanh lục xám nhạt, đốm thoi thành vệt gió cuộn (tự chọn)."""
    s = ran_mau('#8FB8A4', '#EEF6EE', '#5C8874', '#E8C23A', v='#6E9C86')
    return d.thoi(s, '#6E9C86', lambda x, y: n_(f'M{x - 15},{y + 5} C{x - 6},{y - 9} {x + 10},{y - 11} {x + 12},{y - 1} C{x + 12},{y + 7} {x + 2},{y + 6} {x + 3},{y}', 3, '#5C8874'))


def bich_linh_xa():
    """1200: chỉ có tên (rắn xanh biếc). Rắn xanh ngọc bích, bụng trắng lục, mắt đỏ cam; vảy cung nhỏ (tự chọn) cho khác song vĩ phỉ thúy xà."""
    s = ran_mau('#2F9FB0', '#DDF3F4', '#1C6A78', '#F0703A', v='#1F7A88')
    return d.thoi(s, '#1F7A88', lambda x, y: n_(f'M{x - 20},{y - 6} Q{x - 11},{y + 5} {x - 2},{y - 6} M{x + 2},{y + 5} Q{x + 11},{y + 16} {x + 20},{y + 5}', 3, '#1F7A88'))


DS = [('băng giáp mãng', bang_giap_mang), ('lam giao bát cấp', lam_giao), ('ác giao thất cấp', ac_giao), ('hoàng mãng', hoang_mang), ('Ô ảnh xà', o_anh_xa),
      ('quái xà bốn chân', quai_xa_bon_chan), ('Băng Nanh thú', bang_nanh), ('yêu vật băng hàn', yeu_vat_bang), ('Độc Giác Khâu', doc_giac_khau), ('Song Thủ Quái Mãng', song_thu_mang),
      ('Thái Dương Tinh Hoả', thai_duong_hoa), ('Tật Phong Mãng', tat_phong_mang), ('Bích Linh Xà', bich_linh_xa)]
