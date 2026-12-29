/* Shared graph invariants for n <= 16 (bitmask adjacency). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 32
typedef unsigned int set_t;
static int N;
static set_t ADJ[MAXN];
static int DEG[MAXN];
static int DIST[MAXN][MAXN];
static char G6[256];

static int parse_g6(const char *s) {
    const unsigned char *p = (const unsigned char *)s;
    int n = p[0] - 63; p++;
    N = n;
    for (int i = 0; i < n; i++) ADJ[i] = 0;
    int k = 0, bit = 0; int x = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) {
        if (bit == 0) { x = p[k++] - 63; bit = 6; }
        bit--;
        if ((x >> bit) & 1) { ADJ[i] |= 1u << j; ADJ[j] |= 1u << i; }
    }
    for (int i = 0; i < n; i++) DEG[i] = __builtin_popcount(ADJ[i]);
    return n;
}

static void distances(void) {
    for (int s = 0; s < N; s++) {
        for (int t = 0; t < N; t++) DIST[s][t] = -1;
        DIST[s][s] = 0; set_t seen = 1u << s, fr = 1u << s; int d = 0;
        while (fr) {
            set_t nf = 0; d++;
            for (set_t f = fr; f; f &= f - 1) nf |= ADJ[__builtin_ctz(f)];
            nf &= ~seen; seen |= nf;
            for (set_t f = nf; f; f &= f - 1) DIST[s][__builtin_ctz(f)] = d;
            fr = nf;
        }
    }
}

/* Jacobi eigenvalues of symmetric matrix a (n x n), returns ascending in w */
static void jacobi(int n, double a[MAXN][MAXN], double *w) {
    double v;
    for (int sweep = 0; sweep < 100; sweep++) {
        double off = 0;
        for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) off += a[i][j] * a[i][j];
        if (off < 1e-26) break;
        for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) {
            if (fabs(a[p][q]) < 1e-300) continue;
            double theta = (a[q][q] - a[p][p]) / (2 * a[p][q]);
            double t = (theta >= 0 ? 1 : -1) / (fabs(theta) + sqrt(theta * theta + 1));
            double c = 1 / sqrt(t * t + 1), s = t * c;
            for (int k = 0; k < n; k++) {
                double akp = a[k][p], akq = a[k][q];
                a[k][p] = c * akp - s * akq; a[k][q] = s * akp + c * akq;
            }
            for (int k = 0; k < n; k++) {
                double apk = a[p][k], aqk = a[q][k];
                a[p][k] = c * apk - s * aqk; a[q][k] = s * apk + c * aqk;
            }
        }
    }
    for (int i = 0; i < n; i++) w[i] = a[i][i];
    for (int i = 1; i < n; i++) { v = w[i]; int j = i - 1; while (j >= 0 && w[j] > v) { w[j + 1] = w[j]; j--; } w[j + 1] = v; }
}

static int connected_mask(set_t m) {
    if (!m) return 1;
    set_t seen = m & -m, fr = seen;
    while (fr) { set_t nf = 0; for (set_t f = fr; f; f &= f - 1) nf |= ADJ[__builtin_ctz(f)]; nf &= m & ~seen; seen |= nf; fr = nf; }
    return seen == m;
}

