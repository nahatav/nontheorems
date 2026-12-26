# 1. Collect

## Goal

A list of precise statements that someone has called a conjecture, each with a source you can cite.

## Where to look
- arXiv listings and full texts: search for "conjecture", "we conjecture", "it would be interesting", "question", "open problem".
  Abstracts find only a fraction; most conjectures sit in the last section of a paper.
- Problem collections: curated lists, conference problem sessions, open-problem gardens, Erdős problems.
- Sequence databases: entries whose comments or formulas say "conjecture", "empirical", "apparently".
- Automated conjecture generators: their outputs are numerous and often lightly tested.
- New sequence entries (the OEIS "new" keyword): conjectures there are days old and checked only as far as the listed terms.
- Finite claims made in passing: remarks such as "the only exceptions are", "we checked up to", or "it seems that" next to
  a conjecture. They are often weaker-tested than the conjecture itself and refutable by one computation.
- Older lists that were checked only on small cases: past the authors' own bound a search is cheap and often untried.
- Conjecture datasets built by others: OpenConjecture (thousands of statements extracted from arXiv since February 2026),
  OpenFrontiers, the OEIS conjectures formalised for OEIS Open, and survivor lists from large campaigns (for example the
  statements in arXiv 2611.03879 that resisted annealing, a prover and language models). Filter for statements we have
  not scanned and whose evidence stops at small sizes.

`python -m nontheorems scan` harvests labelled statements from arXiv full texts and `rank` orders them. The full scan output
quotes the papers, so keep it local; `python -m nontheorems index` writes the short public index (`research/scans/index.csv`).

## For each statement record

The exact wording (copy it, do not paraphrase yet), where it appears
(paper, version, theorem or conjecture number), the date, and what the authors say they checked.

## Remove what is already covered

: statements in public trackers marked solved, formalised and resolved,
or answered in later versions of the same paper. Fresh conjectures are now often settled within days by other projects
that search systematically, some of them AI-driven; check their repositories before spending compute (see triage).

## Output

Candidates with sources, ready for triage.
