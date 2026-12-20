import json,glob,re,sys,unicodedata
def n(s): return re.sub(r'\s+','',unicodedata.normalize('NFC',s))
bad=tot=0
pat=sys.argv[1] if len(sys.argv)>1 else 'result_D*'
for f in sorted(glob.glob(f'data/audit/b14/{pat}.json')):
    d=json.load(open(f)); c=0
    for it in d['items']:
        tot+=1; c+=1
        try: t=n(open(f"data/chapters/{int(it['reveal']):04d}.txt").read())
        except Exception as e: bad+=1; print(f,'noch',it.get('reveal')); continue
        if n(it['quote']) not in t: bad+=1; print(f.split('/')[-1],it['reveal'],it['quote'][:50])
    print(f.split('/')[-1],c)
print('total',tot,'bad',bad)