static int alpha_rec(set_t cand) {
    if (!cand) return 0;
    int v = __builtin_ctz(cand);
    /* branch: v excluded or included; pick vertex of max degree in cand for better pruning */
    int best = -1, bv = v;
    for (set_t f = cand; f; f &= f - 1) { int u = __builtin_ctz(f); int dd = __builtin_popcount(ADJ[u] & cand); if (dd > best) { best = dd; bv = u; } }
    if (best == 0) return __builtin_popcount(cand);
    int a1 = 1 + alpha_rec(cand & ~ADJ[bv] & ~(1u << bv));
    int a2 = alpha_rec(cand & ~(1u << bv));
    return a1 > a2 ? a1 : a2;
}
static int independence(void) { return alpha_rec((N == 32) ? 0xffffffffu : ((1u << N) - 1)); }
static int clique(void) {
    set_t save[MAXN]; set_t all = (1u << N) - 1;
    for (int i = 0; i < N; i++) { save[i] = ADJ[i]; ADJ[i] = all & ~ADJ[i] & ~(1u << i); }
    int w = alpha_rec(all);
    for (int i = 0; i < N; i++) ADJ[i] = save[i];
    return w;
}
static int col[MAXN];
static int color_try(int v, int k) {
    if (v == N) return 1;
    for (int c = 0; c < k; c++) {
        int ok = 1;
        for (set_t f = ADJ[v] & ((1u << v) - 1); f; f &= f - 1) if (col[__builtin_ctz(f)] == c) { ok = 0; break; }
        if (ok) { col[v] = c; if (color_try(v + 1, k)) return 1; }
        if (c >= v) break; /* symmetry: vertex v uses at most color v */
    }
    return 0;
}
static int chromatic(int lo) {
    for (int k = lo; k <= N; k++) if (color_try(0, k)) return k;
    return N;
}
static int domination(void) {
    set_t all = (1u << N) - 1; set_t cn[MAXN];
    for (int i = 0; i < N; i++) cn[i] = ADJ[i] | (1u << i);
    for (int k = 1; k <= N; k++) {
        /* iterate subsets of size k (Gosper) */
        set_t s = (1u << k) - 1;
        while (s <= all) {
            set_t c = 0; for (set_t f = s; f; f &= f - 1) c |= cn[__builtin_ctz(f)];
            if (c == all) return k;
            set_t u = s & -s, v = s + u; s = v + (((v ^ s) / u) >> 2);
        }
    }
    return N;
}
static signed char MM[1 << 16];
static int matching(void) {
    /* DP over subsets: lowest vertex either unmatched or matched to a neighbour */
    int full = (1 << N);
    MM[0] = 0;
    for (int m = 1; m < full; m++) {
        int v = __builtin_ctz(m); int rest = m & ~(1 << v);
        int best = MM[rest];
        for (set_t f = ADJ[v] & rest; f; f &= f - 1) { int u = __builtin_ctz(f); int c = 1 + MM[rest & ~(1 << u)]; if (c > best) best = c; }
        MM[m] = best;
    }
    return MM[full - 1];
}
static int vertex_conn(int mindeg) {
    set_t all = (1u << N) - 1;
    /* complete graph: n-1 */
    for (int k = 0; k < mindeg && k <= N - 2; k++) {
        set_t s = (k == 0) ? 0 : (1u << k) - 1;
        while (s <= all) {
            if (!connected_mask(all & ~s)) return k;
            if (k == 0) break;
            set_t u = s & -s, v = s + u; s = v + (((v ^ s) / u) >> 2);
        }
    }
    return mindeg; /* nu <= delta; if no smaller cut, nu = delta (true for n<=? only if cut of size delta exists or graph complete) */
}
static int edge_conn(void) {
    /* lambda = min over t != 0 of maxflow(0,t) in unit-capacity undirected graph */
    int best = 1 << 30;
    for (int t = 1; t < N; t++) {
        int cap[MAXN][MAXN];
        for (int i = 0; i < N; i++) for (int j = 0; j < N; j++) cap[i][j] = (ADJ[i] >> j) & 1;
        int flow = 0;
        while (1) {
            int prev[MAXN]; for (int i = 0; i < N; i++) prev[i] = -1; prev[0] = 0;
            int q[MAXN], h = 0, tl = 0; q[tl++] = 0;
            while (h < tl && prev[t] < 0) { int x = q[h++]; for (int y = 0; y < N; y++) if (cap[x][y] > 0 && prev[y] < 0) { prev[y] = x; q[tl++] = y; } }
            if (prev[t] < 0) break;
            for (int y = t; y != 0; y = prev[y]) { cap[prev[y]][y]--; cap[y][prev[y]]++; }
            flow++;
            if (flow >= best) break;
        }
        if (flow < best) best = flow;
    }
    return best;
}
static int girth(void) {
    int g = 1 << 30;
    for (int s = 0; s < N; s++) {
        int d[MAXN], par[MAXN]; for (int i = 0; i < N; i++) d[i] = -1;
        int q[MAXN], h = 0, t = 0; q[t++] = s; d[s] = 0; par[s] = -1;
        while (h < t) { int x = q[h++];
            for (set_t f = ADJ[x]; f; f &= f - 1) { int y = __builtin_ctz(f);
                if (d[y] < 0) { d[y] = d[x] + 1; par[y] = x; q[t++] = y; }
                else if (y != par[x]) { int c = d[x] + d[y] + 1; if (c < g) g = c; } } }
    }
    return g == (1 << 30) ? 0 : g;
}
