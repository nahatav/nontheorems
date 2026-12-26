# Title: the claim in plain words

One or two sentences that state the result with its numbers, citing the source as [1], before any section starts.

## Statement

The conjecture with its number, citing [1], then the statement, with every symbol defined.

```math
the inequality or claim
```

## Counterexample

<p align="center">
  <img src="figures/NAME.png" width="420" alt="What the figure shows">
  <br>
  <sub>Figure 1. What the figure shows.</sub>
</p>

Claim 1. The object, named in plain words, and the values that break the statement, in one displayed line:

```math
\text{left-hand side} \approx 43.52 \;>\; 42 = \text{right-hand side}.
```

So it breaks the statement. Any further exact values in a sentence.

## Further examples

Other failures, families, and the smallest case. A table, when one is needed, is centred HTML with its caption above
and numbers right-aligned:

<p align="center"><sub>Table 1. What the table lists.</sub></p>

<table align="center">
  <tr><th>n</th><th>value</th></tr>
  <tr><td align="right">6</td><td align="right">8.74</td></tr>
</table>

## Remarks

What the statement may have meant, why the proof fails, and what remains open.

## How to check

A short script that needs only Python (and numpy or networkx), builds the object and prints both sides. Test it
before committing.

```python
print("both sides")
```

Then what the repository's check computes and why it is exact:

```
git clone https://github.com/nahatav/nontheorems && cd nontheorems && pip install -r requirements.txt
python verify/check_NAME.py
```

<details><summary>Edge list and graph6</summary>

The object as data.
</details>

Not yet reviewed.

## References

1. Authors, *Title*, journal or arXiv, with a link.
