# 7. Record

Every conjecture ends in exactly one state, written in its registry entry and problem file:

| Status | Required fields |
|---|---|
| refuted | `result`, `novelty` (new, smallest-known, already-known), a `verify` step, the witness stored in the repository |
| proved | `result`; the full proof in the problem file; say clearly that it is unreviewed |
| open | `checked`: exactly what was searched, with sizes and tools, so nobody repeats it |
| dropped | `result`: why (already solved, not finitely refutable, misstated) |

Write every outcome as unreviewed. Say "a counterexample, confirmed by two programs" rather than "the conjecture is false" until experts have looked at it.

Always record `prior_work` with the date and every place searched. Credit earlier sources prominently,
including when they appeared after you started.

Then run `python -m nontheorems validate`, `python -m nontheorems tables` and `python -m nontheorems verify --ci`.
`tables` also writes the certificate page for every result with a `headline`, and CI fails if any page is out of date.
Add a line to `CHANGELOG.md` when a result or a checked range changes.

Before announcing a new counterexample outside the project, consider writing to the authors of the conjecture first.
