"""Moebius function mu(nK1, G) for G = n disjoint copies of a small connected graph B, in the poset of graphs under induced
containment (arXiv 1806.01821, Conjecture 4.17: for B = house graph, mu(1^n_p, H^n) = Catalan C_n).
An induced subgraph of a disjoint union is a multiset of connected pieces; pieces inside one copy of B must form an induced subgraph of it.
usage: python housemobius.py nmax [house|p5]"""
import sys,itertools,networkx as nx
from functools import lru_cache
from math import comb
B=nx.Graph([(0,1),(1,2),(2,3),(3,0),(0,4),(1,4)]) if (sys.argv[2:] or ['house'])[0]=='house' else nx.path_graph(5)
types=[]                                   # connected induced subgraphs of B up to isomorphism
def tid(g):
    for i,t in enumerate(types):
        if nx.is_isomorphic(g,t):return i
    types.append(nx.Graph(g));return len(types)-1
OPTS={}
def opts_of(g):                            # multisets (sorted tuples of type ids) of induced subgraphs of connected g
    out=set()
    for k in range(0,g.number_of_nodes()+1):
        for S in itertools.combinations(g.nodes(),k):
            h=g.subgraph(S);out.add(tuple(sorted(tid(h.subgraph(c)) for c in nx.connected_components(h))))
    return frozenset(out)
top=tid(B)
i=0
while i<len(types):OPTS[i]=opts_of(types[i]);i+=1
ALPHA=[len(nx.maximal_independent_set(t)) if False else max(len(s) for s in nx.find_cliques(nx.complement(t))) for t in types]
@lru_cache(None)
def down(F):
    S={()}
    for a in F:S={tuple(sorted(s+o)) for s in S for o in OPTS[a]}
    return frozenset(S)
def mobius(n):
    k1=tid(nx.empty_graph(1));G=(top,)*n;b=(k1,)*n
    I=[F for F in down(G) if sum(ALPHA[a] for a in F)>=n];I.sort(key=lambda F:(sum(types[a].number_of_nodes() for a in F),F))
    mu={}
    for F in I:
        mu[F]=1 if F==b else -sum(mu[X] for X in down(F) if X!=F and X in mu)
    return mu[G],len(I)
for n in range(1,int(sys.argv[1])+1):
    m,sz=mobius(n);c=comb(2*n,n)//(n+1);print(f'n={n} mu={m} Catalan={c} {"OK" if m==c else "*** DIFFERENT ***"} (interval size {sz}, {len(types)} piece types)',flush=True)
