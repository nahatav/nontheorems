// r-good primes (arXiv 2612.35186, Definition 2.3 / Conjecture 2.5).
// m (prime, coprime to 6) is r-good iff the values p_r(N) mod m, over N >= ceil(r/24) with 24N = r (mod m), hit every
// residue mod m. p_r = coefficients of prod (1-q^n)^(-r), computed by dividing r times by Euler's pentagonal series,
// modulo M = product of a batch of primes (M < 2^31; sums accumulated in int64).
// usage: rgood R NMAX m1 m2 ...   prints per m: r m samples missing_count first_missing  (missing_count 0 = r-good)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
using namespace std;
int main(int argc, char** argv) {
    int r = atoi(argv[1]); long N = atol(argv[2]);
    vector<long> ms; for (int i = 3; i < argc; i++) ms.push_back(atol(argv[i]));
    // batch primes so that the product stays below 2^31
    size_t i = 0;
    while (i < ms.size()) {
        vector<long> batch; long M = 1;
        while (i < ms.size() && M * ms[i] < (1L << 31)) { M *= ms[i]; batch.push_back(ms[i]); i++; }
        vector<int64_t> a(N + 1, 0); a[0] = 1;
        vector<pair<long,int>> pent; // (offset, sign) of prod(1-q^n) excluding the constant term
        for (long k = 1;; k++) {
            long g1 = k * (3 * k - 1) / 2, g2 = k * (3 * k + 1) / 2; int s = (k % 2) ? 1 : -1;
            if (g1 > N) break;
            pent.push_back({g1, s}); if (g2 <= N) pent.push_back({g2, s});
        }
        for (int t = 0; t < r; t++) { // a <- a / prod(1-q^n):  c_n = a_n + sum_k s_k c_{n-g_k}
            vector<int64_t> c(N + 1);
            for (long n = 0; n <= N; n++) {
                int64_t acc = a[n];
                for (auto& [g, s] : pent) { if (g > n) break; acc += s * c[n - g]; }
                acc %= M; if (acc < 0) acc += M; c[n] = acc;
            }
            a.swap(c);
        }
        for (long m : batch) {
            long inv24 = 1; while ((24 * inv24) % m != 1) inv24++;
            long c0 = ((long)r % m) * inv24 % m; long start = (r + 23) / 24;
            vector<char> seen(m, 0); long cnt = 0, samples = 0;
            for (long Nn = c0; Nn <= N; Nn += m) { if (Nn < start) continue; samples++; int v = a[Nn] % m; if (!seen[v]) { seen[v] = 1; cnt++; } }
            long firstmiss = -1; for (long v = 0; v < m; v++) if (!seen[v]) { firstmiss = v; break; }
            printf("%d %ld %ld %ld %ld\n", r, m, samples, m - cnt, firstmiss); fflush(stdout);
        }
    }
}
