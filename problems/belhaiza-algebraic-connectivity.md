# Minimum algebraic connectivity and path-complete graphs (Belhaiza, de Abreu, Hansen and Oliveira, AutoGraphiX)

## Statement

### Source

S. Belhaiza, N. M. M. de Abreu, P. Hansen and C. S. Oliveira, *Variable neighborhood search for extremal graphs. XI.
Bounds on algebraic connectivity*, in *Graph Theory and Combinatorial Optimization*, GERAD/Springer 2005, pp. 1–16,
[doi:10.1007/0-387-25592-3_1](https://doi.org/10.1007/0-387-25592-3_1), Conjecture 1.1 (Section 3.1):

> The connected graphs G ≠ Kₙ with minimum algebraic connectivity are all path-complete graphs.

Here n and m are fixed: among connected graphs with n vertices and m edges, other than Kₙ, every graph of least
algebraic connectivity is path-complete. A path-complete graph PCₙ,ₚ,ₜ (Definition 1.1) is a clique Kₙ₋ₜ, a path
v₀ v₁ … vₜ with v₀ in the clique, and p edges from v₁ to the clique, for 1 ≤ t ≤ n − 2 and 1 ≤ p ≤ n − t − 1. The
authors found the extremal graphs with AutoGraphiX for 3 ≤ n ≤ 11 and n − 1 ≤ m ≤ n(n − 1)/2 − 1. Conjecture 1.2 of
the same section (the least value is an increasing, piecewise concave function of m, each piece a family of
path-complete graphs) rests on Conjecture 1.1.

## What is known

Bıyıkoğlu and Leydold (Linear Algebra Appl. 436, 2012) proved that every minimiser is a chain of cliques and bounded
the number of cliques; their abstract calls this work towards a proof of the conjecture. Shao, Guo and Shan (Linear
Algebra Appl. 428, 2008) found the bicyclic graph of least algebraic connectivity for n ≥ 9: two triangles joined by a
path, which is not path-complete. Li, Guo and Shiu (Electron. J. Combin. 17, 2010, #R162, Theorem 3.1) ordered the four
smallest for n ≥ 13 and showed that this graph beats the path-complete graph B₂. Every connected graph with n + 1 edges
is bicyclic, so these results already contradict the conjecture at m = n + 1, n ≥ 9. Neither Li–Guo–Shiu nor, as far
as we could see, any other paper links them to the conjecture.

Prior-work search, 29 December 2026: web, arXiv, OpenAlex (the 24 works citing the chapter), hexagonmath, GitHub,
Zenodo and the repository's `priorwork` tool. Nothing states that the conjecture is false. One GitHub corpus
(`Kuberwastaken/c5-k4`, `corpora/autographix.json`, entry agx-survey-C26) marks it "proved", crediting Fallat,
Kirkland and Pati. Their theorem is about unicyclic graphs of fixed girth, so that mark is wrong. The full text of
Bıyıkoğlu–Leydold and of Shao–Guo–Shan could not be read here (blocked or paywalled).

## What we checked

`src/algcon/min_algcon.py`: for every n ≤ 10 and every m, the least algebraic connectivity over all connected graphs
other than Kₙ, from `nauty-geng`, compared with the path-complete graph of the same size. `src/algcon/family.py`: two
triangles joined by a path against the path-complete graph at m = n + 1. `verify/check_belhaiza.py` redoes n = 7,
m = 8 in exact arithmetic, from the networkx graph atlas.

| Range | Objects | Result |
|---|---|---|
| n ≤ 5, every m | all connected graphs | path-complete graph the unique minimiser |
| n = 6 to 9, every m | all connected graphs (11,116 at n = 8, 261,079 at n = 9) | fails at (7, 8), (8, 9), (8, 11), (9, 10), (9, 12), (9, 15); ties at (6, 7), (7, 10), (8, 14), (9, 19) |
| n = 10, every m | 11,716,570 connected graphs | fails at m = 11, 13, 16, 20; tie at m = 25 |
| m = n + 1, 7 ≤ n ≤ 40 | two triangles and a path | below the path-complete value every time (by 0.0086 at n = 7, 5.4 × 10⁻⁶ at n = 40) |

Conjecture 1.2, read with the pieces as the families of fixed t: the true minimum is increasing in m for every
n ≤ 10, but not concave on the piece t = 5 at n = 9 (m = 11, 12, 13: 0.148744, 0.164924, 0.182965), nor on t = 6 and
t = 5 at n = 10.

Every minimiser that is not path-complete is two cliques at the ends of a path (Kₖ and a triangle). Each tie is
between the path-complete graph and Kₙ₋₃ and a triangle joined by an edge. The table of minimisers with graph6 codes
is in `src/algcon/README.md`.

## Result

Refuted. For n = 7, m = 8 the two triangles joined through a middle vertex (graph6 `FCQrO`) have algebraic
connectivity 2 − √3 ≈ 0.267949. The only path-complete graph, PC₇,₂,₄, has 0.276520. This is the smallest
counterexample, and it lies inside the range the authors searched. The case m = n + 1, n ≥ 9 already follows from
Shao, Guo and Shan (2008), so the novelty is the explicit refutation, the cases n = 7 and 8, the failures with
m ≠ n + 1 and the ties. Write-up: [notes/belhaiza-algebraic-connectivity.md](../notes/belhaiza-algebraic-connectivity.md).
