# Intersecting partitions

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | The largest intersecting family of k-part partitions of n is a star (all partitions containing 1). |
| **Source** | [arXiv 1304.6563](https://arxiv.org/abs/1304.6563) |
| **Finding** | Smallest failure at 57, or at 29 with the number of parts fixed, apart from one known exception. |
| **Novelty** | smallest-known |
| **Checked by** | Two separate exact programs |
| **Prior-work search** | 2026-12-24: arXiv, web, GitHub code. Nothing earlier found |
| **Expert review** | Not yet reviewed |

## Check it

```bash
python -m nontheorems verify arxiv-1304.6563      # every step below
```

- `python verify/recheck_partitions_stars.py` prints a line matching `family larger: True`
- `python verify/check_partition_family.py verify/results/partitions_29_8.json` prints a line matching `larger than star True`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#3-intersecting-integer-partitions); working notes: [problems/intersecting-partitions.md](../../problems/intersecting-partitions.md).
