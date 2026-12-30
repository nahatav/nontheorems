<h1 align="center">The smallest counterexamples to Borg's conjecture on intersecting partitions</h1>

<!-- status:start -->
*Status.* Not peer reviewed. Checked by a proof that can be checked by hand and an exact computation, and every value again by separately written code. Authors' review: pending. Others published part of this first, and the note credits them. Earlier work last searched on 24 December 2026. See [how far to trust these results](../docs/trust.md).
<!-- status:end -->

*Abstract.* Borg [1] conjectured that among the partitions of $`n`$, and among the partitions of $`n`$ into exactly
$`k`$ parts, those that contain a part equal to 1 form a largest intersecting family. Person and Schweser [2]
recently refuted this, with examples at $`(n, k) = (31, 8)`$ and at $`n = 57`$. We determine the smallest
counterexamples: the conjecture first fails at $`(n, k) = (29, 8)`$, where an explicit intersecting family has 439
members against 436, and at $`n = 57`$ when the number of parts is free. The first of these has a short counting proof. N. Patel [3] had
checked the family at $`(29, 8)`$ in Lean before us, without showing that it is the smallest.

<p align="center">
  <img src="figures/intersecting-partitions.png" width="560" alt="The 30 partitions of 29 into 8 parts that contain 2, 3 and 4 but no 1">
  <br>
  <sub>Figure 1. The 30 partitions of 29 into 8 parts that contain 2, 3 and 4 but no 1.</sub>
</p>

## 1. Introduction

Two partitions of $`n`$ intersect if they have a part in common, and a family of partitions is intersecting if any
two of its members intersect. Let $`P(n, k)`$ be the set of partitions of $`n`$ into exactly $`k`$ parts, and let the
star $`S(n, k)`$ be the set of those that contain a 1. Borg [1] conjectured that $`S(n, k)`$ is a largest
intersecting subfamily of $`P(n, k)`$, and likewise for the partitions of $`n`$ with any number of parts. The journal
version of [1] excludes the case $`(n, k) = (8, 3)`$.

Let $`F(n, k)`$ consist of the partitions in $`P(n, k)`$ that contain 1 and at least one of 2, 3, 4, together with
those that contain all of 2, 3 and 4.

**Proposition 1.** *The family* $`F(29, 8)`$ *is intersecting, and*

```math
\lvert F(29, 8)\rvert \;=\; 439 \;>\; 436 \;=\; \lvert S(29, 8)\rvert .
```

*Hence the star is not a largest intersecting family of partitions of 29 into 8 parts.*

## 2. Proof of Proposition 1

Two members of $`F`$ that both contain 1 share the part 1, and two members that both contain 2, 3 and 4 share all
three. A member that contains 1 also contains one of 2, 3, 4, which it shares with any member of the second kind. So
$`F`$ is intersecting.

Passing from $`S`$ to $`F`$ gains the partitions that contain 2, 3 and 4 but no 1, and loses those that contain 1 but
none of 2, 3, 4. Removing one 2, one 3 and one 4 from a gained partition, then subtracting 1 from each of the five
remaining parts, gives a bijection with the partitions of 15 into exactly 5 parts, of which there are 30. A lost
partition has $`8 - j`$ parts equal to 1 and $`j`$ parts that are at least 5, summing to $`21 + j`$. Subtracting 4
from each large part leaves a partition of $`21 - 3j`$ into exactly $`j`$ parts, and for $`j = 1, \dots, 5`$ these
number $`1, 7, 12, 6, 1`$; for $`j \ge 6`$ there are none, since $`21 - 3j < j`$. So 27 partitions are lost, and
$`\lvert F\rvert = \lvert S\rvert + 30 - 27 = \lvert S\rvert + 3`$. Direct enumeration gives $`\lvert P(29, 8)\rvert = 525`$
and $`\lvert S(29, 8)\rvert = 436`$, the number of partitions of 28 into 7 parts. $`\blacksquare`$

The gained partitions are shown in Figure 1; both lists are given in Appendix A.

## 3. The smallest cases

For partitions of 57 with any number of parts, the family defined in the same way has 527,254 members, against
526,823 in the star. A computation shows that this is the largest possible, so the family of [2] is a largest one at
$`n = 57`$.

Apart from $`(8, 3)`$, the conjecture holds for every $`(n, k)`$ with $`n \le 28`$, and for every $`n \le 56`$
without a fixed number of parts. These cases are settled by matching each partition without a 1 to a disjoint
partition with a 1, which bounds any intersecting family by the star, and the few cases where no such matching was
found are solved exactly. So $`(29, 8)`$ and $`57`$ are the smallest counterexamples. Table 1 lists every case up to
$`n = 35`$ in which the star is not largest; the rows with $`n \ge 30`$ come from a single program.

<p align="center"><sub>Table 1. Partitions of <i>n</i> into <i>k</i> parts where the star is not a largest intersecting family, <i>n</i> ≤ 35.</sub></p>

