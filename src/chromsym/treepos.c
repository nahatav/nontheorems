/* treepos: e-positivity of the chromatic symmetric function of trees, for the conjecture of Dahlberg, She and
   van Willigenburg (2020) that no tree with maximum degree at least 4 is e-positive.

   Reads graph6 trees on stdin (for example from nauty-gentreeg). For a tree T on n <= 24 vertices,
   X_T = sum over edge subsets S of (-1)^|S| p_type(S), where type(S) lists the component sizes of (V, S) (Stanley).
   Each p_lambda is expanded in the e-basis with Newton's identity p_k = (-1)^(k-1) k e_k + sum_{i<k} (-1)^(i-1) e_i p_{k-i}
   and multiplicativity, in exact 128-bit integers. Every tree's expansion is checked for negative coefficients.

   Arguments: 'all' checks every tree read (default: only trees with maximum degree >= 4); 'show' prints every
   expansion. Output: EPOS lines for trees with maximum degree >= 4 and no negative coefficient (counterexamples to the
   conjecture), and counts by class:
     deg5   maximum degree >= 5 (not e-positive by Tom, 2024)
     inner4 maximum degree 4, with a degree-4 vertex that has no leaf neighbour (not e-positive by Tom, 2024)
     spider4 maximum degree 4, a spider (not e-positive by Tom, 2024)
     open4  the rest of maximum degree 4: every degree-4 vertex has a leaf neighbour, not a spider
   For general graphs the same formula holds over all edge subsets; 'graph' allows that for checking against epos.c.
   For trees the counts come from a dynamic program over cut edges (below); 'brute' uses all edge subsets instead. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NM 25
typedef __int128 I;

/* partitions of every weight w <= N, stored as non-increasing arrays */
static int N;
static int np[NM];
static unsigned long long hkey(const int *p, int len){ unsigned long long h = 1469598103934665603ULL; for (int i = 0; i < len; i++){ h ^= (unsigned)p[i]; h *= 1099511628211ULL; } h ^= (unsigned)len; h *= 1099511628211ULL; return h; }
#define HS 16384
static int htab[NM][HS];
static int plen[NM][4000], pdat[NM][4000][NM];
static void addp(int w, const int *p, int len){
  int id = np[w]++; plen[w][id] = len; memcpy(pdat[w][id], p, sizeof(int)*len);
  unsigned long long h = hkey(p, len) % HS; while (htab[w][h] >= 0) h = (h + 1) % HS; htab[w][h] = id;
}
static int findp(int w, const int *p, int len){
  unsigned long long h = hkey(p, len) % HS;
  while (htab[w][h] >= 0){ int id = htab[w][h]; if (plen[w][id] == len && !memcmp(pdat[w][id], p, sizeof(int)*len)) return id; h = (h + 1) % HS; }
  return -1;
}
static void genp(int w, int left, int maxp, int *cur, int len){
  if (!left){ addp(w, cur, len); return; }
  for (int q = left < maxp ? left : maxp; q >= 1; q--){ cur[len] = q; genp(w, left - q, q, cur, len + 1); }
}
/* sparse e-expansions: for weight w, a vector over partitions of w */
typedef struct { int k; int *idx; I *c; } Vec;
static Vec Pk[NM];        /* p_k in the e-basis, weight k */
static I *dense[NM];      /* scratch */
static Vec mulvec(int wa, const Vec *a, int wb, const Vec *b){   /* product of e-expansions: union of partitions */
  int w = wa + wb; memset(dense[w], 0, sizeof(I)*np[w]);
  int tmp[NM];
  for (int i = 0; i < a->k; i++) for (int j = 0; j < b->k; j++){
    int la = plen[wa][a->idx[i]], lb = plen[wb][b->idx[j]], *pa = pdat[wa][a->idx[i]], *pb = pdat[wb][b->idx[j]];
    int x = 0, y = 0, t = 0; while (x < la || y < lb){ if (y >= lb || (x < la && pa[x] >= pb[y])) tmp[t++] = pa[x++]; else tmp[t++] = pb[y++]; }
    dense[w][findp(w, tmp, t)] += a->c[i]*b->c[j];
  }
  Vec r; r.k = 0; for (int i = 0; i < np[w]; i++) if (dense[w][i]) r.k++;
  r.idx = malloc(sizeof(int)*(r.k + 1)); r.c = malloc(sizeof(I)*(r.k + 1)); int t = 0;
  for (int i = 0; i < np[w]; i++) if (dense[w][i]){ r.idx[t] = i; r.c[t++] = dense[w][i]; }
  return r;
}
static Vec *Pl[NM];        /* Pl[w][id]: p_lambda in the e-basis for lambda = partition id of weight w */
static char *have[NM];
static Vec getP(int w, int id){
  if (have[w][id]) return Pl[w][id];
  int len = plen[w][id], *p = pdat[w][id]; Vec r;
  if (len == 1) r = Pk[w];
  else { int rest = w - p[0]; int rid = findp(rest, p + 1, len - 1); Vec b = getP(rest, rid); r = mulvec(p[0], &Pk[p[0]], rest, &b); }
  have[w][id] = 1; Pl[w][id] = r; return r;
}
static void setup(int n){
  N = n; int cur[NM];
  for (int w = 0; w <= n; w++){ memset(htab[w], -1, sizeof htab[w]); np[w] = 0; genp(w, w, w, cur, 0); dense[w] = malloc(sizeof(I)*np[w]); Pl[w] = calloc(np[w], sizeof(Vec)); have[w] = calloc(np[w], 1); }
  /* e-expansion of e_i alone: the partition (i) */
  for (int k = 1; k <= n; k++){
    memset(dense[k], 0, sizeof(I)*np[k]);
    int one[1] = {k}; dense[k][findp(k, one, 1)] += (I)((k % 2) ? k : -k);       /* (-1)^(k-1) k e_k */
    for (int i = 1; i < k; i++){                                                   /* (-1)^(i-1) e_i p_{k-i} */
      Vec *b = &Pk[k - i]; int sg = (i % 2) ? 1 : -1;
      for (int j = 0; j < b->k; j++){ int lb = plen[k-i][b->idx[j]], *pb = pdat[k-i][b->idx[j]], tmp[NM], t = 0, put = 0;
        for (int x = 0; x < lb; x++){ if (!put && i >= pb[x]){ tmp[t++] = i; put = 1; } tmp[t++] = pb[x]; } if (!put) tmp[t++] = i;
        dense[k][findp(k, tmp, t)] += sg*b->c[j]; }
    }
    Vec r; r.k = 0; for (int i = 0; i < np[k]; i++) if (dense[k][i]) r.k++;
    r.idx = malloc(sizeof(int)*(r.k + 1)); r.c = malloc(sizeof(I)*(r.k + 1)); int t = 0;
    for (int i = 0; i < np[k]; i++) if (dense[k][i]){ r.idx[t] = i; r.c[t++] = dense[k][i]; }
    Pk[k] = r;
  }
}
static void pr128(I v){ char s[64]; int k = 0, neg = v < 0; if (neg) v = -v; do { s[k++] = '0' + (int)(v % 10); v /= 10; } while (v); if (neg) putchar('-'); while (k) putchar(s[--k]); }

