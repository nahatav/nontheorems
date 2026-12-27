"""Check that the ring R_3(B) has no connected 9-partition (arXiv 2612.40746, the block B of its s = 4 example).

B is two copies of K4 minus an edge, whose degree-2 vertices are joined in pairs to two new vertices u and v. R_3(B)
is three copies of B with v of each joined to u of the next: a cubic, 2-edge-connected graph with 30 vertices and 45
edges. The script builds it, compares it with the graph6 string given, lists every connected subgraph with s edges, and
decides by exhaustive exact cover whether some of them partition the edge set.

usage: python verify/check_spartition.py GRAPH6 S [S ...]"""
import sys


def ring_of_blocks(k):
    edges = []
    for i in range(k):
        o = 10 * i
        for d in (0, 4):   # K4 minus the edge (a, b) on a, b, c, d = o+d .. o+d+3
            a, b, c, e = o + d, o + d + 1, o + d + 2, o + d + 3
            edges += [(a, c), (a, e), (b, c), (b, e), (c, e)]
        u, v = o + 8, o + 9
        edges += [(u, o), (u, o + 4), (v, o + 1), (v, o + 5), (v, (o + 18) % (10 * k))]
    return 10 * k, sorted(tuple(sorted(e)) for e in edges)


def from_graph6(s):
    n = ord(s[0]) - 63
    bits = [(ord(ch) - 63) >> (5 - k) & 1 for ch in s[1:] for k in range(6)]
    pairs = [(i, j) for j in range(1, n) for i in range(j)]
    return n, sorted(p for p, b in zip(pairs, bits) if b)


def two_edge_connected(n, edges):
    def connected(skip):
        adj = {v: [] for v in range(n)}
        for t, (a, b) in enumerate(edges):
            if t != skip:
                adj[a].append(b)
                adj[b].append(a)
        seen, st = {0}, [0]
        while st:
            for y in adj[st.pop()]:
                if y not in seen:
                    seen.add(y)
                    st.append(y)
        return len(seen) == n
    return connected(-1) and all(connected(t) for t in range(len(edges)))


def partition_exists(edges, s):
    m = len(edges)
    touch = [[f for f in range(m) if f != e and set(edges[e]) & set(edges[f])] for e in range(m)]
    sets = {1 << e for e in range(m)}
    for _ in range(s - 1):   # grow connected edge sets one adjacent edge at a time
        sets = {S | 1 << f for S in sets for e in range(m) if S >> e & 1 for f in touch[e] if not S >> f & 1}
    by_low = {}
    for S in sets:
        by_low.setdefault((S & -S).bit_length() - 1, []).append(S)
    full, dead = (1 << m) - 1, set()

    def cover(used):
        if used == full:
            return True
        if used in dead:
            return False
        low = (~used & (used + 1)).bit_length() - 1
        if any(S & used == 0 and cover(used | S) for S in by_low.get(low, [])):
            return True
        dead.add(used)
        return False

    return len(sets), cover(0)


def main():
    g6, svals = sys.argv[1], [int(x) for x in sys.argv[2:]]
    n, edges = ring_of_blocks(3)
    same = (n, edges) == from_graph6(g6)
    deg = [sum(v in e for e in edges) for v in range(n)]
    print(f"R_3(B) matches {g6}: {same}; vertices {n}, edges {len(edges)}, cubic {set(deg) == {3}}, "
          f"2-edge-connected {two_edge_connected(n, edges)}")
    for s in svals:
        count, ok = partition_exists(edges, s)
        print(f"s = {s}: {count} connected {s}-edge subgraphs; partition into them exists: {ok}")


if __name__ == "__main__":
    main()
