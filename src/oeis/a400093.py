"""OEIS A400093: a(n) = n for n <= 3, else the number of subsets S of {1..n-1} with sum of a(k), k in S, equal to n.
Conjecture (entry): a(n+1) > a(n) for all n >= 15 (checked by the entry to 20,000). Exact big-integer DP, as in the entry.
usage: python a400093.py N"""
import sys
N = int(sys.argv[1]); dp = [1] + [0] * N; a = []
for n in range(1, N + 1):
    t = n if n <= 3 else dp[n]
    a.append(t)
    if t <= N:
        for m in range(N, t - 1, -1): dp[m] += dp[m - t]
bad = [n for n in range(15, N) if not a[n] > a[n - 1]]   # a[n] is a(n+1)
print(f"N={N}: first terms {a[:20]}; violations of a(n+1) > a(n), n >= 15: {bad[:10]}; a(n) > n fails at: {[n for n in range(8, N+1) if not a[n-1] > n][:10]}")
