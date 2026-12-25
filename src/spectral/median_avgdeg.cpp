// Conjecture 6.4 of arXiv 2603.27434 (Mohar-type median eigenvalue bound with average degree): for every real d >= 2, the
// median eigenvalues of any graph of average degree at most d are at most sqrt(d - 1) in absolute value.
// Strongest instance for a given graph: d = max(2, average degree). Reads graph6 (any graph, connected or not); prints the
// minimum slack sqrt(d-1) - max|median| and every graph with slack < -1e-7 (candidates: recheck exactly).
#include <cstdio>
#include <cstring>
#include <cmath>
#include <algorithm>
using namespace std;
static int n;
void jacobi(double a[16][16], double* ev) {
    for (int sweep = 0; sweep < 60; sweep++) {
        double off = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) off += a[i][j] * a[i][j];
        if (off < 1e-26) break;
        for (int p = 0; p < n; p++) for (int q = p + 1; q < n; q++) {
            if (fabs(a[p][q]) < 1e-300) continue;
            double th = (a[q][q] - a[p][p]) / (2 * a[p][q]);
            double t = (th >= 0 ? 1 : -1) / (fabs(th) + sqrt(th * th + 1)), c = 1 / sqrt(t * t + 1), s = t * c;
            for (int k = 0; k < n; k++) { double x = a[k][p], y = a[k][q]; a[k][p] = c * x - s * y; a[k][q] = s * x + c * y; }
            for (int k = 0; k < n; k++) { double x = a[p][k], y = a[q][k]; a[p][k] = c * x - s * y; a[q][k] = s * x + c * y; }
        }
    }
    for (int i = 0; i < n; i++) ev[i] = a[i][i];
    sort(ev, ev + n);
}
int main() {
    char line[256]; double mn = 1e9; char best[256] = ""; long cnt = 0;
    while (fgets(line, sizeof line, stdin)) {
        int L = strlen(line); while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
        n = line[0] - 63; double A[16][16] = {}; int k = 0, m = 0;
        for (int j = 0; j < n; j++) for (int i = 0; i < j; i++) {
            if (((line[1 + k / 6] - 63) >> (5 - k % 6)) & 1) { A[i][j] = A[j][i] = 1; m++; } k++; }
        double ev[16]; jacobi(A, ev); cnt++;
        double d = max(2.0, 2.0 * m / n), med = max(fabs(ev[(n + 1) / 2 - 1]), fabs(ev[n / 2]));   // 1-based floor/ceil((n+1)/2)
        double sl = sqrt(d - 1) - med;
        if (sl < mn) { mn = sl; strcpy(best, line); }
        if (sl < -1e-7) printf("HIT %s slack %.9f dbar %.4f\n", line, sl, 2.0 * m / n);
    }
    printf("graphs %ld; min slack %.9f at %s\n", cnt, mn, best);
}
