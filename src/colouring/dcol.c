/* D-colourings (arXiv 2606.06831, Conjecture 1.4): every graph of maximum degree D has a proper edge colouring with
 * C(D+1, 2) colours in which every diamond (K4 minus an edge) is rainbow.
 *
 * Two edges must differ iff they share a vertex, or they are disjoint and at least 3 of the 4 pairs between their
 * ends are edges (then they are opposite edges of a diamond). So the D-chromatic index is the chromatic number of
 * this conflict graph on E(G). For every input graph (graph6 on stdin) with D >= 1 and more than C(D+1,2) edges
 * (fewer edges colour trivially), DSatur backtracking decides whether k = C(D+1,2) colours suffice and whether
 * k - 1 do. Prints VIOL lines for graphs needing more than k colours, and per-degree counts.
 *
 * Usage: dcol [maxdeg-filter]   (0 or absent: all degrees)
 *        dcol exact            print each graph with its exact D-chromatic index (control mode)
 * A search that passes NODE_LIMIT nodes prints UNDECIDED with the graph and the run goes on (an undecided k - 1 test
 * only affects the TIGHT count; an undecided k test must be settled separately).
 * Controls: K_{D+1} needs exactly C(D+1,2) colours (every two edges conflict).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <setjmp.h>
#define MAXN 32
#define MAXM 256
typedef unsigned long long u64;

static int n, m, eu[MAXM], ev[MAXM];
static u64 adj[MAXN];
static u64 conf[MAXM][MAXM / 64];
static int col[MAXM], K;
static long long nodes;
static jmp_buf giveup;               /* taken when one colouring search exceeds NODE_LIMIT */
#define NODE_LIMIT 200000000LL

static int decode(const char *s) {
    n = s[0] - 63;
    if (n < 1 || n > MAXN) return 0;
    memset(adj, 0, sizeof adj);
    int k = 0; const char *p = s + 1; int bits = 0, x = 0;
    for (int j = 1; j < n; j++)
        for (int i = 0; i < j; i++) {
            if (bits == 0) { x = *p++ - 63; bits = 6; }
            bits--;
            if ((x >> bits) & 1) { adj[i] |= 1ULL << j; adj[j] |= 1ULL << i; }
            k++;
        }
    return 1;
}

static int conflict(int e, int f) {
    int a = eu[e], b = ev[e], c = eu[f], d = ev[f];
    if (a == c || a == d || b == c || b == d) return 1;
    int cross = ((adj[a] >> c) & 1) + ((adj[a] >> d) & 1) + ((adj[b] >> c) & 1) + ((adj[b] >> d) & 1);
    return cross >= 3;
}

/* DSatur backtracking: can the conflict graph be coloured with K colours? */
static int colour_rec(int done) {
    if (done == m) return 1;
    if (++nodes > NODE_LIMIT) longjmp(giveup, 1);
    /* pick uncoloured edge with most distinct neighbouring colours, ties by degree */
    int best = -1, bs = -1, bd = -1;
    u64 bused = 0;
    for (int e = 0; e < m; e++) {
        if (col[e] >= 0) continue;
        u64 used = 0; int deg = 0;
        for (int f = 0; f < m; f++)
            if ((conf[e][f >> 6] >> (f & 63)) & 1) { if (col[f] >= 0) used |= 1ULL << col[f]; else deg++; }
        int s = __builtin_popcountll(used);
        if (s > bs || (s == bs && deg > bd)) { best = e; bs = s; bd = deg; bused = used; }
    }
    if (bs >= K) return 0;
    int maxc = -1;
    for (int f = 0; f < m; f++) if (col[f] > maxc) maxc = col[f];
    for (int c = 0; c < K && c <= maxc + 1; c++) {
        if ((bused >> c) & 1) continue;
        col[best] = c;
        if (colour_rec(done + 1)) return 1;
        col[best] = -1;
    }
    return 0;
}

static int colourable(int k) {   /* 1 yes, 0 no; longjmps to giveup if undecided */
    K = k; nodes = 0;
    for (int e = 0; e < m; e++) col[e] = -1;
    return colour_rec(0);
}

int main(int argc, char **argv) {
    int exact = argc > 1 && strcmp(argv[1], "exact") == 0;
    int filt = argc > 1 && !exact ? atoi(argv[1]) : 0;
    static char line[4096];
    long long tot[MAXN] = {0}, tested[MAXN] = {0}, tight[MAXN] = {0}, viol[MAXN] = {0}, undec[MAXN] = {0};
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0;
        if (!decode(line)) continue;
        int D = 0;
        for (int i = 0; i < n; i++) { int d = __builtin_popcountll(adj[i]); if (d > D) D = d; }
        if (D < 1 || (filt && D != filt)) continue;
        tot[D]++;
        m = 0;
        for (int i = 0; i < n; i++)
            for (int j = i + 1; j < n; j++)
                if ((adj[i] >> j) & 1) { eu[m] = i; ev[m] = j; m++; }
        int k = D * (D + 1) / 2;
        if (exact) {
            memset(conf, 0, sizeof conf);
            for (int e = 0; e < m; e++)
                for (int f = 0; f < m; f++)
                    if (e != f && conflict(e, f)) conf[e][f >> 6] |= 1ULL << (f & 63);
            int c = 1;
            while (!colourable(c)) c++;
            printf("%s %d\n", line, c);
            continue;
        }
        if (m <= k) continue;
        if (k > 64) { fprintf(stderr, "k too large\n"); return 1; }
        memset(conf, 0, sizeof conf);
        for (int e = 0; e < m; e++)
            for (int f = 0; f < m; f++)
                if (e != f && conflict(e, f)) conf[e][f >> 6] |= 1ULL << (f & 63);
        tested[D]++;
        if (setjmp(giveup)) { undec[D]++; printf("UNDECIDED D=%d k=%d: %s\n", D, K, line); fflush(stdout); continue; }
        if (!colourable(k)) { viol[D]++; printf("VIOL D=%d needs more than %d colours: %s\n", D, k, line); fflush(stdout); }
        else if (!colourable(k - 1)) { tight[D]++; if (tight[D] <= 5) printf("TIGHT D=%d needs exactly %d: %s\n", D, k, line); }
    }
    for (int D = 1; D < MAXN; D++)
        if (tot[D])
            printf("maxdeg %d: graphs=%lld with m > C(D+1,2)=%lld | needing exactly C(D+1,2): %lld | violations: %lld | undecided: %lld\n",
                   D, tot[D], tested[D], tight[D], viol[D], undec[D]);
    return 0;
}
