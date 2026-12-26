# Independent check: does a cubic graph have a 2-homogeneous colouring (proper; every open neighbourhood sees exactly 2 colours)?
# Different method from homcol.c: most-constrained-vertex-first search over colours 0..n-1 with "new colour = max+1" symmetry breaking,
# plus a brute-force cross-check on small graphs.
import sys, itertools
def dec(s):
    n=ord(s[0])-63; bits=''.join(format(ord(c)-63,'06b') for c in s[1:]); adj=[set() for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]=='1': adj[i].add(j); adj[j].add(i)
            k+=1
    return n,adj
def ok_nb(v,col,adj):
    cs=[col[u] for u in adj[v] if col[u] is not None]
    k=len(set(cs))
    if k>2: return False
    if len(cs)==len(adj[v]) and k!=2: return False
    return True
def search(n,adj,maxc):
    col=[None]*n
    def rec(used):
        un=[v for v in range(n) if col[v] is None]
        if not un: return True
        # most constrained: most coloured neighbours
        v=max(un,key=lambda x:sum(col[u] is not None for u in adj[x]))
        for c in range(min(used+1,maxc)):
            if any(col[u]==c for u in adj[v]): continue
            col[v]=c
            if ok_nb(v,col,adj) and all(ok_nb(u,col,adj) for u in adj[v]) and rec(max(used,c+1)): return True
            col[v]=None
        return False
    return rec(0)
def bridgeless(n,adj):
    for u in range(n):
        for v in adj[u]:
            if v<u: continue
            seen={0}; st=[0]
            while st:
                x=st.pop()
                for y in adj[x]:
                    if {x,y}=={u,v} : continue
                    if y not in seen: seen.add(y); st.append(y)
            if len(seen)<n: return False
    return True
def brute(n,adj,maxc):
    for col in itertools.product(range(maxc),repeat=n):
        if all(col[u]!=col[v] for u in range(n) for v in adj[u]) and all(len({col[u] for u in adj[v]})==2 for v in range(n)): return True
    return False
for s in sys.argv[1:]:
    n,adj=dec(s)
    print(s, 'n=%d cubic=%s bridgeless=%s'%(n, all(len(a)==3 for a in adj), bridgeless(n,adj)),
          'least colours:', next((k for k in range(3,n+1) if search(n,adj,k)), 'none'),
          ('brute<=4: %s' % brute(n,adj,4)) if n<=10 else '')
