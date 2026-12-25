# New OEIS entries with conjectures (December 2026, keyword:new)

40 entries mention a conjecture (`data/oeis-new/entries.json`; the search stops paging after about 30 results per query).
Triage: most are asymptotic, about infinitely many terms, or already heavily verified (A403632 to 10^14, A403639 to 10^4).
Checked so far:

| Entry | Conjecture | Result |
|---|---|---|
| A403966 | a(n) squarefree for n ≥ 7 | **false**: 1709² divides a(1589) (see oeis-conjectures.md) |
| A403965 | a(n) squarefree for n ≥ 1 | no counterexample, primes p ≤ 65,500 |
| A403235 | no prime power p^e (e ≥ 2, p ≠ 5) is a term | holds for every prime power ≤ 10^6 (10^7 running); the checker reproduces all 62 listed terms (`src/oeis/a403235.cpp`) |
| A402918 | closed form for the 90° spirolateral areas | holds for n ≤ 45, matching all listed data (n ≤ 600 running; `src/oeis/a402918.py`) |

Open leads: A403651 (a counting formula checked for m ≤ 23), A400093 (monotone from n = 15, checked to 20,000), A403522 (Grundy
values, a(2n+1) = 1, data to n = 20).
