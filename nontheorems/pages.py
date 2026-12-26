"""Check that the Markdown pages follow the house format (run by `python -m nontheorems validate`).

problems/*.md use these sections, in this order, each only if it has content:
    Statement, What is known, What we checked, Result
notes/*.md (reader pages) use, in this order:
    Statement, Counterexample, Further examples, Remarks, How to check
and show a figure of the counterexample. A reader page may instead be laid out as a short paper: numbered sections
("1. The conjecture", ...), then appendices ("Appendix A. ..."), Acknowledgements, References and How to cite this note; there a bold theorem label such as
"**Proposition 1.**" may open a paragraph. Pages that collect many separate conjectures (COLLECTIONS) keep one section
per conjecture. Everywhere: no bold label opening a paragraph or list item, and no TeX macros GitHub cannot render."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEM_SECTIONS = ["Statement", "What is known", "What we checked", "Result"]
NOTE_SECTIONS = ["Statement", "Counterexample", "Further examples", "Remarks", "How to check", "References"]
COLLECTIONS = {"aim-problem-lists", "arxiv-scan", "december-2026", "oeis-conjectures", "recent-papers", "tree-ordering",
               "wowii-leftovers", "wowii-leftovers-2", "erdos-falsifiable", "real-roots", "spectral-sum-bounds",
               "arxiv-2506.07264-square-energy", "erdos-699", "oeis-new-2026-12", "openconjecture-triage",
               "wowii-rediscovered"}
BAD_TEX = re.compile(r"\\(operatorname|DeclareMathOperator|newcommand)")
THEOREM = re.compile(r"^\*\*(Theorem|Proposition|Lemma|Corollary|Conjecture|Definition|Example|Remark) \d+\.\*\*")
LEAD = re.compile(r"^(\s*(?:[-*]|\d+\.)\s+|>\s*)?\*\*[^*\n]+\*\*")

def _body_lines(text):
    fence = False
    for n, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"): fence = not fence; continue
        if not fence: yield n, line

def _sections(text):
    return [line[3:].strip() for _, line in _body_lines(text) if line.startswith("## ")]

def _order(found, allowed):
    idx = [allowed.index(s) for s in found if s in allowed]
    return [s for s in found if s not in allowed], idx == sorted(idx) and len(idx) == len(set(idx))

def _paper_ok(found):
    """Numbered sections 1, 2, ... in order, then appendices, Acknowledgements, References, How to cite this note."""
    k = 0; stage = 0
    for s in found:
        m = re.match(r"(\d+)\. ", s)
        if m and stage == 0 and int(m.group(1)) == k + 1: k += 1
        elif s.startswith("Appendix") and stage <= 1: stage = 1
        elif s == "Acknowledgements" and stage <= 1: stage = 2
        elif s == "References" and stage <= 2: stage = 3
        elif s == "How to cite this note" and stage <= 3: stage = 4
        else: return False
    return k >= 1

def check(root=ROOT):
    errors = []
    for path in sorted((root / "problems").glob("*.md")) + sorted((root / "notes").glob("*.md")):
        rel = path.relative_to(root).as_posix(); text = path.read_text(encoding="utf8")
        for n, line in _body_lines(text):
            if BAD_TEX.search(line): errors.append(f"{rel}:{n}: TeX macro GitHub cannot render")
            if LEAD.match(line) and not line.lstrip().startswith("|") and not THEOREM.match(line):
                errors.append(f"{rel}:{n}: bold lead-in")
        if path.name == "README.md" or path.stem in COLLECTIONS: continue
        if path.parent.name == "notes" and _sections(text)[:1] and _sections(text)[0].startswith("1. "):
            if not _paper_ok(_sections(text)): errors.append(f"{rel}: paper layout wants 1., 2., ..., Appendix, References")
            if "<img" not in text: errors.append(f"{rel}: no figure")
            continue
        allowed = NOTE_SECTIONS if path.parent.name == "notes" else PROBLEM_SECTIONS
        extra, ordered = _order(_sections(text), allowed)
        if extra: errors.append(f"{rel}: sections not in the standard set: {', '.join(extra)}")
        if not ordered: errors.append(f"{rel}: sections out of order (want {', '.join(allowed)})")
        if path.parent.name == "notes" and "<img" not in text: errors.append(f"{rel}: no figure")
    return errors
