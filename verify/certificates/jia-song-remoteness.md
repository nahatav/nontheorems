# Remoteness and distance eigenvalues

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For connected G other than K_n and K_n - e, n >= 4: rho + d2 >= n/(n-1) + (n-1-sqrt((n-1)^2+8))/2, with equality only for K_n minus two disjoint edges. |
| **Source** | [H. Jia and H. Song, J. Inequal. Appl. 2018:69, Conjecture 3.8; Conjecture 1 in arXiv 2310.12777](https://doi.org/10.1186/s13660-018-1663-5) |
| **Finding** | Fails from 5 vertices (two triangles sharing a vertex) and for an infinite family; the stated equality case does not fit the bound. |
| **Novelty** | new |
| **Checked by** | Exact arithmetic; exhaustive search to 10 vertices |
| **Prior-work search** | 2026-12-25: web, arXiv, survey arXiv 2310.12777. Nothing earlier found |
| **Expert review** | Not yet reviewed |

## Check it

```bash
python -m nontheorems verify jia-song-remoteness      # every step below
```

- `python verify/check_jia_song.py` prints a line matching `OK: the bowtie and both families are below the Jia–Song bound`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#7-remoteness-and-the-second-distance-eigenvalue); working notes: [problems/jia-song-remoteness.md](../../problems/jia-song-remoteness.md).
Search code: [`src/remoteness/js.c`](../../src/remoteness/js.c).
