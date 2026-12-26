/* Random near-regular tournaments of even order n: start from the circulant regular tournament
   on n+1 vertices, reverse random directed triangles (this keeps every score and connects all
   tournaments with the same score sequence), then delete vertex n.  Output in gentourng format.
   Usage: gen14 n count steps seed */
#include <stdio.h>
#include <stdlib.h>
static unsigned long long s;
static unsigned rnd(void){ s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (unsigned)(s >> 11); }
int main(int argc, char **argv){
  int n = atoi(argv[1]); long cnt = atol(argv[2]); long steps = atol(argv[3]); s = 0x9E3779B97F4A7C15ULL ^ atoll(argv[4]);
  int N = n + 1, h = n / 2; static unsigned char a[64][64];
  for (int i = 0; i < N; i++) for (int d = 1; d <= h; d++) a[i][(i + d) % N] = 1;
  char line[4096];
  for (long c = 0; c < cnt; c++){
    for (long t = 0; t < steps; t++){
      int x = rnd() % N, y = rnd() % N, z = rnd() % N;
      if (x == y || y == z || x == z) continue;
      if (a[x][y] && a[y][z] && a[z][x]){ a[x][y]=a[y][z]=a[z][x]=0; a[y][x]=a[z][y]=a[x][z]=1; }
    }
    int p = 0;
    for (int i = 0; i < n; i++) for (int j = i + 1; j < n; j++) line[p++] = a[i][j] ? '1' : '0';
    line[p] = 0; puts(line);
  }
  return 0;
}
