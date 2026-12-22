import sys
def mix(h1,h2,k):
    p=lambda h:[int(h[i:i+2],16) for i in (1,3,5)]
    return '#'+''.join('%02x'%round(a*(1-k)+b*k) for a,b in zip(p(h1),p(h2)))
T={'xanh':dict(jade='#1c8a6a',small='#d6f2e4',char='#a9dfc8',ringc='#a9dfc8',light='#a9dfc8',hl='#ffffff',bg='#f4f1ea'),
   # char, ring, their highlights and the slash core share one soft pale-jade red (no white: too much contrast)
   'do':dict(jade='#d9341f',small='#ffd9cf',char='#ffa595',ringc='#ffa595',light='#ffa595',core='#ffa595',hl='#ff9a4d',bg='#0b0c11'),
   # translucent white jade, for green backgrounds (the site header of the Ngoc gian theme):
   # the background shows through the slab; shading uses deep green instead of black
   'trang':dict(jade='#c6f3de',small='#1d6a50',char='#5aa58b',light='#e2f5ec',hl='#ffffff',bg='#193b33',lite='#ffffff',dark='#5d9580',
                shade='#2a7a60',ringc='#5aa58b',alpha=(.90,.62,.44),halo=('#9df0cb',.26),cut='#377a63',glow='#d9ffee')}
