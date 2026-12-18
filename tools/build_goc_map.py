"""Ghép seq -> số chương gốc bằng quy hoạch động (căn chỉnh tên chương với mục lục gốc).
Mốc cứng: overrides.json -> goc_numbers. Đầu ra: data/audit/goc_map.json.
conf: anchor | title (sim>=0.75) | weak (sim<0.75, suy từ vị trí) ; goc là list (chương gộp có nhiều số)."""
import json, re, unicodedata, difflib, sys
sys.stdout.reconfigure(encoding='utf-8')
def norm(t):
    t=unicodedata.normalize('NFD',unicodedata.normalize('NFC',t).lower())
    t=''.join(c for c in t if unicodedata.category(c)!='Mn').replace('đ','d')
    t=re.sub(r'\(.*?\)|[^a-z0-9\s]','',t); return re.sub(r'\s+',' ',t).strip()
ml={}
for l in open('data/audit/muc_luc_goc.txt',encoding='utf-8'):
    if '|' in l:
        n,t=l.rstrip('\n').split('|',1)
        if n.isdigit(): ml.setdefault(int(n),[]).append(norm(t))
N=2446
o=json.load(open('data/audit/overrides.json',encoding='utf-8'))
skip={int(k) for k in o['skip_seq']}
anchors={int(k):v['goc'] for k,v in o['goc_numbers'].items() if k.isdigit()}
idx=json.load(open('data/index.json',encoding='utf-8')); by={c['seq']:c for c in idx}
order=[c['seq'] for c in idx if c['seq']<2440 and c['seq'] not in skip]
for k,v in o['inserted_chapters'].items():
    order.insert(order.index(v['after_seq'])+1,int(k))
# chèn nhiều chương cùng after_seq: giữ thứ tự khoá
titles={s:norm(by[s]['title']) for s in order}
cache={}
def sim(s,j):
    k=(s,j)
    if k not in cache: cache[k]=max([difflib.SequenceMatcher(None,titles[s],b).ratio() for b in ml.get(j,[])] or [0.0])
    return cache[k]
n=len(order); NEG=-1e9; KMAX=8; GMAX=3
best=[dict() for _ in range(n+1)]; back=[dict() for _ in range(n+1)]
best[0][1]=0.0
for i in range(n):
    s=order[i]; chars=by[s]['chars']
    for j,sc in list(best[i].items()):
        for g in range(0,GMAX+1):          # bỏ qua g mục lục (mục trùng/lạc/đầu mục lục)
            jj=j+g
            if s in anchors:
                a=anchors[s]
                if jj!=a[0]: continue
                ks=[len(a)]
            else: ks=range(0,KMAX+1)
            for k in ks:
                if jj+k-1>N: continue
                if k==0:
                    if g>0: continue
                    nj=jj
                    v=sc-1.2
                    if v>best[i+1].get(nj,NEG): best[i+1][nj]=v; back[i+1][nj]=(j,jj,0)
                    continue
                sm=sim(s,jj)
                gain=(sm if sm>=0.5 else sm-0.5)
                pen=0.6*g
                if k>1:
                    pen+= 0.15*(k-1) if chars>=9500*k*0.8 else 0.9*(k-1)
                elif chars>=19000 and s not in anchors: pen+=0.0
                if s in anchors: gain=1.0; pen=0
                v=sc+gain-pen
                nj=jj+k
                if v>best[i+1].get(nj,NEG): best[i+1][nj]=v; back[i+1][nj]=(j,jj,k)
# kết thúc: chọn j gần N+1
endj=max(best[n],key=lambda j:best[n][j]-0.3*abs(j-(N+1)))
res={}; j=endj
for i in range(n,0,-1):
    pj,jj,k=back[i][j]; s=order[i-1]
    sm=sim(s,jj) if k else 0
    res[s]={'goc':list(range(jj,jj+k)),'conf':'anchor' if s in anchors else ('title' if sm>=0.75 else ('none' if k==0 else 'weak')),'sim':round(sm,2),'label':by[s]['label_num']}
    j=pj
# số gốc không seq nào nhận, nằm ngay sau seq trước: coi là phần (2) của chương gộp
used={g for v in res.values() for g in v['goc']}
seqs=sorted([k for k in res if res[k]['goc']],key=lambda k:res[k]['goc'][0])
for a,b in zip(seqs,seqs[1:]):
    gap=list(range(res[a]['goc'][-1]+1,res[b]['goc'][0]))
    if gap and len(gap)<=2 and by[a]['chars']>=9000 and a not in anchors:
        res[a]['goc']+=gap; res[a]['conf']='merge-inferred'
json.dump({str(k):res[k] for k in sorted(res)},open('data/audit/goc_map.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter(v['conf'] for v in res.values()),'endj',endj,'gộp>1:',sum(1 for v in res.values() if len(v['goc'])>1))
