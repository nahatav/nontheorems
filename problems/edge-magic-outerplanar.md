# k-edge-magic maximal outerplanar graphs (arXiv 1207.2977): holds for p = 5, 7, 11, 13

**Statement** (Lee, Alikhani, Lau, Kocay, 2012). Every maximal outerplanar graph of prime order p is k-edge-magic iff k = 2 (mod p): labels k, ..., k+q-1 on the
q = 2p-3 edges, all vertex sums equal mod p. The authors checked p = 5, 7. "Only if" is a counting identity; the content is existence for k = 2.
**Status, checked 24 December 2026.** No proof, counterexample or search found.

`src/edgemagic/outerem.cpp` finds a labelling for every graph: p = 11 (228 graphs), p = 13 (2,282), and 40 random graphs at p = 17; `verify/check_outerem.py` confirms each one.
The number of tries needed grows more slowly than the search space, and solutions multiply with p, so a counterexample at larger p is very unlikely.
Degenerate exception: p = 3 (the triangle) is never k-edge-magic, since its three labels are distinct mod 3. The authors start at order 4, so this is not claimed as a refutation.
