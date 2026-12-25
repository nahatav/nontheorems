"""Independent check of the A403651 counts, using the entry's own rule unsimplified (forbidden set, term set, v != x test).
usage: python check_a403651.py MMAX"""
import sys
M = int(sys.argv[1]); X = 12 * 2 ** M
inA = bytearray(4 * X + 100); inF = bytearray(4 * X + 100); a = [1, 2]; inA[1] = inA[2] = 1
while True:
    x = a[-1] + 1
    while True:
        v = -2 * a[-2] + 2 * a[-1] + 2 * x
        if not inF[x] and v != x and not (v > 0 and inA[v]): break
        x += 1
    if x >= X: break
    a.append(x); inA[x] = 1
    if v > 0: inF[v] = 1
F = [0, 1]
while len(F) <= M: F.append(F[-1] + F[-2])
for m in range(M + 1):
    c = sum(1 for t in a if t <= 12 * 2 ** m - 1)
    print(m, c, 9 * 2 ** m - F[m], c == 9 * 2 ** m - F[m])
