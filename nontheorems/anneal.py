"""Simulated annealing for objects too large to enumerate: maximise a score, keep the best object seen.

    best, value = anneal(start, score, neighbour, steps=10**5, seed=1)

score(state) returns a number to maximise (for a counterexample, how badly the conjecture fails);
neighbour(state, rng) returns a modified copy. A run that finds nothing proves nothing, so record it as a heuristic search."""
import math, random

def anneal(state, score, neighbour, steps=100000, t0=1.0, t1=1e-3, seed=0, restarts=1, log=None):
    rng = random.Random(seed)
    best, bestv = state, score(state)
    for r in range(restarts):
        cur, curv = best, bestv
        for i in range(steps):
            t = t0 * (t1 / t0) ** (i / max(1, steps - 1))
            nxt = neighbour(cur, rng); v = score(nxt)
            if v >= curv or rng.random() < math.exp((v - curv) / t):
                cur, curv = nxt, v
                if v > bestv:
                    best, bestv = nxt, v
                    if log:
                        log(f"restart {r} step {i}: {bestv}")
    return best, bestv
