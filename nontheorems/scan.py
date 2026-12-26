"""Harvest conjectures from full texts of arXiv papers and rank them for triage.

    python -m nontheorems scan --category math.CO --max 200 --out research/scans/co.jsonl
    python -m nontheorems scan --ids 1806.01821 2104.05536 --out research/scans/picked.jsonl

For each paper: fetch the HTML full text (arxiv.org/html), cut it into labelled statements ("Conjecture 4.16", "Question 5.1",
"Open problem"), and record for each statement the nearby evidence sentence ("verified for n <= 10", "checked by computer").
Each statement gets a triage score from simple, documented features (see `features`); the score only orders the reading list,
and a person or agent still reads every statement it keeps. Requests are spaced 3 seconds apart, as arXiv asks."""
import html as H, json, re, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "nontheorems-scan/0.1"}
LABEL = re.compile(r"\b(Conjecture|Question|Open [Pp]roblem|Problem)\s*(\d+(?:\.\d+)*[a-z]?)?\s*[.:]?\s*(?:\(([^)]{1,80})\))?\s*[.:]?\s+")
STOP = re.compile(r"\b(Proof|Theorem|Lemma|Proposition|Corollary|Definition|Remark|Example|Conjecture|Question|Problem)\s*\d|\s(\d+(\.\d+)*\s+[A-Z][a-z]+ [A-Z]?[a-z]+)\s")
EVIDENCE = re.compile(r"[^.]*\b(verif(?:y|ied)|checked|computer|computation(?:al|s)?|numerical(?:ly)?|exhaustive|brute[- ]force|search(?:ed)?|holds? for all|true for all|up to|for (?:all )?n\s*(?:\\leq|<=|≤|<))[^.]*\.", re.I)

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

def list_recent(category, n, start=0):
    q = urllib.parse.quote(f"cat:{category}")
    xml = _get(f"https://export.arxiv.org/api/query?search_query={q}&sortBy=submittedDate&sortOrder=descending&start={start}&max_results={n}")
    ns = {"a": "http://www.w3.org/2005/Atom"}
    return [(e.find("a:id", ns).text.rsplit("/", 1)[-1].split("v")[0], " ".join(e.find("a:title", ns).text.split()))
            for e in ET.fromstring(xml).findall("a:entry", ns)]

def text_of(arxiv_id):
    raw = _get(f"https://arxiv.org/html/{arxiv_id}")
    raw = re.sub(r"(?s)<(script|style|nav|header|footer)[^>]*>.*?</\1>", " ", raw)
    raw = re.sub(r"<math[^>]*alttext=\"([^\"]*)\"[^>]*>.*?</math>", lambda m: " $" + m.group(1) + "$ ", raw, flags=re.S)
    raw = re.sub(r"</(p|div|h\d|li|section)>", "\n\n", raw)   # math alttext stays escaped until the tags are gone,
                                                              # so a "<" inside a formula is not taken for a tag
    return re.sub(r"[ \t]+", " ", H.unescape(re.sub(r"<[^>]+>", " ", raw)))

SETTLE = re.compile(r"\b(we (prove|confirm|establish|settle|resolve|disprove|refute)|counterexample|is false|fails)\b", re.I)

def _settled(text, label):
    """Does the paper say it settles this statement? Looks for 'we prove/disprove ... <label>' near the abstract and near
    each mention of the label. Returns 'proved', 'refuted', or None. A hint for triage only."""
    if not label[-1].isdigit():
        return None
    lab = r"\s+".join(map(re.escape, label.split())) + r"(?![\d.]*\d)"
    for m in re.finditer(r"([^.]{0,200})" + lab + r"([^.]{0,120})", text):
        ctx = (m.group(1) + " " + m.group(2)).lower()
        if re.search(r"disprove|refute|counterexample|is false|fails", ctx): return "refuted"
        if re.search(r"\b(prove|proves|proved|proving|confirm|confirms|confirmed|establish|settle|resolve)\b|proof of|is true", ctx): return "proved"
    return None

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")

