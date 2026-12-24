"""Fetch the b-files that src/oeis/check.py needs, through the bulk route named in the README of github.com/oeis/oeisdata (Git LFS): pointer files from GitHub, objects from the LFS server, in batches of 50, one download at a time.
usage: fetch.py cand.json bdir [maxbytes]"""
import json,sys,os,urllib.request,time,hashlib
from concurrent.futures import ThreadPoolExecutor
C=json.load(open(sys.argv[1]));bd=sys.argv[2];mx=int(sys.argv[3]) if len(sys.argv)>3 else 400000
need=sorted({o['id'] for o in C if o['blen']>len(o['data'])});need=[a for a in need if not os.path.exists(f"{bd}/b{a[1:]}.txt")]
def ptr(a):
    for k in range(3):
        try:
            t=urllib.request.urlopen(f"https://raw.githubusercontent.com/oeis/oeisdata/main/files/{a[:4]}/b{a[1:]}.txt",timeout=30).read().decode().split()
            return a,t[t.index('oid')+1][7:],int(t[t.index('size')+1])
        except Exception as e:time.sleep(1+k)
    return None
with ThreadPoolExecutor(6) as ex:P=[p for p in ex.map(ptr,need) if p]
print('needed',len(need),'pointers',len(P),'bytes',sum(p[2] for p in P),flush=True)
P=[p for p in P if p[2]<=mx];n=0
for i in range(0,len(P),50):
    B=P[i:i+50];rq=urllib.request.Request('https://oeis.org/lfs/objects/batch',data=json.dumps(dict(operation='download',transfers=['basic'],objects=[dict(oid=p[1],size=p[2]) for p in B])).encode(),headers={'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json','User-Agent':'git-lfs/3.4.0-compatible python'})
    R={o['oid']:o for o in json.load(urllib.request.urlopen(rq,timeout=60))['objects']}
    for a,oid,s in B:
        d=R.get(oid,{}).get('actions',{}).get('download')
        if not d:continue
        try:x=urllib.request.urlopen(urllib.request.Request(d['href'],headers={**d.get('header',{}),'User-Agent':'git-lfs/3.4.0-compatible python'}),timeout=60).read()
        except Exception as e:print(a,e,flush=True);time.sleep(2);continue
        if hashlib.sha256(x).hexdigest()==oid:open(f"{bd}/b{a[1:]}.txt",'wb').write(x);n+=1
    if i%500==0:print(i,n,flush=True)
print('fetched',n)
