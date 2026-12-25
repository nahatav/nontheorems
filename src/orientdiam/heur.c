/* Conjecture in Section 6 of arXiv 2612.40225: a simple Hamiltonian graph of order n and minimum degree delta has
   oriented diameter od(G) <= floor(3n/(delta+1)).  Reads graph6 (n <= 16) on stdin; for each graph looks for a strong
   orientation of diameter <= B = floor(3n/(delta+1)) by local search from a DFS (Robbins) orientation.  A graph where none
   is found and that has no bridge (a Hamiltonian graph has none) is printed as "OPEN <graph6> B" for the exact check
   (src/orientdiam/exact.py); graphs with a bridge are only counted.  Prints a summary at the end. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 16
static int n, m, eu[MX*MX], ev[MX*MX], dir[MX*MX], B; static unsigned adj[MX], out[MX];
static unsigned long long rs = 88172645463325252ULL;
static unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)rs; }
static void build(void) { memset(out, 0, sizeof out); for (int e = 0; e < m; e++) { if (dir[e]) out[eu[e]] |= 1u << ev[e]; else out[ev[e]] |= 1u << eu[e]; } }
static int score(int *diam) {            /* pairs farther than B apart (or unreachable); diam = max distance, n if not strong */
    int bad = 0, dm = 0; unsigned all = (1u << n) - 1;
    for (int s = 0; s < n; s++) {
        unsigned seen = 1u << s, fr = seen; int t = 0;
        while (seen != all && fr) {
            unsigned nf = 0; for (unsigned f = fr; f; f &= f - 1) nf |= out[__builtin_ctz(f)];
            nf &= ~seen; if (!nf) break; seen |= nf; fr = nf; t++;
            if (t == B) bad += __builtin_popcount(all & ~seen);
        }
        if (seen != all) { dm = n; if (t < B) bad += __builtin_popcount(all & ~seen); }
        else if (t > dm) dm = t;
    }
    *diam = dm; return bad;
}
static int has_bridge(void) {
    for (int e = 0; e < m; e++) {
        unsigned seen = 1, fr = 1, all = (1u << n) - 1;
        while (fr) { unsigned nf = 0; for (unsigned f = fr; f; f &= f - 1) { int v = __builtin_ctz(f); unsigned a = adj[v];
                if (v == eu[e]) a &= ~(1u << ev[e]); if (v == ev[e]) a &= ~(1u << eu[e]); nf |= a; }
            nf &= ~seen; seen |= nf; fr = nf; }
        if (seen != all) return 1;
    }
    return 0;
}
static int vis[MX], dep[MX];
static void dfs(int v, int d) { vis[v] = 1; dep[v] = d;
    for (int e = 0; e < m; e++) { int w = eu[e] == v ? ev[e] : ev[e] == v ? eu[e] : -1; if (w < 0 || dir[e] >= 0) continue;
        if (!vis[w]) { dir[e] = (eu[e] == v); dfs(w, d + 1); } else dir[e] = (eu[e] == v) ? 0 : 1; } }  /* back edge: towards ancestor */
int main(int argc, char **argv) {
    char line[256]; long cnt = 0, open = 0, tight = 0, bridged = 0; int iters = argc > 1 ? atoi(argv[1]) : 4000;
    long byd[MX][MX] = {{0}}, tightd[MX][MX] = {{0}};
    while (fgets(line, sizeof line, stdin)) {
        char *p = line; n = *p++ - 63; memset(adj, 0, sizeof adj); m = 0; int k = 6, c = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { if (k == 6) { c = *p++ - 63; k = 0; }
            if (c & (32 >> k)) { adj[i] |= 1u << j; adj[j] |= 1u << i; eu[m] = i; ev[m] = j; m++; } k++; }
        int delta = n; for (int v = 0; v < n; v++) { int d = __builtin_popcount(adj[v]); if (d < delta) delta = d; }
        B = 3 * n / (delta + 1); cnt++; byd[n][delta]++;
        int best = 1 << 30, bd = n, ok = 0;
        for (int rep = 0; rep < 4 && !ok; rep++) {
            for (int e = 0; e < m; e++) dir[e] = -1; memset(vis, 0, sizeof vis); dfs(rnd() % n, 0);
            for (int e = 0; e < m; e++) if (rep && rnd() % 4 == 0) dir[e] ^= 1;  /* later restarts start perturbed */
            build(); int dm; int s = score(&dm); best = s; bd = dm;
            for (int it = 0; it < iters && best > 0; it++) {
                int e = rnd() % m; dir[e] ^= 1; build(); s = score(&dm);
                if (s <= best) { best = s; bd = dm; } else { dir[e] ^= 1; }
            }
            if (best == 0) ok = 1;
        }
        if (!ok && has_bridge()) bridged++;
        else if (!ok) { open++; line[strcspn(line, "\n")] = 0; printf("OPEN %s %d\n", line, B); fflush(stdout); }
        else if (bd == B) { tight++; tightd[n][delta]++; }
    }
    printf("graphs %ld open %ld with-bridge %ld found-diameter-equal-to-B %ld\n", cnt, open, bridged, tight);
    for (int a = 0; a < MX; a++) for (int d = 0; d < MX; d++) if (byd[a][d]) printf("n=%d delta=%d B=%d graphs %ld tight %ld\n", a, d, 3*a/(d+1), byd[a][d], tightd[a][d]);
    return 0;
}
