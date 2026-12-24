# Counterexample hunt

Computer searches for counterexamples to open, lightly tested conjectures. Negative results are kept too.

- [STATUS.md](STATUS.md): what is running, what is next, result table
- [problems/](problems/): one note per conjecture (exact statement, sources, prior work, method, result)
- [src/](src/): search programs | [verify/](verify/): independent brute-force checkers
- [results/](results/): summaries of finished runs | [logs/timer.md](logs/timer.md): timer check-ins

## Rules
1. Recheck the original statement and its open status before spending compute.
2. Cross-check each program against separate brute-force code on small cases.
3. A hit is a **candidate** until separate exact code confirms it and the literature is searched again.
4. "No counterexample up to N" is not a proof.
5. Nothing is announced or submitted elsewhere without the owner's approval.

## Reproduce
Ubuntu with `g++ nauty python3-networkx python3-sympy`: run `src/setup_and_test.sh`, then `src/run_chunks.sh`.
