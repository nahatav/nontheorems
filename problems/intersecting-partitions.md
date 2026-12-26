# Intersecting integer partitions (Borg, arXiv 1304.6563)

## Statement

Two partitions of n intersect if they share a part. The star is the family of partitions that contain a 1.

### Conjectures (Borg, 2013)

1.1: among all partitions of n, the star is a largest intersecting family. 1.2: the same among partitions of n into k parts, 2 <= k <= n.
(The 2016 journal version excludes (n,k) = (8,3).)

## What is known

### Already refuted by others

arXiv 2610.01747 (October 2026) refutes both and gives (n,k) = (31,8) and n = 57 as examples. It does not say whether they are the smallest.
So "the conjectures are false" is NOT our result. We found the failure by our own argument first and then learned of that paper.

## What we checked

- `verify/check_partition_family.py verify/results/partitions_29_8.json`: lists the 525 partitions separately and tests every pair.
- `verify/check_partition_minimality.py 2 28`: separate generator, networkx matching, exact maximum clique for the rest. It covers n <= 28.
- `verify/check_partition_minimality.py all 3 57`: rechecks each flow in integers (disjointness, capacities, total).
- Rows with n >= 30, and the other k at n = 29, come from one program (`src/partitions/smallest.py`, integer program in floating point).
- `verify/check_intersecting_partitions.py`: the rival family for Conjecture 1.2 (partitions containing at least two of
  1, 2, 3), counted by plain listing and by a recurrence. `verify/results/partitions_8_3.json` stores the exception at (8, 3).
- A first script counted partitions wrongly (numpy in-place addition on object arrays). It disagreed with plain listing, was never used for a result, and was deleted.

### Rechecked 25 December 2026

With a new partition generator (`verify/recheck_partitions_stars.py`): the stored (29,8)
family has 439 members, is pairwise intersecting, and beats the star of every part (the largest, part 1, has 436).

## Result

### What we add (24 December 2026, computer-assisted, reviewed by nobody else)

1. Fixed number of parts: apart from (8,3), the smallest n that fails is 29, with k = 8. The largest intersecting family has 439 members, the star 436.
   It holds for every other (n,k) with n <= 28, and at n = 29 only k = 8 fails.
2. Any number of parts: the smallest n that fails is 57. The star is optimal for every n <= 56. At n = 57 the maximum is exactly 527,254 (star 526,823),
   so the family in arXiv 2610.01747 is a largest one there.

Prior-work search (extended web search, GitHub code, issues and pull requests, full text of 2610.01747): neither statement found. Not a guarantee of priority.

### The family

Take the partitions that contain 1 and at least one of 2, 3, 4, together with those that contain all of 2, 3 and 4. Any two share a part. This is the family of Remark 5.4 and Section 6 of arXiv 2610.01747.
At (29,8) it gains 30 partitions without a 1 and loses 27 with a 1.

### Why nothing smaller fails

Match partitions without a 1 to different partitions that contain a 1 and are disjoint from them. An intersecting family has at most one member of each pair,
so a matching that covers all partitions without a 1 proves that the star is largest. If d of them stay unmatched, no family beats the star by more than d.
- Any length: the matching is complete for all n <= 56; at n = 57 exactly 431 stay unmatched, and the family above gains exactly 431.
- Fixed length: the matching is complete in most cases; the rest (k = 2, 3, 4, and k = 5 at n >= 30) were solved exactly.

### Exact maxima where the star loses, n <= 35

| n | k | star | maximum |
|---|---|---|---|
| 8 | 3 | 3 | 4 |
| 29 | 8 | 436 | 439 |
| 30 | 8 | 522 | 525 |
| 31 | 8 / 9 | 618 / 638 | 626 / 639 |
| 32 | 8 / 9 | 733 / 764 | 740 / 769 |
| 33 | 8 / 9 | 860 / 919 | 873 / 927 |
| 34 | 8 / 9 | 1009 / 1090 | 1023 / 1104 |
| 35 | 8 / 9 / 10 | 1175 / 1297 / 1291 | 1195 / 1317 / 1299 |
