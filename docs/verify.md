# Verify it yourself

You do not have to trust any result here. Every refutation in the registry has a checking program that shares no code
with the search that found it, and the registry says what output each check must print.

```bash
git clone <this repository> && cd nontheorems
pip install -r requirements.txt            # or: docker build -f .devcontainer/Dockerfile -t nontheorems . && docker run --rm -it nontheorems bash
python -m nontheorems verify --ci          # the fast checks, about a minute
python -m nontheorems verify               # everything, including checks that need compiled programs or long runs
python -m nontheorems verify oeis-A403966  # one entry
```

Each step prints PASS or FAIL with a reason (exit status, missing expected output, or time-out). `--json verdicts.json`
saves the verdicts. Continuous integration runs the fast checks on every change, so the results stay reproducible
as the code evolves.

What the checks do not cover: claims that no smaller counterexample exists often rely on a SAT solver or an exhaustive
search too slow for CI. Those are described in each problem file, with the commands that reproduce them.
