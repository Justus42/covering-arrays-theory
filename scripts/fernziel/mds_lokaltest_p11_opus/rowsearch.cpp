// Zufallsgesteuerte Tiefensuche nach Zeilen bei p = 11 (Positivzeugen, kein
// Ausschluss): Partition der 165 Tripel aus {0..10} in zehn Zellen, jede Zelle
// paar-disjunkt, jede Ecke in jeder Zelle Grad 4 oder 5.
// Optional Zielprofil n17 n16 n15 (Zellgroessen 17/16/15) und Startwert.
// Ausgabe: eine Zeile mit 165 Farben in lexikographischer Tripelfolge.
// Aufruf: rowsearch seed n17 n16 n15 [maxrestarts]
#include <bits/stdc++.h>
using namespace std;
static const int P = 11, Q = 10, NT = 165;
int tri[NT][3];
int pairId[P][P];
vector<int> pairTri[55];   // 9 Tripel je Paar
vector<int> vertTri[P];    // 45 Tripel je Ecke
int col[NT];
int usedPair[55];          // Bitmaske belegter Farben am Paar
int degc[P][Q];            // Grad von Ecke in Farbe
int sizeC[Q];
int target[Q];
mt19937_64 rng;
long long nodes, nodeLimit;

int domainOf(int T) {
    int m = 0;
    for (int a = 0; a < 3; a++)
        for (int b = a + 1; b < 3; b++) m |= usedPair[pairId[tri[T][a]][tri[T][b]]];
    return (~m) & ((1 << Q) - 1);
}

// Vorauspruefung: jede Ecke i und Farbe c braucht noch >= 4 - deg Tripel mit c im Bereich
bool feasible() {
    for (int i = 0; i < P; i++) {
        int need[Q], avail[Q];
        for (int c = 0; c < Q; c++) { need[c] = max(0, 4 - degc[i][c]); avail[c] = 0; }
        for (int T : vertTri[i]) if (col[T] < 0) {
            int d = domainOf(T);
            if (!d) return false;
            for (int c = 0; c < Q; c++) if (d >> c & 1) avail[c]++;
        }
        for (int c = 0; c < Q; c++) if (avail[c] < need[c]) return false;
        // Paarweise: Ecke i hat 45 Tripel, uebrige Kapazitaet
    }
    for (int c = 0; c < Q; c++) if (target[c] && sizeC[c] > target[c]) return false;
    return true;
}

bool dfs(int left) {
    if (++nodes > nodeLimit) return false;
    if (left == 0) {
        for (int c = 0; c < Q; c++) if (target[c] && sizeC[c] != target[c]) return false;
        return true;
    }
    // MRV
    int best = -1, bd = 99; vector<int> ties;
    for (int T = 0; T < NT; T++) if (col[T] < 0) {
        int d = __builtin_popcount(domainOf(T));
        if (d < bd) { bd = d; ties.clear(); ties.push_back(T); }
        else if (d == bd) ties.push_back(T);
    }
    if (bd == 0) return false;
    best = ties[rng() % ties.size()];
    int d = domainOf(best);
    vector<int> cs;
    for (int c = 0; c < Q; c++) if (d >> c & 1) cs.push_back(c);
    shuffle(cs.begin(), cs.end(), rng);
    for (int c : cs) {
        col[best] = c; sizeC[c]++;
        int *t = tri[best];
        for (int a = 0; a < 3; a++) {
            degc[t[a]][c]++;
            for (int b = a + 1; b < 3; b++) usedPair[pairId[t[a]][t[b]]] |= 1 << c;
        }
        bool ok = true;
        for (int a = 0; a < 3; a++) if (degc[t[a]][c] > 5) ok = false;
        if (ok && feasible() && dfs(left - 1)) return true;
        for (int a = 0; a < 3; a++) {
            degc[t[a]][c]--;
            for (int b = a + 1; b < 3; b++) usedPair[pairId[t[a]][t[b]]] &= ~(1 << c);
        }
        col[best] = -1; sizeC[c]--;
        if (nodes > nodeLimit) return false;
    }
    return false;
}

int main(int argc, char **argv) {
    uint64_t seed = argc > 1 ? atoll(argv[1]) : 1;
    int prof[3] = {0, 0, 0};
    if (argc > 4) for (int k = 0; k < 3; k++) prof[k] = atoi(argv[2 + k]);
    int maxr = argc > 5 ? atoi(argv[5]) : 1000;
    rng.seed(seed);
    int n = 0, pid = 0;
    for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) pairId[i][j] = pairId[j][i] = pid++;
    for (int i = 0; i < P; i++) for (int j = i + 1; j < P; j++) for (int k = j + 1; k < P; k++) {
        tri[n][0] = i; tri[n][1] = j; tri[n][2] = k;
        pairTri[pairId[i][j]].push_back(n); pairTri[pairId[i][k]].push_back(n); pairTri[pairId[j][k]].push_back(n);
        vertTri[i].push_back(n); vertTri[j].push_back(n); vertTri[k].push_back(n);
        n++;
    }
    int c = 0;
    if (prof[0] + prof[1] + prof[2] == Q) {
        for (int k = 0; k < prof[0]; k++) target[c++] = 17;
        for (int k = 0; k < prof[1]; k++) target[c++] = 16;
        for (int k = 0; k < prof[2]; k++) target[c++] = 15;
    }
    for (int r = 0; r < maxr; r++) {
        memset(col, -1, sizeof col); memset(usedPair, 0, sizeof usedPair);
        memset(degc, 0, sizeof degc); memset(sizeC, 0, sizeof sizeC);
        nodes = 0; nodeLimit = 200000;
        if (dfs(NT)) {
            fprintf(stderr, "Treffer nach %d Neustarts\n", r);
            for (int T = 0; T < NT; T++) printf("%d", col[T]);
            printf("\n");
            return 0;
        }
    }
    fprintf(stderr, "kein Treffer\n");
    return 1;
}
