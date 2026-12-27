"""Second, independent check of spart.c for larger graphs: s-partitions as an exact cover problem.

Lists every connected s-edge subgraph by growing edge sets one adjacent edge at a time (kept as frozensets, so each
appears once), then covers the lowest uncovered edge first, with a table of failed states, to decide whether some of them partition E(G). Only s dividing |E| is
handled. Shares no code with spart.c.
usage: python3 xcover.py S < graphs.g6     prints "graph6 s pieces partition" with the partition found, or "NONE"."""
import sys


def parse(s):
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        bits += [(v >> (5 - k)) & 1 for k in range(6)]
    edges, t = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]:
                edges.append((i, j))
            t += 1
    return n, edges


def connected_sets(edges, s):
    m = len(edges)
    nb = [set() for _ in range(m)]
    for a in range(m):
        for b in range(a + 1, m):
            if set(edges[a]) & set(edges[b]):
                nb[a].add(b)
                nb[b].add(a)
    level = {frozenset([e]) for e in range(m)}
    for _ in range(s - 1):
        nxt = set()
        for S in level:
            border = set().union(*(nb[e] for e in S)) - S
            for f in border:
                nxt.add(S | {f})
        level = nxt
    return list(level)


def exact_cover(universe, sets):
    """Cover the lowest uncovered element first, remembering covered sets that already failed."""
    universe = list(universe)
    full = (1 << len(universe)) - 1
    masks = [sum(1 << u for u in S) for S in sets]
    by_low = {u: [] for u in universe}
    for i, mk in enumerate(masks):
        by_low[min(sets[i])].append(i)   # a set can only be chosen when its lowest element is the lowest uncovered one
    failed, sol = set(), []

    def go(covered):
        if covered == full:
            return True
        if covered in failed:
            return False
        low = (~covered & (covered + 1)).bit_length() - 1
        for i in by_low[low]:
            if masks[i] & covered == 0:
                sol.append(i)
                if go(covered | masks[i]):
                    return True
                sol.pop()
        failed.add(covered)
        return False

    return [sets[i] for i in sol] if go(0) else None


def exact_cover_x(universe, sets):
    X = {u: set() for u in universe}
    for i, S in enumerate(sets):
        for u in S:
            X[u].add(i)
    sol = []

    def select(i):
        cols = []
        for u in sets[i]:
            for k in X[u]:
                for v in sets[k]:
                    if v != u:
                        X[v].discard(k)
            cols.append(X.pop(u))
        return cols

    def deselect(i, cols):
        for u in reversed(list(sets[i])):
            X[u] = cols.pop()
            for k in X[u]:
                for v in sets[k]:
                    if v != u:
                        X[v].add(k)

    def search():
        if not X:
            return True
        u = min(X, key=lambda c: len(X[c]))
        for i in list(X[u]):
            sol.append(i)
            cols = select(i)
            if search():
                return True
            deselect(i, cols)
            sol.pop()
        return False

    return [sets[i] for i in sol] if search() else None


def main():
    s = int(sys.argv[1])
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        n, edges = parse(line)
        if len(edges) % s:
            print(line, s, "skipped: s does not divide m")
            continue
        sets = [tuple(sorted(S)) for S in connected_sets(edges, s)]
        part = exact_cover(range(len(edges)), sets)
        if part is None:
            print(line, s, len(sets), "NONE")
        else:
            print(line, s, len(sets), "PARTITION", [[edges[e] for e in S] for S in part])
        sys.stdout.flush()


if __name__ == "__main__":
    main()
