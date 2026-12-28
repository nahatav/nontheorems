# 2. Triage

Keep a conjecture only if all three hold. Write the reason either way; a dropped conjecture with a reason is useful data.

1. It can fail. A single finite object, checkable by a computer, would refute it.
   Asymptotic or "for almost all" statements usually cannot be refuted this way; drop them or find a finite consequence.
   It must be a statement, not a request: "find an algorithm", "characterize" or "explain" items cannot be refuted.
2. It is lightly tested. The published evidence stops at small sizes, covers only special families, or is not stated at all.
   Prefer statements about large objects checked only on small ones, and statements produced by programs.
3. It is still open. Run the prior-work search before any computation:
   `python -m nontheorems priorwork "<distinctive phrase or formula>"`, then the manual checklist it prints.
   Search again with different wording: names of the objects, the authors, the sequence number, a formula.
   Search GitHub code and issues, not only papers: several groups publish refutations only in repositories.
   Search Zenodo too, and list the works that cite the source paper (OpenAlex,
   `https://api.openalex.org/works?filter=cites:<work id>`): many refutations now appear first as Zenodo preprints,
   which arXiv and Google Scholar searches miss.
   [Related work](../related-work.md) lists the projects to check, including the OEIS Open benchmark for OEIS conjectures
   and the public lists of AI-assisted results. Do this first; it takes minutes and has saved days.

## Read the statement precisely

Write the quantifiers explicitly. Note every reading the wording allows
(strict or weak inequality, connected or not, labelled or unlabelled, the range of n). A counterexample to a
misreading is worthless, and a counterexample to every reading is strong. Ask too what the authors meant: an object
that meets the words but not the intent (a degenerate case the paper clearly excludes) is not a refutation.

## Output

Keep or drop, the precise statement with its readings, and the prior-work record.
Start the record with `python -m nontheorems new <id> ...`.
