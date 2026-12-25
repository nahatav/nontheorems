# 5. Search

Pick the tool by the shape and the range. Each row says what a negative result means; record exactly that.

| Tool | When | A negative result means |
|---|---|---|
| Exhaustive generation (`nontheorems.graphs`, nauty) | every object up to a size is feasible | no counterexample up to that size |
| SAT (`nontheorems.sat`) | the counterexample is a finite structure with local constraints | none of that size, if the solver is right; check DRAT certificates for minimality claims |
| Integer programming | hard invariants on a few promising objects | only those objects are cleared |
| Matching and flow certificates | the property reduces to a polynomial-time check | that object is cleared exactly |
| Algebraic families | Prove produced a parametrised family | that family is cleared up to the parameter checked |
| Structured families (`graphcheck --families N`) | relations between graph invariants, after exhaustive search | those families are cleared up to N vertices |
| Annealing (`nontheorems.anneal`) | objects too large to enumerate | nothing; it is a heuristic |
| Modular scans (`nontheorems.squarefree`) | divisibility claims about huge numbers | no q^2 up to the bound divides a term in range |

**Practice.**
- Validate the search on known cases first: reproduce a table from the paper, or a known small counterexample.
- Calibrate every heuristic search on a false control statement of the same kind, and report how many evaluations it
  needed: a search that cannot refute the control says nothing about the target.
- After exhaustive search runs out, test structured families at large sizes (trees, spiders, brooms, dumbbells, grids,
  hypercubes). In one large campaign, about one in seven statements that survived small graphs failed only there.
- Split work so it runs in parallel and stores nothing large (stream objects; keep only hits).
- Treat every hit as a candidate. Do not report it until Verify confirms it.
- Log what was searched, with exact parameters and counts, even when nothing is found.
