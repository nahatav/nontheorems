# Instructions for AI agents

You are working in a framework for finding counterexamples to published conjectures. Follow the playbooks in
`playbooks/` in order of evidence, not strictly in sequence. These rules are not negotiable:

1. **Prior work first.** Before computing anything, run `python -m nontheorems priorwork "<query>"` and the manual checklist.
   Search again before calling any result new.
2. **Precise statements.** Copy the conjecture verbatim from its source, with its number and version. Write out the quantifiers.
3. **Candidates are not results.** A hit becomes a result only after a second, independent program confirms it with exact arithmetic
   and a `verify` step in `registry/conjectures.yaml` passes.
4. **Negative results are results.** Record exactly what was searched (sizes, tools, counts) in the `checked` field.
5. **Honest novelty.** Mark `novelty: already-known` whenever an earlier source exists, even one that appeared after you started.
6. **Small, reproducible code.** Searches stream objects and keep only hits; checks run with `python verify/<script>.py <witness>`.
7. **Nothing leaves the repository** (emails to authors, database edits, posts) without a human's approval.

Before finishing a task: `python -m nontheorems validate && python -m nontheorems tables && python -m nontheorems verify --ci`.
