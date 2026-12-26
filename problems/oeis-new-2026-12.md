# New OEIS entries with conjectures (December 2026, keyword:new)

40 entries mention a conjecture (`research/data/oeis-new/entries.json`; the search stops paging after about 30 results per query).
Triage: most are asymptotic, about infinitely many terms, or already heavily verified (A403632 to 10^14, A403639 to 10^4).
Checked so far:

| Entry | Conjecture | Result |
|---|---|---|
| A403966 | a(n) squarefree for n ≥ 7 | **false**: 1709² divides a(1589) (see oeis-conjectures.md) |
| A403965 | a(n) squarefree for n ≥ 1 | no counterexample, primes p ≤ 65,500 |
| A403235 | no prime power p^e (e ≥ 2, p ≠ 5) is a term | holds for all 555 prime powers ≤ 10^7; the checker reproduces all 62 listed terms (`src/oeis/a403235.cpp`) |
| A403651 | #{n : a(n) ≤ 12·2^m − 1} = 9·2^m − F(m), checked by the entry for m ≤ 23 | holds for m ≤ 29 (4.8·10^9 terms; `src/oeis/a403651.cpp`, which uses that the forbidden value always exceeds the new term; `verify/check_a403651.py` runs the entry's unsimplified rule and agrees for m ≤ 16) |
| A402918 | closed form for the 90° spirolateral areas | holds for n ≤ 600 (k ≤ 800), matching all listed data (`src/oeis/a402918.py`) |

| A400093 | a(n+1) > a(n) for n ≥ 15 (entry: checked to 20,000) | holds for n ≤ 100,000, and a(n) > n for 8 ≤ n ≤ 100,000 (exact integers; `src/oeis/a400093.py`) |

Open leads: A403522 (Grundy
values, a(2n+1) = 1, data to n = 20).
