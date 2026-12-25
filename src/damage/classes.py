"""Filter graph6 lines on stdin to a class, and append the connected domination number for chordal graphs.
usage: geng -c n | python classes.py chordal|clawfree"""
import sys, itertools, networkx as nx
kind = sys.argv[1]
for line in sys.stdin:
    s = line.strip()
    if not s: continue
    G = nx.from_graph6_bytes(s.encode())
    if kind == "chordal":
        if not nx.is_chordal(G): continue
        n = G.number_of_nodes()
        gc = next(k for k in range(1, n + 1) for S in itertools.combinations(G, k)
                  if nx.is_dominating_set(G, S) and nx.is_connected(G.subgraph(S))) if n > 1 else 0
        print(s, gc)
    elif kind == "clawfree":
        if any(len(nb) >= 3 and any(not G.has_edge(a, b) and not G.has_edge(a, c) and not G.has_edge(b, c)
               for a, b, c in itertools.combinations(nb, 3)) for nb in (list(G[v]) for v in G)): continue
        print(s)
