# Seymour's second neighbourhood conjecture

## Statement

Every oriented graph (no loops, no 2-cycles) has a vertex v with |N⁺⁺(v)| ≥ |N⁺(v)|, where N⁺⁺(v) is the
set of vertices at out-distance exactly 2. Now proved by others (see What is known). Before that it was proved for
tournaments (Fisher 1996; Havet and Thomassé) and for minimum out-degree at most 6 (Kaneko and Locke 2001), so a
counterexample would have had every out-degree at least 7 and so at least 15 vertices. An exhaustive check to 7 vertices (arXiv 2601.21563) is therefore already covered by that theorem.

## What is known

Checked 28 December 2026: Proved: first by OpenAI (2026), then with a short proof by R. Bourneuf, P. Charbit, S. Coulomb and S. Thomassé ([arXiv 2611.32872](https://arxiv.org/abs/2611.32872), 24 November 2026). Our annealing could not have found a counterexample.

## What we checked

`src/snc/snc.c`: simulated annealing over oriented graphs (reverse, delete or add an arc), minimising
the sum over vertices with d⁺⁺ ≥ d⁺ of (d⁺⁺ − d⁺ + 1). Zero would be a counterexample. Controls: the Paley tournament
on 7 vertices, the directed triangle and a directed path.

| n | Result |
|---|---|
| 16, 30 (40 s) | best: a single vertex with d⁺⁺ = d⁺, every other vertex has d⁺⁺ < d⁺ |
| 15 (1 hour, 51,872 restarts) | best: one tight vertex, never zero |
| 16, 18, 20, 24, 30, 40 (1 hour each; 50,819 to 15,689 restarts) | best: one tight vertex at every n, never zero |
| 60 (1 hour, 6,815 restarts) | best: one tight vertex, never zero |

One tight vertex is the usual near-miss: the conjecture says it cannot be removed. Sullivan's variant (N⁻ in place of
N⁺) is in [sullivan-second-neighbourhood.md](sullivan-second-neighbourhood.md). Unreviewed.
