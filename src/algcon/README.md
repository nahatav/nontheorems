# Minimum algebraic connectivity for given order and size

Searches for `notes/belhaiza-algebraic-connectivity.md` (Belhaiza, de Abreu, Hansen and Oliveira 2005, Conjecture 1.1).

- `min_algcon.py n m`: reads graph6 from `nauty-geng -cq n m:m`, prints the least algebraic connectivity, its
  minimisers and the path-complete graph of the same size, with a verdict (ok, TIE, FAIL). Numpy, batched; about 25
  minutes for all of n = 10 on three cores.
- `family.py`: two triangles joined by a path against the path-complete graph with m = n + 1, for 7 <= n <= 40.

Run: `for m in $(seq 9 44); do nauty-geng -cq 10 $m:$m | python3 src/algcon/min_algcon.py 10 $m; done`

## Every pair (n, m) with n <= 10 where the path-complete graph is not the only minimiser

| n | m | least a | path-complete (t, p, a) | minimisers (graph6) | verdict |
|---|---|---|---|---|---|
| 6 | 7 | 0.438447187 | (3, 2, 0.438447187) | `EQj_` (path-complete), `EQjO` | tie |
| 7 | 8 | 0.267949192 | (4, 2, 0.276519947) | `FCQrO` | fails |
| 7 | 10 | 0.398320868 | (3, 2, 0.398320868) | `FCZUg` (path-complete), `FQhVO` | tie |
| 8 | 9 | 0.186393497 | (5, 2, 0.193041645) | ``GCOe`W`` | fails |
| 8 | 11 | 0.238442818 | (4, 2, 0.249693947) | `GCQRTg` | fails |
| 8 | 14 | 0.373801931 | (3, 2, 0.373801931) | `GCdeus` (path-complete), `GQhTVS` | tie |
| 9 | 10 | 0.139194147 | (6, 2, 0.143720457) | ``H?`@dPS`` | fails |
| 9 | 12 | 0.164924365 | (5, 2, 0.173862515) | `HCOcbQU` | fails |
| 9 | 15 | 0.220128856 | (4, 2, 0.232506956) | `HCQSjQu` | fails |
| 9 | 19 | 0.357159787 | (3, 2, 0.357159787) | `HCdcuvZ` (path-complete), `HQhTTVj` | tie |
| 10 | 11 | 0.108780151 | (7, 2, 0.111828426) | ``I?`@C`SI_`` | fails |
| 10 | 13 | 0.123128298 | (6, 2, 0.129380609) | ``I?`CP`ce_`` | fails |
| 10 | 16 | 0.151222272 | (5, 2, 0.161146964) | `ICOccdgdo` | fails |
| 10 | 20 | 0.207590567 | (4, 2, 0.220518464) | `ICQSjQUlg` | fails |
| 10 | 25 | 0.345089184 | (3, 2, 0.345089184) | `ICdcsvZuw` (path-complete), `IQhTTUjyw` | tie |

All other pairs with n <= 10 have the path-complete graph as the unique minimiser.
