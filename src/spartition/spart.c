/* Connected s-partitions of edge sets (Junger, Reinelt and Pulleyblank 1985).

   An s-partition of a graph G splits E(G) into the edge sets of connected subgraphs, all with s edges except at most
   one, which has the remaining m mod s edges when s does not divide m. Conjecture (JRP): every 3-edge-connected graph
   has an s-partition for every s >= 1. Known: s = 2 for connected graphs with m even (Kotzig), s = 3 for 2-edge-connected
   graphs, s = 4 for 3-edge-connected graphs, every s for 4-edge-connected graphs.

   Reads graph6 lines on stdin and decides, for every s in [smin, smax] with s < m, whether an s-partition exists.
   usage: spart LAMBDA SMIN SMAX [div]
     LAMBDA  keep only graphs whose edge connectivity is at least LAMBDA (1, 2 or 3)
     div     only test s dividing m
   Prints "FAIL s graph6" for every graph and s without an s-partition, and a summary line on stderr.
   Graphs with more than 63 edges are skipped and counted; compiled with -DWIDE, graphs with up to 127 edges and
   127 vertices are handled. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifdef WIDE
typedef unsigned __int128 u64;
#define MAXM 128
static inline int ctz(u64 x) { uint64_t lo = (uint64_t)x; return lo ? __builtin_ctzll(lo) : 64 + __builtin_ctzll((uint64_t)(x >> 64)); }
static inline int popc(u64 x) { return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64)); }
static inline uint64_t fold(u64 x) { return (uint64_t)x ^ ((uint64_t)(x >> 64) * 0xC2B2AE3D27D4EB4FULL); }
#else
typedef uint64_t u64;
#define MAXM 64
#define ctz __builtin_ctzll
#define popc __builtin_popcountll
#define fold(x) (x)
#endif
#define BIT(i) ((u64)1 << (i))
static int n, m, eu[MAXM], ev[MAXM];
static u64 adj[MAXM];            /* edges sharing an end with edge i */
static int S, R;               /* part size, remainder (0 if s | m) */
static long long nodes;

/* failed states: hash set of (unassigned mask, remainder pending) */
#define HBITS 20
static u64 hkey[1 << HBITS];
static unsigned hgen[1 << HBITS], gen = 1;
static int hseen(u64 k) {
    unsigned h = (unsigned)((fold(k) * 0x9E3779B97F4A7C15ULL) >> (64 - HBITS));
    for (int p = 0; p < 64; p++, h = (h + 1) & ((1 << HBITS) - 1)) {
        if (hgen[h] != gen) return 0;
        if (hkey[h] == k) return 1;
    }
    return 0;
}
static void hput(u64 k) {
    unsigned h = (unsigned)((fold(k) * 0x9E3779B97F4A7C15ULL) >> (64 - HBITS));
    for (int p = 0; p < 64; p++, h = (h + 1) & ((1 << HBITS) - 1))
        if (hgen[h] != gen) { hgen[h] = gen; hkey[h] = k; return; }
}

static u64 component(u64 U, int start) {   /* edges of U reachable from edge start through shared ends */
    u64 c = BIT(start), fr = c;
    while (fr) {
        int i = ctz(fr);
        fr &= fr - 1;
        u64 nb = adj[i] & U & ~c;
        c |= nb;
        fr |= nb;
    }
    return c;
}

/* every edge component of U must split: sizes = 0 mod S, except one component = R mod S when the remainder part is
   still pending (R > 0) */
static int feasible(u64 U, int rem) {
    int odd = 0;
    while (U) {
        u64 c = component(U, ctz(U));
        U &= ~c;
        int k = popc(c) % S;
        if (k == 0) continue;
        if (rem && k == R && !odd) { odd = 1; continue; }
        return 0;
    }
    return !rem || odd || R == 0;
}

static int solve(u64 U, int rem);

