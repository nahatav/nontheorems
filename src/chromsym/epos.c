/* epos: e-positivity of chromatic symmetric functions, for the Foley-Hoang-Merkel conjecture (every graph with no
   induced claw and no induced net is e-positive; claimed proved in arXiv 2612.37998, which relies on Vailaya's
   theorem that proper circular arc graphs are e-positive).

   Reads graph6 on stdin. By default keeps only graphs with no induced claw (K_{1,3}) and no induced net (a triangle
   with a private pendant at each corner); with the argument 'all' it keeps every graph. For each kept graph it computes
   X_G exactly in the e-basis and prints NEG lines for any negative coefficient. With 'show' it prints every expansion.
   With 'extend' it reads connected (claw, net)-free graphs on n-1 vertices and prints every one-vertex extension that is
   again (claw, net)-free (canonicalise with labelg and sort -u). Both properties are hereditary and every connected graph
   has a vertex whose removal leaves it connected, so this generates the whole class from the level below.

   Method. X_G = sum over stable set partitions pi of V of mtilde_{type(pi)}, where mtilde_lambda = prod_i r_i! m_lambda
   and r_i is the number of parts equal to i. With e_mu = sum_lambda M[mu][lambda] m_lambda, M[mu][lambda] the number of
   0-1 matrices with row sums mu and column sums lambda, M[mu][lambda] = 0 unless lambda <= mu' in dominance order, and
   M[mu][mu'] = 1. So going through lambda in decreasing lexicographic order, c_{lambda'} = x_lambda - sum over
   mu' >lex lambda of c_mu M[mu][lambda], in exact 128-bit integers. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NMAX 14
#define PMAX 140
static int N, np, part[PMAX][NMAX + 1], plen[PMAX], conj_[PMAX];
static long long key[PMAX];
static __int128 M[PMAX][PMAX];

static void gen(int left, int maxp, int *cur, int len){
  if (!left){ memcpy(part[np], cur, sizeof(int)*len); plen[np++] = len; return; }
  for (int p = left < maxp ? left : maxp; p >= 1; p--){ cur[len] = p; gen(left - p, p, cur, len + 1); }
}
static long long enc(const int *p, int len){ long long k = 0; for (int i = 0; i < len; i++) k = k*13 + p[i]; return k*13 + len; }
static int find(long long k){ for (int i = 0; i < np; i++) if (key[i] == k) return i; return -1; }

/* number of 0-1 matrices whose rows have sums rows[r..] and whose columns have remaining capacities cap[] (exactly used) */
static __int128 cnt(const int *rows, int nr, int r, int *cap, int nc){
  if (r == nr){ for (int j = 0; j < nc; j++) if (cap[j]) return 0; return 1; }
  int need = rows[r]; __int128 tot = 0;
  /* choose `need` columns with cap > 0 */
  int idx[NMAX], k = 0; for (int j = 0; j < nc; j++) if (cap[j] > 0) idx[k++] = j;
  if (k < need) return 0;
  int c[NMAX]; for (int i = 0; i < need; i++) c[i] = i;
  for (;;){
    for (int i = 0; i < need; i++) cap[idx[c[i]]]--;
    tot += cnt(rows, nr, r + 1, cap, nc);
    for (int i = 0; i < need; i++) cap[idx[c[i]]]++;
    int i = need - 1; while (i >= 0 && c[i] == k - need + i) i--;
    if (i < 0) break;
    c[i]++; for (int j = i + 1; j < need; j++) c[j] = c[j-1] + 1;
  }
  return tot;
}

static void setup(int n){
  N = n; np = 0; int cur[NMAX + 1]; gen(n, n, cur, 0);          /* generated in decreasing lex order */
  for (int i = 0; i < np; i++) key[i] = enc(part[i], plen[i]);
  for (int i = 0; i < np; i++){
    int cj[NMAX + 1], len = part[i][0];
    for (int j = 0; j < len; j++){ int c = 0; for (int t = 0; t < plen[i]; t++) if (part[i][t] > j) c++; cj[j] = c; }
    conj_[i] = find(enc(cj, len));
  }
  for (int a = 0; a < np; a++) for (int b = 0; b < np; b++){
    int cap[NMAX + 1]; memcpy(cap, part[b], sizeof(int)*plen[b]);
    M[a][b] = cnt(part[a], plen[a], 0, cap, plen[b]);
  }
}

