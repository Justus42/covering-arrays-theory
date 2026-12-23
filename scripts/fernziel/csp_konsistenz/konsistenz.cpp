// Algorithmus 1 aus Notiz 000141 (anthropics/crypto-notes, "A simple algorithm for all
// tractable finite-domain CSPs", Part I, Abschnitt 1.1), fuer binaere Ungleich-Bedingungen.
//
// Stufe k, Primzahlen P (Vorgabe: alle p <= d). Fuer jede Menge T mit |T| <= k ist Z_T die Menge
// der Teilloesungen auf T. Ein z in Z_T wird gestrichen, wenn fuer ein p in P das System
//   (1) sum_a mu_{U+v}(y, v->a) = mu_U(y)   fuer |U| < k, y in D^U, v nicht in U
//   (2) mu_U(y) = 0                          fuer |U| <= k, y nicht in Z_U   ("Fehler")
//   (3) mu_T(z) = 1, mu_T(y) = 0 fuer y != z
// ueber F_p unloesbar ist; wiederholen bis zum Fixpunkt.
//
// Rechenweg (gleichwertig, Lemma "global" der Notiz + Fredholm-Alternative): Nach dem Lemma ist (1)
// genau dann mit Werten mu loesbar, wenn mu die Randverteilung eines nu in F_p[D^V] ist. Das System
// (1)-(3) ist also genau dann unloesbar, wenn die Indikatorfunktion f_{T,z}(x) = [x|_T = z] auf D^V in
//   M + span{ f_{T,y} : y in D^T, y != z }
// liegt, wobei M = span{ f_{U,y} : (U,y) Fehler, |U| <= k }. Alle diese Funktionen haengen von hoechstens
// k Variablen ab; sie werden in der Monombasis prod_{i in S} [x_i = a_i] (|S| <= k, a_i in 1..d-1)
// dargestellt (Basis des Raums der Funktionen von hoechstens k Variablen). Je Runde und Primzahl wird
// eine Stufenform von M berechnet; fuer jedes T werden die Normalformen r_y der f_{T,y} (y in Z_T)
// gebildet, und z ist genau dann streichbar, wenn z im Traeger einer linearen Abhaengigkeit der r_y liegt.
//
// Symmetrie (optional, Erzeuger in der Instanzdatei): Automorphismen der Instanz (Variablen-
// permutationen, die die Kantenmenge erhalten) vertauschen mit dem Streichschritt; getestet wird je
// Bahn von Mengen T ein Vertreter, Streichungen werden auf die ganze Bahn uebertragen.
//
// Aufruf: konsistenz <instanz> <k> [primzahlen, z.B. 2,3] [--nosym] [--zeitlimit s] [--dump datei] [--klassisch]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <string>
#include <queue>
#include <algorithm>
#include <unordered_map>
#include <chrono>
using namespace std;
typedef uint32_t u32;
typedef uint64_t u64;

static int n, d, K;
static vector<pair<int,int>> edges;
static vector<vector<int>> gens;
static vector<vector<char>> adj;
static u64 binom[200][12];
static vector<u64> sizeOff;        // erstes Mengen-Id je Groesse
static vector<vector<int>> members; // Mengen-Id -> Elemente (aufsteigend)
static vector<int> setSize;
static vector<u64> monoOff;        // Mengen-Id -> erster Monomindex
static u64 NMONO;
static vector<u64> powd, powd1;
static vector<vector<uint8_t>> alive; // Mengen-Id -> Kodierung y -> lebt (Teilloesung, nicht gestrichen)
static vector<vector<uint8_t>> viol;  // verletzt eine Bedingung
static double tstart;
static double now() { return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count(); }

static u64 setId(const int* c, int s) {
    u64 r = 0;
    for (int i = 0; i < s; i++) r += binom[c[i]][i + 1];
    return sizeOff[s] + r;
}

