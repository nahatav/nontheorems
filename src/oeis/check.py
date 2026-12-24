"""Exact test of the extracted conjectures against a term list.  usage: check.py cand.json bdir out.txt [id ...]
Each conjecture is tried on the displayed data first; only those that hold there (after an allowed start) are tested on the b-file, so parser errors do not count as failures.
A failure = holds on all displayed data from some start inside the first half, fails at a later index of the b-file."""
import sys,json,re,os
from fractions import Fraction as F
def toexpr(t):
    t=t.replace('^','**').replace('[','(').replace(']',')');t=re.sub(r'(?<![\w.])(\d+)\s*(?=[a-zA-Z(])(?!\*)',r'\1*',t);t=re.sub(r'\)\s*(?=[\w(])',r')*',t);t=re.sub(r'(?<![a-zA-Z])([nx])\s*(?=\()',r'\1*',t);return t
SAFE=re.compile(r'^[\dnxa+\-*/(). ]+$')
def gfterms(t,N):
    m=re.match(r'[Gg]\.f\.:? ?(?:A\(x\) *= *)?(.*?)\.?$',t);e=toexpr(m.group(1))
    if not SAFE.match(e) or 'a' in e or 'n' in e:return None
    class P:   # rational function as (num,den) integer polynomials
        def __init__(s,a,b=(1,)):s.a=a;s.b=b
    def mul(p,q):
        r=[0]*(len(p)+len(q)-1)
        for i,x in enumerate(p):
            if x:
                for j,y in enumerate(q):r[i+j]+=x*y
        return r
    def add(p,q):
        L=max(len(p),len(q));return [(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(L)]
    def w(o):return o if isinstance(o,P) else P([o])
    P.__add__=lambda s,o:(lambda o:P(add(mul(s.a,o.b),mul(o.a,s.b)),mul(s.b,o.b)))(w(o));P.__radd__=P.__add__
    P.__neg__=lambda s:P([-c for c in s.a],s.b);P.__pos__=lambda s:s
    P.__sub__=lambda s,o:s+(-w(o));P.__rsub__=lambda s,o:w(o)+(-s)
    P.__mul__=lambda s,o:(lambda o:P(mul(s.a,o.a),mul(s.b,o.b)))(w(o));P.__rmul__=P.__mul__
    P.__truediv__=lambda s,o:(lambda o:P(mul(s.a,o.b),mul(s.b,o.a)))(w(o));P.__rtruediv__=lambda s,o:w(o)/s
    def pw(s,k):
        if not isinstance(k,int) or not 0<=k<80:raise ValueError
        r=P([1])
        for _ in range(k):r=r*s
        return r
    P.__pow__=pw
    if re.search(r'/ *\d+ *\*\*',e):return None
    r=w(eval(e,{'__builtins__':{}},{'x':P([0,1])}));a=list(r.a);b=list(r.b)
    while b and b[0]==0:
        if a and a[0]!=0:return None
        a=a[1:];b=b[1:]
    if not b:return None
    out=[]
    for i in range(N):
        s=a[i] if i<len(a) else 0
        for j in range(1,min(i,len(b)-1)+1):
            if b[j]:s-=b[j]*out[i-j]
        if b[0]!=1:
            if s%b[0]:return None
            s//=b[0]
        out.append(s)
    return out
def recur(t):
    """returns (function(n,a)->bool, min start) or None"""
    m=re.match(r'a\(n\) *= *(.*?)(?:,? *(?:for|if|with|when) +n *(>=|>) *(\d+))?\.?$',t)
    if not m:return None
    e=m.group(1);st=int(m.group(3))+(m.group(2)=='>') if m.group(3) else None
    if '=' in e or ' for ' in e:return None
    e=re.sub(r'(\d+)a\(',r'\1*a(',e);e=e.replace('^','**');e=re.sub(r'(\d)\s*(?=n\b|\()',r'\1*',e);e=re.sub(r'\)\s*(?=[(n\d])',r')*',e);e=re.sub(r'(?<!\w)n\s*(?=\()','n*',e)
    if not SAFE.match(e):return None
    e=re.sub(r'(?<![\w.*])(\d+)(?!\w)(?!\s*\))',r'F(\1)',e) if '/' in e else e
    e=re.sub(r'\*\*F\((\d+)\)',r'**\1',e)
    c=compile(e,'x','eval');return (lambda n,a:eval(c,{'__builtins__':{}},{'n':n,'a':a,'F':F}))  ,st
def dfin(t):
    m=re.search(r'recurrence:? *(.*?) *= *0',t,re.I);e=m.group(1).replace('^','**')
    e=re.sub(r'\)\s*(?=[(an\d])',r')*',e);e=re.sub(r'(\d)\s*(?=[an(])',r'\1*',e);e=re.sub(r'(?<!\w)n\s*(?=[(a])','n*',e)
    if not SAFE.match(e):return None
    c=compile(e,'x','eval');return lambda n,a:eval(c,{'__builtins__':{}},{'n':n,'a':a})
def tests(o,terms,limit):
    """list of (n,ok) in order"""
    off=o['off'];N=min(len(terms),limit);T=dict(zip(range(off,off+N),terms))
    if o['kind']=='gf':
        g=gfterms(o['text'],off+N+3 if off>=0 else N)
        if g is None:return None
        sh=off if off>=0 else 0
        return [(n,g[n]==T[n]) for n in sorted(T) if n>=0]
    f=recur(o['text']) if o['kind']=='an' else (dfin(o['text']),None)
    if not f or not f[0]:return None
    st=f[1];r=[]
    for n in sorted(T):
        if st is not None and n<st:continue
        try:v=f[0](n,lambda k:T[k])
        except KeyError:continue
        if isinstance(v,(float,complex)):continue   # odd powers of square roots: not exact, no verdict
        r.append((n,v==T[n] if o['kind']=='an' else v==0))
    return r
def readb(p):
    t=[]
    for l in open(p,encoding='utf8',errors='replace'):
        s=l.split('#')[0].split()
        if len(s)>=2:
            try:t.append((int(s[0]),int(s[1])))
            except ValueError:return t
    return t
if __name__=='__main__':
    C=json.load(open(sys.argv[1]));bd=sys.argv[2];only=set(sys.argv[4:]);sys.set_int_max_str_digits(0) if hasattr(sys,'set_int_max_str_digits') else None
    st=dict(parsed=0,holds=0,nob=0,conf=0,fail=0,baddata=0);out=open(sys.argv[3],'w')
    for o in C:
        if only and o['id'] not in only:continue
        try:r=tests(o,o['data'],10**6)
        except Exception:r=None
        if not r:continue
        st['parsed']+=1;bad=[n for n,k in r if not k]
        half=o['off']+len(o['data'])//2
        if bad and (max(bad)>=half or len(r)<4):
            st['baddata']+=1;out.write(f"DATA {o['id']} fails on displayed data at {bad[:4]} of {len(r)}: {o['by']} | {o['text']}\n");continue
        good=max(bad)+1 if bad else r[0][0];st['holds']+=1;p=f"{bd}/b{o['id'][1:]}.txt"
        if not os.path.exists(p):st['nob']+=1;continue
        b=readb(p)
        if not b or [v for _,v in b[:len(o['data'])]]!=o['data'][:len(b)] or b[0][0]!=o['off'] or any(b[i][0]!=b[0][0]+i for i in range(len(b))):st['nob']+=1;continue
        try:r=tests(o,[v for _,v in b],3000)
        except Exception as e:continue
        f=[n for n,k in r if not k and n>=good]
        if f:st['fail']+=1;out.write(f"FAIL {o['id']} first failure n={f[0]} ({len(f)} of {len(r)}), displayed data to n={o['off']+len(o['data'])-1}: {o['by']} | {o['text']}\n")
        else:st['conf']+=1
    out.close();print(st)
