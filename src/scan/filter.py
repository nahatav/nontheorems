"""Rank harvested abstracts: the authors themselves state a new conjecture, it is finite/testable, and evidence looks thin."""
import json,sys,re
R=[json.loads(l) for l in open(sys.argv[1],encoding='utf8')];lo,hi,k=sys.argv[2],sys.argv[3],int(sys.argv[4]);out=[]
own=re.compile(r"\b(we|I) (also |then |further |thus |finally |therefore |even |will )?(conjecture|pose|propose|formulate|make (a|the|some|several)|offer|present (a|some|several) conj|state (a|the|some) conj|believe)|leads? us to conjecture|(a|the following|several|some|two|three|many) (new )?conjectures?\b.{0,40}\b(is|are) (posed|proposed|made|stated|presented|formulated|given|offered)|concludes? with (a|some|several)",re.I)
other=re.compile(r"\b(prove|disprove|settle|confirm|resolve|verify|counterexample|refute|proof of|solve)\w*\b.{0,80}conjectur|conjectur\w*.{0,60}\b(is|was|are) (true|false|proved|proven|disproved|settled)|conjecture of|conjectured by",re.I)
good={r'\bgraphs?\b':1,r'\btrees?\b':1.5,r'at (most|least)':1.5,r'maxim|minim|extremal|largest|smallest':1,r'every|for all|for any':.7,r'comput(er|ation)|numerical|experiment|small (cases|values|n\b)|up to \$?n?|verified|evidence':2,r'permutation|poset|matri(x|ces)|partition|tournament|hypergraph|polynomial|set of integers|sequence':.7,r'unimodal|log-concave|real[- ]root':1,r'domination|chromatic|independen|matching|spectral|energy|index|radius|diameter|distance|eigenvalue':1}
hard=re.compile(r'asymptotic|sufficiently large|infinitely many|almost all|random|L-function|modular form|cohomolog|variet(y|ies)|Galois|moduli|zeta|Banach|scheme|sheaf|homolog|representation|algorithm|NP-|polynomial[- ]time|density|motiv|abelian|elliptic|p-adic|Lie ',re.I)
for r in R:
    if not lo<=r['date'][:4]<=hi:continue
    S=[s for s in re.split(r'(?<=[.;?!]) ',r['abs']) if re.search('conjectur',s,re.I)];T=[s for s in S if own.search(s) and not other.search(s)]
    if not T:continue
    t=' '.join(T);x=sum(w for g,w in good.items() if re.search(g,t,re.I))+.4*sum(w for g,w in good.items() if re.search(g,r['abs'],re.I))-1.5*len(set(m.group().lower() for m in hard.finditer(r['abs'])))
    if len(t)>110:x+=1
    out.append((x,r['id'],r['date'][:4],r['title'][:90],t[:300]))
out.sort(reverse=True);print(len(R),'abstracts,',len(out),'with an own conjecture')
for o in out[int(sys.argv[5]) if len(sys.argv)>5 else 0:][:k]:print(f'[{o[1]}] {o[2]} {o[3]} :: {o[4]}'.encode('ascii','replace').decode())