/* enumerate connected edge sets of size k containing root (the lowest edge of U), each exactly once (ESU) */
static int extend(u64 sub, u64 ext, u64 nbr, int size, int k, u64 U, int rem, int usedrem) {
    if (size == k) {
        u64 U2 = U & ~sub;
        int r2 = usedrem ? 0 : rem;
        if (!feasible(U2, r2)) return 0;
        return solve(U2, r2);
    }
    while (ext) {
        int w = ctz(ext);
        ext &= ext - 1;
        u64 excl = adj[w] & U & ~sub & ~nbr & ~BIT(w);
        if (extend(sub | BIT(w), ext | excl, nbr | adj[w], size + 1, k, U, rem, usedrem)) return 1;
    }
    return 0;
}

static int solve(u64 U, int rem) {
    nodes++;
    if (!U) return 1;
    u64 key = U ^ ((u64)rem << (MAXM - 1));
    if (hseen(key)) return 0;
    int root = ctz(U);
    u64 r1 = BIT(root), ext = adj[root] & U & ~r1, nbr = adj[root] | r1;
    int pop = popc(U);
    if (pop >= S && (pop - (rem ? R : 0)) >= S)
        if (extend(r1, ext, nbr, 1, S, U, rem, 0)) return 1;
    if (rem && extend(r1, ext, nbr, 1, R, U, rem, 1)) return 1;
    hput(key);
    return 0;
}

static int connected_without(u64 removed) {   /* is the graph connected after deleting the edges in removed? */
    int seen[MAXM] = {0}, stack[MAXM], sp = 0, cnt = 1;
    seen[0] = 1;
    stack[sp++] = 0;
    while (sp) {
        int x = stack[--sp];
        for (int i = 0; i < m; i++) {
            if (removed >> i & 1) continue;
            int y = eu[i] == x ? ev[i] : ev[i] == x ? eu[i] : -1;
            if (y >= 0 && !seen[y]) { seen[y] = 1; cnt++; stack[sp++] = y; }
        }
    }
    return cnt == n;
}

static int edge_conn_at_least(int lam) {
    if (!connected_without(0)) return 0;
    if (lam >= 2) for (int i = 0; i < m; i++) if (!connected_without(BIT(i))) return 0;
    if (lam >= 3)
        for (int i = 0; i < m; i++)
            for (int j = i + 1; j < m; j++) if (!connected_without(BIT(i) | BIT(j))) return 0;
    return 1;
}

static int parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s;
    if (*p == '>') p += 10;
    if (*p == 126) { n = ((p[1] - 63) << 12) | ((p[2] - 63) << 6) | (p[3] - 63); p += 4; }
    else n = *p++ - 63;
    if (n >= MAXM) return -1;
    int bit = 0, k = 0;
    m = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            if (bit == 0) { k = *p++ - 63; bit = 6; }
            bit--;
            if (k >> bit & 1) {
                if (m == MAXM - 1) return -1;
                eu[m] = i; ev[m] = j; m++;
            }
        }
    for (int a = 0; a < m; a++) {
        adj[a] = 0;
        for (int b = 0; b < m; b++)
            if (a != b && (eu[a] == eu[b] || eu[a] == ev[b] || ev[a] == eu[b] || ev[a] == ev[b])) adj[a] |= BIT(b);
    }
    return 0;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: spart LAMBDA SMIN SMAX [div]\n"); return 2; }
    int lam = atoi(argv[1]), smin = atoi(argv[2]), smax = atoi(argv[3]), div = argc > 4 && !strcmp(argv[4], "div");
    char line[8192];
    long long graphs = 0, kept = 0, tests = 0, fails = 0, big = 0;
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0;
        if (!line[0]) continue;
        graphs++;
        if (parse_g6(line) < 0) { big++; continue; }
        if (!edge_conn_at_least(lam)) continue;
        kept++;
        for (S = smin; S <= smax && S < m; S++) {
            if (div && m % S) continue;
            R = m % S;
            tests++;
            gen++;
            if (gen == 0) { memset(hgen, 0, sizeof hgen); gen = 1; }
            u64 all = BIT(m) - 1;
            if (!solve(all, R != 0)) { fails++; printf("FAIL %d %s\n", S, line); fflush(stdout); }
        }
    }
    fprintf(stderr, "# graphs=%lld kept=%lld tests=%lld fails=%lld skipped_big=%lld nodes=%lld\n", graphs, kept, tests, fails,
            big, nodes);
    return 0;
}
