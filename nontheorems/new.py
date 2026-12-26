"""Start work on a conjecture: create problems/<id>.md from the template and add a registry entry."""
from pathlib import Path
from .registry import ROOT, REGISTRY

def scaffold(cid, title, kind, ref, statement, objects):
    note = ROOT / "problems" / f"{cid}.md"
    if note.exists():
        raise SystemExit(f"{note} already exists")
    tmpl = (ROOT / "research" / "templates" / "problem.md").read_text(encoding="utf8")
    note.write_text(tmpl.replace("{{title}}", title).replace("{{kind}}", kind).replace("{{ref}}", ref)
                    .replace("{{statement}}", statement), encoding="utf8", newline="\n")
    q = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    entry = (f"\n- id: {cid}\n  title: {q(title)}\n  source: {{kind: {kind}, ref: {q(ref)}}}\n  statement: {q(statement)}\n"
             f"  objects: {objects}\n  status: open\n  checked: \"nothing yet\"\n  notes: problems/{cid}.md\n")
    with open(REGISTRY, "a", encoding="utf8", newline="\n") as f:
        f.write(entry)
    return note
