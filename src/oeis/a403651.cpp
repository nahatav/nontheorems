// OEIS A403651: lexicographically earliest increasing sequence, a(1)=1, a(2)=2, with no term equal to
// v(k) = -2a(k) + 2a(k+1) + 2a(k+2). Since v(n-2) = 2a(n) + 2(a(n-1) - a(n-2)) > a(n), the rule is: the next term is the
// least x > a(n-1) not yet forbidden; then forbid v. Conjecture (entry): #{n : a(n) <= 12*2^m - 1} = 9*2^m - F(m), checked m <= 23.
// usage: a403651 MMAX     prints m, count, 9*2^m - F(m)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
using namespace std;
int main(int argc, char** argv) {
    int M = atoi(argv[1]); uint64_t X = 12ULL << M;           // values up to X - 1
    vector<uint64_t> forb((2 * X + 4096) / 64 + 2, 0);       // v = 2x + 2(gap) < 2X + 4096 while gaps stay below 2048 (checked)
    auto get = [&](uint64_t i) { return (forb[i >> 6] >> (i & 63)) & 1; };
    auto set = [&](uint64_t i) { forb[i >> 6] |= 1ULL << (i & 63); };
    vector<uint64_t> fib(M + 2); fib[0] = 0; fib[1] = 1; for (int i = 2; i <= M + 1; i++) fib[i] = fib[i - 1] + fib[i - 2];
    uint64_t p2 = 1, p1 = 2, count = 2; int m = 0;
    // a(1)=1, a(2)=2 ; thresholds 12*2^m - 1
    vector<uint64_t> first; first.push_back(1); first.push_back(2);
    uint64_t x = 2;
    auto report = [&](uint64_t upto) {
        while (m <= M && (12ULL << m) - 1 < upto) {
            printf("%d %llu %llu %s\n", m, (unsigned long long)count, (unsigned long long)((9ULL << m) - fib[m]), count == (9ULL << m) - fib[m] ? "ok" : "FAIL"); fflush(stdout); m++;
        }
    };
    int printed = 2;
    while (true) {
        x++; if (x >= X) break;
        if (get(x)) continue;
        report(x);                 // all thresholds below x are complete
        uint64_t v = 2 * x + 2 * (p1 - p2); if (p1 - p2 >= 2048) { fprintf(stderr, "gap too large\n"); return 1; } set(v);
        p2 = p1; p1 = x; count++;
        if (printed < 40) { first.push_back(x); printed++; }
    }
    report(X + 1);
    fprintf(stderr, "first terms:"); for (auto t : first) fprintf(stderr, " %llu", (unsigned long long)t); fprintf(stderr, "\n");
}
