"""Lô 4-43: bí cảnh Thiên Đỉnh, Hoàng Tuyền Quỷ Vương, Hung Tư Vương (2213-2372)."""
from dot4 import aura_ngon
from thu7 import *


def quy_phong():
    """2213: quỷ phong biến ảo từ ánh sáng xanh, "lớn cỡ nắm đấm", trên đầu "hoa văn giống như hình mặt quỷ", "thân hình cũng như ẩn như hiện". Ong xanh trong mờ, mặt quỷ khắc trên trán."""
    mat_quy = d.doi_(p('M6,-222 L26,-232 L22,-214 Q12,-210 6,-222Z', '#0F3D2C', 0)) + p('M-20,-206 L-12,-202 L-6,-207 L0,-201 L6,-207 L12,-202 L20,-206 Q14,-192 0,-191 Q-14,-192 -20,-206Z', '#0F3D2C', 0)
    s = ong_chinh('#5FC79A', '#23664C', '#DDF8EA', '#E8463C', LONG='#C8F2DA', GAN='#8CCDB0', tren=G.dat(0, -84, .62, mat_quy))
    return nhoe(ma('qp'), e(0, -150, 150, 120, '#8FF0C0', 0), .5, 18) + f'<g opacity=".84">{bo_bong(s)}</g>'


def quy_vuong():
    """2268: tám biến ảo từ Hoàng Tuyền Quỷ Vương, "tám con quỷ đen như mực", mặt xanh nanh vàng, cầm cốt xoa, cốt bổng. Vẽ theo biến ảo, một con cầm cốt xoa."""
    q = dau_quy('#4E8F78', '#FFD23A', toc=toc_ru('#23232B'), sung=hai_sung('#D9D2BC'), rang_='#E8C04A')
    s = d.nguoi('#3A3C46', '#3A3C46', '#7A5A3A', '#3A3C46', q, vuot='#D9D2BC', to_tay=1.25, cam=dinh_ba('#E4DDC8', '#EFE9D6'), nam=0, cam_truoc=True)
    return nhoe(ma('qv'), p('M-90,-10 C-186,-60 -150,-290 0,-326 C150,-290 186,-60 90,-10 C40,0 -40,0 -90,-10Z', '#3B3A48', 0), .42, 16) + s


def quy_dau():
    """2282: cự hoa trong vườn hoa cấm chế hóa thành quỷ đầu, mặt xanh nanh vàng, ma khí. Một đầu quỷ bay, khói đen nhòe phía sau, không bóng đất."""
    a, b = toc_ru('#2A2932')
    m = d.mat_ng('#FF4A3A', lom='#141A18') + d.rang(40, 60, 42, '#E8C04A') + n_('M-8,30 Q0,36 8,30 M-60,-52 L-24,-34 M60,-52 L24,-34', 6)
    khoi = nhoe(ma('qd'), p('M-150,-190 C-160,-300 -60,-350 10,-340 C110,-340 170,-260 146,-170 C130,-100 70,-90 40,-40 C10,-80 -40,-70 -70,-90 C-120,-110 -146,-140 -150,-190Z', '#33303F', 0), .7, 14)
    return khoi + G.dat(0, 30, 1.12, d.dau_nguoi('#4FA080', m + b + hai_sung('#8A7A5A'), sau=a, y=-196))


def kl_cat():
    """2282: "khôi lỗi màu vàng đất cao lớn" chui từ lòng đất, cầm thương đao kiếm, cung nỏ. Đồng sỉn ngả vàng đất, một con cầm đao, một con cầm thương phía sau, chân lấp trong cát."""
    b = dict(sam='#5A4522', dam='#8C6C38', vua='#AD8848', sang='#CDA965', vien='#DCC07C')
    cat_ = lambda x, y, k: G.dat(x, y, k, p('M-118,12 C-104,-20 -64,-14 -44,-30 C-18,-40 14,-26 40,-34 C72,-34 96,-14 118,12Z', '#DDBE80', 3.4) + n_('M-74,-2 Q-50,-14 -26,-4 M10,-10 Q36,-20 62,-6', 3, '#A98444'))
    mu = p('M-98,4 C-104,-76 -56,-114 0,-114 C56,-114 104,-76 98,4 L78,-20 Q0,-46 -78,-20Z', b['vua'], VD)
    return G.dat(-84, -96, .76, bo_bong(kl_nguoi(b, mu=mu, cam=d.giao_dai('#6E4A2C', '#B8B4A0'), nam=0))) + cat_(-84, -90, .8) + G.dat(50, -4, .98, bo_bong(kl_nguoi(b, mu=mu, cam=d.dao_dai('#C6C2AE', b['dam']), nam=16))) + cat_(50, 2, 1)


