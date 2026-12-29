"""Lô 4-33: tê thú, quỷ đầu, cổ thú Trụy Ma Cốc, khôi lỗi của Hàn Lập."""
from thu7 import *


def te_thu():
    """650: linh thú gia tộc, "con tê thú", vẻ hung ác. Tê giác xám nâu, mắt đỏ (màu tự chọn)."""
    return te('#94816C', '#66574A', '#D8C8AE', '#D8382A', '#EFE6CF', '#B09C78')


SO = lambda x, mat, k=1.0, toi='#1C2A20', them='': so_nguoi(x, mat, toi, '#E8FFE0', them, k, 0)


def nguu_giac():
    """754-755: cái đầu lâu lớn nhất, "trên có hai cái ngưu sừng thật lớn nhưng ngũ quan phía dưới thoạt nhìn lại giống như loài người", mắt lục quang. Đầu lâu bay, lửa lục mờ phía sau, không thân."""
    sg = 'M44,-70 C80,-84 120,-86 136,-116 C144,-138 138,-160 122,-172 C168,-162 182,-112 158,-76 C136,-46 92,-38 62,-34Z'
    sung = p(sg, '#5A4A3A', VD) + n_('M78,-78 L82,-48 M106,-86 L116,-54 M130,-106 L152,-84', 4, '#8A745A')
    so = G.p('M-80,-20 C-82,-74 -46,-100 0,-100 C46,-100 82,-74 80,-20 C80,18 66,40 50,56 L36,88 Q0,104 -36,88 L-50,56 C-66,40 -80,18 -80,-20Z', '#D2CDB6', VD)
    so += d.doi_(G.p('M12,2 C18,-20 50,-26 60,-8 C56,16 26,22 12,2Z', '#1A241A', 4) + G.e(36, -4, 8, 9, '#6CF06A', 0) + G.e(36, -4, 3, 4, '#F0FFE0', 0) + G.p('M8,-16 L62,-38 L60,-26 L14,-4Z', '#1A241A', 0)) + G.p('M-12,38 Q-6,18 0,14 Q6,18 12,38 Q0,46 -12,38Z', '#8E8870', 4) + d.rang(54, 42, 28, '#F2EBD8')
    return aura_ngon('ngd', 0, -30, 1.16, .92, '#4AC86A', '#A8F0A0') + G.dat(0, -186, 1.08, sung + G.lat(sung) + so)


def kho_lau_dau():
    """754: "các loại, các dạng quỷ hỏa khô lâu đầu" bay ra không ngừng từ Quỷ la phiên. Ba đầu lâu bay so le, quỷ hỏa bích lục mờ phía sau."""
    def con(i, x, y, k, m, g):
        return G.dat(x, y, k, G.dat(0, 132, 1, aura_ngon(f'kld{i}', 0, 0, .96, .92, '#3FBF7A', '#A0F0B8')) + G.dat(0, 0, 1.2, SO(m, '#5CF0A0')), g)
    return con(0, 92, -266, .62, '#CFCBB8', 6) + con(1, -92, -206, .72, '#DEDAC8', -8) + con(2, 54, -92, .84, '#ECE8D8', 4)


def bich_ho():
    """780: "cổ thú bích hổ (tắc kè) rất lớn" ở thung lũng băng tuyết. Khung thằn lằn xám trắng đốm lam (màu tự chọn); cổ thú: hoa văn cổ ở mũi và chân."""
    s = G.to(G.doc('14'), {'#3F5732': '#5E7C8E', '#66864A': '#A8C4D0', '#DCE3B0': '#F4F8F8', '#F0B83A': '#F2B83A'})
    hv = G.dat(-29, -52, .44, HV.moc_s(), -10) + G.dat(58, -50, .44, HV.moc_s(), 10) + G.dat(-122, -54, .24, HV.moc_s(), 78)
    return G.dat(8, 0, 1.12, d.T(s) + hv)


def kl_bach_lang():
    """783-784: khôi lỗi "hình bạch lang (sói trắng)" thiên về tốc độ. Đồng sỉn ngả bạc nhạt, mắt và khớp neon."""
    b = dict(sam='#4A4840', dam='#8A8778', vua='#A9A694', sang='#CFCBB8', vien='#E2D3A4')
    return kl_soi(b)


