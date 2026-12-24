import sys,time;from conj import *;from build import *
L=[('267',g267()),('281',g281()),('287',g287()),('308',g308()),('399b',g399b()),('412d',g412d()),('422c',g422c()),('425d',g425(4)),('425e',g425(5)),('401b',rook(5))]
for k,G in L:
    G=rel(G);assert nx.is_connected(G);l,r,x=ALL[k][0](G);print(f'#{k}: n={len(G)} m={G.size()}  lhs={l} rhs={r} extra={x} ->','VIOLATED' if l>r else 'holds')
