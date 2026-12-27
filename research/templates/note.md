<h1 align="center">A title that names the counterexample and the conjecture</h1>

*Abstract.* Three to five sentences. Who stated what, citing [1]; the counterexample with its actual numbers (for
example, "the sum is 4 − √41/2 ≈ 0.7984, while the bound is 13/4 − √6 ≈ 0.8005"); how the proof goes in a few
words; and what else is shown (smallest case, a family, a search).

<p align="center">
  <img src="figures/NAME.png" width="420" alt="What the figure shows">
  <br>
  <sub>Figure 1. The graph <i>G</i>: what the figure shows. Variables in captions are italic HTML, not math.</sub>
</p>

## 1. Introduction

Define every term before it is used, then state the conjecture as published, citing [1] with its number, as a
numbered display:

```math
\text{left-hand side} \;\le\; \text{right-hand side}. \qquad\qquad (1)
```

Displays are numbered by hand with `\qquad\qquad (1)`, since GitHub cannot render `\tag`.

**Proposition 1.** *The statement of the result in italics, with math kept outside the italic runs:* $`G`$ *violates
(1).*

## 2. Proof of Proposition 1

An exact proof that a reader can check by hand where possible: factored characteristic polynomials, sign changes,
case analysis. When the proof is a computation, say what is computed, in what arithmetic, and by how many
independent programs. End with $`\blacksquare`$, and give decimal values, if useful, after the proof.

## 3. Further counterexamples

Families, the smallest case, and what a search covered. A table, when one is needed, is centred HTML with its caption
above and numbers right-aligned:

<p align="center"><sub>Table 1. What the table lists.</sub></p>

<table align="center">
  <tr><th><i>n</i></th><th>value</th></tr>
  <tr><td align="right">6</td><td align="right">8.74</td></tr>
</table>

## 4. Discussion

What the statement may have meant, why the published proof fails, and what remains open. Facts only.

## Appendix A. Verification

A short script that needs only Python (and numpy or networkx), builds the object and prints both sides. Test it
before committing.

```python
print("both sides")
```

Then the repository's exact check:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_NAME.py
```

<details><summary>Edge list and graph6</summary>

The object in a form that can be pasted into other software.
</details>

## Acknowledgements

The searches and checks behind this note were carried out with the help of AI models. Every value was recomputed with
independent exact code, and the proof above uses only arithmetic that can be checked by hand.

## References

1. A. Author and B. Author, *Title in italics*, Abbrev. Journal **vol** (year), no. issue, pages,
   [doi:...](https://doi.org/...).

<br>

<p align="center">If this note is useful to you, please ⭐ star <a href="https://github.com/nahatav/nontheorems">the nontheorems repository</a> on GitHub. It helps the project reach more readers.</p>
