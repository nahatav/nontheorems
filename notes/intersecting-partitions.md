# Intersecting integer partitions

Borg's conjecture on intersecting partitions [1], already refuted by Person and Schweser [2], first fails at
$`(n, k) = (29, 8)`$ for partitions into exactly $`k`$ parts, and at $`n = 57`$ for partitions with any number of parts.
What is new here is these smallest cases.

## Statement

The conjecture is from [1]. Two partitions of $`n`$ intersect if they have a part in common. Among all partitions of
$`n`$, and among the partitions of $`n`$ into exactly $`k`$ parts, the partitions that contain a 1 form a largest
intersecting family. The journal version excludes $`(n, k) = (8, 3)`$.

The conjecture was refuted in [2], with examples at $`(n, k) = (31, 8)`$ and at $`n = 57`$.

## Counterexample

<p align="center">
  <img src="figures/intersecting-partitions.png" width="560" alt="The 30 partitions of 29 into 8 parts that contain 2, 3 and 4 but no 1">
  <br>
  <sub>Figure 1. The 30 partitions of 29 into 8 parts that contain 2, 3 and 4 but no 1.</sub>
</p>

Take the partitions that contain 1 and at least one of 2, 3, 4, together with the partitions that contain all of 2, 3
and 4. Any two of them share a part.

Claim 1. For partitions of 29 into 8 parts this family is larger than the star of partitions that contain a 1:

```math
439 \;>\; 436 .
```

It gains the 30 partitions in Figure 1 and loses 27. For partitions of 57 with any number of parts, the same family
has 527,254 members, against 526,823 in the star. This is the largest possible, so the family in [2] is a largest one.

## Further examples

These are the smallest cases. Apart from $`(8, 3)`$, the conjecture holds for every $`(n, k)`$ with $`n \le 28`$, and
for every $`n \le 56`$ without a fixed number of parts. Table 1 lists every case up to $`n = 35`$ where the star is
not largest.

<p align="center"><sub>Table 1. Partitions of n into k parts where the star is not a largest intersecting family, n ≤ 35.</sub></p>

<table align="center">
  <tr><th>n</th><th>k</th><th>partitions containing 1</th><th>largest family</th></tr>
  <tr><td align="right">8</td><td align="right">3</td><td align="right">3</td><td align="right">4</td></tr>
  <tr><td align="right">29</td><td align="right">8</td><td align="right">436</td><td align="right">439</td></tr>
  <tr><td align="right">30</td><td align="right">8</td><td align="right">522</td><td align="right">525</td></tr>
  <tr><td align="right">31</td><td align="right">8 / 9</td><td align="right">618 / 638</td><td align="right">626 / 639</td></tr>
  <tr><td align="right">32</td><td align="right">8 / 9</td><td align="right">733 / 764</td><td align="right">740 / 769</td></tr>
  <tr><td align="right">33</td><td align="right">8 / 9</td><td align="right">860 / 919</td><td align="right">873 / 927</td></tr>
  <tr><td align="right">34</td><td align="right">8 / 9</td><td align="right">1009 / 1090</td><td align="right">1023 / 1104</td></tr>
  <tr><td align="right">35</td><td align="right">8 / 9 / 10</td><td align="right">1175 / 1297 / 1291</td><td align="right">1195 / 1317 / 1299</td></tr>
</table>

Rows with $`n \ge 30`$ come from a single program.

## How to check

The short script below needs only Python. It lists the partitions of 29 into 8 parts, counts the star and the family,
and checks that any two members of the family share a part.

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

That 439 is the largest possible, and that smaller cases have no such family, needs the repository's scripts. Smaller
cases are ruled out by matching each partition without a 1 to a disjoint partition with a 1, which bounds any
intersecting family by the star. The few remaining cases are solved exactly.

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

Not yet reviewed.

## References

1. P. Borg, *Intersecting integer partitions*, [arXiv 1304.6563](https://arxiv.org/abs/1304.6563).
2. Y. Person and T. Schweser, *Intersecting integer partitions: star bounds and counterexamples at every scale*,
   [arXiv 2610.01747](https://arxiv.org/abs/2610.01747) (2026).
