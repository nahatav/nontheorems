# Email draft: Written on the Wall II, conjecture 425e (not sent)

**To:** [maintainer of Written on the Wall II / Graffiti.pc; confirm the current address on the WOWII page]
**Subject:** A counterexample to WOWII conjecture 425e

Dear [name],

I believe conjecture 425e of Written on the Wall II (8 December 2010, listed as open), that every connected graph G on
n > 3 vertices satisfies i(G) <= 4|T_min(G)| + |E(G[D])|, with D the set of neighbour dominators, is false.

Take the complete tripartite graph K_{m,m,m} and attach one pendant vertex to a vertex x. The pendant vertex is the only
vertex in no triangle, so |T_min| = 1. The only neighbour dominator is x, so G[D] has no edges, and the bound is 4. A short
case check gives i(G) = m, so the inequality fails for every m >= 5, by an unbounded amount.

The smallest counterexamples have 12 vertices. One is graph6 K_??ww[XJNNd, with i = 5 against a bound of 4. That no graph on
11 or fewer vertices works was checked by computer (a SAT encoding, cross-checked against brute force for small orders). The
12-vertex example has also been checked in the Lean proof assistant.

I read |T_min(G)| as the number of vertices in the fewest triangles. If it means the smallest triangle count instead, the
bound becomes 0 and the statement fails as well.

I would be glad to send the graphs and the checking code. [Optionally: link to a public write-up.]

Best regards,
[Your name]
