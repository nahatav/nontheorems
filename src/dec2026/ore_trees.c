/* Question 4.2 of Wang and Wu, arXiv 2612.41223.  G of order n satisfies d(x)+d(y) >= n+1 for every
   nonadjacent pair.  Is there, for every nonempty S of even size, a spanning tree T with
   deg_T(v) in {1,3} for v in S and deg_T(v) = 2 otherwise ("(T)")?

   Theorem 1.2 of the paper settles every S in which all adjacent pairs inside S also have degree
   sum >= n+1, so only sets S containing an adjacent pair with d(x)+d(y) <= n are tested.

   Input graph6 (from geng).  For each graph meeting the Ore condition, each such S is checked
   by exhaustive backtracking: grow the tree from vertex 0, giving each new vertex its target
   degree (2 outside S; 1 or 3 in S, both tried), always extending the most recently opened
   vertex that still needs children, with children added in increasing order.
   Output: FAIL lines (graph6 and S as a bitmask) and a summary. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n; static unsigned adj[32];
static unsigned S, inT;
static int need[32];         /* children still to attach */
static int stk[32], sp;      /* open vertices, most recent on top */
static int lastChild[32];    /* last child index attached to v (children increasing) */
static int nin;              /* vertices in tree */
static int slots;            /* total open child slots */
static long long nodes;

static int grow(void){
  nodes++;
  if (nin == n) return slots == 0;
  if (slots == 0) return 0;
  /* the vertex to extend: top of stack with need > 0 */
  int top = sp - 1;
  while (top >= 0 && need[stk[top]] == 0) top--;   /* the stack only grows; finished vertices are skipped */
  if (top < 0) return 0;
  int v = stk[top];
  unsigned cand = adj[v] & ~inT;
  if (lastChild[v] >= 0) cand &= ~((2u << lastChild[v]) - 1);   /* children of v in increasing order */
  int savedsp = sp;
  while (cand) {
    int c = __builtin_ctz(cand); cand &= cand - 1;
    int opts[2], no = 0;
    if (S >> c & 1) { opts[no++] = 0; opts[no++] = 2; } else opts[no++] = 1;   /* children to add */
    for (int o = 0; o < no; o++) {
      int prevLast = lastChild[v];
      inT |= 1u << c; nin++; need[v]--; slots--; lastChild[v] = c;
      need[c] = opts[o]; lastChild[c] = -1; slots += opts[o];
      stk[sp++] = c;
      int ok = grow();
      sp = savedsp;
      slots -= opts[o]; need[c] = 0;
      lastChild[v] = prevLast; slots++; need[v]++; nin--; inT &= ~(1u << c);
      if (ok) return 1;
    }
  }
  return 0;
}

static int solve(void){
  int target[2]; int nt = 0;
  if (S & 1) { target[nt++] = 1; target[nt++] = 3; } else target[nt++] = 2;
  for (int t = 0; t < nt; t++) {
    inT = 1; nin = 1; sp = 0;
    for (int i = 0; i < n; i++) { need[i] = 0; lastChild[i] = -1; }
    need[0] = target[t]; slots = target[t]; stk[sp++] = 0;
    if (grow()) return 1;
  }
  return 0;
}

int main(int argc, char **argv){
  char line[256]; long long ng = 0, nore = 0, nopen = 0, nsets = 0, nfail = 0;
  int all = argc > 1 && (argv[1][0] == 'a' || argv[1][0] == 'x');   /* 'a': test every nonempty even S (controls) */
  while (fgets(line, sizeof line, stdin)) {
    n = line[0] - 63; memset(adj, 0, sizeof adj);
    int k = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++) {
      if ((line[1 + k / 6] - 63) >> (5 - k % 6) & 1) { adj[i] |= 1u << j; adj[j] |= 1u << i; }
    }
    ng++;
    int deg[32], ore = 1;
    for (int v = 0; v < n; v++) deg[v] = __builtin_popcount(adj[v]);
    for (int x = 0; x < n && ore; x++) for (int y = x + 1; y < n; y++)
      if (!(adj[x] >> y & 1) && deg[x] + deg[y] < n + 1) { ore = 0; break; }
    if (!ore && !(argc > 1 && argv[1][0] == 'x')) continue;
    nore++;
    unsigned lowpair = 0; /* is there any adjacent pair with sum <= n */
    for (int x = 0; x < n; x++) for (int y = x + 1; y < n; y++)
      if ((adj[x] >> y & 1) && deg[x] + deg[y] <= n) lowpair = 1;
    if (!lowpair && !all) continue;
    nopen++;
    for (S = 1; S < (1u << n); S++) {
      if (__builtin_popcount(S) & 1) continue;
      if (!all) {
        int bad = 0;
        for (int x = 0; x < n && !bad; x++) if (S >> x & 1)
          for (int y = x + 1; y < n; y++) if ((S >> y & 1) && (adj[x] >> y & 1) && deg[x] + deg[y] <= n) { bad = 1; break; }
        if (!bad) continue;
      }
      nsets++;
      if (!solve()) { nfail++; line[strcspn(line, "\n")] = 0; printf("FAIL %s S=%x\n", line, S); fflush(stdout); }
    }
  }
  printf("# graphs=%lld ore=%lld with_low_adjacent_pair=%lld sets=%lld failures=%lld\n", ng, nore, nopen, nsets, nfail);
  return 0;
}
