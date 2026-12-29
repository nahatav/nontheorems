# Open statements taken from Formal Conjectures (December 2026)

## Statement

We parsed the 1,229 non-Erdős files of [google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)
and kept the 1,589 statements marked as open research problems (OEIS 433, Wikipedia 425, arXiv 211, Green's problems 129,
papers 127, books 116, Kourovka 86, other 62). From these we picked universal statements about finite objects that a
program can test case by case, and that no repository had already settled. Five are below.

1. OEIS [A391791](https://oeis.org/A391791) (R. Jehn). Coins of value 1, …, n are placed one per turn; before each turn one of
   two baskets is chosen at random, then the player chooses which remaining coin to put in it, and at the end takes the
   richer basket. Conjecture: for n > 9 an optimal first move is coin ⌊(n + 3)/2⌋.
2. OEIS [A394752](https://oeis.org/A394752). In the octal game .404 a move removes 1 or 3 tokens from a heap and splits the rest
   into two nonempty heaps. Conjecture: 286 is the largest heap size that is a second-player win.
3. OEIS [A399658](https://oeis.org/A399658) (A. Ferudun). A walk on the integers starts at 0 and on its j-th visit to x jumps to
   x − j if x > 0 and to x + j otherwise; a(n) is the number of jumps until the n-th return to 0. Conjecture: a(n) ≥ n² − 5n.
4. Toda primes ([arXiv 2511.19744](https://arxiv.org/abs/2511.19744), McKean). An odd prime p is a Toda prime of n if
   (p − 1) divides 4n and p does not divide n. Conjecture: every n ≥ 1 has at least two Toda primes.
5. A theta-type arithmetic sum S(k) ([arXiv 2501.03234](https://arxiv.org/abs/2501.03234), Berndt, Bhat, Meyer, Xie and
   Zaharescu, Conjectures 1.1 and 4.1-4.3). For primes k: S(k) > 0, S(k) > k for k > 5, S(k) > 2k for k > 233 and
   S(k) > 3k for k > 3119.

## What is known

Prior-work search on 26 December (arXiv, OEIS, GitHub code and issues):

- A391791 is false for all large n. A Lean proof merged on 19 December in
  [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (PR 303798, reviewed in issue 324121)
  shows that opening with ⌊(n + 3)/2⌋ − 1 is strictly better for every sufficiently large n. It gives no explicit
  threshold, and its authors report that exact computation agrees with the conjecture for 10 ≤ n ≤ 28. No explicit
  counterexample is known.
- A394752: S. A. Irvine checked heap sizes to 250,000 (OEIS comment). A formalisation request is open in formal-conjectures.
- A399658: the entry checks n ≤ 100,000. [shaivsaga/formal-math-shelf](https://github.com/shaivsaga/formal-math-shelf) proves
  the bound in Lean for special families (n tied to the multiplicative order of 2, and powers of 3 and 5), not in general.
- 2501.03234: Conjecture 4.4 is proved in a preprint by Fraser (Zenodo, November 2026), and a formal-conjectures issue reduces
  the four open conjectures to bounds on one quantity. No counterexample has been reported. Checked 28 December 2026:
  S(p) > 0 for every prime p has since been proved in hexagon 2612.10597 (28 December 2026, Lean), with S(p) > p/1250,
  so three bounds remain open: S(k) > k, 2k and 3k.
- Toda primes: no other computation found.

## What we checked

All programs are in `src/formalconj/` and use exact integer arithmetic.

| Statement | Method | Range | Result |
|---|---|---|---|
| A391791 | dynamic programming over (coins left, basket difference), layer by layer, values scaled by 2^k so they stay integers (`baskets.c`; `baskets_brute.py` plays the game directly for n ≤ 8) | n ≤ 23 | holds; reproduces all 22 listed terms and finds a(23) = 884,741,548 |
| A394752 | Grundy values from the move rule, with a test for ultimate periodicity (`octal.c`) | heaps ≤ 10⁶ | no P-position after 286; every value is at most 256, and no period p ≤ N/3 can be confirmed within N = 10⁶, so periodicity does not yet prove the conjecture |
| A399658 | direct simulation (`walk.c`) | n ≤ 524,288 = 2¹⁹ | holds; min (a(n) − n²)/n = −3.3854 at n = 16,384, as in the entry; at n = 2¹⁹ the value is −2.9992 |
| Toda primes | sieve over p − 1 dividing 4n (`toda.c`) | n ≤ 3·10⁸ | every n has at least two |
| S(k) | S(k) as a sum of floor sums, O(log k) per term (`thetaS2.c`), checked against direct summation for k < 300 | primes k ≤ 10⁶ (52,501 above 300,000 on the cloud machine) | all four bounds hold; min S(k)/k for k > 3119 is 3.0254, at k = 4139, and 4.6045 (k = 750,749) above 300,000 |

The A391791 computation stops below the range already checked by others, so it adds nothing new to that problem. Its
use is as a fast exact solver, since a run at n = 23 takes about 30 seconds. Unreviewed.

## Result

No counterexample in the ranges above. A391791 is known to be false, but only for unspecified large n.
