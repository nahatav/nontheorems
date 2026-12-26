"""Build the tournament of Theorem 1.6 (arXiv 2612.36766) for even n >= 16 and print it in
gentourng format.  V+ = 0..n/2-1, A = 0..4, V- = n/2..n-1, B = n/2..n/2+2."""
import random, sys
n = int(sys.argv[1]); h = n // 2
A = list(range(5)); Vp = list(range(h)); Vm = list(range(h, n)); B = Vm[:3]
win = {}  # win[(i,j)] for i<j: True if i->j
def setarc(u, v):
    if u < v: win[(u, v)] = True
    else: win[(v, u)] = False
for i in range(5):
    for d in (1, 2): setarc(A[i], A[(i + d) % 5])
for a in A:
    for b in B: setarc(a, b)
    for v in Vm:
        if v not in B: setarc(v, a)
    for v in Vp:
        if v not in A: setarc(a, v)
rest = [v for v in range(n) if v not in A]
target = {v: (h if v in Vp else h - 1) for v in range(n)}
free = [(u, v) for i, u in enumerate(rest) for v in rest[i + 1:]]
random.seed(1)
for e in free: win[e] = random.random() < 0.5
def outdeg(v):
    return sum(1 for (i, j), w in win.items() if (i == v and w) or (j == v and not w))
def err():
    return sum(abs(outdeg(v) - target[v]) for v in range(n))
e0 = err()
while e0:
    e = random.choice(free); win[e] = not win[e]
    e1 = err()
    if e1 <= e0: e0 = e1
    else: win[e] = not win[e]
print(''.join('1' if win[(i, j)] else '0' for i in range(n) for j in range(i + 1, n)))
