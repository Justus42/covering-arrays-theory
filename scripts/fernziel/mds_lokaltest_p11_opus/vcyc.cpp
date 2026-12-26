// Vollstaendige Suche: zyklischer Dreierstern-Ansatz V_cyc(p), Dokument §7.
// Kanten des K_q (q = p-1) erhalten Labels (g,h) in Z_q^2 mit
//   (1) an jeder Ecke sind g, h und d = g - h jeweils paarweise verschieden;
//   (2) alle Paare (g,h) global verschieden;
//   (3) jede Farbklasse von g, h, d hat mindestens q/2 - 1 Kanten.
// Normierung (Dokument §7): Ecke 0 hat g(0,j) = j-1 (j = 1..q-1), fehlendes
// g = q-1, fehlendes h = q-1; die h-Werte am Stern von 0 durchlaufen alle
// Nahtransversalen sigma.  Ohne Suchlimit, ohne Zufall.
// Aufruf: vcyc p [nur_sigma_index]   Ausgabe: je sigma Knoten und Treffer.
#include <bits/stdc++.h>
using namespace std;
int p, q, NE;
vector<pair<int,int>> E;
int eid[16][16];
int G[200], H[200];          // -1 = offen
unsigned usedG[16], usedH[16], usedD[16];
vector<char> usedGH;
long long nodes, found;
bool stopFirst = true;

inline int md(int x) { return ((x % q) + q) % q; }

// Domaene einer offenen Kante als Liste (x,y)
int domain(int k, int *buf) {
    int u = E[k].first, v = E[k].second, n = 0;
    unsigned bg = usedG[u] | usedG[v], bh = usedH[u] | usedH[v], bd = usedD[u] | usedD[v];
    for (int x = 0; x < q; x++) if (!(bg >> x & 1))
        for (int y = 0; y < q; y++) if (!(bh >> y & 1) && !(bd >> md(x - y) & 1) && !usedGH[x * q + y])
            buf[n++] = x * q + y;
    return n;
}

// Vorauspruefung: jede Ecke muss q-1 verschiedene Werte je Sorte erreichen,
// jeder Wert darf an hoechstens zwei Ecken fehlen.
bool lookahead() {
    static int buf[400];
    unsigned reachG[16], reachH[16], reachD[16];
    for (int w = 0; w < q; w++) { reachG[w] = usedG[w]; reachH[w] = usedH[w]; reachD[w] = usedD[w]; }
    for (int k = 0; k < NE; k++) if (G[k] < 0) {
        int n = domain(k, buf);
        if (!n) return false;
        unsigned mg = 0, mh = 0, mdd = 0;
        for (int i = 0; i < n; i++) { int x = buf[i] / q, y = buf[i] % q; mg |= 1u << x; mh |= 1u << y; mdd |= 1u << md(x - y); }
        int u = E[k].first, v = E[k].second;
        reachG[u] |= mg; reachG[v] |= mg; reachH[u] |= mh; reachH[v] |= mh; reachD[u] |= mdd; reachD[v] |= mdd;
    }
    // Hall-Bedingung je Ecke: offene Kanten an w brauchen verschiedene Werte
    for (int w = 0; w < q; w++) {
        for (int sort = 0; sort < 3; sort++) {
            unsigned used = sort == 0 ? usedG[w] : sort == 1 ? usedH[w] : usedD[w];
            vector<unsigned> adj;
            for (int k = 0; k < NE; k++) if (G[k] < 0 && (E[k].first == w || E[k].second == w)) {
                int n = domain(k, buf);
                unsigned m = 0;
                for (int i = 0; i < n; i++) { int x = buf[i] / q, y = buf[i] % q;
                    m |= 1u << (sort == 0 ? x : sort == 1 ? y : md(x - y)); }
                adj.push_back(m & ~used);
            }
            // bipartites Matching Kanten -> Werte
            int matchV[32]; for (int i = 0; i < 32; i++) matchV[i] = -1;
            function<bool(int, unsigned &)> aug = [&](int e, unsigned &seen) -> bool {
                for (unsigned m = adj[e] & ~seen; m; m &= m - 1) {
                    int x = __builtin_ctz(m); seen |= 1u << x;
                    if (matchV[x] < 0 || aug(matchV[x], seen)) { matchV[x] = e; return true; }
                }
                return false;
            };
            for (int e = 0; e < (int)adj.size(); e++) { unsigned seen = 0; if (!aug(e, seen)) return false; }
        }
    }
    for (int w = 0; w < q; w++)
        if (__builtin_popcount(reachG[w]) < q - 1 || __builtin_popcount(reachH[w]) < q - 1 || __builtin_popcount(reachD[w]) < q - 1) return false;
    for (int x = 0; x < q; x++) {
        int mg = 0, mh = 0, mdd = 0;
        for (int w = 0; w < q; w++) { mg += !(reachG[w] >> x & 1); mh += !(reachH[w] >> x & 1); mdd += !(reachD[w] >> x & 1); }
        if (mg > 2 || mh > 2 || mdd > 2) return false;
    }
    return true;
}

