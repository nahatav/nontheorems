# Conjectures stated in OEIS entries

Source: the official OEIS export (`oeis/oeisdata`), 21,582 entries containing the word "conjecture"; b-files by the bulk route their README describes. Code in `src/oeis`.

## Counterexample: A403966 ("a(n) is squarefree (n >= 7)")

Entry dated 22 December 2026. a(n) = n# * Sum_{k=0..n-1} k# * Bernoulli(k, 1), with k# the primorial.

### False: a(1589) is divisible by 1709^2

a(1589) has 4,469 digits, and a(1590) = a(1589) fails too.

Check: `verify/check_a403966.py` (integers and fractions only). It reproduces the 26 listed terms, computes the whole integer a(1589), and separately recomputes the sum modulo 1709^2 from the defining Bernoulli recurrence.

- How it was found: the entry says a prime dividing a(n) is larger than n, so a prime p matters only for n < p, and p^2 divides a(n) with chance about 1/p^2 for each new value. Values change only at odd n, which gives about 1/(2p) per prime. The sum of 1/(2p) over primes diverges, so squarefree claims of this kind should fail.
- Range (`src/oeis/primbern.cpp`): every prime p <= 65,500 and every n < p. The only hits are 7^2 at n = 5 (the entry already excludes n < 7; n = 6 has the same value) and 1709^2 at n = 1589.
- Not claimed: that 1589 is the smallest n. Squares of primes above 65,500 were not tested for smaller n.
- Sister sequence **A403965** (Bernoulli(k, 0), "squarefree for n >= 1"): no counterexample in the same range. It should fail as well, but the expected number of hits grows only like log log p.
- Novelty: no earlier refutation found (GitHub code search, web search, 24 December). Low significance: a two-day-old remark in an entry, and a failure that heuristics predict. An edit was submitted to the OEIS on 25 December; on 28 December the entry still states the conjecture. S. Kapre found the same witness independently and posted it on Zenodo on 26 December ([doi:10.5281/zenodo.25661839](https://doi.org/10.5281/zenodo.25661839)).

## Found again here, others were first

- A083020, "3^(3^n) + 2 is squarefree for every n" (2003). False: 31^2 divides it for every n == 18 (mod 60), 29^2 for every n == 73 (mod 84). Found by walking v -> v^3 mod q^2 over primes q (`src/oeis/a083020.cpp`) and rechecked with the exact exponent 3^18 in Python. Already refuted in lefttosolve2/open-math-agents (28 November 2026, n = 73) and listed in VikramMenon09/oeis-counterexamples (n = 18). n = 0..3 are squarefree.
- A096098, conjecture (1) "every concatenation is squarefree": false on the entry's own data. a(12) = 49 divides the concatenation of a(1..11), and a(14) = 9 that of a(1..13). Trivial, and the entry already notes that 49 and 9 are terms.

## Settled as true here (short proofs, nobody else has reviewed them)

### A072041: every "-1, no such number" value is correct

a(n) = smallest N equal to k + reverse(k) for exactly n integers k. The entry calls its -1 values conjectural, with "a rather low degree of confirmation" (later checked for k <= 10^8).

#### Result

For n >= 1 the value n is attained if and only if n is 7-smooth or n is one of the exceptional totals 67, 68, 521, 524, 528, 530, 536, 544, 641, 642, 664, 668, 4123, ... So all -1 terms listed (n <= 54) are right.

1. Let k have d digits. The pair sums s_i = k_i + k_(d-1-i) lie in 0..18, form a palindrome, and N = sum s_i 10^i.
2. For fixed d, N determines s. If s and t give the same N, then e = s - t is a palindrome with entries in [-18, 18] and e_0 divisible by 10. If |e_0| = 10, the outer entry contributes 10^d in absolute value, while the entries below it contribute at most 18(10^(d-1) - 1)/9 < 10^d. So e_0 = 0, and the argument repeats inwards.
3. The number of k giving s is a product of digit-pair counts: at most 9 for the outer pair, at most 10 for the others, and 1 for a middle digit. Such a product is 7-smooth.
4. N lies in [10^(d-1), 2*10^d), so at most two lengths d, d+1 are possible. The count is P or P + Q.
5. Every 7-smooth n >= 2 is attained: write n as a product of digits 2..9 and use them as pair sums. There are no carries, the leading digit is at least 2, and so no other length works. n = 1 is attained by N = 0.
6. Sums P + Q: both digit strings are read from the two ends at once. Only a carry, a high remainder and the last pair sum need remembering, so this is a finite automaton (`src/oeis/revsum.py`). With totals capped at 1000 it closes after 81 states and gives the list above. The first is 67 = 64 + 3 at N = 12221.

Checked by brute force: k < 10^7 gives exactly 67, 68, 521, 641, 664, 668 as counts that are not 7-smooth, at the N the automaton predicts, and the 55 listed terms agree (`verify/check_oeis_proved.py`).

### A394407: "all primes p != 3 are terms" (checked by others to 10^6)

Suppose m < p and phi(m)/tau(m) = (p-1)/2. If tau(m) >= 3 then phi(m) >= 3(p-1)/2 >= p for p >= 3, impossible. If tau(m) = 2 then m is prime and m = p. If tau(m) = 1 then m = 1 and p = 3. For p = 2 the only m is 1, and 1 != 1/2.

Proved earlier by others: the-omega-institute/trureturing (issue [18591](https://github.com/the-omega-institute/trureturing/issues/18591), with a Lean proof merged in PR [19940](https://github.com/the-omega-institute/trureturing/pull/19940), October 2026) and M. McBratney (Zenodo, [doi:10.5281/zenodo.25084620](https://doi.org/10.5281/zenodo.25084620), 11 December 2026). Found by our recheck on 30 December 2026.

### A256386: "all terms > 8 are primes"

x*y + x + y with x, y > 1 means m + 1 is a product of two factors >= 3. The numbers without such a product are 1, 2, 4, 8, primes and doubled primes. So m > 8 is a term exactly when m-1, m, m+2, m+3 are each prime or twice a prime (or 8 = m-1, but 9 is not a term).
If m were even, one of m, m+2 would be a multiple of 4 above 8, impossible. So m is odd, m and m+2 are prime, and (m-1)/2 and (m+3)/2 are prime. This also proves the formula by Ngom in the entry, checked there to 10^9.

### A215926: "a(n) is 1, 3, or a power of 2" (reduced to a classical open problem)

a(n) = smallest deficient k with k*n non-deficient (n >= 2). Write h(m) = sigma(m)/m.
- n even, not a multiple of 3: h(3n) = (4/3)h(n) >= (4/3)(3/2) = 2, so a(n) <= 3. If n is a multiple of 6, a(n) = 1.
- n odd: suppose a(n) = k with 2^a < k < 2^(a+1). Then 2^a * n is deficient, so h(k) >= 2/h(n) > h(2^a) = 2 - 1/2^a. With d = 2k - sigma(k) >= 1 this gives d < k/2^a < 2, so d = 1.

So a counterexample needs an almost perfect number (sigma(k) = 2k - 1) that is not a power of 2. None is known, so searching here is pointless. Unreviewed.

## Rediscovered: cellular automaton formulas

780 cellular automaton sequences recomputed (row values to stage 400 in 2D and 500 in 1D). No mismatch with any listed term. 1,694 conjectured formulas tested, 1,680 hold, 446 skipped. All failures were known already:

| Entries | First failure | Who had it |
|---|---|---|
| A267514 | n = 62 | R. J. Mathar, 2019, in the entry |
| A285842, A285945, A285946 | n = 28 | V. Haase, July 2026, in the entries |
| A281739, A281740, A281741, A281742 | n = 366 | disproofs in lefttosolve2/open-math-agents |

Recheck with separate code: `verify/check_oeis_ca.py` (five of the eight entries).

## Extended: A001034, orders of simple groups that are not Zumkeller

The entry conjectures that every order of a noncyclic simple group is a Zumkeller number, and a later comment there already
refutes it: a(175) = 138297600 = |PSp(4,7)| is a square, so sigma is odd, and it is "the only counterexample among the first
457 terms". Not ours. Extending to the 10,000 b-file terms: 149 terms fail. The next one is a(458) = 7507189548 =
|PSL(2,2467)|, then a(600) = |PSL(2,3547)| and a(721) = |PSL(2,4517)|; one term was left undecided. Recheck:
`verify/check_a001034_zumkeller.py` (exact subset sums for a(175), a(458), a(600), a(721)).

## Formulas against longer b-files

6,277 formulas read by machine; 57 contradict their own displayed terms (not examined, some are offset or reading problems). Of those with longer b-files, 4,190 were confirmed. Failures: A210247 and A285842, both already marked false in the entries. A285542 and A285543 looked false at n = 53 only because of floating point.

## Tested, no counterexample

| Entry | Claim | Range here |
|---|---|---|
| A403235 | no prime power p^n (n >= 2, p != 5) is a term | to 40,000; see below |
| A394038 | a(n) > 0 for n > 861 | to 300,000 |
| A346607 | a(n) >= 0 (entry: checked to 10^5) | to 2*10^8 (`src/oeis/a346607.c`; definition matches the listed terms, brute force agrees to 20,000) |
| A210186 | all terms prime and < n^2 | n < 4,699 (all m <= 10^6) |
| A050498 | every n with phi(n) = phi(n+6) = phi(n+12) = phi(n+18) is a multiple of 6 | to 3*10^10; all 20,256 such n are multiples of 6 |
| A011774 | every nonprime k > 1 dividing sigma(k) + phi(k) is Zumkeller | to 3*10^10; all 44 such k are Zumkeller (exact subset-sum test) |
| A182510 | the sequence contains exactly 8 zeros | n <= 10^10; zeros only at n = 0, 6, 11, 23, 36, 42, 48, 54 (positions confirmed by separate code to 2*10^6) |
| A100113 | a prime p is preceded by 2p and followed by 3p, except p = 2, 5, 13, 31 | first 2*10^7 terms, 1,090,523 primes. p = 3 is one more exception (6, 3, 15), missing from the entry's list because 9 is not squarefree: a slip, not counted as a counterexample |
| A352187 | primes are the last numbers to appear (2); a new prime shows up as 2p, p, 3p (3) | first 300,000 terms (entry: 10,000 for claim 3), 13,761 primes |
| A332665 | largest number that is not two squares + a 5th power + an n-th power, listed for n = 3..28 | all 26 listed values reproduced, none beaten up to 1.8*10^10 (entry: 4*10^9). Largest found for the next n: 1333539823 (29), 1902976671 (30), 2126879999 (31), 4243552248 (32); from n = 33 on the values keep growing with the range, so they are not settled |
| A402360 | a(Bell(r)) = r# for r >= 2 | r <= 14: no exponent pattern below r# has exactly Bell(r) squarefree factorizations (`src/oeis/a402360.py`; reproduces the listed terms below 300,000) |
| A001599 | every harmonic (Ore) number > 1 is Zumkeller (entry: checked for n <= 50) | all 10,000 b-file terms (to 20 digits): each is practical with even sigma, hence Zumkeller |
| A402420 | 483 is the largest w with no solution of x^2 + y^3 + z^4 = w^5 | listed terms reproduced; the entry already covers w <= 10^4 and the cost grows like w^2.5, so not extended |

### A403235 comes down to Wall-Sun-Sun primes

Short argument, unreviewed. For odd k the condition reads L_k * L_{2j} = +-2 (mod k). With k = p^n, L_k = 1 (mod p), so L_{2j} = +-2 (mod p). Since L_{2j} -+ 2(-1)^j is 5F_j^2 or L_j^2, the same congruence holds mod p^2. Then L_p = 1 (mod p^2), which means p is a Wall-Sun-Sun prime. None is known, so searching here is pointless.

## Next

All uncovered entries kept by the filter have now been read. What is left of the shortlist:
- A245211 ("21 is the only n with sum of d*tau(d) over proper divisors equal to n") and A245212 ("a(n) = sigma(n) only for powers of 2"): others are working on both (checked 30 December 2026): Lean reductions and partial proofs in lefttosolve2/open-math-agents, partial results with Lean proofs in google-deepmind/formal-conjectures issues 8382 and 8962, DomTheDeveloper/math issue 121, blakestone-x/math, and pre-registered proof attempts in the-omega-institute/trureturing issues 7594 and 7595; not tested here.
- A261307 ("values after a zero are prime"): reductions already exist in lefttosolve2/open-math-agents. Low priority.
- A166944: one web search on 24 December found no proof and no counterexample. A166945 already lists records up to 94,014,363,763, so a plain simulation adds nothing.
- Dropped, proved by others in December 2026: A403328 (McBratney; also isaack31/oeis-lean-proofs) and A403329 (Celeste; uniqueness by Shih).
- A182510 also claims "more positive terms than negative". Not precise: negatives lead at n = 10 to 10^4, positives at powers of ten from 10^5 to 10^10. Not counted.
- 18,947 entry numbers are already handled by other projects. Filter against those lists first.
- The 57 formulas that contradict their displayed terms.
- Dropped, with reasons: squarefree claims A302109, A225239, A096097 (settled in the entries), A127317 (needs a Wieferich prime); A103663 (about 10^-4 expected further bases).

### A403966 rechecked 25 December 2026

With separate code (`verify/recheck_a403966_mod.py`): terms a(0..18) from the
definition match the OEIS data, and a(n) mod 1709^2 is 0 for n = 1589, 1590 and nonzero for n = 1588, with Bernoulli numbers
computed modulo 1709^2. The OEIS entry (revision 15) still states the conjecture.

Code for A100113 and A352187: `src/oeis/greedy.cpp`, checked by `verify/check_greedy.py` (a direct simulation
that shares no code with it).
