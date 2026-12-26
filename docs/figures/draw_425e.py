"""Figure for the README: the 12-vertex counterexample to WOWII 425e. Every highlighted set is computed here, not typed in."""
import networkx as nx,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
G=nx.from_graph6_bytes(b'K_??ww[XJNNd');t=nx.triangles(G);N={v:set(G[v])|{v} for v in G}
T=[v for v in G if t[v]==min(t.values())];D=[v for v in G if any(u!=v and N[u]<=N[v] for u in G)]
S=min(nx.find_cliques(nx.complement(G)),key=lambda s:(len(s),sorted(s)))
assert len(S)==5 and len(T)==1 and G.subgraph(D).number_of_edges()==0
pos=nx.kamada_kawai_layout(G)
def clear(pos):                       # smallest distance from an edge to a vertex not on it
    m=9
    for a,b in G.edges:
        for v in G:
            if v not in(a,b):u=pos[b]-pos[a];q=min(1,max(0,(pos[v]-pos[a])@u/(u@u)));m=min(m,((pos[v]-pos[a]-q*u)**2).sum()**.5)
    return m
rng=__import__('numpy').random.default_rng(1);best=clear(pos)
for _ in range(4000):                 # small random moves that never reduce the clearance
    v=int(rng.integers(len(G)));old=pos[v];pos[v]=old+rng.normal(0,.05,2);c=clear(pos)
    if c>=best and abs(pos[v]).max()<1.05:best=c
    else:pos[v]=old
print('clearance',round(best,3));fig,ax=plt.subplots(figsize=(7.2,4.6),dpi=200);nx.draw_networkx_edges(G,pos,ax=ax,edge_color='#8a94a3',width=1.1)
nx.draw_networkx_nodes(G,pos,ax=ax,node_size=430,node_color=['#1f5fa8' if v in S else 'white' for v in G],edgecolors=['#c8452d' if v in T else '#d99a1c' if v in D else '#2b3440' for v in G],linewidths=[3.2 if v in T+D else 1.3 for v in G])
nx.draw_networkx_labels(G,pos,ax=ax,font_size=9,font_color='#2b3440',labels={v:v for v in G if v not in S});nx.draw_networkx_labels(G,pos,ax=ax,font_size=9,font_color='white',labels={v:v for v in S})
h=[plt.Line2D([],[],ls='',marker='o',ms=9,mfc=f,mec=e,mew=w,label=l) for f,e,w,l in(('#1f5fa8','#2b3440',1.3,'a smallest independent dominating set (5 vertices)'),('white','#c8452d',3,'$T_{\\min}$: the one vertex in fewest triangles'),('white','#d99a1c',3,'$D$: the one neighbour dominator'))]
ax.legend(handles=h,loc='upper center',bbox_to_anchor=(.5,.02),frameon=False,fontsize=8.5,ncol=1);ax.axis('off');fig.savefig('docs/figures/wowii-425e.png',bbox_inches='tight',facecolor='white');print('T',T,'D',D,'S',S)
