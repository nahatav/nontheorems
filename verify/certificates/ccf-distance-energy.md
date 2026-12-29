# Distance energy for many edges

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For a connected graph on n vertices with (n-2)(n-3)/2 <= m <= n(n-3)/2 edges, ED(G) <= 4n(n^2 - 2m - n)/(n^2 - 2m), tight for complete multipartite graphs. |
| **Source** | [G. Caporossi, E. Chasset, B. Furtula, Some conjectures and properties on distance energy, Les Cahiers du GERAD G-2009-64 (2009), Conjecture 5](https://www.gerad.ca/en/papers/G-2009-64) |
| **Finding** | An AutoGraphiX bound on distance energy for dense graphs fails at every order from 5 to 10: a clique with a short tail on 9 vertices and 21 edges has 28.67, above the bound 360/13. |
| **Novelty** | new |
| **Checked by** | Exact; all graphs in the range to 11 vertices |
| **Prior-work search** | 2026-12-29: web, OpenAlex citing works (28), DataCite/Zenodo, GitHub code, conjecture-lab, survey G-2013-12, G-2017-96, priorwork tool. Found: only the complete multipartite conjecture of the same paper is settled (Stevanovic, Milosevic, Hic, Pokorny, MATCH 70 (2013)); nothing on Conjecture 5 |
| **Review** | ➖ Not contacted |

## Check it

```bash
python -m nontheorems verify ccf-distance-energy      # every step below
```

- `python verify/check_ccf_distance_energy.py` prints a line matching `OK: CCF Conjecture 5 fails for F_n, 6 <= n <= 10, and at n = 5`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#16-distance-energy-for-many-edges); working notes: [notes/ccf-distance-energy.md](../../notes/ccf-distance-energy.md).
Search code: [`src/agx/ccf_distance_energy.py`](../../src/agx/ccf_distance_energy.py).
