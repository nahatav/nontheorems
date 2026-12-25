// Sarmah-Kalita, arXiv 2612.14686, Conjecture 6.12: for n >= 2, c(2^n) mod 4 is 2,1,0,1 for n = 2,3,0,1 (mod 4),
// where c(N) = sum_{k=1}^{floor(sqrt(N-1))} (-1)^k d(N - k^2) and d is the number of divisors. Verified by the authors for n <= 30.
// Computes c(2^n) exactly (as a signed 64-bit integer) by sieving d(2^n - k^2) over k with the roots of k^2 = 2^n (mod p).
// usage: c2n nmin nmax     (n <= 52)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <cmath>
typedef unsigned long long u64; typedef __uint128_t u128;
static u64 mulmod(u64 a, u64 b, u64 m) { return (u128)a * b % m; }
static u64 powmod(u64 a, u64 e, u64 m) { u64 r = 1 % m; a %= m; while (e) { if (e & 1) r = mulmod(r, a, m); a = mulmod(a, a, m); e >>= 1; } return r; }
static long long sqrtmod(u64 a, u64 p) {           // Tonelli-Shanks; -1 if a is not a square mod p (p odd prime)
    a %= p; if (a == 0) return 0;
    if (powmod(a, (p - 1) / 2, p) != 1) return -1;
    u64 q = p - 1, s = 0; while (!(q & 1)) { q >>= 1; s++; }
    u64 z = 2; while (powmod(z, (p - 1) / 2, p) != p - 1) z++;
    u64 M = s, c = powmod(z, q, p), t = powmod(a, q, p), R = powmod(a, (q + 1) / 2, p);
    while (t != 1) { u64 i = 0, tt = t; while (tt != 1) { tt = mulmod(tt, tt, p); i++; }
        u64 b = c; for (u64 j = 0; j + 1 < M - i; j++) b = mulmod(b, b, p);
        M = i; c = mulmod(b, b, p); t = mulmod(t, c, p); R = mulmod(R, b, p); }
    return (long long)R;
}
int main(int argc, char** argv) {
    int n0 = atoi(argv[1]), n1 = atoi(argv[2]);
    u64 P = (u64)1 << ((n1 + 1) / 2 + 1);           // primes up to sqrt(2^n1), with room
    std::vector<char> comp(P + 1, 0); std::vector<u64> primes;
    for (u64 i = 2; i <= P; i++) if (!comp[i]) { primes.push_back(i); for (u64 j = i * i; j <= P; j += i) comp[j] = 1; }
    for (int n = n0; n <= n1; n++) {
        u64 N = (u64)1 << n; u64 K = (u64)sqrtl((long double)(N - 1)); while (K * K > N - 1) K--; while ((K + 1) * (K + 1) <= N - 1) K++;
        std::vector<u64> rem(K + 1); std::vector<uint32_t> d(K + 1, 1);
        for (u64 k = 1; k <= K; k++) { rem[k] = N - k * k; int e = __builtin_ctzll(rem[k]); rem[k] >>= e; d[k] = e + 1; }
        u64 lim = (u64)sqrtl((long double)N) + 1;
        for (u64 p : primes) {
            if (p == 2) continue; if (p > lim) break;
            long long r = sqrtmod(N % p, p); if (r < 0) continue;
            u64 roots[2] = {(u64)r, (p - (u64)r) % p}; int nr = (roots[0] == roots[1]) ? 1 : 2;
            for (int t = 0; t < nr; t++) {
                u64 k = roots[t] == 0 ? p : roots[t];
                for (; k <= K; k += p) { int e = 0; while (rem[k] % p == 0) { rem[k] /= p; e++; } d[k] *= (e + 1); }
            }
        }
        long long c = 0;
        for (u64 k = 1; k <= K; k++) { u64 dk = d[k] * (rem[k] > 1 ? 2 : 1); c += (k & 1) ? -(long long)dk : (long long)dk; }
        int want[4] = {0, 1, 2, 1};   // n mod 4 = 0,1,2,3
        long long cm = ((c % 4) + 4) % 4;
        printf("n=%d K=%llu c(2^n)=%lld  mod 4 = %lld  conjectured %d  %s\n", n, K, c, cm, want[n % 4], (n >= 2 && cm != want[n % 4]) ? "<-- FAILS" : "ok");
        fflush(stdout);
    }
}
