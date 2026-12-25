// Coefficients of sum P_{l,mu}(n) q^n = f2 fl^2 fmu f(2 l mu) / (f1^2 f(2l) f(2mu) f(l mu))  (arXiv 2612.27900, (1.1))
// modulo M, up to q^N, with f_k = prod (1 - q^{kj}) applied by Euler's pentagonal series.
// usage: rop L MU M N   then reads queries "a b" from stdin and prints P(a) mod M for each, or "check base step k p e"
// lines of the form: prints every n in [0, count) with P(base*(n+1)-1) mod p^e != 0.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
using namespace std;
typedef int64_t i64;
static i64 M; static long N;
vector<pair<long,int>> pent(long lim) {               // exponents e with sign s of prod (1 - q^j), e >= 1
    vector<pair<long,int>> v;
    for (long m = 1;; m++) {
        long e1 = m * (3 * m - 1) / 2, e2 = m * (3 * m + 1) / 2; int s = (m & 1) ? -1 : 1;
        if (e1 > lim) break; v.push_back({e1, s}); if (e2 <= lim) v.push_back({e2, s});
    }
    return v;
}
void mul(vector<i64>& a, long k) {                     // a *= f_k, in place, high to low
    auto P = pent(N / k);
    for (long n = N; n >= 0; n--) { i64 s = a[n];
        for (auto& [e, sg] : P) { long j = n - k * e; if (j < 0) break; s += sg * a[j]; }
        s %= M; if (s < 0) s += M; a[n] = s; }
}
void dvd(vector<i64>& a, long k) {                     // a /= f_k, in place, low to high
    auto P = pent(N / k);
    for (long n = 0; n <= N; n++) { i64 s = a[n];
        for (auto& [e, sg] : P) { long j = n - k * e; if (j < 0) break; s -= sg * a[j]; }
        s %= M; if (s < 0) s += M; a[n] = s; }
}
int main(int argc, char** argv) {
    long L = atol(argv[1]), MU = atol(argv[2]); M = atoll(argv[3]); N = atol(argv[4]);
    vector<i64> a(N + 1, 0); a[0] = 1;
    mul(a, 2); mul(a, L); mul(a, L); mul(a, MU); mul(a, 2 * L * MU);
    dvd(a, 1); dvd(a, 1); dvd(a, 2 * L); dvd(a, 2 * MU); dvd(a, L * MU);
    char op[16];
    while (scanf("%15s", op) == 1) {
        if (op[0] == 'v') { long x; scanf("%ld", &x); printf("P(%ld) mod %lld = %lld\n", x, (long long)M, (long long)a[x]); }
        else {                                          // check base p e  : all n with base*(n+1)-1 <= N
            long base, p, e; scanf("%ld %ld %ld", &base, &p, &e); long q = 1; for (int i = 0; i < e; i++) q *= p;
            long cnt = 0, bad = 0, first = -1;
            for (long n = 0; base * (n + 1) - 1 <= N; n++) { cnt++; if (a[base * (n + 1) - 1] % q) { bad++; if (first < 0) first = n; } }
            printf("base %ld mod %ld^%ld: %ld values of n checked, %ld fail, first failing n = %ld\n", base, p, e, cnt, bad, first);
        }
        fflush(stdout);
    }
}
