/* Balister–Győri–Schelp conjecture (Eur. J. Combin. 32 (2011); open, see arXiv 2607.08630):
 * if v_1, ..., v_N (N = 2^(s-1)) are nonzero vectors of F_2^s with sum 0, then F_2^s splits into N pairs {x_i, y_i}
 * with x_i + y_i = v_i. Known for s <= 5, for all requests outside one hyperplane, for the majority family, and
 * (Kovács) when the number t of distinct requests is at most s - 2 log2 s - 1, which is vacuous for s = 6, 7.
 *
 * This program checks every request multiset with exactly t distinct values, for given s and t. A t-set of vectors
 * spans at most t dimensions, so up to GL(s, 2) it lies in F_2^t: we take every t-subset S of F_2^t \ {0}, skip S
 * if some linear functional is 1 on all of S (the proved hyperplane case), and try every multiplicity vector
 * (m_1, ..., m_t), m_i >= 1, sum N, with sum m_i u_i = 0.  Each instance is solved by backtracking (the
 * most constrained element first); every solution found is re-verified. Prints COUNTEREXAMPLE for an instance with no solution and
 * HARD if the node limit is hit.
 *
 * Usage: bgs s t [part parts]
 *        bgs s t -       read request sets (t integers per line) from stdin, e.g. GL(s,2)-orbit representatives
 *                        from src/bgs/orbits.py, instead of enumerating every t-subset
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int s, t, N, V;
static int u[8], m[8], rem[8], mate[256], used_by[256];
static long long nodes, limit = 50000000LL;

static int rec(int done) {
    if (done == N) return 1;
    if (++nodes > limit) return -1;
    /* most constrained unmatched element first; fail at once if one has no option */
    int x = -1, best = 99;
    for (int z = 0; z < V; z++) {
        if (mate[z] >= 0) continue;
        int opt = 0;
        for (int i = 0; i < t; i++) if (rem[i] && mate[z ^ u[i]] < 0) opt++;
        if (opt < best) { best = opt; x = z; if (opt <= 1) break; }
    }
    if (best == 0) return 0;
    for (int i = 0; i < t; i++) {
        if (!rem[i]) continue;
        int y = x ^ u[i];
        if (mate[y] >= 0) continue;
        mate[x] = y; mate[y] = x; used_by[x] = used_by[y] = i; rem[i]--;
        int r = rec(done + 1);
        if (r) return r;
        mate[x] = mate[y] = -1; rem[i]++;
    }
    return 0;
}

static int verify(void) {
    int cnt[8] = {0};
    for (int x = 0; x < V; x++) {
        if (mate[x] < 0 || mate[mate[x]] != x || mate[x] == x) return 0;
        if (x < mate[x]) {
            int d = x ^ mate[x], i = used_by[x];
            if (d != u[i]) return 0;
            cnt[i]++;
        }
    }
    for (int i = 0; i < t; i++) if (cnt[i] != m[i]) return 0;
    return 1;
}

static long long inst, skipped_sets, sets, hard, bad;
static int part = 0, parts = 1;

static void comp(int i, int left, int parity) {
    if (i == t - 1) {
        m[i] = left;
        if ((parity ^ ((left & 1) ? u[i] : 0)) != 0) return;
        inst++;
        for (int j = 0; j < t; j++) rem[j] = m[j];
        for (int x = 0; x < V; x++) mate[x] = -1;
        nodes = 0;
        int r = rec(0);
        if (r == 1 && !verify()) { printf("BUG verify\n"); exit(1); }
        if (r == 0 || r == -1) {
            if (r == 0) bad++; else hard++;
            printf("%s s=%d requests:", r == 0 ? "COUNTEREXAMPLE" : "HARD", s);
            for (int j = 0; j < t; j++) printf(" %d x%d", u[j], m[j]);
            printf("\n"); fflush(stdout);
        }
        return;
    }
    for (int k = 1; k <= left - (t - 1 - i); k++) {
        m[i] = k;
        comp(i + 1, left - k, parity ^ ((k & 1) ? u[i] : 0));
    }
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "usage: bgs s t [part parts]\n"); return 1; }
    s = atoi(argv[1]); t = atoi(argv[2]);
    N = 1 << (s - 1); V = 1 << s;
    if (argc > 3 && strcmp(argv[3], "-") == 0) {
        while (1) {
            int ok = 1;
            for (int i = 0; i < t; i++) if (scanf("%d", &u[i]) != 1) { ok = 0; break; }
            if (!ok) break;
            int hyper = 0;
            for (int l = 1; l < V && !hyper; l++) {
                int all = 1;
                for (int i = 0; i < t; i++) if (!(__builtin_popcount(l & u[i]) & 1)) { all = 0; break; }
                if (all) hyper = 1;
            }
            if (hyper) skipped_sets++;
            else { sets++; comp(0, N, 0); }
        }
        printf("s=%d t=%d orbit representatives: request sets tested=%lld (skipped, outside a hyperplane: %lld) instances=%lld counterexamples=%lld hard=%lld\n",
               s, t, sets, skipped_sets, inst, bad, hard);
        return 0;
    }
    if (argc > 4) { part = atoi(argv[3]); parts = atoi(argv[4]); }
    int top = (1 << (t < s ? t : s)) - 1;   /* nonzero vectors of F_2^min(t,s) */
    int c[8];
    for (int i = 0; i < t; i++) c[i] = i + 1;
    long long idx = 0;
    while (1) {
        if (c[t - 1] <= top) {
            if (idx++ % parts == part) {
                for (int i = 0; i < t; i++) u[i] = c[i];
                int dims = t < s ? t : s, hyper = 0;
                for (int l = 1; l < (1 << dims) && !hyper; l++) {
                    int all = 1;
                    for (int i = 0; i < t; i++) if (!(__builtin_popcount(l & u[i]) & 1)) { all = 0; break; }
                    if (all) hyper = 1;
                }
                if (hyper) skipped_sets++;
                else { sets++; comp(0, N, 0); }
            }
        }
        int i = t - 1;
        while (i >= 0 && c[i] == top - (t - 1 - i)) i--;
        if (i < 0) break;
        c[i]++;
        for (int j = i + 1; j < t; j++) c[j] = c[j - 1] + 1;
    }
    printf("s=%d t=%d part %d/%d: request sets tested=%lld (skipped, outside a hyperplane: %lld) instances=%lld counterexamples=%lld hard=%lld\n",
           s, t, part, parts, sets, skipped_sets, inst, bad, hard);
    return 0;
}
