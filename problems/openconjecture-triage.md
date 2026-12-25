# Triage of the OpenConjecture dataset (25 December 2026)

OpenConjecture (Hugging Face `OpenConjecture/openconjecture`, read through the dataset viewer) holds 4,415 statements
extracted from arXiv papers since February 2026. Filtering to math.CO and math.NT, statements about finite objects, and
papers not already in `scans/index.csv` leaves 120; 75 of them are about graphs. The extracted text drops some symbols, so
each statement must be reread in the paper.

| Paper | Statement | Decision |
|---|---|---|
| 2603.27434, Conj. 6.4 | median eigenvalues under an average-degree bound | kept: [notes](arxiv-2603.27434-median.md) |
| 2606.17817, Conj. 4.1 | Haemers: Seidel energy at least 2n - 2 | dropped: proved for n <= 12 (2016) and described as settled in the paper |
| 2606.29199 | gamma <= (5/4) rho for bridgeless claw-free cubic graphs | dropped: not in the current version; its sharp family for gamma <= (3/2) rho + 1 already rules it out |
| 2603.26379 | lambda1^2 + lambda2^2 <= 4m/3 for K4-free graphs | dropped: a proof of the full Bollobás–Nikiforov conjecture, with a Lean formalization, was announced in 2026 (Coutinho, Liu, Spier, Tang, Zhang; cited as [3] in the paper) |
| 2606.10331 | composite n with phi(n+12) = phi(n)+12 and sigma(n+12) = sigma(n)+12 is p(p+8) for a prime quadruplet | dropped: the authors searched all n up to 10^12, beyond what is practical here |
| 2603.27242, Conj. 1 | E_{n,m} uniquely maximises eccentric connectivity (Zhang, Liu, Zhou 2014) | dropped: the paper itself refutes it at n = 7, m = 15 with PHOEG |
| 2604.00512 | lambda1 + lambda2 maximised by K(n,p,q), with (p,q) by n mod 7 | next: check the authors' computations, then all graphs n <= 10 |

Note. PHOEG (arXiv 2603.27242) holds every graph up to order 10 and its authors use it to test conjectures, so a
conjecture from that group, or one they discuss, has usually been checked through order 10 already.
