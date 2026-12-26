# Positivity of coefficients in expansions of Habiro elements

## Statement

### Source

A. Goswami, A. K. Jha, B. Kim and R. Osburn, *Asymptotics and sign patterns for coefficients in expansions of Habiro elements*, Math. Z. 304 (2023), article 57, arXiv 2204.02628, Conjecture 4.1. Found through arXiv 2612.41011 (D. Chicharro Gordo), which proves part (1) and the knot case ℓ = 0 of part (2) for all positive torus knots.

(2) The coefficients of X_m^(ℓ)(1−q), X_m^(ℓ)(1/(1+q)) and X_m^(ℓ)((1−q)/(1+q)) are positive for all m ≥ 1 and 0 ≤ ℓ ≤ m−1. (3) The coefficients of G_k(1/(1+q)) and G_k((1−q)/(1+q)) are positive for all k ≥ 1. The 1−q case of (2) is checked in the paper for m ≤ 500 (Remark 3.4), and G_k(1−q) is proved (Corollary 3.6). Asymptotically all but finitely many coefficients are positive, so a failure can only sit among the first coefficients.

## What we checked

`src/habiro/coeffs.py` computes the coefficients exactly in Z[[x]]/(x^(N+1)) from the q-hypergeometric definitions; `src/habiro/scan.py N MMAX KMAX` looks for a coefficient ≤ 0.

Controls: X_1 gives the Fishburn numbers (1−q) and the primitive Fishburn numbers (1/(1+q)); Tables 5, 6 and 8 of the paper are reproduced exactly (all rows, all printed terms).

Two remarks on the paper's text:
- In (3.19) the exponent is printed with 2n_{k−1}² + n_{k−1}; only 2n_i² + 2n_i for every i < k reproduces Table 8 (from k = 3 on).
- Table 7 (G_k(1/(1+q))) does not agree with Table 8: since (1−q)/(1+q) = 1/(1+y) with y = 2q/(1−q), Table 7's k = 1 row would give 14 as the q² coefficient of Table 8's first row, which is 6. Our values for G_k(1/(1+q)) (k = 1: 1, 1, 1, 3, 12, 64, …) are consistent with Table 8 and with the paper's formula for g_f(n) in Section 4.

| series | range | coefficients checked | result |
|---|---|---|---|
| X_m^(ℓ)(1/(1+q)), X_m^(ℓ)((1−q)/(1+q)) | 1 ≤ m ≤ 10, all ℓ (55 series each) | n ≤ 40 | all positive |
| G_k(1/(1+q)), G_k((1−q)/(1+q)) | 1 ≤ k ≤ 15 | n ≤ 40 | all positive |

No counterexample. Rerun: `python src/habiro/scan.py 40 10 15` (about 30 minutes). Unreviewed.
