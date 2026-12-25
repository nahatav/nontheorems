/* Perfect restricted s-bases (Bajnok, Berson and Just, arXiv 2211.13675, Questions 6, 7, 10, 11).
   A subset A of G with |A| = m is a perfect restricted s-basis if every element of G is a sum of at most s
   distinct elements of A in exactly one way (the empty sum gives 0). Then |G| = sum_{h<=s} C(m,h), so it is
   enough that these sums are pairwise distinct.
   usage: search s m n1 n2 ... nk      G = Z_n1 x ... x Z_nk
   Exhaustive: A = {a1 < a2 < ... < am} in a fixed element order. Symmetry is not used except that 0 is not in A.
   Prints every basis found (up to LIMIT) and the total count of sets. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MAXN 4096
#define MAXM 16
#define LIMIT 20
static int k, mod[8], n, s, m, *add;
static unsigned char used[MAXN];
static int lst[MAXM + 1][MAXM + 1][MAXN], len[MAXM + 1][MAXM + 1];   /* lst[depth][h]: sums of h-subsets of the first depth elements */
static int A[MAXM]; static long long found = 0, nodes = 0;
static int enc(const int *c) { int x = 0; for (int i = 0; i < k; i++) x = x * mod[i] + c[i]; return x; }
static void dec(int x, int *c) { for (int i = k - 1; i >= 0; i--) { c[i] = x % mod[i]; x /= mod[i]; } }
static void show(void) {
  printf("BASIS"); int c[8];
  for (int i = 0; i < m; i++) { dec(A[i], c); printf(" ("); for (int j = 0; j < k; j++) printf("%s%d", j ? "," : "", c[j]); printf(")"); }
  printf("\n"); fflush(stdout);
}
static void rec(int d, int start) {
  nodes++;
  if (d == m) { found++; if (found <= LIMIT) show(); return; }
  if (n - start < m - d) return;
  int top = d < s ? d : s - 1;                    /* sizes h whose sums can be extended to h+1 <= s */
  int newv[MAXN], cnt;
  for (int a = start; a < n; a++) {
    cnt = 0; int ok = 1;
    for (int h = 0; h <= top && ok; h++)
      for (int t = 0; t < len[d][h]; t++) { int v = add[a * n + lst[d][h][t]]; if (used[v]) { ok = 0; break; } used[v] = 2; newv[cnt++] = v; }
    if (ok) {
      for (int t = 0; t < cnt; t++) used[newv[t]] = 1;
      for (int h = 0; h <= s; h++) { memcpy(lst[d + 1][h], lst[d][h], len[d][h] * sizeof(int)); len[d + 1][h] = len[d][h]; }
      for (int h = 0; h <= top; h++) for (int t = 0; t < len[d][h]; t++) lst[d + 1][h + 1][len[d + 1][h + 1]++] = add[a * n + lst[d][h][t]];
      A[d] = a; rec(d + 1, a + 1);
    }
    for (int t = 0; t < cnt; t++) used[newv[t]] = 0;   /* undo (both the partial marks and the committed ones) */
  }
}
int main(int argc, char **argv) {
  s = atoi(argv[1]); m = atoi(argv[2]); k = argc - 3; n = 1;
  for (int i = 0; i < k; i++) { mod[i] = atoi(argv[3 + i]); n *= mod[i]; }
  long long need = 0, c = 1; for (int h = 0; h <= s && h <= m; h++) { need += c; c = c * (m - h) / (h + 1); }
  if (need != n) { printf("order %d but sum_{h<=%d} C(%d,h) = %lld: no basis possible\n", n, s, m, need); return 0; }
  add = malloc(sizeof(int) * n * n); int x[8], y[8], z[8];
  for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) { dec(a, x); dec(b, y); for (int i = 0; i < k; i++) z[i] = (x[i] + y[i]) % mod[i]; add[a * n + b] = enc(z); }
  memset(used, 0, n); used[0] = 1; lst[0][0][0] = 0; len[0][0] = 1; for (int h = 1; h <= s; h++) len[0][h] = 0;
  rec(0, 1);
  printf("s=%d m=%d G=", s, m); for (int i = 0; i < k; i++) printf("%sZ%d", i ? "x" : "", mod[i]);
  printf(" bases(ordered sets)=%lld nodes=%lld\n", found, nodes);
  return 0;
}
