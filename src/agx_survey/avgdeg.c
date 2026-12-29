/* For connected graphs with min degree delta>=3: max Wiener index per delta; compare with AH bounds B2 (n=(d+1)k), B3 (all n). */
#include "inv.h"
int main(void) {
    char line[256]; long best[MAXN]; char bg[MAXN][64]; long cnt[MAXN]; int n = 0;
    for (int i = 0; i < MAXN; i++) { best[i] = -1; cnt[i] = 0; }
    while (fgets(line, sizeof line, stdin)) {
        line[strcspn(line, "\r\n")] = 0; strcpy(G6, line); n = parse_g6(line); distances();
        int mnd = 99; for (int i = 0; i < n; i++) if (DEG[i] < mnd) mnd = DEG[i];
        long W = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) W += DIST[i][j];
        if (W > best[mnd]) { best[mnd] = W; strcpy(bg[mnd], G6); cnt[mnd] = 1; } else if (W == best[mnd]) cnt[mnd]++;
    }
    for (int d = 3; d < n; d++) if (best[d] >= 0) {
        double l = 2.0 * best[d] / (n * (n - 1.0));
        double B3 = (n + 1.0) / (d + 1) - (2.0 * d * d - 14 * d + 36) / n + (12.0 * d * d - 75 * d + 150) / ((d + 1.0) * (n - 1));
        double B2 = (n + 1.0) / (d + 1) - 4.0 * d / n + (4.0 * d * d - d - 2) / ((d + 1.0) * (n - 1));
        printf("n=%d delta=%d maxW=%ld l=%.6f count=%ld ex=%s  l-B3=%+.6f %s\n", n, d, best[d], l, cnt[d], bg[d], l - B3, (n % (d + 1) == 0) ? (l - B2 > 1e-9 ? "B2 VIOLATED" : "") : "");
    }
    return 0;
}
