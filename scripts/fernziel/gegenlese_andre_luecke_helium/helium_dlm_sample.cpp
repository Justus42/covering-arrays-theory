// Eigenstaendige C++17-Gegenpruefung fuer STAERKE5_ANDRE_LUECKE_OPUS.md (Nachtrag 424).
// Ohne Codeuebernahme von Opus oder Dot: eigene F_7/GL(2,7)-Arithmetik, direkte
// Chartformel (ohne 4x4-Gauss), eigene Listen-/Orbit-Erzeugung, eigener Bitscheiben-
// Filter K (mit K1/K2-Kreuzprobe), W0/W/H-Filter und eigene MRV-Verzweigungssuche.
//
// Modi:
//   helium_dlm_sample lists
//       Prueft Listen- und Paarorbitzahlen fuer {1,2,3}, {1,2,5}/{1,2,6}, {1,2,4}
//       sowie niedrige Typen u12D, u12S, u13D, u13S, u34D, u34S und alle 32 CAP-Flags
//       der homogenen niedrigen Tests direkt aus den Original-Achsenmarkierungen.
//   helium_dlm_sample sample <Atype> <Btype> <Qtype> <step> <offset> [nofilter_step]
//       Typcodes: 0={1,2,3}, 1={1,2,5}/{1,2,6}, 2={1,2,4} (Dickson),
//                 12S, 12D, 13S, 13D, 34S, 34D.
//       Rechnet jeden step-ten Paarorbit mit Offset offset vollstaendig durch.
//       Ist nofilter_step > 0, wird zusaetzlich jeder nofilter_step-te Paarorbit
//       OHNE K1/W0/W/H-Vorfilter geprueft (filterbug-Zaehler).
//   helium_dlm_sample caps <Atype> <Btype> <ref_txt>
//       Prueft jede CAP-Zeile (i, j, k) aus ref_txt mit eigener Chartformel auf
//       flagmask A == 8 && flagmask B == 8 (beide Chartachsen gemeinsame Achsen).
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;

// --- Eigene F_7- und 2x2-Matrix-Arithmetik (Code = a + 7b + 49c + 343d) ---
static constexpr int P = 7;
static constexpr int Q = 49;
static constexpr int SZ = 2401;
static constexpr int ETA = 3; // Nichtquadrat in F_7

struct Mat {
    int a, b, c, d;
    bool operator==(const Mat& o) const { return a == o.a && b == o.b && c == o.c && d == o.d; }
    bool operator!=(const Mat& o) const { return !(*this == o); }
};

static inline int fmod7(int x) { x %= P; return x < 0 ? x + P : x; }
static int finv[7];

static inline int enc(const Mat& m) { return m.a + 7 * (m.b + 7 * (m.c + 7 * m.d)); }
static inline Mat dec(int k) {
    int a = k % 7; k /= 7;
    int b = k % 7; k /= 7;
    int c = k % 7; k /= 7;
    return {a, b, c, k};
}
static inline int det(const Mat& m) { return fmod7(m.a * m.d - m.b * m.c); }
static inline Mat madd(const Mat& x, const Mat& y) {
    return {fmod7(x.a + y.a), fmod7(x.b + y.b), fmod7(x.c + y.c), fmod7(x.d + y.d)};
}
static inline Mat msub(const Mat& x, const Mat& y) {
    return {fmod7(x.a - y.a), fmod7(x.b - y.b), fmod7(x.c - y.c), fmod7(x.d - y.d)};
}
static inline Mat mmul(const Mat& x, const Mat& y) {
    return {
        fmod7(x.a * y.a + x.b * y.c),
        fmod7(x.a * y.b + x.b * y.d),
        fmod7(x.c * y.a + x.d * y.c),
        fmod7(x.c * y.b + x.d * y.d),
    };
}
static inline Mat minv(const Mat& m) {
    int idet = finv[det(m)];
    return {
        fmod7(m.d * idet),
        fmod7(-m.b * idet),
        fmod7(-m.c * idet),
        fmod7(m.a * idet),
    };
}

static uint16_t DIVTAB[SZ][SZ]; // b * a^-1
static uint16_t DIFFTAB[SZ][SZ]; // a - b
static bool INVOK[SZ];
static uint16_t INVTAB[SZ];
static vector<int> GL, PGL;
static vector<array<uint16_t, SZ>> CONJ; // Konjugation mit PGL(2,7)
static int INVPGL[336];
static int ID_ONE;
static vector<bitset<SZ>> SUBFIELDS; // alle 21 eingebetteten F_49-Koerper

static inline int f49_norm(int z) {
    int x = z % 7, y = z / 7;
    return fmod7(x * x - ETA * y * y);
}
static inline Mat f49_lin(int z) {
    int x = z % 7, y = z / 7;
    return {x, fmod7(ETA * y), y, x};
}
static inline Mat f49_anti(int z) {
    // Multiplikation mit z nach Konjugation (x, y) -> (x, -y)
    int x = z % 7, y = z / 7;
    return {x, fmod7(-ETA * y), y, fmod7(-x)};
}

