"""Vẽ nhiều nhân vật trên 3 khung đã chọn (A, C, F) -> nhan-vat.svg.
Khung và nét mặt dùng chung; mỗi nhân vật chỉ khai báo màu, kiểu tóc, râu, phụ kiện trong NV."""
import pathlib
from types import SimpleNamespace as NS
LINE, GOLD = '#2A2E33', '#C99A4B'
S = f'stroke="{LINE}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"'
NV = [
    NS(ten='Hàn Lập', ta='da ngăm · thanh bào · tóc xoã', nu=False, da='#D9A673', toc='#2B2A33', kieu='bui', rau=None,
       ao='#5FA08F', ao_d='#3E7569', vien='#DCEBDD', dai='#2F4F4A', giay='#34363D', tui=True),
    NS(ten='Ngân Nguyệt', ta='hồ yêu · tóc bạc · áo lông trắng', nu=True, ho=True, da='#FBE9DF', toc='#CDD3E0', kieu='xoa', rau=None,
       ao='#FCFBFE', ao_d='#C9C3DC', vien='#D3CCE6', dai='#8F82BC', giay='#8F82BC', tui=False),
    NS(ten='Nam Cung Uyển', ta='cung trang trắng · búi đôi', nu=True, da='#FBE3D3', toc='#26242E', kieu='doi', rau=None,
       ao='#FFFFFF', ao_d='#B9C9DA', vien='#BBD3EA', dai='#7FA6CB', giay='#7FA6CB', tui=False),
    NS(ten='Man Hồ Tử', co_ao='ho', ta='cao lớn · râu tóc vàng · áo lam', nu=False, vai=(1.22, 1.18), tran=True, da='#D7AC62', toc='#E3AE2E', kieu='xu', rau='#E3AE2E',
       ao='#3F6FA8', ao_d='#2B4F7C', vien='#D8B27A', dai='#4B3527', giay='#4B3527', tui=False),
    # đợt 1
    NS(ten='Mặc đại phu', ta='thầy thuốc bệnh tật, mưu mô', nu=False, da='#CDBFA5', toc='#DAD8D0', kieu='lao', rau='#DAD8D0', rau_kieu='dai', mat='xao',
       ao='#8C7354', ao_d='#66523A', vien='#E3D6B8', dai='#4E4030', giay='#4E4030', tui=False, phu=['ho_lo', 'hac_khi']),
    NS(ten='Lệ Phi Vũ', co_ao='lech', ta='hiệp khách trẻ, trường đao', nu=False, da='#F0C9A4', toc='#2B2A33', kieu='duoi_ngua', rau=None, mat='hiep',
       ao='#FBFAF6', ao_d='#B9BFCB', vien='#34507E', dai='#34507E', giay='#2F3440', tui=False, phu=['dao']),
    NS(ten='Tử Linh', co_ao='v', ta='áo tím, khí tím che mặt', nu=True, da='#FBE6DA', toc='#332A45', kieu='tram', rau=None,
       ao='#A583CC', ao_d='#7B5AA6', vien='#E9DCF7', dai='#6A4896', giay='#6A4896', tui=False, phu=['khi_tim']),
    NS(ten='Cực Âm tổ sư', co_ao='choang', ta='ma đạo, áo trùm, lửa độc xanh lá', nu=False, da='#E4E3DC', toc='#7C808B', kieu='trum', rau='#7C808B', rau_kieu='ngan', mat='hep',
       ao='#33486B', ao_d='#1E2C45', vien='#5C7596', dai='#1E2C45', giay='#1E2C45', tui=False, phu=['lua_doc', 'xam_am']),
    NS(ten='Nguyên Dao', co_ao='v', ta='diễm lệ, áo đỏ', nu=True, da='#FDF1EA', toc='#1F1E27', kieu='xoa', rau=None, mat='mi', moi='#C8323F',
       ao='#D93A4E', ao_d='#9C2236', vien='#FFDAD8', dai='#8F1F33', giay='#8F1F33', tui=False, phu=['vong_vang']),
    NS(ten='Khúc Hồn', co_ao='tron', ta='thi nhân cao lớn, nón tre', nu=False, vai=(1.2, 1.22), da='#A9B2A2', toc='#34363A', kieu='non', rau=None, mat='trong',
       ao='#5B7D92', ao_d='#3D586A', vien='#9DB2BC', dai='#3B3F45', giay='#3B3F45', tui=False),
    NS(ten='Băng Phượng', co_ao='dung', ta='hậu duệ Thiên Phượng, ngân sam', nu=True, da='#FCF1EC', toc='#5D80AE', kieu='xoa', rau=None, mat='lanh', mong='#8FA9C4', moi='#C76B7C',
       ao='#DFE6EE', ao_d='#9FB1C4', vien='#8DBBE0', dai='#6F9CC6', giay='#6F9CC6', tui=False, phu=['canh_phuong', 'mao_vu']),
    NS(ten='Đại Diễn Thần Quân', co_ao='tron', ta='tàn hồn trong hình nhân vàng', nu=False, co=.8, da='#F6D471', toc='#C98F1F', kieu='bui', rau='#C98F1F', rau_kieu='ngan', mat='sang',
       ao='#F0BC3E', ao_d='#B9811C', vien='#FFF0B8', dai='#C98F1F', giay='#B9811C', tui=False, phu=['kim_quang', 'ong_truc']),
    # đợt 2
    NS(ten='Huyền Cốt', co_ao='dung', ta='lão ma trong thân thiếu niên, lửa lam', nu=False, da='#F1D3BD', toc='#2E2629', kieu='mai', rau=None, mat='tham',
       ao='#8FA9CC', ao_d='#5F7CA6', vien='#24262E', dai='#24262E', giay='#24262E', tui=False, phu=['lua_lam']),
    NS(ten='Mộ Phái Linh', co_ao='v', ta='Lạc Vân Tông, áo vàng, lạnh ngạo', nu=True, da='#FCE8DB', toc='#2A2630', kieu='bui_vang', rau=None, mat='lanh', mong='#4A3B32', moi='#D0606A',
       ao='#F9EBA6', ao_d='#D2B65C', vien='#FFFFFF', dai='#3F8F78', giay='#3F8F78', tui=False),
    NS(ten='Lâm Ngân Bình', co_ao='v', ta='thánh nữ Thiên Lan, khăn trùm xanh ngọc', nu=True, da='#FBE6DA', toc='#2A2529', kieu='khan', rau=None, mat='lanh', mong='#3E3430', moi='#C9525C',
       khan='#2F8C93', khan_d='#1D626A',
       ao='#D3D9E2', ao_d='#959FAF', vien='#9ADBD6', dai='#2F8C93', giay='#1D626A', tui=False, phu=['khan_che']),
    NS(ten='Tân Như Âm', ta='trận pháp sư, bệnh yếu, áo lam', nu=True, da='#F7EDE8', toc='#3A3136', kieu='vat_vai', rau=None, mat='yeu',
       ao='#86B4DC', ao_d='#5686B4', vien='#F2F8FD', dai='#4F7CA8', giay='#4F7CA8', tui=False, phu=['toc_vat', 'tran_ban']),
    NS(ten='Nghiên Lệ', co_ao='v', ta='sư tỷ Nguyên Dao, chân trần, kim hoàn', nu=True, co=.95, da='#FDEDE3', toc='#26232C', kieu='bui_nu', rau=None, mat='mi', moi='#C4404E',
       ao='#FBF8F4', ao_d='#C9BDB4', vien='#F0A9A6', dai='#D9606A', giay='#FDEDE3', tui=False, phu=['vong_vang', 'chan_tran']),
    NS(ten='Hướng Chi Lễ', co_ao='tron', ta='lão già láu cá, mắt ti hí, hoàng bào', nu=False, vai=(1.16, 1), da='#EBC795', toc='#B9B6AE', kieu='lao', rau='#B9B6AE', rau_kieu='chom', mat='cuoi',
       ao='#BE8A34', ao_d='#8A5F1C', vien='#EBD5A0', dai='#6B4A22', giay='#4E3A24', tui=False),
    NS(ten='Vương Thiền', co_ao='dung', ta='thiếu chủ Quỷ Linh môn, mặt nạ bạc', nu=False, da='#E9DDD2', toc='#24222A', kieu='xoa_nam', rau=None, mat='mat_na',
       ao='#3F6B50', ao_d='#264433', vien='#8E2A33', dai='#262A2B', giay='#262A2B', tui=False),
    NS(ten='Ngao Khiếu', co_ao='cheo', ta='lão tổ Ngân Nguyệt Lang tộc', nu=False, da='#F6DFCF', toc='#DDE1E8', kieu='xoa_nam', rau=None,
       ao='#BFC6D1', ao_d='#7D8696', vien='#2F333B', dai='#2F333B', giay='#2F333B', tui=False, phu=['tai_soi', 'soc_den']),
    # đợt 3
    NS(ten='Thanh Nguyên Tử', ta='hôi bào, râu dài ba xích, kiếm lục', nu=False, da='#EBCDA8', toc='#C9CCD1', kieu='lao', rau='#C9CCD1', rau_kieu='ba_xich', mat='hien',
       ao='#868D93', ao_d='#5C6369', vien='#E4E7E6', dai='#4F565C', giay='#3F454B', tui=False, phu=['kiem_luc']),
    NS(ten='Mạc Giản Ly', co_ao='tron', ta='lão tổ Nhân tộc, tóc trắng, tai to dài', nu=False, da='#F3D3B0', toc='#F6F6F2', kieu='lao', rau='#F6F6F2', rau_kieu='chom', mat='hien',
       ao='#A9CFE6', ao_d='#6E9EBB', vien='#FFFFFF', dai='#5C8DAE', giay='#4C7391', tui=False, phu=['tai_dai']),
    NS(ten='Băng Phách', co_ao='dung', ta='tổ sư Tiểu Cực Cung, áo vàng, băng diễm lam', nu=True, da='#FCF1EC', toc='#2B2B3A', kieu='tram_don', rau=None, mat='lanh', mong='#5AA7E0', moi='#C9626E',
       ao='#F1CF5C', ao_d='#BF9A2E', vien='#CFE9F8', dai='#7DB9DE', giay='#7DB9DE', tui=False, phu=['bang_diem']),
    NS(ten='Bảo Hoa', co_ao='v', ta='Ma giới Thủy Tổ, bạch y, chân trần trên hoa', nu=True, da='#FDEFE9', toc='#3A2A3C', kieu='xoa', rau=None, mat='lanh', mong='#8A4C6C', moi='#D0567A',
       ao='#FFFDFD', ao_d='#D9BFCB', vien='#F5C3D3', dai='#E79AB4', giay='#FDEFE9', tui=False, phu=['hoa_sau', 'hoa_truoc', 'chan_tran']),
    NS(ten='Hải Đại Thiếu', ta='mỹ nam nho bào trắng, quạt xanh biếc', nu=False, da='#F6DCC6', toc='#2A2830', kieu='bui', rau=None, mat='hiep',
       ao='#FAFAF5', ao_d='#B7C4BC', vien='#7CC49A', dai='#4F9B78', giay='#3E6E58', tui=False, phu=['quat']),
    NS(ten='Khí Linh Tử', ta='tiểu đạo sĩ mặt tròn, mộc kiếm', nu=False, co=.92, da='#F8DBBD', toc='#2E2A2C', kieu='dao_si', rau=None, mat='lanh_loi',
       ao='#E5B93A', ao_d='#AD841C', vien='#3A3632', dai='#3A3632', giay='#3A3632', tui=False, phu=['moc_kiem']),
    NS(ten='Chu Quả Nhi', co_ao='v', ta='thiếu nữ Tiểu Linh Thiên, mặt tròn, mắt to', nu=True, co=.9, da='#FDE7D8', toc='#2A2529', kieu='hai_bui', rau=None, mat='to',
       ao='#F8C987', ao_d='#D0935A', vien='#FFF6E6', dai='#D9764F', giay='#D9764F', tui=False),
    NS(ten='Bạch Quả Nhi', co_ao='ngang', ta='Băng Tủy chi thân, liên hoa lam trên trán', nu=True, co=.9, da='#FDF0EC', toc='#23232E', kieu='bim', rau=None,
       ao='#EAF4FB', ao_d='#A9C6DC', vien='#8FC3E6', dai='#5E9BCB', giay='#5E9BCB', tui=False, phu=['an_sen']),
    # đợt 4: Ma tộc, dị tộc
    NS(ten='Hoàng Kim Cự Giải', ta='Giải Đạo Nhân, khôi lỗi thượng giới, vô cảm', nu=False, da='#EBCBA2', toc='#2B2A33', kieu='dao_si', rau=None, mat='vo_cam',
       ao='#4F8FB0', ao_d='#35687F', vien='#E8D9A0', dai='#B98A2E', giay='#34363D', tui=False, phu=['cang_cua']),
    NS(ten='Nguyên Yểm', co_ao='dung', ta='Thủy tổ Ma giới, mắt tím, mày kiếm', nu=False, da='#F4F1F3', toc='#1F1D26', kieu='quan', rau=None, mat='may_kiem', mong='#A98BE0',
       ao='#34313D', ao_d='#1C1A22', vien='#6A5A8E', dai='#6A5A8E', giay='#1C1A22', tui=False),
    NS(ten='Huyết Quang', co_ao='lech', ta='Thánh tổ dạng thiếu niên, huyết bào, cánh máu', nu=False, co=.94, da='#F6E4DC', toc='#2A1A20', kieu='mai', rau=None, mat='may_kiem', mong='#E0252F', may='ngan',
       ao='#9E1B28', ao_d='#6A0F1A', vien='#3A1218', dai='#3A1218', giay='#3A1218', tui=False, phu=['canh_mau']),
    NS(ten='Hắc Ngạc', co_ao='ho', ta='ngạc ngư tu thành, xấu xí, búa đen', nu=False, vai=(1.16, 1.1), da='#75695F', toc='#25242A', kieu='xu', rau=None, mat='ngac',
       ao='#3B3E46', ao_d='#1F2126', vien='#5C616C', dai='#6E3A2E', giay='#1F2126', tui=False, phu=['duoi_ngac']),
    NS(ten='Tiêm Tiêm', co_ao='ngang', ta='Tinh tộc, tai dài nhọn, tinh thạch trắng', nu=True, da='#F3F8FD', toc='#3A4468', kieu='xoa', rau=None,
       ao='#CFE9E6', ao_d='#8DBDB9', vien='#FFFFFF', dai='#6FB0B4', giay='#6FB0B4', tui=False, phu=['tai_nhon', 'tinh_thach']),
    NS(ten='Lục Túc', co_ao='choang', ta='Phù Du tộc, áo choàng đen, mắt kép xanh', nu=False, vai=(1.1, 1.12), da='#C9D3CE', toc='#23262B', kieu='trum', rau=None, mat='kep',
       ao='#2F3338', ao_d='#1B1D21', vien='#8B959B', dai='#1B1D21', giay='#1B1D21', tui=False, phu=['tay_phu']),
    NS(ten='Đoạn Thiên Nhận', co_ao='ho', ta='Thạch Kiến tộc, nửa thịt nửa kim loại', nu=False, vai=(1.2, 1.16), tran=True, da='#C99B74', da2='#9AA3A0', toc='#4E9A5B', kieu='xu', rau=None, mat='tho',
       ao='#7A5A3E', ao_d='#553C28', vien='#D8B27A', dai='#3E3A38', giay='#3E3A38', tui=False, phu=['sung']),
    NS(ten='Minh Trùng Mẫu', co_ao='tron', ta='hoá thân bé gái, da đen, mắt mù, tinh thạch đen', nu=True, co=.86, da='#6B6068', toc='#1D1B22', kieu='xoa', rau=None, mat='mu',
       ao='#302D37', ao_d='#17161B', vien='#4A4554', dai='#17161B', giay='#17161B', tui=False, phu=['canh_trung', 'tinh_thach_den']),
]
for _c in NV:  # mặc định: không phải hồ yêu, thân cỡ thường, có tay áo
    for _k, _v in dict(ho=False, vai=(1, 1), tran=False, mat=None, rau_kieu='ram', co_ao='cheo', phu=(), co=1, da2=None, may=None, lot=None, ngoai=None).items(): _c.__dict__.setdefault(_k, _v)
