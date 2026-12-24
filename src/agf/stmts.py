import re,csv,json
from fractions import Fraction as Fr
def load(S):
    """Surviving inequalities with class hypotheses, minus statements refuted by the 19-vertex screen (and minus known restatements)."""
    ref={re.sub(r'\s+',' ',r['statement']) for r in csv.DictReader(open(S+'/ref.csv',encoding='utf8'))};out=[]
    for l in open(S+'/surv.txt',encoding='utf8'):
        m=re.match(r'\[\s*(\S+)\s*\]\s*(.*?)\s*-- (.*)',l.strip())
        if not m or '⇒' not in m[2] or ' ≤ ' not in m[2]:continue
        st=re.sub(r'\s+',' ',m[2])
        if st in ref:continue
        h,c=st.split('⇒');cl=re.findall(r'\((\w+)\)',h)
        if re.search(r'[≤≥=<>]',h):continue
        a,b=c.split(' ≤ ');f=lambda x:re.sub(r'(\d+)/(\d+)',r'Fr(\1,\2)',x).replace('·','*')
        g=lambda x:re.sub(r'\b(?!Fr\b)([A-Za-z_]\w*)',r'I["\1"]',f(x)).strip()
        out.append(dict(text=st,touch=m[1],tag=m[3],cls=cl,names=set(re.findall(r'[A-Za-z_]\w{3,}',c)),l=compile(g(a),'','eval'),r=compile(g(b),'','eval')))
    return out