// ---------------------------------------------------------------- Arithmetik mod p
struct Fp {
    int p; uint8_t inv[8]; uint8_t mul[8][8]; uint8_t add[8][8]; uint8_t neg[8];
    void init(int pp) {
        p = pp;
        for (int a = 0; a < p; a++) { neg[a] = (p - a) % p; for (int b = 0; b < p; b++) { mul[a][b] = a * b % p; add[a][b] = (a + b) % p; } }
        for (int a = 1; a < p; a++) for (int b = 1; b < p; b++) if (a * b % p == 1) inv[a] = b;
    }
};

// Expansion von f_{U,y} in die Monombasis: Terme (Monomindex, Koeffizient in {+1,-1})
static void expand(int sid, u64 ycode, vector<pair<u64,int>>& out) {
    out.clear();
    int s = setSize[sid];
    const int* m = members[sid].data();
    int y[16];
    u64 c = ycode;
    for (int i = 0; i < s; i++) { y[i] = c % d; c /= d; }
    // Rekursion ueber Positionen: Teilmenge W und Werte
    int W[16], A[16];
    struct Rec {
        static void go(int i, int s, const int* m, const int* y, int* W, int* A, int w, int sign, vector<pair<u64,int>>& out) {
            if (i == s) {
                u64 id = setId(W, w);
                u64 vc = 0;
                for (int j = w - 1; j >= 0; j--) vc = vc * (d - 1) + (A[j] - 1);
                out.push_back({monoOff[id] + vc, sign});
                return;
            }
            if (y[i] != 0) { W[w] = m[i]; A[w] = y[i]; go(i + 1, s, m, y, W, A, w + 1, sign, out); return; }
            go(i + 1, s, m, y, W, A, w, sign, out);              // Faktor 1
            for (int a = 1; a < d; a++) { W[w] = m[i]; A[w] = a; go(i + 1, s, m, y, W, A, w + 1, -sign, out); }
        }
    };
    Rec::go(0, s, m, y, W, A, 0, 1, out);
}

// ---------------------------------------------------------------- Stufenform
struct Basis {
    Fp F;
    vector<int64_t> pivot;          // Monom -> Zeile oder -1
    vector<vector<u32>> ridx;       // Zeilen: Indizes absteigend, erster = Leitterm (Koeff. 1)
    vector<vector<uint8_t>> rval;
    vector<uint8_t> acc; vector<char> inh;
    priority_queue<u32> heap;
    u64 nnz = 0;
    void init(int p) {
        F.init(p);
        pivot.assign(NMONO, -1); ridx.clear(); rval.clear();
        acc.assign(NMONO, 0); inh.assign(NMONO, 0); nnz = 0;
    }
    void load(const vector<pair<u64,int>>& v) {
        for (auto& t : v) {
            u32 j = (u32)t.first;
            uint8_t c = t.second > 0 ? 1 : F.neg[1];
            acc[j] = F.add[acc[j]][c];
            if (!inh[j]) { inh[j] = 1; heap.push(j); }
        }
    }
    void sub_row(int64_t r, uint8_t c) {
        auto& I = ridx[r]; auto& V = rval[r];
        uint8_t nc = F.neg[c];
        for (size_t t = 0; t < I.size(); t++) {
            u32 j = I[t];
            acc[j] = F.add[acc[j]][F.mul[nc][V[t]]];
            if (!inh[j]) { inh[j] = 1; heap.push(j); }
        }
    }
    // Einfuegen; true, wenn unabhaengig
    bool insert(const vector<pair<u64,int>>& v) {
        load(v);
        while (!heap.empty()) {
            u32 i = heap.top(); heap.pop(); inh[i] = 0;
            uint8_t c = acc[i];
            if (!c) continue;
            if (pivot[i] >= 0) { sub_row(pivot[i], c); continue; }
            // neuer Leitterm i
            vector<u32> I; vector<uint8_t> V;
            uint8_t ic = F.inv[c];
            I.push_back(i); V.push_back(1); acc[i] = 0;
            while (!heap.empty()) {
                u32 j = heap.top(); heap.pop(); inh[j] = 0;
                if (acc[j]) { I.push_back(j); V.push_back(F.mul[acc[j]][ic]); acc[j] = 0; }
            }
            pivot[i] = ridx.size();
            nnz += I.size();
            ridx.push_back(move(I)); rval.push_back(move(V));
            return true;
        }
        return false;
    }
    // volle Normalform (Terme ohne Pivot), absteigend
    void normal_form(const vector<pair<u64,int>>& v, vector<pair<u32,uint8_t>>& out) {
        out.clear();
        load(v);
        while (!heap.empty()) {
            u32 i = heap.top(); heap.pop(); inh[i] = 0;
            uint8_t c = acc[i];
            if (!c) continue;
            if (pivot[i] >= 0) { sub_row(pivot[i], c); continue; }
            out.push_back({i, c}); acc[i] = 0;
        }
    }
};