static void init_algebra() {
    finv[0] = 0;
    for (int i = 1; i < 7; i++) finv[i] = (i * i * i * i * i) % 7;
    ID_ONE = enc({1, 0, 0, 1});
    for (int i = 0; i < SZ; i++) {
        Mat m = dec(i);
        INVOK[i] = (det(m) != 0);
        if (INVOK[i]) {
            INVTAB[i] = enc(minv(m));
            GL.push_back(i);
            int lead = m.a ? m.a : (m.b ? m.b : (m.c ? m.c : m.d));
            if (lead == 1) PGL.push_back(i);
        }
    }
    assert(GL.size() == 2016 && PGL.size() == 336);
    for (int a = 0; a < SZ; a++) {
        Mat ma = dec(a);
        for (int b = 0; b < SZ; b++) DIFFTAB[a][b] = enc(msub(ma, dec(b)));
        if (INVOK[a]) {
            Mat ia = dec(INVTAB[a]);
            for (int b = 0; b < SZ; b++) if (INVOK[b]) DIVTAB[a][b] = enc(mmul(dec(b), ia));
        }
    }
    CONJ.resize(336);
    for (int g = 0; g < 336; g++) {
        Mat mg = dec(PGL[g]), ig = minv(mg);
        CONJ[g].fill(0);
        for (int x : GL) CONJ[g][x] = enc(mmul(mmul(mg, dec(x)), ig));
    }
    int probes[3] = {ID_ONE, enc({1, 1, 0, 1}), enc({1, 0, 1, 1})};
    for (int g = 0; g < 336; g++) {
        bool found = false;
        for (int h = 0; h < 336; h++) {
            bool ok = true;
            for (int pr : probes) if (CONJ[h][CONJ[g][pr]] != pr) { ok = false; break; }
            if (ok) { INVPGL[g] = h; found = true; break; }
        }
        assert(found);
    }
    set<vector<int>> seen;
    for (int x : GL) {
        Mat T = dec(x);
        Mat T2 = mmul(T, T);
        if (T2 != Mat{ETA, 0, 0, ETA}) continue;
        vector<int> f;
        for (int a = 0; a < 7; a++) for (int b = 0; b < 7; b++) {
            if (!a && !b) continue;
            f.push_back(enc({fmod7(a + b * T.a), fmod7(b * T.b), fmod7(b * T.c), fmod7(a + b * T.d)}));
        }
        sort(f.begin(), f.end());
        if (seen.insert(f).second) {
            bitset<SZ> bs;
            for (int v : f) bs[v] = 1;
            SUBFIELDS.push_back(bs);
        }
    }
    assert(SUBFIELDS.size() == 21);
}

// --- Direkte Chartformel ohne 4x4-Gauss ---
// Spreizung: 0..48 endliche Graphen, 49 = infty ({0} x F_7^2).
// linear auf sel, antilinear auf Komplement von sel in F_7*.
struct ListSet {
    vector<array<int, 48>> reps;
    vector<array<int, 48>> all;
    vector<int> field_of;     // fuer AB: eindeutiger Teilkoerper 0..20
    vector<uint8_t> flagmask; // Bitmaske (f=0..3) fuer Achsen {0, 49}
    vector<uint8_t> repflags; // fuer Vertreter
    int amb = 0;
    int inv_closed = 1;
    int field_max = 0, field_sec = 0;
};

struct ArrHash {
    size_t operator()(const array<int, 48>& v) const {
        size_t h = 14695981039346656037ull;
        for (int x : v) h = (h ^ (size_t)x) * 1099511628211ull;
        return h;
    }
};

static vector<set<int>> sels_for_type(const string& tc) {
    if (tc == "0") return {{1, 2, 3}};
    if (tc == "1") return {{1, 2, 5}, {1, 2, 6}};
    if (tc == "2") return {{1, 2, 4}};
    if (tc == "12D") return {{3, 4, 5, 6}};
    if (tc == "12S") return {{1, 2}};
    if (tc == "13D") return {{2, 4, 5, 6}};
    if (tc == "13S") return {{1, 3}};
    if (tc == "34D") return {{1, 2, 5, 6}};
    if (tc == "34S") return {{3, 4}};
    assert(false && "unbekannter Typcode");
    return {};
}