static int n, m, eu[400], ev[400], adjm[NM];
static long long acount[4000];
static int par_[NM];
static int fnd(int x){ while (par_[x] != x) x = par_[x] = par_[par_[x]]; return x; }


/* Tree DP. For a tree every edge subset S keeps n-1-|D| edges, where D is the set of cut edges, and the components of
   T - D have ell = |D| + 1 parts; so a_lambda = (-1)^(n - ell(lambda)) times the number of edge sets D whose removal
   leaves components of sizes lambda. State at a vertex v: (size of the open component containing v, the multiset of
   finished component sizes below v) with a count. */
typedef struct { int open, fw, pid; long long c; } St;
static St *stv[NM]; static int nst[NM];
#define DH (1 << 20)
static int dkey_open[DH], dkey_fw[DH], dkey_pid[DH], dused[DH], dgen = 0; static long long dval[DH];
static int dlist[DH], dn;
static void dadd(int open, int fw, int pid, long long c){
  unsigned h = ((unsigned)open*2654435761u ^ (unsigned)fw*40503u ^ (unsigned)pid*97u) & (DH - 1);
  while (dused[h] == dgen){ if (dkey_open[h] == open && dkey_fw[h] == fw && dkey_pid[h] == pid){ dval[h] += c; return; } h = (h + 1) & (DH - 1); }
  dused[h] = dgen; dkey_open[h] = open; dkey_fw[h] = fw; dkey_pid[h] = pid; dval[h] = c; dlist[dn++] = h;
}
static int uni(int wa, int ia, int wb, int ib, int extra, int *out){   /* merged partition; extra = 0 for none */
  int la = plen[wa][ia], lb = plen[wb][ib], *pa = pdat[wa][ia], *pb = pdat[wb][ib], x = 0, y = 0, t = 0, put = extra == 0;
  while (x < la || y < lb || !put){
    int best = -1, which = 0;
    if (x < la && pa[x] > best){ best = pa[x]; which = 1; }
    if (y < lb && pb[y] > best){ best = pb[y]; which = 2; }
    if (!put && extra > best){ best = extra; which = 3; }
    if (which == 1) x++; else if (which == 2) y++; else put = 1;
    out[t++] = best;
  }
  return t;
}
static void tree_dp(void){
  int order[NM], parent[NM], seen = 1, h = 0; order[0] = 0; parent[0] = -1;
  while (h < seen){ int v = order[h++]; for (int u = 0; u < n; u++) if ((adjm[v] >> u & 1) && u != parent[v]){ parent[u] = v; order[seen++] = u; } }
  for (int v = 0; v < n; v++){ free(stv[v]); stv[v] = malloc(sizeof(St)); stv[v][0] = (St){1, 0, 0, 1}; nst[v] = 1; }
  int tmp[NM];
  for (int k = n - 1; k >= 1; k--){
    int c = order[k], v = parent[c];
    dgen++; dn = 0;
    for (int i = 0; i < nst[v]; i++) for (int j = 0; j < nst[c]; j++){
      St a = stv[v][i], b = stv[c][j]; long long cc = a.c*b.c;
      int t = uni(a.fw, a.pid, b.fw, b.pid, 0, tmp); int w = a.fw + b.fw;
      dadd(a.open + b.open, w, findp(w, tmp, t), cc);                          /* keep the edge v-c */
      t = uni(a.fw, a.pid, b.fw, b.pid, b.open, tmp); w += b.open;
      dadd(a.open, w, findp(w, tmp, t), cc);                                    /* cut it */
    }
    free(stv[v]); stv[v] = malloc(sizeof(St)*dn); nst[v] = dn;
    for (int i = 0; i < dn; i++){ int q = dlist[i]; stv[v][i] = (St){dkey_open[q], dkey_fw[q], dkey_pid[q], dval[q]}; }
  }
  for (int i = 0; i < nst[0]; i++){
    St a = stv[0][i]; int t = uni(a.fw, a.pid, 0, 0, a.open, tmp);
    acount[findp(n, tmp, t)] += ((n - t) % 2 ? -1 : 1)*a.c;
  }
}

