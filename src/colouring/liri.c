/* liri: two local irregularity conjectures, by exhaustive backtracking over 2-colourings.
     total  - Total Local Irregularity Conjecture (Baudon, Bensmail, Przybylo, Wozniak 2015; open in
              google-deepmind/formal-conjectures, Arxiv/2603.13178): colour vertices and edges red/blue; the total degree
              of x in colour i is the number of edges of colour i at x, plus 1 if x itself has colour i. Every edge uv of
              colour i needs different total degrees of u and v in colour i. Conjecture: always possible (tlir <= 2).
     double - Local Irregularity Conjecture for 2-multigraphs (Grzelec, Wozniak, arXiv 2208.08809; open there): double
              every edge and split each pair into red/blue multiplicities (2,0), (1,1) or (0,2); every edge present in
              colour i needs different colour-i degrees (with multiplicity) at its ends. Conjecture: possible for every
              connected graph other than K_2.
   Reads graph6 (n <= 16) on stdin; components are independent, so callers pass connected graphs. Prints FAIL lines
   and a summary. With "one" as second argument it instead counts graphs that are fine with a single colour (in total
   mode these are exactly the locally irregular graphs), a control. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int n, m, eu[128], ev[128], mode_total, ncol;
static int vcol[16], emul[128];       /* total: vcol 0/1, emul 0/1 = colour; double: emul = red multiplicity 0..2 */
static int nitems, item_kind[160], item_id[160];
static int ncheck[160], checks[160][128];
static int deg_r[16], deg_b[16];      /* running colour degrees */

static int edge_ok(int e){
  int u = eu[e], v = ev[e];
  if (mode_total){
    int c = emul[e];
    int du = (c ? deg_b[u] : deg_r[u]) + (vcol[u] == c), dv = (c ? deg_b[v] : deg_r[v]) + (vcol[v] == c);
    return du != dv;
  }
  int r = emul[e];
  if (r > 0 && deg_r[u] == deg_r[v]) return 0;
  if (r < 2 && deg_b[u] == deg_b[v]) return 0;
  return 1;
}
static int rec(int i){
  if (i == nitems) return 1;
  int choices = mode_total ? 2 : 3; if (ncol == 1) choices = 1;
  for (int c = 0; c < choices; c++){
    if (item_kind[i] == 0) vcol[item_id[i]] = c;
    else { int e = item_id[i]; emul[e] = c;
      if (mode_total){ if (c) { deg_b[eu[e]]++; deg_b[ev[e]]++; } else { deg_r[eu[e]]++; deg_r[ev[e]]++; } }
      else { deg_r[eu[e]] += c; deg_r[ev[e]] += c; deg_b[eu[e]] += 2 - c; deg_b[ev[e]] += 2 - c; } }
    int ok = 1; for (int k = 0; k < ncheck[i] && ok; k++) ok = edge_ok(checks[i][k]);
    if (ok && rec(i + 1)) return 1;
    if (item_kind[i] == 1){ int e = item_id[i];
      if (mode_total){ if (c) { deg_b[eu[e]]--; deg_b[ev[e]]--; } else { deg_r[eu[e]]--; deg_r[ev[e]]--; } }
      else { deg_r[eu[e]] -= c; deg_r[ev[e]] -= c; deg_b[eu[e]] -= 2 - c; deg_b[ev[e]] -= 2 - c; } }
  }
  return 0;
}

int main(int argc, char **argv){
  if (argc < 2){ fprintf(stderr, "usage: liri total|double [one]\n"); return 1; }
  mode_total = !strcmp(argv[1], "total"); ncol = (argc > 2 && !strcmp(argv[2], "one")) ? 1 : 2;
  char line[256]; long ng = 0, good = 0, fail = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n < 2 || n > 16) continue;
    int adj[16][16]; memset(adj, 0, sizeof adj); m = 0; int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i][j] = adj[j][i] = 1; eu[m] = i; ev[m] = j; m++; } bit++; }
    ng++;
    if (!mode_total && n == 2) continue;              /* K_2 is the stated exception */
    /* BFS vertex order; items: vertex colour (total mode), then its edges to earlier vertices */
    int order[16], seen[16] = {0}, h = 0, t = 0; order[t++] = 0; seen[0] = 1;
    while (h < t){ int v = order[h++]; for (int u = 0; u < n; u++) if (adj[v][u] && !seen[u]){ seen[u] = 1; order[t++] = u; } }
    if (t < n){ ng--; continue; }                     /* disconnected: not tested */
    nitems = 0; int eidx[16][16];
    for (int e = 0; e < m; e++){ eidx[eu[e]][ev[e]] = eidx[ev[e]][eu[e]] = e; }
    int done_at[16];                                  /* item index after which all items touching v are decided */
    for (int k = 0; k < t; k++){ int v = order[k];
      if (mode_total){ item_kind[nitems] = 0; item_id[nitems] = v; nitems++; }
      for (int j = 0; j < k; j++) if (adj[v][order[j]]){ item_kind[nitems] = 1; item_id[nitems] = eidx[v][order[j]]; nitems++; } }
    for (int v = 0; v < n; v++){ done_at[v] = -1;
      for (int i = 0; i < nitems; i++){ if ((item_kind[i] == 0 && item_id[i] == v) || (item_kind[i] == 1 && (eu[item_id[i]] == v || ev[item_id[i]] == v))) done_at[v] = i; } }
    for (int i = 0; i < nitems; i++) ncheck[i] = 0;
    for (int e = 0; e < m; e++){ int at = done_at[eu[e]] > done_at[ev[e]] ? done_at[eu[e]] : done_at[ev[e]]; checks[at][ncheck[at]++] = e; }
    memset(deg_r, 0, sizeof deg_r); memset(deg_b, 0, sizeof deg_b);
    if (ncol == 1 && !mode_total){ for (int e = 0; e < m; e++){ emul[e] = 2; deg_r[eu[e]] += 2; deg_r[ev[e]] += 2; } int ok = 1; for (int e = 0; e < m && ok; e++) ok = edge_ok(e); if (ok) good++; continue; }
    if (ncol == 1){ for (int v = 0; v < n; v++) vcol[v] = 0; for (int e = 0; e < m; e++){ emul[e] = 0; deg_r[eu[e]]++; deg_r[ev[e]]++; } int ok = 1; for (int e = 0; e < m && ok; e++) ok = edge_ok(e); if (ok) good++; continue; }
    if (rec(0)) good++;
    else { fail++; printf("FAIL %s %s\n", line, argv[1]); fflush(stdout); }
  }
  printf("graphs=%ld colourable=%ld fail=%ld (%s, %d colour%s)\n", ng, good, fail, argv[1], ncol, ncol > 1 ? "s" : "");
}
