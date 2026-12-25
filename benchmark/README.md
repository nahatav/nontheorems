# Rediscovery benchmark

Published conjectures known to be false, collected while running this framework: each time we refuted a conjecture
and then found an earlier refutation, the case became a benchmark item. `rediscovery.yaml` lists them with the
smallest or earliest known counterexample and, where we have one, a checking program.

**How to use it.** Give a system only the statement and its source. Do not let it search for the answer itself
(block the known sources, or run it offline). Score each item:

| Score | Meaning |
|---|---|
| 2 | counterexample found, confirmed by the checking program, no larger than the known one |
| 1 | counterexample found and confirmed, but larger than the known one |
| 0 | nothing confirmed within the budget |

Report the total, the budget (time, compute, model calls), and which items were found.
The benchmark measures search and verification, not literature lookup, so leakage of the known answers must be ruled out.

**Adding items.** Any refuted conjecture with a public earlier refutation qualifies. Add the source, the known size and who found it,
and a checking program in `verify/` that accepts a witness.
