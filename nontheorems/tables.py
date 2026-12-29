"""Build human-readable views from the registry: the results tables in RESULTS.md and site/index.html (each between
markers), docs/REGISTRY.md and the certificate pages."""
import html
import yaml
from .registry import ROOT

FSTART, FEND = "<!-- findings-table:start -->", "<!-- findings-table:end -->"
KSTART, KEND = "<!-- known-table:start -->", "<!-- known-table:end -->"
FINDINGS = ROOT / "registry" / "findings.yaml"
SITE_BASE = "https://github.com/nahatav/nontheorems/blob/main/"

def findings(path=FINDINGS):
    with open(path, encoding="utf8") as f:
        rows = yaml.safe_load(f) or []
    for r in rows:
        missing = {"kind", "name", "page", "source", "found", "val"} - set(r)
        if missing:
            raise SystemExit(f"{path.name}: row {r.get('name', '?')} lacks {', '.join(sorted(missing))}")
        if not (ROOT / r["page"].split("#")[0]).exists():
            raise SystemExit(f"{path.name}: {r['page']} does not exist")
    return rows

def findings_table(rows):
    """Statement, source, finding, the kind of result, then review."""
    out = ["| Statement | Source | What we found | Kind | Review |", "|:--|:--|:--|:--|:--|"]
    out += [f"| [**{r['name']}**]({r['page']}) | {r['source']} | {r['found']} | {r['kind']} | {review(r)} |" for r in rows]
    return "\n".join(out)

# the page's result tabs: each finding kind belongs to one tab, shown with a symbol in the picture column
TABS = {"Counterexample": "Counterexamples", "Smaller example": "Smaller examples", "Smallest counterexamples": "Smaller examples",
        "More counterexamples": "Smaller examples", "Wrong equality case": "Equality cases",
        "Proof": "Proofs", "Range checked": "Checked further"}
GLYPH = {"Counterexamples": "&#215;", "Smaller examples": "&lt;", "Equality cases": "=", "Proofs": "&#8718;", "Checked further": "&#8230;"}
TSTART, TEND = "<!-- results-tabs:start -->", "<!-- results-tabs:end -->"

# review status -> (symbol for Markdown, short label, CSS class). The status text is free, but must start with one of these.
# Pending: the authors have been written to and have not answered. Not contacted: nobody has written to them.
REVIEW = {"Pending": ("⏳", "Pending", "pend"), "Confirmed": ("✅", "Confirmed", "conf"), "Acknowledged": ("☑️", "Acknowledged", "ack"),
          "Not contacted": ("➖", "Not contacted", "none")}
# small inline icons for the project page, coloured by the CSS class
REVIEW_SVG = {
    "pend": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            '<path d="M8 4.5V8l2.5 1.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>',
    "conf": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="7.5" fill="currentColor"/>'
            '<path d="M4.8 8.2l2.2 2.2 4.3-4.6" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "ack": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/>'
           '<path d="M5 8.2l2 2 4-4.3" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "none": '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            '<path d="M5 8h6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'}

def _status(item):
    r = item.get("review", "Pending")
    for k, v in REVIEW.items():
        if r.startswith(k): return r, v
    raise SystemExit(f"review {r!r} must start with one of {', '.join(REVIEW)}")

def review(item):
    """Review status for the Markdown tables: a coloured symbol and the status, Pending until an author or referee has looked."""
    r, (sym, _, _) = _status(item)
    return f"{sym} {r}"

def review_html(item):
    r, (_, short, cls) = _status(item)
    return f'<td class="rev {cls}" title="{html.escape(r)}">{REVIEW_SVG[cls]}{html.escape(short)}</td>'

def first_pill(r):
    """The label for a result that others published first."""
    return {"Proof": "Proved first by others", "Wrong equality case": "Found first by others"}.get(r["kind"], "Refuted first by others")

def on_site(rows):
    return [r for r in rows if r.get("site", True)]

