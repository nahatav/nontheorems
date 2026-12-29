# The sum of a topological index and its reciprocal index on trees (Gao 2025, Conjecture 4.1)

## Statement

### Source

W. Gao, *The sum of a topological index and its reciprocal index*, MATCH Commun. Math. Comput. Chem. 93 (2025)
535–547, [doi:10.46793/match.93-2.535G](https://doi.org/10.46793/match.93-2.535G), Conjecture 4.1 on p. 546
([PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match93/n2/match93n2_535-547.pdf)).

For a symmetric real function f(x, y) with x, y ≥ 1, TI_f(G) is the sum of f(d_u, d_v) over the edges uv, and the
reciprocal index RTI_f(G) is the sum of 1/f(d_u, d_v). T_n is the set of trees of order n, S_n the star and P_n the
path. The paper proves that S_n maximises and P_n minimises TI_f + RTI_f over T_n for f = x + y, xy and x² + y², and
says the same argument works for six more indices. It then states:

Conjecture 4.1. If TI_f(P_n) ≤ TI_f(T) ≤ TI_f(S_n) and RTI_f(S_n) ≤ RTI_f(T) ≤ RTI_f(P_n) for any T ∈ T_n, then
TI_f(P_n) + RTI_f(P_n) ≤ TI_f(T) + RTI_f(T) ≤ TI_f(S_n) + RTI_f(S_n).

Every function the paper treats is at least 2 on the edges of a tree, where t + 1/t is increasing. Nothing in the
statement asks for this.

## What is known

The conjecture was disproved first by GitHub user richcfno1 (repository richcfno1/formal-math-studies, study
`reciprocal-tree-index-sum`, 20 December 2026, made with an AI model and formalised in Lean). They use a positive
symmetric weight built for the purpose, with a four-vertex example and an infinite family of double stars, and they
determine the largest excess over the star for that weight. The credit for the refutation is theirs.

Searched 29 December 2026: the five works citing the paper (OpenAlex; Semantic Scholar lists two follow-ups on
unicyclic and bicyclic graphs and a QSPR paper, none on Conjecture 4.1), GitHub code search on the DOI and title
(which found the study above), the issues of the-omega-institute/trureturing, DataCite, the AI Village
graffiti-verification README, and the web.

## What we checked

The atom-bond connectivity index, f(x, y) = √((x + y − 2)/(xy)), a standard index, is a natural counterexample. Its
values on the edges of a tree are below 1, so 1/f dominates. For every n from 5 to 9 the hypothesis holds over all
trees of order n (3, 6, 11, 23 and 47 trees): the path has the least ABC index and the star the largest, and the
reverse holds for the reciprocal index. But the star has the least ABC + RABC and the path the largest, so both
inequalities of the conclusion fail. At n = 5 the values are exact: 2√3 + 8/√3 = 14/√3 ≈ 8.0829 for the star and
2√2 + 4√2 = 6√2 ≈ 8.4853 for the path. From n = 10 on the path no longer minimises ABC among trees, so the
hypothesis fails for this f. Scaling the first Zagreb index down, f = (x + y)/10, also satisfies the hypothesis at
every n and reverses the conclusion.

`verify/check_gao_reciprocal.py` enumerates the trees with networkx, compares in 50-digit arithmetic and checks the
n = 5 values exactly with sympy; a separate scratch check over nauty's trees to 18 vertices agrees.

## Result

Refuted; already known (richcfno1, 20 December 2026). Our addition is that a standard index, ABC, already breaks
it at every order from 5 to 9.
