# 6. Verify

A candidate counts only after all four checks.

1. **A second program.** Recompute the claim from the definitions with code that shares nothing with the search:
   different language or library, different algorithm where possible. Two programs must agree exactly.
2. **Exact arithmetic.** Integers and fractions, or exact algebraic methods. No floating point in the final check.
3. **The statement, reread.** Check the candidate against the original wording and every reading noted in triage.
4. **The literature, again.** Search once more for the specific counterexample, its size, and the conjecture's name.
   Others may have found it while you were searching.

Add the second program to `verify/` and a step to the registry entry:

```yaml
verify:
  - run: [verify/check_<name>.py, "<witness>"]
    expect: "<a line the check prints only if the claim holds>"
    ci: true          # if it runs in under a minute with common dependencies
```

`python -m nontheorems verify <id>` must pass before the result is recorded as refuted.
