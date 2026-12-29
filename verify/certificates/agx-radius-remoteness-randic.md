# Radius over remoteness

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For connected graphs on an odd number n of vertices: r/rho <= 2 - 4/(n+1) (radius over remoteness); r - Ra <= floor(n/2) - (n-3+2 sqrt 2)/2 and r/Ra <= 2 floor(n/2)/(n-3+2 sqrt 2), attained by the path (Ra the Randic index). |
| **Source** | [M. Aouchiche, G. Caporossi, P. Hansen, C. Lucas, Les Cahiers du GERAD G-2013-12 (2013), Table 8 (rows r/rho, r - Ra, r/Ra; status O); from the 2006 thesis of Aouchiche](https://www.gerad.ca/en/papers/G-2013-12) |
| **Finding** | Two bounds listed as open in the AutoGraphiX survey fail for odd orders: a 9-vertex graph has radius over remoteness 12/7, above 8/5, and a tree breaks the bound on radius minus the Randic index. |
| **Novelty** | new |
| **Checked by** | Exact; all graphs to 10 vertices, infinite families |
| **Prior-work search** | 2026-12-29: web, arXiv, OpenAlex, hexagonmath, GitHub, Palomar, Zenodo, survey arXiv 2310.12777, Hua-Chen-Das 2015, Hua-Das 2014, arXiv 2612.21083, hexagonmath 2612.02797. Found: nothing on these rows; the proved bound rho - r >= (3-n)/4 for odd n and the claimed proofs of R >= r do not decide them |
| **Review** | ➖ Not contacted |

## Check it

```bash
python -m nontheorems verify agx-radius-remoteness-randic      # every step below
```

- `python verify/check_agx_survey.py` prints a line matching `r/rho and r - Ra exceed the odd-n bounds`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#13-radius-over-remoteness-and-the-randić-index); working notes: [problems/agx-survey-2013.md](../../problems/agx-survey-2013.md).
Search code: [`src/agx_survey/agx20.c`](../../src/agx_survey/agx20.c), [`src/agx_survey/rrho_blowup.py`](../../src/agx_survey/rrho_blowup.py), [`src/agx_survey/anneal_rrho.c`](../../src/agx_survey/anneal_rrho.c), [`src/agx_survey/treepr.c`](../../src/agx_survey/treepr.c).
