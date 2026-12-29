# Randić index times algebraic connectivity

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | Over connected graphs on n vertices, the product R * a of the Randic index and the algebraic connectivity is minimum for a path if n <= 9 and for a balanced double comet (two equal sized stars joined by a path) if n >= 10. |
| **Source** | [M. Aouchiche, P. Hansen, M. Zheng, Variable neighborhood search for extremal graphs. 19. Further conjectures and results about the Randic index, MATCH Commun. Math. Comput. Chem. 58 (2007) 83-102, Conjecture 4](https://match.pmf.kg.ac.rs/electronic_versions/Match58/n1/match58n1_83-102.pdf) |
| **Finding** | An AutoGraphiX conjecture says R times a is least for a balanced double comet from 10 vertices. On 37 vertices the double comet with 8 and 7 leaves is below every balanced one, and for 10 to 13 vertices the path is below them all. |
| **Novelty** | new |
| **Checked by** | Exact; all graphs to 10 vertices |
| **Prior-work search** | 2026-12-29: web, arXiv, OpenAlex citing works (23), hexagonmath, GitHub, Zenodo, formal-conjectures, priorwork tool, survey G-2013-12, Gebendorfer AGX audit zenodo 21843723, Gebendorfer tadpole record zenodo 21827917, Li-Shi arXiv 1012.4856 and Li-Shi-Wang 2012. Found: Li-Shi prove the path part under conditions on diameter or minimum degree; Gebendorfer's audit covers R/a only, and tadpoles (his zenodo 21827917) are above the best trees for R * a at every n from 10 to 60; no report on the double comet part |
| **Review** | ➖ Not contacted |

## Check it

```bash
python -m nontheorems verify vns19-randic-algebraic-connectivity      # every step below
```

- `python verify/check_vns19_randic.py` prints a line matching `OK: VNS 19 Conjecture 4 \(R\*a\) fails`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#15-randić-index-times-algebraic-connectivity); working notes: [notes/vns19-randic-algebraic-connectivity.md](../../notes/vns19-randic-algebraic-connectivity.md).
Search code: [`src/agx/sweep_qpi_ra.py`](../../src/agx/sweep_qpi_ra.py), [`src/agx/double_comets.py`](../../src/agx/double_comets.py), [`src/agx/tree_ra.c`](../../src/agx/tree_ra.c).
