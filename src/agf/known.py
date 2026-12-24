"""known.py SCRATCH : which AutoGraphForge statements are mentioned (proved, refuted or discussed) in public notes; writes mentioned.json {statement: [where]}."""
import re,sys,glob,json,hashlib,os,collections
S=sys.argv[1];norm=open(S+'/survivors_by_touch_normalised.txt',encoding='utf8').read().split('\n');raw=open(S+'/survivors_by_touch.txt',encoding='utf8').read().split('\n')
def st(l):
    m=re.match(r'\s*(?:\[\s*\S+\s*\]|==)\s*(.*?)\s*(?:-- .*)?$',l);return re.sub(r'\s+',' ',m[1]) if m and '⇒' in m[1] else None
allst={x for l in norm+raw if (x:=st(l))};ids={hashlib.sha256(x.encode()).hexdigest()[:8]:x for x in allst};M=collections.defaultdict(set)
rawd=[l for l in raw if st(l) and not l.lstrip().startswith('#')]
def scan(t,w):
    for h in set(re.findall(r'\b[0-9a-f]{8}\b',t))&set(ids):M[ids[h]].add(w)
    for m in re.finditer(r'(normalised\.txt#L|survivors_by_touch\.txt#L|\b[Rr]ows? |\b[Ll]ines? )(\d+)((?:(?:, | and |, and |[–-]L?)\d+)*)',t):
        ns=[int(m[2])]
        for a,b in re.findall(r'(, and | and |, |[–-]L?)(\d+)',m[3]):ns+=range(ns[-1]+1,int(b)+1) if a[0] in '–-' and int(b)-ns[-1]<40 else [int(b)]
        F=[raw] if 'touch.txt' in m[1] else [norm] if 'norm' in m[1] else [norm,raw]
        for n in ns:
            for f in F:
                if n<=len(f) and (x:=st(f[n-1])):M[x].add(w)
    for x in re.findall(r'\(.*?⇒ [^`\n|]+',t):
        x=re.sub(r'\s+',' ',x).strip()
        if x in allst:M[x].add(w)
for p in glob.glob(S+'/ext/**/*',recursive=True):
    if os.path.isfile(p) and p.endswith(('.md','.csv','.json')):
        t=open(p,encoding='utf8',errors='ignore').read();w=os.path.relpath(p,S+'/ext').replace('\\','/')
        if 'utographforge' in (t+w).lower():
            scan(t,w);d=re.match(r'vj/autographforge-(\d+)',w)
            if d and int(d[1])<=len(norm) and (x:=st(norm[int(d[1])-1])):M[x].add(w)
for f in ('iss.json','com.json'):
    dec=json.JSONDecoder();t=open(S+'/'+f,encoding='utf8').read();i=0
    while i<len(t.rstrip()):
        d,i=dec.raw_decode(t,i)
        for x in d:scan((x.get('title')or'')+'\n'+(x['body']or''),'issue '+str(x.get('number',x.get('issue_url'))))
        while i<len(t) and t[i].isspace():i+=1
for f in ('advayc_autographforge-counterexamples.md','aarushbathula_graph-refutations.md','res.md'):scan(open(S+'/'+f,encoding='utf8').read(),f)
json.dump({k:sorted(v) for k,v in M.items()},open(S+'/mentioned.json','w',encoding='utf8'),ensure_ascii=False)
print(len(allst),'statements;',len(M),'mentioned in public notes')
