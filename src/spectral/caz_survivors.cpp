// Survivors of the AI campaign in Cazenave, "Lemmas and Conjectures in Spectral Graph Theory" (arXiv 2611.03879, Sec. 10):
//   N2   E  >= 2(n - alpha)        E = sum |adjacency eigenvalues|
//   N2b  LE >= 2(n - alpha)        LE = sum |mu_i - 2m/n|, mu_i Laplacian eigenvalues
//   C21s E  >= n - 1 + delta       when A is non-singular
//   CH   R  >= rad + sqrt(2) - 3/2 R = Randic index, rad = radius (the report lists no exception; even paths are tight cases)
// Reads graph6, prints the minimum slack of each statement and every graph with slack < -1e-7 (candidates: recheck exactly).
#include <cstdio>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
static int n;
void jacobi(double a[16][16], double* ev) {            // eigenvalues of symmetric n x n
    for (int sweep = 0; sweep < 60; sweep++) {
        double off = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) off += a[i][j] * a[i][j];
        if (off < 1e-24) break;
        for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) {
            if (fabs(a[p][q]) < 1e-300) continue;
            double th = (a[q][q] - a[p][p]) / (2 * a[p][q]);
            double t = (th >= 0 ? 1 : -1) / (fabs(th) + sqrt(th * th + 1)), c = 1 / sqrt(t * t + 1), s = t * c;
            for (int k = 0; k < n; k++) { double akp = a[k][p], akq = a[k][q]; a[k][p] = c * akp - s * akq; a[k][q] = s * akp + c * akq; }
            for (int k = 0; k < n; k++) { double apk = a[p][k], aqk = a[q][k]; a[p][k] = c * apk - s * aqk; a[q][k] = s * apk + c * aqk; }
        }
    }
    for (int i = 0; i < n; i++) ev[i] = a[i][i];
}
int adj[16];
int mis(int cand) {                                      // maximum independent set size within cand
    if (!cand) return 0;
    int v = __builtin_ctz(cand), best = 0;
    // branch on v with max degree in cand
    int bd = -1; for (int u = 0; u < n; u++) if (cand >> u & 1) { int d = __builtin_popcount(adj[u] & cand); if (d > bd) { bd = d; v = u; } }
    if (bd <= 0) return __builtin_popcount(cand);
    best = 1 + mis(cand & ~adj[v] & ~(1 << v));
    int b2 = mis(cand & ~(1 << v)); return max(best, b2);
}
int main() {
    char line[256]; double mn[4] = {1e9, 1e9, 1e9, 1e9}; const char* name[4] = {"N2", "N2b", "C21s", "CH"}; long cnt = 0;
    while (fgets(line, sizeof line, stdin)) {
        int L = strlen(line); while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
        n = line[0] - 63; memset(adj, 0, sizeof adj); int k = 0, m = 0;
        for (int j = 0; j < n; j++) for (int i = 0; i < j; i++) {
            if (((line[1 + k / 6] - 63) >> (5 - k % 6)) & 1) { adj[i] |= 1 << j; adj[j] |= 1 << i; m++; } k++; }
        cnt++;
        double A[16][16], Lp[16][16], ea[16], el[16]; int deg[16], delta = 99;
        for (int i = 0; i < n; i++) { deg[i] = __builtin_popcount(adj[i]); delta = min(delta, deg[i]); }
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { int e = adj[i] >> j & 1; A[i][j] = e; Lp[i][j] = (i == j ? deg[i] : 0) - e; }
        jacobi(A, ea); jacobi(Lp, el);
        double E = 0, LE = 0, minabs = 1e9; for (int i = 0; i < n; i++) { E += fabs(ea[i]); LE += fabs(el[i] - 2.0 * m / n); minabs = min(minabs, fabs(ea[i])); }
        int alpha = mis((1 << n) - 1);
        double Rd = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) if (adj[i] >> j & 1) Rd += 1 / sqrt((double)deg[i] * deg[j]);
        int rad = 99; for (int s = 0; s < n; s++) { int fr = 1 << s, seen = fr, e = 0; while (true) { int nx = 0; for (int v = 0; v < n; v++) if (fr >> v & 1) nx |= adj[v]; nx &= ~seen; if (!nx) break; seen |= nx; fr = nx; e++; } rad = min(rad, e); }
        double sl[4] = {E - 2.0 * (n - alpha), LE - 2.0 * (n - alpha), minabs > 1e-6 ? E - (n - 1 + delta) : 1e9, Rd - (rad + sqrt(2.0) - 1.5)};
        for (int t = 0; t < 4; t++) { if (sl[t] < mn[t]) mn[t] = sl[t]; if (sl[t] < -1e-7) printf("HIT %s %s slack %.9f\n", name[t], line, sl[t]); }
    }
    printf("graphs %ld; min slack:", cnt); for (int t = 0; t < 4; t++) printf(" %s %.9f", name[t], mn[t]); printf("\n");
}