# silhouette
CAP_TOP='M36 11.2 Q36 7.5 39.7 7.5 H60.3 Q64 7.5 64 11.2 V12.5 Q64 13.5 65 13.5 H67.8 A4 4 0 0 1 71.8 17.5 V23 H28.2 V17.5 A4 4 0 0 1 32.2 13.5 H35 Q36 13.5 36 12.5Z'
SLOT='M44.1 12.4 H55.9 A2.6 2.6 0 0 1 55.9 17.6 H44.1 A2.6 2.6 0 0 1 44.1 12.4Z'
BAND='M28.6 23 V20 Q28.6 18 30.6 18 H69.4 Q71.4 18 71.4 20 V23Z'
# slab: every corner very slightly rounded, like ground stone
_SIDES='V76.3 Q76 77.5 74.96 78.1 L51.4 91.69 Q50 92.5 48.6 91.69 L25.04 78.1 Q24 77.5 24 76.3'
BODY=f'M25.4 23 H74.6 Q76 23 76 24.4 {_SIDES} V24.4 Q24 23 25.4 23Z'
BODY_UP=f'M24 10 H76 {_SIDES}Z'   # same slab running up past the top edge, so the round bevel skips that edge
INNER='M26.2 25.2 H73.8 V76.23 L50 89.96 L26.2 76.23Z'
# left cloud curl (ruyi) – mirrored for right
EAR_C=(32.2,15.3,4.0)
EAR_SP='M34.73 21.38 L34.56 21.42 L34.38 21.46 L34.21 21.49 L34.03 21.50 L33.85 21.51 L33.68 21.50 L33.51 21.49 L33.33 21.46 L33.16 21.43 L33.00 21.39 L32.84 21.34 L32.68 21.28 L32.52 21.21 L32.37 21.13 L32.23 21.04 L32.09 20.95 L31.96 20.85 L31.83 20.75 L31.72 20.63 L31.60 20.51 L31.50 20.39 L31.40 20.26 L31.32 20.13 L31.24 19.99 L31.17 19.85 L31.10 19.71 L31.05 19.56 L31.00 19.41 L30.96 19.26 L30.94 19.11 L30.92 18.96 L30.91 18.81 L30.90 18.66 L30.91 18.51 L30.92 18.36 L30.95 18.21 L30.98 18.07 L31.02 17.93 L31.06 17.79 L31.12 17.66 L31.18 17.53 L31.24 17.40 L31.32 17.28 L31.40 17.16 L31.49 17.05 L31.58 16.95 L31.67 16.85 L31.78 16.76 L31.88 16.68 L31.99 16.60 L32.11 16.52 L32.22 16.46 L32.34 16.40 L32.46 16.35 L32.59 16.31 L32.71 16.27 L32.84 16.24 L32.96 16.22 L33.09 16.21 L33.22 16.20 L33.34 16.20 L33.47 16.21 L33.59 16.23 L33.71 16.25 L33.83 16.28 L33.94 16.31 L34.06 16.35 L34.16 16.40 L34.27 16.45 L34.37 16.51 L34.47 16.57 L34.56 16.64 L34.65 16.72 L34.73 16.79 L34.81 16.87 L34.88 16.96 L34.95 17.05 L35.01 17.14 L35.07 17.23 L35.12 17.33 L35.16 17.43 L35.20 17.52 L35.23 17.63 L35.26 17.73 L35.28 17.83 L35.29 17.93 L35.30 18.03 L35.30 18.13 L35.29 18.23 L35.28 18.33 L35.27 18.43 L35.25 18.52 L35.22 18.61 L35.19 18.70 L35.16 18.79 L35.12 18.88 L35.07 18.96 L35.02 19.04 L34.97 19.11 L34.91 19.18 L34.86 19.25 L34.79 19.31 L34.73 19.37 L34.66 19.42 L34.59 19.47 L34.52 19.51 L34.44 19.55 L34.37 19.59 L34.29 19.62 L34.21 19.64 L34.14 19.66 L34.06 19.68 L33.98 19.69 L33.90 19.69 L33.83 19.69 L33.75 19.69 L33.68 19.68 L33.61 19.67 L33.53 19.66 L33.46 19.64 L33.40 19.62 L33.33 19.59 L33.27 19.56 L33.21 19.53 L33.15 19.49 L33.10 19.45 L33.05 19.41 L33.00 19.36 L32.96 19.32 L32.92 19.27 L32.88 19.22 L32.85 19.17 L32.81 19.12 L32.79 19.06 L32.77 19.01 L32.75 18.95 L32.73 18.90 L32.72 18.85 L32.71 18.79 L32.70 18.74'
EAR_END=(32.70,18.74)
SPIRAL='M36.98 13.60 L36.92 13.15 L36.83 12.71 L36.69 12.28 L36.52 11.86 L36.32 11.47 L36.07 11.10 L35.80 10.76 L35.50 10.45 L35.18 10.16 L34.83 9.91 L34.46 9.70 L34.08 9.52 L33.69 9.37 L33.28 9.27 L32.87 9.20 L32.47 9.17 L32.06 9.18 L31.66 9.23 L31.26 9.31 L30.88 9.43 L30.52 9.58 L30.17 9.76 L29.84 9.97 L29.54 10.21 L29.26 10.47 L29.01 10.76 L28.79 11.07 L28.60 11.39 L28.44 11.73 L28.31 12.07 L28.22 12.43 L28.16 12.78 L28.13 13.14 L28.14 13.50 L28.18 13.85 L28.25 14.19 L28.35 14.53 L28.48 14.85 L28.64 15.15 L28.82 15.43 L29.03 15.70 L29.26 15.94 L29.51 16.16 L29.77 16.35 L30.05 16.51 L30.34 16.65 L30.64 16.76 L30.95 16.84 L31.26 16.89 L31.56 16.91 L31.87 16.90 L32.17 16.87 L32.47 16.81 L32.75 16.72 L33.02 16.61 L33.28 16.47 L33.52 16.31 L33.74 16.14 L33.95 15.94 L34.13 15.73 L34.29 15.51 L34.43 15.27 L34.54 15.02 L34.63 14.77 L34.70 14.52 L34.74 14.26 L34.75 14.00 L34.75 13.74 L34.72 13.49 L34.66 13.25 L34.59 13.01 L34.49 12.79 L34.38 12.58 L34.25 12.38 L34.10 12.20 L33.93 12.03 L33.76 11.89 L33.57 11.76 L33.38 11.65 L33.18 11.56 L32.97 11.49 L32.77 11.44 L32.56 11.41 L32.35 11.40 L32.14 11.41 L31.94 11.44 L31.75 11.49 L31.56 11.55 L31.39 11.63 L31.22 11.72 L31.07 11.83 L30.93 11.95 L30.80 12.08 L30.69 12.22 L30.60 12.37 L30.52 12.52 L30.45 12.68 L30.40 12.84 L30.37 13.00 L30.35 13.16 L30.35 13.32 L30.37 13.47 L30.39 13.62 L30.44 13.76 L30.49 13.90 L30.55 14.03 L30.63 14.15 L30.71 14.25 L30.81 14.35 L30.91 14.44 L31.01 14.51 L31.12 14.57 L31.23 14.62 L31.35 14.66 L31.46 14.69 L31.58 14.70 L31.69 14.71 L31.80 14.70 L31.90 14.68 L32.00 14.65 L32.00 13.95 L31.97 13.98 L31.93 14.00 L31.88 14.02 L31.84 14.03 L31.78 14.04 L31.73 14.04 L31.68 14.03 L31.62 14.02 L31.56 14.00 L31.51 13.98 L31.45 13.95 L31.40 13.91 L31.35 13.86 L31.30 13.81 L31.26 13.75 L31.22 13.68 L31.19 13.61 L31.16 13.53 L31.14 13.45 L31.13 13.37 L31.13 13.28 L31.14 13.19 L31.16 13.10 L31.19 13.01 L31.22 12.92 L31.27 12.83 L31.33 12.75 L31.39 12.67 L31.47 12.59 L31.55 12.52 L31.65 12.46 L31.75 12.40 L31.85 12.36 L31.97 12.32 L32.09 12.30 L32.21 12.28 L32.33 12.28 L32.46 12.29 L32.59 12.32 L32.72 12.35 L32.85 12.40 L32.97 12.46 L33.09 12.54 L33.21 12.62 L33.31 12.72 L33.41 12.83 L33.50 12.96 L33.58 13.09 L33.65 13.23 L33.70 13.38 L33.74 13.53 L33.77 13.69 L33.78 13.86 L33.77 14.03 L33.75 14.19 L33.72 14.36 L33.66 14.53 L33.59 14.69 L33.51 14.85 L33.41 15.01 L33.29 15.15 L33.16 15.28 L33.01 15.41 L32.85 15.52 L32.68 15.61 L32.50 15.69 L32.31 15.76 L32.12 15.80 L31.91 15.83 L31.70 15.84 L31.50 15.83 L31.28 15.80 L31.08 15.75 L30.87 15.68 L30.67 15.59 L30.47 15.48 L30.29 15.36 L30.12 15.21 L29.95 15.05 L29.81 14.87 L29.67 14.67 L29.56 14.46 L29.47 14.24 L29.39 14.01 L29.34 13.77 L29.30 13.53 L29.29 13.28 L29.31 13.03 L29.35 12.78 L29.41 12.53 L29.49 12.28 L29.60 12.04 L29.73 11.81 L29.89 11.59 L30.06 11.39 L30.25 11.20 L30.47 11.02 L30.70 10.87 L30.94 10.74 L31.20 10.63 L31.47 10.54 L31.75 10.48 L32.04 10.44 L32.33 10.43 L32.63 10.45 L32.92 10.49 L33.21 10.56 L33.50 10.66 L33.77 10.79 L34.04 10.94 L34.29 11.12 L34.53 11.32 L34.75 11.55 L34.95 11.79 L35.13 12.06 L35.28 12.34 L35.41 12.64 L35.51 12.95 L35.58 13.27 L35.62 13.60Z'
SPIRAL_END=(32.00,14.30)
CLOUD='M36 13.2 C32.6 12.6 29.6 14.2 29.6 16.6 C29.6 18.6 31.4 19.6 32.9 18.9 C34.1 18.3 34 16.6 32.8 16.3'
FAN=('M30 22 C36 16 40 18 40 24 C40 50 32 70 14 88 C26 70 30 50 30 26 C30 24 29 23 30 22Z',
     'M38 21 L72 16.2 C75.5 15.6 79.5 15.2 82 17.2 C84 19 83 21.5 81.5 23.5 L81.5 70 C81.5 76 84 78 89 77 L95.5 65.5 L94.5 80.5 C92 86.5 84.5 89 78.5 86.5 C73.5 84.5 72 80 72 74 L72 21.6 L41 25.8 C38.6 26 37.2 23.8 38 21Z',
     'M45.5 41.5 C52 43.5 60 51.5 61.5 58.5 C62.3 62.8 57.5 64.5 55 61 C51.5 55.5 48 49.5 45.5 41.5Z')
