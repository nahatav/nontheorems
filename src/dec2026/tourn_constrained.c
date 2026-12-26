/* Random walk by directed-triangle reversals that never reverses a forced arc.  Reads the start tournament and the
   forced arcs (mkcon.py output) on stdin.  Usage: gencon n count steps seed */
#include <stdio.h>
#include <stdlib.h>
static unsigned long long s;
static unsigned rnd(void){ s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (unsigned)(s >> 11); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); long cnt = atol(argv[2]), steps = atol(argv[3]); s = 0x9E3779B97F4A7C15ULL ^ atoll(argv[4]);
  static unsigned char a[64][64], f[64][64]; char line[4096];
  if (!fgets(line, sizeof line, stdin)) return 1;
  int p = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++, p++){ if (line[p] == '1') a[i][j] = 1; else a[j][i] = 1; }
  int u, v; while (scanf("%d %d", &u, &v) == 2) f[u][v] = f[v][u] = 1;
  for (long c = 0; c < cnt; c++){
    for (long t = 0; t < steps; t++){
      int x = rnd() % n, y = rnd() % n, z = rnd() % n;
      if (x == y || y == z || x == z) continue;
      if (a[x][y] && a[y][z] && a[z][x] && !f[x][y] && !f[y][z] && !f[z][x]){ a[x][y]=a[y][z]=a[z][x]=0; a[y][x]=a[z][y]=a[x][z]=1; }
    }
    p = 0; for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) line[p++] = a[i][j] ? '1' : '0';
    line[p] = 0; puts(line);
  }
  return 0;
}
