# Scans

`index.csv` lists every statement the scanner has harvested from arXiv full texts: the arXiv id, the statement's label,
its triage score and whether the paper itself settles it. The full scan files quote the papers, so they are kept out of
the repository; regenerate them with

```bash
python -m nontheorems scan --ids <arXiv ids> --out research/scans/picked.jsonl
python -m nontheorems index research/scans/*.jsonl          # rebuild index.csv
```
