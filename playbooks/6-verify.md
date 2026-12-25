# 6. Verify

A candidate counts only after all four checks.

1. **A second program.** Recompute the claim from the definitions with code that shares nothing with the search:
   different language or library, different algorithm where possible. Two programs must agree exactly.
2. **Exact arithmetic.** Integers and fractions, or exact algebraic methods. No floating point in the final check.
3. **The statement, reread.** Check the candidate against the original wording and every reading noted in triage.
4. **The literature, again.** Search once more for the specific counterexample, its size, and the conjecture's name.
   Others may have found it while you were searching.

**Stronger certificates, where they apply.**
- *Lean.* For a finite claim about one explicit object, write a Lean file that states it and closes it with
  `decide +kernel`, using the core library only, and end it with `#print axioms`. `verify/check_lean.py` checks it.
- *Minimality.* For "smallest counterexample", record how smaller sizes were excluded (exhaustive generation, SAT, a
  structural argument) and recheck the exclusion step exactly. Floating point may find candidates, never exclude them,
  unless exact nullities or certified gaps back it.
- *Recheck before outreach.* Before anything is sent, rerun every check from a fresh clone and write one more check
  from scratch. Such a recheck on 25 December 2026 caught a bug in the new check itself, not in the result: an exact
  root counter that ignored multiplicities.

Add the second program to `verify/` and a step to the registry entry:

```yaml
verify:
  - run: [verify/check_<name>.py, "<witness>"]
    expect: "<a line the check prints only if the claim holds>"
    ci: true          # if it runs in under a minute with common dependencies
```

`python -m nontheorems verify <id>` must pass before the result is recorded as refuted. The registry then generates the
result's certificate page in `certificates/`.
