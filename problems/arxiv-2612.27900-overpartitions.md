# Congruences for restricted overpartitions modulo powers of 13 and 7 (arXiv 2612.27900, Conjectures 7.1, 7.2)

## Statement

### Source

A. M. Alanazi and M. P. Saikia, *Two-Parameter Restricted Overpartitions and their Arithmetic Properties*,
arXiv 2612.27900v1 (17 Dec 2026), Section 7. P_{l,mu}(n) counts l-regular overpartitions of n whose overlined parts are
also mu-regular; its generating function is f2 fl^2 fmu f(2 l mu) / (f1^2 f(2l) f(2mu) f(l mu)), f_k = prod_j (1 - q^{kj}).

### Conjecture 7.1

For all k ≥ 1 and n ≥ 0, P_{13,2}(4·13^k (n+1) − 1) ≡ 0 (mod 13^k).
Authors' checks: k = 1, 2 proved (Radu–Sellers); k = 3 for n ≤ 149; k = 4 for n ≤ 24; k = 5 for n ∈ {0, 1}.

### Conjecture 7.2

For all k ≥ 1 and n ≥ 0, P_{7,4}(4·7^k (n+1) − 1) ≡ 0 (mod 7^{1+⌊k/2⌋}).
(The stronger modulus 7^k fails at k = 3: P_{7,4}(1371) ≡ 196 mod 343.) Authors' checks: k = 3, 4, 5, 6 for the first
160, 100, 25 and 5 values of n.

## What is known

Checked 28 December 2026: Claimed proved in [hexagon 2612.05976](https://hexagonmath.org/abs/2612.05976) (22 December 2026), which also shows that neither exponent can be raised. The text is marked as AI-generated and not checked by a human.

### Prior work

25 Dec 2026: GitHub code and issues for the paper number; nothing.

## What we checked

### Method

`src/overpart/rop.cpp` builds the series modulo 13^6 or 7^5 up to q^N by multiplying and dividing by the f_k
with Euler's pentagonal series. Controls: it reproduces P_{7,4}(28n+27) ≡ 0 (mod 7) (Theorem 1.10), the congruences (7.9)
and (7.10), and P_{7,4}(1371) ≡ 196 (mod 343); its first terms agree with a direct count from the definition.

## Result

### Ranges (25 December 2026)

7.1 to N = 2·10^7 (k = 4: n ≤ 174; k = 5: n ≤ 12; k = 6: n = 0, never checked by the
authors). 7.2 to N = 2.4·10^7 (k = 5: n ≤ 355; k = 6: n ≤ 49; k = 7: n ≤ 6; k = 8: n = 0, never checked by the authors).

### Result for 7.1 (25 December 2026)

Holds in every case checked: k = 4 for n ≤ 174, k = 5 for n ≤ 12, and k = 6 at
n = 0 (P_{13,2}(19307235) ≡ 0 mod 13^6). Run time about 90 minutes for the series to 2·10^7 modulo 13^6.

### Result for 7.2 (25 December 2026)

Holds in every case checked: k = 4 for n ≤ 2497 and k = 5 for n ≤ 355
(mod 7^3), k = 6 for n ≤ 49 and k = 7 for n ≤ 6 (mod 7^4), and k = 8 at n = 0 (mod 7^5). The authors had checked k = 3 to
6 for the first 160, 100, 25 and 5 values; k = 7 and 8 were not checked before.
