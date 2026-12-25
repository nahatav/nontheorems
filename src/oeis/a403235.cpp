// OEIS A403235: k such that some k consecutive Fibonacci numbers have sum of squares divisible by k,
// i.e. F(i+k-1)F(i+k) - F(i-1)F(i) == 0 (mod k) for some i in [1, pisano(k)].
// Conjecture (entry, Dec 2026): no prime power p^e with e >= 2 and p != 5 is a term.
// usage: a403235 LIMIT   -> tests every prime power p^e <= LIMIT, e >= 2; prints any that are terms.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cstdint>
using namespace std;
typedef unsigned long long u64; typedef __uint128_t u128;
int isterm(u64 k) {
    // walk pairs (F(i-1), F(i)) and (F(i+k-1), F(i+k)) together mod k over one Pisano period
    u64 a = 0, b = 1; // F(0), F(1)
    // advance second pair by k steps: (F(k), F(k+1))
    u64 c = 0, d = 1; for (u64 j = 0; j < k; j++) { u64 t = (c + d) % k; c = d; d = t; }
    // i = 1: first pair (F0,F1), second (F(k),F(k+1))
    u64 i = 0;
    while (true) {
        i++;
        if ((u64)(((u128)c * d) % k) == (u64)(((u128)a * b) % k)) return 1;
        u64 t = (a + b) % k; a = b; b = t; t = (c + d) % k; c = d; d = t;
        if (a == 0 && b == 1) return 0; // completed a period
        if (i > 6 * k + 10) return 0;
    }
}
int main(int argc, char** argv) {
    u64 L = atoll(argv[1]); u64 P = 1; while (P * P <= L) P++;
    vector<char> comp(P + 1, 0); long tested = 0;
    for (u64 p = 2; p <= P; p++) {
        if (comp[p]) continue;
        for (u64 q = p * p; q <= P; q += p) comp[q] = 1;
        for (u64 q = p * p; q <= L; q *= p) { tested++; if (isterm(q)) printf("term %llu = %llu^e\n", q, p); if (q > L / p) break; }
    }
    printf("tested %ld prime powers up to %llu\n", tested, L);
}
