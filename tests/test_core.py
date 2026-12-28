"""Tests for the nontheorems package. Run: python -m pytest tests  (or python tests/test_core.py)."""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from nontheorems import graphs, sat, squarefree, anneal, registry, tables

def test_graph6_roundtrip():
    for g6 in ["FEhf?", "G?zVf_", "K_??ww[XJNNd", "A_", "@"]:
        n, adj = graphs.parse_graph6(g6)
        assert graphs.to_graph6(n, adj) == g6
    n, adj = graphs.parse_graph6("FEhf?")       # C6 plus a vertex on alternate cycle vertices
    assert n == 7 and sum(bin(a).count("1") for a in adj) == 18

def test_cnf_cardinality():
    f = sat.CNF(); x = [f.var() for _ in range(6)]
    f.at_most(x, 2); f.at_least(x, 2)
    assert len(f.clauses) > 0 and f.dimacs().startswith("p cnf")
    try:
        m = f.solve()
    except FileNotFoundError:
        return                                   # no solver installed: encoding test only
    assert m is not None and sum(v in m for v in x) == 2

def test_squarefree_finds_a083020():
    hits = squarefree.scan(lambda q2: (3 % q2, lambda v: pow(v, 3, q2), lambda v: (v + 2) % q2), qmax=40, nmax=100)
    assert (31, 18) in hits and pow(3, 3 ** 18, 31 * 31) == 31 * 31 - 2
    assert squarefree.expected_square_hits(100, 40, 5) > 1

def test_paper_copies_match():
    """The project site serves its own copy of the paper; it must be the one in paper/."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    a, b = (open(os.path.join(root, *d, "nontheorems.pdf"), "rb").read() for d in (("paper",), ("site", "paper")))
    assert a == b

def test_anneal_toy():
    best, v = anneal.anneal(0, lambda s: -(s - 7) ** 2, lambda s, r: s + r.choice((-1, 1)), steps=3000, seed=1)
    assert best == 7 and v == 0

def test_registry_valid_and_tables():
    e = registry.load()
    assert registry.validate(e) == []
    v = {p.name: t for p, t in tables.views(e).items()}
    assert "Refuted first by others" in v["index.html"] and "Not contacted" in v["RESULTS.md"]
    assert "Unimodal" in tables.certificate_pages(e)["README.md"]

def test_verify_detects_failure():
    from nontheorems.verify import run_step
    assert run_step({"run": ["verify/check_graph_poset.py", "FEhf?"], "expect": "classes by order: \\[1, 1, 1, 3, 2, 3, 1\\]"})["verdict"] == "pass"
    assert run_step({"run": ["verify/check_graph_poset.py", "FEhf?"], "expect": "this text is not printed"})["verdict"] == "fail"

def test_invariants_against_networkx():
    import random, itertools, networkx as nx
    from nontheorems import invariants as I
    rng = random.Random(5)
    for _ in range(60):
        n = rng.randint(1, 7); G = nx.gnp_random_graph(n, rng.random(), seed=rng.randint(0, 10**6))
        adj = [sum(1 << u for u in G[v]) for v in range(n)]
        assert I.INVARIANTS["alpha"][0](n, adj) == max(len(c) for c in nx.find_cliques(nx.complement(G)))
        assert I.domination(n, adj) == min(len(S) for k in range(1, n + 1) for S in itertools.combinations(range(n), k) if nx.is_dominating_set(G, S))
        assert I.girth(n, adj) == nx.girth(G)
    n, adj = graphs.parse_graph6("FEhf?")
    assert I.violates("alpha <= n/2", n, adj) and not I.violates("chi <= Delta + 1", n, adj)
    assert I.margin_function("alpha <= n/2")(n, adj) == 0.5

def test_scan_statements():
    from nontheorems.scan import statements, features
    text = ("We checked by computer that it holds for all n <= 10. Conjecture 4.2 (Smith). Every connected graph G on n vertices "
            "satisfies alpha(G) <= n - 1. Theorem 4.3. Something else entirely, which is proved. "
            "As the Conjecture of Erdos suggests, more is true.")
    st = statements(text)
    assert [s["label"] for s in st] == ["Conjecture 4.2"] and st[0]["name"] == "Smith"
    assert "Theorem" not in st[0]["statement"] and st[0]["evidence"]
    score, feats = features(st[0])
    assert "small_evidence" in feats and "universal" in feats and score >= 8

def _run(*args):
    import subprocess, sys
    from nontheorems.registry import ROOT
    p = subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True, timeout=300)
    return p.returncode, p.stdout + p.stderr

def test_scan_strips_emails():
    from nontheorems.scan import statements
    st = statements("Conjecture 1. Every graph G has a property. Contact: a.b@uni.edu.cn for details.")
    assert st and "@" not in st[0]["statement"] and "[email]" in st[0]["statement"]

def test_index_dedupes(tmp_path):
    import json, csv
    from nontheorems.scan import index
    f = tmp_path / "s.jsonl"
    rows = [{"arxiv": "1", "label": "Conjecture 2", "score": 5}, {"arxiv": "1", "label": "Conjecture 2", "score": 5},
            {"arxiv": "2", "label": "Problem", "score": 3, "settled": "refuted"}]
    f.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf8")
    assert index([f], tmp_path / "i.csv") == 2
    assert list(csv.reader(open(tmp_path / "i.csv", encoding="utf8")))[2] == ["2", "Problem", "3", "refuted"]

def test_425e_check_accepts_a_graph_that_satisfies_the_bound():
    # the 4-cycle C4 satisfies the bound, so the checker must not report a counterexample
    code, out = _run("verify/check_425e.py", "Cr")
    assert code == 0 and "5>4 True" not in out

def test_graph_poset_check_known_answer():
    # the path on 3 vertices: one connected class of each order 1, 2, 3
    code, out = _run("verify/check_graph_poset.py", "Bg")
    assert code == 0 and "[1, 1, 1]" in out

def test_a083020_check():
    code, out = _run("verify/check_a083020.py")
    assert code == 0 and "n = 18 mod 60" in out

def test_certificates_cover_every_headline():
    from nontheorems.registry import load
    from nontheorems.tables import certificate_pages
    entries = load(); pages = certificate_pages(entries)
    for e in entries:
        if e.get("headline"):
            page = pages[e["id"] + ".md"]
            assert "| **Review** | " in page and f"verify {e['id']}" in page and e["statement"] in page

if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f(); print("ok", k)


def test_families_find_the_binary_tree_counterexample():
    # Cazenave (arXiv 2611.03879): R <= diam * mu1 fails on the complete binary tree with 255 vertices.
    from nontheorems.families import kary_tree, families
    from nontheorems import invariants as I
    adj = kary_tree(2, 7)
    assert len(adj) == 255 and I.violates("R <= diam*mu1", 255, adj)
    assert not I.violates("R <= diam*mu1", 15, kary_tree(2, 3))
    names = {name for name, n, _ in families(40)}
    assert {"P40", "T2^4", "Q5", "spider3x13", "dumbbell5+30"} <= names


def test_equality_on_even_paths_is_not_a_violation():
    # Caporossi-Hansen: R = rad + sqrt(2) - 3/2 holds with equality on even paths; floating point must not flag it.
    from nontheorems.families import path
    from nontheorems import invariants as I
    for n in (4, 10, 56):
        assert not I.violates("R >= rad + sqrt(2) - 3/2", n, path(n))
    assert I.violates("R >= rad + sqrt(2) - 1.4", 10, path(10))
