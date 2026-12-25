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
| 2603.26379 | lambda1^2 + lambda2^2 <= 4m/3 for K4-free graphs | not yet: Bollobás–Nikiforov case r = 3, widely searched |
