# Two equality cases in VNS 17: independence number plus index (Theorem 2.2) and index minus domination number (Theorem 2.3)

## Statement

Paper: M. Aouchiche, F. K. Bell, D. Cvetković, P. Hansen, P. Rowlinson, S. K. Simić and D. Stevanović, *Variable
neighborhood search for extremal graphs. 17. Further conjectures and results about the index*, Discuss. Math. Graph Theory **29** (2009), 15–37,
Theorem 2.2; repeated as Theorem 4.8 of the AutoGraphiX survey, Les Cahiers du GERAD G-2013-12.

> Let G be a connected graph on n ≥ 2 vertices with index λ₁ and independence number α. Then
> α + λ₁ ≤ (n + α′ − 1 + √((n − α′ − 1)² + 4α′(n − α′)))/2, with equality if and only if G is the complete split
> graph S_{n,α′}, where α′ = ⌊(n + 1 + √(n² − n + 1))/3⌋ for n = 3k or n = 3k + 2, and
> ⌈(n + 1 + √(n² − n + 1))/3⌉ for n = 3k + 1.

Theorem 2.3 of the same paper:

> Let G be a connected graph of even order n ≥ 2 with index λ₁ and domination number β. Then
> λ₁ − β ≥ cos(2π/(n + 1)) + √(1 + cos²(2π/(n + 1))) − n/2, with equality if and only if G is a caterpillar
> PV(P_{n/2}).

PV(P_k) is the comb: the path P_k with one pendant vertex attached to each of its vertices.

Here S_{n,a} is a clique on n − a vertices joined to every vertex of an independent set of a vertices. The inequality is
a theorem; the question is only the equality clause. The same holds for Theorem 2.3.

## What is known

The proof in the paper shows that for fixed α the index is largest exactly for S_{n,α}, and then maximises
f(a) = a + λ₁(S_{n,a}) over a. So equality holds exactly for the complete split graphs S_{n,a} at which f is largest.
Earlier work: the AI Village project found the same defect in this bound first ([graffiti-verification](https://gitlab.com/ai-village-agents/village/graffiti-verification), README
section A.11.5, "kill #394", 13 October 2026), as Conjecture A.598 of the 2006 AutoGraphiX thesis, whose caption names
the complete split graph with 2n/3 vertices in the stable set. It does not cover Theorem 2.3. Found by our recheck on
30 December 2026.

Prior work, 29 December 2026: OpenAlex lists 19 works citing the paper, none of them about α + λ₁ by its title, the 2013 survey
repeats it unchanged, and J. J. Gebendorfer's AutoGraphiX audit (Zenodo,
[doi:10.5281/zenodo.21843723](https://doi.org/10.5281/zenodo.21843723)) covers only the open rows of Table 1 of the
paper. No correction was found. Rechecked 30 December 2026: Hu, Lou and Huang (Linear Algebra Appl., 2023,
[arXiv 2307.15605](https://arxiv.org/abs/2307.15605), in the proof of Lemma 3.1) write the index of the comb on 2k vertices as
cos(2π/(2k + 2)) + √(cos²(2π/(2k + 2)) + 1), which for k = n/2 is the n + 2 value, without noting the misprint.

## What we checked

For n = 3k + 2 the formula gives α′ = 2k + 1, since √(n² − n + 1) lies between 3k + 1.5 and 3k + 2. Both
S_{n,2k+1} and S_{n,2k+2} have an index with a rational square root:

- S_{n,2k+1}: (k + √(k² + 4(2k + 1)(k + 1)))/2 = (k + (3k + 2))/2 = 2k + 1, so α + λ₁ = 4k + 2;
- S_{n,2k+2}: (k − 1 + √((k − 1)² + 4(2k + 2)k))/2 = (k − 1 + (3k + 1))/2 = 2k, so α + λ₁ = 4k + 2.

Both attain the bound, which is 4k + 2. For n = 5 the second graph is the star K_{1,4} (α = 4, λ₁ = 2), and the first
is K₂ joined to three vertices (α = 3, λ₁ = 3). `verify/check_vns17_alpha_index.py` checks the identities exactly for
k ≤ 200 and runs over all connected graphs on 5 to 7 vertices: two graphs attain the bound at n = 5, one at n = 6
and 7, and none exceeds it. For n = 3k and 3k + 1 the maximiser of f is unique for every n up to 29.

For Theorem 2.3: the eigenvalues of the comb PV(P_k) are (μ ± √(μ² + 4))/2 over the eigenvalues μ = 2 cos(jπ/(k + 1))
of P_k, so its index is cos(π/(k + 1)) + √(1 + cos²(π/(k + 1))). With k = n/2 this is the printed formula with
2π/(n + 2) in place of 2π/(n + 1). Since cos(2π/(n + 1)) < cos(2π/(n + 2)), the comb is strictly above the printed
bound, and the bound is attained by no graph. An exhaustive check of all connected graphs on 4, 6 and 8 vertices
(`nauty-geng`, brute-force domination number) finds the comb as the unique minimiser of λ₁ − β, with value exactly the
n + 2 formula: −0.3820, −1.0682 and −1.9047, against −0.6443, −1.1981 and −1.9743 printed. So the statement is
true with n + 2, and as printed its inequality holds but its equality clause does not.

| Range | Objects | Result |
|---|---|---|
| n = 3k + 2, k ≤ 200 | S_{n,2k+1}, S_{n,2k+2} | both attain the bound (exact) |
| 5 ≤ n ≤ 7 | all connected graphs | bound holds; 2, 1, 1 extremal graphs |
| 3 ≤ n ≤ 29 | complete split graphs | f has two maximisers exactly when n ≡ 2 (mod 3) |
| n = 4, 6, 8 | all connected graphs, Theorem 2.3 | comb unique minimiser, at the n + 2 value |
| even n ≤ 400 | comb, Theorem 2.3 | strictly above the printed bound (exact) |

## Result

The bound holds, but its equality clause is wrong for every n ≡ 2 (mod 3): both S_{n,2k+1} and S_{n,2k+2} attain it.
For n ≡ 0, 1 (mod 3) the stated graph is the only one. In Theorem 2.3 the bound as printed is attained by no graph;
with 2π/(n + 2) in place of 2π/(n + 1) it is attained by the comb, which is the unique minimiser up to 8 vertices.
Check: `python verify/check_vns17_alpha_index.py`.
