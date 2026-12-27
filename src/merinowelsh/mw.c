/* Multiplicative Merino-Welsh inequality A(G) D(G) >= B(G)^2 for loopless bridgeless multigraphs (Conde and Merino),
   with A = T(2,0) acyclic orientations, D = T(0,2) totally cyclic orientations, B = T(1,1) spanning trees.
   Open for multigraphs; proved for simple graphs in arXiv 2612.39953.

   All three come from the random-cluster sum Z(q,v) = sum_S q^{k(S)} v^{|S|}, computed exactly by a DP over vertex
   subsets: C(X) = sum over connected spanning edge sets of G[X] of v^{|S|}, where a parallel class of size j contributes
   (1+v)^j - 1 when used. For connected G with n vertices,
     T(x,y) = (x-1)^{-1} (y-1)^{-n} Z((x-1)(y-1), y-1),
   so A = (-1)^n Z(-1,-1) and D = -Z(-1,1). B is the weighted matrix-tree determinant (Bareiss, exact).

   Reads graph6 lines (the underlying simple graph) and tries every multiplicity vector with entries in 1..J and at
   most E extra edges (sum of (j_e - 1)). Multigraphs with a bridge are skipped.
   usage: mw eval   reads "graph6 j1 j2 ..." lines and prints A, D, B for each.
   usage: mw J E [all]   prints "VIOL" lines for AD < B^2; "all" also prints, per simple graph, the minimum ratio.
   A summary with the overall minimum ratio goes to stderr. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef __int128 i128;
static int n, m, eu[64], ev[64], mult[64], J, E;
static long long tried, viol;
static double best = 1e300;
static char bestline[256];

static i128 Zdp(int v) {   /* Z(-1, v), v = +1 or -1 */
    static i128 tot[1 << 12], C[1 << 12];
    int N = 1 << n;
    i128 w[64];
    for (int e = 0; e < m; e++) {
        i128 p = 1;
        for (int k = 0; k < mult[e]; k++) p *= (1 + v);
        w[e] = p;   /* (1+v)^j : all subsets of the class */
    }
    for (int X = 1; X < N; X++) {
        i128 t = 1;
        for (int e = 0; e < m; e++)
            if ((X >> eu[e] & 1) && (X >> ev[e] & 1)) t *= w[e];
        tot[X] = t;
    }
    for (int X = 1; X < N; X++) {
        int low = X & -X;
        i128 c = tot[X];
        int rest = X ^ low;
        /* proper subsets Y of X containing low: Y = low | sub, sub a proper subset of rest */
        for (int sub = (rest - 1) & rest;; sub = (sub - 1) & rest) {
            int Y = low | sub;
            if (Y != X) c -= C[Y] * tot[X ^ Y];
            if (sub == 0) break;
        }
        C[X] = c;
    }
    /* Z = sum over set partitions of q^{blocks} prod C(block), q = -1: P(X) = sum_{Y containing low} (-1) C(Y) P(X\Y) */
    static i128 P[1 << 12];
    P[0] = 1;
    for (int X = 1; X < N; X++) {
        int low = X & -X, rest = X ^ low;
        i128 s = 0;
        for (int sub = rest;; sub = (sub - 1) & rest) {
            int Y = low | sub;
            s -= C[Y] * P[X ^ Y];
            if (sub == 0) break;
        }
        P[X] = s;
    }
    return P[N - 1];
}

static i128 trees(void) {   /* weighted Kirchhoff, Bareiss on the (n-1)x(n-1) minor */
    i128 a[16][16];
    memset(a, 0, sizeof a);
    for (int e = 0; e < m; e++) {
        int x = eu[e], y = ev[e], j = mult[e];
        a[x][x] += j; a[y][y] += j; a[x][y] -= j; a[y][x] -= j;
    }
    int k = n - 1;
    i128 prev = 1;
    for (int p = 0; p < k; p++) {
        if (a[p][p] == 0) {
            int r = p + 1;
            while (r < k && a[r][p] == 0) r++;
            if (r == k) return 0;
            for (int c = 0; c < k; c++) { i128 t = a[p][c]; a[p][c] = a[r][c]; a[r][c] = -t; }
        }
        for (int i = p + 1; i < k; i++)
            for (int j = p + 1; j < k; j++) a[i][j] = (a[i][j] * a[p][p] - a[i][p] * a[p][j]) / prev;
        prev = a[p][p];
    }
    return a[k - 1][k - 1];
}

