# Email draft: P. Wocjan and C. Elphick, arXiv 1709.04009 (not sent)

**To:** [Pawel Wocjan, Clive Elphick; confirm current addresses]
**Subject:** Smallest counterexample to the (-1, 0) eigenvalue conjecture

Dear Professors Wocjan and Elphick,

Your note arXiv 1709.04009 conjectured that a graph on n vertices has at most (n - 1)/2 adjacency eigenvalues in (-1, 0),
and that n^-(G) + n^-(complement of G) <= 3(n - 1)/2, before you withdrew both after finding a 31-vertex counterexample.
In case it is of interest:

- The smallest counterexample has 12 vertices: graph6 KCOapYS^Txzr has 6 eigenvalues in (-1, 0), against a bound of 5.5,
  and negative-eigenvalue counts summing to 17, against 16.5. A computer search found nothing smaller. The eigenvalue counts
  are certified exactly by matrix inertia (Sylvester's law) in rational arithmetic.
- The constant 1/2 cannot be replaced by any constant below 1: for every epsilon > 0 there are graphs with at least
  (1 - epsilon)n eigenvalues in (-1, 0). The same construction rules out any constant below 2 in the second bound.

I would be glad to send the construction and code.

Best regards,
[Your name]
