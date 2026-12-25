// Exact sum-color cost s(G) of the slow-coloring game (Mahoney-Puleo-West), arXiv 2612.32287.
// s(U) = max over nonempty M subset of U of |M| + min over nonempty independent D subset of M of s(U \ D), s(empty) = 0.
// For each U the inner min over D subset of M is a subset-min (zeta) transform, so the cost is about n 3^n.
// Also computes the chromatic sum Sigma(G) by DP over independent sets: Sigma(U) = min over indep D of |U| + Sigma(U\D)
// (each round's colour class adds one to every vertex still uncoloured).
// input: lines "name n u-v u-v ..." ; output: name n s Sigma
#include <cstdio>
#include <cstring>
#include <vector>
#include <string>
#include <iostream>
#include <sstream>
#include <immintrin.h>
using namespace std;
int main() {
    string line;
    while (getline(cin, line)) {
        if (line.empty()) continue;
        istringstream is(line); string name; int n; is >> name >> n;
        vector<unsigned> adj(n, 0); string e;
        while (is >> e) { int a, b; sscanf(e.c_str(), "%d-%d", &a, &b); adj[a] |= 1u << b; adj[b] |= 1u << a; }
        unsigned N = 1u << n;
        vector<char> indep(N, 1);
        for (unsigned x = 1; x < N; x++) { int v = __builtin_ctz(x); unsigned r = x & (x - 1); indep[x] = indep[r] && !(adj[v] & r); }
        vector<unsigned short> s(N, 0), sig(N, 0);
        vector<unsigned short> f;
        const unsigned short INF = 65535;
        for (unsigned U = 1; U < N; U++) {
            int k = __builtin_popcount(U); unsigned K = 1u << k; f.assign(K, INF);
            unsigned short best = INF;
            for (unsigned x = 1; x < K; x++) {
                unsigned D = _pdep_u32(x, U);
                if (indep[D]) { f[x] = s[U ^ D]; unsigned short c = k + sig[U ^ D]; if (c < best) best = c; }
            }
            sig[U] = best;
            for (int b = 0; b < k; b++) for (unsigned x = 0; x < K; x++) if (x >> b & 1) { unsigned short y = f[x ^ (1u << b)]; if (y < f[x]) f[x] = y; }
            unsigned short mx = 0;
            for (unsigned x = 1; x < K; x++) { unsigned short v = __builtin_popcount(x) + f[x]; if (v > mx) mx = v; }
            s[U] = mx;
        }
        printf("%s %d %d %d\n", name.c_str(), n, s[N - 1], sig[N - 1]); fflush(stdout);
    }
}