def p(d, f, extra=S): return f'<path d="{d}" fill="{f}" {extra}/>'
def el(x, y, rx, ry, f, extra=S): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" {extra}/>'
def both(s): return s + f'<g transform="scale(-1,1)">{s}</g>'
def at(cy, r, s): return f'<g transform="translate(0,{cy}) scale({r/100})">{s}</g>'
def fold(c, *ls): return ''.join(f'<path d="{d}" fill="none" stroke="{c.ao_d}" stroke-width="4" stroke-linecap="round"/>' for d in ls)

# ---- bộ phận riêng: khai tên trong `phu`; SAU vẽ sau lưng, TRUOC vẽ trên thân (toạ độ gốc ở chân), DAU vẽ trên mặt (đầu r=100)
def dao(c):  # trường đao đeo ngang hông, chuôi ló bên trái
    return ('<g transform="translate(0,-88) rotate(-68) scale(.92)">' + p('M-11,-60 L11,-60 L13,150 Q2,176 -13,184Z', '#6E4A35') + p('M-12,128 L13,122 L13,150 Q2,176 -13,184Z', GOLD)
            + f'<rect x="-8" y="-196" width="16" height="74" rx="5" fill="#34507E" {S}/>' + el(0, -122, 25, 8, GOLD) + el(0, -200, 11, 10, GOLD) + '</g>')
def canh_long(nen, dau):  # đôi cánh lông xoè sau lưng: một lớp lông
    def long(goc, dai, w, mau, mut):
        return (f'<g transform="translate(60,-150) rotate({goc}) scale(.93)">' + p(f'M{-w*.5},0 L{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.5},0Z', mau)
                + p(f'M{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.1},{-dai*.7}Z', mut, '')
                + net(f'M{-w*.5},0 L{-w},{-dai*.72} Q{-w*.7},{-dai*.94} {w*.35},{-dai} Q{w*1.1},{-dai*.8} {w*.9},{-dai*.55} L{w*.5},0') + '</g>')
    s = ''.join(long(g, d, 19, nen, dau) for g, d in ((122, 108), (97, 122), (72, 138), (47, 162)))
    return both(s)
