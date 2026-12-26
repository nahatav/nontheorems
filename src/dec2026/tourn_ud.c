/* Universal decomposability of near-regular tournaments of even order n
   (Beshirov, Damnjanovic, Randjelovic, Shaw, Tang, arXiv 2612.36766, Problem 5.1).

   A near-regular tournament D of even order n is universally decomposable iff for every
   multiset of n/2 positive lengths summing to C(n,2) its arcs split into n/2 directed trails
   with those lengths (more trails reduce to n/2 by cutting a trail into pieces).  With n/2
   trails every trail is open, starts at a distinct vertex of out-degree n/2 (V+) and ends at a
   distinct vertex of out-degree n/2-1 (V-).  So: choose the k-1 shortest trails by exhaustive
   backtracking; the rest of the arcs then form one open Euler trail from the unused V+ vertex to
   the unused V- vertex exactly when they are weakly connected (degree balance is automatic).

   Input: gentourng output (upper triangle, row order, '1' means i->j).
   Usage: ud n mode [limit]
     mode a     : every multiset of lengths
     mode s<S>  : multisets whose k-1 smallest lengths sum to at most S, plus those with all parts
                  at least floor(m/k)-2
   Output: one line per tournament that fails or is undecided, then a summary. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n, k, m;
static unsigned out[32], used[32];
static unsigned vplus, vminus;
static int len[32];
static long long nodes, limit;
static int aborted;
static int randomize; static unsigned long long rng=88172645463325252ULL;
static inline unsigned rnd(void){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return (unsigned)rng;}

static int connected(void) {
  int par[32];
  for (int i = 0; i < n; i++) par[i] = i;
  unsigned touched = 0;
  for (int v = 0; v < n; v++) {
    unsigned r = out[v] & ~used[v];
    while (r) {
      int u = __builtin_ctz(r); r &= r - 1;
      touched |= (1u << v) | (1u << u);
      int a = v, b = u;
      while (par[a] != a) a = par[a] = par[par[a]];
      while (par[b] != b) b = par[b] = par[par[b]];
      if (a != b) par[a] = b;
    }
  }
  int root = -1;
  for (int v = 0; v < n; v++) if (touched >> v & 1) {
    int a = v; while (par[a] != a) a = par[a];
    if (root < 0) root = a; else if (a != root) return 0;
  }
  return 1;
}

static unsigned startsUsed, endsUsed;
static int startOf[32];
static int solve(int t);

static int walk(int v, int rem, int t) {
  if (++nodes > limit) { aborted = 1; return 0; }
  if (rem == 0) {
    if (!((vminus & ~endsUsed) >> v & 1)) return 0;
    endsUsed |= 1u << v;
    int ok = solve(t + 1);
    endsUsed &= ~(1u << v);
    return ok;
  }
  unsigned r = out[v] & ~used[v];
  if (rem == 1) r &= vminus & ~endsUsed;
  int cand[32], nc = 0;
  while (r) { cand[nc++] = __builtin_ctz(r); r &= r - 1; }
  if (randomize) for (int i = nc - 1; i > 0; i--) { int j = rnd() % (i + 1); int x = cand[i]; cand[i] = cand[j]; cand[j] = x; }
  for (int ci = 0; ci < nc; ci++) {
    int u = cand[ci];
    used[v] |= 1u << u;
    int ok = walk(u, rem - 1, t);
    used[v] &= ~(1u << u);
    if (ok || aborted) return ok;
  }
  return 0;
}

static int solve(int t) {
  if (t == k - 1) return connected();
  unsigned s = vplus & ~startsUsed;
  while (s) {
    int v = __builtin_ctz(s); s &= s - 1;
    if (t > 0 && len[t] == len[t - 1] && v < startOf[t - 1]) continue; /* equal lengths: order starts */
    startsUsed |= 1u << v; startOf[t] = v;
    int ok = walk(v, len[t], t);
    startsUsed &= ~(1u << v);
    if (ok || aborted) return ok;
  }
  return 0;
}

/* list of multisets: k-1 smallest parts, nondecreasing, last part = m - sum >= part k-1 */
static int (*parts)[32]; static int nparts, cap;
static int cur[32];
static void gen(int i, int lo, int sum, int smax, int mode_all, int bal) {
  if (i == k - 1) {
    int last = m - sum;
    if (last < (k > 1 ? cur[k - 2] : 1)) return;
    int keep = mode_all || sum <= smax || cur[0] >= bal;
    if (!keep) return;
    if (nparts == cap) { cap = cap ? 2 * cap : 1024; parts = realloc(parts, cap * sizeof *parts); }
    memcpy(parts[nparts], cur, sizeof cur); parts[nparts][k - 1] = last; nparts++;
    return;
  }
  for (int a = lo; sum + a * (k - i) <= m; a++) { cur[i] = a; gen(i + 1, a, sum + a, smax, mode_all, bal); }
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage: ud n a|s<S> [limit]\n"); return 1; }
  n = atoi(argv[1]); k = n / 2; m = n * (n - 1) / 2;
  limit = argc > 3 ? atoll(argv[3]) : 20000000LL;
  int mode_all = argv[2][0] == 'a';
  int smax = mode_all ? 0 : atoi(argv[2] + 1);
  int bal = m / k - 2;
  gen(0, 1, 0, smax, mode_all, bal);
  fprintf(stderr, "n=%d k=%d m=%d multisets=%d\n", n, k, m, nparts);
  char line[1024];
  long long ntour = 0, nfail = 0, nund = 0, checks = 0;
  while (fgets(line, sizeof line, stdin)) {
    if (line[0] != '0' && line[0] != '1') continue;
    memset(out, 0, sizeof out);
    int p = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++, p++) {
      if (line[p] == '1') out[i] |= 1u << j; else out[j] |= 1u << i;
    }
    vplus = vminus = 0;
    int bad = 0;
    for (int v = 0; v < n; v++) {
      int d = __builtin_popcount(out[v]);
      if (d == k) vplus |= 1u << v; else if (d == k - 1) vminus |= 1u << v; else bad = 1;
    }
    if (bad) continue;
    ntour++;
    int tf = 0, tu = 0;
    for (int q = 0; q < nparts; q++) {
      memcpy(len, parts[q], sizeof len);
      memset(used, 0, sizeof used); startsUsed = endsUsed = 0; nodes = 0; aborted = 0;
      checks++;
      int ok = 0;
      /* quick randomized attempts, then one exhaustive search */
      long long full = limit;
      randomize = 0; limit = 20000;
      memset(used, 0, sizeof used); startsUsed = endsUsed = 0; nodes = 0; aborted = 0;
      ok = solve(0);
      randomize = 1;
      for (int rep = 0; rep < 30 && !ok; rep++) {
        memset(used, 0, sizeof used); startsUsed = endsUsed = 0; nodes = 0; aborted = 0;
        ok = solve(0);
      }
      limit = full; randomize = 0;
      if (!ok) { memset(used, 0, sizeof used); startsUsed = endsUsed = 0; nodes = 0; aborted = 0; ok = solve(0); }
      if (!ok) {
        line[strcspn(line, "\n")] = 0;
        printf("%s %s", line, aborted ? "UNDECIDED" : "FAIL");
        for (int i = 0; i < k; i++) printf(" %d", len[i]);
        printf("\n");
        if (aborted) tu = 1; else tf = 1;
      }
    }
    nfail += tf; nund += tu;
  }
  printf("# tournaments=%lld checks=%lld failing=%lld undecided=%lld\n", ntour, checks, nfail, nund);
  return 0;
}
