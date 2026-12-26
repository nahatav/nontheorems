/* txg: three open TxGraffiti conjectures from arXiv 2507.17780 (Davila, "In Reverie Together", 2025).
     C1 (open since 2016): connected, n >= 2:  alpha(G) >= (a(G) + R(G)) / Delta(G)
     C3 (open since 2020): r-regular, r > 0:   i(G) <= mu*(G)
     C4 (open since 2023): connected, n >= 2:  mu*(G) <= H(G)
   alpha = independence number; a = annihilation number, max{ j : sum of the j smallest degrees <= m }; R = residue,
   the number of zeros left by the Havel-Hakimi process; i = independent domination number (smallest maximal
   independent set); mu* = smallest maximal matching; H = harmonic index, sum over edges of 2/(d(u) + d(v)).

   Reads graph6 (n <= 32) on stdin. Prints VIOL lines and a summary with the smallest slack of each inequality.
   C1 is compared exactly as alpha*Delta >= a + R. C4 is compared in exact rationals (the common denominator of
   2/(d_u + d_v) over degrees up to 31 fits in 128 bits after reduction per term is avoided: H is accumulated as a
   fraction over lcm(2..62), which fits in 128 bits). C3 is skipped for graphs that are not regular. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef unsigned int W;
typedef __int128 I;
static int n, m, deg[32];
static W adj[32];

static int best_a;
static void mis(W cand, int size){                       /* maximum independent set by branching */
  if (!cand){ if (size > best_a) best_a = size; return; }
  if (size + __builtin_popcount(cand) <= best_a) return;
  int v = __builtin_ctz(cand);
  /* vertex of degree <= 1 within cand: always take it */
  for (W c = cand; c; c &= c - 1){ int u = __builtin_ctz(c); if (__builtin_popcount(adj[u] & cand) <= 1){ mis(cand & ~adj[u] & ~(1u << u), size + 1); return; } }
  mis(cand & ~adj[v] & ~(1u << v), size + 1);
  mis(cand & ~(1u << v), size);
}
static int best_i;
static void ids(W chosen, W dominated, W allowed, int size){   /* smallest independent dominating set */
  if (size >= best_i) return;
  W und = ~dominated & ((n == 32) ? ~0u : ((1u << n) - 1));
  if (!und){ best_i = size; return; }
  int v = __builtin_ctz(und);
  W opts = (adj[v] | (1u << v)) & allowed;                 /* v must be dominated by one of these */
  for (W c = opts; c; c &= c - 1){
    int u = __builtin_ctz(c);
    ids(chosen | (1u << u), dominated | adj[u] | (1u << u), allowed & ~adj[u] & ~(1u << u), size + 1);
    allowed &= ~(1u << u);                                 /* later branches exclude u (canonical order) */
  }
}
static int best_mm;
static void mm(W matched, int size){                       /* smallest maximal matching */
  if (size >= best_mm) return;
  int u = -1, v = -1;
  for (int x = 0; x < n && u < 0; x++) if (!(matched >> x & 1)){ W f = adj[x] & ~matched; if (f){ u = x; v = __builtin_ctz(f); } }
  if (u < 0){ best_mm = size; return; }
  /* edge uv is uncovered: some matching edge must touch u or v */
  for (W f = adj[u] & ~matched; f; f &= f - 1){ int w = __builtin_ctz(f); mm(matched | (1u << u) | (1u << w), size + 1); }
  for (W f = adj[v] & ~matched & ~(1u << u); f; f &= f - 1){ int w = __builtin_ctz(f); mm(matched | (1u << v) | (1u << w), size + 1); }
}
static int residue(void){
  int s[32], k = n; memcpy(s, deg, sizeof(int)*n);
  for (;;){
    for (int i = 1; i < k; i++){ int x = s[i], j = i; while (j > 0 && s[j-1] < x){ s[j] = s[j-1]; j--; } s[j] = x; }
    if (s[0] == 0) return k;
    int a = s[0]; for (int i = 1; i <= a; i++) s[i]--; for (int i = 0; i < k - 1; i++) s[i] = s[i+1]; k--;
  }
}
static int annihilation(void){
  int s[32]; memcpy(s, deg, sizeof(int)*n);
  for (int i = 1; i < n; i++){ int x = s[i], j = i; while (j > 0 && s[j-1] > x){ s[j] = s[j-1]; j--; } s[j] = x; }
  int sum = 0, j = 0; while (j < n && sum + s[j] <= m){ sum += s[j]; j++; } return j;
}
static I gcd128(I a, I b){ if (a < 0) a = -a; if (b < 0) b = -b; while (b){ I t = a % b; a = b; b = t; } return a; }

int main(void){
  char line[256]; long ng = 0, nreg = 0, v1 = 0, v3 = 0, v4 = 0, eq1 = 0, eq3 = 0, eq4 = 0;
  double s1 = 1e9, s3 = 1e9, s4 = 1e9; char g1[256] = "", g3[256] = "", g4[256] = "";
  I L = 1; for (int k = 2; k <= 62; k++) L = L / gcd128(L, k) * k;     /* lcm(2..62) < 2^90 */
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 2 || n > 32) continue;
    memset(adj, 0, sizeof adj); memset(deg, 0, sizeof deg); m = 0; int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1u << j; adj[j] |= 1u << i; deg[i]++; deg[j]++; m++; } bit++; }
    ng++;
    int D = 0, d0 = 99; for (int i = 0; i < n; i++){ if (deg[i] > D) D = deg[i]; if (deg[i] < d0) d0 = deg[i]; }
    if (D == 0) continue;
    W all = (n == 32) ? ~0u : ((1u << n) - 1);
    best_a = 0; mis(all, 0);
    best_mm = n; mm(0, 0);
    int a = annihilation(), R = residue();
    /* C1 */
    int lhs = best_a*D, rhs = a + R;
    if (lhs < rhs){ v1++; printf("VIOL C1 %s alpha=%d a=%d R=%d Delta=%d\n", line, best_a, a, R, D); fflush(stdout); }
    else if (lhs == rhs) eq1++;
    if ((double)(lhs - rhs)/D < s1){ s1 = (double)(lhs - rhs)/D; strcpy(g1, line); }
    /* C4: H - mu* exactly over denominator L */
    I H = 0; for (int u = 0; u < n; u++) for (W f = adj[u]; f; f &= f - 1){ int w = __builtin_ctz(f); if (w > u) H += 2*(L/(deg[u] + deg[w])); }
    I diff = H - (I)best_mm*L;
    if (diff < 0){ v4++; printf("VIOL C4 %s mu*=%d H=%.9f\n", line, best_mm, (double)H/(double)L); fflush(stdout); }
    else if (diff == 0) eq4++;
    if ((double)diff/(double)L < s4){ s4 = (double)diff/(double)L; strcpy(g4, line); }
    /* C3 */
    if (D == d0){
      nreg++; best_i = n + 1; ids(0, 0, all, 0);
      if (best_i > best_mm){ v3++; printf("VIOL C3 %s r=%d i=%d mu*=%d\n", line, D, best_i, best_mm); fflush(stdout); }
      else if (best_i == best_mm) eq3++;
      if (best_mm - best_i < s3){ s3 = best_mm - best_i; strcpy(g3, line); }
    }
  }
  printf("graphs=%ld | C1 viol=%ld eq=%ld min slack %.4f %s | C4 viol=%ld eq=%ld min slack %.6f %s | regular=%ld C3 viol=%ld eq=%ld min slack %.0f %s\n",
         ng, v1, eq1, s1, g1, v4, eq4, s4, g4, nreg, v3, eq3, s3, g3);
}