static ListSet build_lists(const string& tc, bool arbitrary) {
    auto sels = sels_for_type(tc);
    map<array<int, 48>, uint8_t> base;
    for (size_t s = 0; s < (arbitrary ? 1 : sels.size()); s++) {
        const auto& sel = sels[s];
        array<Mat, 49> S;
        S[0] = {0, 0, 0, 0};
        for (int z = 1; z < 49; z++) {
            S[z] = sel.count(f49_norm(z)) ? f49_lin(z) : f49_anti(z);
        }
        // Verifikation: echte Spreizung (alle Differenzen invertierbar)
        for (int i = 0; i < 49; i++) for (int j = i + 1; j < 49; j++) {
            assert(det(msub(S[i], S[j])) != 0);
        }
        vector<int> marks = {0, 49}, firsts = {0, 49};
        set<int> seen_n;
        for (int z = 1; z < 49; z++) {
            if (arbitrary || sel.count(f49_norm(z))) {
                marks.push_back(z);
                if (seen_n.insert(f49_norm(z)).second) firsts.push_back(z);
            }
        }
        // Direkte Chartformel:
        //   u=49, v endlich: G(k) = (S[k] - S[v])^-1, G(0) = (-S[v])^-1
        //   v=49, u endlich: G(k) = S[k] - S[u]
        //   u, v endlich:    G(k) = (S[v] - S[u])^-1 (S[k] - S[u]) (S[k] - S[v])^-1 (S[u] - S[v])
        //                    G(49) = -I
        // Dann Normierung L(k) = G(w)^-1 G(k).
        for (int u : firsts) for (int v : marks) {
            if (v == u) continue;
            array<Mat, 50> G;
            if (u == 49) {
                for (int k = 0; k < 49; k++) if (k != v) G[k] = minv(msub(S[k], S[v]));
            } else if (v == 49) {
                for (int k = 0; k < 49; k++) if (k != u) G[k] = msub(S[k], S[u]);
            } else {
                Mat duv = msub(S[u], S[v]);
                Mat idvu = minv(msub(S[v], S[u]));
                for (int k = 0; k < 49; k++) if (k != u && k != v) {
                    Mat t = mmul(msub(S[k], S[u]), minv(msub(S[k], S[v])));
                    G[k] = mmul(mmul(idvu, t), duv);
                }
                G[49] = {6, 0, 0, 6}; // -I
            }
            uint8_t f = (uint8_t)(((u == 0 || u == 49) ? 1 : 0) | ((v == 0 || v == 49) ? 2 : 0));
            for (int w : marks) {
                if (w == u || w == v) continue;
                Mat iw = minv(G[w]);
                array<int, 48> R;
                int t = 0;
                for (int k = 0; k < 50; k++) if (k != u && k != v) R[t++] = enc(mmul(iw, G[k]));
                assert(t == 48);
                sort(R.begin(), R.end());
                assert(binary_search(R.begin(), R.end(), ID_ONE));
                base[R] |= (uint8_t)(1u << f);
            }
        }
    }
    ListSet out;
    unordered_map<array<int, 48>, int, ArrHash> pos;
    vector<array<int, 48>> raw_all;
    vector<int> raw_orb;
    for (auto& [R, f] : base) {
        auto it = pos.find(R);
        if (it != pos.end()) {
            out.repflags[raw_orb[it->second]] |= f;
            continue;
        }
        vector<array<int, 48>> orb;
        orb.reserve(336);
        for (int g = 0; g < 336; g++) {
            array<int, 48> W;
            for (int i = 0; i < 48; i++) W[i] = CONJ[g][R[i]];
            sort(W.begin(), W.end());
            orb.push_back(W);
        }
        sort(orb.begin(), orb.end());
        orb.erase(unique(orb.begin(), orb.end()), orb.end());
        int oid = (int)out.reps.size();
        out.reps.push_back(orb[0]);
        out.repflags.push_back(f);
        for (auto& W : orb) {
            pos[W] = (int)raw_all.size();
            raw_all.push_back(W);
            raw_orb.push_back(oid);
        }
    }
    vector<int> ord(raw_all.size());
    iota(ord.begin(), ord.end(), 0);
    sort(ord.begin(), ord.end(), [&](int a, int b) { return raw_all[a] < raw_all[b]; });
    out.all.resize(raw_all.size());
    out.flagmask.resize(raw_all.size());
    for (size_t i = 0; i < ord.size(); i++) {
        out.all[i] = raw_all[ord[i]];
        out.flagmask[i] = out.repflags[raw_orb[ord[i]]];
    }
    if (arbitrary) {
        for (auto& W : out.all) {
            array<int, 48> V;
            for (int i = 0; i < 48; i++) V[i] = INVTAB[W[i]];
            sort(V.begin(), V.end());
            if (!pos.count(V)) { out.inv_closed = 0; break; }
        }
    } else {
        out.field_of.resize(out.all.size());
        for (size_t i = 0; i < out.all.size(); i++) {
            bitset<SZ> bs;
            for (int x : out.all[i]) bs[x] = 1;
            int best = 0, sec = 0, wf = -1;
            for (int j = 0; j < 21; j++) {
                int c = (int)(bs & SUBFIELDS[j]).count();
                if (c > best) { sec = best; best = c; wf = j; }
                else if (c > sec) sec = c;
            }
            assert((best == 16 || best == 24 || best == 32) && sec <= 14);
            out.field_of[i] = wf;
            if (best > out.field_max) out.field_max = best;
            if (sec > out.field_sec) out.field_sec = sec;
        }
        for (uint8_t fm : out.repflags) if (__builtin_popcount(fm) > 1) out.amb++;
    }
    return out;
}

