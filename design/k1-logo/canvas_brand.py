# canvas boards: logo + name, font/colour ideas (ThuNho, FontMau). Usage: canvas_brand.py <output dir>
import os,sys;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);sys.dont_write_bytecode=True
import build_logo as b
S=(sys.argv[1] if len(sys.argv)>1 else '.')+'/'
c=0
def big(n,h):
    global c;c+=1
    return f'<svg viewBox="{b.VB}" width="{h*84/108:.0f}" height="{h}" aria-hidden="true" style="flex:none">{b.emblem(n,uid="b%d"%c)}</svg>'
def sm(n,h):
    global c;c+=1
    return f'<svg viewBox="{b.VB_SMALL}" width="{h*56/90:.1f}" height="{h}" aria-hidden="true" style="flex:none">{b.emblem(n,uid="s%d"%c,small=True)}</svg>'
F={'A':("'Cinzel',serif",700,'.04em',1),'B':("'Noto Serif',serif",700,'.03em',.98),'C':("'Philosopher',sans-serif",700,'.05em',1.06)}
BV="'Be Vietnam Pro',system-ui,sans-serif"
TH={'trang':dict(name='Bạch ngọc',bg='radial-gradient(ellipse at 80% -40%,rgba(63,207,142,.25),transparent 55%),linear-gradient(#1d4339,#15322b)',ink='#eaf3ee',soft='#a9c7ba',line='rgba(127,240,196,.25)',
   cols=[('Hai sắc: bạch ngọc và vàng','#e2f3ea','#e3c77a'),('Một sắc vàng (đang dùng)','#e3c77a','#e3c77a'),('Một sắc bạch ngọc','#bfe6d3','#bfe6d3')]),
 'do':dict(name='Huyết ma',bg='linear-gradient(#15161c,#0d0e12)',ink='#ece6e2',soft='#b0a5a3',line='rgba(255,122,90,.28)',
   cols=[('Hai sắc: tro hồng và huyết ngọc','#f2ddd6','#ff6b4d'),('Một sắc vàng (đang dùng)','#ffd25a','#ffd25a'),('Một sắc huyết ngọc nhạt','#ffa595','#ffa595')])}
def name(n,size,f='A',k=0):
    ff,w,ls,m=F[f]; _,a,z=TH[n]['cols'][k]
    return f'<div style="font-family:{ff};font-weight:{w};font-size:{size*m:.0f}px;letter-spacing:{ls};line-height:1.05;color:{a};white-space:nowrap">PNTT<span style="color:{z}">WIKI</span></div>'
def tag(n,size,t='Bách Khoa Toàn Thư Phàm Nhân Tu Tiên',ls='.02em'):
    return f'<div style="font-family:{BV};font-weight:500;font-size:{size}px;letter-spacing:{ls};line-height:1.35;color:{TH[n]["soft"]};white-space:nowrap">{t}</div>'
def lock(n,mark,size,ts,gap,t='Bách Khoa Toàn Thư Phàm Nhân Tu Tiên',f='A',k=0,g2=6):
    return f'<div style="display:flex;align-items:center;gap:{gap}px">{mark}<div style="display:flex;flex-direction:column;gap:{g2}px">{name(n,size,f,k)}{tag(n,ts,t)}</div></div>'
def lab(n,t): return f'<div style="font-size:14px;font-weight:600;color:{TH[n]["ink"]}">{t}</div>'
def sec(n,t,x,h): return f'<div style="height:{h}px;display:flex;flex-direction:column;gap:20px;box-sizing:border-box">{lab(n,t)}<div style="flex:1;min-height:0;display:flex;align-items:center">{x}</div></div>'
def col(n,inner): return f'<div style="width:720px;height:100%;box-sizing:border-box;padding:48px;background:{TH[n]["bg"]};display:flex;flex-direction:column;gap:32px"><h2 style="margin:0;font-family:{BV};font-size:28px;font-weight:600;color:{TH[n]["ink"]}">{TH[n]["name"]}</h2>{inner}</div>'
def page(fn,title,w,h,body):
    x=f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600&family=Cinzel:wght@700&family=Noto+Serif:wght@700&family=Philosopher:wght@700&display=swap" rel="stylesheet">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width:{w}px;height:{h}px;display:flex;overflow:hidden;font-family:{BV}">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>'''
    open(S+fn,'w').write(x)
def c1(n):
    T=TH[n]
    nav=''.join(f'<div style="font-size:14px;color:{T["ink"]};white-space:nowrap">{x}</div>' for x in ('Hàn Lập','Phàm Nhân Tu Tiên','Tra cứu'))
    hdr=f'<div style="width:100%;height:64px;box-sizing:border-box;border-block:1px solid {T["line"]};display:flex;align-items:center;gap:32px">{lock(n,sm(n,46),23,12,12,"Bách khoa toàn thư",g2=1)}<div style="display:flex;gap:20px">{nav}</div></div>'
    mob=f'<div style="width:375px;height:56px;box-sizing:border-box;border:1px solid {T["line"]};padding:0 16px;display:flex;align-items:center;gap:10px">{sm(n,38)}{name(n,20)}</div>'
    ic=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px;justify-content:flex-end;height:96px">{sm(n,s)}<div style="font-size:12px;color:{T["soft"]}">{s}px</div></div>' for s in (64,48,32,24,16))
    return col(n,sec(n,'Logo ngang đầy đủ',lock(n,big(n,210),66,18.3,20,g2=10),260)+sec(n,'Header máy tính, cỡ thật',hdr,104)+sec(n,'Header điện thoại, cỡ thật',mob,96)+sec(n,'Biểu tượng thu nhỏ, từ 64px trở xuống',f'<div style="display:flex;gap:36px;align-items:flex-end">{ic}</div>',140))
def c2(n):
    T=TH[n]
    fs=(('A','A. Cinzel (đề xuất): nét chữ khắc đá, hợp chữ khắc trên ngọc'),('B','B. Noto Serif: font đang dùng trên web'),('C','C. Philosopher: mềm hơn, có hơi hướng bút lông'))
    a=''.join(sec(n,t,lock(n,sm(n,76),46,12.8 if k!="B" else 12.2,18,f=k,g2=6),124) for k,t in fs)
    def sw(h): return f'<div style="display:flex;align-items:center;gap:8px"><div style="width:28px;height:28px;border-radius:4px;background:{h}"></div><div style="font-size:13px;color:{T["ink"]}">{h}</div></div>'
    d=''
    for i,(t,x,z) in enumerate(T['cols']):
        s=sw(x)+(sw(z) if z!=x else '')+sw(T['soft'])
        d+=sec(n,f'{i+1}. {t}'+(' (đề xuất)' if i==0 else ''),f'<div style="width:100%;display:flex;align-items:center;justify-content:space-between">{lock(n,sm(n,56),32,12,14,"Bách khoa toàn thư",k=i,g2=3)}<div style="display:flex;gap:14px">{s}</div></div>',104)
    return col(n,a+f'<div style="height:1px;background:{T["line"]}"></div>'+d)
page('ThuNho.dc.html','Logo kèm tên và bản thu nhỏ',1440,900,c1('trang')+c1('do'))
page('FontMau.dc.html','Gợi ý font và màu',1440,1080,c2('trang')+c2('do'))
