/* Conjecture 5.38 of arXiv 2605.13003: with M = n(n-1)/2 and 0 <= d <= M/3, the coefficient of q^j t^(M-d-j)
   in C_n(q,t) is the same for all d <= j <= M-2d.  C_n(q,t) = sum over Dyck paths of q^dinv t^area, enumerated
   as area sequences a_1 = 0, a_(i+1) <= a_i + 1.  usage: flat N  (prints the coefficient rows that are checked) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, M; static unsigned long long *C; static int cnt[64], a[64];
static void rec(int i, int area, int dinv) {
    if (i == n) { C[(long)dinv * (M + 1) + area]++; return; }
    int top = i ? a[i - 1] + 1 : 0;
    for (int v = 0; v <= top; v++) {
        a[i] = v; int nd = dinv + cnt[v] + cnt[v + 1]; cnt[v]++;
        rec(i + 1, area + v, nd); cnt[v]--;
    }
}
int main(int argc, char **argv) {
    n = atoi(argv[1]); M = n * (n - 1) / 2;
    C = calloc((size_t)(M + 1) * (M + 1), sizeof *C); memset(cnt, 0, sizeof cnt);
    rec(0, 0, 0);
    unsigned long long tot = 0; for (long k = 0; k < (long)(M + 1) * (M + 1); k++) tot += C[k];
    int sym = 1; for (int x = 0; x <= M; x++) for (int y = 0; y <= M; y++) if (C[x*(M+1)+y] != C[y*(M+1)+x]) sym = 0;
    int bad = 0;
    for (int d = 0; d <= M / 3; d++) {
        int e = M - d; unsigned long long ref = C[(long)d * (M + 1) + (e - d)];
        printf("n=%d d=%d:", n, d);
        for (int j = d; j <= M - 2 * d; j++) { unsigned long long c = C[(long)j * (M + 1) + (e - j)]; if (j < d + 3 || j > M - 2*d - 3) printf(" %llu", c); if (c != ref) { bad++; printf(" [j=%d: %llu != %llu]", j, c, ref); } }
        printf("\n");
    }
    printf("n=%d paths=%llu symmetric=%d failures=%d\n", n, tot, sym, bad);
    return 0;
}
