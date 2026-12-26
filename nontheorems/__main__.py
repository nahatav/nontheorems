"""Command line: python -m nontheorems <command> ...

  validate                 check registry/conjectures.yaml against the schema and that every file it names exists
  verify [ID ...]          run the verify steps (all, or of the given entries); --ci runs only the fast ones; --json FILE saves verdicts
  tables [--check]         rebuild the README results table and docs/REGISTRY.md; --check fails if they are out of date
  new ID --title ... --kind arxiv --ref 1806.01821 --statement ... --objects graphs
                           start a problem file and a registry entry
  priorwork "QUERY"        search arXiv, OEIS and GitHub for earlier work, and print the manual checklist
  scan --category math.CO --max 100 --out FILE | scan --ids ID ... --out FILE
                           harvest labelled conjectures and questions from arXiv full texts, with nearby evidence and a triage score
  rank FILE [--top 40]     list harvested statements by triage score
  graphcheck "EXPR" --orders 3-9 [--connected] [--geng FLAGS] [--workers 4]
                           test a relation between graph invariants on every graph in range (needs nauty); invariants: --list
  stats                    counts by status and novelty"""
import json, os, argparse, sys
from . import registry, verify as V, tables as T

def main(argv=None):
    try:
        sys.stdout.reconfigure(errors="replace")
    except AttributeError:
        pass
    ap = argparse.ArgumentParser(prog="nontheorems", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    v = sub.add_parser("verify"); v.add_argument("ids", nargs="*"); v.add_argument("--ci", action="store_true"); v.add_argument("--json")
    t = sub.add_parser("tables"); t.add_argument("--check", action="store_true")
    n = sub.add_parser("new"); n.add_argument("id"); n.add_argument("--title", required=True); n.add_argument("--kind", default="arxiv")
    n.add_argument("--ref", required=True); n.add_argument("--statement", required=True); n.add_argument("--objects", default="graphs")
    p = sub.add_parser("priorwork"); p.add_argument("query"); p.add_argument("--only", nargs="*", choices=["arxiv", "oeis", "github"])
    sc = sub.add_parser("scan"); sc.add_argument("--category"); sc.add_argument("--max", type=int, default=50); sc.add_argument("--start", type=int, default=0); sc.add_argument("--ids", nargs="*"); sc.add_argument("--out", required=True)
    ix = sub.add_parser("index"); ix.add_argument("files", nargs="+"); ix.add_argument("--out", default="research/scans/index.csv")
    rk = sub.add_parser("rank"); rk.add_argument("file"); rk.add_argument("--top", type=int, default=40); rk.add_argument("--min", type=int, default=5)
    gc = sub.add_parser("graphcheck"); gc.add_argument("expr", nargs="?"); gc.add_argument("--orders", default="3-8"); gc.add_argument("--connected", action="store_true")
    gc.add_argument("--geng", default=""); gc.add_argument("--workers", type=int, default=4); gc.add_argument("--list", action="store_true"); gc.add_argument("--show", type=int, default=5)
    gc.add_argument("--optimise", type=int, metavar="N", help="instead of enumerating, anneal over graphs on N vertices"); gc.add_argument("--families", type=int, metavar="N", help="instead of enumerating, test structured families (trees, spiders, brooms, dumbbells, grids, hypercubes...) up to N vertices"); gc.add_argument("--steps", type=int, default=20000); gc.add_argument("--seeds", type=int, default=4)
    sub.add_parser("stats")
    a = ap.parse_args(argv)
    if a.cmd == "priorwork":
        from .priorwork import report
        report(a.query, tuple(a.only) if a.only else ("arxiv", "oeis", "github")); return 0
    if a.cmd == "scan":
        from . import scan as S
        ids = a.ids or [i for i, _ in S.list_recent(a.category, a.max, a.start)]
        done = set()
        if os.path.exists(a.out):
            done = {json.loads(l)["arxiv"] for l in open(a.out, encoding="utf8")}
        ids = [i for i in ids if i not in done]
        print(f"{S.scan(ids, a.out)} statements written to {a.out}"); return 0
    if a.cmd == "index":
        from .scan import index
        print(f"{index(a.files, a.out)} statements indexed in {a.out}"); return 0
    if a.cmd == "rank":
        from .scan import rank
        for r in rank(a.file, a.top, a.min):
            flag = " [settled in paper: " + r["settled"] + "]" if r.get("settled") else ""
            print(f"{r['score']:3}  {r['arxiv']:12} {r['label']:16} {r['statement'][:150]}{flag}")
            for e in r["evidence"][:1]:
                print(f"      evidence: {e[:160]}")
        return 0
    if a.cmd == "graphcheck":
        from . import invariants as I
        if a.list or not a.expr:
            for k, (f, exact, d) in I.INVARIANTS.items(): print(f"  {k:8} {d}{'' if exact else '  [approximate]'}")
            return 0
        if a.families:
            from .families import families
            approx = any(not I.INVARIANTS[k][1] for k in I.names_in(a.expr) if k in I.INVARIANTS); hits = 0; tested = 0
            for name, n, adj in families(a.families):
                tested += 1
                if I.violates(a.expr, n, adj):
                    hits += 1
                    if hits <= 20: print(f"  counterexample {name} (n={n})  " + "  ".join(f"{k}={float(v):.6g}" for k, v in I.values(a.expr, n, adj).items()))
            print(f"{hits} of {tested} family members violate {a.expr} (n <= {a.families})" + (" (approximate invariants: confirm exactly)" if approx and hits else ""))
            return 0
        if a.optimise:
            best = max(I.optimise(a.expr, a.optimise, a.steps, seed, a.connected) for seed in range(a.seeds))
            print(f"best margin {best[0]:.6g} on {a.optimise} vertices: {best[1]}" + ("  <- candidate counterexample: confirm exactly" if best[0] > 0 else "  (no violation found; heuristic search)"))
            return 0
        from functools import partial
        from .graphs import search, parse_graph6
        lo, hi = (int(x) for x in a.orders.split("-"))
        pred = partial(I.violates, a.expr); flags = (a.geng + (" -c" if a.connected else "")).strip()
        res = search(range(lo, hi + 1), pred, geng_args=flags, workers=a.workers)
        approx = any(not I.INVARIANTS[k][1] for k in I.names_in(a.expr) if k in I.INVARIANTS)
        total = sum(len(h) for _, h in res.values())
        for n, (cnt, hits) in res.items():
            for g6 in hits[: a.show]:
                print(f"  counterexample n={n} {g6}  " + "  ".join(f"{k}={v}" for k, v in I.values(a.expr, *parse_graph6(g6)).items()))
        print(f"{total} counterexamples" + (" (approximate invariants: confirm exactly)" if approx and total else "") + f" to {a.expr} on graphs of order {a.orders}" + (" (connected)" if a.connected else ""))
        return 0
    if a.cmd == "new":
        from .new import scaffold
        print("created", scaffold(a.id, a.title, a.kind, a.ref, a.statement, a.objects)); return 0
    entries = registry.load()
    if a.cmd == "validate":
        from . import pages
        errs = registry.validate(entries)
        print("\n".join(errs) if errs else f"registry valid: {len(entries)} entries")
        perrs = pages.check()
        print("\n".join(perrs) if perrs else "pages follow the house format")
        return 1 if errs or perrs else 0
    if a.cmd == "verify":
        return 1 if V.verify(entries, set(a.ids) or None, a.ci, a.json) else 0
    if a.cmd == "tables":
        if a.check:
            import tempfile, shutil
            readme = registry.ROOT / "README.md"; before = readme.read_text(encoding="utf8")
            page = T.registry_page(entries); cur = (registry.ROOT / "docs" / "REGISTRY.md")
            changed = T.update_readme(entries); readme.write_text(before, encoding="utf8", newline="\n")
            stale = changed or not cur.exists() or cur.read_text(encoding="utf8") != page
            for name, text in T.certificate_pages(entries).items():
                f = registry.ROOT / "verify" / "certificates" / name
                stale = stale or not f.exists() or f.read_text(encoding="utf8") != text
            print("tables out of date: run python -m nontheorems tables" if stale else "tables up to date"); return 1 if stale else 0
        T.write_all(entries); print("wrote README results table and docs/REGISTRY.md"); return 0
    if a.cmd == "stats":
        from collections import Counter
        print(Counter(e["status"] for e in entries)); print(Counter(e.get("novelty", "-") for e in entries if e["status"] == "refuted")); return 0

if __name__ == "__main__":
    sys.exit(main())
