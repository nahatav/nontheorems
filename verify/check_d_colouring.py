"""Independent check of src/colouring/dcol.c: exact D-chromatic index with diamonds listed explicitly as subgraphs.
Input: lines "graph6 value" as printed by `dcol exact`. Prints mismatches and a total.
Usage: geng -cq 7 | dcol exact > x.txt; python verify/check_d_colouring.py x.txt
"""
import sys, itertools
def dec(s):
    n=ord(s[0])-63; bits=''.join(format(ord(c)-63,'06b') for c in s[1:]); A=[[0]*n for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]=='1': A[i][j]=A[j][i]=1
            k+=1
    return n,A
bad=0; cnt=0
for line in open(sys.argv[1]):
    if len(line.split())!=2: continue
    s,val=line.split(); val=int(val)
    n,A=dec(s)
    E=[(i,j) for i in range(n) for j in range(i+1,n) if A[i][j]]
    idx={e:t for t,e in enumerate(E)}
    key=lambda a,b:idx[(min(a,b),max(a,b))]
    groups=[]
    for v in range(n):  # proper: edges at a vertex
        groups.append([key(v,u) for u in range(n) if A[v][u]])
    for a,b in E:       # diamonds: spine ab, tips x,y adjacent to both
        com=[x for x in range(n) if A[a][x] and A[b][x]]
        for x,y in itertools.combinations(com,2):
            groups.append([key(a,b),key(a,x),key(a,y),key(b,x),key(b,y)])
    nb=[set() for _ in E]
    for g in groups:
        for p in g:
            for q in g:
                if p!=q: nb[p].add(q)
    def ok(k):
        col=[-1]*len(E)
        def rec(i,used=0):
            if i==len(E): return True
            for c in range(min(k,used+1)):
                if all(col[q]!=c for q in nb[i]):
                    col[i]=c
                    if rec(i+1,max(used,c+1)): return True
            col[i]=-1
            return False
        return rec(0)
    k=0 if not E else 1
    while E and not ok(k): k+=1
    cnt+=1
    if k!=val: bad+=1; print('MISMATCH',s,val,k)
print('graphs',cnt,'mismatches',bad)