import math as _m
def _mirror(d):
    toks=d.replace('M','M ').replace('L','L ').split()
    out=[];xy=[]
    for t in toks:
        if t in ('M','L'): out.append(t); continue
        xy.append(float(t))
        if len(xy)==2: out.append('%.2f %.2f'%(100-xy[0],xy[1])); xy=[]
    return ' '.join(out)
EAR_SP_R=_mirror(EAR_SP)
import os as _os
BAMBOO=open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'bamboo_alpha.svgfrag')).read()
BAMBOO_NODES=open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'bamboo_nodes.svgfrag')).read()
# horizontal carved line under the slot: a touch below the middle of slot bottom (17.6) and head base (23)
MID_LINE='M42 20.9 H58'
def vcut(fid,sigma,shapes,deep,elev=35,k=2.6,light="#ffffff",lk=None):
    lk=k if lk is None else lk
    lr,lg,lb=[int(light[i:i+2],16)/255 for i in (1,3,5)]
    """V-cut (chisel) shading for incised shapes, light from top-left. Returns filter + shading group."""
    flat=_m.sin(_m.radians(elev))
    r,g,b=[int(deep[i:i+2],16)/255 for i in (1,3,5)]
    f=(f'<filter id="{fid}" filterUnits="userSpaceOnUse" x="15" y="0" width="70" height="100" color-interpolation-filters="sRGB">'
       f'<feGaussianBlur in="SourceAlpha" stdDeviation="{sigma}" result="h"/>'
       f'<feDiffuseLighting in="h" surfaceScale="{-6*sigma}" diffuseConstant="1" lighting-color="#fff" result="L"><feDistantLight azimuth="225" elevation="{elev}"/></feDiffuseLighting>'
       f'<feColorMatrix in="L" type="matrix" values="0 0 0 0 {r:.3f} 0 0 0 0 {g:.3f} 0 0 0 0 {b:.3f} {-k} 0 0 0 {k*flat:.3f}" result="d"/>'
       f'<feColorMatrix in="L" type="matrix" values="0 0 0 0 {lr:.3f} 0 0 0 0 {lg:.3f} 0 0 0 0 {lb:.3f} {lk} 0 0 0 {-lk*flat:.3f}" result="l"/>'
       f'<feMerge result="m"><feMergeNode in="d"/><feMergeNode in="l"/></feMerge>'
       f'<feGaussianBlur in="SourceAlpha" stdDeviation="{sigma*1.1:.3f}" result="sa"/>'
       f'<feComponentTransfer in="sa" result="sm"><feFuncA type="linear" slope="2.2"/></feComponentTransfer>'
       f'<feComposite in="m" in2="sm" operator="in"/></filter>')
    return f+f'<g filter="url(#{fid})">{shapes}</g>'

