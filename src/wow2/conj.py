"""WOWII conjectures as posted 2026-12-23: each returns (lhs, rhs, extra), claim is lhs<=rhs; None = hypothesis fails."""
from inv import *
def md(G):d=min(k for _,k in G.degree);return [v for v in G if G.degree(v)==d]
def c267(G):  # gamma_t >= CEIL dist_avg(A,V), girth>=5
    if nx.girth(G)<5:return None
    return int(ceil(dist_avg(G,md(G)))),gamma_t(G),dist_avg(G,md(G))
def c281(G):
    l=[lam_comp(G,v) for v in G];return gamma_t(G),l.count(min(l))+mu(G),(l.count(min(l)),mu(G))
def c287(G):return gamma_t(G),hh_first_zero(G)+mu(nx.complement(G)),(hh_first_zero(G),mu(nx.complement(G)))
def c308(G):  # maxine replaced by alpha>=maxine, which only helps the conjecture
    e=[len(G)-len(set(G[u])&set(G[v])) for u,v in nx.non_edges(G)]
    if not e:return None
    return gamma_t(G),Fr(alpha(G)+min(e),2),(alpha(G),min(e))
def c399b(G):
    a=alpha(G.subgraph([v for v in G if G.degree(v)>=3]))
    if a==0:return None
    return gamma_2(G),WP(G)+3//a,(WP(G),a)
def c399a(G):return gamma_2(G),WP(G)+alpha(G.subgraph(nx.center(G)))//2,WP(G)
def c412d(G):
    if not nx.is_bipartite(G):return None
    return gamma_t(G),len(crit_union(G)),None
def c422c(G):
    A=[v for v in G if 2*G.degree(v)<=len(G)];B=G.subgraph(set(G)-set(A));D=max((d for _,d in B.degree),default=0)
    return idom(G),alpha(G.subgraph(A))+2*(D//3),(alpha(G.subgraph(A)),D)
def Tm(G):t=tri(G);return sum(1 for v in G if t[v]==min(t.values()))
def c425d(G):
    P={v for v in G if G.degree(v)==1};S={u for p in P for u in G[p]}
    return idom(G),Tm(G)+sum(k4(G).values())+gamma(G.subgraph(set(G)-S)),Tm(G)
def c425e(G):return idom(G),4*Tm(G)+G.subgraph(ndom(G)).number_of_edges(),Tm(G)
def c401b(G):
    t=tri(G);f=sum(1 for v in G if t[v]==max(t.values()));T=max(sum(d.values()) for _,d in nx.all_pairs_shortest_path_length(G));return gamma_2(G),3*T//f,(T,f)
def S2(G):return [v for v in G if G.degree(v)==2]
def c415(which):
    def f(G):
        A2=S2(G);B2=[v for v in G if G.degree(v)<=2];X=A2 if which!='c' else B2;ep=sum(1 for v in G if v not in X and sum(u in X for u in G[v])==1)
        Y=B2 if which!='a' else {u for v in A2 for u in G[v]};iso=sum(1 for v in Y if not any(u in Y for u in G[v]));return (ep-1)*iso,len(crit_union(G)),(ep,iso)
    return f
def c413a(G):
    A=md(G);P=[v for v in G if G.degree(v)==1];N=lambda X:{u for v in X for u in G[v]};return nx.node_connectivity(G)*alpha(G.subgraph(set(G)-set(A)))+mu(G.subgraph(N(N(P)))),len(crit_union(G)),None
def c398(G):
    P=[v for v in G if G.degree(v)==1];N=lambda X:{u for v in X for u in G[v]};V=set(G)
    return gamma_2(G),G.subgraph(V-N(N(P))).number_of_edges()+sum(1 for v in G if len(set(G[v])&(V-N(P)))==1)+len(P),None
def c435(G):
    G2=nx.power(G,2);return alpha_2(G),max(nx.core_number(nx.complement(G)).values())+ -(-(1+G2.subgraph(md(G2)).number_of_edges())//3),None
def c382b(G):
    m=set(md(G));A1=[v for v in G if len(set(G[v])-m)==1];return gamma_2(G),-1+alpha(G)*(G.degree(next(iter(m)))+len(A1)),None
ALL={'267':(c267,3),'281':(c281,3),'287':(c287,3),'308':(c308,3),'399a':(c399a,3),'399b':(c399b,3),'412d':(c412d,3),'422c':(c422c,4),'425d':(c425d,4),'425e':(c425e,4),
 '401b':(c401b,3),'415a':(c415('a'),3),'415b':(c415('b'),3),'415c':(c415('c'),3),'413a':(c413a,3),'398':(c398,3),'435':(c435,4),'382b':(c382b,3)}
