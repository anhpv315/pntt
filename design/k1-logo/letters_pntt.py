# custom PNTT: flared stems (waisted like chiselled strokes), no serifs. cap height 100
def stem(x,w,f,y0=0,y1=100):   # x=centre, w=waist width, f=extra flare each side at the ends
    a=w/2+f;b=w/2; m=(y0+y1)/2
    return f'M{x-a:.1f} {y0} L{x+a:.1f} {y0} Q{x+b-f*.4:.1f} {m} {x+a:.1f} {y1} L{x-a:.1f} {y1} Q{x-b+f*.4:.1f} {m} {x-a:.1f} {y0}Z'
def tbar(x,w,h,f):   # bar with ends cut at the slab's 30 degree angle, slightly waisted
    l=x-w/2;r=x+w/2
    return f'M{l:.1f} 0 L{r:.1f} 0 L{r-3:.1f} {h+f} Q{x+w*.25:.1f} {h-f*.6:.1f} {x} {h-f*.6:.1f} Q{x-w*.25:.1f} {h-f*.6:.1f} {l+3:.1f} {h+f}Z'
def T(x,w=74): return [tbar(x+w/2,w,15.5,1.3),stem(x+w/2,18,2.6)]
def P(x):
    s=x+11.5
    return [stem(s,18.5,2.6), f'M{s} 0 H{x+38} C{x+60} 0 {x+72} 12 {x+72} 31 C{x+72} 50.5 {x+59} 63 {x+37} 63 H{s} V49 H{x+36} C{x+47} 49 {x+52.5} 42.5 {x+52.5} 31.5 C{x+52.5} 21 {x+47} 14.5 {x+36.5} 14.5 H{s}Z']
def N(x,w=80):
    return [stem(x+9.5,15,2.4), stem(x+w-9.5,15,2.4), f'M{x-.4:.1f} 0 H{x+22} L{x+w+.4:.1f} 100 H{x+w-22}Z']
def word(gap=(9,9,8.7)):
    x=0;o=[]
    o+=P(x); x+=72+gap[0]; o+=N(x); x+=80+gap[1]; o+=T(x); x+=74+gap[2]; o+=T(x); x+=74
    return o,x
def svgw(h,col,**k):
    o,w=word(**k)
    return f'<svg viewBox="-3 0 {w+4} 100" height="{h}" width="{h*(w+4)/100:.1f}" aria-label="PNTT" role="img" style="flex:none;display:block" fill="{col}">'+''.join(f'<path d="{d}"/>' for d in o)+'</svg>'
