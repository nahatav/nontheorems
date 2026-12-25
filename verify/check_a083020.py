"""OEIS A083020 conjecture: 3^(3^n) + 2 is squarefree for every n. Check that 31^2 divides 3^(3^n) + 2 exactly when
n = 18 (mod 60), for 0 <= n < 600, using modular exponentiation (exact integers, no factoring of the huge numbers).
usage: python verify/check_a083020.py"""
M = 31 * 31
hits = [n for n in range(600) if (pow(3, 3 ** n % 930 + 930, M) + 2) % M == 0]   # 3 is a unit mod 961, phi(961) = 930
assert all(pow(3, 3 ** n, M) == pow(3, 3 ** n % 930 + 930, M) for n in range(40))   # exponent reduction agrees with direct
assert hits == list(range(18, 600, 60)), hits
print("31^2 divides 3^(3^n)+2 for n =", hits[:4], "... (n = 18 mod 60); first counterexample n = 18: True")