int main(int argc, char **argv){
  int all = 0, show = 0, graph = 0, brute = 0;
  for (int i = 1; i < argc; i++){ if (!strcmp(argv[i], "all")) all = 1; if (!strcmp(argv[i], "show")) show = all = 1; if (!strcmp(argv[i], "graph")) graph = all = 1; if (!strcmp(argv[i], "brute")) brute = 1; }
  char line[512]; int curn = -1; long cnt[5] = {0}, epos_[5] = {0}, total = 0, checked = 0;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n >= NM){ fprintf(stderr, "n too large\n"); return 1; }
    memset(adjm, 0, sizeof adjm); m = 0; int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adjm[i] |= 1 << j; adjm[j] |= 1 << i; eu[m] = i; ev[m] = j; m++; } bit++; }
    total++;
    if (!graph && m != n - 1){ fprintf(stderr, "not a tree: %s\n", line); continue; }
    int deg[NM], D = 0; for (int i = 0; i < n; i++){ deg[i] = __builtin_popcount(adjm[i]); if (deg[i] > D) D = deg[i]; }
    int cls;   /* 0 = maximum degree < 4, 1 = deg5, 2 = inner4, 3 = spider4, 4 = open4 */
    if (D < 4) cls = 0; else if (D >= 5) cls = 1; else {
      int inner = 0, branch = 0;
      for (int i = 0; i < n; i++){ if (deg[i] >= 3) branch++;
        if (deg[i] == 4){ int leafnb = 0; for (int j = 0; j < n; j++) if ((adjm[i] >> j & 1) && deg[j] == 1) leafnb = 1; if (!leafnb) inner = 1; } }
      cls = inner ? 2 : (branch == 1 ? 3 : 4);
    }
    if (!all && cls == 0) continue;
    if (n != curn){ setup(n); curn = n; }
    checked++; cnt[cls]++;
    memset(acount, 0, sizeof(long long)*np[n]);
    if (brute || graph){
      for (long S = 0; S < (1L << m); S++){
        for (int i = 0; i < n; i++) par_[i] = i;
        for (int e = 0; e < m; e++) if (S >> e & 1){ int a = fnd(eu[e]), b = fnd(ev[e]); if (a != b) par_[a] = b; }
        int sz[NM] = {0}; for (int i = 0; i < n; i++) sz[fnd(i)]++;
        int p[NM], t = 0; for (int i = 0; i < n; i++) if (sz[i]) p[t++] = sz[i];
        for (int i = 1; i < t; i++){ int x = p[i], j = i; while (j > 0 && p[j-1] < x){ p[j] = p[j-1]; j--; } p[j] = x; }
        acount[findp(n, p, t)] += (__builtin_popcountl(S) & 1) ? -1 : 1;
      }
    } else tree_dp();
    I c[4000]; memset(c, 0, sizeof(I)*np[n]);
    for (int l = 0; l < np[n]; l++) if (acount[l]){ Vec v = getP(n, l); for (int j = 0; j < v.k; j++) c[v.idx[j]] += (I)acount[l]*v.c[j]; }
    int neg = 0; for (int i = 0; i < np[n]; i++) if (c[i] < 0) neg = 1;
    if (!neg) epos_[cls]++;
    if (show || (!neg && cls > 0)){
      printf("%s %s", !neg && cls > 0 ? "EPOS" : (neg ? "NEG" : "EXP"), line);
      for (int i = 0; i < np[n]; i++) if (c[i]){ printf(" e("); for (int t = 0; t < plen[n][i]; t++) printf("%s%d", t ? "," : "", pdat[n][i][t]); printf(")="); pr128(c[i]); }
      printf("\n"); fflush(stdout);
    }
  }
  printf("read=%ld checked=%ld | maxdeg<4: %ld (e-positive %ld) | deg5: %ld (%ld) | inner4: %ld (%ld) | spider4: %ld (%ld) | open4: %ld (%ld)\n",
         total, checked, cnt[0], epos_[0], cnt[1], epos_[1], cnt[2], epos_[2], cnt[3], epos_[3], cnt[4], epos_[4]);
}