struct OrbitPairs {
    vector<vector<int>> choice;
    long long directed = 0, swap_fixed = 0, kept = 0;
};

static OrbitPairs build_pairs(const ListSet& A, const ListSet& B, bool same) {
    int na = (int)A.reps.size(), nA = (int)A.all.size(), nB = (int)B.all.size();
    unordered_map<array<int, 48>, int, ArrHash> iA, iB;
    for (int i = 0; i < nA; i++) iA[A.all[i]] = i;
    for (int i = 0; i < nB; i++) iB[B.all[i]] = i;
    vector<vector<int>> actA(336, vector<int>(nA)), actB(336, vector<int>(nB));
    for (int g = 0; g < 336; g++) {
        for (int i = 0; i < nA; i++) {
            array<int, 48> W;
            for (int t = 0; t < 48; t++) W[t] = CONJ[g][A.all[i][t]];
            sort(W.begin(), W.end());
            actA[g][i] = iA[W];
        }
        if (same) actB[g] = actA[g];
        else {
            for (int i = 0; i < nB; i++) {
                array<int, 48> W;
                for (int t = 0; t < 48; t++) W[t] = CONJ[g][B.all[i][t]];
                sort(W.begin(), W.end());
                actB[g][i] = iB[W];
            }
        }
    }
    vector<int> repidx(na);
    vector<vector<int>> stab(na);
    for (int r = 0; r < na; r++) {
        repidx[r] = iA[A.reps[r]];
        for (int g = 0; g < 336; g++) if (actA[g][repidx[r]] == repidx[r]) stab[r].push_back(g);
    }
    vector<int> orbB(nB, -1), togB(nB, -1);
    if (same) {
        for (int r = 0; r < na; r++) for (int g = 0; g < 336; g++) {
            int j = actA[g][repidx[r]];
            if (orbB[j] < 0) { orbB[j] = r; togB[j] = INVPGL[g]; }
            else assert(orbB[j] == r);
        }
    }
    auto canon = [&](int r, int j) {
        int m = j;
        for (int g : stab[r]) m = min(m, actB[g][j]);
        return m;
    };
    OrbitPairs op;
    op.choice.resize(na);
    for (int r = 0; r < na; r++) {
        for (int j = 0; j < nB; j++) {
            if (canon(r, j) != j) continue;
            op.directed++;
            if (!same) {
                op.choice[r].push_back(j);
            } else {
                int r2 = orbB[j], j2 = canon(r2, actA[togB[j]][repidx[r]]);
                if (r2 == r && j2 == j) { op.swap_fixed++; op.choice[r].push_back(j); }
                else if (make_pair(r, j) < make_pair(r2, j2)) op.choice[r].push_back(j);
            }
        }
        op.kept += (long long)op.choice[r].size();
    }
    if (same) assert(op.directed + op.swap_fixed == 2 * op.kept);
    return op;
}

// --- Eigener Matching-/Hall-Test und eigene MRV-Suche ---
struct Row {
    uint8_t ai, bi, qi, g;
    uint16_t a, b;
};

struct BipMatch {
    uint64_t adj[48];
    int matchR[48];
    uint64_t seen;
    bool dfs(int u) {
        uint64_t m = adj[u] & ~seen;
        while (m) {
            int v = __builtin_ctzll(m);
            m &= m - 1;
            seen |= 1ull << v;
            if (matchR[v] < 0 || dfs(matchR[v])) { matchR[v] = u; return true; }
        }
        return false;
    }
    int max_matching() {
        for (int& x : matchR) x = -1;
        int flow = 0;
        for (int u = 0; u < 48; u++) if (adj[u]) { seen = 0; if (dfs(u)) flow++; }
        return flow;
    }
};

static int match_proj(const vector<Row>& R, int ptype, bool only_g0) {
    BipMatch bm{};
    for (const auto& r : R) {
        if (only_g0 && r.g) continue;
        int u = (ptype == 0 ? r.ai : (ptype == 1 ? r.ai : r.bi));
        int v = (ptype == 0 ? r.bi : r.qi);
        bm.adj[u] |= 1ull << v;
    }
    return bm.max_matching();
}

static inline bool dd_ok(const Row& x, const Row& y, const Row& z) {
    int A = DIFFTAB[x.a][z.a], B = DIFFTAB[y.a][z.a];
    int X = DIFFTAB[x.b][z.b], Y = DIFFTAB[y.b][z.b];
    return INVOK[DIFFTAB[DIVTAB[A][X]][DIVTAB[B][Y]]];
}

struct Solver {
    vector<Row> R;
    vector<int> chosen;
    long long nodes = 0, lim = 200000;
    bool capped = false;
    int max_good = 11;