static int n, adj[NMAX], blocks[NMAX], nb;
static long long typecount[PMAX];
static void stable(int v){
  if (v == n){
    int sz[NMAX]; for (int i = 0; i < nb; i++) sz[i] = __builtin_popcount(blocks[i]);
    for (int i = 1; i < nb; i++){ int x = sz[i], j = i; while (j > 0 && sz[j-1] < x){ sz[j] = sz[j-1]; j--; } sz[j] = x; }
    typecount[find(enc(sz, nb))]++; return;
  }
  for (int b = 0; b < nb; b++) if (!(blocks[b] & adj[v])){ blocks[b] |= 1 << v; stable(v + 1); blocks[b] &= ~(1 << v); }
  blocks[nb++] = 1 << v; stable(v + 1); nb--;
}

static int has_claw(void){
  for (int c = 0; c < n; c++) for (int a = 0; a < n; a++) if (adj[c] >> a & 1)
    for (int b = a + 1; b < n; b++) if ((adj[c] >> b & 1) && !(adj[a] >> b & 1))
      for (int d = b + 1; d < n; d++) if ((adj[c] >> d & 1) && !(adj[a] >> d & 1) && !(adj[b] >> d & 1)) return 1;
  return 0;
}
static int has_net(void){
  for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) if (adj[a] >> b & 1)
    for (int c = b + 1; c < n; c++) if ((adj[a] >> c & 1) && (adj[b] >> c & 1)){
      int T = (1 << a) | (1 << b) | (1 << c);
      int Xa = adj[a] & ~adj[b] & ~adj[c] & ~T, Xb = adj[b] & ~adj[a] & ~adj[c] & ~T, Xc = adj[c] & ~adj[a] & ~adj[b] & ~T;
      for (int x = 0; x < n; x++) if (Xa >> x & 1) for (int y = 0; y < n; y++) if ((Xb >> y & 1) && !(adj[x] >> y & 1))
        for (int z = 0; z < n; z++) if ((Xc >> z & 1) && !(adj[x] >> z & 1) && !(adj[y] >> z & 1)) return 1;
    }
  return 0;
}


/* --- extension: new vertex w = n with neighbourhood S; S must have no independent triple (else w centres a claw) --- */
static int ext_n; static long ext_out;
static int claw_or_net_at(int w, int S){
  int m = w + 1;
  for (int c = 0; c < w; c++) if (S >> c & 1){            /* w a leaf of a claw centred at c */
    int R = adj[c] & ~S & ~(1 << w);
    for (int a = 0; a < m; a++) if (R >> a & 1) for (int b = a + 1; b < m; b++) if ((R >> b & 1) && !(adj[a] >> b & 1)) return 1;
  }
  /* nets through w: all 6-sets containing w, recognised by degree sequence (3,3,3,1,1,1) with 6 edges */
  int v[6]; v[0] = w;
  for (v[1] = 0; v[1] < w; v[1]++) for (v[2] = v[1]+1; v[2] < w; v[2]++) for (v[3] = v[2]+1; v[3] < w; v[3]++)
  for (v[4] = v[3]+1; v[4] < w; v[4]++) for (v[5] = v[4]+1; v[5] < w; v[5]++){
    int mask = 0; for (int i = 0; i < 6; i++) mask |= 1 << v[i];
    int d3 = 0, d1 = 0, e = 0;
    for (int i = 0; i < 6; i++){ int d = __builtin_popcount(adj[v[i]] & mask); e += d; if (d == 3) d3++; else if (d == 1) d1++; else break; }
    if (d3 == 3 && d1 == 3 && e == 12) return 1;
  }
  return 0;
}
static void ext_emit(int S){
  int w = ext_n;
  for (int v = 0; v < w; v++) if (S >> v & 1) adj[v] |= 1 << w;
  adj[w] = S;
  if (!claw_or_net_at(w, S)){ char o[64]; int k = 0, b = 0, v6 = 0, nn = w + 1; o[k++] = (char)(nn + 63);
    for (int j = 1; j < nn; j++) for (int i = 0; i < j; i++){ v6 = (v6 << 1) | (adj[i] >> j & 1); if (++b == 6){ o[k++] = (char)(v6 + 63); b = 0; v6 = 0; } }
    if (b){ v6 <<= 6 - b; o[k++] = (char)(v6 + 63); } o[k] = 0; puts(o); ext_out++; }
  for (int v = 0; v < w; v++) adj[v] &= ~(1 << w);
  adj[w] = 0;
}
static void ext_rec(int v, int S){
  if (v == ext_n){ if (S) ext_emit(S); return; }
  ext_rec(v + 1, S);
  /* add v only if S + v has no independent triple: no a<b in S, a,b,v pairwise non-adjacent */
  int nonv = S & ~adj[v];
  for (int a = 0; a < v; a++) if (nonv >> a & 1){ if (nonv & ~adj[a] & ~(1 << a)) return; }
  ext_rec(v + 1, S | 1 << v);
}

