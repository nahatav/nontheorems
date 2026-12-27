"""Load and validate the conjecture registry (registry/conjectures.yaml against registry/schema.json)."""
import json, re
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "registry" / "conjectures.yaml"
SCHEMA = ROOT / "registry" / "schema.json"

def load(path=REGISTRY):
    with open(path, encoding="utf8") as f:
        data = yaml.safe_load(f)
    for e in data:                      # YAML reads unquoted dates as date objects
        pw = e.get("prior_work")
        if pw and not isinstance(pw.get("date"), str):
            pw["date"] = str(pw["date"])
    return data

def validate(entries, root=ROOT):
    """Return a list of problems (empty if the registry is valid)."""
    errors = []
    try:
        import jsonschema
        schema = json.loads(SCHEMA.read_text(encoding="utf8"))
        Validator = getattr(jsonschema, "Draft202012Validator", None) or jsonschema.Draft7Validator
        for err in Validator(schema).iter_errors(entries):
            where = "/".join(str(p) for p in err.absolute_path)
            errors.append(f"schema: {where}: {err.message}")
    except ImportError:
        errors += _basic_checks(entries)
    seen = set()
    for e in entries:
        i = e.get("id", "?")
        if i in seen:
            errors.append(f"{i}: duplicate id")
        seen.add(i)
        for p in [e.get("notes")] + list(e.get("code", [])) + [s["run"][0] for s in e.get("verify", [])]:
            if p and not (root / p.split("#")[0]).exists():
                errors.append(f"{i}: missing file {p}")
        for s in e.get("verify", []):
            if "expect" in s:
                try:
                    re.compile(s["expect"])
                except re.error as x:
                    errors.append(f"{i}: bad expect pattern: {x}")
    results = root / "RESULTS.md"
    if results.exists():
        # GitHub's heading ids: lower case, punctuation dropped, spaces to hyphens
        ids = {re.sub(r"[^\w\- ]", "", ln.lstrip("#").strip().lower()).replace(" ", "-")
               for ln in results.read_text(encoding="utf8").splitlines() if ln.startswith("#")}
        for e in entries:
            a = e.get("headline", {}).get("anchor")
            if a and a not in ids:
                errors.append(f"{e.get('id', '?')}: headline anchor {a} is not a heading of RESULTS.md")
    return errors

def _basic_checks(entries):
    """Fallback when jsonschema is not installed: required fields and allowed values only."""
    out = []
    for e in entries:
        i = e.get("id", "?")
        for k in ("id", "title", "source", "statement", "objects", "status"):
            if k not in e:
                out.append(f"{i}: missing {k}")
        if e.get("status") not in ("refuted", "proved", "open", "dropped"):
            out.append(f"{i}: bad status {e.get('status')}")
        if e.get("status") == "refuted" and ("result" not in e or "novelty" not in e):
            out.append(f"{i}: refuted entries need result and novelty")
        if e.get("status") == "open" and "checked" not in e:
            out.append(f"{i}: open entries need checked")
    return out
