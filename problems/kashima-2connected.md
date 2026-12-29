# Kashima: 2-connected subgraphs of every order

## Statement

Kashima, private communication, stated in Ozeki–Ueoro, arXiv 2608.17478, Conjecture 2, and in
Tian–Ye, arXiv 2612.39670, Conjecture 1.3. Every 2-connected graph G of order n with δ(G) ≥ √(3n) contains a
2-connected subgraph of order ℓ for every ℓ ∈ {4, 5, …, n}.

## What is known

Checked 28 December 2026: Proved in a stronger form in [hexagon 2612.10269](https://hexagonmath.org/abs/2612.10269) (28 December 2026): δ(G) > √(3n+1) − 2 suffices, which is best possible for infinitely many n, and the least order of a failing graph is found for every minimum degree.

### Status before that (25 December 2026)

Open then. Best known: δ ≥ (1+√7)√n suffices (Tian–Ye, 23 Dec 2026); Corollary 2.2 there gives every order
4 ≤ ℓ ≤ (c − 1/c)√n + 1 when δ ≥ c√n, c ≥ √3. Kashima's example (t copies of K_{3t−2} minus an edge, joined in a cycle by
single edges) has δ = √(3n+1) − 2 and misses order 3t − 1.

### Where a counterexample could be (25 December 2026)

- Small n is already settled: δ ≥ n/2 gives pancyclicity or K_{n/2,n/2} (Bondy), and Yin–Wu cover δ ≥ ⌈n/3⌉ + 1. The first n
  not covered by either is n = 25 (δ ≥ 9, Yin–Wu need 10), so exhaustive search is out of reach and only constructions can work.
- Ring constructions cannot do it. With t blobs on a cycle, a 2-connected subgraph meeting two blobs meets all of them, using
  at least 2 vertices in a blob whose entry and exit are adjacent and 3 otherwise. Below that total, every order up to the
  largest blob is present, and above it every order is present. A missing order needs largest blob s ≤ 3t − 2, and δ ≤ s − 1, so
  δ² ≤ (3t − 3)² < 3t(3t − 2) ≤ 3n for every t. Uneven blob sizes only lower δ; hubs attached to many blobs either supply
  order s + 1 or have degree at most the number of blobs.
- What would be needed: a skeleton in which every 2-connected subgraph that leaves one dense part is forced through many
  vertices, without lowering the minimum degree. No such design found; not pursued further for now.