<table align="center">
  <tr><th><i>n</i></th><th><i>k</i></th><th>star</th><th>largest family</th></tr>
  <tr><td align="right">8</td><td align="right">3</td><td align="right">3</td><td align="right">4</td></tr>
  <tr><td align="right">29</td><td align="right">8</td><td align="right">436</td><td align="right">439</td></tr>
  <tr><td align="right">30</td><td align="right">8</td><td align="right">522</td><td align="right">525</td></tr>
  <tr><td align="right">31</td><td align="right">8 / 9</td><td align="right">618 / 638</td><td align="right">626 / 639</td></tr>
  <tr><td align="right">32</td><td align="right">8 / 9</td><td align="right">733 / 764</td><td align="right">740 / 769</td></tr>
  <tr><td align="right">33</td><td align="right">8 / 9</td><td align="right">860 / 919</td><td align="right">873 / 927</td></tr>
  <tr><td align="right">34</td><td align="right">8 / 9</td><td align="right">1009 / 1090</td><td align="right">1023 / 1104</td></tr>
  <tr><td align="right">35</td><td align="right">8 / 9 / 10</td><td align="right">1175 / 1297 / 1291</td><td align="right">1195 / 1317 / 1299</td></tr>
</table>

## Appendix A. Verification

The script below needs only Python. It lists the partitions of 29 into 8 parts, counts the star and the family, and
checks that any two members of the family share a part.

```python
import itertools
def partitions(n, k, largest):                                    # partitions of n into k parts, each <= largest
    if k == 0: yield () if n == 0 else None; return
    for p in range(min(n - k + 1, largest), 0, -1):
        for rest in partitions(n - p, k - 1, p):
            if rest is not None: yield (p,) + rest
P = [set(p) for p in partitions(29, 8, 29)]
star = [p for p in P if 1 in p]
family = [p for p in P if (1 in p and p & {2, 3, 4}) or {2, 3, 4} <= p]
print(len(P), len(star), len(family))                             # 525 436 439
print(all(a & b for a, b in itertools.combinations(family, 2)))   # any two share a part
```

That 439 is the largest possible, and that smaller cases have no such family, needs the repository's scripts.

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/recheck_partitions_stars.py
python verify/check_partition_minimality.py 2 28
python verify/check_partition_minimality.py all 3 57
```

<details><summary>The partitions gained and lost at (29, 8)</summary>

Gained (no 1; 2, 3 and 4 all present): 12+4+3+2+2+2+2+2, 11+4+3+3+2+2+2+2, 10+4+4+3+2+2+2+2, 10+4+3+3+3+2+2+2, 9+5+4+3+2+2+2+2, 9+4+4+3+3+2+2+2, 9+4+3+3+3+3+2+2, 8+6+4+3+2+2+2+2, 8+5+4+3+3+2+2+2, 8+4+4+4+3+2+2+2, 8+4+4+3+3+3+2+2, 8+4+3+3+3+3+3+2, 7+7+4+3+2+2+2+2, 7+6+4+3+3+2+2+2, 7+5+4+4+3+2+2+2, 7+5+4+3+3+3+2+2, 7+4+4+4+3+3+2+2, 7+4+4+3+3+3+3+2, 6+6+4+4+3+2+2+2, 6+6+4+3+3+3+2+2, 6+5+5+4+3+2+2+2, 6+5+4+4+3+3+2+2, 6+5+4+3+3+3+3+2, 6+4+4+4+4+3+2+2, 6+4+4+4+3+3+3+2, 5+5+5+4+3+3+2+2, 5+5+4+4+4+3+2+2, 5+5+4+4+3+3+3+2, 5+4+4+4+4+3+3+2, 4+4+4+4+4+4+3+2

Lost (a 1, but none of 2, 3, 4): 22+1+1+1+1+1+1+1, 18+5+1+1+1+1+1+1, 17+6+1+1+1+1+1+1, 16+7+1+1+1+1+1+1, 15+8+1+1+1+1+1+1, 14+9+1+1+1+1+1+1, 14+5+5+1+1+1+1+1, 13+10+1+1+1+1+1+1, 13+6+5+1+1+1+1+1, 12+11+1+1+1+1+1+1, 12+7+5+1+1+1+1+1, 12+6+6+1+1+1+1+1, 11+8+5+1+1+1+1+1, 11+7+6+1+1+1+1+1, 10+9+5+1+1+1+1+1, 10+8+6+1+1+1+1+1, 10+7+7+1+1+1+1+1, 10+5+5+5+1+1+1+1, 9+9+6+1+1+1+1+1, 9+8+7+1+1+1+1+1, 9+6+5+5+1+1+1+1, 8+8+8+1+1+1+1+1, 8+7+5+5+1+1+1+1, 8+6+6+5+1+1+1+1, 7+7+6+5+1+1+1+1, 7+6+6+6+1+1+1+1, 6+5+5+5+5+1+1+1
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. P. Borg, *Intersecting integer partitions*, Australas. J. Combin. **66** (2016), no. 2, 265–275; preprint
   [arXiv:1304.6563](https://arxiv.org/abs/1304.6563).
2. Y. Person and T. Schweser, *Intersecting integer partitions: star bounds and counterexamples at every scale*,
   preprint (2026), [arXiv:2610.01747](https://arxiv.org/abs/2610.01747).
3. N. Patel, *BorgIntersectingPartitions.lean*, proofs (21 October 2026),
   [github.com/thatnealpatel/proofs](https://github.com/thatnealpatel/proofs/blob/main/Proofs/Combinatorics/BorgIntersectingPartitions.lean).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
