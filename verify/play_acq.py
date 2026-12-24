"""Independent proof check that a_t(T_n) <= K (arXiv 2612.32412). Standard library only; shares no code with src/.
Input: a file with n, then one part per line as "r,c" cells (row r = 0..n-1 has cells c = 0..2r; even c points up).
1. Builds the graph of T_n from the corner points of the n^2 unit triangles: two cells are adjacent when they share two corner points.
2. For each part, finds an order of moves inside the part by brute force.
3. Replays ALL moves on the whole board from one token per cell: a whole stack moves onto an adjacent non-empty stack at least as high.
4. Counts the stacks left. usage: play_acq.py FILE [MOVES_OUT]"""
import sys
L=[l for l in open(sys.argv[1]).read().split("\n") if l.strip()];n=int(L[0]);parts=[[tuple(map(int,q.split(","))) for q in l.split()] for l in L[1:]]
def corners(r,c):
    k=c//2
    return frozenset([(r,k),(r+1,k),(r+1,k+1)]) if c%2==0 else frozenset([(r,k),(r,k+1),(r+1,k+1)])
cells=[(r,c) for r in range(n) for c in range(2*r+1)];own={}
for q in cells:
    v=sorted(corners(*q))
    for i in range(3):own.setdefault(tuple(v[:i]+v[i+1:]),[]).append(q)
adj={q:set() for q in cells}
for e in own.values():
    assert len(e)<=2
    if len(e)==2:adj[e[0]].add(e[1]);adj[e[1]].add(e[0])
deg=[len(adj[q]) for q in cells];assert len(cells)==n*n and sum(deg)//2==3*n*(n-1)//2 and deg.count(1)==3 and max(deg)==3
def plan(S):
    seen=set()
    def go(st):
        if len(st)==1:return []
        key=frozenset(st.items())
        if key in seen:return None
        seen.add(key)
        for a in st:
            for b in adj[a]:
                if b in st and st[b]>=st[a]:
                    t=dict(st);t[b]+=t.pop(a);z=go(t)
                    if z is not None:return [(a,b)]+z
        return None
    return go({q:1 for q in S})
moves=[]
for S in parts:
    p=plan(S);assert p is not None,("cannot be gathered",S);moves+=p
board={q:1 for q in cells}
for a,b in moves:
    assert b in adj[a] and board.get(a,0)>0 and board.get(b,0)>=board[a],("illegal move",a,b)
    board[b]+=board[a];del board[a]
assert sum(board.values())==n*n
conj=-(-(n*n+2*n+10)//8);k=len(board)
print(f"T_{n}: {len(moves)} legal moves, {k} stacks left, stack sizes {sorted(board.values(),reverse=True)}")
print(f"conjectured minimum {conj}:",f"REFUTED, {k} < {conj}" if k<conj else "not contradicted")
if len(sys.argv)>2:open(sys.argv[2],"w",newline="\n").write("\n".join(f"{a[0]},{a[1]} -> {b[0]},{b[1]}" for a,b in moves)+"\n")