def _leaf(bx,by,ang,ln,w):
    a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx
    tx,ty=bx+dx*ln,by+dy*ln; mx,my=bx+dx*ln*.42,by+dy*ln*.42
    return (f'M{bx:.2f} {by:.2f} Q{mx+nx*w:.2f} {my+ny*w:.2f} {tx:.2f} {ty:.2f} '
            f'Q{mx-nx*w:.2f} {my-ny*w:.2f} {bx:.2f} {by:.2f}Z')
def _bamboo():
    """faint carved bamboo on the left of the face, crossing the ring, clear of the character"""
    X=lambda y: 36.4-(y-28)*0.032          # slight lean; crosses the ring's left arc, clear of 凡 (x>=39)
    nodes=[37,48,59,70]; ys=[28]+nodes+[84]
    stalk=[]; ticks=[]
    for a,b in zip(ys,ys[1:]):
        y0=a+(.4 if a in nodes else 0); y1=b-(.4 if b in nodes else 0)
        stalk.append(f'M{X(y0):.2f} {y0:.2f} L{X(y1):.2f} {y1:.2f}')
    for y in nodes: ticks.append(f'M{X(y)-1.0:.2f} {y:.2f} L{X(y)+1.0:.2f} {y:.2f}')
    leaves=[_leaf(X(37),37,-118,7.5,1.1),_leaf(X(37),37,-142,6,1.0),
            _leaf(X(59),59,-150,6.5,1.0),_leaf(X(59),59,-172,5.2,.9),
            _leaf(X(70),70,140,6,1.0)]
    return stalk,ticks,leaves

