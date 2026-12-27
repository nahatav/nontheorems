"""p_r(N) mod m in plain Python, for small checks of r-goodness (arXiv 2612.35186, Definition 2.3).
p_r counts r-coloured partitions: the coefficients of prod (1 - q^n)^(-r)."""


def pr_mod(r, N, m):
    """p_r(0), ..., p_r(N) modulo m, by dividing r times by Euler's pentagonal series."""
    pent = []
    k = 1
    while k * (3 * k - 1) // 2 <= N:
        s = 1 if k % 2 else -1
        pent.append((k * (3 * k - 1) // 2, s))
        if k * (3 * k + 1) // 2 <= N: pent.append((k * (3 * k + 1) // 2, s))
        k += 1
    pent.sort()
    a = [1] + [0] * N
    for _ in range(r):
        c = [0] * (N + 1)
        for n in range(N + 1):
            acc = a[n]
            for g, s in pent:
                if g > n: break
                acc += s * c[n - g]
            c[n] = acc % m
        a = c
    return a


def residues(r, m, samples):
    """p_r(N) mod m for the first `samples` values N >= ceil(r/24) with 24N = r (mod m)."""
    c0 = r * pow(24, -1, m) % m
    Ns = [c0 + m * j for j in range(samples + 1)]
    Ns = [x for x in Ns if x >= (r + 23) // 24][:samples]
    a = pr_mod(r, Ns[-1], m)
    return [a[x] for x in Ns]


if __name__ == "__main__":
    import sys
    r, m, samples = map(int, sys.argv[1:4])
    seen = set(residues(r, m, samples))
    print(f"r = {r}, m = {m}: {len(seen)} of {m} residues among the first {samples} values;",
          "missing", sorted(set(range(m)) - seen))
