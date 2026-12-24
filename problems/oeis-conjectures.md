# Conjectures stated in OEIS entries

Source: the official OEIS export (`oeis/oeisdata`), 21,582 entries containing the word "conjecture"; b-files by the bulk route their README describes. Code in `src/oeis`.

## Counterexample: A403966 ("a(n) is squarefree (n >= 7)")
Entry dated 22 December 2026. a(n) = n# * Sum_{k=0..n-1} k# * Bernoulli(k, 1), with k# the primorial.

**False: a(1589) is divisible by 1709^2.** a(1589) has 4,469 digits, and a(1590) = a(1589) fails too.

Check: `verify/check_a403966.py` (integers and fractions only). It reproduces the 26 listed terms, computes the whole integer a(1589), and separately recomputes the sum modulo 1709^2 from the defining Bernoulli recurrence.

- How it was found: the entry says a prime dividing a(n) is larger than n, so a prime p matters only for n < p, and p^2 divides a(n) with chance about 1/p^2 for each new value. Values change only at odd n, which gives about 1/(2p) per prime. The sum of 1/(2p) over primes diverges, so squarefree claims of this kind should fail.
- Range (`src/oeis/primbern.cpp`): every prime p <= 65,500 and every n < p. The only hits are 7^2 at n = 5 (the entry already excludes n < 7; n = 6 has the same value) and 1709^2 at n = 1589.
- Not claimed: that 1589 is the smallest n. Squares of primes above 65,500 were not tested for smaller n.
- Sister sequence **A403965** (Bernoulli(k, 0), "squarefree for n >= 1"): no counterexample in the same range. It should fail as well, but the expected number of hits grows only like log log p.
- Novelty: no earlier refutation found (GitHub code search, web search, 24 December). Low significance: a two-day-old remark in an entry, and a failure that heuristics predict. Not reported to OEIS.

## Rediscovered: cellular automaton formulas
780 cellular automaton sequences recomputed (row values to stage 400 in 2D and 500 in 1D). No mismatch with any listed term. 1,694 conjectured formulas tested, 1,680 hold, 446 skipped. All failures were known already:

| Entries | First failure | Who had it |
|---|---|---|
| A267514 | n = 62 | R. J. Mathar, 2019, in the entry |
| A285842, A285945, A285946 | n = 28 | V. Haase, July 2026, in the entries |
| A281739, A281740, A281741, A281742 | n = 366 | disproofs in lefttosolve2/open-math-agents |

Recheck with separate code: `verify/check_oeis_ca.py` (five of the eight entries).

## Formulas against longer b-files
6,277 formulas read by machine; 57 contradict their own displayed terms (not examined, some are offset or reading problems). Of those with longer b-files, 4,190 were confirmed. Failures: A210247 and A285842, both already marked false in the entries. A285542 and A285543 looked false at n = 53 only because of floating point.

## Tested, no counterexample
| Entry | Claim | Range here |
|---|---|---|
| A403235 | no prime power p^n (n >= 2, p != 5) is a term | to 40,000; see below |
| A394038 | a(n) > 0 for n > 861 | to 300,000 |

**A403235 comes down to Wall-Sun-Sun primes** (short argument, unreviewed). For odd k the condition reads L_k * L_{2j} = +-2 (mod k). With k = p^n, L_k = 1 (mod p), so L_{2j} = +-2 (mod p). Since L_{2j} -+ 2(-1)^j is 5F_j^2 or L_j^2, the same congruence holds mod p^2. Then L_p = 1 (mod p^2), which means p is a Wall-Sun-Sun prime. None is known, so searching here is pointless.

## Next
- 18,947 entry numbers are already handled by other projects (`oneski/left-to-solve-dossiers` alone has 18,603), leaving 2,982 entries. Filter against those lists first.
- Uncovered squarefree claims to try with the same argument: A302109 (b), A225239, A096097, A127317.
- The 57 formulas that contradict their displayed terms.
