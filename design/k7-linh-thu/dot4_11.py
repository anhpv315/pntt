"""Lô 4-11 linh thú đợt 4. Số trong docstring là read_order chương gốc; "tự chọn" là chi tiết truyện không tả. Phiếu thô: phieu4/4-11.md."""
from bo4 import *


def bich_thuy_ngac():
    """197: Bích Thủy ngạc, yêu thú đỉnh cấp ở trong đầm nước. Cá sấu khung 14 xanh biếc, nửa chân dưới nước."""
    s = G.to(G.doc('14'), {'#3F5732': '#1F7A6E', '#66864A': '#3FB09A', '#DCE3B0': '#DDF3E4', '#F0B83A': '#F2D23A'})
    return G.dat(6, -14, 1.16, bo_bong(d.T(s))) + nuoc(-44)


def than_lan_co_quan():
    """261: "một con thằn lằn dài mấy xích" cơ quan khôi lỗi màu vàng Hàn Lập chế. Vàng đồng sỉn, thân ghép tấm, đinh tán, mắt và khớp neon."""
    D = d.DONG
    s = G.to(G.doc('14'), {'#3F5732': D['dam'], '#66864A': D['sang'], '#DCE3B0': D['vien'], '#F0B83A': d.NEON})
    s = G.bo(s, 'M-3.0,-6 C4.8')
    tam = n_('M-20,-92 C-26,-76 -26,-60 -20,-44 M12,-96 C6,-78 6,-60 12,-42 M44,-94 C38,-78 38,-60 44,-44 M94,-74 C90,-64 90,-54 94,-46', 3, D['sam']) + ''.join(e(x, y, 3.4, 3.4, D['vien'], 2) for x, y in ((-6, -78), (-6, -58), (28, -80), (28, -58), (68, -72)))
    s = G.truoc(s, '<path d="M-48,-78', tam)
    return G.dat(4, 0, 1.14, d.T(s + d.cham_neon(-38, -50, 5) + d.cham_neon(52, -50, 5) + d.cham_neon(120, -50, 3.6)))


def huyet_tri_thu():
    """265: Bạch tri thù điên cuồng, "thân thể trong suốt dần dần chuyển hồng, bắn ra hào quang màu đỏ máu", "cái miệng đầy răng nhọn". Dáng bach_tri đã vẽ, đổi đỏ máu trong, quầng đỏ."""
    s = D1.bach_tri().replace('#E6EFF1', '#E0424A').replace('#B4C8CF', '#F59A9A').replace('#46565E', '#4A0E14').replace('#8DA3AC', '#F6E4D8')
    return d.quang(s, '#FF3A3A', ((30, .18), (14, .32))) + s


def hat_do():
    """739: "một con bọ cạp ... Toàn thân đỏ đậm, dài hơn năm sáu trượng thật lớn. Cái nọc màu đen sau lưng làm cho người ta không lạnh mà run"."""
    lung = n_('M-48,-100 C-24,-122 24,-122 48,-100', 3.4, '#6E120E')
    return bo_cap('#B8261E', '#7A140F', '#F2C9A8', '#F2D23A', noc='#17181D', lung=lung)


def tu_van_hat():
    """782-783: Phi Thiên Tử Vân hạt, hạng mười bốn Kỳ Trùng bảng: dài hơn trượng, "cả người màu tím đen cùng một đôi cánh trong suốt", vằn tím. Cánh trùng trong mờ mọc từ lưng."""
    canh = d.hai_canh(20, -104, 1.12, -30, '#EDE6F8', '#C9B8E6', .82)
    van = n_('M-52,-92 C-30,-112 -10,-108 0,-118 C10,-108 30,-112 52,-92 M-34,-112 C-22,-122 -10,-124 0,-128', 3.4, '#A878E0')
    return bo_cap('#4A3466', '#2E1E44', '#D8C6EE', '#F2C23A', noc='#A878E0', canh=canh, lung=van)


