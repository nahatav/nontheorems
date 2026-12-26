# Instructions for AI agents

You are working in a framework for finding counterexamples to published conjectures. Follow the playbooks in
`playbooks/` in order of evidence, not strictly in sequence. These rules are not negotiable:

1. Prior work first. Before computing anything, run `python -m nontheorems priorwork "<query>"` and the manual checklist.
   Search again before calling any result new.
2. Precise statements. Copy the conjecture verbatim from its source, with its number and version. Write out the quantifiers.
3. Candidates are not results. A hit becomes a result only after a second, independent program confirms it with exact arithmetic
   and a `verify` step in `registry/conjectures.yaml` passes.
4. Negative results are results. Record exactly what was searched (sizes, tools, counts) in the `checked` field.
5. Honest novelty. Mark `novelty: already-known` whenever an earlier source exists, even one that appeared after you started.
6. Small, reproducible code. Searches stream objects and keep only hits; checks run with `python verify/<script>.py <witness>`.
7. Nothing leaves the repository (emails to authors, database edits, posts) without a human's approval.
8. One format for every page. Problem pages follow `templates/problem.md` (Statement, What is known, What we checked,
   Result); reader pages in `notes/` follow `templates/note.md` (the result in the opening lines, then Statement,
   Counterexample, Further examples, Remarks, How to check, References) and show a centred, captioned figure drawn in the
   shared style of `notes/figures/draw.py`, a numbered claim with its values on one displayed line, centred HTML tables,
   and a short tested script that checks the claim. Leave out a section with nothing in it; do not invent others. Plain sentences, no bold labels at the start of a paragraph, every number recomputed,
   and math that GitHub renders (`\mathrm`, not `\operatorname`). `validate` checks this.

Before finishing a task: `python -m nontheorems validate && python -m nontheorems tables && python -m nontheorems verify --ci`.
