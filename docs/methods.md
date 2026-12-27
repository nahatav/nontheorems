# Methods

How a conjecture moves through the project, from collection to a confirmed result.

| Stage | What happens | Output |
|:--|:--|:--|
| Collect | Harvest conjectures from arXiv full texts, new OEIS entries and problem lists, including finite claims stated in passing | A ranked reading list |
| Triage | Search papers, code and other refutation projects before any computing; keep a target if one finite object could refute it and the published checks stop early | Targets, with a dated prior-work record |
| Prove | Write out a proof and find the first step that cannot be justified; ask which objects break it | The shape of a counterexample, often a growing family |
| Estimate | Treat each case as a trial with a small chance of failure and add up the chances | How far to search, or a reason to stop and prove instead |
| Search | Exhaustive generation with nauty, SAT, integer programming, exact game and dynamic-programming solvers, algebraic families, annealing | A candidate, or a range with no counterexample |
| Verify | Rebuild the object with separate code in exact arithmetic, reread the original wording, search the literature again; before outreach, recheck from a fresh clone with new code; for finite claims, a Lean certificate; for "smallest", a certificate that nothing smaller exists | A checked candidate |
| Record | Every target ends as refuted, proved, open with its checked range, or already known; results get a generated certificate page | A registry entry |

The stages feed each other. A failed search shows which properties always hold in small cases, and the proof is tried
again with them. A negative result means only what its tool allows: exhaustive generation and SAT clear every object up to
a size, a construction clears only its family, and annealing proves nothing. New search code is first tested on cases with
known answers. Prior work comes first because several groups now settle fresh conjectures within days of posting.

## Using the framework

The method is written as [playbooks](playbooks/README.md) that a person or an AI agent can follow ([agent instructions](../AGENTS.md)).
The Python package handles the bookkeeping and the common searches:

```bash
pip install -e .                                   # or the Docker image / dev container
python -m nontheorems scan --category math.CO --max 200 --out research/scans/co.jsonl   # harvest conjectures from full texts
python -m nontheorems rank research/scans/co.jsonl           # reading list by triage score
python -m nontheorems priorwork "<phrase>"          # arXiv, OEIS, GitHub code and issues
python -m nontheorems graphcheck "gamma <= n/2" --orders 3-10 --connected   # every graph in range
python -m nontheorems graphcheck "..." --optimise 30 --connected           # optimise the violation beyond that
python -m nontheorems new <id> --title "..." --ref <source> --statement "..."
python -m nontheorems validate | verify --ci | tables
lean verify/lean/Nontheorems/Wowii425e.lean                # a Lean certificate (core library only)
```

The project page is at [nahatav.github.io/nontheorems](https://nahatav.github.io/nontheorems/). To add a conjecture, a
counterexample or a tool, see [CONTRIBUTING.md](../.github/CONTRIBUTING.md). [Related work](related-work.md) covers the
projects we learned from and others doing similar work.

## Scope

The framework finds and checks candidates; it does not replace expert review, and a misread statement would defeat
every computer check. "No earlier source" means that our searches, dated in each entry, found none. The framework does
not depend on a particular AI model.
