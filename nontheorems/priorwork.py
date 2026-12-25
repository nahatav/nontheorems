"""Search for earlier work on a conjecture before (and again after) a search.

Queries arXiv's public API, the OEIS search, and GitHub code and issues (through the `gh` command, if installed),
then prints a checklist of sources that need a person or a browser. Requests are spaced out to be polite.
Results are leads, not verdicts: read the sources before deciding anything is new."""
import json, shutil, subprocess, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "nontheorems-priorwork/0.1"}

def _get(url, timeout=40, tries=4):
    """GET with backoff: arXiv answers 429 when requests come too fast."""
    import urllib.error
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return r.read().decode("utf8", "replace")
        except urllib.error.HTTPError as x:
            if x.code not in (429, 503) or k == tries - 1:
                raise
            time.sleep(10 * (k + 1))

def arxiv(query, n=10):
    q = urllib.parse.quote(f'all:"{query}"')
    xml = _get(f"https://export.arxiv.org/api/query?search_query={q}&max_results={n}")
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for e in ET.fromstring(xml).findall("a:entry", ns):
        out.append((e.find("a:id", ns).text.rsplit("/", 1)[-1], " ".join(e.find("a:title", ns).text.split())))
    return out

def oeis(query, n=10):
    data = json.loads(_get("https://oeis.org/search?fmt=json&q=" + urllib.parse.quote(query)))
    rows = data.get("results") if isinstance(data, dict) else data
    return [(f"A{r['number']:06d}", r["name"]) for r in (rows or [])[:n]]

def github(query, n=10):
    if not shutil.which("gh"):
        return None
    out = {}
    for kind, fields, fmt in (("code", "repository,path", '.[]|.repository.fullName+" "+.path'),
                              ("issues", "repository,title,url", '.[]|.repository.nameWithOwner+" | "+.title')):
        p = subprocess.run(["gh", "search", kind, query, "--limit", str(n), "--json", fields, "--jq", fmt],
                           capture_output=True, text=True, encoding="utf8", errors="replace")
        out[kind] = p.stdout.strip().splitlines() if p.returncode == 0 else [f"(gh failed: {p.stderr.strip()[:120]})"]
        time.sleep(6)                     # GitHub's search API allows about ten requests a minute
    return out

MANUAL = [
    "Google Scholar: papers citing the source",
    "google-deepmind/formal-conjectures: is the statement formalised, and marked solved?",
    "erdosproblems.com / teorth/erdosproblems, if it is an Erdos problem",
    "Zenodo and the authors' home pages",
    "The source itself: errata, later versions, journal version",
]

def report(query, sources=("arxiv", "oeis", "github"), log=print):
    log(f"Prior-work search for: {query}\n")
    if "arxiv" in sources:
        try:
            hits = arxiv(query)
            log(f"arXiv ({len(hits)}):"); [log(f"  {i}  {t}") for i, t in hits]
        except Exception as x:
            log(f"arXiv: failed ({x})")
        time.sleep(3)
    if "oeis" in sources:
        try:
            hits = oeis(query)
            log(f"OEIS ({len(hits)}):"); [log(f"  {i}  {t}") for i, t in hits]
        except Exception as x:
            log(f"OEIS: failed ({x})")
    if "github" in sources:
        g = github(query)
        if g is None:
            log("GitHub: install the gh command to search code and issues")
        else:
            for k, v in g.items():
                log(f"GitHub {k} ({len(v)}):"); [log(f"  {line}") for line in v]
    log("\nStill to check by hand:"); [log(f"  [ ] {m}") for m in MANUAL]
    log(f"\nRecord the outcome in the registry entry, e.g.\n  prior_work: {{date: {time.strftime('%Y-%m-%d')}, searched: [arXiv, OEIS, GitHub code, GitHub issues, Scholar]}}")
