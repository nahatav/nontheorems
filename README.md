<div align="center">

# An Open Search for Counterexamples with AI

[**Paper**](https://nahatav.github.io/nontheorems/paper/) &nbsp;|&nbsp;
[**Results**](https://nahatav.github.io/nontheorems/#results) &nbsp;|&nbsp;
[**Dataset**](https://huggingface.co/datasets/vnahata/open-search-counterexamples)

</div>

This project is an open framework for testing published conjectures beyond the small cases where they were checked. An AI model reads a conjecture and attempts a proof. The step where the proof fails tells an exact computer search what to look for.

Each result has a short [note](notes/README.md) with a script that rechecks it. The results are computer-checked
and not yet peer reviewed. Results that others published first are credited to them, as recorded in the
[corrections list](docs/corrections.md).

## Getting started

```bash
git clone https://github.com/nahatav/nontheorems && cd nontheorems
pip install -r requirements.txt
python -m nontheorems verify --ci     # rerun every fast check, a few minutes
```

## Repository structure

```
notes/       one short paper per result
problems/    the search record for each conjecture, including searches that found nothing
registry/    one entry per conjecture: source, status, range checked, prior work
verify/      independent checks for every result, and the Lean proofs
src/         the search programs
paper/       the paper and its LaTeX source
docs/        methods, playbooks and related work
```

## Citation

```bibtex
@misc{nahata2026search,
  title  = {An Open Search for Counterexamples with AI},
  author = {Nahata, Valmik},
  year   = {2026},
  url    = {https://nahatav.github.io/nontheorems/paper/}
}
```

Please also cite the original source of each conjecture. If you know of earlier work on any result,
[open an issue](https://github.com/nahatav/nontheorems/issues).

## License

Code: [Apache-2.0](LICENSE). Text, figures and data: [CC BY 4.0](LICENSE-docs).