    bool branch(const vector<int>& act, array<uint64_t, 3> used, array<int, 3> skip, int gsum) {
        if (++nodes > lim) { capped = true; return false; }
        if (gsum > max_good) return false;
        if (chosen.size() == 46) return true;
        static thread_local vector<int> bkt[144];
        for (auto& v : bkt) v.clear();
        for (int idx : act) {
            const Row& r = R[idx];
            bkt[r.ai].push_back(idx);
            bkt[48 + r.bi].push_back(idx);
            bkt[96 + r.qi].push_back(idx);
        }
        int best = -1, best_sz = 1000000, fa = 0, fb = 0;
        for (int slot = 0; slot < 144; slot++) {
            int c = slot / 48, i = slot % 48;
            if ((used[c] >> i) & 1ull) continue;
            if (bkt[slot].empty()) {
                if (skip[c] == 2) return false;
                skip[c]++;
                used[c] |= 1ull << i;
                continue;
            }
            if (c < 2) {
                bool allg = true;
                for (int idx : bkt[slot]) if (!R[idx].g) { allg = false; break; }
                if (allg) (c == 0 ? fa : fb)++;
            }
            int sz = (int)bkt[slot].size() + (skip[c] < 2 ? 1 : 0);
            if (sz < best_sz) { best_sz = sz; best = slot; }
        }
        int lb = max(fa - (2 - skip[0]), fb - (2 - skip[1]));
        if (lb > 0 && gsum + lb > max_good) return false;
        if (best < 0) return false;
        int c = best / 48, i = best % 48;
        vector<int> opts = bkt[best];
        for (int idx : opts) {
            const Row& r = R[idx];
            vector<int> nxt;
            nxt.reserve(act.size());
            for (int w : act) {
                const Row& t = R[w];
                if (t.ai == r.ai || t.bi == r.bi || t.qi == r.qi) continue;
                bool ok = true;
                for (int z : chosen) if (!dd_ok(r, t, R[z])) { ok = false; break; }
                if (ok) nxt.push_back(w);
            }
            chosen.push_back(idx);
            auto nu = used;
            nu[0] |= 1ull << r.ai; nu[1] |= 1ull << r.bi; nu[2] |= 1ull << r.qi;
            if (branch(nxt, nu, skip, gsum + r.g)) return true;
            chosen.pop_back();
            if (capped) return false;
        }
        if (skip[c] < 2) {
            vector<int> nxt;
            nxt.reserve(act.size());
            for (int idx : act) {
                const Row& r = R[idx];
                int coord = (c == 0 ? r.ai : (c == 1 ? r.bi : r.qi));
                if (coord != i) nxt.push_back(idx);
            }
            used[c] |= 1ull << i;
            skip[c]++;
            if (branch(nxt, used, skip, gsum)) return true;
        }
        return false;
    }

    bool solve() {
        int fix = -1;
        for (size_t i = 0; i < R.size(); i++) {
            if (R[i].a == ID_ONE) { assert(fix < 0 && R[i].b == ID_ONE); fix = (int)i; }
        }
        assert(fix >= 0);
        const Row r0 = R[fix];
        assert(r0.g == 1);
        vector<int> act;
        for (size_t i = 0; i < R.size(); i++) {
            const Row& r = R[i];
            if (r.ai != r0.ai && r.bi != r0.bi && r.qi != r0.qi) act.push_back((int)i);
        }
        chosen.push_back(fix);
        return branch(act, {1ull << r0.ai, 1ull << r0.bi, 1ull << r0.qi}, {0, 0, 0}, 1);
    }
};

static void run_lists_mode() {
    vector<string> tcs = {"0", "1", "2", "12D", "12S", "13D", "13S", "34D", "34S"};
    map<string, ListSet> AB, QL;
    for (const auto& tc : tcs) {
        auto ab = build_lists(tc, false);
        auto ql = build_lists(tc, true);
        cout << "LIST " << tc
             << " AB " << ab.reps.size() << "/" << ab.all.size()
             << " amb=" << ab.amb
             << " fmax=" << ab.field_max << "/" << ab.field_sec
             << " Q " << ql.reps.size() << "/" << ql.all.size()
             << " inv=" << ql.inv_closed << "\n";
        AB[tc] = move(ab);
        QL[tc] = move(ql);
    }
    // Gemischte halbierte Paarorbits (alle 6 Ankerpaare)
    vector<pair<string, string>> pjobs = {
        {"0", "0"}, {"1", "1"}, {"2", "2"},
        {"0", "1"}, {"2", "0"}, {"2", "1"},
        {"12S", "12S"}, {"12S", "12D"},
        {"13S", "13S"}, {"13S", "13D"},
        {"34S", "34S"}, {"34S", "34D"},
    };
    for (auto& [a, b] : pjobs) {
        auto op = build_pairs(AB[a], AB[b], a == b);
        cout << "PAIRS " << a << "x" << b
             << " dir=" << op.directed
             << " sym=" << op.swap_fixed
             << " kept=" << op.kept << "\n";
    }
    // Gegenprobe: bei allen Paaren mit flagmask A==8 && flagmask B==8 (niedrig S/S, S/D)
    // sind beide Chartachsen gemeinsame Achsen -> 50 > 48
    for (const string u : {"12", "13", "34"}) {
        int n8S = 0, n8D = 0;
        for (uint8_t fm : AB[u + "S"].flagmask) if (fm == 8) n8S++;
        for (uint8_t fm : AB[u + "D"].flagmask) if (fm == 8) n8D++;
        cout << "FLAG8 " << u << " S=" << n8S << " D=" << n8D << "\n";
    }
}

