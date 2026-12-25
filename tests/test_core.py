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

def test_anneal_toy():
    best, v = anneal.anneal(0, lambda s: -(s - 7) ** 2, lambda s, r: s + r.choice((-1, 1)), steps=3000, seed=1)
    assert best == 7 and v == 0

def test_registry_valid_and_tables():
    e = registry.load()
    assert registry.validate(e) == []
    t = tables.results_table(e)
    assert t.count("\n") >= 2 and "Unimodal" in t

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

if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f(); print("ok", k)