def canh_phuong(c): return canh_long('#F4FAFF', '#A9D3F0')  # cánh băng
def canh_mau(c): return canh_long('#D8323C', '#8E1420')  # cánh huyết hồng khi ma hóa
def cang_cua(c):  # đôi càng cua vàng, nét của bản thể
    return '<g transform="translate(0,-24) scale(.84)">' + both(p('M60,-120 Q104,-104 128,-142 L146,-132 Q122,-78 62,-88Z', '#D9A028')
                + '<g transform="translate(136,-138) rotate(14)">' + p('M-14,6 C-44,-24 -40,-74 -4,-96 C-10,-72 -6,-58 4,-46 C10,-62 22,-74 36,-78 C46,-42 34,-4 12,8 Q-2,14 -14,6Z', '#F2C043') + '</g>') + '</g>'
def duoi_ngac(c):  # đuôi cá sấu, gai lưng
    return p('M40,-50 C92,-4 128,-14 148,-60 L142,-80 L158,-78 L154,-102 L172,-92 C178,-36 140,24 60,2Z', '#59624F')
def bua(c):  # búa lớn màu đen đeo sau lưng, lưỡi bên trái
    return ('<g transform="translate(-32,-128) rotate(-58)">' + f'<rect x="-7" y="-160" width="14" height="330" rx="5" fill="#5B4030" {S}/>'
            + p('M-9,-148 L-42,-160 Q-58,-126 -42,-92 L-9,-104Z M9,-148 L42,-160 Q58,-126 42,-92 L9,-104Z', '#3A3E48') + '</g>')
def canh_trung(c):  # bốn đôi cánh trùng mỏng
    return both(''.join(f'<g transform="translate(40,-160) rotate({g})">' + p(f'M0,0 C-26,-{d*.45} -20,-{d*.95} 4,-{d} C26,-{d*.9} 24,-{d*.4} 0,0Z', '#8E8A9C') + '</g>'
                         for g, d in ((122, 128), (98, 150), (74, 164), (50, 170))))
def tay_phu(c):  # đôi tay thô to, phù văn xám trắng
    return both(el(24, -124, 27, 20, '#6E7478') + net('M12,-130 L20,-136 L28,-128 L36,-134 M16,-118 L24,-122 L32,-116', '#E6EAEA', 3))
def tai_nhon(c): return both(p('M88,28 C96,12 112,-8 134,-24 C132,8 116,36 92,44Z', c.da) + net('M100,26 Q113,16 122,0', '#A9C4DA', 3))  # tai dài nhọn
def da_tran(m, s): return p('M0,-60 L13,-42 L0,-22 L-13,-42Z', m) + p('M0,-54 L7,-42 L0,-40 L-7,-42Z', s, '')
def tinh_thach(c): return da_tran('#D6EBF8', '#FFFFFF')
def tinh_thach_den(c): return el(0, -41, 24, 27, '#A79BC4', 'opacity=".45"') + da_tran('#121017', '#9A8FBA')
def sung(c): return both(p('M34,-96 C40,-132 62,-152 92,-164 C94,-132 88,-104 72,-78Z', '#E4DAC2') + net('M50,-116 L76,-104 M62,-134 L86,-126', '#A89B7C', 3))
def kim_quang(c):
    s = '<circle cy="-190" r="176" fill="#FBE7A6" opacity=".55"/><circle cy="-190" r="138" fill="#FFF3C8" opacity=".8"/>'
    return s + ''.join(f'<path d="M0,-162 L0,-186" transform="translate(0,-190) rotate({g})" stroke="#E9B93C" stroke-width="5" stroke-linecap="round"/>' for g in range(-120, 121, 30))
def lua(x, y, k, ngoai, trong):
    return (f'<g transform="translate({x},{y}) scale({k})">' + p('M0,30 C-26,30 -30,2 -14,-14 C-12,-4 -4,-6 -6,-20 C-8,-36 4,-46 10,-54 C8,-36 30,-22 28,4 C27,20 16,30 0,30Z', ngoai)
            + p('M1,24 C-12,24 -14,8 -3,-4 C0,-12 4,-16 6,-20 C6,-8 17,-2 15,10 C14,19 9,24 1,24Z', trong, '') + '</g>')
def lua_doc(c): return lua(-138, -120, 1.05, '#3FBF4F', '#D8FFB8') + lua(138, -120, 1.05, '#3FBF4F', '#D8FFB8')  # theo phim hoạt hình
def lua_lam(c): return lua(-138, -120, 1.05, '#2F9FE0', '#CDF3FF') + lua(138, -120, 1.05, '#2F9FE0', '#CDF3FF')  # Huyền Cốt, theo phim
def ho_lo(c):
    return ('<g transform="translate(56,-74) rotate(-6)">' + el(0, 40, 21, 21, '#D08A3C') + el(0, 13, 13, 12, '#D08A3C') + f'<rect x="-5" y="-6" width="10" height="9" rx="2" fill="#6E4A35" {S}/>'
            + '<path d="M-12,24 Q0,30 12,24" stroke="#B3392F" stroke-width="5" fill="none"/></g>')
def ong_truc(c):  # nửa ống trúc phía trước, che phần chân
    s = p('M-116,-78 L-116,-6 Q0,34 116,-6 L116,-78 Q0,-48 -116,-78Z', '#8DB255') + p('M-122,-92 Q0,-62 122,-92 L122,-74 Q0,-44 -122,-74Z', '#A9CB6C')
    return s + ''.join(f'<path d="M{x},{y} L{x},{y+34}" stroke="#64873A" stroke-width="4" stroke-linecap="round"/>' for x, y in ((-82, -48), (-40, -38), (52, -40)))
def khi_tim(c):  # làn khí che nửa dưới mặt
    return ('<path d="M-92,34 C-72,46 -50,38 -28,42 C-10,46 12,38 30,42 C52,46 74,38 92,34 C98,56 88,76 76,84 C80,98 62,108 48,102 C36,120 8,118 0,106 C-10,120 -38,118 -48,102 C-64,108 -82,96 -76,82 C-90,74 -98,54 -92,34Z" fill="#B48BE0" opacity=".88"/>'
            '<path d="M-66,60 Q-40,72 -12,60 T44,60 M-36,86 Q-10,96 20,84 T58,82" fill="none" stroke="#EBDCFA" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>')
def hac_khi(c):  # hắc khí phủ ấn đường
    return '<path d="M-78,-20 C-58,-64 -24,-72 0,-70 C24,-72 58,-64 78,-20 C70,-6 62,-22 50,-14 C40,-8 34,-26 20,-18 C12,-12 8,2 0,4 C-8,2 -12,-12 -20,-18 C-34,-26 -40,-8 -50,-14 C-62,-22 -70,-6 -78,-20Z" fill="#453E44" opacity=".34"/>'
def khan_che(c):  # lụa trắng che nửa mặt
    return p('M-86,34 Q0,54 86,34 C86,68 60,104 0,130 C-60,104 -86,68 -86,34Z', '#FFFFFF') + net('M-46,62 Q-34,88 -10,108 M46,62 Q34,88 10,108', '#C6CEDA', 3)
def kiem_lung(goc, than, chuoi, cac):  # kiếm đeo chéo sau lưng
    return (f'<g transform="translate(0,-128) rotate({goc})">' + p('M-8,-84 L8,-84 L8,150 L0,164 L-8,150Z', than) + f'<rect x="-6" y="-172" width="12" height="80" rx="4" fill="{chuoi}" {S}/>'
            + f'<rect x="-22" y="-96" width="44" height="11" rx="4" fill="{cac}" {S}/></g>')
def kiem_luc(c): return kiem_lung(-62, '#6FD08C', '#3B8F62', '#CFEBC8')
def moc_kiem(c): return kiem_lung(-62, '#57483C', '#3B3029', '#7A6550')  # mộc kiếm đen, cũ
def tai_dai(c): return both(p('M98,2 C110,-4 119,6 116,24 C115,40 112,52 105,52 C99,50 99,38 98,28Z', c.da))  # tai to, nhô khỏi tóc một chút
def bang_diem(c): return lua(0, -140, .8, '#4FA8E8', '#E2F6FF') + both(el(13, -106, 13, 10, c.da))  # Kiền Lam Băng Diễm trên tay
def canh_hoa(goc, dai, w, m): return f'<g transform="translate(0,2) rotate({goc})">' + p(f'M0,0 C-{w},-{dai*.35} -{w*.9},-{dai*.85} 0,-{dai} C{w*.9},-{dai*.85} {w},-{dai*.35} 0,0Z', m) + '</g>'
def hoa_sau(c): return ''.join(canh_hoa(g, d, 34, '#F7B9CC') for g, d in ((-84, 158), (84, 158), (-66, 146), (66, 146)))
def hoa_truoc(c): return '<g transform="translate(0,11)">' + ''.join(canh_hoa(g, d, 14, '#FBD3DF') for g, d in ((-96, 128), (96, 128))) + p('M-66,6 Q-34,-2 0,8 Q34,-2 66,6 Q36,22 0,18 Q-36,22 -66,6Z', '#FBD3DF') + '</g>'
def quat(c):  # quạt xoè trên tay phải
    return ('<g transform="translate(26,-106) rotate(38)">' + p('M0,0 L-56,-50 Q0,-104 56,-50Z', '#5DB98A') + p('M0,0 L-23,-21 Q0,-42 23,-21Z', '#EFE3C2')
            + net('M0,0 L-30,-68 M0,0 L0,-77 M0,0 L30,-68', '#2F7D5A', 3) + '</g>' + el(14, -106, 16, 12, c.da))
