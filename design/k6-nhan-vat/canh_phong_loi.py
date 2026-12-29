"""Đôi cánh của Hàn Lập (Phong Lôi Sí) cho bản Lạc Vân Tông: dáng cánh Hạo Dương Điểu tô cam + xanh, aura lửa và sét.
User chốt 2026-12-29. Toạ độ cánh theo hình linh thú x00135; canh() đưa về toạ độ khung A (gốc ở chân)."""
import math
import random

TREN = '<path d="M30,-140 C50,-200 110,-196 146,-256 C156,-232 150,-208 136,-194 C146,-194 154,-198 160,-204 C162,-178 150,-160 130,-152 C140,-149 148,-151 155,-156 C151,-130 134,-114 112,-112 C90,-98 60,-92 32,-100Z" fill="#FB921A" stroke="#2A2E33" stroke-width="3.6" stroke-linejoin="round" />'
DUOI = '<path d="M32,-100 C60,-92 90,-98 112,-112 C120,-107 128,-107 135,-110 C124,-88 104,-80 84,-84 C90,-78 97,-76 104,-77 C86,-60 54,-62 34,-84Z" fill="#35C6FF" stroke="#2A2E33" stroke-width="3.6" stroke-linejoin="round" />'
NEN = ('<g transform="translate(0,-14)" >' + TREN + DUOI
       + '<path d="M124,-206 C130,-214 137,-224 141,-234 M116,-166 C130,-170 142,-178 150,-187 M104,-126 C120,-128 134,-134 143,-143" fill="none" stroke="#8A4A0C" stroke-width="3.2" /><path d="M30,-140 C50,-184 88,-182 116,-214 C120,-192 112,-176 100,-168 C108,-167 114,-169 119,-173 C115,-148 100,-136 84,-134 C90,-130 96,-130 101,-132 C90,-108 58,-100 34,-108Z" fill="#B85A1E" stroke="#2A2E33" stroke-width="3.6" /><g transform="scale(-1,1)" >' + TREN + DUOI + '<path d="M124,-206 C130,-214 137,-224 141,-234 M116,-166 C130,-170 142,-178 150,-187 M104,-126 C120,-128 134,-134 143,-143" fill="none" stroke="#8A4A0C" stroke-width="3.2" /><path d="M30,-140 C50,-184 88,-182 116,-214 C120,-192 112,-176 100,-168 C108,-167 114,-169 119,-173 C115,-148 100,-136 84,-134 C90,-130 96,-130 101,-132 C90,-108 58,-100 34,-108Z" fill="#B85A1E" stroke="#2A2E33" stroke-width="3.6" /></g></g>')


def set_(x0,y0,x1,y1,r,n=7,lech=9):
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); nx,ny=-dy/L,dx/L
    pts=[(x0,y0)]
    for i in range(1,n):
        t=i/n; k=(lech if i%2 else -lech)*r.uniform(.45,1.1)
        pts.append((x0+dx*t+nx*k, y0+dy*t+ny*k))
    pts.append((x1,y1)); return pts
def D(p): return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in p)
r=random.Random(7); tia=[]
# chung gốc ở phía trên gốc cánh, đổ xuống và toả ra
for x1,y1 in ((164,-167),(144,-101)):
    x0,y0=0,-228
    pts=set_(x0,y0,x1,y1,r,11,6); tia.append((D(pts),1))
    for i,dau_ in ((7,1),(8,-1)):
        px,py=pts[i]; g=math.atan2(y1-y0,x1-x0)+dau_*r.uniform(.42,.54); l=r.uniform(28,38)
        tia.append((D(set_(px,py,px+l*math.cos(g),py+l*math.sin(g),r,5,4)),.6))
# một nhánh hất lên gần ngọn cánh
q0=next(q for q in tia if q[1]==1)
a,b=[tuple(map(float,t.split(','))) for t in q0[0][1:].split(' L')][6]
tia.append((D(set_(a,b,136,-238,random.Random(3),6,5)),.75))
def lop(c,w,o=1): return ''.join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w*k:.1f}" stroke-linecap="round" stroke-linejoin="miter" opacity="{o}"/>' for d,k in tia)
nua='<g filter="url(#nhoeset)" style="mix-blend-mode:screen">'+lop('#A6ECFF',14,.75)+'</g>'+lop('#7FE0FF',6,.3)+lop('#168FE0',2.4,.6)+lop('#FFFFFF',1.0,.75)
def q(p, c):  # quầng: bản sao viền dày, làm nhoè, đặt sau cánh
    d = p[p.index('d="')+3:]; d = d[:d.index('"')]
    return f'<path d="{d}" fill="{c}" stroke="{c}" stroke-width="22" stroke-linejoin="round" opacity=".85" filter="url(#nhoe)"/>'
quang = q(TREN, '#FF7A10').replace('stroke-width="22"','stroke-width="46"').replace('opacity=".85"','opacity=".9"') + q(TREN, '#FFA51F').replace('opacity=".85"','opacity="1"') + q(DUOI, '#86E4FF')
loc = '<filter id="nhoeset" filterUnits="userSpaceOnUse" x="-300" y="-400" width="600" height="500"><feGaussianBlur stdDeviation="5"/></filter><filter id="nhoe" filterUnits="userSpaceOnUse" x="-300" y="-400" width="600" height="500"><feGaussianBlur stdDeviation="11"/></filter>'
trai = lambda x: f'<g transform="scale(-1,1)">{x}</g>'
hd = loc + quang + trai(quang) + NEN + nua + trai(nua)

def canh():
    return f'<g transform="translate(0,-165) scale(1.4) translate(0,126)">{hd}</g>'
