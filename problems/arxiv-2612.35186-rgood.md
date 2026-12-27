# r-good primes for r-coloured partitions (arXiv 2612.35186)

## Statement

A prime m is *r-good* if p_r(N) mod m takes every residue as N runs over N with 24N ≡ r (mod m), where
p_r counts r-coloured partitions (Definition 2.3). Beside Conjecture 2.5 the authors speculate that 5 is the only prime that
is not 2-good, and 11 and 17 are the only primes that are not 3-good; they list the non-good pairs for m ≤ 59.

## What we checked

### Our check

`src/colouring/rgood.cpp` computes p_r(N) modulo batches of primes by dividing r times by the pentagonal-number
series, up to 2·10^6 terms. It reproduces the authors' non-good pairs for m ≤ 59 exactly: (2,5), (3,11), (3,17), (4,7),
(5,11), (5,23); p_2 and p_3 agree with the OEIS.

## Result

For r = 2, 3, 4, 5, every prime from 61 to 397 is r-good: every residue appears among the
first 2·10^6 terms. No exception found. Hitting every residue is a certificate, so each of these primes is
proved r-good; the speculation can only fail at a prime above 397. The authors plan to acknowledge the extension in a
revised version of their paper (27 December 2026).