static void run_sample_mode(const string& tcA, const string& tcB, const string& tcQ,
                            int step, int offset, int nf_step) {
    auto A = build_lists(tcA, false);
    auto B = build_lists(tcB, false);
    auto Q = build_lists(tcQ, true);
    auto op = build_pairs(A, B, tcA == tcB);
    int nq = (int)Q.all.size();
    int nw = (nq + 63) / 64;
    // Invertierter Bitmasken-Index: fuer jedes Element x, in welchen Q-Listen x vorkommt
    vector<uint64_t> qbit((size_t)SZ * nw, 0);
    for (int k = 0; k < nq; k++) {
        for (int x : Q.all[k]) qbit[(size_t)x * nw + (k >> 6)] |= 1ull << (k & 63);
    }
    // Haeufigkeitsreihenfolge fuer eigenen K1-Test (Top 384)
    vector<int> ordG = GL;
    {
        vector<int> fr(SZ, 0);
        for (auto& v : Q.all) for (int x : v) fr[x]++;
        stable_sort(ordG.begin(), ordG.end(), [&](int a, int b) { return fr[a] > fr[b]; });
    }
    long long pairs = 0, pq = 0, tripK = 0, tripF1 = 0, tripW0 = 0, tripW = 0, tripH = 0;
    long long searched = 0, nodes = 0, pass = 0, cap = 0, filterbug = 0;
    long long nf_pairs = 0, nf_f1 = 0, nf_nodes = 0, nf_pass = 0, nf_cap = 0;
    long long pidx = -1;
    vector<int> cntc(SZ), stc(SZ + 1);
    vector<pair<uint8_t, uint8_t>> prods(48 * 48);

    for (size_t i = 0; i < A.reps.size(); i++) {
        const auto& a = A.reps[i];
        int af = -1;
        {
            bitset<SZ> bs;
            for (int x : a) bs[x] = 1;
            int best = 0;
            for (int j = 0; j < 21; j++) {
                int c = (int)(bs & SUBFIELDS[j]).count();
                if (c > best) { best = c; af = j; }
            }
        }
        const auto& ga = SUBFIELDS[af];
        for (int j : op.choice[i]) {
            pidx++;
            bool do_s = (pidx % step == offset);
            bool do_nf = (nf_step > 0 && (pidx % nf_step == 0));
            if (!do_s && !do_nf) continue;
            const auto& b = B.all[j];
            const auto& gb = SUBFIELDS[B.field_of[j]];
            auto ok_prod = [&](int x, int y) -> int {
                if ((a[x] == ID_ONE) != (b[y] == ID_ONE)) return -1;
                int c = DIVTAB[a[x]][b[y]];
                if (c == ID_ONE && a[x] != ID_ONE) return -1;
                return c;
            };
            bitset<SZ> prs;
            fill(cntc.begin(), cntc.end(), 0);
            for (int x = 0; x < 48; x++) for (int y = 0; y < 48; y++) {
                int c = ok_prod(x, y);
                if (c >= 0) { prs[c] = 1; cntc[c]++; }
            }
            stc[0] = 0;
            for (int c = 0; c < SZ; c++) stc[c + 1] = stc[c] + cntc[c];
            {
                vector<int> pcur(stc.begin(), stc.end() - 1);
                for (int x = 0; x < 48; x++) for (int y = 0; y < 48; y++) {
                    int c = ok_prod(x, y);
                    if (c >= 0) prods[pcur[c]++] = {(uint8_t)x, (uint8_t)y};
                }
            }
            // Eigener K1-Bitscheibenfilter (Top 384 fehlende Werte) + K2 exakt
            vector<uint16_t> miss384;
            for (int x : ordG) if (!prs[x] && (int)miss384.size() < 384) miss384.push_back((uint16_t)x);
            vector<uint64_t> l0(nw, ~0ull), l1(nw, 0), l2(nw, 0);
            if (nq % 64) l0[nw - 1] = (1ull << (nq % 64)) - 1;
            for (uint16_t x : miss384) {
                const uint64_t* base = &qbit[(size_t)x * nw];
                for (int w = 0; w < nw; w++) {
                    uint64_t m = base[w];
                    l2[w] = (l2[w] & ~m) | (l1[w] & m);
                    l1[w] = (l1[w] & ~m) | (l0[w] & m);
                    l0[w] &= ~m;
                }
            }
            vector<int> live;
            for (int w = 0; w < nw; w++) {
                uint64_t m = l0[w] | l1[w] | l2[w];
                while (m) {
                    int k = (w << 6) + __builtin_ctzll(m);
                    m &= m - 1;
                    int mi = 0;
                    for (int x : Q.all[k]) if (!prs[x] && ++mi > 2) break;
                    if (mi <= 2) live.push_back(k);
                }
            }
            if (do_s) {
                pairs++;
                if (!live.empty()) pq++;
                for (int k : live) {
                    tripK++;
                    Solver S;
                    uint64_t ca = 0, cb = 0, za = 0, zb = 0, zq = 0;
                    for (int qi = 0; qi < 48; qi++) {
                        int c = Q.all[k][qi];
                        for (int u = stc[c]; u < stc[c + 1]; u++) {
                            auto [x, y] = prods[u];
                            uint8_t g = (uint8_t)(ga[a[x]] && gb[b[y]]);
                            S.R.push_back({x, y, (uint8_t)qi, g, (uint16_t)a[x], (uint16_t)b[y]});
                            ca |= 1ull << x; cb |= 1ull << y;
                            if (!g) { za |= 1ull << x; zb |= 1ull << y; zq |= 1ull << qi; }
                        }
                    }
                    if (__builtin_popcountll(ca) < 46 || __builtin_popcountll(cb) < 46) continue;
                    tripF1++;
                    if (__builtin_popcountll(za) < 35 || __builtin_popcountll(zb) < 35 || __builtin_popcountll(zq) < 35) continue;
                    tripW0++;
                    if (match_proj(S.R, 0, true) < 35 || match_proj(S.R, 1, true) < 35 || match_proj(S.R, 2, true) < 35) continue;
                    tripW++;
                    if (match_proj(S.R, 0, false) < 46 || match_proj(S.R, 1, false) < 46 || match_proj(S.R, 2, false) < 46) continue;
                    tripH++;
                    searched++;
                    bool res = S.solve();
                    nodes += S.nodes;
                    if (res) pass++;
                    else if (S.capped) cap++;
                }
            }
            if (do_nf) {
                nf_pairs++;
                // Vollstaendige Pruefung aller nq Q-Listen gegen K1/K2/W0/W/H
                vector<char> in_live(nq, 0);
                for (int k : live) in_live[k] = 1;
                for (int k = 0; k < nq; k++) {
                    int mi = 0;
                    for (int x : Q.all[k]) if (!prs[x] && ++mi > 2) break;
                    bool pass_K_exact = (mi <= 2);
                    if (pass_K_exact != (bool)in_live[k]) filterbug++;
                    if (!pass_K_exact) continue;
                    Solver S;
                    uint64_t ca = 0, cb = 0, za = 0, zb = 0, zq = 0;
                    for (int qi = 0; qi < 48; qi++) {
                        int c = Q.all[k][qi];
                        for (int u = stc[c]; u < stc[c + 1]; u++) {
                            auto [x, y] = prods[u];
                            uint8_t g = (uint8_t)(ga[a[x]] && gb[b[y]]);
                            S.R.push_back({x, y, (uint8_t)qi, g, (uint16_t)a[x], (uint16_t)b[y]});
                            ca |= 1ull << x; cb |= 1ull << y;
                            if (!g) { za |= 1ull << x; zb |= 1ull << y; zq |= 1ull << qi; }
                        }
                    }
                    if (__builtin_popcountll(ca) < 46 || __builtin_popcountll(cb) < 46) continue;
                    nf_f1++;
                    bool keep_w0 = (__builtin_popcountll(za) >= 35 && __builtin_popcountll(zb) >= 35 && __builtin_popcountll(zq) >= 35);
                    bool keep_w = (match_proj(S.R, 0, true) >= 35 && match_proj(S.R, 1, true) >= 35 && match_proj(S.R, 2, true) >= 35);
                    bool keep_h = (match_proj(S.R, 0, false) >= 46 && match_proj(S.R, 1, false) >= 46 && match_proj(S.R, 2, false) >= 46);
                    bool res = S.solve();
                    nf_nodes += S.nodes;
                    if (res) {
                        nf_pass++;
                        if (!(keep_w0 && keep_w && keep_h)) filterbug++;
                    } else if (S.capped) {
                        nf_cap++;
                    }
                }
            }
        }
    }
    cout << "SAMPLE " << tcA << "x" << tcB << "q" << tcQ
         << " step=" << step << " off=" << offset
         << " pairs=" << pairs << " pq=" << pq
         << " K=" << tripK << " F1=" << tripF1
         << " W0=" << tripW0 << " W=" << tripW << " H=" << tripH
         << " searched=" << searched << " nodes=" << nodes
         << " pass=" << pass << " cap=" << cap;
    if (nf_step > 0) {
        cout << " | NF step=" << nf_step
             << " pairs=" << nf_pairs << " F1=" << nf_f1
             << " nodes=" << nf_nodes << " pass=" << nf_pass
             << " cap=" << nf_cap << " filterbug=" << filterbug;
    }
    cout << "\n";
}

