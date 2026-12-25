/* Two AutoGraphiX conjectures of Aouchiche and Hansen (Networks 58, 2011), proved for trees only by Sedlar
   (arXiv 1204.1184, Filomat 2013), Conjectures 2 and 3 there. For connected G on n >= 3 vertices, with remoteness
   rho = max_v T(v)/(n-1), average eccentricity ecc and radius r:
     C2: ecc - rho <= (3n+1)(n-1)/(4n) - n/2 (n odd),  (n-1)/4 - 1/(4n-4) (n even)
     C3: rho - r  >= (3-n)/4 (n odd),                  n^2/(4n-4) - n/2 (n even)
   All quantities are rational, so the comparison is exact in integers (scaled by 4n(n-1)).
   Prints VIOL lines and, per conjecture, the best value and how many graphs attain the bound.  usage: geng -c n | agx */
#include <stdio.h>
#include <string.h>
#define MX 40
int main(void){
  char line[512]; long ng = 0, v2 = 0, v3 = 0, e2 = 0, e3 = 0; long best2 = -1L<<60, best3 = 1L<<60; char b2[512] = "", b3[512] = ""; int N = 0;
  static int A[MX][MX];
  while (fgets(line, sizeof line, stdin)){
    line[strcspn(line, "\r\n")] = 0; if (!line[0]) continue;
    int n = line[0] - 63, bit = 0; N = n; memset(A, 0, sizeof A);
    for (int j = 1; j < n; j++) for (int i = 0; i < j; i++){ if ((line[1 + bit/6] - 63) >> (5 - bit%6) & 1) A[i][j] = A[j][i] = 1; bit++; }
    if (n < 3) continue; ng++;
    long T = 0, Se = 0; int r = 1 << 20;
    for (int s = 0; s < n; s++){ int d[MX]; for (int i = 0; i < n; i++) d[i] = -1; d[s] = 0; int q[MX], h = 0, t = 0; q[t++] = s; long sum = 0; int ec = 0;
      while (h < t){ int x = q[h++]; sum += d[x]; if (d[x] > ec) ec = d[x]; for (int y = 0; y < n; y++) if (A[x][y] && d[y] < 0){ d[y] = d[x] + 1; q[t++] = y; } }
      if (sum > T) T = sum; Se += ec; if (ec < r) r = ec; }
    long N1 = n - 1;
    /* C2 scaled by 4n(n-1): 4(n-1)Se - 4nT <= B2 */
    long lhs2 = 4*N1*Se - 4L*n*T, B2 = (n % 2) ? (long)(n*n - 2*n - 1)*N1 : (long)(n*n - 2*n)*n;
    /* C3 scaled by 4(n-1): 4T - 4(n-1)r >= B3 */
    long lhs3 = 4*T - 4*N1*r, B3 = (n % 2) ? (long)(3 - n)*N1 : (long)(2*n - n*n);
    if (lhs2 > B2){ v2++; printf("VIOL C2 %s ecc-rho exceeds bound by %ld/(4n(n-1))\n", line, lhs2 - B2); fflush(stdout); }
    if (lhs2 == B2) e2++;
    if (lhs3 < B3){ v3++; printf("VIOL C3 %s rho-r below bound by %ld/(4(n-1))\n", line, B3 - lhs3); fflush(stdout); }
    if (lhs3 == B3) e3++;
    if (lhs2 > best2){ best2 = lhs2; strcpy(b2, line); }
    if (lhs3 < best3){ best3 = lhs3; strcpy(b3, line); }
  }
  long B2 = (N % 2) ? (long)(N*N - 2*N - 1)*(N-1) : (long)(N*N - 2*N)*N, B3 = (N % 2) ? (long)(3 - N)*(N-1) : (long)(2*N - N*N);
  printf("n=%d graphs=%ld | C2 violations=%ld equality=%ld best slack=%ld %s | C3 violations=%ld equality=%ld best slack=%ld %s\n",
         N, ng, v2, e2, B2 - best2, b2, v3, e3, best3 - B3, b3);
}
