# Email or issue draft: AutoGraphForge (arXiv 2609.03478) (not sent)

**To:** [AutoGraphForge authors, or an issue on JanPastorek/AutoGraphForge; check that repository's contribution rules first]
**Subject:** Counterexamples to surviving AutoGraphForge conjectures

Dear AutoGraphForge authors,

Working through the survivors listed with arXiv 2609.03478, I found explicit counterexamples to [158] statements that I could
not find refuted elsewhere (I checked your refuted lists and several public refutation repositories). Each comes with a
stored graph and certified values. Most fail for one of three reasons, which might be useful as filters for the generator:

1. Expanders: bounds of a linear-size invariant (zero forcing, domination, clique cover) by diameter, radius or burning
   number fail on random regular graphs.
2. Degree-sequence invariants (Slater number, residue) stay near n/d on d-regular graphs, while domination-type invariants
   exceed them by a factor of order log d.
3. Constants fitted on small graphs fail on larger ones.

I can send the list as [a CSV / a pull request] with graph6 or sparse6 witnesses and the checking code.

Best regards,
[Your name]
