# Wang–Lazebnik–Thomason cycle lengths in Wenger graphs (small fields)

## Statement

### Source

Conjecture of Wang, Lazebnik and Thomason, as stated in arXiv 2612.38329v1 (23 December 2026), Conjecture 1.
Found by `nontheorems scan`.

> For a prime power q ≥ 3 and 1 ≤ n ≤ q−1, W_n(q) contains a cycle of length 2k for every 4 ≤ k ≤ q^{n+1}, k ≠ 5.

W_n(q): points (p₁..p_{n+1}) and lines [l₁..l_{n+1}] over F_q, adjacent iff p_j + l_j = p₁ l_{j−1} for 2 ≤ j ≤ n+1.

## What is known

### Published evidence

arXiv 2612.38329 proves 4 ≤ k ≤ (2q+1)q^{n−1}, Hamiltonicity (k = q^{n+1}), and the full range for q ≥ Q(n).
So the open half-lengths for small q are (2q+1)q^{n−1} < k < q^{n+1}.

## What we checked

| Graph | Open half-lengths | Tool | Result |
|---|---|---|---|
| W₂(3), 54 vertices | 22–26 | `src/wenger/cycles.py` (randomised DFS), each cycle rechecked | all found |
| W₁(4), 32 vertices | 10–15 | same | all found |
| W₁(5), 50 vertices | 12–24 | same | all found |
| W₂(4), 128 vertices | 37–63 | same | 37–61 found; 62, 63 not found in 20 s each |
| W₂(4), half-lengths 62, 63 | | `src/wenger/satcycle.py` (exact SAT, position encoding) | ended after more than 11 hours without an answer |

## Result

Open; no counterexample in the cases above.
