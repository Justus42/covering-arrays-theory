// Tabu-Suche fuer Zeilen bei p = 11 (nur Positivzeugen).
// Kosten: Paar-Kollisionen in einer Farbe + Gradabweichungen von [4,5]
// + Abweichung vom Zielprofil (Zellgroessen).  Kosten 0 = gueltige Zeile.
// Aufruf: rowanneal seed n17 n16 n15 [iterationen]
#include <bits/stdc++.h>
using namespace std;
static const int P = 11, Q = 10, NT = 165;
int tri[NT][3], pairId[P][P];
int col[NT], pc[55][Q], dg[P][Q], sz[Q], tgt[Q];

int pairCost(int x) { return x > 1 ? x - 1 : 0; }
int degCost(int d) { return d < 4 ? 4 - d : (d > 5 ? d - 5 : 0); }

long long total() {
    long long c = 0;
    for (int e = 0; e < 55; e++) for (int k = 0; k < Q; k++) c += pairCost(pc[e][k]);
    for (int i = 0; i < P; i++) for (int k = 0; k < Q; k++) c += degCost(dg[i][k]);
    for (int k = 0; k < Q; k++) if (tgt[k]) c += abs(sz[k] - tgt[k]);
    return c;
}

int delta(int T, int from, int to) {
    int d = 0;
    int *t = tri[T];
    for (int a = 0; a < 3; a++) for (int b = a + 1; b < 3; b++) {
        int e = pairId[t[a]][t[b]];
        d += pairCost(pc[e][from] - 1) - pairCost(pc[e][from]);
        d += pairCost(pc[e][to] + 1) - pairCost(pc[e][to]);
    }
    for (int a = 0; a < 3; a++) {
        d += degCost(dg[t[a]][from] - 1) - degCost(dg[t[a]][from]);
        d += degCost(dg[t[a]][to] + 1) - degCost(dg[t[a]][to]);
    }
    if (tgt[from]) d += abs(sz[from] - 1 - tgt[from]) - abs(sz[from] - tgt[from]);
    if (tgt[to]) d += abs(sz[to] + 1 - tgt[to]) - abs(sz[to] - tgt[to]);
    return d;
}

void apply(int T, int from, int to) {
    int *t = tri[T];
    for (int a = 0; a < 3; a++) for (int b = a + 1; b < 3; b++) {
        int e = pairId[t[a]][t[b]];
        pc[e][from]--; pc[e][to]++;
    }
    for (int a = 0; a < 3; a++) { dg[t[a]][from]--; dg[t[a]][to]++; }
    sz[from]--; sz[to]++; col[T] = to;
}

int main(int argc, char **argv) {
    uint64_t seed = argc > 1 ? atoll(argv[1]) : 1;
    int prof[3] = {0, 0, 0};
    if (argc > 4) for (int k = 0; k < 3; k++) prof[k] = atoi(argv[2 + k]);
    long long iters = argc > 5 ? atoll(argv[5]) : 200000000LL;
    mt19937_64 rng(seed);
    int n = 0, pid = 0;
    for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) pairId[i][j] = pairId[j][i] = pid++;
    for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) for (int k = j + 1; k < P; k++) {
        tri[n][0] = i; tri[n][1] = j; tri[n][2] = k; n++;
    }
    int c = 0;
    if (prof[0] + prof[1] + prof[2] == Q) {
        for (int k = 0; k < prof[0]; k++) tgt[c++] = 17;
        for (int k = 0; k < prof[1]; k++) tgt[c++] = 16;
        for (int k = 0; k < prof[2]; k++) tgt[c++] = 15;
    }
    for (int T = 0; T < NT; T++) {
        col[T] = rng() % Q;
        int *t = tri[T];
        for (int a = 0; a < 3; a++) for (int b = a + 1; b < 3; b++) pc[pairId[t[a]][t[b]]][col[T]]++;
        for (int a = 0; a < 3; a++) dg[t[a]][col[T]]++;
        sz[col[T]]++;
    }
    long long cur = total(), best = cur;
    static long long tabu[NT][Q];
    memset(tabu, 0, sizeof tabu);
    for (long long it = 1; it <= iters && cur > 0; it++) {
        int bd = INT_MAX, nb = 0, bT = -1, bc = -1;
        for (int T = 0; T < NT; T++) for (int k = 0; k < Q; k++) {
            if (k == col[T]) continue;
            int d = delta(T, col[T], k);
            bool ok = tabu[T][k] < it || cur + d < best;
            if (!ok) continue;
            if (d < bd) { bd = d; nb = 1; bT = T; bc = k; }
            else if (d == bd && rng() % (++nb) == 0) { bT = T; bc = k; }
        }
        if (bT < 0) continue;
        int from = col[bT];
        apply(bT, from, bc);
        cur += bd;
        tabu[bT][from] = it + 10 + rng() % 20;
        if (cur < best) best = cur;
        if (it % 20000 == 0) fprintf(stderr, "it %lld cur %lld best %lld\n", it, cur, best);
    }
    fprintf(stderr, "Kosten %lld (bestes %lld)\n", cur, best);
    if (cur == 0) {
        for (int T = 0; T < NT; T++) printf("%d", col[T]);
        printf("\n");
        return 0;
    }
    return 1;
}
