# Intersecting integer partitions

## Conjecture

P. Borg, *Intersecting integer partitions*, arXiv 1304.6563. Two partitions of $`n`$ intersect if they have a part in
common. Among all partitions of $`n`$, and among the partitions of $`n`$ into exactly $`k`$ parts, the partitions that
contain a 1 form a largest intersecting family. The journal version excludes $`(n, k) = (8, 3)`$.

Y. Person and T. Schweser ([arXiv 2610.01747](https://arxiv.org/abs/2610.01747)) found counterexamples to both
versions, at $`(n, k) = (31, 8)`$ and at $`n = 57`$. The results below are the smallest cases.

## Smallest counterexamples

Take the partitions that contain 1 and at least one of 2, 3, 4, together with the partitions that contain all of 2, 3
and 4. Any two of them share a part.

<img src="figures/intersecting-partitions.png" width="560" alt="The 30 partitions of 29 into 8 parts that contain 2, 3 and 4 but no 1">

- **Exactly $`k`$ parts.** At $`(n, k) = (29, 8)`$ this family has 439 members, while the partitions containing a 1
  number 436. It gains the 30 partitions drawn above, which contain 2, 3 and 4 but no 1, and loses 27.
- **Any number of parts.** At $`n = 57`$ the same family has 527,254 members, against 526,823.

Apart from $`(8, 3)`$, no smaller case fails: the conjecture holds for every $`(n, k)`$ with $`n \le 28`$, and for every
$`n \le 56`$ without a fixed number of parts. At $`n = 57`$, 527,254 is the largest possible, so the family in
arXiv 2610.01747 is a largest one.

## Checks

Smaller cases are ruled out by matching each partition without a 1 to a disjoint partition with a 1, which bounds any
intersecting family by the star, with the few remaining cases solved exactly. To rerun,
`python verify/recheck_partitions_stars.py`, `python verify/check_partition_minimality.py 2 28` and
`python verify/check_partition_minimality.py all 3 57`.

<details><summary>Largest families where the star loses, n ≤ 35</summary>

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

Rows with $`n \ge 30`$ come from a single program.
</details>

<details><summary>The partitions gained and lost at (29, 8)</summary>

Gained (no 1; 2, 3 and 4 all present): 12+4+3+2+2+2+2+2, 11+4+3+3+2+2+2+2, 10+4+4+3+2+2+2+2, 10+4+3+3+3+2+2+2, 9+5+4+3+2+2+2+2, 9+4+4+3+3+2+2+2, 9+4+3+3+3+3+2+2, 8+6+4+3+2+2+2+2, 8+5+4+3+3+2+2+2, 8+4+4+4+3+2+2+2, 8+4+4+3+3+3+2+2, 8+4+3+3+3+3+3+2, 7+7+4+3+2+2+2+2, 7+6+4+3+3+2+2+2, 7+5+4+4+3+2+2+2, 7+5+4+3+3+3+2+2, 7+4+4+4+3+3+2+2, 7+4+4+3+3+3+3+2, 6+6+4+4+3+2+2+2, 6+6+4+3+3+3+2+2, 6+5+5+4+3+2+2+2, 6+5+4+4+3+3+2+2, 6+5+4+3+3+3+3+2, 6+4+4+4+4+3+2+2, 6+4+4+4+3+3+3+2, 5+5+5+4+3+3+2+2, 5+5+4+4+4+3+2+2, 5+5+4+4+3+3+3+2, 5+4+4+4+4+3+3+2, 4+4+4+4+4+4+3+2

Lost (a 1, but none of 2, 3, 4): 22+1+1+1+1+1+1+1, 18+5+1+1+1+1+1+1, 17+6+1+1+1+1+1+1, 16+7+1+1+1+1+1+1, 15+8+1+1+1+1+1+1, 14+9+1+1+1+1+1+1, 14+5+5+1+1+1+1+1, 13+10+1+1+1+1+1+1, 13+6+5+1+1+1+1+1, 12+11+1+1+1+1+1+1, 12+7+5+1+1+1+1+1, 12+6+6+1+1+1+1+1, 11+8+5+1+1+1+1+1, 11+7+6+1+1+1+1+1, 10+9+5+1+1+1+1+1, 10+8+6+1+1+1+1+1, 10+7+7+1+1+1+1+1, 10+5+5+5+1+1+1+1, 9+9+6+1+1+1+1+1, 9+8+7+1+1+1+1+1, 9+6+5+5+1+1+1+1, 8+8+8+1+1+1+1+1, 8+7+5+5+1+1+1+1, 8+6+6+5+1+1+1+1, 7+7+6+5+1+1+1+1, 7+6+6+6+1+1+1+1, 6+5+5+5+5+1+1+1
</details>