def statements(text, span=700):
    text = EMAIL.sub("[email]", text)  # do not republish author addresses
    out = []
    for m in LABEL.finditer(text):
        body = text[m.end(): m.end() + span]
        cut = STOP.search(body, 40)
        body = body[: cut.start()] if cut else body
        if len(body.strip()) < 25 or "Skip to main content" in body:
            continue
        if not m.group(2) and not re.match(r"\s*[.:(]", text[m.end(1): m.end(1) + 3]):
            continue                  # an unnumbered "Conjecture" mid-sentence or in a title, not a statement
        before = text[max(0, m.start() - 1200): m.start()]; after = text[m.end() + len(body): m.end() + len(body) + 900]
        ev = [e.group(0).strip() for e in EVIDENCE.finditer(before + " " + after)][:3]
        label = (m.group(1) + " " + (m.group(2) or "")).strip()
        settled = _settled(text, label)
        out.append({"label": label, "name": m.group(3), "statement": " ".join(body.split()), "evidence": ev, "settled": settled})
    seen, uniq = set(), []
    for s in out:                     # the same label is often repeated in the text (statement, then references to it)
        k = s["label"] if s["label"].split()[-1][0].isdigit() else s["statement"][:80]
        if k not in seen:
            seen.add(k); uniq.append(s)
    return uniq

FEATURES = {
    "finite_objects": (2, r"\b(graph|tree|tournament|matrix|permutation|partition|integer|prime|polynomial|word|sequence|poset|hypergraph|group of order|lattice)s?\b"),
    "universal": (2, r"\b(every|all|any|for each|for all|whenever)\b|\\forall"),
    "inequality": (1, r"\\leq|\\geq|\\le\b|\\ge\b|≤|≥|<=|>=|at most|at least|maximum|minimum|unimodal|log-concave|real-rooted"),
    "small_evidence": (3, r"(verified|checked|holds|true) (for|up to|when) (all )?\$?n\s*(\\leq|<=|≤|<|=)\s*\d{1,2}\b|small (cases|values|orders)"),
    "computer_evidence": (2, r"computer|computation|numerical|exhaustive|sage|nauty|brute"),
    "asymptotic": (-3, r"\b(asymptotic|almost all|sufficiently large|o\(|\\sim|limit|as \$?n\s*\\to|with high probability|density)\b"),
    "existence_only": (-1, r"\bthere (exist|is) (infinitely many|a constant)\b"),
}

def features(st):
    t = (st["statement"] + " " + " ".join(st["evidence"])).lower()
    hits = {k: bool(re.search(p, t)) for k, (w, p) in FEATURES.items()}
    score = sum(FEATURES[k][0] for k, v in hits.items() if v) + (2 if st["label"].startswith("Conjecture") else 0)
    feats = [k for k, v in hits.items() if v]
    if st.get("settled"):
        score -= 2; feats.append("settled_in_paper:" + st["settled"])
    return score, feats

def scan(ids, out, log=print):
    n = 0
    with open(out, "a", encoding="utf8") as f:
        for i in ids:
            try:
                sts = statements(text_of(i))
            except Exception as x:
                log(f"{i}: no HTML ({x.__class__.__name__})"); time.sleep(3); continue
            for s in sts:
                s["score"], s["features"] = features(s); s["arxiv"] = i
                f.write(json.dumps(s, ensure_ascii=False) + "\n"); n += 1
            log(f"{i}: {len(sts)} statements"); time.sleep(3)
    return n

def index(paths, out):
    """Write a small public index of scanned statements: arXiv id, label, score, settled flag. No source text,
    so the full scans (which quote the papers) can stay local."""
    import csv
    seen, rows = set(), []
    for path in paths:
        for l in open(path, encoding="utf8"):
            r = json.loads(l); k = (r.get("arxiv"), r.get("label"))
            if k in seen: continue
            seen.add(k); rows.append([r.get("arxiv"), r.get("label"), r.get("score"), r.get("settled") or ""])
    rows.sort(key=lambda r: (str(r[0]), str(r[1])))
    with open(out, "w", encoding="utf8", newline="") as f:
        w = csv.writer(f); w.writerow(["arxiv", "label", "score", "settled"]); w.writerows(rows)
    return len(rows)

def rank(path, top=40, min_score=5):
    rows = [json.loads(l) for l in open(path, encoding="utf8")]
    rows = [r for r in rows if r["score"] >= min_score]
    rows.sort(key=lambda r: -r["score"])
    return rows[:top]
