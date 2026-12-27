"""Check that the Markdown pages follow the house format (run by `python -m nontheorems validate`).

problems/*.md use these sections, in this order, each only if it has content:
    Statement, What is known, What we checked, Result
notes/*.md (reader pages) are laid out as short papers (research/templates/note.md): a centred title, an abstract, a figure,
numbered sections ("1. Introduction", ...), then appendices ("Appendix A. Verification", ...), Acknowledgements and
References. A bold theorem label such as "**Proposition 1.**" may open a paragraph there. Pages that collect many separate conjectures (COLLECTIONS) keep one section
per conjecture. Everywhere: no bold label opening a paragraph or list item, and no TeX macros GitHub cannot render."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEM_SECTIONS = ["Statement", "What is known", "What we checked", "Result"]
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
    """Numbered sections 1, 2, ... in order, then appendices, Acknowledgements, References."""
    k = 0; stage = 0
    for s in found:
        m = re.match(r"(\d+)\. ", s)
        if m and stage == 0 and int(m.group(1)) == k + 1: k += 1
        elif s.startswith("Appendix") and stage <= 1: stage = 1
        elif s == "Acknowledgements" and stage <= 1: stage = 2
        elif s == "References" and stage <= 2: stage = 3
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
        if path.parent.name == "notes":
            if not _paper_ok(_sections(text)):
                errors.append(f"{rel}: want sections 1., 2., ..., then Appendix ..., Acknowledgements, References")
            if not text.startswith('<h1 align="center">'): errors.append(f"{rel}: want a centred <h1> title")
            if "*Abstract.*" not in text: errors.append(f"{rel}: no abstract")
            if "please ⭐ star" not in text: errors.append(f"{rel}: no closing line asking readers to star the repository")
            if "<img" not in text: errors.append(f"{rel}: no figure")
            if "**Proposition 1.**" not in text and "**Theorem 1.**" not in text:
                errors.append(f"{rel}: no numbered main result")
            continue
        extra, ordered = _order(_sections(text), PROBLEM_SECTIONS)
        if extra: errors.append(f"{rel}: sections not in the standard set: {', '.join(extra)}")
        if not ordered: errors.append(f"{rel}: sections out of order (want {', '.join(PROBLEM_SECTIONS)})")
    return errors
