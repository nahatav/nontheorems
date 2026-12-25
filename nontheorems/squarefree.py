"""Claims that the terms of a fast-growing sequence are all squarefree, all prime, or never divisible by something
usually fail: each term is divisible by q^2 with probability about 1/q^2. This module estimates how far to look
and finds a q^2 that divides some term without ever computing the (huge) term itself.

    from nontheorems.squarefree import scan, expected_square_hits
    # OEIS A083020: a(n) = 3^(3^n) + 2. Track v = 3^(3^n) mod q^2 by v -> v^3.
    hits = scan(lambda q2: (3 % q2, lambda v: pow(v, 3, q2), lambda v: (v + 2) % q2), qmax=100, nmax=200)
    # -> first hit (q=31, n=18): 31^2 divides 3^(3^18) + 2
"""
from sympy import primerange

def scan(make, qmax, nmax, qmin=2, stop_at_first=False):
    """make(q2) returns (v0, step, term): the state for n = 0, the map from state n to state n+1 (mod q2),
    and the value of a(n) mod q2 computed from the state. Returns a list of (q, n) with q^2 | a(n), sorted by n."""
    hits = []
    for q in primerange(qmin, qmax + 1):
        q2 = q * q
        v, step, term = make(q2)
        for n in range(nmax + 1):
            if term(v) == 0:
                hits.append((q, n))
                if stop_at_first:
                    break
            v = step(v)
    return sorted(hits, key=lambda t: (t[1], t[0]))

def expected_square_hits(nterms, qmax, qmin=2):
    """Heuristic expected number of pairs (q, n) with q^2 | a(n), for n < nterms and qmin <= q <= qmax prime,
    if the terms behave like random integers. Above about 3, a search that finds nothing is itself informative."""
    return nterms * sum(1 / q ** 2 for q in primerange(qmin, qmax + 1))
