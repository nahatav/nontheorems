# Registry

One entry per conjecture, in [`conjectures.yaml`](conjectures.yaml): the statement, its source, its status (refuted,
proved, open or dropped), its novelty (new, smallest-known or already known), the range checked, a dated record of the
prior-work search, and the steps that recheck it. [`findings.yaml`](findings.yaml) lists the results that are not counterexamples, and [`schema.json`](schema.json)
describes both files.

The tables in RESULTS.md, the project page and [`docs/REGISTRY.md`](../docs/REGISTRY.md) are generated from
these files with `python -m nontheorems tables`; `python -m nontheorems validate` checks them.