// ---------------------------------------------------------------- Bahnen der Mengen
static vector<int64_t> orbRep;      // Mengen-Id -> Vertreter-Id
static vector<vector<int>> orbMap;  // Mengen-Id -> Permutation g mit g(Vertreter) = Menge (leer = Identitaet)
static vector<int64_t> reps;

static void compute_orbits(bool usesym) {
    u64 NS = members.size();
    orbRep.assign(NS, -1); orbMap.assign(NS, {});
    reps.clear();
    vector<int> ident(n); for (int i = 0; i < n; i++) ident[i] = i;
    for (u64 s = 0; s < NS; s++) {
        if (orbRep[s] >= 0) continue;
        orbRep[s] = s; reps.push_back(s);
        if (!usesym || gens.empty()) continue;
        orbMap[s] = ident;
        vector<u64> stack{s};
        while (!stack.empty()) {
            u64 a = stack.back(); stack.pop_back();
            int sz = setSize[a];
            for (auto& g : gens) {
                int c[16];
                for (int i = 0; i < sz; i++) c[i] = g[members[a][i]];
                sort(c, c + sz);
                u64 b = setId(c, sz);
                if (orbRep[b] >= 0) continue;
                orbRep[b] = s;
                vector<int> h(n);
                for (int i = 0; i < n; i++) h[i] = g[orbMap[a][i]];
                orbMap[b] = move(h);
                stack.push_back(b);
            }
        }
        orbMap[s] = {};  // Identitaet
    }
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "Aufruf: konsistenz <instanz> <k> [primzahlen] [--nosym] [--zeitlimit s] [--dump datei] [--klassisch]\n"); return 2; }
    const char* path = argv[1];
    K = atoi(argv[2]);
    vector<int> primes;
    bool usesym = true, klassisch = false; double tlimit = 3600; const char* dumpfile = nullptr;
    for (int a = 3; a < argc; a++) {
        if (!strcmp(argv[a], "--nosym")) usesym = false;
        else if (!strcmp(argv[a], "--zeitlimit")) tlimit = atof(argv[++a]);
        else if (!strcmp(argv[a], "--dump")) dumpfile = argv[++a];
        else if (!strcmp(argv[a], "--klassisch")) klassisch = true;
        else { char* s = argv[a]; while (*s) { primes.push_back(strtol(s, &s, 10)); if (*s == ',') s++; } }
    }
    FILE* fh = fopen(path, "r");
    if (!fh) { perror(path); return 2; }
    char line[1 << 16];
    int m, ng;
    while (fgets(line, sizeof line, fh)) { if (line[0] == '#') continue; sscanf(line, "%d %d %d %d", &n, &d, &m, &ng); break; }
    edges.resize(m);
    for (int i = 0; i < m; i++) if (fscanf(fh, "%d %d", &edges[i].first, &edges[i].second) != 2) return 3;
    gens.assign(ng, vector<int>(n));
    for (int g = 0; g < ng; g++) for (int i = 0; i < n; i++) if (fscanf(fh, "%d", &gens[g][i]) != 1) return 3;
    fclose(fh);
    if (primes.empty()) for (int p = 2; p <= d; p++) { bool pr = true; for (int q = 2; q * q <= p; q++) if (p % q == 0) pr = false; if (pr) primes.push_back(p); }
    adj.assign(n, vector<char>(n, 0));
    for (auto& e : edges) adj[e.first][e.second] = adj[e.second][e.first] = 1;
    // Automorphismen pruefen
    for (auto& g : gens) for (auto& e : edges) if (!adj[g[e.first]][g[e.second]]) { fprintf(stderr, "Erzeuger ist kein Automorphismus\n"); return 4; }
    tstart = now();
    for (int i = 0; i < 200; i++) { binom[i][0] = 1; for (int j = 1; j < 12; j++) binom[i][j] = i == 0 ? 0 : binom[i - 1][j - 1] + binom[i - 1][j]; }
    powd.assign(K + 1, 1); powd1.assign(K + 1, 1);
    for (int i = 1; i <= K; i++) { powd[i] = powd[i - 1] * d; powd1[i] = powd1[i - 1] * (d - 1); }
    sizeOff.assign(K + 2, 0);
    for (int s = 0; s <= K; s++) sizeOff[s + 1] = sizeOff[s] + binom[n][s];
    u64 NS = sizeOff[K + 1];
    members.assign(NS, {}); setSize.assign(NS, 0); monoOff.assign(NS, 0);
    // Aufzaehlung je Groesse in Colex-Ordnung
    for (int s = 0; s <= K; s++) {
        vector<int> c(s); for (int i = 0; i < s; i++) c[i] = i;
        while (true) {
            u64 id = setId(c.data(), s);
            members[id] = c; setSize[id] = s;
            // naechste Kombination (colex)
            if (s == 0) break;
            int i = 0;
            while (i < s && c[i] + 1 == (i + 1 < s ? c[i + 1] : n)) i++;
            if (i == s) break;
            c[i]++;
            for (int j = 0; j < i; j++) c[j] = j;
        }
    }
    NMONO = 0;
    for (u64 s = 0; s < NS; s++) { monoOff[s] = NMONO; NMONO += powd1[setSize[s]]; }
    if (NMONO >= (1ull << 32)) { fprintf(stderr, "zu viele Monome fuer 32-Bit-Indizes\n"); return 5; }
    alive.assign(NS, {}); viol.assign(NS, {});
    u64 nass = 0, nalive = 0;
    for (u64 s = 0; s < NS; s++) {
        int sz = setSize[s]; u64 P = powd[sz];
        alive[s].assign(P, 1); viol[s].assign(P, 0);
        for (u64 y = 0; y < P; y++) {
            int v[16]; u64 c = y; for (int i = 0; i < sz; i++) { v[i] = c % d; c /= d; }
            bool bad = false;
            for (int i = 0; i < sz && !bad; i++) for (int j = i + 1; j < sz; j++)
                if (v[i] == v[j] && adj[members[s][i]][members[s][j]]) { bad = true; break; }
            if (bad) { alive[s][y] = 0; viol[s][y] = 1; } else nalive++;
            nass++;
        }
    }
    compute_orbits(usesym);
    printf("Instanz %s: n=%d d=%d Kanten=%d Erzeuger=%d | Stufe k=%d, Primzahlen", path, n, d, m, ng, K);
    for (int p : primes) printf(" %d", p);
    printf(" | Mengen=%llu (Bahnvertreter %zu), Monome=%llu, Teilloesungen=%llu von %llu\n",
           (unsigned long long)NS, reps.size(), (unsigned long long)NMONO, (unsigned long long)nalive, (unsigned long long)nass);
    fflush(stdout);
    if (klassisch) {
        // Klassische k-Konsistenz (Notiz 000141, Abschnitt 1.1, zum Vergleich): z in Z_T streichen, wenn eine
        // Einschraenkung von z gestrichen ist oder |T| < k und es ein v gibt, fuer das z keine Fortsetzung in
        // Z_{T+v} hat. Bis zum Fixpunkt.
        bool changed = true; int rounds = 0;
        while (changed) {
            changed = false; rounds++;
            for (u64 s = 0; s < NS; s++) {
                int sz = setSize[s];
                const vector<int>& M = members[s];
                for (u64 y = 0; y < powd[sz]; y++) {
                    if (!alive[s][y]) continue;
                    int v[16]; u64 c = y; for (int i = 0; i < sz; i++) { v[i] = c % d; c /= d; }
                    bool kill = false;
                    for (int drop = 0; drop < sz && !kill; drop++) {
                        int cc[16], vv[16], w = 0;
                        for (int i = 0; i < sz; i++) if (i != drop) { cc[w] = M[i]; vv[w] = v[i]; w++; }
                        u64 id = setId(cc, w), yy = 0;
                        for (int i = w - 1; i >= 0; i--) yy = yy * d + vv[i];
                        if (!alive[id][yy]) kill = true;
                    }
                    if (!kill && sz < K) {
                        for (int x = 0; x < n && !kill; x++) {
                            if (binary_search(M.begin(), M.end(), x)) continue;
                            int cc[16], pos = 0, w = 0;
                            for (int i = 0; i < sz; i++) { if (M[i] < x) pos = i + 1; }
                            for (int i = 0; i < sz + 1; i++) cc[i] = i < pos ? M[i] : (i == pos ? x : M[i - 1]);
                            w = sz + 1;
                            u64 id = setId(cc, w);
                            bool ext = false;
                            for (int a = 0; a < d && !ext; a++) {
                                int vv[16];
                                for (int i = 0; i < w; i++) vv[i] = i < pos ? v[i] : (i == pos ? a : v[i - 1]);
                                u64 yy = 0; for (int i = w - 1; i >= 0; i--) yy = yy * d + vv[i];
                                if (alive[id][yy]) ext = true;
                            }
                            if (!ext) kill = true;
                        }
                    }
                    if (kill) { alive[s][y] = 0; changed = true; }
                }
            }
        }
        u64 left = 0; for (u64 s = 0; s < NS; s++) for (u64 y = 0; y < powd[setSize[s]]; y++) left += alive[s][y];
        printf("ERGEBNIS %s k=%d klassisch: %s nach %d Durchlaeufen; uebrig %llu, %.1f s\n", path, K,
               alive[0][0] ? "NICHT verworfen (Fixpunkt)" : "VERWORFEN", rounds, (unsigned long long)left, now() - tstart);
        return 0;
    }
    // Bahnlisten je Vertreter
    unordered_map<u64, vector<u64>> orbitOf;
    if (usesym && !gens.empty()) for (u64 s = 0; s < NS; s++) orbitOf[orbRep[s]].push_back(s);

    vector<Basis> B(primes.size());
    vector<pair<u64,int>> ex;
    vector<pair<u32,uint8_t>> nf;
    int round = 0;
    bool rejected = false;
    vector<u64> firstDel(primes.size(), 0);
    while (true) {
        round++;
        // Streichkandidaten: (Menge, y) -> Bitmaske der Primzahlen
        vector<pair<pair<u64,u64>, int>> del;
        unordered_map<u64, int> delIndex; // Schluessel s*powd[K]+y
        for (size_t pi = 0; pi < primes.size(); pi++) {
            if (now() - tstart > tlimit) { printf("ZEITLIMIT erreicht (%.0f s) in Runde %d vor p=%d: nicht gelaufen, kein Befund\n", now() - tstart, round, primes[pi]); return 1; }
            Basis& b = B[pi];
            b.init(primes[pi]);
            u64 ngen = 0, rank = 0;
            for (u64 s = 0; s < NS; s++) {
                int sz = setSize[s];
                for (u64 y = 0; y < powd[sz]; y++) {
                    if (alive[s][y]) continue;
                    // Verletzungen auf |U| < k sind Summen von Verletzungen auf einer k-Obermenge: ueberspringen
                    if (viol[s][y] && sz < K && (u64)K <= (u64)n) continue;
                    expand(s, y, ex);
                    ngen++;
                    if (b.insert(ex)) rank++;
                }
                if ((s & 1023) == 0 && now() - tstart > tlimit) { printf("ZEITLIMIT erreicht (%.0f s) in Runde %d, p=%d (Stufenform): nicht gelaufen, kein Befund\n", now() - tstart, round, primes[pi]); return 1; }
            }
            double tb = now() - tstart;
            // Tests je Vertreter
            u64 ntest = 0, ndel = 0;
            vector<u64> delBySize(K + 1, 0);
            for (u64 s : reps) {
                int sz = setSize[s]; u64 P = powd[sz];
                vector<u64> ys;
                for (u64 y = 0; y < P; y++) if (alive[s][y]) ys.push_back(y);
                if (ys.empty()) continue;
                ntest += ys.size();
                int mm = ys.size();
                // lokale Stufenform der Normalformen mit Etiketten
                unordered_map<u32, int> lpiv;
                vector<vector<pair<u32,uint8_t>>> lrows;
                vector<vector<uint8_t>> ltag;
                vector<char> deletable(mm, 0);
                const Fp& F = b.F;
                for (int t = 0; t < mm; t++) {
                    expand(s, ys[t], ex);
                    b.normal_form(ex, nf);
                    // dichte Reduktion gegen lokale Zeilen (nf absteigend)
                    vector<uint8_t> tag(mm, 0); tag[t] = 1;
                    // als Map fuer Reduktion
                    vector<pair<u32,uint8_t>> cur = nf;
                    while (true) {
                        // Leitterm suchen, der lokal Pivot ist
                        bool changed = false;
                        for (size_t q = 0; q < cur.size(); q++) {
                            if (!cur[q].second) continue;
                            auto it = lpiv.find(cur[q].first);
                            if (it == lpiv.end()) continue;
                            // cur -= c * lrows[it]
                            uint8_t c = cur[q].second; uint8_t nc = F.neg[c];
                            auto& R = lrows[it->second];
                            // verschmelzen (beide absteigend)
                            vector<pair<u32,uint8_t>> res;
                            size_t i1 = 0, i2 = 0;
                            while (i1 < cur.size() || i2 < R.size()) {
                                if (i2 == R.size() || (i1 < cur.size() && cur[i1].first > R[i2].first)) { if (cur[i1].second) res.push_back(cur[i1]); i1++; }
                                else if (i1 == cur.size() || cur[i1].first < R[i2].first) { res.push_back({R[i2].first, F.mul[nc][R[i2].second]}); i2++; }
                                else { uint8_t v = F.add[cur[i1].second][F.mul[nc][R[i2].second]]; if (v) res.push_back({cur[i1].first, v}); i1++; i2++; }
                            }
                            cur.swap(res);
                            auto& Tg = ltag[it->second];
                            for (int u = 0; u < mm; u++) tag[u] = F.add[tag[u]][F.mul[nc][Tg[u]]];
                            changed = true;
                            break;
                        }
                        if (!changed) break;
                    }
                    // Nullen entfernen
                    vector<pair<u32,uint8_t>> cl;
                    for (auto& e : cur) if (e.second) cl.push_back(e);
                    if (cl.empty()) {
                        for (int u = 0; u < mm; u++) if (tag[u]) deletable[u] = 1;
                    } else {
                        // normieren auf Leitkoeffizient 1
                        uint8_t ic = F.inv[cl[0].second];
                        for (auto& e : cl) e.second = F.mul[e.second][ic];
                        for (int u = 0; u < mm; u++) tag[u] = F.mul[tag[u]][ic];
                        lpiv[cl[0].first] = lrows.size();
                        lrows.push_back(move(cl)); ltag.push_back(move(tag));
                    }
                }
                for (int t = 0; t < mm; t++) if (deletable[t]) {
                    // auf die Bahn uebertragen
                    auto addDel = [&](u64 s2, u64 y2) {
                        u64 key = s2 * powd[K] + y2;
                        auto it = delIndex.find(key);
                        if (it == delIndex.end()) { delIndex[key] = del.size(); del.push_back({{s2, y2}, 1 << pi}); }
                        else del[it->second].second |= 1 << pi;
                    };
                    if (usesym && !gens.empty()) {
                        for (u64 s2 : orbitOf[s]) {
                            if (s2 == s) { addDel(s, ys[t]); continue; }
                            const vector<int>& g = orbMap[s2];
                            int v[16]; u64 c = ys[t]; for (int i = 0; i < sz; i++) { v[i] = c % d; c /= d; }
                            // Bild: Variable g(members[s][i]) erhaelt v[i]
                            int img[16], val2[16];
                            for (int i = 0; i < sz; i++) img[i] = g[members[s][i]];
                            const vector<int>& M2 = members[s2];
                            for (int i = 0; i < sz; i++) { int pos = lower_bound(M2.begin(), M2.end(), img[i]) - M2.begin(); val2[pos] = v[i]; }
                            u64 y2 = 0; for (int i = sz - 1; i >= 0; i--) y2 = y2 * d + val2[i];
                            addDel(s2, y2);
                        }
                    } else addDel(s, ys[t]);
                    ndel++; delBySize[sz]++;
                }
                if (now() - tstart > tlimit) { printf("ZEITLIMIT erreicht (%.0f s) in Runde %d, p=%d (Tests): nicht gelaufen, kein Befund\n", now() - tstart, round, primes[pi]); return 1; }
            }
            printf("  Runde %d p=%d: Erzeuger %llu, Rang %llu (Quotient %llu), Eintraege %llu, Stufenform %.1f s; getestet %llu (Vertreter), streichbar %llu [",
                   round, primes[pi], (unsigned long long)ngen, (unsigned long long)rank, (unsigned long long)(NMONO - rank), (unsigned long long)b.nnz, tb, (unsigned long long)ntest, (unsigned long long)ndel);
            for (int s2 = 0; s2 <= K; s2++) printf("%s|T|=%d:%llu", s2 ? " " : "", s2, (unsigned long long)delBySize[s2]);
            printf("], %.1f s\n", now() - tstart);
            fflush(stdout);
            // Speicher frei
            b.pivot.clear(); b.pivot.shrink_to_fit(); b.ridx.clear(); b.ridx.shrink_to_fit(); b.rval.clear(); b.rval.shrink_to_fit();
            b.acc.clear(); b.acc.shrink_to_fit(); b.inh.clear(); b.inh.shrink_to_fit();
        }
        if (del.empty()) break;
        // Statistik: welche Primzahl
        u64 only[8] = {0}; u64 both = 0;
        for (auto& e : del) { int msk = e.second; if (__builtin_popcount(msk) == 1) only[__builtin_ctz(msk)]++; else both++; }
        printf("  Runde %d: gestrichen %zu (Bahnen ausgerollt);", round, del.size());
        for (size_t pi = 0; pi < primes.size(); pi++) printf(" nur p=%d: %llu;", primes[pi], (unsigned long long)only[pi]);
        printf(" mehrere: %llu\n", (unsigned long long)both);
        for (auto& e : del) alive[e.first.first][e.first.second] = 0;
        if (!alive[0][0]) { rejected = true; }
        // Leere Menge gestrichen: alle weiteren werden in der naechsten Runde gestrichen; Abbruch hier
        if (rejected) break;
    }
    u64 left = 0; vector<u64> leftBy(K + 1, 0);
    for (u64 s = 0; s < NS; s++) for (u64 y = 0; y < powd[setSize[s]]; y++) if (alive[s][y]) { left++; leftBy[setSize[s]]++; }
    if (dumpfile) {
        FILE* fo = fopen(dumpfile, "w");
        for (u64 s = 0; s < NS; s++) for (u64 y = 0; y < powd[setSize[s]]; y++) if (alive[s][y]) {
            u64 c = y; fprintf(fo, "%d", setSize[s]);
            for (int i = 0; i < setSize[s]; i++) { fprintf(fo, " %d:%d", members[s][i], (int)(c % d)); c /= d; }
            fprintf(fo, "\n");
        }
        fclose(fo);
    }
    printf("ERGEBNIS %s k=%d: %s nach %d Runden; uebrig %llu [", path, K,
           rejected ? "VERWORFEN (Z_leer gestrichen, damit alles)" : "NICHT verworfen (Fixpunkt)", round, (unsigned long long)left);
    for (int s = 0; s <= K; s++) printf("%s|T|=%d:%llu", s ? " " : "", s, (unsigned long long)leftBy[s]);
    printf("], %.1f s\n", now() - tstart);
    return 0;
}
