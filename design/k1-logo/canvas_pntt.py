# canvas board: PNTT + wiki options A-D (PNTT.dc.html). Usage: canvas_pntt.py <output dir>
import os,sys;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);sys.dont_write_bytecode=True
from letters_pntt import svgw
src=open(os.path.join(D,'canvas_brand.py')).read()
src=src[:src.index("page('ThuNho")].replace('family=Cinzel:wght@700&family=Noto+Serif:wght@700&family=Philosopher:wght@700','family=Proza+Libre:wght@700&family=Rosario:wght@700&family=Alegreya+Sans:wght@800&family=Mali:wght@700').replace('500;600&','500;600;700&')
exec(src)
P=[(None,0,0,0,'A. Vẽ riêng (đề xuất): nét loe như đục đá, đầu chữ T vát nghiêng'),
   ('Proza Libre',700,1.0,.0,'B. Proza Libre: đầu chữ T vát nghiêng, nét viết tay kín đáo'),
   ('Rosario',700,1.0,.01,'C. Rosario: loe rất nhẹ, thanh lịch, gọn'),
   ('Alegreya Sans',800,1.1,.01,'D. Alegreya Sans: đục tay, cổ kính')]
C={'trang':'#e2f3ea','do':'#f4ebe8'}
K={'Proza Libre':(-.0375,-.015,.04),'Rosario':(0,0,.0525),'Alegreya Sans':(0,0,.055)}  # equal ink gaps, measured
def let(f,ls): return ''.join(f'<span style="letter-spacing:{ls+k:.4f}em">{c}</span>' for c,k in zip('PNT',K[f]))+'T'
Y={'trang':'#e3c77a','do':'#ffd25a'}
def nm(n,size,p):
    f,w,m,ls,_=p
    a=svgw(size*.71,C[n]) if not f else f'<span style="font-family:\'{f}\',sans-serif;font-weight:{w};font-size:{size*m:.0f}px;letter-spacing:{ls}em;color:{C[n]}">{let(f,ls)}</span>'
    return f'<div style="display:flex;align-items:baseline;line-height:1;white-space:nowrap">{a}<span style="font-family:\'Mali\',cursive;font-weight:700;font-size:{size*.98:.0f}px;letter-spacing:-.045em;margin-left:{size*.07:.0f}px;color:{Y[n]}">wiki</span></div>'
def c4(n):
    T=TH[n]; x=''
    for p in P:
        x+=sec(n,p[4],f'<div style="width:100%;display:flex;align-items:center;justify-content:space-between"><div style="display:flex;align-items:center;gap:20px">{sm(n,84)}{nm(n,61,p)}</div><div style="width:236px;height:64px;box-sizing:border-box;border-block:1px solid {T["line"]};padding:0 16px;display:flex;align-items:center;gap:12px">{sm(n,46)}{nm(n,28,p)}</div></div>',140)
    return col(n,x)
page('PNTT.dc.html','PNTT kèm wiki Mali',1440,820,c4('trang')+c4('do'))
