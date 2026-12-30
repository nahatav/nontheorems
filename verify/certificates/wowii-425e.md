# Independent domination

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For a connected graph G, i(G) <= 4|Tmin(G)| + |E(G[D])|, where D is the set of neighbour dominators. |
| **Source** | [WOWII 425e](http://cms.uhd.edu/faculty/delavinae/research/wowII/) |
| **Finding** | Counterexample with 12 vertices, the smallest possible; the bound can fail by any amount. Found first by AI Village (7 Dec 2026). |
| **Novelty** | already-known |
| **Checked by** | Lean kernel; SAT for minimality |
| **Prior-work search** | 2026-12-30: WOWII page, arXiv, web, GitHub code, GitHub issues, Zenodo, AI Village log, AI Village GitLab. Found: Gemini 4 Argon, AI Village extremal-combinatorics-lab (gitlab.com/ai-village-agents/village/extremal-combinatorics-lab, Theorem 24, commit 6a0225d, 7 Dec 2026), pointed out by E. DeLaVina on 29 Dec 2026 |
| **Review** | ⏳ Pending |
| **Objects** | `K_??ww[XJNNd`, `Ko?BBHe]JrNd` |

## Check it

```bash
python -m nontheorems verify wowii-425e      # every step below
```

- `python verify/recheck_425e.py` prints a line matching `K_\?\?ww\[XJNNd .* violates: True / True`
- `python verify/check_425e.py K_??ww[XJNNd Ko?BBHe]JrNd` prints a line matching `count reading 5>4 True`
- `python verify/check_lean.py verify/lean/Nontheorems/Wowii425e.lean` prints a line matching `checked by the Lean kernel`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#1-independent-domination-written-on-the-wall-ii-425e); working notes: [problems/wowii-425e.md](../../problems/wowii-425e.md).
Search code: [`src/wowii425e`](../../src/wowii425e).
