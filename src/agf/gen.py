"""All AutoGraphForge statement forms, evaluated on certified intervals. Rel = (lhs, op, rhs); class atoms = (sign, name)."""
import re,csv,json
from fractions import Fraction as Fr
inf=float('inf')
class V:
    def __init__(s,lo,hi=None):s.lo=lo;s.hi=lo if hi is None else hi
    def __add__(s,o):o=o if isinstance(o,V) else V(o);return V(s.lo+o.lo,s.hi+o.hi)
    __radd__=__add__
    def __mul__(s,c):return V(s.lo*c,s.hi*c) if c>=0 else V(s.hi*c,s.lo*c)
    __rmul__=__mul__
    def __neg__(s):return V(-s.hi,-s.lo)
    def __repr__(s):f=lambda x:(str(x) if not isinstance(x,float) else str(round(x,5))) if x not in(inf,-inf) else '?';return f(s.lo) if s.lo==s.hi else f'[{f(s.lo)},{f(s.hi)}]'
OPS={'≤':(lambda a,b:a.hi<=b.lo,lambda a,b:a.lo>b.hi),'<':(lambda a,b:a.hi<b.lo,lambda a,b:a.lo>=b.hi),'=':(lambda a,b:a.lo==a.hi==b.lo==b.hi,lambda a,b:a.lo>b.hi or a.hi<b.lo)}  # (certainly true, certainly false)
NAME=r'[A-Za-z][A-Za-z_]{2,}'
def expr(e):
    x=re.sub(r'(\d+)/(\d+)',r'Fr(\1,\2)',e).replace('·','*');x=re.sub(NAME+r'(?:_4_free)?',lambda m:m[0] if m[0]=='Fr' else f'I["{m[0]}"]',x);return compile(x.strip(),'','eval')
def split_atoms(h):
    h=h.strip();out=[];d=0;c=''
    while h.startswith('(') and h.endswith(')'):
        d=0
        for i,ch in enumerate(h):
            d+=(ch=='(')-(ch==')')
            if d==0:break
        if i<len(h)-1:break
        h=h[1:-1].strip()
    d=0;last=0
    for i,ch in enumerate(h):
        d+=(ch=='(')-(ch==')')
        if d==0 and ch in '∧&':out.append(h[last:i]);last=i+1
    out.append(h[last:]);return [y for x in out for y in (split_atoms(x) if len(out)>1 else [x])]
CL=set('nontrivial connected regular cubic subcubic eulerian bipartite chordal tree planar triangle_free K_4_free claw_free cograph'.split())
def atom(a):
    a=a.strip()
    if re.fullmatch(r'¬?\w+',a):n=a.lstrip('¬');return ('c',a[0]!='¬',n) if n in CL else None
    m=re.split(r' (≤|<|=) ',a)
    if len(m)!=3:return None
    return ('r',expr(m[0]),m[1],expr(m[2]),frozenset(re.findall(NAME,m[0]+' '+m[2])))
class Z(dict):
    def __missing__(s,k):return 0
def key(a):
    if a[0]=='c':return a
    g=lambda v:eval(a[1],{'I':v,'Fr':Fr})-eval(a[3],{'I':v,'Fr':Fr})
    k=g(Z());co={n:g(Z({n:Fr(1)}))-k for n in a[4]};co={n:Fr(c) for n,c in co.items() if c};s=sum(abs(x) for x in co.values())
    if not s:return ('r0',str(a[4]))
    t=[(n,c/s) for n,c in sorted(co.items())];k=Fr(k)/s
    if a[2]=='=' and t[0][1]<0:t=[(n,-c) for n,c in t];k=-k
    return (a[2],tuple(t),k)
def parse(s):
    h,c=s.split('⇒');H=[atom(x) for x in split_atoms(h)];C=[atom(x) for x in split_atoms(c)]
    if None in H or None in C:return None
    H=[a for a in H if a[2:]!=('nontrivial',) ];return dict(text=s,H=H,C=C,key=(frozenset(key(a) for a in H if a[-1]!='connected'),frozenset(key(a) for a in C)))
def load(S):
    kn=[re.sub(r'\s+',' ',r['statement']) for r in csv.DictReader(open(S+'/ref.csv',encoding='utf8'))]+list(json.load(open(S+'/mentioned.json',encoding='utf8')))
    try:kn+=[json.loads(l)['statement'] for f in ('','2') for l in open(f'verify/results/agf_witnesses{f}.jsonl',encoding='utf8')]
    except FileNotFoundError:pass
    K=set();T=set(kn)
    for s in kn:
        try:p=parse(s)
        except Exception:p=None
        if p:
            for a in p['C']:K.add((p['key'][0],frozenset([key(a)])))
            K.add(p['key'])
    out=[];bad=0;seen=set()
    for l in open(S+'/surv.txt',encoding='utf8'):
        m=re.match(r'(?:\[\s*\S+\s*\]|==)\s*(.*?)\s*(?:-- (.*))?$',l.strip())
        if not m or '⇒' not in m[1]:continue
        s=re.sub(r'\s+',' ',m[1])
        try:p=parse(s)
        except Exception:p=None
        if not p:bad+=1;continue
        if s in T or p['key'] in K or p['key'] in seen:continue
        seen.add(p['key']);p['tag']=m[2] or '';out.append(p)
    return out,bad
def test(s,I,cls):
    """True if certainly violated. cls(name)->bool exact; I[name]->V."""
    def st(a):  # (certainly true, certainly false)
        if a[0]=='c':v=cls(a[2])==a[1];return v,not v
        g=lambda e:(lambda x:x if isinstance(x,V) else V(x))(eval(e,{'I':I,'Fr':Fr}));x,y=g(a[1]),g(a[3]);return OPS[a[2]][0](x,y),OPS[a[2]][1](x,y)
    for a in s['H']:
        if a[0]=='c' and not st(a)[0]:return False
    C=sorted(s['C'],key=lambda a:a[0])
    if all(a[0]=='c' for a in C) and not any(st(a)[1] for a in C):return False
    return all(st(a)[0] for a in s['H'] if a[0]=='r') and any(st(a)[1] for a in C)
