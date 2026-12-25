// Exact damage number dmg(G) and zombie damage number zdmg(G) (arXiv 2607.16382, Davila), by retrograde analysis.
// Rules (paper, Section 1): the pursuer picks a start vertex, then the robber/survivor. Each round the pursuer moves first
// (cop: pass or move to a neighbour; zombie: must move to a neighbour one step closer to the survivor), capturing if it
// lands on the robber. Otherwise the robber passes or moves, and the vertex it occupied at the start of its move is damaged.
// Value: distinct damaged vertices; pursuer minimises, robber maximises. Computed over all damaged sets D (n <= 16), for each
// D as the least fixed point from the lower bound |D| (the robber must actually reach new damage).
// Input: graph6 lines on stdin. Output: "g6 n dmg zdmg".
#include <cstdio>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
typedef unsigned char u8;
int n; int adj[20]; int dist[20][20];
static int pc(unsigned x) { return __builtin_popcount(x); }
int solve(bool zombie) {
    int S = 1 << n; std::vector<u8> V((size_t)S * n * n, 0);
    std::vector<int> mv[20][20];      // pursuer moves from c when robber at r
    for (int c = 0; c < n; c++) for (int r = 0; r < n; r++) {
        mv[c][r].clear();
        if (zombie) { for (int z = 0; z < n; z++) if (adj[c] >> z & 1 && dist[z][r] == dist[c][r] - 1) mv[c][r].push_back(z); }
        else { mv[c][r].push_back(c); for (int z = 0; z < n; z++) if (adj[c] >> z & 1) mv[c][r].push_back(z); }
    }
    for (int D = S - 1; D >= 0; D--) {
        u8* cur = &V[(size_t)D * n * n]; int base = pc(D);
        for (int i = 0; i < n * n; i++) cur[i] = base;
        bool changed = true;
        while (changed) {
            changed = false;
            for (int c = 0; c < n; c++) for (int r = 0; r < n; r++) {
                if (c == r) continue;
                int best = 255;
                if (mv[c][r].empty()) best = base;   // zombie with no legal move cannot happen in a connected graph
                for (int z : mv[c][r]) {
                    int val;
                    if (z == r) val = base;
                    else {
                        int D2 = D | (1 << r); u8* nxt = &V[(size_t)D2 * n * n]; int m = 0;
                        for (int t = -1; t < n; t++) {
                            int r2 = (t < 0) ? r : t;
                            if (t >= 0 && !(adj[r] >> t & 1)) continue;
                            int v = (r2 == z) ? pc(D2) : nxt[z * n + r2];
                            if (v > m) m = v;
                        }
                        val = m;
                    }
                    if (val < best) best = val;
                }
                if (best > cur[c * n + r]) { cur[c * n + r] = best; changed = true; }
            }
        }
    }
    int ans = 255;
    for (int c = 0; c < n; c++) { int m = 0; for (int r = 0; r < n; r++) if (r != c && V[c * n + r] > m) m = V[c * n + r]; ans = std::min(ans, m); }
    return ans;
}
int main(int argc, char** argv) {
    char line[256]; bool wantdmg = !(argc > 1 && !strcmp(argv[1], "z"));
    while (fgets(line, sizeof line, stdin)) {
        std::string s(line); while (!s.empty() && (s.back() == '\n' || s.back() == '\r')) s.pop_back();
        if (s.empty()) continue;
        n = s[0] - 63; if (n > 16) { fprintf(stderr, "n > 16\n"); return 1; }
        for (int i = 0; i < n; i++) adj[i] = 0;
        int k = 0;
        for (int j = 1; j < n; j++) for (int i = 0; i < j; i++, k++) {
            int ch = s[1 + k / 6] - 63; if (ch >> (5 - k % 6) & 1) { adj[i] |= 1 << j; adj[j] |= 1 << i; }
        }
        for (int a = 0; a < n; a++) { for (int b = 0; b < n; b++) dist[a][b] = 99; dist[a][a] = 0; std::vector<int> q{a};
            for (size_t h = 0; h < q.size(); h++) for (int b = 0; b < n; b++) if (adj[q[h]] >> b & 1 && dist[a][b] == 99) { dist[a][b] = dist[a][q[h]] + 1; q.push_back(b); } }
        int d = wantdmg ? solve(false) : -1, z = solve(true);
        printf("%s %d %d %d\n", s.c_str(), n, d, z); fflush(stdout);
    }
}
