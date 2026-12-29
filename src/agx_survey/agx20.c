/* Extremes of i1 op i2 over all connected graphs read as graph6 from stdin, for the 20 invariants of AGX Form 1 (G-2013-12 Table 3/8). */
#include "inv.h"
#define NI 20
static const char *NAME[NI] = {"Delta","delta","dbar","l","D","r","g","ecc","pi","rho","lambda1","Ra","a","nu","kappa","alpha","beta","omega","chi","mu"};
#define NEX 4
typedef struct { double mn, mx; long cmn, cmx; char exmn[NEX][32], exmx[NEX][32]; int init; } stat_t;
static stat_t ST[4][NI][NI];
static void upd(stat_t *s, double v) {
    double tol = 1e-9 * (1 + fabs(v));
    if (!s->init) { s->init = 1; s->mn = s->mx = v; s->cmn = s->cmx = 1; strcpy(s->exmn[0], G6); strcpy(s->exmx[0], G6); return; }
    if (v < s->mn - tol) { s->mn = v; s->cmn = 1; strcpy(s->exmn[0], G6); }
    else if (v <= s->mn + tol) { if (s->cmn < NEX) strcpy(s->exmn[s->cmn], G6); s->cmn++; }
    if (v > s->mx + tol) { s->mx = v; s->cmx = 1; strcpy(s->exmx[0], G6); }
    else if (v >= s->mx - tol) { if (s->cmx < NEX) strcpy(s->exmx[s->cmx], G6); s->cmx++; }
}
int main(int argc, char **argv) {
    char line[256]; long cnt = 0; int n = 0;
    static double A[MAXN][MAXN]; double w[MAXN];
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; strcpy(G6, line);
        n = parse_g6(line); distances(); cnt++;
        double v[NI]; int m2 = 0, mxd = 0, mnd = 99;
        for (int i = 0; i < n; i++) { m2 += DEG[i]; if (DEG[i] > mxd) mxd = DEG[i]; if (DEG[i] < mnd) mnd = DEG[i]; }
        long W = 0; int D = 0, r = 99; long trmin = 1L << 40, trmax = 0; long esum = 0;
        for (int i = 0; i < n; i++) { long tr = 0; int e = 0; for (int j = 0; j < n; j++) { tr += DIST[i][j]; if (DIST[i][j] > e) e = DIST[i][j]; }
            W += tr; esum += e; if (e > D) D = e; if (e < r) r = e; if (tr < trmin) trmin = tr; if (tr > trmax) trmax = tr; }
        W /= 2;
        v[0] = mxd; v[1] = mnd; v[2] = (double)m2 / n; v[3] = 2.0 * W / (n * (double)(n - 1)); v[4] = D; v[5] = r;
        int g = girth(); v[6] = g; v[7] = (double)esum / n; v[8] = (double)trmin / (n - 1); v[9] = (double)trmax / (n - 1);
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) A[i][j] = (ADJ[i] >> j) & 1;
        jacobi(n, A, w); v[10] = w[n - 1];
        double ra = 0; for (int i = 0; i < n; i++) for (set_t f = ADJ[i]; f; f &= f - 1) { int j = __builtin_ctz(f); if (j > i) ra += 1.0 / sqrt((double)DEG[i] * DEG[j]); }
        v[11] = ra;
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) A[i][j] = (i == j) ? DEG[i] : -(double)((ADJ[i] >> j) & 1);
        jacobi(n, A, w); v[12] = w[1];
        v[13] = vertex_conn(mnd); v[14] = edge_conn(); v[15] = independence(); v[16] = domination();
        int om = clique(); v[17] = om; v[18] = chromatic(om); v[19] = matching();
        for (int i = 0; i < NI; i++) for (int j = 0; j < NI; j++) {
            if (i == j) continue;
            if ((i == 6 || j == 6) && g == 0) continue;
            upd(&ST[0][i][j], v[i] - v[j]);
            if (v[j] != 0) upd(&ST[1][i][j], v[i] / v[j]);
            if (i < j) { upd(&ST[2][i][j], v[i] + v[j]); upd(&ST[3][i][j], v[i] * v[j]); }
        }
    }
    const char *OP = "-/+*";
    printf("# n=%d graphs=%ld\n", n, cnt);
    for (int o = 0; o < 4; o++) for (int i = 0; i < NI; i++) for (int j = 0; j < NI; j++) {
        stat_t *s = &ST[o][i][j]; if (!s->init) continue;
        printf("%d\t%s %c %s\tmin=%.10g\t%ld", n, NAME[i], OP[o], NAME[j], s->mn, s->cmn);
        for (int k = 0; k < s->cmn && k < NEX; k++) printf(" %s", s->exmn[k]);
        printf("\tmax=%.10g\t%ld", s->mx, s->cmx);
        for (int k = 0; k < s->cmx && k < NEX; k++) printf(" %s", s->exmx[k]);
        printf("\n");
    }
    return 0;
}
