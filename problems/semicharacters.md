# Semicharacters of finite groups (Alon, arXiv 1112.6125, Conjecture 1.1)

## Statement

A **semicharacter** of a finite group G is a function f: G -> C* with f(gh) = f(g)f(h) whenever g and h commute. They form a finite abelian group G^.

|G| divides |G^| for every finite group G.

## What is known

The paper proves it for symmetric and alternating groups, GL(2,q), and unitriangular groups U(n,q) with p > n, and checks all groups of order up to 255 by computer.
The class-2 case proved below was proved first by L. Eriksson ([alon-semicharacters-nilpotent](https://github.com/lluiseriksson/alon-semicharacters-nilpotent), Theorem 1.1, 19 December 2026), who notes that it already follows from C. Okay, *Colimits of abelian groups*, J. Algebra 443 (2015), [arXiv:1404.3781](https://arxiv.org/abs/1404.3781), Proposition 2.3. Found by our recheck on 30 December 2026. No counterexample is known.
Outcome here: no counterexample. A proof for all groups of nilpotency class at most 2 (not reviewed by anyone else).

### Why it looked breakable

In the extraspecial group 2^(1+4) a semicharacter cannot take the value -1 on the central involution: that is the Mermin square from quantum contextuality.
So half of the expected functions are missing. They are replaced exactly by functions of the form (-1)^q with q a quadratic form, and the count is exactly |G|. There is no slack.

## What we checked

### Search for a counterexample of class 3 or more

| Search | Range | Result |
|---|---|---|
| Random groups of class at most 2 (`src/semichar/class2.py`) | 358 | none below the bound, 76 equal |
| Random subgroups of unitriangular groups and their central quotients (`src/semichar/pgroups.cpp`) | about 11,100 two-groups to order 512, 940 three-groups to order 729 | none |
| The same groups glued to extraspecial groups p^(1+4) along central elements (`src/semichar/stable.cpp`) | about 41,800 cases for p = 2, 1,400 for p = 3 | none |

Counts are of samples, with many repeated groups. Gluing removes nearly all freedom, so it is the sharpest test: there the bound was attained often, but only by groups M of class at most 2. Every sampled M of class 3 or more was at least a factor 2 above it.
The Heisenberg groups modulo 2, 3 and 4 with two pairs of generators attain the bound exactly.

## Result

### Proof for class at most 2

A finite nilpotent group is a product of p-groups, and semicharacters of a direct product of groups of coprime order are products, so let G be a p-group. Then |G^| is a power of p, and |G^| >= |G| is enough.
Put Z = Z(G), V = G/Z (abelian), D = [G,G] <= Z. Write * for character groups. Count |G^| = |R| |K|, with R the restrictions of semicharacters to Z and K the semicharacters trivial on Z.

- **K has at least |V| |D*[2]| elements.** Let e in D* have order at most 2. Then e([v,w]) is a symmetric bicharacter on V, hence a symmetric 2-cocycle with values in C*, hence a coboundary because C* is divisible:
  there is u: V -> C* with u(v+w) = u(v)u(w)e([v,w]). Such u is a semicharacter trivial on Z, and so is u times any of the |V| characters of V. Different e give different functions.
- **R contains every square in Z*.** Write G = V x Z with cocycle b + s, where b is bilinear with b(v,w) - b(w,v) = [v,w] and s is a symmetric cocycle.
  For c in Z* choose g: V -> C* with g(v+w) = g(v)g(w)c^2(s(v,w)), g(0) = 1, and set f(v,z) = c(z)^2 c(b(v,v))^-1 g(v).
  If [v,w] = 0 then b(v+w,v+w) = b(v,v) + b(w,w) + 2b(v,w), and f is multiplicative on the pair. Its restriction to Z is c^2.
- R contains every character of Z trivial on D, since those extend to characters of G.
- So R has at least |Z/D| |2D*| elements, and |D*[2]| |2D*| = |D|. Hence |G^| >= |V| |D*[2]| |Z/D| |2D*| = |V| |Z| = |G|.
