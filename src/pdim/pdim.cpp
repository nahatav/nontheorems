// Probabilistic mixed metric dimension (arXiv 2612.35538, Geneson): pdim_m(G) = sum_k (N_k / C(n,k)) * n/(n-k),
// N_k = number of k-sets of vertices that do not resolve V(G) u E(G) (mixed notion: d(s, uv) = min(d(s,u), d(s,v))).
// Reads graph6 lines; prints "g6 pdim_m" for graphs with pdim_m <= bound + 1e-9 (bound = argument, default: print all).
// S resolves iff S meets D(a,b) for every pair of elements a != b, D(a,b) = vertices that see a and b at different distances.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>
using namespace std;
int main(int argc, char** argv) {
    double bound = argc > 1 ? atof(argv[1]) : 1e18;
    char line[256];
    while (fgets(line, sizeof line, stdin)) {
        int L = strlen(line); while (L && (line[L-1] == '\n' || line[L-1] == '\r')) line[--L] = 0;
        int n = line[0] - 63; vector<int> adj(n, 0); int k = 0;
        for (int j = 0; j < n; j++) for (int i = 0; i < j; i++) {
            int byte = 1 + k / 6, bit = 5 - k % 6;
            if (((line[byte] - 63) >> bit) & 1) { adj[i] |= 1 << j; adj[j] |= 1 << i; }
            k++;
        }
        int d[32][32];
        for (int s = 0; s < n; s++) {                                   // BFS distances
            for (int v = 0; v < n; v++) d[s][v] = -1;
            d[s][s] = 0; int fr = 1 << s, seen = fr, dist = 0;
            while (fr) { dist++; int nx = 0; for (int v = 0; v < n; v++) if (fr >> v & 1) nx |= adj[v];
                         nx &= ~seen; for (int v = 0; v < n; v++) if (nx >> v & 1) d[s][v] = dist; seen |= nx; fr = nx; }
        }
        vector<vector<int>> el;                                         // element distance vectors: vertices, then edges
        for (int v = 0; v < n; v++) { vector<int> e(n); for (int s = 0; s < n; s++) e[s] = d[s][v]; el.push_back(e); }
        for (int u = 0; u < n; u++) for (int v = u + 1; v < n; v++) if (adj[u] >> v & 1) {
            vector<int> e(n); for (int s = 0; s < n; s++) e[s] = min(d[s][u], d[s][v]); el.push_back(e); }
        vector<int> masks;
        for (size_t a = 0; a < el.size(); a++) for (size_t b = a + 1; b < el.size(); b++) {
            int m = 0; for (int s = 0; s < n; s++) if (el[a][s] != el[b][s]) m |= 1 << s;
            masks.push_back(m);
        }
        sort(masks.begin(), masks.end(), [](int x, int y){ return __builtin_popcount(x) < __builtin_popcount(y); });
        vector<int> mins;                                               // inclusion-minimal masks only
        for (int m : masks) { bool sup = false; for (int q : mins) if ((q & m) == q) { sup = true; break; } if (!sup) mins.push_back(m); }
        vector<long long> N(n + 1, 0);
        for (int S = 0; S < (1 << n); S++) {
            bool res = true; for (int q : mins) if (!(q & S)) { res = false; break; }
            if (!res) N[__builtin_popcount(S)]++;
        }
        double p = 0, C = 1;                                            // C = binomial(n, k)
        for (int kk = 0; kk < n; kk++) { p += (double)N[kk] / C * n / (n - kk); C = C * (n - kk) / (kk + 1); }
        if (p <= bound + 1e-9) printf("%s %.12f\n", line, p);
    }
}
