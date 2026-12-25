"""Build human-readable views from the registry: the README results table (between markers) and docs/REGISTRY.md."""
from .registry import ROOT

START, END = "<!-- results-table:start -->", "<!-- results-table:end -->"

def results_table(entries):
    rows = ["| Conjecture | Source | What we found | Checked by |", "|:--|:--|:--|:--|"]
    for e in entries:
        h = e.get("headline")
        if h:
            rows.append(f"| [**{h['name']}**](RESULTS.md#{h['anchor']}) | {h['source']} | {h['found']} | {h.get('checked', '')} |")
    return "\n".join(rows)

def update_readme(entries, path=ROOT / "README.md"):
    text = path.read_text(encoding="utf8")
    if START not in text or END not in text:
        raise SystemExit(f"{path.name}: markers {START} ... {END} not found")
    a, b = text.index(START) + len(START), text.index(END)
    new = text[:a] + "\n" + results_table(entries) + "\n" + text[b:]
    changed = new != text
    path.write_text(new, encoding="utf8", newline="\n")
    return changed

def _link(e):
    s = e["source"]
    label = {"arxiv": "arXiv ", "oeis": "OEIS ", "wowii": "WOWII "}.get(s["kind"], "") + s["ref"]
    if s.get("location"):
        label += ", " + s["location"]
    return f"[{label}]({s['url']})" if s.get("url") else label

def registry_page(entries):
    out = ["# Registry", "", "Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.", "",
           "Every entry is unreviewed. \"Refuted\" means a counterexample passed independent computer checks; \"proved\" means a proof was written here; neither has been examined by experts.", ""]
    counts = {}
    for e in entries:
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    out.append(" · ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    for status, title, col in (("refuted", "Refuted", "result"), ("proved", "Proved here (unreviewed)", "result"),
                               ("open", "Open, with the range checked", "checked"), ("dropped", "Dropped", "result")):
        sel = [e for e in entries if e["status"] == status]
        if not sel:
            continue
        out += ["", f"## {title}", "", "| Conjecture | Source | " + ("Novelty | " if status == "refuted" else "") + ("Range checked" if col == "checked" else "Result") + " | Verified by |",
                "|---|---|" + ("---|" if status == "refuted" else "") + "---|---|"]
        for e in sel:
            name = f"[{e['title']}](../{e['notes']})" if e.get("notes") else e["title"]
            ver = ", ".join(f"`{s['run'][0]}`" for s in e.get("verify", [])) or "-"
            nov = f"{e.get('novelty', '')} | " if status == "refuted" else ""
            out.append(f"| {name} | {_link(e)} | {nov}{e.get(col, '')} | {ver} |")
    return "\n".join(out) + "\n"

def write_all(entries):
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "REGISTRY.md").write_text(registry_page(entries), encoding="utf8", newline="\n")
    return update_readme(entries)