def an_sen(c):  # ấn liên hoa lam giữa trán
    return '<g transform="translate(0,-9) scale(.72)">' + ''.join(f'<path d="M0,-22 C-9,-30 -8,-42 0,-50 C8,-42 9,-30 0,-22Z" transform="rotate({g} 0 -22)" fill="#2F6FB5"/>' for g in (-62, 62, -32, 32, 0)) + '</g>'
def chan_tran(c): return both(net('M26,1 L26,6 M35,2 L35,7 M44,1 L44,5', '#B98F7C', 3))  # ngón chân
def toc_vat(c): return p('M44,-214 C84,-206 92,-168 82,-136 Q76,-112 66,-100 Q50,-120 50,-150 C50,-176 44,-190 34,-200Z', c.toc) + p('M50,-150 L85,-146 L83,-133 L51,-137Z', c.dai)  # tóc vắt trước vai
def tran_ban(c):  # trận bàn cầm trước ngực
    return el(0, -118, 30, 30, '#E9D9A8') + el(0, -118, 19, 19, '#86B4DC') + net('M0,-146 L0,-138 M0,-98 L0,-90 M-28,-118 L-20,-118 M20,-118 L28,-118', '#8A6A2C', 3) + net('M-9,-124 L9,-124 M-9,-118 L-2,-118 M2,-118 L9,-118 M-9,-112 L9,-112', '#FFFFFF', 3) \
        + both(el(25, -100, 11, 9, c.da))
def tai_soi(c):  # tai sói, vẽ dưới tóc
    return both(p('M30,-100 C44,-130 62,-150 82,-164 C98,-134 104,-98 96,-54Z', c.toc) + p('M54,-108 C62,-124 70,-134 79,-142 C88,-122 90,-100 86,-82Z', '#6C7482', ''))
def soc_den(c): return both(p('M94,-46 Q76,-44 62,-34 Q78,-34 97,-34Z M98,-24 Q82,-24 68,-14 Q84,-12 99,-13Z', '#2F333B', '')) + both(p('M88,-128 Q74,-130 64,-122 Q76,-120 91,-118Z', '#2F333B', ''))
def xam_am(c):  # hình xăm chữ "âm" (陰) giản lược trên trán, theo phim
    return '<g transform="translate(-8,-5) scale(.8)">' + net('M-54,-46 L-54,-14 M-54,-46 L-43,-46 L-49,-37 Q-41,-33 -45,-26 L-50,-26', '#2F3A4A', 3.5) + net('M-37,-40 L-29,-50 L-20,-41 M-35,-33 L-22,-33 M-37,-25 L-20,-25 M-31,-25 L-36,-15 L-22,-16', '#2F3A4A', 3.5) + '</g>'
def vong_vang(c):
    return p('M-76,-20 Q-38,-42 0,-46 Q38,-42 76,-20 L77,-30 Q38,-54 0,-58 Q-38,-54 -77,-30Z', GOLD)
def mao_vu(c):  # lông vũ cài hai bên tóc
    s = ''.join(f'<g transform="translate(74,-76) rotate({g})">' + p(f'M0,0 C-15,-{h*.4} -10,-{h*.8} 5,-{h} C17,-{h*.7} 15,-{h*.3} 0,0Z', m) + f'<path d="M1,-10 L4,-{h*.7}" stroke="#8DBBE0" stroke-width="3"/></g>'
                for g, h, m in ((74, 66, '#CFE3F4'), (46, 84, '#E8F3FB'), (18, 74, '#CFE3F4')))
    return both(s)
SAU = dict(canh_mau=canh_mau, cang_cua=cang_cua, duoi_ngac=duoi_ngac, bua=bua, canh_trung=canh_trung, kiem_luc=kiem_luc, moc_kiem=moc_kiem, hoa_sau=hoa_sau, dao=dao, canh_phuong=canh_phuong, kim_quang=kim_quang)
TRUOC = dict(tay_phu=tay_phu, bang_diem=bang_diem, hoa_truoc=hoa_truoc, quat=quat, lua_lam=lua_lam, lua_doc=lua_doc, ho_lo=ho_lo, ong_truc=ong_truc, toc_vat=toc_vat, chan_tran=chan_tran, tran_ban=tran_ban, soc_den=soc_den)
NEN_DAU = dict(tai_soi=tai_soi)  # dưới tóc
DAU = dict(sung=sung, tai_nhon=tai_nhon, tinh_thach=tinh_thach, tinh_thach_den=tinh_thach_den, tai_dai=tai_dai, an_sen=an_sen, xam_am=xam_am, khan_che=khan_che, khi_tim=khi_tim, hac_khi=hac_khi, vong_vang=vong_vang, mao_vu=mao_vu)
# chỗ ghép cho bộ phận khai ở bo_phan.py (kieu='ghep': tóc ghép từ `sau`, `dinh`, `mai`, `cai`)
SAU_TOC, DINH, MAI, CAI, MAT, AO_LOT, AO_NGOAI, RAU = ({} for _ in range(8))
def phu(c, bang): return ''.join(bang[k](c) for k in c.phu if k in bang)

