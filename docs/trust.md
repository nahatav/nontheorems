# How far to trust these results

Every result here was found with the help of AI models and checked by computer. None has been peer reviewed. This
page says what the checks cover, what they cannot rule out, and how mistakes are corrected. The labels on the
[project page](https://nahatav.github.io/nontheorems/#results) and the status line at the top of each
[note](../notes/README.md) refer to it.

## What is checked

Every counterexample is confirmed by a checking program that shares no code with the search that found it, and the
registry records the output each check must print ([verify it yourself](verify.md)). Where values are close, they are
compared in exact arithmetic or with certified intervals rather than floating point. Each result on the project page
carries a tag saying what it rests on:

- Lean: a proof checked by the kernel of the Lean proof assistant, using only its core library.
- Hand proof: a proof in the note that a reader can follow with pen and paper.
- Computation: a computer proof or search, in exact arithmetic or certified intervals, rechecked by separate code. A
  reader can rerun it but not check it by hand.
- Solver: part of the claim, usually that no smaller example exists or that a range was searched completely, rests
  on a SAT or integer-programming solver whose answers were not independently certified. The status line of the note
  says which part.

## What can still be wrong

The code was written with the help of AI models, and it can be wrong. Two programs written separately can still share
a mistake, most often a misreading of the conjecture or of one of its definitions. Each note states the reading it
uses, and where a statement has two readings we check both, but a specialist may see a third.

Claims that nothing smaller exists, or that a conjecture holds up to some size, are only as good as the search
behind them. They depend on the enumeration being complete and, where a solver is used, on the solver being right.

A search for earlier work can miss it. Before calling a result new we search arXiv, Zenodo, DataCite, GitHub code and
issues, the works citing the source, hexagonmath, the Palomar registry, lean4human, and the pages of other automated
projects such as AI Village. Refutations now often appear first in preprints, repositories and automated projects,
sometimes only days before ours, and most of the conjectures we found false turned out to have been refuted by others
first. "We found no earlier publication" means only that these searches found none, on the date given.

None of the results has been peer reviewed. The review column on the project page shows what the authors of each
statement have said: Confirmed, Acknowledged, Pending (written to, no answer yet) or Not contacted.

The conjectures were chosen because they looked vulnerable, so the share that failed says nothing about the
literature as a whole.

## How mistakes are corrected

When earlier work turns up, the result is credited to its authors in every place it appears, marked "Refuted first by
others" on the project page, and moved to the results found first by others in [RESULTS.md](../RESULTS.md). The
[corrections list](corrections.md) records each of these changes with its date and who pointed it out. If you find a
mistake or earlier work, please [open an issue](https://github.com/nahatav/nontheorems/issues).