def _twigs():
    """extra twigs + leaves on the upper (visible) part of the bamboo clump, emblem coordinates"""
    out=[]
    for (sx,sy),(ex,ey),angs,ln in (
        ((37.85,30.0),(34.4,27.4),(-165,-135,-108),4.2),
        ((37.15,35.0),(33.6,34.1),(178,-152,155),3.8),
        ((37.6,25.6),(35.2,23.9),(-150,-120),3.6),
        ((50.2,28.5),(54.0,26.0),(-18,-48,8),4.0),
        ((48.75,33.0),(52.9,32.3),(-8,22,-36),3.6),
        ((51.6,24.4),(54.6,23.6),(-28,4),3.4)):
        out.append(f'<path d="M{sx} {sy} Q{(sx+ex)/2:.2f} {min(sy,ey)-.4:.2f} {ex} {ey}" stroke="#000" stroke-width=".32" fill="none" stroke-linecap="round"/>')
        for a in angs: out.append(f'<path d="{_leaf(ex,ey,a,ln,.62)}" fill="#000"/>')
    return ''.join(out)

def _slash():
    """Ma hoa: one carved sword slash like the dark-theme background (web/static/fx/slash-*.svg):
    contained inside the slab, narrow mouth tapering to sharp tips, thin lightning-like
    hairlines around it, set a little apart from the mouth"""
    x0,y0,x1,y1=59.1,82.0,64.4,27.0
    L=((x1-x0)**2+(y1-y0)**2)**.5; ux,uy=(x1-x0)/L,(y1-y0)/L; nx,ny=-uy,ux
    W=.55; HW=lambda t: W*math.sin(math.pi*t)**.6
    N=90; l=[];r=[]
    for k in range(N+1):
        t=k/N; px,py=x0+(x1-x0)*t,y0+(y1-y0)*t
        l.append((px+nx*HW(t),py+ny*HW(t))); r.append((px-nx*HW(t),py-ny*HW(t)))
    P=lambda pts:' L'.join('%.2f %.2f'%p for p in pts)
    core='M'+P(l)+' L'+P(r[::-1])+'Z'
    # veins: the lightning/smoke hairlines of the dark-theme background (web/static/fx/slash-r.svg),
    # mapped from its slash axis (60,590)->(250,10) onto this cut
    bx0,by0,bx1,by1=60,590,250,10
    bl=((bx1-bx0)**2+(by1-by0)**2)**.5; sc=L/bl
    rot=math.degrees(math.atan2(y1-y0,x1-x0)-math.atan2(by1-by0,bx1-bx0))
    vt=f'translate({x0} {y0}) rotate({rot:.3f}) scale({sc:.4f}) translate({-bx0} {-by0})'
    return core,vt

import re as _re
def _slash_src(u):
    """slash-r.svg without its animation, ids made unique"""
    a=open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'../../web/static/fx/slash-r.svg')).read()
    a=_re.sub(r'<style>.*?</style>','',a[a.index('>')+1:a.rindex('</svg>')],flags=_re.S)
    for i in set(_re.findall(r' id="([^"]+)"',a)):
        a=a.replace(f'id="{i}"',f'id="{i}{u}"').replace(f'url(#{i})',f'url(#{i}{u})')
    return a
