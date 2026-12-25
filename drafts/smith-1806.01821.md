# Email draft: J. P. Smith, arXiv 1806.01821 Conjecture 5.2 (not sent)

**To:** [Jason P. Smith; confirm current address]
**Subject:** Conjecture 5.2 in "The poset of graphs ordered by induced containment"

Dear Dr Smith,

I have been looking at Conjecture 5.2 of your paper *The poset of graphs ordered by induced containment* (JCTA 2019,
arXiv 1806.01821), that all intervals of the poset of graphs and of the poset of connected graphs are unimodal. A computer
search suggests both parts fail, and the connected case seems to be new.

- **Connected graphs.** Let G be the 6-cycle a1 b1 a2 b2 a3 b3 with one more vertex joined to a1, a2 and a3 (graph6 FEhf?).
  Its connected induced subgraphs, up to isomorphism, number 1, 1, 1, 3, 2, 3, 1 by order, so [K1, G] in the connected
  poset is not unimodal. No graph on 6 or fewer vertices gives a non-unimodal interval.
- **All graphs.** For G = G?zVf_ the induced subgraphs number 1, 2, 3, 6, 5, 6, 2, 1 by order, and 8 vertices is the
  smallest order where this happens. For all graphs, a much larger counterexample already follows from earlier work on
  the Pouzet–Rosenberg question (Stanton; the graph K8 + K8 + K4 + K4 noted in Vatter's survey).

I also checked Conjectures 4.16 and 4.17 and found no counterexample: 4.16 holds for x + y <= 9, and 4.17 for n <= 8.

The rank counts were found with nauty and recounted with independent code. The two examples were also checked in Lean.
I would be happy to send the code and data.

Best regards,
[Your name]
