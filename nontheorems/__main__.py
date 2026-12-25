"""Command line: python -m nontheorems <command> ...

  validate                 check registry/conjectures.yaml against the schema and that every file it names exists
  verify [ID ...]          run the verify steps (all, or of the given entries); --ci runs only the fast ones; --json FILE saves verdicts
  tables [--check]         rebuild the README results table and docs/REGISTRY.md; --check fails if they are out of date
  new ID --title ... --kind arxiv --ref 1806.01821 --statement ... --objects graphs
                           start a problem file and a registry entry
  priorwork "QUERY"        search arXiv, OEIS and GitHub for earlier work, and print the manual checklist
  stats                    counts by status and novelty"""
import argparse, sys
from . import registry, verify as V, tables as T

def main(argv=None):
    ap = argparse.ArgumentParser(prog="nontheorems", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    v = sub.add_parser("verify"); v.add_argument("ids", nargs="*"); v.add_argument("--ci", action="store_true"); v.add_argument("--json")
    t = sub.add_parser("tables"); t.add_argument("--check", action="store_true")
    n = sub.add_parser("new"); n.add_argument("id"); n.add_argument("--title", required=True); n.add_argument("--kind", default="arxiv")
    n.add_argument("--ref", required=True); n.add_argument("--statement", required=True); n.add_argument("--objects", default="graphs")
    p = sub.add_parser("priorwork"); p.add_argument("query"); p.add_argument("--only", nargs="*", choices=["arxiv", "oeis", "github"])
    sub.add_parser("stats")
    a = ap.parse_args(argv)
    if a.cmd == "priorwork":
        from .priorwork import report
        report(a.query, tuple(a.only) if a.only else ("arxiv", "oeis", "github")); return 0
    if a.cmd == "new":
        from .new import scaffold
        print("created", scaffold(a.id, a.title, a.kind, a.ref, a.statement, a.objects)); return 0
    entries = registry.load()
    if a.cmd == "validate":
        errs = registry.validate(entries)
        print("\n".join(errs) if errs else f"registry valid: {len(entries)} entries"); return 1 if errs else 0
    if a.cmd == "verify":
        return 1 if V.verify(entries, set(a.ids) or None, a.ci, a.json) else 0
    if a.cmd == "tables":
        if a.check:
            import tempfile, shutil
            readme = registry.ROOT / "README.md"; before = readme.read_text(encoding="utf8")
            page = T.registry_page(entries); cur = (registry.ROOT / "docs" / "REGISTRY.md")
            changed = T.update_readme(entries); readme.write_text(before, encoding="utf8", newline="\n")
            stale = changed or not cur.exists() or cur.read_text(encoding="utf8") != page
            print("tables out of date: run python -m nontheorems tables" if stale else "tables up to date"); return 1 if stale else 0
        T.write_all(entries); print("wrote README results table and docs/REGISTRY.md"); return 0
    if a.cmd == "stats":
        from collections import Counter
        print(Counter(e["status"] for e in entries)); print(Counter(e.get("novelty", "-") for e in entries if e["status"] == "refuted")); return 0

if __name__ == "__main__":
    sys.exit(main())