static void pr128(__int128 v){ char s[64]; int k = 0, neg = v < 0; if (neg) v = -v; do { s[k++] = '0' + (int)(v % 10); v /= 10; } while (v); if (neg) putchar('-'); while (k) putchar(s[--k]); }

int main(int argc, char **argv){
  int all = argc > 1 && !strcmp(argv[1], "all"), show = argc > 1 && !strcmp(argv[1], "show");
  int extend = argc > 1 && !strcmp(argv[1], "extend");
  char line[256]; long ng = 0, kept = 0, neg = 0; int curn = -1;
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    n = line[0] - 63; if (n > NMAX - 1){ fprintf(stderr, "n too large\n"); return 1; }
    if (n != curn && !extend){ setup(n); curn = n; }
    memset(adj, 0, sizeof adj); int bit = 0;
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1){ adj[i] |= 1 << j; adj[j] |= 1 << i; } bit++; }
    ng++;
    if (extend){ ext_n = n; ext_rec(0, 0); continue; }
    if (!all && !show && (has_claw() || has_net())) continue;
    kept++;
    memset(typecount, 0, sizeof typecount); nb = 0; stable(0);
    __int128 x[PMAX], c[PMAX];
    for (int i = 0; i < np; i++){ __int128 f = typecount[i]; int r[NMAX + 1] = {0};
      for (int t = 0; t < plen[i]; t++) r[part[i][t]]++;
      for (int s = 1; s <= N; s++) for (int q = 2; q <= r[s]; q++) f *= q;
      x[i] = f; }
    for (int l = 0; l < np; l++){                        /* lambda = part[l], in decreasing lex order */
      __int128 s = x[l];
      for (int mu = 0; mu < np; mu++) if (conj_[mu] < l) s -= c[mu]*M[mu][l];
      c[conj_[l]] = s;
    }
    int bad = 0;
    for (int i = 0; i < np; i++) if (c[i] < 0) bad = 1;
    if (bad || show){
      if (bad) neg++;
      printf("%s %s", bad ? "NEG" : "EXP", line);
      for (int i = 0; i < np; i++) if (c[i]){ printf(" e("); for (int t = 0; t < plen[i]; t++) printf("%s%d", t ? "," : "", part[i][t]); printf(")="); pr128(c[i]); }
      printf("\n"); fflush(stdout);
    }
  }
  if (extend) fprintf(stderr, "read=%ld extensions=%ld\n", ng, ext_out);
  else printf("graphs=%ld kept=%ld not-e-positive=%ld\n", ng, kept, neg);
}
