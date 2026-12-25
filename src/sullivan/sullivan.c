/* Sullivan's conjecture: every oriented graph has a vertex v with |N++(v)| >= |N-(v)|,
   where N++(v) is the set of vertices at out-distance exactly 2 from v and N-(v) the in-neighbourhood.
   Reads digraph6 (as written by nauty-directg -o) on stdin; prints every digraph with no such vertex,
   and at the end the number read and the number of counterexamples.
   With any argument it tests the strict version instead, which is false (the directed triangle), as a control. */
#include <stdio.h>
#include <string.h>
int main(int argc, char **argv) {
    int strict = argc > 1;                 /* control: the false strict version |N++| > |N-| */
    char line[512]; long cnt = 0, bad = 0;
    while (fgets(line, sizeof line, stdin)) {
        if (line[0] != '&') continue;
        int n = line[1] - 63, k = 0; unsigned out[32] = {0}, in[32] = {0};
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++, k++)
            if (((line[2 + k / 6] - 63) >> (5 - k % 6)) & 1) { out[i] |= 1u << j; in[j] |= 1u << i; }
        cnt++; int ok = 0;
        for (int v = 0; v < n && !ok; v++) {
            unsigned two = 0, o = out[v];
            for (int u = 0; u < n; u++) if (o >> u & 1) two |= out[u];
            two &= ~o & ~(1u << v);
            if (__builtin_popcount(two) - __builtin_popcount(in[v]) >= strict) ok = 1;
        }
        if (!ok) { bad++; fputs(line, stdout); }
    }
    printf("read %ld digraphs, %ld with no Sullivan vertex\n", cnt, bad);
    return 0;
}
