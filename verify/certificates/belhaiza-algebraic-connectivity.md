# Minimum algebraic connectivity

Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.

| | |
|:--|:--|
| **Conjecture** | For fixed n and m, the connected graphs G != K_n with n vertices, m edges and minimum algebraic connectivity are all path-complete graphs PC(n,p,t): a clique K_{n-t}, a path v0 v1 ... vt with v0 in the clique, and p edges from v1 to the clique. |
| **Source** | [S. Belhaiza, N. M. M. de Abreu, P. Hansen, C. S. Oliveira, Variable neighborhood search for extremal graphs XI: bounds on algebraic connectivity, in Graph Theory and Combinatorial Optimization, GERAD/Springer 2005, 1-16, Conjecture 1.1](https://doi.org/10.1007/0-387-25592-3_1) |
| **Finding** | An AutoGraphiX conjecture says the graphs of least algebraic connectivity for given order and size are path-complete. For 7 vertices and 8 edges two triangles joined through a middle vertex have 2 - sqrt 3, below the only path-complete graph. |
| **Novelty** | smallest-known |
| **Checked by** | Exact; all graphs to 10 vertices |
| **Prior-work search** | 2026-12-29: web, arXiv, OpenAlex citing works, hexagonmath, GitHub, Zenodo, priorwork tool, Li-Guo-Shiu 2010, Abdi-Ghorbani arXiv 2609.26699. Found: Shao-Guo-Shan 2008 and Li-Guo-Shiu 2010 (EJC 17 R162, Thm 3.1) imply failure at m = n + 1, n >= 9 without citing the conjecture; Biyikoglu-Leydold 2012 still call it a conjecture; no explicit refutation |
| **Review** | ☑️ Acknowledged by the authors |

## Check it

```bash
python -m nontheorems verify belhaiza-algebraic-connectivity      # every step below
```

- `python verify/check_belhaiza.py` prints a line matching `OK: Conjecture 1.1 of Belhaiza et al. fails at n = 7, m = 8`

Proofs and discussion: [RESULTS.md](../../RESULTS.md#13-minimum-algebraic-connectivity-for-given-order-and-size); working notes: [problems/belhaiza-algebraic-connectivity.md](../../problems/belhaiza-algebraic-connectivity.md).
Search code: [`src/algcon/min_algcon.py`](../../src/algcon/min_algcon.py), [`src/algcon/family.py`](../../src/algcon/family.py).