def yeu_vat_phong_an():
    """803: cự đại yêu vật cao hơn ba mươi trượng "nằm trong một khối thủy tinh như lửa không nhúc nhích"; "hai đầu bốn tay, trên đầu có một cái sừng, cả người đen nhánh như mực, lân phiến sáng lập lòe", răng nanh lộ ra ngoài."""
    DA, DM = '#3A3C48', '#23252E'
    dau = lambda x, g, k: G.dat(x, -188, k, dau_quy(DA, '#F25A2A', sung=mot_sung('#8E8896', '#5A5664'), y=0, tai=False), g)
    # user 2026-12-29: đầu gắn sát thân; bốn tay: đôi trên dang lên từ vai, đôi dưới buông
    vay = n_(''.join(f'M{x - 9},{y} Q{x},{y + 10} {x + 9},{y} ' for i, y in enumerate(range(-150, -60, 14)) for x in range(-45 + (9 if i % 2 else 0), 50, 18)), 2.4, '#7A7E92')
    than_ = 'M-44,-164 C-58,-134 -54,-94 -52,-62 C-30,-54 30,-54 52,-62 C54,-94 58,-134 44,-164Z'
    tay2 = d.ong('M36,-140 C90,-122 124,-142 130,-176', 21, DA) + ''.join(p(f'M{a - 5},-184 L{a + c},-212 L{a + 6},-184Z', '#C9C5D0', 2.4) for a, c in ((120, -8), (131, 0), (142, 8))) + e(131, -180, 15, 14, DA, 3.6)
    than = d.nguoi(DA, DA, DM, DA, '', ao=DA, vuot='#C9C5D0', to_tay=1.15, sau=tay2 + G.lat(tay2), them=G.cat(ma('yv'), than_, vay, 3.6))
    con = than + dau(-40, -10, .84) + dau(40, 10, .84)
    khoi_ = 'M-118,-6 L-172,-96 L-150,-262 L-62,-372 L48,-384 L146,-292 L176,-120 L126,-4 L0,14Z'
    sau = p(khoi_, '#F28A3A', 4).replace('/>', ' fill-opacity=".45"/>')
    canh = n_('M-150,-262 L-96,-228 L-118,-6 M-62,-372 L-96,-228 M146,-292 L112,-236 L126,-4 M48,-384 L112,-236', 2.6, '#FFD9A0')
    truoc = f'<g opacity=".14">{p(khoi_, "#FFB05A", 0)}</g>' + f'<g opacity=".75">{canh}</g>' + f'<g opacity=".5">{p("M-140,-250 L-104,-226 L-124,-60 L-156,-110Z M-54,-358 L-20,-362 L-84,-244 L-90,-240Z", "#FFF2D8", 0)}</g>'
    return bong_dat(128) + sau + G.dat(0, -14, .9, con) + truoc


def kl_dau_ho():
    """808-809: mười mấy con khôi lỗi "đầu hổ mình người, hai tay rung lên, mười trảo nhọn dài khoảng vài tấc"; cao hai trượng. Đồng sỉn, mắt và khớp neon."""
    b = d.DONG
    h = G.bo(d.mat_neon(dau01((b['sang'], b['dam'], b['vien']), d.NEON)), 'M-11,-232', 'cy="-128"', 'cy="-124"') + G.dat(0, 167, 1, n_(VAN_HO, 5, b['sam'])) + vien_ho(b['sam'])
    s = d.nguoi(b['sang'], b['sang'], b['vua'], b['dam'], G.dat(0, -222, .82, h), b['vua'], b['dam'], vuot='#E4DCC0', to_tay=1.1)
    k = d.doi_(G.n_('M11,-37 L43,-37 M11,-28 L42,-28', 2.8, b['sam']) + d.cham_neon(68, -153, 3.8) + d.cham_neon(27, -32.5, 3)) + G.p('M0,-141 L12,-131 L8,-116 L-8,-116 L-12,-131Z', b['vien'], 3) + d.cham_neon(0, -127, 4.4)
    return s.replace('<g transform="translate(0,-222)', k + '<g transform="translate(0,-222)', 1)


def hoa_ho():
    """816: "Hỏa hồ chính là một loại linh thú trân quý tinh thông Hỏa độn thuật". Cáo lửa một đuôi, lông đỏ cam; aura lửa một ngọn mờ phía sau."""
    return aura_ngon('hho', 6, 0, 1.2, .94) + ho_ly('#E8622A', '#A83A18', '#FFE6C0', '#F2C23A', CHOP='#FFE6C0')


DS = [('con tê thú', te_thu), ('Ngưu giác quỷ đầu', nguu_giac), ('khô lâu quỷ đầu (từ Quỷ la phiên)', kho_lau_dau), ('Bích hổ cổ thú', bich_ho), ('Khôi lỗi bạch lang', kl_bach_lang), ('yêu vật hai đầu bốn tay bị phong ấn', yeu_vat_phong_an), ('Khôi Lỗi hồ yêu đầu hổ', kl_dau_ho), ('hỏa hồ', hoa_ho)]