def hac_huyet_chu():
    """897-899: Hắc Huyết tri chu, nhện yêu thú màu đen trưởng thành của tu sĩ che mặt. Đen bóng, hoa văn đỏ máu trên bụng (theo tên), mắt đỏ."""
    hoa = p('M0,-222 C16,-206 16,-190 0,-178 C-16,-190 -16,-206 0,-222Z M0,-178 C22,-172 26,-156 14,-148 L0,-160 L-14,-148 C-26,-156 -22,-172 0,-178Z', '#C41A22', 2.8) + d.doi_(n_('M34,-212 C48,-200 58,-184 60,-168', 4, '#C41A22'))
    return nhen('#2C2D35', '#4A4C57', '#E8322E', '#E9DFCF', bung=hoa).replace('stroke="#2A2E33"', 'stroke="#6A6F80"')


def hat_vuong_bien_di():
    """938: bò cạp vương biến dị Thiết Vĩ Hạt, "vỏ ngoài đen nhánh tỏa sáng, sau lưng có một cái càng tử mang lóe lên, tựa hồ độc vô cùng". Đen bóng có vệt sáng, ngòi tím phát quang."""
    bong_ = n_('M-46,-104 C-36,-118 -20,-124 -4,-124', 5, '#8A8F9E')
    s = bo_cap('#2A2B33', '#17181D', '#C9CBD4', '#B46AE8', noc='#A24AE8', lung=bong_)
    return nhoe('hvb', e(-60, -196, 32, 34, '#B45AF0', 0), .75, 9) + sang_vien(s)


def thiet_vi_hat():
    """938: Thiết Vĩ Hạt thường ở Song Hạt Sơn (đuôi sắt). Vỏ xám đen, các đốt đuôi và ngòi màu sắt xanh, có đinh nẹp."""
    s = bo_cap('#4A4D57', '#34363F', '#D8D2C2', '#E8902E', noc='#9AA6B2')
    for cy in ('-218.8', '-227.8', '-221.5', '-202.1', '-172.7', '-141.3'):
        s = re.sub(rf'(<ellipse cx="[\d.-]+" cy="{cy}"[^>]*fill=)"#4A4D57"', r'\1"#8492A0"', s)
    return s


def hong_tuyen_hat():
    """938: Hồng Tuyến Hạt, loại độc hạt thứ hai ở Song Hạt Sơn (chỉ có tên). Thân nâu sẫm, sọc đỏ mảnh chạy dọc lưng (theo tên)."""
    soc = n_('M0,-129 L0,-108 M-20,-126 C-24,-116 -24,-110 -22,-104 M20,-126 C24,-116 24,-110 22,-104 M-40,-116 C-46,-106 -48,-98 -48,-90 M40,-116 C46,-106 48,-98 48,-90', 3.6, '#F03A3E')
    s = bo_cap('#6E4A36', '#46291E', '#F0DCC0', '#F0E04A', noc='#E8262E', lung=soc)
    duoi = ''.join(n_(f'M{x - r * .6:.1f},{y} Q{x},{y + r * .6:.1f} {x + r * .6:.1f},{y}', 3.2, '#F03A3E') for x, y, r in ((-2.2, -227.8, 16), (29.5, -221.5, 17.5), (54.1, -202.1, 19), (67.5, -172.7, 20.5), (66.2, -141.3, 22)))
    return s + d.T(duoi)


DS = [('Bích thủy ngạc', bich_thuy_ngac), ('cơ quan thú thằn lằn', than_lan_co_quan), ('Huyết tri thù', huyet_tri_thu), ('bọ cạp đỏ khổng lồ', hat_do), ('Phi Thiên Tử Vân hạt', tu_van_hat),
      ('Hắc Huyết tri chu', hac_huyet_chu), ('biến dị Thiết Vĩ Hạt', hat_vuong_bien_di), ('Thiết Vĩ Hạt', thiet_vi_hat), ('Hồng Tuyến Hạt', hong_tuyen_hat)]
