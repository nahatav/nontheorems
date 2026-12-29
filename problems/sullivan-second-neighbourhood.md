# Sullivan's second neighbourhood conjecture

## Statement

B. D. Sullivan, survey on the Caccetta–Häggkvist conjecture, 2006; Conjecture 6.1 in arXiv 2603.29626. Every oriented graph has a vertex v with |N⁺⁺(v)| ≥ |N⁻(v)|, where N⁺⁺(v) is the set of vertices at out-distance
exactly 2 from v and N⁻(v) is the in-neighbourhood of v.

## What is known

True for tournaments, planar oriented graphs, some oriented split graphs and almost all oriented graphs
(Ai and Gerke, arXiv 2306.03493), and for several other classes (Li and Sheng). Seymour's version has been checked for
all oriented graphs on at most seven vertices (Halkiewicz, arXiv 2601.21563) and holds whenever the minimum out-degree is
at most 6, but no small-order computation of Sullivan's version was found. Checked 28 December 2026: Seymour's version
has since been proved (OpenAI, 2026; Bourneuf, Charbit, Coulomb and Thomassé, arXiv 2611.32872). Sullivan's version,
which compares with the in-neighbourhood, does not follow from it directly, and we found no proof of it.

## What we checked

`src/sullivan/sullivan.c` reads every oriented graph from `nauty-geng | nauty-directg -o` and looks for a
graph with no Sullivan vertex. `src/sullivan/check_small.py` is a separate brute force over all labelled orientations.
Control: the strict version |N⁺⁺(v)| > |N⁻(v)| is false (the directed triangle), and the program finds 6, 23, 121 and
1,063 such graphs on 3 to 6 vertices.

| n | oriented graphs | without a Sullivan vertex |
|---|---|---|
| 3–5 | 7, 42, 582 (Python brute force over labelled graphs agrees) | 0 |
| 6 | 21,480 | 0 |
| 7 | 2,142,288 | 0 |
| 8 | 575,016,219 | 0 |

Counts agree with OEIS A001174. So the conjecture holds for every oriented graph on at most 8 vertices (25 December 2026).