def slash_art(u,vt,core):
    # logo only: the core (#fffbea) and the yellow glow hugging it (#ffd25a) take the theme's reddish core colour
    a=_slash_src(u).replace('#fffbea',core).replace('#ffd25a',mix(core,'#ff3a1e',.6))
    return f'<g transform="{vt}">{a}</g>'

import math
def emblem(n,ring=True,halo=True,detail=True,uid='',small=False):
    # small: for 48px and below (header, favicon). Keeps the slab and its bevel; drops the ring, the
    # carvings and the glow, and draws a bigger character in the theme's stronger colour
    if small: ring=halo=False
    t=T[n]; j=t['jade']
    lite=mix(j,'#ffffff',.22); dark=mix(j,'#000000',.28); deep=mix(j,'#000000',.45)
    ringc=mix(t['char'],j,.3); shadow=mix(j,'#000000',.35)
    lite=t.get('lite',lite); dark=t.get('dark',dark); ringc=t.get('ringc',ringc)
    shade=t.get('shade','#000'); cut=t.get('cut',dark); hc,ho=t.get('halo',(j,'.55'))
    # slab opacity at the top / middle / bottom of the gradient (opaque unless the theme sets alpha)
    a0,a1,a2=(f' stop-opacity="{a}"' for a in t['alpha']) if 'alpha' in t else ('','','')
    u=uid
    o=[]
    o.append(f'<defs><linearGradient id="f{u}" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="{lite}"{a0}/><stop offset=".55" stop-color="{j}"{a1}/><stop offset="1" stop-color="{j if a2 else dark}"{a2}/></linearGradient>'
             f'<linearGradient id="h{u}" x1="0" x2="1"><stop offset="0.000" stop-color="{t["hl"]}" stop-opacity="0.260"/><stop offset="0.083" stop-color="{t["hl"]}" stop-opacity="0.241"/><stop offset="0.167" stop-color="{t["hl"]}" stop-opacity="0.189"/><stop offset="0.250" stop-color="{t["hl"]}" stop-opacity="0.121"/><stop offset="0.333" stop-color="{t["hl"]}" stop-opacity="0.057"/><stop offset="0.417" stop-color="{t["hl"]}" stop-opacity="0.013"/><stop offset="0.500" stop-color="{shade}" stop-opacity="0.000"/><stop offset="0.583" stop-color="{shade}" stop-opacity="0.013"/><stop offset="0.667" stop-color="{shade}" stop-opacity="0.057"/><stop offset="0.750" stop-color="{shade}" stop-opacity="0.121"/><stop offset="0.833" stop-color="{shade}" stop-opacity="0.189"/><stop offset="0.917" stop-color="{shade}" stop-opacity="0.241"/><stop offset="1.000" stop-color="{shade}" stop-opacity="0.260"/></linearGradient>'
             f'<linearGradient id="c{u}" gradientUnits="userSpaceOnUse" x1="0" y1="7.5" x2="0" y2="23"><stop offset="0" stop-color="{lite}"{a0}/><stop offset="1" stop-color="{j}"{a1}/></linearGradient>'
             f'<clipPath id="k{u}"><path d="{BODY}"/></clipPath>'
             f'<linearGradient id="ch{u}" gradientUnits="userSpaceOnUse" x1="28.2" y1="0" x2="71.8" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".3" stop-color="#fff" stop-opacity="0"/><stop offset=".62" stop-color="{shade}" stop-opacity="0"/><stop offset="1" stop-color="{shade}" stop-opacity=".30"/></linearGradient>'
             '</defs>')
    sil=f'<path fill-rule="evenodd" d="{CAP_TOP} {SLOT}"/><path d="{BODY}"/>'
    if halo:
        o.append(f'<filter id="g{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3.2"/></filter><g fill="{hc}" opacity="{ho}" filter="url(#g{u})">{sil}</g>')
    # cap
    o.append(f'<path fill-rule="evenodd" d="{CAP_TOP} {SLOT}" fill="url(#c{u})"/>')
    o.append(f'<path fill-rule="evenodd" d="{CAP_TOP} {SLOT}" fill="url(#ch{u})"/>')
    if detail:
        o.append(f'<filter id="bv{u}" filterUnits="userSpaceOnUse" x="20" y="0" width="60" height="40">'
                 f'<feGaussianBlur in="SourceAlpha" stdDeviation=".45" result="b"/>'
                 f'<feOffset in="b" dx="1.1" dy="1.1" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="r1"/>'
                 f'<feFlood flood-color="#fff" flood-opacity=".45"/><feComposite in2="r1" operator="in" result="hi"/>'
                 f'<feOffset in="b" dx="-1.1" dy="-1.1" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="r2"/>'
                 f'<feFlood flood-color="{shade}" flood-opacity=".32"/><feComposite in2="r2" operator="in" result="sh"/>'
                 f'<feMerge><feMergeNode in="hi"/><feMergeNode in="sh"/></feMerge></filter>'
                 f'<clipPath id="hc{u}"><path clip-rule="evenodd" d="{CAP_TOP} {SLOT}"/></clipPath>'
                 f'<g clip-path="url(#hc{u})"><path fill-rule="evenodd" d="{CAP_TOP.replace("V23 H28.2","V34 H28.2")} {SLOT}" fill="#000" filter="url(#bv{u})"/></g>')
    if detail and not small:
        sp=''.join(f'<path d="{d}" stroke="#000" stroke-width=".6" fill="none" stroke-linecap="round"/>' for d in (EAR_SP,EAR_SP_R,MID_LINE))
        o.append(f'<filter id="fs{u}" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation=".09"/></filter>')
        o.append(f'<g filter="url(#fs{u})">'+''.join(f'<path d="{d}" stroke="{lite}" stroke-opacity=".3" stroke-width=".6" fill="none" stroke-linecap="round"/>' for d in (EAR_SP,EAR_SP_R,MID_LINE))+'</g>')
        o.append(vcut(f'vs{u}',.2,sp,dark,k=1.5,light=lite,lk=2.0))
    # body + bevel facets
    o.append(f'<path d="{BODY}" fill="url(#f{u})"/>')
    if detail:
        # rounded bevel along the slab edges (no mitre lines), light from top-left
        o.append(f'<filter id="bb{u}" filterUnits="userSpaceOnUse" x="15" y="2" width="70" height="98">'
                 f'<feGaussianBlur in="SourceAlpha" stdDeviation="1.1" result="b"/>'
                 f'<feOffset in="b" dx="1.5" dy="1.5" result="o1"/><feComposite in="SourceAlpha" in2="o1" operator="out" result="r1"/>'
                 f'<feFlood flood-color="#fff" flood-opacity=".42"/><feComposite in2="r1" operator="in" result="hi"/>'
                 f'<feOffset in="b" dx="-1.5" dy="-1.5" result="o2"/><feComposite in="SourceAlpha" in2="o2" operator="out" result="r2"/>'
                 f'<feFlood flood-color="{shade}" flood-opacity=".34"/><feComposite in2="r2" operator="in" result="sh"/>'
                 f'<feMerge><feMergeNode in="hi"/><feMergeNode in="sh"/></feMerge></filter>'
                 f'<clipPath id="bk{u}"><path d="{BODY}"/></clipPath>'
                 f'<g clip-path="url(#bk{u})"><path d="{BODY_UP}" fill="#000" filter="url(#bb{u})"/></g>'
                 f'<linearGradient id="tf{u}" gradientUnits="userSpaceOnUse" x1="0" y1="23" x2="0" y2="24.3"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity=".12"/></linearGradient>'
                 f'<path d="M25.4 23 H74.6 Q75.4 23 75.7 23.5 L74.8 24.2 H25.2 L24.3 23.5 Q24.6 23 25.4 23Z" fill="url(#tf{u})"/>')
    o.append(f'<rect x="24" y="23" width="52" height="70" fill="url(#h{u})" clip-path="url(#k{u})"/>')
    if 'glow' in t:
        # translucent stone: light entering top-left leaves on the far side, so the lower right glows softly
        o.append(f'<radialGradient id="gl{u}" gradientUnits="userSpaceOnUse" cx="63" cy="76" r="30"><stop offset="0" stop-color="{t["glow"]}" stop-opacity=".5"/><stop offset=".5" stop-color="{t["glow"]}" stop-opacity=".2"/><stop offset="1" stop-color="{t["glow"]}" stop-opacity="0"/></radialGradient>'
                 f'<path d="{BODY}" fill="url(#gl{u})"/>')
    cx,cy=50,54.5
    R=20.47      # ring radius: gap from its outer edge (R+.6) to the slab side (x=76) is 4.93, 2/3 of the former 7.4
    if ring:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{ringc}" stroke-width="1.2"/>')
        s=.3411
    else:
        s=.52 if small else .425
    dx,dy=(-2.2,-1) if small and n=='do' else (0,0)   # red small mark: user-chosen optical offset (left, up)
    g=f'transform="translate({cx+dx} {cy+dy}) scale({s}) translate(-54.5 -52)"'
    chars=''.join(f'<path d="{d}"/>' for d in FAN)
    # the outline thickens the strokes a little so the character still reads at small sizes
    fat='stroke-width="3.4" stroke-linejoin="round"'
    ink=t['small'] if small else t['char']
    o.append(f'<g fill="{ink}" stroke="{ink}" {fat} {g}>{chars}</g>')
    if detail and not small:
        # incised ring + character, light from top-left: soft shadow on the upper-left inner wall, soft light on the lower-right inner wall
        if ring:
            o.append(vcut(f'vk{u}',.32,f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#000" stroke-width="1.2"/>',cut,k=2.0,light=t.get('light','#ffffff')))
        o.append(vcut(f'vc{u}',.42,f'<g fill="#000" stroke="#000" {fat} {g}>{chars}</g>',cut,k=2.0,light=t.get('light','#ffffff')))
        # bamboo clump from the site background (web/static/fx/bamboo-l.svg, lightning removed), carved faintly,
        # leaning top-right -> bottom-left, shown only outside the ring
        bam=(f'<g transform="translate(38 88) rotate(2) scale(.135) translate(-172 -444)">'
             f'<g mask="url(#nm{u})">{BAMBOO}</g></g>')
        if n=='do':
            # the slash covers the ring's dark outer rim and stops at the pale line itself (R + half of 1.2)
            _,vt=_slash()
            o.append(f'<mask id="rm{u}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100"><rect width="100" height="100" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{R+.5:.2f}" fill="#000"/></mask>')
            # the site background's slash (web/static/fx/slash-r.svg), all its layers and colours, on the cut's axis
            art=slash_art(u,vt,t['core'])
            o.append(f'<g clip-path="url(#k{u})"><g mask="url(#rm{u})">{art}</g></g>')
        else:
            o.append(f'<mask id="nm{u}" maskUnits="userSpaceOnUse" x="-200" y="-400" width="800" height="1000"><rect x="-200" y="-400" width="800" height="1000" fill="#fff"/>{BAMBOO_NODES}</mask>')
            o.append(f'<mask id="rm{u}" maskUnits="userSpaceOnUse" x="0" y="0" width="100" height="100"><rect width="100" height="100" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{R+1.6:.2f}" fill="#000"/></mask>')
            o.append(f'<g clip-path="url(#k{u})"><g mask="url(#rm{u})"><g opacity=".22">{bam.replace("#000",lite)}</g>'+vcut(f'vb{u}',.22,bam,dark,k=1.1,light=lite,lk=1.4)+'</g></g>')
    return ''.join(o)
VB='8 -4 84 108'; VB_SMALL='22 5 56 90'
def svg(n,small=False,uid=''):
    vb=VB_SMALL if small else VB; w,h=vb.split()[2:]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{emblem(n,uid=uid,small=small)}</svg>'
if __name__=='__main__':
    d=_os.path.dirname(_os.path.abspath(__file__))
    for n in T:
        for small,pre in ((False,'logo'),(True,'logo-nho')):
            open(_os.path.join(d,f'{pre}-{n}.svg'),'w').write(svg(n,small,uid='-'+n+('-s' if small else '')))
