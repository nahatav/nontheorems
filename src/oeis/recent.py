"""Harvest conjecture comments from the most recently created OEIS entries.
usage: python src/oeis/recent.py PAGES OUT.jsonl   (10 entries per page, newest first; OUT belongs in research/scans/, which git ignores)"""
import json, os, re, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from nontheorems.priorwork import _get                      # retries; OEIS refuses some requests at random
def page(start):
    for wait in (0, 20, 60, 120):                                # OEIS rate-limits with 403: back off and retry
        time.sleep(wait)
        try: return json.loads(_get(f"https://oeis.org/search?fmt=json&q=conjecture&sort=created&start={start}", tries=1))
        except Exception as e: err = e
    raise err
out = open(sys.argv[2], "w", encoding="utf8"); kept = 0
for p in range(int(sys.argv[1])):
    res = page(10 * p)
    res = res.get("results", res) if isinstance(res, dict) else res
    if not res: break
    for e in res:
        lines = [l for k in ("comment", "formula") for l in e.get(k, []) if re.search(r"[Cc]onjecture", l)]
        if lines:
            kept += 1
            out.write(json.dumps({"A": "A%06d" % e["number"], "name": e["name"], "created": e.get("created"), "data": e.get("data", "")[:200],
                                  "conj": lines, "program": [l for l in e.get("program", [])][:12]}, ensure_ascii=False) + "\n")
    time.sleep(4)
print(kept, "entries with conjecture lines")