static void run_caps_mode(const string& tcA, const string& tcB, const string& reffile) {
    auto A = build_lists(tcA, false);
    auto B = build_lists(tcB, false);
    auto to_be = [](int x) {
        Mat m = dec(x);
        return ((m.a * 7 + m.b) * 7 + m.c) * 7 + m.d;
    };
    auto to_be_list = [&](const array<int, 48>& v) {
        array<int, 48> w;
        for (int t = 0; t < 48; t++) w[t] = to_be(v[t]);
        sort(w.begin(), w.end());
        return w;
    };
    // Opus (lists/lists2) sortiert Listen und Bahnen nach big-endian id(m)
    auto be_all_flags = [&](const ListSet& L) {
        vector<pair<array<int, 48>, uint8_t>> v(L.all.size());
        for (size_t i = 0; i < L.all.size(); i++) v[i] = {to_be_list(L.all[i]), L.flagmask[i]};
        sort(v.begin(), v.end(), [](const auto& x, const auto& y) { return x.first < y.first; });
        return v;
    };
    auto B_all_fm = be_all_flags(B);
    auto sels = sels_for_type(tcA);
    map<array<int, 48>, uint8_t> base_be;
    for (const auto& sel : sels) {
        array<Mat, 49> S;
        S[0] = {0, 0, 0, 0};
        for (int z = 1; z < 49; z++) S[z] = sel.count(f49_norm(z)) ? f49_lin(z) : f49_anti(z);
        vector<int> marks = {0, 49}, firsts = {0, 49};
        set<int> seen_n;
        for (int z = 1; z < 49; z++) if (sel.count(f49_norm(z))) {
            marks.push_back(z);
            if (seen_n.insert(f49_norm(z)).second) firsts.push_back(z);
        }
        for (int u : firsts) for (int v : marks) if (v != u) {
            array<Mat, 50> G;
            if (u == 49) { for (int k = 0; k < 49; k++) if (k != v) G[k] = minv(msub(S[k], S[v])); }
            else if (v == 49) { for (int k = 0; k < 49; k++) if (k != u) G[k] = msub(S[k], S[u]); }
            else {
                Mat duv = msub(S[u], S[v]), idvu = minv(msub(S[v], S[u]));
                for (int k = 0; k < 49; k++) if (k != u && k != v)
                    G[k] = mmul(mmul(idvu, mmul(msub(S[k], S[u]), minv(msub(S[k], S[v])))), duv);
                G[49] = {6, 0, 0, 6};
            }
            uint8_t f = (uint8_t)(((u == 0 || u == 49) ? 1 : 0) | ((v == 0 || v == 49) ? 2 : 0));
            for (int w : marks) if (w != u && w != v) {
                Mat iw = minv(G[w]);
                array<int, 48> R;
                int t = 0;
                for (int k = 0; k < 50; k++) if (k != u && k != v) R[t++] = to_be(enc(mmul(iw, G[k])));
                sort(R.begin(), R.end());
                base_be[R] |= (uint8_t)(1u << f);
            }
        }
    }
    unordered_map<array<int, 48>, int, ArrHash> orb_of;
    vector<uint8_t> rep_fm;
    for (auto& [R_be, f] : base_be) {
        auto it = orb_of.find(R_be);
        if (it != orb_of.end()) { rep_fm[it->second] |= f; continue; }
        int oid = (int)rep_fm.size();
        rep_fm.push_back(f);
        array<int, 48> R_le;
        for (int t = 0; t < 48; t++) {
            int k = R_be[t];
            int d = k % 7; k /= 7; int c = k % 7; k /= 7; int b = k % 7; k /= 7;
            R_le[t] = enc({k, b, c, d});
        }
        for (int g = 0; g < 336; g++) {
            array<int, 48> u;
            for (int t = 0; t < 48; t++) u[t] = to_be(CONJ[g][R_le[t]]);
            sort(u.begin(), u.end());
            orb_of[u] = oid;
        }
    }
    ifstream in(reffile);
    assert(in.good());
    string tok;
    int n = 0, bad = 0;
    while (in >> tok) {
        if (tok == "CAP") {
            int i, j, k;
            assert(in >> i >> j >> k);
            uint8_t fa = rep_fm.at(i);
            uint8_t fb = B_all_fm.at(j).second;
            bool ok = (fa == 8 && fb == 8);
            if (!ok) bad++;
            n++;
        } else {
            string rest;
            getline(in, rest);
        }
    }
    cout << "CAPS " << tcA << "x" << tcB << " " << n << " ok=" << (n - bad) << " bad=" << bad << "\n";
    assert(bad == 0);
}

int main(int argc, char** argv) {
    init_algebra();
    assert(argc >= 2);
    string mode = argv[1];
    if (mode == "lists") {
        run_lists_mode();
    } else if (mode == "sample") {
        assert(argc >= 7);
        string a = argv[2], b = argv[3], q = argv[4];
        int step = atoi(argv[5]), off = atoi(argv[6]);
        int nf = (argc >= 8 ? atoi(argv[7]) : 0);
        run_sample_mode(a, b, q, step, off, nf);
    } else if (mode == "caps") {
        assert(argc >= 5);
        run_caps_mode(argv[2], argv[3], argv[4]);
    } else {
        assert(false && "unbekannter Modus");
    }
    return 0;
}
