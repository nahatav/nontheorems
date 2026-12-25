"""Independent check of c(2^n) for small n with sympy's divisor count (no sieve). usage: python c2n_check.py nmax"""
import sys
from math import isqrt
from sympy import divisor_count
for n in range(2, int(sys.argv[1]) + 1):
    N = 2 ** n
    c = sum((-1) ** k * int(divisor_count(N - k * k)) for k in range(1, isqrt(N - 1) + 1))
    print(f"n={n} c(2^n)={c} mod 4 = {c % 4}")