static int isbridge[64];
static void findbridges(void) {   /* bridges of the simple graph: edge e with G - e disconnected */
    for (int e = 0; e < m; e++) {
        int seen = 1, fr = 1;
        while (fr) {
            int x = __builtin_ctz(fr);
            fr &= fr - 1;
            for (int f = 0; f < m; f++) {
                if (f == e) continue;
                int y = eu[f] == x ? ev[f] : ev[f] == x ? eu[f] : -1;
                if (y >= 0 && !(seen >> y & 1)) { seen |= 1 << y; fr |= 1 << y; }
            }
        }
        isbridge[e] = seen != (1 << n) - 1;
    }
}

static char cur[600];
static double gmin;
static void pr(i128 x) {
    char b[50]; int i = 49; b[i] = 0;
    int neg = x < 0; if (neg) x = -x;
    do { b[--i] = '0' + (int)(x % 10); x /= 10; } while (x);
    if (neg) b[--i] = '-';
    printf("%s", b + i);
}

static long long skipped;
static int total_edges(void) { int t = 0; for (int e = 0; e < m; e++) t += mult[e]; return t; }
static void eval(void) {
    if (total_edges() > 100) { skipped++; return; }   /* 2^100 times the Bell number of n stays inside 128 bits */
    tried++;
    i128 A = Zdp(-1);
    if (n & 1) A = -A;
    i128 D = -Zdp(1), B = trees();
    double r = (double)(A * D) / ((double)B * (double)B);
    if (r < gmin) gmin = r;
    if (A * D < B * B) {
        viol++;
        printf("VIOL %s mult", cur);
        for (int e = 0; e < m; e++) printf(" %d", mult[e]);
        printf(" A="); pr(A); printf(" D="); pr(D); printf(" B="); pr(B); printf("\n");
        fflush(stdout);
    }
    if (r < best) {
        best = r;
        int o = snprintf(bestline, sizeof bestline, "%s", cur);
        for (int e = 0; e < m && o < 240; e++) o += snprintf(bestline + o, sizeof bestline - o, " %d", mult[e]);
    }
}

static void rec(int e, int extra) {
    if (e == m) { eval(); return; }
    for (int j = isbridge[e] ? 2 : 1; j <= J && extra + j - 1 <= E; j++) {
        mult[e] = j;
        rec(e + 1, extra + j - 1);
    }
}

int main(int argc, char **argv) {
    if (argc < 3 && !(argc == 2 && !strcmp(argv[1], "eval"))) { fprintf(stderr, "usage: mw J E [all] | mw eval\n"); return 2; }
    int evalmode = !strcmp(argv[1], "eval");
    J = evalmode ? 0 : atoi(argv[1]); E = evalmode ? 0 : atoi(argv[2]);
    int all = argc > 3;
    char line[512];
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0;
        if (!line[0]) continue;
        const unsigned char *p = (const unsigned char *)line;
        n = *p++ - 63;
        if (n > 12 || n < 2) continue;
        int bit = 0, k = 0;
        m = 0;
        for (int j = 1; j < n; j++)
            for (int i = 0; i < j; i++) {
                if (bit == 0) { k = *p++ - 63; bit = 6; }
                bit--;
                if (k >> bit & 1) { eu[m] = i; ev[m] = j; m++; }
            }
        if (evalmode) {   /* "graph6 j1 j2 ...": print graph6, multiplicities, A, D, B */
            char *q = line + strcspn(line, " ");
            for (int e = 0; e < m; e++) mult[e] = (int)strtol(q, &q, 10);
            if (total_edges() > 100) { printf("SKIP %s\n", line); continue; }
            i128 A = Zdp(-1);
            if (n & 1) A = -A;
            i128 D = -Zdp(1), B = trees();
            printf("%.*s", (int)strcspn(line, " "), line);
            for (int e = 0; e < m; e++) printf(" %d", mult[e]);
            printf(" "); pr(A); printf(" "); pr(D); printf(" "); pr(B); printf("\n");
            continue;
        }
        findbridges();
        snprintf(cur, sizeof cur, "%s", line);
        gmin = 1e300;
        rec(0, 0);
        if (all && gmin < 1e299) printf("MIN %s %.9f\n", line, gmin);
    }
    if (!evalmode)
        fprintf(stderr, "# multigraphs=%lld violations=%lld skipped=%lld min_ratio=%.12f at %s\n", tried, viol, skipped, best,
                bestline);
    return 0;
}