def net(d, m=LINE, w=4): return f'<path d="{d}" fill="none" stroke="{m}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/>'
def mat_rieng(c):  # nét mặt riêng theo `mat`
    if c.mat in MAT: return MAT[c.mat](c)
    if c.mat == 'xao':  # lão mưu mô: mắt híp, bọng mắt, nếp nhăn, cười lệch
        return (both(el(35, 20, 8, 8, LINE, '') + el(38, 17, 2.5, 3, '#fff', '') + net('M20,14 Q36,6 52,16') + net('M24,34 Q36,40 48,33', '#8B7B66', 3) + p('M18,-4 Q36,-18 58,-4 Q38,-8 20,3Z', c.toc)
                     + net('M60,20 L70,14 M60,26 L71,26', '#8B7B66', 3)) + net('M-16,-34 Q0,-40 16,-34 M-12,-24 Q0,-29 12,-24', '#8B7B66', 3) + net('M-12,52 Q4,58 16,46'))
    if c.mat == 'hiep':
        return both(el(35, 20, 9, 12, LINE, '') + el(38, 15, 3, 4, '#fff', '')) + both(p('M16,2 L52,-14 L54,-7 L19,8Z', LINE, '')) + net('M-10,54 Q4,60 18,48')
    if c.mat == 'hep':  # mắt dài nhỏ, quầng tím
        return (both(p('M14,22 Q36,8 64,10 Q46,28 14,22Z', '#fff') + el(38, 17, 5, 5.5, '#7A2436', '') + net('M24,32 Q42,34 58,24', '#A5A5A2', 3) + p('M14,4 L58,-12 L56,-5 L17,10Z', LINE, ''))
                + net('M-14,54 Q0,50 16,52'))
    if c.mat == 'trong':  # thi nhân: mắt trắng dã, vết khâu
        return (both(el(35, 20, 12, 11, '#F4F4EC') + net('M22,34 Q35,40 48,34', '#7E8878', 3)) + net('M-16,58 L16,58')
                + net('M46,46 L70,66 M50,60 L60,48 M60,68 L70,56', '#6B7566', 3) + net('M-6,40 Q0,44 6,40', '#7E8878', 3))
    if c.mat == 'sang':  # mắt lục quang
        return both(el(35, 20, 15, 17, '#B9F2A0', 'opacity=".8"') + el(35, 20, 9, 12, '#2F9E4F', '') + el(38, 15, 3, 4, '#fff', '') + net('M22,-6 Q36,-14 50,-7', '#8A5F10')) + net('M-10,50 Q0,57 10,50', '#8A5F10')
    if c.mat == 'yeu':  # nữ bệnh yếu mà thông tuệ: mày nhạt xuôi, mắt dịu
        return (both(el(35, 23, 9, 11.5, LINE, '') + el(38, 18, 3, 4, '#fff', '') + net('M22,15 Q36,7 51,15 L56,11') + net('M24,-8 Q38,-13 51,-5', '#6A5A5E', 3) + net('M26,39 Q36,44 47,38', '#C9B4B4', 3))
                + net('M-9,56 Q0,62 9,56', '#C98A8C', 4.5))
    if c.mat == 'hien':  # lão giả hiền hòa: mắt sáng, mày bạc, cười nhẹ
        return (both(el(35, 21, 8, 10, LINE, '') + el(38, 17, 2.8, 3.6, '#fff', '') + p('M18,-11 Q42,-24 64,4 Q42,-9 20,-2Z', c.toc) + net('M60,22 L71,18 M60,28 L71,29', '#B58D62', 3))
                + net('M-13,-28 Q0,-33 13,-28', '#B58D62', 3) + net('M-14,50 Q0,61 14,50'))
    if c.mat == 'lanh_loi':  # thiếu niên lanh lợi, cười toe
        return (both(el(35, 20, 9.5, 12.5, LINE, '') + el(38, 15, 3.2, 4.2, '#fff', '') + net('M22,-8 Q36,-17 50,-9') + el(58, 42, 12, 7, '#F0A48C', '')) + p('M-15,47 Q0,52 15,47 Q11,63 0,63 Q-11,63 -15,47Z', '#A3423A'))
    if c.mat == 'to':  # thiếu nữ mắt to tròn
        return (both(el(36, 22, 12, 15, LINE, '') + el(40, 16, 4.2, 5.2, '#fff', '') + el(33, 28, 2.2, 2.6, '#fff', '') + net('M22,10 Q36,0 52,9 L57,4') + net('M25,-12 Q38,-19 50,-14') + el(58, 46, 12, 7, '#F2A9A0', '')) + net('M-10,54 Q0,64 10,54', '#C6453F', 5))
    if c.mat == 'cuoi':  # lão già cười tít, mắt ti hí
        return (both(net('M22,22 Q36,10 50,22', LINE, 5) + net('M58,16 L70,10 M59,23 L72,23 M57,30 L68,36', '#A97C4A', 3) + p('M18,-2 Q36,-20 60,-6 Q40,-8 20,6Z', c.toc) + el(56, 42, 13, 8, '#E59A78', ''))
                + net('M-18,-34 Q0,-40 18,-34 M-14,-24 Q0,-29 14,-24', '#A97C4A', 3) + p('M-22,46 Q0,54 22,46 Q16,68 0,68 Q-16,68 -22,46Z', '#8E3B34'))
    if c.mat == 'mat_na':  # mặt nạ bạc kín mặt, mắt đỏ
        return (p('M-75,-10 C-50,-18 -26,-38 -16,-66 C10,-34 48,-18 75,-12 C80,44 48,84 0,90 C-48,84 -80,44 -75,-10Z', '#C9D0D9') + both(p('M12,24 Q34,6 62,12 Q50,34 12,24Z', '#1E1F24') + el(38, 19, 6, 6, '#D8323C', '') + net('M58,40 Q44,56 26,62', '#8D97A5', 3))
                + net('M0,-14 L0,44 M-10,62 L10,62', '#8D97A5', 3))
    if c.mat == 'tham':  # nam trẻ thâm trầm: mí sụp, miệng mím
        return (both(el(35, 21, 9, 11, LINE, '') + el(38, 16, 3, 4, '#fff', '') + net('M19,18 Q34,9 54,16', LINE, 5) + p('M15,5 L54,-7 L56,-1 L18,11Z', c.toc, ''))
                + net('M-13,55 Q0,52 14,55'))
    if c.mat == 'mi':  # nữ kiều mị: mi cong, má hồng, môi đỏ cười
        return (both(el(36, 22, 9.5, 12, LINE, '') + el(39, 17, 3.2, 4.2, '#fff', '') + net('M20,16 Q34,4 52,11 L61,3 M52,11 L60,11', LINE, 4) + net('M24,-5 Q38,-14 53,-7') + el(57, 44, 12, 7, '#F2A9A0', ''))
                + p('M-13,52 Q-5,49 0,52 Q5,49 13,52 Q0,68 -13,52Z', c.moi, ''))
    if c.mat == 'vo_cam':  # khôi lỗi: mắt ngân quang, mặt đờ đẫn
        return both(el(35, 20, 13, 14, '#8FA0B4') + el(35, 20, 8, 9, '#EFF5FC', '') + net('M22,-5 L49,-5')) + net('M-12,55 L12,55')
    if c.mat == 'may_kiem':  # ma tộc: mày kiếm xếch tới thái dương, mắt màu
        may = 'M16,2 L78,-30 L58,-6 L19,10Z' if c.may != 'ngan' else 'M17,0 L56,-13 L55,-6 L20,7Z'
        return both(el(36, 23, 11, 12, LINE, '') + el(36, 24, 8, 9.5, c.mong, '') + el(36, 24, 3, 5, LINE, '') + el(39, 19, 2.6, 3.4, '#fff', '') + net('M20,17 Q36,8 56,14', LINE, 5) + p(may, c.toc, '')) \
            + net('M-13,55 Q0,51 13,55' if c.may != 'ngan' else 'M-12,54 Q4,60 16,49')
    if c.mat == 'ngac':  # hung dữ: mắt vàng con ngươi dọc, mũi bè, miệng rộng răng nhọn
        return (both(el(38, 14, 13, 11, '#E3B53A') + el(38, 14, 3, 9, LINE, '') + p('M14,6 L58,-16 L62,-4 L20,12Z', c.toc, '') + net('M8,34 L13,38', LINE, 5))
                + p('M-44,50 Q0,42 44,50 Q34,74 0,74 Q-34,74 -44,50Z', '#4A1F22') + p('M-38,49 L-30,60 L-23,48 L-15,59 L-7,47 L0,58 L7,47 L15,59 L23,48 L30,60 L38,49Z', '#F1EBDC', ''))
    if c.mat == 'kep':  # mắt kép xanh biếc, chia ô
        return (both('<g transform="rotate(-14 38 20)">' + el(38, 20, 20, 15, '#3FC7A4') + net('M24,14 L52,26 M24,26 L52,14 M38,6 L38,34', '#1D7F6B', 2.5) + el(31, 13, 4, 3, '#E4FFF6', '') + '</g>')
                + net('M-12,57 L12,57'))
    if c.mat == 'tho':  # nửa mặt kim loại, mắt mũi to, răng nanh
        return (both(el(38, 14, 19, 19, '#FBF6E6') + el(36, 16, 8, 9, LINE, '') + p('M12,-6 L62,-22 L64,-8 L18,6Z', c.toc)) + el(0, 38, 17, 11, '#A8764F') + net('M-32,60 Q0,70 32,60'))
    if c.mat == 'mu':  # bé gái mắt xám trắng như mù, cười như không cười
        return both(el(36, 22, 12, 14, '#D9DAD8') + net('M22,10 Q36,0 52,9 L57,4') + net('M25,-11 Q38,-17 50,-12')) + net('M-16,52 Q2,66 18,48', '#1A161B', 4)
    if c.mat == 'lanh':  # nữ lạnh lùng: mí sụp, mắt màu, môi đậm
        return (both(el(36, 23, 10, 12, LINE, '') + el(36, 25, 7, 8.5, c.mong, '') + el(39, 19, 3, 4, '#fff', '') + net('M20,17 Q34,8 52,14 L60,6', LINE, 5) + net('M24,-6 Q38,-14 52,-12'))
                + p('M-10,54 Q-4,50 0,53 Q4,50 10,54 Q0,63 -10,54Z', c.moi, ''))
def rau_rieng(c):
    if c.rau_kieu in RAU: return RAU[c.rau_kieu](c)
    if c.rau_kieu == 'ba_xich':  # râu ba xích, dài quá đai
        return (p('M-32,68 C-34,110 -30,170 0,236 C30,170 34,110 32,68 C20,78 -20,78 -32,68Z', c.rau) + net('M-13,92 Q-14,140 -4,186 M12,92 Q14,136 5,176', '#94989F', 3)
                + both(p('M2,42 C18,40 34,50 40,82 C28,68 12,58 2,52Z', c.rau)))
    if c.rau_kieu == 'chom': return p('M-26,74 Q0,86 26,74 Q22,108 0,126 Q-22,108 -26,74Z', c.rau)  # chòm râu dưới cằm
    if c.rau_kieu == 'dai':
        return p('M-40,64 C-34,84 -36,128 -4,176 C30,134 36,88 40,62 C24,72 -24,74 -40,64Z', c.rau) + net('M-14,86 Q-14,116 -5,142 M12,86 Q12,112 4,134', '#B9B6AA', 3) \
            + both(p('M0,44 C16,40 36,48 46,78 C30,66 14,60 0,54Z', c.rau))
    return p('M-13,72 Q0,78 13,72 L7,92 L3,86 L-1,104 L-5,88 L-9,92Z', c.rau, '')  # vài cọng râu ngắn dưới cằm