def findings_html(rows):
    e = html.escape
    for r in rows:
        if r["kind"] not in TABS:
            raise SystemExit(f"findings.yaml: kind {r['kind']!r} has no tab on the project page")
    def pills(r):
        out = "" if r["kind"] == "Counterexample" else f'<span class="pill">{e(r["kind"])}</span>'
        return out + (f'<span class="pill">{first_pill(r)}</span>' if r.get("first") else "")
    def pic(r):
        if r.get("pic"):
            return f'<svg viewBox="0 0 150 110" data-g="{e(r["pic"])}" aria-hidden="true"></svg>'
        return f'<span class="glyph">{GLYPH[TABS[r["kind"]]]}</span>'
    return "\n".join(f'        <tr data-k="{TABS[r["kind"]]}"><td class="pic">{pic(r)}</td>'
                     f'<td class="name"><a href="{SITE_BASE}{r["page"]}">{e(r["name"])}</a>{pills(r)}</td>'
                     f'<td class="src">{e(r["source"])}</td><td class="what"><span class="val">{e(r["val"])}</span></td>{review_html(r)}</tr>'
                     for r in on_site(rows))

def tabs_html(rows, site_text):
    """One button per tab with its count; Counterexamples is first and selected. site_text already holds every row."""
    counts = {"Counterexamples": site_text.count('<tr data-k="Counterexamples">')}
    for r in on_site(rows):
        if TABS[r["kind"]] != "Counterexamples":
            counts[TABS[r["kind"]]] = counts.get(TABS[r["kind"]], 0) + 1
    return "".join(f'<button class="chip{" on" if k == "Counterexamples" else ""}" data-k="{k}" '
                   f'aria-pressed="{str(k == "Counterexamples").lower()}">{k} <b>{n}</b></button>' for k, n in counts.items())

def _replace(text, start, end, body, name):
    if start not in text or end not in text:
        raise SystemExit(f"{name}: markers {start} ... {end} not found")
    a, b = text.index(start) + len(start), text.index(end)
    return text[:a] + "\n" + body + "\n" + text[b:]

def views(entries):
    """The new text of every file that holds a generated table, keyed by path."""
    rows, out = findings(), {}
    res = ROOT / "RESULTS.md"
    t = _replace(res.read_text(encoding="utf8"), FSTART, FEND, findings_table([r for r in rows if not r.get("first")]), res.name)
    out[res] = _replace(t, KSTART, KEND, findings_table([r for r in rows if r.get("first")]), res.name)
    site = ROOT / "site" / "index.html"
    t = _replace(site.read_text(encoding="utf8"), FSTART, FEND, findings_html(rows), site.name)
    out[site] = _replace(t, TSTART, TEND, tabs_html(rows, t), site.name)
    return out

def update_readme(entries):
    """Write every generated table; return True if any file changed."""
    changed = False
    for path, text in views(entries).items():
        if path.read_text(encoding="utf8") != text:
            path.write_text(text, encoding="utf8", newline="\n"); changed = True
    return changed

def _link(e):
    s = e["source"]
    prefix = {"arxiv": "arXiv ", "oeis": "OEIS ", "wowii": "WOWII "}.get(s["kind"], "")
    # no prefix when the ref already names it ("arXiv 2607.16382") or is a full citation ("W. Barrett, ...")
    if s["ref"].startswith(prefix.strip()) or (s["kind"] == "arxiv" and not s["ref"][:1].isdigit()):
        prefix = ""
    label = prefix + s["ref"]
    if s.get("location"):
        label += ", " + s["location"]
    return f"[{label}]({s['url']})" if s.get("url") else label

