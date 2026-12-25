"""Describe a counterexample as clauses and ask a SAT solver for one.

    from nontheorems.sat import CNF
    f = CNF()
    x = [f.var() for _ in range(5)]
    f.exactly(x, 2)                       # cardinality constraints by sequential counters
    f.add([-x[0], -x[1]])
    model = f.solve()                     # a set of true variables, or None if unsatisfiable

Solving uses PySAT if it is installed, otherwise the first of cadical, kissat or minisat found on the PATH.
An UNSAT answer is only as trustworthy as the solver; for claims of minimality, also check a proof certificate (DRAT)."""
import os, shutil, subprocess, tempfile

class CNF:
    def __init__(self):
        self.n, self.clauses = 0, []

    def var(self):
        self.n += 1
        return self.n

    def add(self, clause):
        self.clauses.append(list(clause))

    def at_least(self, xs, k=1):
        if k == 1:
            self.add(xs)
        else:
            self.at_most([-x for x in xs], len(xs) - k)

    def at_most(self, xs, k):
        """Sinz's sequential counter: s[i][j] means at least j+1 of xs[0..i] are true."""
        n = len(xs)
        if k >= n:
            return
        if k == 0:
            for x in xs:
                self.add([-x])
            return
        s = [[self.var() for _ in range(k)] for _ in range(n)]
        self.add([-xs[0], s[0][0]])
        for j in range(1, k):
            self.add([-s[0][j]])
        for i in range(1, n):
            self.add([-xs[i], s[i][0]]); self.add([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.add([-xs[i], -s[i - 1][j - 1], s[i][j]]); self.add([-s[i - 1][j], s[i][j]])
            self.add([-xs[i], -s[i - 1][k - 1]])

    def exactly(self, xs, k):
        self.at_most(xs, k); self.at_least(xs, k) if k else None

    def dimacs(self):
        return f"p cnf {self.n} {len(self.clauses)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in self.clauses)

    def solve(self, solver=None):
        try:
            from pysat.solvers import Solver
            with Solver(name="cadical153", bootstrap_with=self.clauses) as s:
                return {v for v in s.get_model() if v > 0} if s.solve() else None
        except ImportError:
            pass
        exe = solver or next((s for s in ("cadical", "kissat", "minisat") if shutil.which(s)), None)
        if not exe:
            raise FileNotFoundError("no SAT solver found: pip install python-sat, or install cadical or kissat")
        with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
            f.write(self.dimacs()); path = f.name
        try:
            p = subprocess.run([exe, path] if exe != "minisat" else [exe, path, path + ".out"], capture_output=True, text=True)
            if exe == "minisat":
                lines = open(path + ".out").read().split("\n")
                return {int(t) for t in lines[1].split() if int(t) > 0} if lines[0] == "SAT" else None
            if "s UNSATISFIABLE" in p.stdout:
                return None
            return {int(t) for line in p.stdout.splitlines() if line.startswith("v ") for t in line[2:].split() if int(t) > 0}
        finally:
            for q in (path, path + ".out"):
                if os.path.exists(q):
                    os.remove(q)
