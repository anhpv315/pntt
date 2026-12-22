"""Bảng mẫu icon K1: nhân vật, vật phẩm, sinh vật. Lưới 24, nét 1.6, currentColor."""
from pathlib import Path
H=Path(__file__).parent
def c(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}"/>'
def p(d): return f'<path d="{d}"/>'
BODY=p('M4.5 21c.5-4.5 3.5-7 7.500-7s7 2.500 7.500 7')
MALE=c(12,8.5,4)+p('M10.300 4.900C10 3 10.800 2 12 2s2 1 1.700 2.900M8.500 3.700h7')+BODY+p('M9 14.800l3 3.700 3-3.700')
FEMALE=c(12,8.5,4)+p('M8 8.500C7 3.500 9.500 2.500 12 2.500s5 1 4 6M8 8c-.3 3-1 4.500-2.500 5.500M16 8c.3 3 1 4.500 2.500 5.500M9 6.500c2 0 4-.7 5-2')+BODY
UNK=c(12,8.5,4)+BODY
SETS={
 'Nhân vật':[('nam','Nam',MALE),('nu','Nữ',FEMALE),('chua-ro','Chưa rõ',UNK),
  ('yeu','Yêu tộc',c(12,11,4.5)+p('M8.200 8.500L6.500 2.500l5 4M15.800 8.500l1.700-6-5 4')+BODY),
  ('ma','Ma tộc',c(12,10,4)+p('M8.500 8C5 7.500 4 5 4.500 2.500 6 5 8 5.500 10 6.300M15.500 8c3.500-.5 4.500-3 4-5.500C18 5 16 5.500 14 6.300')+BODY),
  ('linh','Linh / dị tộc',c(12,9,3.500)+p('M12 1.500v1.500M5.500 4l1.200 1.200M18.500 4l-1.200 1.200M3.500 9.500h2M18.500 9.500h2')+BODY)],
 'Vật phẩm':[('phap-bao','Pháp bảo',p('M12 3l6 7-6 11-6-11zM6 10h12M9.500 10L12 3l2.500 7L12 21z')),
  ('phi-kiem','Kiếm / vũ khí',p('M20 4l-1 4-9 9-3-3 9-9zM5.500 12.500l6 6M8.500 15.500L4 20')),
  ('dan-duoc','Đan dược',p('M9 3h6M10 3v4c-3 1-5 3.500-5 7.500C5 18.500 8 21 12 21s7-2.500 7-6.500c0-4-2-6.500-5-7.500V3')+c(12,14.500,2.500)),
  ('linh-duoc','Linh dược',p('M12 21v-10M12 14C7 14 4.500 11 4.500 6.500 9.500 6.500 12 9.500 12 14zM12 11c0-4.500 2.500-7.500 7.500-7.500 0 4.500-2.500 7.500-7.500 7.500zM8 21h8')),
  ('tai-lieu','Vật liệu',p('M4 19l2-7 5-2 3 9zM11 10l2-6 5 3 2 12h-6M13 4l1 8')),
  ('ngoc-gian','Ngọc giản',p('M8 5h8l1 2v12l-1 2H8l-1-2V7zM9 3h6v2M10 9.500v8M14 9.500v8')),
  ('lenh-bai','Lệnh bài',p('M6 8l6-4 6 4v12H6z')+c(12,9,1.200)+p('M9.500 13h5M9.500 16.500h5')),
  ('phu','Phù lục',p('M7 3h10v18H7zM10 6.500h4M12 6.500V10c-3 1 3 2.500 0 4s2 2 0 4.500')),
  ('tran','Trận pháp',c(12,12,9)+p('M12 3l7.800 13.500H4.200z')+c(12,12,2)),
  ('khoi-loi','Khôi lỗi',p('M8 3h8v6H8zM10 6h.01M14 6h.01M12 9v2M7 11h10v6H7zM7 12.500l-3 4M17 12.500l3 4M9.500 17v4M14.500 17v4')),
  ('tui','Túi trữ vật',p('M9 8C5.500 10 4 13 4 15.500 4 19.500 7.500 21 12 21s8-1.500 8-5.500c0-2.500-1.500-5.500-5-7.500zM9 8L7.500 3.500 12 5l4.500-1.500L15 8zM9 8h6')),
  ('vat-khac','Vật khác',p('M4 8l8-4 8 4v9l-8 4-8-4zM4 8l8 4 8-4M12 12v9'))],
 'Sinh vật':[('yeu-thu','Yêu thú',p('M3.500 3.500l5 3h7l5-3-1 9-4 6-3.500 2.500L8.500 18.500l-4-6zM8 11l2.500 1.500M16 11l-2.500 1.500M10 17l2 1 2-1')),
  ('linh-thu','Linh thú',p('M7 15.500c0-2.500 2.500-4.500 5-4.500s5 2 5 4.500c0 3-2.500 2-5 2s-5 1-5-2z')+c(5,10.500,1.800)+c(9,6,1.800)+c(15,6,1.800)+c(19,10.500,1.800)),
  ('linh-trung','Linh trùng',p('M12 8c3.500 0 5 3 5 6.500S14.500 21 12 21s-5-3-5-6.500S8.500 8 12 8zM12 8v13M9.500 8.500C9.500 6 10.500 5 12 5s2.500 1 2.500 3.500M10 5.500L7.500 2.500M14 5.500l2.500-3M7 12L3.500 10M7 15.500H3M8 18.500L4.500 21M17 12l3.500-2M17 15.500h4M16 18.500l3.500 2.500')),
  ('sinh-khac','Sinh vật khác',p('M4 18c0 3 9 3.500 12 1s0-5-4-5.500-5-3-3-6 7-4 9-2l2.500 1.500-2 2h-3c-2 0-2 2 0 2.500 6 1.500 6 8 1.500 10')+p('M16 6.500h.01'))]}
def svg(b,s=24): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{b}</svg>'
(H/'svg').mkdir(exist_ok=True)
def panel(bg,fg,dim):
    out=f'<div style="background:{bg};color:{fg};padding:24px;width:552px">'
    for g,items in SETS.items():
        out+=f'<h3 style="margin:8px 0">{g}</h3><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:14px">'
        for k,n,b in items:
            out+=f'<div style="text-align:center">{svg(b,56)}<div style="display:flex;justify-content:center;gap:6px;align-items:center;font-size:13px;color:{dim}">{svg(b,16)}{n}</div></div>'
        out+='</div>'
    return out+'</div>'
for g in SETS.values():
    for k,n,b in g: (H/'svg'/f'{k}.svg').write_text(svg(b))
(H/'bang-mau.html').write_text('<!doctype html><meta charset="utf-8"><body style="margin:0;display:flex;font-family:sans-serif">'+panel('#f5f2ea','#1d4339','#555')+panel('#15161c','#ffd25a','#bbb'))