def back_hair(c, cy, r, n):
    if c.kieu == 'ghep': return at(cy, r, SAU_TOC[c.sau](c, n))
    if c.kieu == 'mai':  # tóc buộc thấp, đuôi dài vắt sau vai phải
        return at(cy, r, p('M20,60 C66,60 90,82 98,118 C106,150 100,176 104,204 C84,196 74,180 70,158 C64,126 48,100 20,96Z', c.toc)
                  + p('M-98,-20 L-100,52 L-86,46 L-82,74 L-62,66 L62,66 L82,74 L86,46 L100,52 L98,-20Z', c.toc))
    if c.kieu == 'trum': return at(cy, r, p('M-118,-10 C-124,50 -104,100 -70,112 L70,112 C104,100 124,50 118,-10Z', c.ao_d))
    if c.kieu == 'non': return at(cy, r, p('M-94,-10 L-104,60 L-86,52 L-84,88 L-60,74 L60,74 L84,88 L86,52 L104,60 L94,-10Z', c.toc))
    if c.kieu in ('bui_nu', 'dao_si'): return ''
    if c.kieu == 'bim': return at(cy, r, both(p('M70,30 C112,50 116,90 104,120 C112,146 104,170 92,190 C78,172 74,150 82,124 C66,96 60,60 56,40Z', c.toc) + p('M80,118 L108,122 L106,134 L78,130Z', c.dai)))
    if c.kieu == 'khan':
        return at(cy, r, p(f'M-112,-20 C-128,60 -124,{n-30} -112,{n+20} Q0,{n+40} 112,{n+20} C124,{n-30} 128,60 112,-20Z', c.khan_d) + p('M-96,20 C-110,70 -92,100 -98,140 L98,140 C92,100 110,70 96,20Z', c.toc))
    if c.kieu == 'vat_vai': return at(cy, r, p('M-98,-20 C-106,40 -96,84 -66,100 L66,100 C96,84 106,40 98,-20Z', c.toc))
    if c.kieu == 'duoi_ngua':
        return at(cy, r, p('M-2,-112 C20,-172 96,-172 128,-112 C156,-56 150,20 168,66 C138,56 124,36 118,12 C116,40 122,58 128,74 C92,56 88,0 78,-40 C66,-80 34,-92 -2,-112Z', c.toc))
    if c.kieu == 'xu':  # tóc xù ngắn, ngọn tua tủa
        return at(cy, r, p('M-96,-60 L-128,-34 L-112,-22 L-136,14 L-112,20 L-126,58 L-98,58 L-96,92 L-60,84 L60,84 L96,92 L98,58 '
                           'L126,58 L112,20 L136,14 L112,-22 L128,-34 L96,-60Z', c.toc))
    return at(cy, r, p(f'M-100,-20 C-112,40 -104,{n-40} -78,{n} Q0,{n+22} 78,{n} C104,{n-40} 112,40 100,-20Z', c.toc))
def head(c, cy, r):
    s = phu(c, NEN_DAU)
    if c.kieu == 'ghep': s += DINH[c.dinh](c)
    if c.kieu == 'bui_vang': s += p('M-30,-104 C-58,-122 -54,-160 -22,-162 C-8,-178 26,-174 32,-158 C58,-152 54,-118 30,-104Z', c.toc) + net('M-22,-162 C-26,-146 -14,-134 2,-134 M32,-158 C34,-146 28,-138 18,-134', '#5A5560', 3)
    if c.kieu == 'bui_nu': s += p('M-34,-104 C-70,-128 -62,-176 -14,-180 C30,-190 72,-160 62,-124 C58,-110 48,-104 36,-102Z', c.toc) + net('M-40,-132 C-20,-160 24,-164 46,-140', '#5A5560', 3)
    if c.kieu == 'bui': s += el(0, -138, 36, 33, c.toc)
    if c.kieu == 'hai_bui': s += both(el(72, -98, 33, 31, c.toc))
    if c.kieu == 'dao_si': s += el(0, -130, 28, 26, c.toc)
    if c.kieu in ('lao', 'quan'): s += el(0, -130, 30, 27, c.toc)
    if c.kieu in ('tram', 'tram_don'): s += p('M-44,-104 C-74,-150 -30,-186 8,-168 C44,-190 78,-142 40,-104Z', c.toc) + net('M8,-168 C-10,-150 -8,-128 4,-112', '#5B4C78', 3)
    if c.kieu == 'doi':  # hai vòng tóc kiểu cung trang
        s += both(p('M10,-108 C4,-168 40,-190 62,-170 C84,-150 72,-112 46,-98Z M30,-116 C28,-146 42,-160 52,-150 C60,-140 54,-122 42,-112Z', c.toc, S+' fill-rule="evenodd"'))
    if c.ho:
        s += both(p('M22,-104 C44,-132 74,-152 104,-160 C114,-126 114,-88 100,-46Z', c.toc) + p('M50,-108 C62,-122 78,-134 94,-140 C100,-118 100,-96 92,-74Z', '#F3B9B4', ''))
    else:
        s += both(el(93, 16, 13, 17, c.da))
    s += p('M-92,-10 C-92,58 -52,92 0,92 C52,92 92,58 92,-10 C92,-70 50,-100 0,-100 C-50,-100 -92,-70 -92,-10Z', c.da)
    if c.da2: s += el(93, 16, 13, 17, c.da2) + p('M0,-100 C50,-100 92,-70 92,-10 C92,58 52,92 0,92Z', c.da2)  # nửa mặt kim loại, nằm dưới tóc
    if c.kieu == 'ghep': s += MAI[c.mai](c) + CAI[c.cai](c)
    elif c.kieu == 'xu':
        s += p('M-94,30 C-108,-10 -110,-40 -104,-56 L-112,-86 L-84,-88 L-78,-118 L-46,-108 L-26,-136 L0,-114 L26,-136 L46,-108 L78,-118 L84,-88 '
               'L112,-86 L104,-56 C110,-40 108,-10 94,30 C86,10 84,-8 76,-26 L54,-40 L36,-28 L16,-48 L-6,-30 L-28,-48 L-48,-28 L-76,-26 C-84,-8 -86,10 -94,30Z', c.toc)
    elif c.kieu == 'non':
        s += p('M-90,40 L-104,-30 L0,-90 L104,-30 L90,40 L78,-4 L-78,-4Z', c.toc)
    elif c.kieu == 'mai':  # mái lệch, lọn nhọn
        s += p('M-86,52 C-104,24 -112,-10 -104,-40 C-94,-92 -52,-120 4,-120 C56,-118 94,-92 104,-40 C110,-14 106,8 94,24 C92,4 88,-14 78,-30 C66,-44 54,-54 44,-70 '
               'C42,-46 30,-22 8,-6 C12,-20 14,-32 12,-44 C2,-22 -18,-4 -40,4 C-32,-8 -28,-20 -28,-32 C-40,-14 -56,-4 -72,0 C-78,14 -80,34 -86,52Z', c.toc)
    elif c.kieu in ('lao', 'quan', 'trum'):  # chải ngược, trán cao; `quan` có chóp tóc giữa trán
        s += p('M-90,58 C-104,30 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,30 90,58 C84,30 84,-2 78,-22 '
               + ('C60,-52 26,-62 0,-34 C-26,-62 -60,-52 -78,-22' if c.kieu != 'lao' else 'C58,-66 24,-74 0,-72 C-24,-74 -58,-66 -78,-22') + ' C-84,-2 -84,30 -90,58Z', c.toc)
    elif c.nu:  # rẽ ngôi giữa, hai lọn mai dài
        s += p('M-88,92 C-108,40 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 108,40 88,92 '
               'C74,60 82,20 72,-6 C46,-16 14,-40 0,-72 C-14,-40 -46,-16 -72,-6 C-82,20 -74,60 -88,92Z', c.toc)
    else:
        s += p('M-90,64 C-104,30 -112,-10 -104,-40 C-94,-92 -52,-118 0,-118 C52,-118 94,-92 104,-40 C112,-10 104,30 90,64 '
               'C82,40 82,10 74,-12 C48,-18 10,-34 -16,-66 C-26,-38 -50,-18 -74,-10 C-82,10 -82,40 -90,64Z', c.toc)
    if c.kieu == 'bui':
        s += f'<path d="M-56,-122 L56,-130" stroke="{GOLD}" stroke-width="7" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
        s += f'<rect x="-25" y="-122" width="50" height="17" rx="6" fill="{c.ao}" {S}/>'
    if c.kieu == 'bui_vang': s += p('M-32,-118 Q0,-128 32,-118 L30,-104 Q0,-113 -30,-104Z', GOLD)
    if c.kieu == 'bui_nu': s += net('M-66,-104 L74,-134', GOLD, 7)
    if c.kieu == 'khan':  # khăn trùm, vương miện bạc
        s += p('M-104,84 C-134,20 -124,-134 0,-136 C124,-134 134,20 104,84 L88,70 C104,10 96,-66 0,-94 C-96,-66 -104,10 -88,70Z', c.khan)
        s += p('M-62,-74 Q-34,-94 -14,-98 L0,-122 L14,-98 Q34,-94 62,-74 L56,-62 Q28,-80 0,-82 Q-28,-80 -56,-62Z', '#DCE3E8') + el(0, -96, 7, 8, '#3FB5B0', '')
    if c.kieu == 'duoi_ngua': s += p('M-26,-128 L26,-132 L30,-106 L-24,-102Z', c.dai)
    if c.kieu == 'lao': s += net('M-46,-122 L46,-130', '#6E4A35', 7)
    if c.kieu == 'quan': s += net('M-58,-124 L58,-124', '#A5A7AA', 7) + p('M-30,-104 L-34,-134 Q0,-150 34,-134 L30,-104 Q0,-112 -30,-104Z', '#6C6E73') + el(0, -124, 6, 8, '#B3263A', '')
    if c.kieu == 'tram_don': s += net('M-62,-96 L70,-150', '#BFE3F7', 7)
    if c.kieu == 'hai_bui': s += both(net('M54,-78 Q70,-66 88,-72', c.dai, 7))
    if c.kieu == 'dao_si': s += p('M-24,-118 L24,-118 L26,-102 Q0,-110 -26,-102Z', c.dai)
    if c.kieu == 'tram':
        s += net('M-62,-96 L70,-150', GOLD, 7) + ''.join(el(-58+15*x, -92+15*y, 9, 9, '#D9B8F5') for x, y in ((0, -1), (.95, -.3), (.6, .8), (-.6, .8), (-.95, -.3))) + el(-58, -92, 6, 6, GOLD, '')
    if c.kieu == 'doi':
        s += p('M-34,-98 Q0,-118 34,-98 L24,-86 L12,-94 L0,-78 L-12,-94 L-24,-86Z', GOLD) + el(0, -98, 6, 6, '#D9534F', '')
    # mặt chung; hồ yêu có mắt xếch, mũi nhỏ, ria
    if c.mat: s += mat_rieng(c)
    elif c.ho:
        s += both(f'<g transform="rotate(-6 36 20)">' + el(36, 20, 10, 12, LINE, '') + el(39, 15, 3, 4, '#fff', '') + '</g>'
                  + f'<path d="M22,16 Q36,2 54,9 L64,-1" fill="none" {S}/><path d="M26,-13 Q38,-21 52,-18" {S}/>' + el(52, 42, 11, 6, '#F2A9A0', '')
                  + f'<g stroke="{LINE}" stroke-width="2.5" stroke-linecap="round"><path d="M58,50 L98,42"/><path d="M58,58 L98,62"/></g>')
        s += p('M-7,38 L7,38 L0,46Z', '#C6453F', '')
        s += f'<path d="M-14,54 Q-7,64 0,54 Q7,64 14,54" fill="none" {S}/>'
        s += '<g transform="translate(0,-26) rotate(20) scale(.42)">' + p('M4,-26 A26,26 0 1,0 24,10 A21,21 0 0,1 4,-26Z', '#8F82BC', '') + '</g>'
    elif c.nu:
        s += both(el(35, 22, 9, 13, LINE, '') + el(38, 17, 3, 4, '#fff', '') + f'<path d="M24,12 Q36,2 50,10 L55,5" fill="none" {S}/>'
                  + f'<path d="M24,-12 Q36,-18 48,-13" fill="none" {S}/>' + el(56, 44, 12, 7, '#F2A9A0', ''))
        s += '<path d="M-10,55 Q0,63 10,55" fill="none" stroke="#C6453F" stroke-width="5" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
    elif c.rau:
        s += p('M-86,34 C-66,54 -30,46 0,46 C30,46 66,54 86,34 C98,70 82,98 62,98 C56,116 34,122 22,112 C14,124 -14,124 -22,112 C-34,122 -56,116 -62,98 C-82,98 -98,70 -86,34Z', c.rau)
        s += both(p('M0,46 C18,34 44,40 58,54 C66,60 76,54 72,42 C92,46 88,74 64,74 C40,76 18,66 0,60Z', c.rau))
        s += both(el(35, 12, 9, 12, LINE, '') + el(38, 7, 3, 4, '#fff', '') + p('M16,-4 L54,-20 L56,-10 L18,6Z', '#B9821C'))
    else:
        s += both(el(35, 20, 9, 13, LINE, '') + el(38, 15, 3, 4, '#fff', '') + f'<path d="M20,-6 L50,-9" {S}/>')
        s += f'<path d="M-11,54 Q1,60 13,53" fill="none" {S}/>'
    if c.rau and c.rau_kieu != 'ram': s += rau_rieng(c)
    if c.kieu == 'trum':  # mũ trùm: vành ngoài nhọn đỉnh, chừa khoảng mặt
        s += p('M-104,92 C-134,40 -132,-50 -92,-96 C-60,-128 -24,-132 0,-152 C24,-132 60,-128 92,-96 C132,-50 134,40 104,92 C96,98 86,94 80,84 '
               'C98,40 98,-22 72,-58 C48,-84 22,-88 0,-98 C-22,-88 -48,-84 -72,-58 C-98,-22 -98,40 -80,84 C-86,94 -96,98 -104,92Z', c.ao)
    if c.kieu == 'non':  # nón tre
        s += p('M-154,-26 Q-72,-112 0,-130 Q72,-112 154,-26 Q0,10 -154,-26Z', '#D9B871') + net('M0,-130 Q-62,-84 -84,-14 M0,-130 Q-24,-76 -30,-9 M0,-130 Q24,-76 30,-9 M0,-130 Q62,-84 84,-14 M-88,-80 Q0,-52 88,-80', '#A98645', 3)
    return at(cy, r, s + phu(c, DAU))
