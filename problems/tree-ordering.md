# Oboudi's ordering of trees by independence polynomials (arXiv 1303.3222): rediscovered

G >= H means I(H,x) >= I(G,x) on [xi(G), 0], with xi the largest real root of the independence polynomial. T(n1,...,nk) is the tree with one centre and
k arms of n_i - 1 vertices.

| Conjecture | Outcome | First published by |
|---|---|---|
| 1. Any two trees of the same order are comparable | FALSE from order 8 on; all pairs of order at most 7 are comparable | Beaton and Cameron, arXiv 2006.05511 (2020), also with order 8 |
| T(n) > T(m) if and only if m is lexicographically larger than n (equal sums) | FALSE, smallest order 10 | the-omega-institute/trureturing, pull request 38700, also with order 10 |

**Order 10, one line.** (6,3,3) is lexicographically larger than (5,5,2), so T(5,5,2) > T(6,3,3) is claimed. But I(T(6,3,3)) - I(T(5,5,2)) = -x^4 (3x + 1), which is
negative on all of (xi, 0), since xi is about -0.255. The order is the reverse of the claim.

Code: `src/indpoly/trees.py`, `src/indpoly/spiders.py` (all arm lengths n_i >= 2, every order up to 10); `verify/check_spiders.py` recounts independent sets by brute force
and isolates the roots exactly. Both refutations were found here before the earlier ones turned up. The second was missed by GitHub code search and found by an extended web search.
