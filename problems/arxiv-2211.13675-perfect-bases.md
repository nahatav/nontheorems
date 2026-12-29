# Perfect restricted s-bases in finite abelian groups

## Statement

### Source

B. Bajnok, C. Berson and H. A. Just, *On perfect bases in finite abelian groups*, Involve 15 (2022), 525–536, arXiv 2211.13675, Section 4. Found through arXiv 2612.41269 (Chakraborty), which cites its Question 12.

### Definition

A subset A of a finite abelian group G with |A| = m is a *perfect restricted s-basis* if every element of G is the sum of at most s distinct elements of A in exactly one way (the empty sum is 0). Then |G| = Σ_{h ≤ s} C(m, h), and it is enough to check that these sums are pairwise distinct.

## What is known

m ≤ s: exactly the groups of order 2^m. m = s+1: the cyclic group of order 2^(s+1) − 1 (powers of 2). m = 2s+1: Z2^(2s) and Z2^(2s−2) × Z4. For s = 2 the complete list is Z2, Z4, Z7, Z2², Z2⁴, Z2² × Z4 (their Theorem 3).

### Questions (verbatim in the paper)

- Q6. Are there noncyclic groups with a perfect restricted s-basis of size s+1?
- Q7. Are there groups with one of size m, s+2 ≤ m ≤ 2s?
- Q10. Are there other groups of order 2^(2s) with one of size 2s+1?
- Q11. Are there groups with one of size m ≥ 2s+2?

The authors write that they had not found examples; the range of their search is not stated.

Checked 28 December 2026: Q6 has been answered no and Q11 yes by others in Lean (lean4human L4H-20261209-215240-12F9,
10 December 2026, and L4H-20261211-050141-6149, 11 December 2026; the Q11 example is a Golay-code quotient of order 2048
with s = 3 and m = 23). Q7 and Q10 are still open.

## What we checked

`src/perfectbasis/search.c`: exhaustive backtracking over subsets {a1 < … < am} of Z_n1 × … × Z_nk, keeping the sums of at most s distinct chosen elements and pruning at the first repeat. No symmetry reduction, so every basis is found (counted as ordered sets in the element order). Group orders follow from |G| = Σ_{h ≤ s} C(m, h). `verify/check_perfect_bases.py` repeats the small cases by trying every
subset, with no shared code.

Controls, matching the paper: bases exist in Z4, Z7, Z2² × Z4, Z2⁴ (s = 2) and none in Z11, Z16, Z2 × Z8, Z4² (s = 2); Z15 has {1, 2, 4, 8} (s = 3); Z63 has {1, 2, 4, 8, 16, 32} (s = 5).

| question | s | m | order | groups | bases |
|---|---|---|---|---|---|
| Q6 | 5 | 6 | 63 | Z3 × Z21 | none |
| Q7 | 3 | 5 | 26 | Z26 | none |
| Q7 | 3 | 6 | 42 | Z42 | none |
| Q7 | 4 | 6 | 57 | Z57 | none |
| Q10 | 3 | 7 | 64 | all 11 abelian groups of order 64 | only Z2⁶ and Z2⁴ × Z4 (the known ones) |
| Q7 | 4 | 7 | 99 | Z99, Z3 × Z33 | none |
| Q7 | 5 | 7 | 120 | Z120, Z2 × Z60, Z2 × Z2 × Z30 | none |
| Q7 | 4 | 8 | 163 | Z163 | none |
| Q11 | 3 | 8 | 93 | Z93 | none |
| Q11 | 3 | 9 | 130 | Z130 | none |
| Q11 | 3 | 10 | 176 | Z176, Z4 × Z44 | Z2 × Z2 × Z44 also none; Z2 × Z88 and Z2 × Z2 × Z2 × Z22 undecided (3 h limit) |
| Q7 | 5 | 8 | 219 | Z219 | undecided (3 h limit) |
| Q7 | 6 | 8 | 247 | Z247 | undecided (3 h limit) |
| Q11 | 4 | 10 | 386 | Z386 | undecided (3 h limit) |
| Q7 | 5 | 9 | 382 | Z382 | undecided (3 h limit) |
| Q7 | 6 | 9 | 466 | Z466 | undecided (3 h limit) |
| Q11 | 3 | 11 | 232 | Z232, Z2 × Z116, Z2 × Z2 × Z58 | undecided (3 h limit) |
| Q11 | 3 | 12 | 299 | Z299 | undecided (3 h limit) |
| Q10 | 4 | 9 | 256 | Z256, Z2 × Z128, Z4 × Z64 and nine more abelian groups | undecided (3 h limit each) |

Orders 2^(s+1) − 1 for s = 3, 4, 6, 7, 8, 9, 10 are squarefree or prime, so the next noncyclic case of Q6 is s = 11 (order 4095, Z3 × Z1365).

Not run: the other abelian groups of order 256 for Q10, and Q11 at order 562. Exhaustive search slows sharply past order 200, so these and the undecided cases need symmetry reduction or a SAT encoding.

So far every answer is negative, which agrees with what the authors expected. Unreviewed.
