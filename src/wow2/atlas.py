"""Smallest failures among all connected graphs on <=7 vertices, for the statements as posted."""
import sys;from conj import *
A=[rel(G) for G in nx.graph_atlas_g() if len(G)>2 and nx.is_connected(G)]
for k in sys.argv[1:]:
    f,m=ALL[k];bad=[];tested=0
    for G in A:
        if len(G)<m:continue
        r=f(G)
        if r is None:continue
        tested+=1
        if r[0]>r[1]:bad.append((len(G),nx.to_graph6_bytes(G,header=False).decode().strip(),str(r[0]),str(r[1])))
    print(f'#{k}: tested {tested}, failures {len(bad)}',bad[:3],flush=True)
