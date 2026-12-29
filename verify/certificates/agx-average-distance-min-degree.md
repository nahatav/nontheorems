# Average distance and minimum degree

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For every connected graph on n vertices with minimum degree delta >= 3, the average distance satisfies l <= (n+1)/(delta+1) - (2 delta^2 - 14 delta + 36)/n + (12 delta^2 - 75 delta + 150)/((delta+1)(n-1)), with equality only for n = (delta+1)k + 2 and the graph (b) of the survey. |
| **Source** | [M. Aouchiche, G. Caporossi, P. Hansen, C. Lucas, Les Cahiers du GERAD G-2013-12 (2013), Conjecture 3.3; G-2016-90, Conjecture 2; from Aouchiche and Hansen, Graph Theory Notes N. Y. 56 (2009)](https://www.gerad.ca/en/papers/G-2013-12) |
| **Finding** | An AutoGraphiX conjecture on average distance fails for minimum degree 6 and up: two copies of K7 joined by an edge have average distance 25/13, above the bound 171/91. |
| **Novelty** | new |
| **Checked by** | Exact; every minimum degree from 6 up |
| **Prior-work search** | 2026-12-29: web, arXiv, OpenAlex, hexagonmath, GitHub, Palomar, survey arXiv 2310.12777. Found: nothing; the 2009 original was not available, and Zenodo refused automated searches on 29 Dec |
| **Review** | ➖ Not contacted |

## Check it

```bash
python -m nontheorems verify agx-average-distance-min-degree      # every step below
```

- `python verify/check_agx_survey.py` prints a line matching `OK: Conjecture 3.3 fails for two joined copies of K_\{d\+1\}`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#12-average-distance-and-minimum-degree); working notes: [problems/agx-survey-2013.md](../../problems/agx-survey-2013.md).
Search code: [`src/agx_survey/avgdist_delta.py`](../../src/agx_survey/avgdist_delta.py), [`src/agx_survey/layered_dp.py`](../../src/agx_survey/layered_dp.py), [`src/agx_survey/avgdeg.c`](../../src/agx_survey/avgdeg.c).
