<h1 align="center">Every prime from 61 to 397 is r-good for r = 2, 3, 4 and 5</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by an exact computation, and every value again by separately written code. Authors' review: acknowledged. We found no earlier publication of this result. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* For the $`r`$-coloured partition function $`p_r`$, Chahal, Maji and Patel [1] call a prime $`m \ge 5`$
$`r`$-good if the values $`p_r(N)`$ with $`24N \equiv r \pmod m`$ take every residue modulo $`m`$. They list the pairs
$`(r, m)`$ with $`m \le 59`$ that are not $`r`$-good, conjecture that for each $`r`$ only finitely many primes fail, and
suggest that 5 is the only prime that is not 2-good and that 11 and 17 are the only primes that are not 3-good. This
note shows that every prime $`m`$ with $`61 \le m \le 397`$ is $`r`$-good for $`r = 2, 3, 4, 5`$. The proof is a finite
computation: for each pair, every residue occurs among the values $`p_r(N)`$ with $`N \le 2 \cdot 10^6`$.

<p align="center">
  <img src="figures/rgood-primes.png" width="620" alt="Histograms of p_2(N) modulo 5 and modulo 61">
  <br>
  <sub>Figure 1. Residues of <i>p</i><sub>2</sub>(<i>N</i>) for the first values of <i>N</i> with 24<i>N</i> ≡ 2 (mod <i>m</i>). For <i>m</i> = 5 every value is 0, so 5 is not 2-good; for <i>m</i> = 61 all 61 residues occur within the first 400 values.</sub>
</p>

## 1. Introduction

For $`r \ge 1`$ let $`p_r(N)`$ be the number of $`r`$-coloured partitions of $`N`$, so that

```math
\sum_{N \ge 0} p_r(N)\, q^N \;=\; \prod_{n \ge 1} \frac{1}{(1 - q^n)^r}. \qquad\qquad (1)
```

Following Definition 2.3 of [1], a prime $`m \ge 5`$ is $`r`$-good if, as $`N`$ runs over the integers
$`N \ge \lceil r/24 \rceil`$ with $`24N \equiv r \pmod m`$, the values $`p_r(N) \bmod m`$ cover all of
$`\mathbb{Z}/m\mathbb{Z}`$. The authors of [1] checked every prime $`5 \le m \le 59`$ for $`r = 2, 3, 4, 5`$ and found
exactly six pairs that are not $`r`$-good:

```math
(r, m) \in \{(2, 5),\ (3, 11),\ (3, 17),\ (4, 7),\ (5, 11),\ (5, 23)\}. \qquad\qquad (2)
```

Conjecture 2.5 of [1] states that for each $`r`$ only finitely many primes are not $`r`$-good.

**Proposition 1.** *For* $`r \in \{2, 3, 4, 5\}`$ *and every prime* $`m`$ *with* $`61 \le m \le 397`$, *the prime* $`m`$
*is* $`r`$*-good.*

## 2. Proof of Proposition 1

A prime is $`r`$-good as soon as each residue has been seen once, so finitely many values decide the question. For each
$`r`$ the coefficients of (1) were computed for $`N \le 2 \cdot 10^6`$ in exact integer arithmetic modulo products of
the primes, by dividing $`r`$ times by Euler's series $`\prod_{n \ge 1}(1 - q^n) = \sum_k (-1)^k q^{k(3k-1)/2}`$. For
each of the 61 primes $`m`$ from 61 to 397 and each $`r`$, every residue modulo $`m`$ occurs among the values
$`p_r(N)`$ with $`24N \equiv r \pmod m`$ and $`N \le 2 \cdot 10^6`$. $`\blacksquare`$

The same program, run on the primes $`5 \le m \le 59`$, finds exactly the six pairs (2), and its values of $`p_2`$ and
$`p_3`$ agree with OEIS A000712 and A000716 [2, 3].

## 3. Discussion

In each pair of (2) the values found are all 0, as for $`m = 5`$ in Figure 1: these are congruences of Ramanujan type,
$`p_r(N) \equiv 0 \pmod m`$ on the whole progression. Proposition 1 means that any further prime that is not 2-good or
not 3-good, contrary to the suggestion in [1], is larger than 397. Primes above 397 and other values of $`r`$ were not
checked.

The authors plan to acknowledge this extension in a revised version of [1] (personal communication, 27 December
2026).

## Appendix A. Verification

The module [`figures/rgood_small.py`](figures/rgood_small.py) computes $`p_r(N) \bmod m`$ in plain Python and reports
which residues occur among the first values of the progression. The first command below prints that all 61 residues
occur for $`r = 2`$ and $`m = 61`$ within 400 values; the second prints that only 0 occurs for $`r = 2`$ and $`m = 5`$.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python notes/figures/rgood_small.py 2 61 400
python notes/figures/rgood_small.py 2 5 60
```

The full computation uses the C++ program in the repository, for example for $`r = 2`$:

```
g++ -O2 -o rgood src/colouring/rgood.cpp
./rgood 2 2000000 61 67 71 73 79 83 89 97
```

## Acknowledgements

The computations behind this note were carried out with the help of AI models, and the small cases were recomputed
with independent code.

## References

1. B. Chahal, B. Maji and A. Patel, *Ono-type congruences for r-colored partition function*, preprint (2026),
   [arXiv:2612.35186](https://arxiv.org/abs/2612.35186).
2. The OEIS Foundation, *The On-Line Encyclopedia of Integer Sequences*, sequence
   [A000712](https://oeis.org/A000712).
3. The OEIS Foundation, *The On-Line Encyclopedia of Integer Sequences*, sequence
   [A000716](https://oeis.org/A000716).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
