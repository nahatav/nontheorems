/* Simulated annealing maximizing r/rho = r(n-1)/max transmission over connected graphs on n vertices. */
#include "inv.h"
#include <time.h>
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double obj(int *rr, long *tm) {
    if (!connected_mask((1u << N) - 1)) return -1;
    distances(); int r = 99; long trmax = 0;
    for (int i = 0; i < N; i++) { int e = 0; long t = 0; for (int j = 0; j < N; j++) { t += DIST[i][j]; if (DIST[i][j] > e) e = DIST[i][j]; } if (e < r) r = e; if (t > trmax) trmax = t; }
    *rr = r; *tm = trmax;
    return (double)r * (N - 1) / trmax - 1e-6 * trmax; /* tie-break smaller transmission */
}
int main(int argc, char **argv) {
    int n = atoi(argv[1]); long iters = atol(argv[2]); rs ^= (unsigned long long)atol(argv[3]) * 2654435761ULL;
    N = n; double best = -1; set_t bestA[MAXN];
    for (int rest = 0; rest < 20; rest++) {
        for (int i = 0; i < n; i++) ADJ[i] = 0;
        for (int i = 0; i < n; i++) { int j = (i + 1) % n; ADJ[i] |= 1u << j; ADJ[j] |= 1u << i; }
        int r; long tm; double cur = obj(&r, &tm);
        double T0 = 0.05;
        for (long it = 0; it < iters; it++) {
            double T = T0 * (1 - (double)it / iters) + 1e-4;
            int a = xr() % n, b = xr() % n; if (a == b) continue;
            ADJ[a] ^= 1u << b; ADJ[b] ^= 1u << a;
            double v = obj(&r, &tm);
            if (v >= cur || (v > 0 && exp((v - cur) / T) > (xr() % 1000000) / 1e6)) { cur = v;
                if (cur > best + 1e-12) { best = cur; memcpy(bestA, ADJ, sizeof(set_t) * n); } }
            else { ADJ[a] ^= 1u << b; ADJ[b] ^= 1u << a; }
        }
    }
    memcpy(ADJ, bestA, sizeof(set_t) * n); int r; long tm; obj(&r, &tm);
    double bound = (n % 2) ? 2 - 4.0 / (n + 1) : 2 - 2.0 / n;
    printf("n=%d best r/rho=%.6f (r=%d Trmax=%ld) bound=%.6f %s\n", n, (double)r * (n - 1) / tm, r, tm, bound, (double)r * (n - 1) / tm > bound + 1e-9 ? "EXCEEDS" : "");
    /* print graph6 */
    char s[200]; int k = 0, x = 0, bit = 6; s[k++] = 63 + n;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++) { bit--; if ((ADJ[i] >> j) & 1) x |= 1 << bit; if (bit == 0) { s[k++] = 63 + x; x = 0; bit = 6; } }
    if (bit < 6) s[k++] = 63 + x; s[k] = 0; printf("%s\n", s);
    return 0;
}
