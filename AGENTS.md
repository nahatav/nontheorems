# Instructions for AI agents

You are working in a framework for finding counterexamples to published conjectures. Follow the playbooks in
`docs/playbooks/` in order of evidence, not strictly in sequence. These rules are not negotiable:

1. Prior work first. Before computing anything, run `python -m nontheorems priorwork "<query>"` and the manual checklist.
   Search again before calling any result new.
2. Precise statements. Copy the conjecture verbatim from its source, with its number and version. Write out the quantifiers.
3. Candidates are not results. A hit becomes a result only after a second, independent program confirms it with exact arithmetic
   and a `verify` step in `registry/conjectures.yaml` passes.
4. Negative results are results. Record exactly what was searched (sizes, tools, counts) in the `checked` field.
5. Honest novelty. Mark `novelty: already-known` whenever an earlier source exists, even one that appeared after you started.
6. Small, reproducible code. Searches stream objects and keep only hits; checks run with `python verify/<script>.py <witness>`.
7. Nothing leaves the repository (emails to authors, database edits, posts) without a human's approval.
8. One format for every page. Problem pages follow `research/templates/problem.md` (Statement, What is known, What we checked,
   Result). Reader pages in `notes/` are short papers that follow `research/templates/note.md`: a centred title naming the
   counterexample, an abstract with the actual numbers, a centred captioned figure drawn in the shared style of
   `notes/figures/draw.py`, then 1. Introduction (definitions, the conjecture as a numbered display, and
   **Proposition 1.** in italics), 2. Proof of Proposition 1 (exact, by hand where possible, ending in a square),
   further sections as needed, Appendix A. Verification (a short tested script, the repository check, the object's
   data), Acknowledgements (the use of AI models) and References in AMS style taken from the publisher's record. The
   bold theorem label is the only bold that may open a paragraph. Plain sentences, every number recomputed, centred
   HTML tables, and math that GitHub renders (`\mathrm`, not `\operatorname`; `\qquad\qquad (1)`, not `\tag`).
   `validate` checks this.

Before finishing a task: `python -m nontheorems validate && python -m nontheorems tables && python -m nontheorems verify --ci`.