def collar(c, w, y, d):
    b = w*.42
    band = lambda x1, y1, x2, y2: (f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{LINE}" stroke-width="{b+7}"/>'
                                   f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{c.vien}" stroke-width="{b}"/>')
    return band(-w, y, w*.1, y+d*.62) + band(w, y, -w*.42, y+d)
def dai_vien(c, d, b=13):  # dải viền có nét bao
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="{b+7}"/><path d="{d}" fill="none" stroke="{c.vien}" stroke-width="{b}"/>'
def co_ao(c):  # kiểu cổ áo khung A
    k = c.co_ao
    vong = p('M-46,-205 Q0,-150 46,-205 L54,-194 Q0,-130 -54,-194Z', c.vien)
    if k == 'tron': return vong                                   # cổ tròn
    if k == 'lech': return p('M16,-170 Q30,-158 30,-126 L42,-130 Q42,-164 30,-178Z', c.vien) + vong  # võ phục cài lệch
    if k == 'v': return p('M-40,-208 L0,-134 L40,-208Z', c.da) + dai_vien(c, 'M-42,-210 L0,-136 L42,-210', 11)       # chữ V cân
    if k == 'ho': return p('M-46,-206 L-20,-112 L20,-112 L46,-206Z', c.da)                              # phanh ngực
    if k == 'ngang': return p('M-46,-208 Q-46,-178 -43,-164 L43,-164 Q46,-178 46,-208Z', c.da) + p('M-44,-172 Q0,-164 44,-172 L44,-158 Q0,-150 -44,-158Z', c.vien)  # cung trang ngang ngực
    if k == 'dung': return net('M0,-170 L0,-122') + both(p('M0,-186 L0,-154 L-54,-184 L-62,-214Z', c.vien))  # cổ đứng
    if k == 'choang': return net('M0,-190 L0,-122') + el(0, -168, 9, 9, c.vien)                        # áo trùm cài khuy
    return collar(c, 32, -204, 74)
def pouch(c, x, y, k=1):
    if c.tui: return f'<g transform="translate({x},{y}) scale({k})">' + p('M-7,0 C-22,12 -18,34 0,34 C18,34 22,12 7,0Z', GOLD) + '</g>'
    if c.nu: return f'<g transform="translate({x-14},{y}) scale({k})">' + p('M-5,0 L-9,46 L0,40 L9,46 L5,0Z', c.dai) + '</g>'
    return ''
def belt(c, w, y, h): return f'<rect x="{-w}" y="{y}" width="{2*w}" height="{h}" rx="3" fill="{c.dai}" {S}/>'

def duoi(c, k=1):  # đuôi hồ ly, xoè bên phải sau lưng
    if not c.ho: return ''
    return f'<g transform="scale({k})">' + p('M40,-20 C90,8 150,-14 152,-76 C154,-124 128,-150 134,-190 C96,-170 88,-130 92,-100 C94,-70 74,-60 40,-60Z', '#FCFBFE') \
        + p('M134,-190 C96,-170 88,-134 91,-112 L104,-122 L112,-106 L124,-120 L136,-108 L142,-124 C136,-146 130,-164 134,-190Z', c.toc) + '</g>'
def co_long(c, y, w):  # cổ áo lông trắng
    if not c.ho: return ''
    d = f'M{-w},{y-14} ' + ' '.join(f'Q{x0},{y1} {x1},{y2}' for x0, y1, x1, y2 in
        [(-w-16, y+8, -w*.72, y+16), (-w*.6, y+36, -w*.3, y+27), (-w*.12, y+48, 0, y+32), (w*.12, y+48, w*.3, y+27), (w*.6, y+36, w*.72, y+16), (w+16, y+8, w, y-14)])
    return p(d+'Z', '#FFFFFF')
def ghep(c, cy, co, r, n, than, k=1):  # co: y của cổ; vóc lớn chỉ phóng thân, đầu giữ cỡ
    sx, sy = c.vai; cy += co*(sy-1)
    return phu(c, SAU) + duoi(c, k) + back_hair(c, cy, r, n) + f'<g transform="scale({sx},{sy})">{than}</g>' + head(c, cy, r*getattr(c, 'dau', 1)) + phu(c, TRUOC)
def bap(c, d): return f'<path d="{d}" fill="none" {S}/>' if c.tran else ''

def bez(P, t):  # chia đường cong bậc 3 tại t: trả (điểm, 2 điểm điều khiển của nửa đầu)
    m = lambda a, b: (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t)
    a, b, d = m(P[0], P[1]), m(P[1], P[2]), m(P[2], P[3])
    e, g = m(a, b), m(b, d)
    return m(e, g), a, e
HONG_A = [(46, -205), (66, -180), (88, -70), (100, -16)]  # mép thân bên phải
def x_hong(y): return next(q[0] for q in (bez(HONG_A, t/400)[0] for t in range(401)) if q[1] >= y)
def dai_eo(c, y1, y2):  # đai chạy hết hai mép hông, hơi võng theo thân
    a, b = x_hong(y1), x_hong(y2)
    return p(f'M{-a},{y1} Q0,{y1+9} {a},{y1} L{b},{y2} Q0,{y2+9} {-b},{y2}Z', c.dai) + (la_ky(a, b, y1, y2) if (y1, y2) == (-95, -70) else '')

# Chữ ký của bộ: phiến lá (hoa văn lá trên Chưởng Thiên Bình, ch. 11–12) giấu trên đai, nhìn qua như thớ dây lưng xoắn.
# Lá to, nghiêng trái: đầu trên chạm viền trên đai gần mép hông phải, đầu dưới chạm viền dưới đúng chỗ dải đai thõng (x=38).
# Bụng lá phình lệch kiểu vặn xoắn để nằm gọn trong đai; viền đen 4px, gân chữ S nhẹ 3px. User chốt 2026-12-23.
def la_ky(a, b, y1, y2, x_tren=72, x_duoi=38, w=18):
    mep = lambda x, y, r: y + 2 * ((x / r + 1) / 2) * (1 - (x / r + 1) / 2) * 9  # y viền đai (Q võng 9) tại x
    ax, ay, bx, by = x_tren, mep(x_tren, y1, a), x_duoi, mep(x_duoi, y2, b)
    dx, dy = bx - ax, by - ay; d = (dx*dx + dy*dy) ** .5; nx, ny = -dy / d * w, dx / d * w
    if ny < 0: nx, ny = -nx, -ny  # n luôn chỉ phía dưới trục
    q = lambda k, s: f'{ax + dx*k + nx*s:.1f},{ay + dy*k + ny*s:.1f}'
    A, B = f'{ax:.1f},{ay:.1f}', f'{bx:.1f},{by:.1f}'
    return (f'<g fill="none" stroke="{LINE}" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M{A} C{q(.45, -1)} {q(.85, -1)} {B} C{q(.55, 1)} {q(.15, 1)} {A}Z" stroke-width="4"/>'
            f'<path d="M{A} C{q(.35, .18)} {q(.65, -.18)} {B}" stroke-width="3"/></g>')
def A(c):
    # tay áo mọc liền từ cổ vai: kẻ mép ngoài và nét trong dừng ở nách, không kẻ lên vai
    ngoai = [(45, -205), (78, -190), (105, -130), (89, -99)]
    dd = 'M45,-205 C78,-190 105,-130 89,-99 C70,-84 28,-86 0,-92'
    trong = 'C22,-122 40,-129 46,-148 C50,-166 47,-188 40,-206'
    net = lambda d: f'<path d="{d}" fill="none" {S}/>'
    sl = p(dd + ' L0,-122 ' + trong + 'Z', c.da if c.tran else c.ao, '')
    if c.tran:
        q, a, e = bez(ngoai, .5)
        sl += p(f'M45,-205 C{a[0]},{a[1]} {e[0]},{e[1]} {q[0]},{q[1]} Q66,-140 47,-152 L42,-153 C45,-168 42,-188 37,-206Z', c.ao, '')
        sl += net(f'M{q[0]},{q[1]} Q66,-140 47,-152') + bap(c, 'M80,-132 Q69,-122 74,-110')
    sl += net(dd) + net('M0,-122 C22,-122 40,-129 47,-152')
    if getattr(c, 'tay', None): sl = sl.replace(f'fill="{c.ao}"', f'fill="{c.tay}"')  # tay áo khác màu thân
    tay = both(sl) if not c.da2 else sl.replace(c.da, c.da2) + f'<g transform="scale(-1,1)">{sl}</g>'  # da2: nửa thân kim loại
    return ghep(c, -280, -205, 100, 190, both(el(34, -6, 27, 13, c.giay))
        + p('M-46,-205 C-66,-180 -88,-70 -100,-16 Q0,8 100,-16 C88,-70 66,-180 46,-205Z', c.ao)
        + fold(c, 'M-34,-46 L-40,-18', 'M34,-46 L40,-18') + (''.join(AO_LOT[x](c) for x in c.lot.split('+')) if c.lot else '') + co_ao(c) + dai_eo(c, -95, -70)
        + pouch(c, 52, -66, .9) + tay + el(0, -107, 17, 13, c.da) + (AO_NGOAI[c.ngoai](c) if c.ngoai else '') + co_long(c, -186, 58))
def C(c):
    arm = p('M44,-256 C76,-250 98,-190 106,-134 L62,-124 C60,-160 54,-190 44,-206Z', c.da if c.tran else c.ao) + (p('M42,-260 C68,-256 84,-232 92,-204 L48,-192Z', c.ao) if c.tran else '') + bap(c, 'M88,-186 Q74,-176 78,-162') + p('M106,-134 L62,-124 L63,-138 L104,-148Z', c.vien)
    return ghep(c, -334, -262, 80, 210, both(p('M12,-44 L12,-12 L46,-12 L44,-44Z', c.ao_d) + el(32, -9, 25, 13, c.giay))
        + both(el(85, -120, 15, 16, c.da))
        + p('M-48,-262 C-58,-220 -54,-180 -54,-160 L-84,-34 Q0,-16 84,-34 L54,-160 C54,-180 58,-220 48,-262Z', c.ao)
        + fold(c, 'M-26,-122 L-40,-40', 'M26,-122 L40,-40') + both(arm) + collar(c, 28, -260, 86)
        + belt(c, 56, -164, 24) + pouch(c, 34, -140) + co_long(c, -246, 54), 1.15)
def F(c):
    arm = p('M78,-122 C112,-112 118,-76 98,-62 C78,-52 48,-58 30,-66 L36,-92 C52,-88 66,-90 72,-98Z', c.da if c.tran else c.ao) + (p('M72,-128 C92,-122 106,-108 108,-94 L72,-92Z', c.ao) if c.tran else '')
    return ghep(c, -222, -140, 112, 96, p('M-84,-140 C-94,-90 -96,-50 -96,-16 Q-96,0 -76,3 Q0,12 76,3 Q96,0 96,-16 C96,-50 94,-90 84,-140Z', c.ao)
        + p('M-96,-20 Q0,-4 96,-20 L96,-14 Q96,0 76,3 Q0,12 -76,3 Q-96,0 -96,-14Z', c.vien)
        + collar(c, 34, -134, 62) + p('M-94,-60 Q0,-46 94,-60 L95,-42 Q0,-28 -95,-42Z', c.dai)
        + both(arm) + el(0, -78, 32, 15, c.da) + pouch(c, 58, -42, .8) + co_long(c, -122, 74))

def nhan(ten):  # phần trong ngoặc xuống dòng hai, chữ co theo độ dài để không đè ô bên
    a, _, b = ten.partition(' (')
    co = lambda s, m: min(m, 640 / max(len(s), 1))
    return (f'<text y="60" font-size="{co(a, 26):.3g}" font-weight="700" fill="#2A2E33">{a}</text>'
            + (f'<text y="84" font-size="{co(b, 19):.3g}" fill="#5C5F5E">({b}</text>' if b else ''))
def bang(ds, cot=4, W=380, H=620):  # bảng khung A
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*cot} {H*-(-len(ds)//cot)}" font-family="Noto Sans, Arial, sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F3EFE4"/>'
    for i, c in enumerate(ds):
        o += (f'<g transform="translate({W*(i%cot) + W/2},{H*(i//cot) + 520})"><ellipse rx="{112*c.vai[0]}" ry="14" fill="#D8D1BF"/><g transform="scale({c.co})">{A(c)}</g>'
              f'{nhan(c.ten)}</g>')
    return o + '</svg>'

if __name__ == '__main__':
    W, H = 380, 660
    khung = [('A', 'Búp bê', A), ('C', 'Chibi cân đối', C), ('F', 'Trụ lùn', F)]
    o = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*4} {H*3}" font-family="Noto Sans, Arial, sans-serif" text-anchor="middle"><rect width="100%" height="100%" fill="#F3EFE4"/>'
    for j, (k, tk, f) in enumerate(khung):
        for i, c in enumerate(NV[:4]):
            o += (f'<g transform="translate({W*i + W/2},{H*j + 550})"><ellipse rx="{112*c.vai[0]}" ry="14" fill="#D8D1BF"/>{f(c)}'
                  f'<text y="56" font-size="25" font-weight="700" fill="#2A2E33">{k} · {c.ten}</text>'
                  f'<text y="86" font-size="18" fill="#5C5F5E">{c.ta}</text></g>')
    pathlib.Path(__file__).with_name('nhan-vat.svg').write_text(o+'</svg>', encoding='utf8')

    pathlib.Path(__file__).with_name('khung-a.svg').write_text(bang(NV), encoding='utf8')