def kl_cao():
    """2286: tượng gỗ người đầu hồ ly biến thành "khôi lỗi cáo đỏ năm đuôi", quét đuôi ra màn sáng đỏ thẫm. Đồng sỉn ngả đỏ, năm đuôi xòe quanh hông."""
    b = dict(sam='#4E2418', dam='#7E3C28', vua='#9C4E34', sang='#B8654A', vien='#D0A05C')
    dd = d.duoi_bong(b['sang'], b['dam'])
    dd += p('M138,-272 C146,-262 154,-250 157,-238 L148,-244 L142,-232 L135,-244 L126,-238 C128,-252 132,-262 138,-272Z', b['vien'], 3)
    them = ''.join(f'<g transform="rotate({g} 126 -166) translate(126,-166) scale({k}) translate(-126,166)">{dd}</g>' for g, k in ((-52, 1.02), (50, .84), (-27, 1.12), (25, .98)))
    s = kl_soi(b, sau=them)
    return nhoe(ma('kc'), p('M-20,-120 C0,-300 110,-370 172,-296 C190,-220 186,-90 160,-30 C110,-10 20,-20 -20,-120Z', '#D8404A', 0), .34, 16) + s


def cu_nhan_bang():
    """2287: hơn mười "Cự Nhân màu lam" to như núi nhỏ, lấy băng tuyết làm áo giáp, vũ khí. Da lam, giáp vai và chùy bằng băng."""
    BG, BD = '#DDF3FC', '#9CCBE4'
    m = d.mat_ng('#F2FBFF', lom='#1F4A70') + n_('M-26,56 Q0,46 26,56', 5) + p('M-94,-14 L-78,-58 L-58,-34 L-40,-86 L-16,-50 L0,-112 L16,-50 L40,-86 L58,-34 L78,-58 L94,-14 C60,-40 -60,-40 -94,-14Z', BG, VD)
    ao = p('M-52,-150 L-20,-138 L0,-150 L20,-138 L52,-150 L46,-92 L20,-80 L0,-92 L-20,-80 L-46,-92Z', BG, 3.6) + n_('M-24,-128 L-10,-104 M18,-126 L8,-102', 3, BD)
    vai = d.doi_(p('M40,-164 L56,-190 L68,-168 L88,-178 L90,-146 L66,-130 L44,-142Z', BG, 3.4) + n_('M56,-172 L62,-148', 2.6, BD))
    chuy = d.gay(84, 4, 84, -146, 9, BD) + p('M52,-150 L60,-200 L84,-224 L112,-202 L118,-154 L86,-136Z', BG, 3.6) + p('M66,-190 L84,-206 L80,-168Z M92,-160 L108,-190 L110,-160Z', '#FFFFFF', 0)
    s = d.nguoi('#5E9CCB', '#5E9CCB', '#3E6E9C', '#5E9CCB', d.dau_nguoi('#5E9CCB', m), cam=chuy, nam=0, to_tay=1.3, them=ao + vai)
    return G.dat(0, 0, 1.08, s)


def kl_huyet():
    """2291: bốn khôi lỗi mặc huyết giáp trong điện Thiên Đỉnh, giáp "vẫn sáng loáng", tay cầm cự chùy, cự kiếm. Hai con so le, giáp ngả huyết."""
    b = d.HUYET
    mu = p('M-98,4 C-104,-76 -56,-114 0,-114 C56,-114 104,-76 98,4 L78,-20 Q0,-46 -78,-20Z', '#8E2F2C', VD) + p('M-12,-110 L0,-146 L12,-110Z', b['vien'], 4)
    b2 = {**b, 'vua': '#8E2F2C', 'dam': '#63211F'}
    kiem = p('M74,-84 L74,-226 L84,-248 L94,-226 L94,-84Z', '#C4C0B4', 3.4) + n_('M84,-92 L84,-228', 2.8, '#8C887C') + p('M58,-92 L110,-92 L106,-80 L62,-80Z', b['vien'], 3.2) + d.gay(84, -80, 84, -44, 6, '#4A2A22')
    chuy = d.gay(84, -20, 84, -160, 7, '#4A2A22') + p('M50,-206 L118,-206 L122,-158 L46,-158Z', '#8C887C', 3.6) + n_('M50,-192 L118,-192 M48,-172 L120,-172', 3, b['vien'])
    return G.dat(-104, -96, .76, kl_nguoi(b2, mu=mu, cam=kiem, nam=0)) + G.dat(58, 0, .94, kl_nguoi(b2, mu=mu, cam=chuy, nam=0, cam_truoc=True))


