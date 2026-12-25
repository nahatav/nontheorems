"""Independent check (networkx, no nauty) of a non-unimodal interval [K1, G]^c in the poset of connected graphs
ordered by induced containment (arXiv 1806.01821, Conjecture 5.2). usage: python verify/check_graph_poset.py <graph6>"""
import sys,itertools,networkx as nx
G=nx.from_graph6_bytes(sys.argv[1].encode());n=G.number_of_nodes()
print('G:',sys.argv[1],'n =',n,'edges:',sorted(G.edges()))
for conn in (True,False):
    ranks=[]
    for k in range(1,n+1):
        reps=[]
        for S in itertools.combinations(G.nodes(),k):
            F=G.subgraph(S)
            if conn and not nx.is_connected(F):continue
            if not any(nx.is_isomorphic(F,R) for R in reps):reps.append(nx.Graph(F))
        ranks.append(len(reps))
        if conn and k in (4,5,6):print('  connected classes on',k,'vertices:',[sorted(d for _,d in R.degree()) for R in reps])
    print('connected' if conn else 'all','induced subgraph classes by order:',ranks)
