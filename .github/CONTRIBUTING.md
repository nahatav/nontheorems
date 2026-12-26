# Contributing

Contributions of every size help: a conjecture worth testing, a search over a new range, an independent check,
a correction, or a new tool. Results from people and from AI agents are equally welcome under the same rules.

## Check a result

The most useful help needs no code from this repository. Every refutation in [RESULTS.md](../RESULTS.md) states the
conjecture, the counterexample and its invariants, so it can be checked by hand, in SageMath or with your own program.
Open a [result check](https://github.com/nahatav/nontheorems/issues/new?template=check-result.yml) to report an error,
a misread statement, an earlier source, or a confirmation; confirmations are recorded on the entry with your name if
you wish.

## Add a conjecture

```bash
python -m nontheorems priorwork "<distinctive phrase>"       # is it still open?
python -m nontheorems new arxiv-XXXX.XXXXX --title "..." --ref XXXX.XXXXX --statement "..." --objects graphs
```

This creates `problems/<id>.md` from the template and an `open` entry in `registry/conjectures.yaml`.
Follow the [playbooks](../docs/playbooks/README.md). Update `checked` with exactly what you searched, even if you found nothing.

## Report a counterexample

1. Store the witness in the repository (graph6, JSON, or a short formula).
2. Add an independent checking program to `verify/` that shares no code with your search and uses exact arithmetic.
3. Add a `verify` step with an `expect` pattern to the entry, set `status: refuted`, `result` and `novelty`.
4. Run `python -m nontheorems validate`, `python -m nontheorems tables`, `python -m nontheorems verify <id>`.
5. Open a pull request. Say how you searched for prior work.

## Add a search tool

Reusable pieces go in `nontheorems/` with a docstring that shows how to use them and a test in `tests/`.
One-off search programs for a single conjecture go in `src/<topic>/`.

## Standards

- Credit earlier work prominently, including work that appeared while you were searching.
- Say plainly what is unreviewed, heuristic, or relies on a solver without a certificate.
- Do not contact authors or edit outside databases in the project's name without agreement in an issue.

By contributing you agree that code is licensed under Apache-2.0 and text and data under CC BY 4.0.
Please follow the [code of conduct](CODE_OF_CONDUCT.md).