def huyet_sat():
    """2292: Huyết Sát Thi, hài cốt khổng lồ của Thiên Vu bị xích huyết sắc quấn, hai mắt lửa xanh, phun huyết hà. Bộ xương ngả đỏ, xích vắt chéo ngực, vết khâu trên trán."""
    xich = lambda x1, y1, x2, y2, n: ''.join(G.dat(x1 + (x2 - x1) * i / (n - 1), y1 + (y2 - y1) * i / (n - 1), 1, e(0, 0, 11, 6.5, 'none', 7.4) + e(0, 0, 11, 6.5, 'none', 3.8).replace('#2A2E33', '#C2323A'), 41) for i in range(n))
    s = bo_xuong('#E3CFC0', '#6CF0A0', toi='#2A1418', lo='#E6FFF0', them_dau=d.vet_khau(44, -62, .8, 42, '#9C6A5C'))
    s = G.dat(0, 0, 1.12, s + xich(-46, -152, 40, -78, 7))
    return nhoe(ma('hs'), p('M-90,-10 C-190,-60 -150,-300 0,-346 C150,-300 190,-60 90,-10 C40,0 -40,0 -90,-10Z', '#B8262E', 0), .45, 16) + s


def quy_yeu():
    """2308: năm quỷ yêu màu vàng của Hung Tư Vương, tóc tím xõa ngang vai, mặt xanh nanh nhọn, mười ngón sắc bén, huyết diễm bao quanh. Vẽ một con."""
    q = dau_quy('#5E9E86', '#FF3A2E', toc=toc_xoa('#7A4AA8'))
    s = d.nguoi('#D9AE48', '#D9AE48', '#7A4A2E', '#D9AE48', q, vuot='#F2E6C0', to_tay=1.2)
    return aura_ngon(ma('qy'), 0, -2, 1.1, .94, '#D8303A', '#F07A6A') + s


def ac_quy():
    """2337: hàng trăm ác quỷ Hợp Thể kỳ từ hai lá cờ trắng bay ra, "mặt mũi hung tợn". Ba quỷ hồn so le bay, màu xám lam (tự chọn), không bóng đất."""
    return hon_ma('aq', '#8E9BB0', '#5E6A80', '#FF4A3A', -96, -118, .72, -1) + hon_ma('aq', '#A3AFC2', '#6C788E', '#FF4A3A', 100, -130, .66) + hon_ma('aq', '#B7C1D0', '#77839A', '#FF4A3A', 4, -30, .98)


def ma_lang_song_thu():
    """2372: "song thủ ma lang" kéo xe đen của vệ sĩ Ma tộc; hiểu là sói hai đầu (suy đoán). Lông đen xám, đai cổ kéo xe, không giáp để khác cự lang song đầu (1982)."""
    s = soi_nhieu('#4A4A56', '#34343E', '#7E7E8C', '#E0402E', [(-44, -154, .76, -7), (44, -154, .82, 7)])
    dai = p('M-62,-108 C-30,-86 60,-86 104,-108 L104,-92 C60,-70 -30,-70 -62,-92Z', '#7A4A30', 3.2) + ''.join(e(x, y, 4, 4, '#C8A45A', 2) for x, y in ((-34, -88), (4, -80), (44, -80), (82, -90)))
    return sang_vien(tren_minh(s, dai), '#8C8CA0')


DS = [('quỷ phong', quy_phong), ('Hoàng Tuyền Quỷ Vương', quy_vuong), ('quỷ đầu', quy_dau), ('khôi lỗi cát vàng', kl_cat), ('khôi lỗi cáo đỏ năm đuôi', kl_cao), ('Cự Nhân băng', cu_nhan_bang),
      ('khôi lỗi huyết giáp', kl_huyet), ('Huyết Sát Thi', huyet_sat), ('năm quỷ yêu màu vàng', quy_yeu), ('ác quỷ Hợp thể kỳ', ac_quy), ('ma lang song thủ', ma_lang_song_thu)]