def registry_page(entries):
    out = ["# Registry", "", "Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.", "",
           "Every entry is unreviewed. \"Refuted\" means a counterexample passed independent computer checks; \"proved\" means a proof was written here, or by others first where the novelty is already-known; neither has been examined by experts.", ""]
    counts = {}
    for e in entries:
        counts[e["status"]] = counts.get(e["status"], 0) + 1
    out.append(" · ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    for status, title, col in (("refuted", "Refuted", "result"), ("proved", "Proved (unreviewed)", "result"),
                               ("open", "Open, with the range checked", "checked"), ("dropped", "Dropped", "result")):
        sel = [e for e in entries if e["status"] == status]
        if not sel:
            continue
        nov_col = status in ("refuted", "proved")
        out += ["", f"## {title}", "", "| Conjecture | Source | " + ("Novelty | " if nov_col else "") + ("Range checked" if col == "checked" else "Result") + " | Verified by |",
                "|---|---|" + ("---|" if nov_col else "") + "---|---|"]
        for e in sel:
            name = f"[{e['title']}](../{e['notes']})" if e.get("notes") else e["title"]
            ver = ", ".join(f"`{s['run'][0]}`" for s in e.get("verify", [])) or "-"
            nov = f"{e.get('novelty', '')} | " if nov_col else ""
            out.append(f"| {name} | {_link(e)} | {nov}{e.get(col, '')} | {ver} |")
    return "\n".join(out) + "\n"

def certificate(e):
    """One page per headline result: everything a reviewer needs, in a fixed order."""
    h, pw = e["headline"], e.get("prior_work", {})
    steps = e.get("verify", [])
    objs = sorted({a for st in steps for a in st["run"][1:] if not a.startswith(("verify/lean/", "-")) and "/" not in a})
    out = [f"# {h['name']}", "",
           "Generated from `registry/conjectures.yaml` by `python -m nontheorems tables`. Do not edit by hand.", "",
           "| | |", "|:--|:--|",
           f"| **Conjecture** | {e['statement']} |",
           f"| **Source** | {_link(e)} |",
           f"| **Finding** | {h['found']} |",
           f"| **Novelty** | {e.get('novelty', '')} |",
           f"| **Checked by** | {h.get('checked', '')} |",
           f"| **Prior-work search** | {pw.get('date', '')}: {', '.join(pw.get('searched', []))}" + (f". Found: {pw['found']}" if pw.get("found") else ". Nothing earlier found") + " |",
           f"| **Review** | {review(h)} |"]
    if objs:
        out.append("| **Objects** | " + ", ".join(f"`{o}`" for o in objs) + " |")
    out += ["", "## Check it", "", "```bash", f"python -m nontheorems verify {e['id']}      # every step below", "```", ""]
    for st in steps:
        out.append(f"- `python {' '.join(st['run'])}`" + (f" prints a line matching `{st['expect']}`" if st.get("expect") else ""))
    out += ["", f"Proofs and discussion: [RESULTS.md](../../RESULTS.md#{h['anchor']}); working notes: [{e['notes']}](../../{e['notes']})."]
    if e.get("code"):
        out.append("Search code: " + ", ".join(f"[`{c}`](../../{c})" for c in e["code"]) + ".")
    return "\n".join(out) + "\n"

def certificate_pages(entries):
    pages = {f"{e['id']}.md": certificate(e) for e in entries if e.get("headline")}
    idx = ["# Certificates", "", "One page per result, generated from the registry: the statement, source, finding, how it was",
           "checked, the dated prior-work search, review status, and the commands that recheck it.", ""]
    idx += [f"- [{e['headline']['name']}]({e['id']}.md): {_link(e)}" for e in entries if e.get("headline")]
    pages["README.md"] = "\n".join(idx) + "\n"
    return pages

def write_all(entries):
    (ROOT / "verify" / "certificates").mkdir(exist_ok=True)
    for name, text in certificate_pages(entries).items():
        (ROOT / "verify" / "certificates" / name).write_text(text, encoding="utf8", newline="\n")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "REGISTRY.md").write_text(registry_page(entries), encoding="utf8", newline="\n")
    return update_readme(entries)
