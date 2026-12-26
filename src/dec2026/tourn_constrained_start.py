"""Near-regular tournament of even order n in which the a vertices A of V+ send all their arcs into V- to a set B of
b vertices.  Prints the tournament (gentourng format) and then the forced arcs as 'u v' lines (u beats v).
Usage: mkcon.py n a b seed"""
import random, sys
n, a, b, seed = map(int, sys.argv[1:5]); h = n // 2; random.seed(seed)
Vp = list(range(h)); Vm = list(range(h, n)); A = Vp[:a]; B = Vm[:b]
forced = [(v, x) for x in A for v in Vm if v not in B]          # V- \ B beats A
win = {}
for i in range(n):
    for j in range(i + 1, n): win[(i, j)] = random.random() < 0.5
def setarc(u, v):
    if u < v: win[(u, v)] = True
    else: win[(v, u)] = False
for u, v in forced: setarc(u, v)
fset = {(min(u, v), max(u, v)) for u, v in forced}
free = [e for e in win if e not in fset]
target = {v: (h if v in Vp else h - 1) for v in range(n)}
def outdeg():
    d = [0] * n
    for (i, j), w in win.items(): d[i if w else j] += 1
    return d
def err(): d = outdeg(); return sum(abs(d[v] - target[v]) for v in range(n))
e0 = err(); steps = 0
while e0 and steps < 200000:
    e = random.choice(free); win[e] = not win[e]; e1 = err(); steps += 1
    if e1 <= e0: e0 = e1
    else: win[e] = not win[e]
if e0: sys.exit("no tournament found")
print(''.join('1' if win[(i, j)] else '0' for i in range(n) for j in range(i + 1, n)))
for u, v in forced: print(u, v)
