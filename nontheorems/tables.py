"""Build human-readable views from the registry: the results tables in RESULTS.md and site/index.html (each between
markers), docs/REGISTRY.md and the certificate pages."""
import html
import re
import yaml
from .registry import ROOT

FSTART, FEND = "<!-- findings-table:start -->", "<!-- findings-table:end -->"
KSTART, KEND = "<!-- known-table:start -->", "<!-- known-table:end -->"
FINDINGS = ROOT / "registry" / "findings.yaml"
CHECKS = ROOT / "registry" / "checks.yaml"
SSTART, SEND = "<!-- status:start -->", "<!-- status:end -->"
BASIS = {"lean": "Lean", "hand": "Hand proof", "computation": "Computation", "solver": "Solver"}
BASIS_PROSE = {"lean": "the Lean proof assistant", "hand": "a proof that can be checked by hand",
               "computation": "an exact computation", "solver": None}
MONTHS = "January February March April May June July August September October November December".split()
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
        if set(r.get("basis", [])) - set(BASIS):
            raise SystemExit(f"{path.name}: row {r['name']} has a basis outside {', '.join(BASIS)}")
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
        out += f'<span class="pill">{first_pill(r)}</span>' if r.get("first") else ""
        if r.get("basis"):  # a row whose basis differs from the rest of its page
            out += f'<span class="basis" data-fixed="1" title="What the result rests on">{" · ".join(BASIS[b] for b in r["basis"])}</span>'
        return out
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

def checks(path=CHECKS):
    with open(path, encoding="utf8") as f:
        data = yaml.safe_load(f) or {}
    for page, c in data.items():
        bad = set(c.get("basis", [])) - set(BASIS)
        if bad or not c.get("basis"):
            raise SystemExit(f"{path.name}: {page} needs basis from {', '.join(BASIS)}")
        if ("solver" in c["basis"]) != bool(c.get("solver")):
            raise SystemExit(f"{path.name}: {page} lists the solver basis without saying which claim, or the reverse")
        if not (ROOT / page).exists():
            raise SystemExit(f"{path.name}: {page} does not exist")
    return data

ROW_NAME = re.compile(r'(<td class="name"><a href="' + re.escape(SITE_BASE) + r'([^"#]+)[^"]*">[^<]*</a>(?:<span class="pill">[^<]*</span>)*)'
                      r'(?:<span class="basis"[^>]*>[^<]*</span>)?</td>')
# a findings row may carry its own basis (registry/findings.yaml `basis:`), kept as it is

def tag_rows(text, data, name):
    """Add, to every result row of the project page, a tag saying what the result rests on."""
    def tag(m):
        page = m.group(2)
        if page.startswith(".github/") or "data-fixed" in m.group(0): return m.group(0)  # the "find the next one" slot, not a result
        if page not in data:
            raise SystemExit(f"{name}: no entry for {page} in registry/checks.yaml")
        label = " · ".join(BASIS[b] for b in data[page]["basis"])
        return f'{m.group(1)}<span class="basis" title="What the result rests on">{label}</span></td>'
    return ROW_NAME.sub(tag, text)

def _date(d):
    d = str(d); y, m, day = d.split("-")
    return f"{int(day)} {MONTHS[int(m) - 1]} {y}"

def note_status(page, data, entries, rows, site_text):
    """The status line at the top of a note, from the registry, the findings, the checks and the page's review cells."""
    c = data[page]; b = [x for x in c["basis"] if BASIS_PROSE[x]]
    by = b[0] if len(b) == 1 else ", ".join(BASIS_PROSE[x] for x in b[:-1]) + " and " + BASIS_PROSE[b[-1]]
    by = BASIS_PROSE.get(by, by)
    parts = ["*Status.* Not peer reviewed.", f"Checked by {by}, and every value again by separately written code."]
    if c.get("solver"):
        parts.append(f"{c['solver']} rests on a solver whose answers were not independently certified.")
    revs = []
    for m in re.finditer(r'<tr data-k[^>]*>.*?href="' + re.escape(SITE_BASE + page) + r'[^"]*".*?<td class="rev [a-z]+" title="([^"]+)"', site_text):
        short = _status({"review": html.unescape(m.group(1))})[1][1].lower()
        if short not in revs: revs.append(short)
    if revs:
        parts.append("Authors' review: " + (revs[0] if len(revs) == 1 else
                     f"{revs[0]} for one result and {revs[1]} for the other" if len(revs) == 2 else "; ".join(revs)) + ".")
    mine = [e for e in entries if page in str(e)]  # every registry entry that refers to the note
    novelty = {e.get("novelty") for e in mine}
    flags = {bool(r.get("first")) for r in rows if r["page"].split("#")[0] == page}
    earlier = (True in flags) or bool(novelty & {"already-known", "smallest-known"})
    ours = (False in flags) or bool(novelty & {"new", "smallest-known"})
    if c.get("earlier"):  # set by hand where the registry cannot tell (part of a long list found first by others)
        earlier, ours = c["earlier"] in ("part", "all"), c["earlier"] in ("part", "none")
    if earlier and ours:
        parts.append("Others published part of this first, and the note credits them.")
    elif earlier:
        parts.append("Others published this first, and the note credits them.")
    else:
        parts.append("We found no earlier publication of this result.")
    dates = [e["prior_work"]["date"] for e in mine if e.get("prior_work", {}).get("date")]
    if dates:
        parts.append(f"Earlier work last searched on {_date(max(dates))}.")
    parts.append("See [how far to trust these results](../docs/trust.md).")
    return " ".join(parts)

def with_status(text, line, name):
    """Put the status line, between markers, right after the note's title."""
    block = f"{SSTART}\n{line}\n{SEND}"
    if SSTART in text:
        return _replace(text, SSTART, SEND, line, name)
    first, rest = text.split("\n", 1)
    return first + "\n\n" + block + "\n" + rest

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
    site = ROOT / "site" / "index.html"; data = checks()
    t = _replace(site.read_text(encoding="utf8"), FSTART, FEND, findings_html(rows), site.name)
    t = tag_rows(t, data, site.name)
    out[site] = t = _replace(t, TSTART, TEND, tabs_html(rows, t), site.name)
    for note in sorted((ROOT / "notes").glob("*.md")):
        page = f"notes/{note.name}"
        if note.name == "README.md": continue
        if page not in data:
            raise SystemExit(f"registry/checks.yaml: no entry for {page}")
        out[note] = with_status(note.read_text(encoding="utf8"), note_status(page, data, entries, rows, t), note.name)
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
