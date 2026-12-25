"""Run every verify step in the registry and report a verdict per step.

A step passes when its script exits with status 0 within the time limit and, if `expect` is given,
its output matches that regular expression. Verdicts can be written as JSON for CI or for a record."""
import json, os, re, subprocess, sys, time
from .registry import ROOT

def run_step(step, default_timeout=600):
    cmd = [sys.executable] + list(step["run"])
    t0 = time.time()
    try:
        env = dict(os.environ, PYTHONIOENCODING="utf8", PYTHONUTF8="1")   # scripts print Unicode; Windows consoles default to cp1252
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=step.get("timeout", default_timeout),
                           encoding="utf8", errors="replace", env=env)
        out = p.stdout + p.stderr
        if p.returncode != 0:
            verdict, reason = "fail", f"exit status {p.returncode}"
        elif "expect" in step and not re.search(step["expect"], out):
            verdict, reason = "fail", f"output does not match /{step['expect']}/"
        else:
            verdict, reason = "pass", ""
    except subprocess.TimeoutExpired:
        out, verdict, reason = "", "fail", "timed out"
    return {"run": step["run"], "verdict": verdict, "reason": reason, "seconds": round(time.time() - t0, 1),
            "tail": out.strip().splitlines()[-3:] if out.strip() else []}

def verify(entries, ids=None, ci_only=False, out=None, log=print):
    results, failed = [], 0
    for e in entries:
        if ids and e["id"] not in ids:
            continue
        for step in e.get("verify", []):
            if ci_only and not step.get("ci"):
                continue
            r = run_step(step)
            r["id"] = e["id"]
            results.append(r)
            failed += r["verdict"] != "pass"
            log(f"{r['verdict'].upper():4}  {e['id']:28} {' '.join(step['run'])[:60]:60} {r['seconds']:7.1f}s  {r['reason']}")
    log(f"\n{len(results) - failed} passed, {failed} failed")
    if out:
        with open(out, "w", encoding="utf8") as f:
            json.dump(results, f, indent=2)
    return failed
