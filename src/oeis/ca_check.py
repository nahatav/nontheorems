"""Recompute the cellular-automaton entries and test the conjectures far beyond the listed terms.
usage: ca_check.py conj.txt cand.json bdir ca2d_binary S2 S1 out.txt [part parts]     S2 = stages in 2D, S1 = iterations in 1D
Own values are first compared with every displayed and b-file term; a mismatch is reported, not used."""
import sys,json,re,subprocess,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from check import tests,readb
sys.set_int_max_str_digits(0) if hasattr(sys,'set_int_max_str_digits') else None
conj,cand,bd,exe,S2,S1,outf=sys.argv[1:8];S2=int(S2);S1=int(S1);part,parts=(int(sys.argv[8]),int(sys.argv[9])) if len(sys.argv)>9 else (0,1)
N={}
for l in open(conj,encoding='utf8',errors='replace'):
    if l.startswith('%N '):N[l[3:10]]=l[11:].strip()
C=json.load(open(cand));by={}
for o in C:by.setdefault(o['id'],[]).append(o)
def kind(t):
    m=re.search(r'"?Rule (\d+)"?',t)
    if not m:return None
    r=int(m.group(1));two='two-dimensional' in t.lower()
    if two:
        if 'von Neumann' not in t:return None
        if re.search(r'at stage 2\^n-1',t):return (r,2,'p2')
        if t.startswith('Partial sums'):return (r,2,'sum')
        if t.startswith('First differences'):return (r,2,'diff')
        if t.startswith('Number of active'):return (r,2,'cnt')
        m=re.match(r'(Binary|Decimal) representation of the (x-axis|diagonal),? from the (left edge|origin|corner) to',t)
        if m:return (r,2,(m.group(1)[0],m.group(2)[0],'in' if m.group(3)!='origin' else 'out'))
        return None
    if 'elementary cellular automaton' not in t.lower():return None
    for p,k in(('Binary representation of the n-th iteration',('B','row')),('Decimal representation of the n-th iteration',('D','row')),('Number of ON',('n','on')),('Number of OFF',('n','off')),('Total number of ON',('s','on')),('Total number of OFF',('s','off')),
               ('Binary representation of the middle column',('B','mid')),('Decimal representation of the middle column',('D','mid'))):
        if t.startswith(p):return (r,1,k)
    return None
jobs={}
for a in by:
    k=kind(N[a])
    if k:jobs.setdefault((k[0],k[1]),[]).append((a,k[2]))
keys=sorted(jobs)[part::parts];out=open(outf,'w');st=dict(seq=0,mismatch=0,conj=0,ok=0,fail=0,skip=0)
def rows1(r,S):
    x=1;w=1;bg=0
    for n in range(S+1):
        yield x,2*n+1
        W=2*n+3;full=(1<<(W+2))-1;y=(x<<2)|((3|(3<<(2*n+3))) if bg else 0)   # width W+2, one extra cell on each side
        l=y>>1|((bg<<(W+1)));c=y;h=(y<<1&full)|bg;z=0
        for g in range(8):
            if r>>g&1:z|=(l if g&4 else ~l)&(c if g&2 else ~c)&(h if g&1 else ~h)
        z&=full;x=z>>1&((1<<W)-1);bg=r>>(7 if bg else 0)&1
for key in keys:
    r,d=key;L=jobs[key]
    if d==2:
        deep=any(k=='p2' for _,k in L);T=[l.split() for l in subprocess.run([exe,str(r),str(S2),str(min(S2,400))],capture_output=True,text=True).stdout.splitlines()];cnt=[int(t[1]) for t in T]
        if deep and len(cnt)<2048:cnt2=[int(l.split()[1]) for l in subprocess.run([exe,str(r),'2047','0'],capture_output=True,text=True).stdout.splitlines()]
    else:R=list(rows1(r,S1))
    for a,k in L:
        st['seq']+=1
        if d==2:
            if k=='cnt':v=cnt
            elif k=='sum':
                v=[];s=0
                for c in cnt:s+=c;v.append(s)
            elif k=='diff':v=[cnt[i+1]-cnt[i] for i in range(len(cnt)-1)]
            elif k=='p2':v=[cnt2[2**i-1] for i in range(12)]
            else:
                b=[t[2 if k[1]=='x' else 3] for t in T if len(t)>2]
                if k[2]=='out':b=[s[::-1] for s in b]
                v=[int(s,2 if k[0]=='D' else 10) for s in b]
        else:
            M=min(S1,500)
            if k[1]=='row':v=[int(bin(x)[2:]) if k[0]=='B' else x for x,w in R[:M]]
            elif k[1]=='mid':
                v=[];s=0
                for n,(x,w) in enumerate(R[:M]):s=2*s+(x>>n&1);v.append(int(bin(s)[2:]) if k[0]=='B' else s)
            else:
                on=[bin(x).count('1') for x,w in R];v=on if k[1]=='on' else [w-c for c,(x,w) in zip(on,R)]
                if k[0]=='s':
                    q=[];s=0
                    for c in v:s+=c;q.append(s)
                    v=q
        o0=by[a][0];p=f"{bd}/b{a[1:]}.txt";ref=[y for _,y in readb(p)] if os.path.exists(p) else [];ref=ref if len(ref)>len(o0['data']) else o0['data'];off=o0['off']
        if off==1 and v[1:4]==ref[:3] and v[:3]!=ref[:3]:v=v[1:]
        m=min(len(v),len(ref));bad=[i for i in range(m) if v[i]!=ref[i]]
        if bad:st['mismatch']+=1;out.write(f"MISMATCH {a} index {bad[0]+off} of {m}: {N[a][:120]}\n")
        if bad and bad[0]<len(o0['data']):continue
        for o in by[a]:
            try:t0=tests(o,o['data'],10**6);t1=tests(o,v,10**6)
            except Exception:t0=None
            if not t0:st['skip']+=1;continue
            b0=[n for n,g in t0 if not g];lo=max(b0)+1 if b0 else t0[0][0]
            if len([1 for n,g in t0 if n>=lo])<3:st['skip']+=1;continue
            st['conj']+=1;f=[n for n,g in t1 if not g and n>=lo]
            if f:st['fail']+=1;out.write(f"FAIL {a} first n={f[0]} ({len(f)} failures to n={off+len(v)-1}); displayed to {off+len(o['data'])-1}, listed to {off+len(ref)-1}: {o['by']} | {o['text']}\n")
            else:st['ok']+=1
    out.flush()
out.close();print(st)
