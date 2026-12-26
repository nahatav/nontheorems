# Verify

Independent checks for every result. Each `check_*.py` script rebuilds a counterexample or a count from scratch and
prints a line that the registry's verify steps expect; `python -m nontheorems verify --ci` runs all the fast ones.
See the [verify guide](../docs/verify.md) for setup.

| Folder | Contents |
|:--|:--|
| [`certificates/`](certificates) | One page per result: statement, source, how it was checked, prior-work date, review status, commands |
| [`results/`](results) | Stored witnesses and logs that the checks read |
| [`lean/`](lean) | Lean 4 proofs of two results |