void setEdge(int k, int x, int y) {
    int u = E[k].first, v = E[k].second, z = md(x - y);
    G[k] = x; H[k] = y;
    usedG[u] |= 1u << x; usedG[v] |= 1u << x; usedH[u] |= 1u << y; usedH[v] |= 1u << y;
    usedD[u] |= 1u << z; usedD[v] |= 1u << z; usedGH[x * q + y] = 1;
}
void unsetEdge(int k) {
    int u = E[k].first, v = E[k].second, x = G[k], y = H[k], z = md(x - y);
    usedG[u] &= ~(1u << x); usedG[v] &= ~(1u << x); usedH[u] &= ~(1u << y); usedH[v] &= ~(1u << y);
    usedD[u] &= ~(1u << z); usedD[v] &= ~(1u << z); usedGH[x * q + y] = 0; G[k] = H[k] = -1;
}

bool finalCheck() {
    vector<int> cg(q), ch(q), cd(q);
    for (int k = 0; k < NE; k++) { cg[G[k]]++; ch[H[k]]++; cd[md(G[k] - H[k])]++; }
    for (int x = 0; x < q; x++) if (cg[x] < q / 2 - 1 || ch[x] < q / 2 - 1 || cd[x] < q / 2 - 1) return false;
    return true;
}

int minLeft = 1000;
bool dfs(int left) {
    nodes++;
    if (left < minLeft) minLeft = left;
    if ((nodes & ((1 << 16) - 1)) == 0) fprintf(stderr, "knoten %lld tiefste_offen %d aktuell_offen %d\n", nodes, minLeft, left);
    if (!left) {
        if (finalCheck()) {
            found++;
            printf("TREFFER");
            for (int k = 0; k < NE; k++) printf(" %d-%d:%d,%d", E[k].first, E[k].second, G[k], H[k]);
            printf("\n");
            return stopFirst;
        }
        return false;
    }
    if (!lookahead()) return false;
    static int bufs[64][400];
    int best = -1, bn = INT_MAX;
    for (int k = 0; k < NE; k++) if (G[k] < 0) {
        int n = domain(k, bufs[left]);
        if (n < bn) { bn = n; best = k; }
    }
    int n = domain(best, bufs[left]);
    vector<int> opts(bufs[left], bufs[left] + n);
    for (int c : opts) {
        setEdge(best, c / q, c % q);
        if (dfs(left - 1)) return true;
        unsetEdge(best);
    }
    return false;
}

int main(int argc, char **argv) {
    p = atoi(argv[1]); q = p - 1;
    int only = argc > 2 ? atoi(argv[2]) : -1;
    if (argc > 3) stopFirst = atoi(argv[3]) != 0;
    for (int i = 0; i < q; i++) for (int j = i + 1; j < q; j++) { eid[i][j] = eid[j][i] = E.size(); E.push_back({i, j}); }
    NE = E.size();
    usedGH.assign(q * q, 0);
    // Nahtransversalen sigma: h(0,j) fuer j = 1..q-1, Werte in 0..q-2, g - h verschieden und != q/2
    vector<int> perm(q - 1);
    iota(perm.begin(), perm.end(), 0);
    int idx = 0;
    long long totalNodes = 0, totalFound = 0;
    do {
        set<int> ds;
        bool ok = true;
        for (int j = 0; j < q - 1; j++) { int z = md(j - perm[j]); if (z == q / 2 || ds.count(z)) { ok = false; break; } ds.insert(z); }
        if (!ok) continue;
        if (only >= 0 && idx != only) { idx++; continue; }
        for (int k = 0; k < NE; k++) G[k] = H[k] = -1;
        memset(usedG, 0, sizeof usedG); memset(usedH, 0, sizeof usedH); memset(usedD, 0, sizeof usedD);
        fill(usedGH.begin(), usedGH.end(), 0);
        for (int j = 1; j < q; j++) setEdge(eid[0][j], j - 1, perm[j - 1]);
        nodes = 0; found = 0;
        dfs(NE - (q - 1));
        printf("sigma %d knoten %lld treffer %lld\n", idx, nodes, found);
        fflush(stdout);
        totalNodes += nodes; totalFound += found;
        idx++;
    } while (next_permutation(perm.begin(), perm.end()));
    printf("SUMME sigmas %d knoten %lld treffer %lld\n", idx, totalNodes, totalFound);
}
