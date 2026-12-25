# Intersecting integer partitions

## Conjecture

P. Borg, arXiv 1304.6563. Two partitions of $`n`$ intersect if they have a part in common. Among all partitions of
$`n`$, and among the partitions of $`n`$ into exactly $`k`$ parts, the partitions that contain a 1 form a largest
intersecting family. The journal version excludes $`(n, k) = (8, 3)`$.

Y. Person and T. Schweser ([arXiv 2610.01747](https://arxiv.org/abs/2610.01747)) found counterexamples to both
versions, at $`(n, k) = (31, 8)`$ and at $`n = 57`$. The results below are the smallest cases.

## Smallest counterexamples

**Exactly $`k`$ parts.** Apart from $`(8, 3)`$, the first failure is at $`(n, k) = (29, 8)`$: the largest intersecting
family has 439 members, while the partitions containing a 1 number 436. Every other $`(n, k)`$ with $`n \le 29`$ is fine.

**Any number of parts.** The conjecture holds for every $`n \le 56`$. At $`n = 57`$ the largest intersecting family has
exactly 527,254 members, against 526,823, so the family in arXiv 2610.01747 is a largest one.

The family is the same in both cases: partitions that contain 1 and at least one of 2, 3, 4, together with partitions
that contain all of 2, 3 and 4. Any two of them share a part.

Largest families where the star loses, for $`n \le 35`$:

| $`n`$ | $`k`$ | partitions containing 1 | largest family |
|---|---|---|---|
| 8 | 3 | 3 | 4 |
| 29 | 8 | 436 | 439 |
| 30 | 8 | 522 | 525 |
| 31 | 8 / 9 | 618 / 638 | 626 / 639 |
| 32 | 8 / 9 | 733 / 764 | 740 / 769 |
| 33 | 8 / 9 | 860 / 919 | 873 / 927 |
| 34 | 8 / 9 | 1009 / 1090 | 1023 / 1104 |
| 35 | 8 / 9 / 10 | 1175 / 1297 / 1291 | 1195 / 1317 / 1299 |

## Checks

Smaller cases are ruled out by matching each partition without a 1 to a disjoint partition with a 1: an intersecting
family holds at most one of each pair, so a complete matching shows the star is largest. Where the matching leaves
$`d`$ partitions unmatched, no family beats the star by more than $`d`$; at $`n = 57`$, $`d = 431`$, which the family
above attains. The remaining small cases were solved exactly. Rows with $`n \ge 30`$ come from a single program.

To rerun, `python verify/recheck_partitions_stars.py` (the 29, 8 family),
`python verify/check_partition_minimality.py 2 28` and `python verify/check_partition_minimality.py all 3 57`.
More detail is in [problems/intersecting-partitions.md](../problems/intersecting-partitions.md).
