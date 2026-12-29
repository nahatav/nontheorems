"""Rewrites AutoGraphForge statements as plain sentences for notes/autographforge.md.
usage: python notes/figures/agf_readable.py   (reads the table in problems/autographforge.md)"""
import re
TOK = re.compile(r"\s*(⇒|∧|&|¬|≤|<|≥|>|=|\+|·|\(|\)|-?\d+(?:/\d+)?(?:\.\d+)?|[A-Za-z][A-Za-z0-9 ]*[A-Za-z0-9]|[A-Za-z])")
PRED = {"claw free": "claw-free", "K 4 free": "K₄-free", "triangle free": "triangle-free", "C 4 free": "C₄-free", "eulerian": "Eulerian"}
CAP = [("roman", "Roman"), ("laplacian", "Laplacian")]

def tokens(s):
    out, i = [], 0
    while i < len(s):
        m = TOK.match(s, i)
        if not m: raise ValueError(f"cannot read {s[i:]!r} in {s!r}")
        out.append(m.group(1).strip()); i = m.end()
    return [t for t in out if t]

class P:
    def __init__(s, t): s.t, s.i = t, 0
    def peek(s): return s.t[s.i] if s.i < len(s.t) else None
    def eat(s, x=None):
        t = s.peek(); assert x is None or t == x, (x, t, s.t); s.i += 1; return t
    def imp(s):
        a = s.conj()
        if s.peek() == "⇒": s.eat(); return ("imp", a, s.conj())
        return a
    def conj(s):
        xs = [s.neg()]
        while s.peek() in ("∧", "&"): s.eat(); xs.append(s.neg())
        return xs[0] if len(xs) == 1 else ("and", xs)
    def neg(s):
        if s.peek() == "¬": s.eat(); return ("not", s.neg())
        return s.cmp()
    def cmp(s):
        a = s.add()
        if s.peek() in ("≤", "<", "≥", ">", "="): op = s.eat(); return ("cmp", op, a, s.add())
        return a
    def add(s):
        xs = [s.mul()]
        while s.peek() == "+": s.eat(); xs.append(s.mul())
        return xs[0] if len(xs) == 1 else ("add", xs)
    def mul(s):
        xs = [s.atom()]
        while s.peek() == "·": s.eat(); xs.append(s.atom())
        return xs[0] if len(xs) == 1 else ("mul", xs)
    def atom(s):
        t = s.eat()
        if t == "(":
            e = s.imp(); s.eat(")"); return e
        return ("num", t) if re.fullmatch(r"-?\d.*", t) else ("name", t)

def num(t):
    if "/" in t: return t
    f = float(t); return str(int(f)) if f == int(f) else t

def ex(e):
    k = e[0]
    if k == "num": return num(e[1])
    if k == "name": return e[1]
    if k == "mul": return " · ".join(ex(x) for x in e[1])
    if k == "add":
        out = ex(e[1][0])
        for x in e[1][1:]:
            s = ex(x); out += f" − {s[1:]}" if s.startswith("-") else f" + {s}"
        return out
    raise ValueError(e)

def prop(e):
    k = e[0]
    if k == "name": return "G is " + PRED.get(e[1], e[1])
    if k == "not" and e[1][0] == "name": return "G is not " + PRED.get(e[1][1], e[1][1])
    if k == "and":
        names = [x for x in e[1] if x[0] == "name"]
        if len(names) == len(e[1]): return "G is " + " and ".join(PRED.get(x[1], x[1]) for x in names)
        return " and ".join(prop(x) for x in e[1])
    if k == "cmp": return f"{ex(e[2])} {e[1]} {ex(e[3])}"
    if k == "not": return "not (" + prop(e[1]) + ")"
    raise ValueError(e)

def sentence(s):
    for a, b in CAP: s = s.replace(a, b)
    e = P(tokens(s)).imp()
    if e[0] == "imp": return f"If {prop(e[1])}, then {prop(e[2])}."
    return prop(e)[0].upper() + prop(e)[1:] + "."

def value(v):
    for a, b in CAP: v = v.replace(a, b)
    v = v.replace("…", "")
    if v.count("[") > v.count("]"): v += "]"
    def f(m):
        x = float(m.group(0)); return str(int(round(x))) if abs(x - round(x)) < 1e-4 else f"{x:.4g}"
    v = re.sub(r"\d+\.\d+", f, v)
    return re.sub(r",(?=\S)", ", ", v).replace(";", ";")

if __name__ == "__main__":
    src = open("problems/autographforge.md", encoding="utf8").read()
    rows = []
    for l in src.splitlines():
        if re.match(r"\| `[0-9a-f]{8}`†? \|", l):
            c = [x.strip() for x in l.strip("|").split("|")]
            rows.append((c[0], sentence(c[1]), c[2], value(c[-1])))
    page = open("notes/autographforge.md", encoding="utf8").read()
    head, tail = page.split("| ID |")[0], "\n</details>\n"
    body = "| ID | Statement | Vertices | Values on the graph found |\n|---|---|---|---|\n"
    body += "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows) + "\n"
    open("notes/autographforge.md", "w", encoding="utf8", newline="\n").write(head + body + tail)
    print(len(rows), "rows written")
