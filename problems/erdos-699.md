# Erdos 699 (retired)

For 1 <= i < j <= n/2, is there a prime p >= i dividing gcd(C(n,i), C(n,j))?

Retired because the literature check, done after a short run, found prior work to n = 2e10 (kingsgold/erdos-699-binomial-gcd) and, for i = 3, to 1e24 (arshad3e/erdos-699-index-3).

Checked again 28 December 2026: P. J. Lee (github.com/Paulee314/erdos699, doi:10.5281/zenodo.25306666) has since searched every n below 2.2e12 and excluded every counterexample with j <= 4e9. A second run of ours, a Chinese remainder search with Lucas digit tests (s699.c, see research/erdos/LOG.md), found nothing for n <= 1e9; it is only an independent check of part of that range.

Our run to n = 2,000,000: no counterexample. Nine exceptions to the stricter p > i version: (10,3,5), (16,2,6), (28,3,14), (28,5,14), (244,3,122), (512,2,147), (2048,2,713), (2188,3,1094), (1594324,3,797162). For n = 2^k, 3 <= k <= 83, the exceptions are at k = 4, 9, 11, 41, 67. The prior work lists the same k values in that range, so none of this is new.

Lesson: search the literature before writing code.

Code: `src/erdos699/e699.cpp` (the search to n = 2,000,000) and `src/erdos699/e699_family.py` (the families
n = 2^k and n = 3^k + 1, in exact integers).
