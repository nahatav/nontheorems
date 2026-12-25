/* OEIS A346607: a(n) = A047994(n) - A344005(n); conjecture a(n) >= 0 (verified n <= 10^5 in the entry).
   A047994(n) = prod (p^e - 1) (unitary totient); A344005(n) = least m >= 1 with n | m(m+1).
   m(m+1) == 0 mod n iff for each prime power q = p^e || n, m == 0 or -1 mod q; take the least CRT solution >= 1.
   usage: a346607 N  (prints every n <= N with a(n) < 0, then a summary) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef int64_t i64; typedef __int128 i128;
static i64 inv(i64 a, i64 m){ i64 t=0,nt=1,r=m,nr=a%m; if(nr<0)nr+=m; while(nr){ i64 q=r/nr,x=t-q*nt; t=nt; nt=x; x=r-q*nr; r=nr; nr=x; } return t<0?t+m:t; }
int main(int c, char **v){
  i64 N = atoll(v[1]); uint32_t *spf = calloc(N+1, 4);
  for (i64 i = 2; i <= N; i++) if (!spf[i]) for (i64 j = i; j <= N; j += i) if (!spf[j]) spf[j] = i;
  i64 bad = 0, zeros = 0, minratio_n = 0; double minratio = 9;
  for (i64 n = 2; n <= N; n++){
    i64 q[16]; int k = 0; i64 x = n;
    while (x > 1){ i64 p = spf[x], pe = 1; while (x % p == 0){ x /= p; pe *= p; } q[k++] = pe; }
    i64 u = 1; for (int i = 0; i < k; i++) u *= q[i] - 1;
    /* CRT basis: e_i == 1 mod q_i, 0 mod others */
    i64 e[16]; for (int i = 0; i < k; i++){ i64 M = n / q[i]; e[i] = (i64)((i128)M * inv(M % q[i], q[i]) % n); }
    i64 best = n - 1;                                  /* m = n-1 always works */
    for (int s = 1; s < (1 << k) - 1; s++){            /* bit i set: m == -1 mod q_i, else 0 */
      i128 m = 0; for (int i = 0; i < k; i++) if (s >> i & 1) m += (i128)(n - 1) * e[i] % n;   /* -1 * e_i */
      i64 mm = (i64)(m % n); if (mm >= 1 && mm < best) best = mm;
    }
    i64 a = u - best;
    if (a < 0){ bad++; if (bad <= 50) printf("COUNTEREXAMPLE n=%lld uphi=%lld A344005=%lld\n", (long long)n, (long long)u, (long long)best); }
    if (a == 0) zeros++;
    double r = (double)u / best; if (r < minratio){ minratio = r; minratio_n = n; }
  }
  printf("N=%lld negatives=%lld zeros=%lld min uphi/A344005=%.6f at n=%lld\n", (long long)N, (long long)bad, (long long)zeros, minratio, (long long)minratio_n);
}
