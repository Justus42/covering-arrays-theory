// Independent C++17 verification for Dot's STAERKE5_ANDRE3_DOT.md:
//   - Independent F_{p^2} spread builder (Frobenius conjugation x^p)
//   - Independent 4x4 chart elimination
//   - Independent embedded-field enumeration via irreducible characteristic poly
//   - Independent double-coset partitioning by orbit formation
//   - Independent third-carrier intersection maxima (S3+) for all Andre types
//   - Independent full-normalizer canonicalization (H* G0* plus N(H) cap N(G0))
//   - Independent DD search using literal 4x4 determinant [[dA_j, dA_k],[dB_j, dB_k]]
//     and distinct-slope upper bound (independent of Dot's greedy coloring & S_v).
//
// Standard C++17 only, no external dependencies, no code copied from Dot.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>

using namespace std;

int P, Q, SZ, ETA;

inline int modp(int x) { x %= P; return x < 0 ? x + P : x; }
int invp(int x) {
    x = modp(x);
    assert(x != 0);
    for (int y = 1; y < P; ++y)
        if ((x * y) % P == 1) return y;
    abort();
}

// F_{p^2} arithmetic using basis (1, theta), theta^2 = ETA
inline int f_add(int a, int b) {
    return modp(a % P + b % P) + P * modp(a / P + b / P);
}
inline int f_mul(int a, int b) {
    int a0 = a % P, a1 = a / P, b0 = b % P, b1 = b / P;
    return modp(a0 * b0 + ETA * a1 * b1) + P * modp(a0 * b1 + a1 * b0);
}
inline int f_pow(int a, int e) {
    int r = 1, b = a;
    while (e > 0) {
        if (e & 1) r = f_mul(r, b);
        b = f_mul(b, b);
        e >>= 1;
    }
    return r;
}
inline int f_conj(int a) { return f_pow(a, P); }
inline int f_norm(int a) {
    int n = f_mul(a, f_conj(a));
    assert(n < P);
    return n;
}

// 2x2 matrices over F_p encoded base P: (m0,m1,m2,m3) = [[m0,m1],[m2,m3]]
using Mat = array<int, 4>;
using Vec4 = array<int, 4>;
using Line2 = array<Vec4, 2>;

inline Mat m_dec(int x) {
    Mat m;
    for (int i = 3; i >= 0; --i) { m[i] = x % P; x /= P; }
    return m;
}
inline int m_enc(const Mat& m) {
    return ((m[0] * P + m[1]) * P + m[2]) * P + m[3];
}
inline int m_det(const Mat& m) { return modp(m[0] * m[3] - m[1] * m[2]); }
inline Mat m_scale(const Mat& m, int s) {
    return {modp(m[0] * s), modp(m[1] * s), modp(m[2] * s), modp(m[3] * s)};
}
inline Mat m_sub(const Mat& a, const Mat& b) {
    return {modp(a[0] - b[0]), modp(a[1] - b[1]), modp(a[2] - b[2]), modp(a[3] - b[3])};
}
inline Mat m_mul(const Mat& a, const Mat& b) {
    return {
        modp(a[0] * b[0] + a[1] * b[2]),
        modp(a[0] * b[1] + a[1] * b[3]),
        modp(a[2] * b[0] + a[3] * b[2]),
        modp(a[2] * b[1] + a[3] * b[3]),
    };
}
inline Mat m_inv(const Mat& m) {
    int t = invp(m_det(m));
    return {modp(t * m[3]), modp(-t * m[1]), modp(-t * m[2]), modp(t * m[0])};
}

inline int det4x4(const Mat& a, const Mat& b, const Mat& c, const Mat& d) {
    // det([[a, c], [b, d]]) over F_p for 2x2 blocks represented as columns of (x -> (Ax, Bx)):
    // Matrix is [[a0, a2, c0, c2], [a1, a3, c1, c3], [b0, b2, d0, d2], [b1, b3, d1, d3]]
    // Using column layout consistent with space(A,B) = row1(A0,A2,B0,B2,1,0), row2(A1,A3,B1,B3,0,1).
    int M[4][4] = {
        {a[0], a[2], b[0], b[2]},
        {a[1], a[3], b[1], b[3]},
        {c[0], c[2], d[0], d[2]},
        {c[1], c[3], d[1], d[3]},
    };
    int det = 1;
    for (int col = 0; col < 4; ++col) {
        int piv = -1;
        for (int r = col; r < 4; ++r)
            if (M[r][col]) { piv = r; break; }
        if (piv < 0) return 0;
        if (piv != col) {
            for (int k = col; k < 4; ++k) swap(M[col][k], M[piv][k]);
            det = modp(-det);
        }
        int v = M[col][col];
        det = modp(det * v);
        int iv = invp(v);
        for (int r = col + 1; r < 4; ++r) {
            if (M[r][col]) {
                int f = modp(M[r][col] * iv);
                for (int k = col + 1; k < 4; ++k)
                    M[r][k] = modp(M[r][k] - f * M[col][k]);
            }
        }
    }
    return det;
}

// Precomputed tables
vector<Mat> mats;
vector<int> inv_id;
vector<uint16_t> prod_tbl, sub_tbl;
vector<uint8_t> is_inv;
vector<int> gl_ids;
vector<vector<int>> fields;
int nfields;

void init_algebra(int p) {
    P = p;
    Q = p * p;
    SZ = Q * Q;
    vector<bool> sq(P, false);
    for (int i = 1; i < P; ++i) sq[(i * i) % P] = true;
    ETA = 2;
    while (sq[ETA]) ++ETA;

    mats.resize(SZ);
    inv_id.assign(SZ, -1);
    is_inv.assign(SZ, 0);
    gl_ids.clear();
    for (int i = 0; i < SZ; ++i) {
        mats[i] = m_dec(i);
        if (m_det(mats[i])) {
            inv_id[i] = m_enc(m_inv(mats[i]));
            is_inv[i] = 1;
            gl_ids.push_back(i);
        }
    }
    prod_tbl.resize((size_t)SZ * SZ);
    sub_tbl.resize((size_t)SZ * SZ);
    for (int i = 0; i < SZ; ++i)
        for (int j = 0; j < SZ; ++j) {
            prod_tbl[i * SZ + j] = m_enc(m_mul(mats[i], mats[j]));
            sub_tbl[i * SZ + j] = m_enc(m_sub(mats[i], mats[j]));
        }

    // Enumerate all embedded F_{p^2} subfields of M_2(F_p) via irreducible char poly
    set<vector<int>> fset;
    Mat I = {1, 0, 0, 1};
    for (int id : gl_ids) {
        const Mat& m = mats[id];
        int tr = modp(m[0] + m[3]);
        int dt = m_det(m);
        int disc = modp(tr * tr - 4 * dt);
        if (disc == 0 || sq[disc]) continue;
        vector<int> F;
        F.reserve(Q - 1);
        for (int u = 0; u < P; ++u)
            for (int v = 0; v < P; ++v)
                if (u || v)
                    F.push_back(m_enc({
                        modp(u * I[0] + v * m[0]),
                        modp(u * I[1] + v * m[1]),
                        modp(u * I[2] + v * m[2]),
                        modp(u * I[3] + v * m[3]),
                    }));
        sort(F.begin(), F.end());
        assert((int)F.size() == Q - 1);
        fset.insert(move(F));
    }
    fields.assign(fset.begin(), fset.end());
    nfields = (int)fields.size();
    assert(nfields == P * (P - 1) / 2);
}

vector<Line2> make_andre_spread(const set<int>& U) {
    vector<Line2> S;
    S.reserve(Q + 1);
    for (int f = 0; f < Q; ++f) {
        bool anti = U.count(f_norm(f)) > 0;
        // Matrix of x -> f * (anti ? conj(x) : x) on basis (1, theta)
        int c1 = f_mul(f, anti ? f_conj(1) : 1);
        int ct = f_mul(f, anti ? f_conj(P) : P);
        S.push_back({{
            {1, 0, c1 % P, c1 / P},
            {0, 1, ct % P, ct / P},
        }});
    }
    // Line at infinity x = 0
    S.push_back({{{0, 0, 1, 0}, {0, 0, 0, 1}}});
    return S;
}

vector<int> compute_chart(const vector<Line2>& S, int a, int b) {
    int aug[4][8] = {};
    for (int r = 0; r < 4; ++r) {
        aug[r][0] = S[a][0][r];
        aug[r][1] = S[a][1][r];
        aug[r][2] = S[b][0][r];
        aug[r][3] = S[b][1][r];
        aug[r][4 + r] = 1;
    }
    for (int c = 0; c < 4; ++c) {
        int piv = c;
        while (piv < 4 && !aug[piv][c]) ++piv;
        assert(piv < 4);
        if (piv != c) swap(aug[piv], aug[c]);
        int iv = invp(aug[c][c]);
        for (int k = 0; k < 8; ++k) aug[c][k] = modp(aug[c][k] * iv);
        for (int r = 0; r < 4; ++r) {
            if (r != c && aug[r][c]) {
                int f = aug[r][c];
                for (int k = 0; k < 8; ++k)
                    aug[r][k] = modp(aug[r][k] - f * aug[c][k]);
            }
        }
    }
    vector<int> C;
    C.reserve(Q - 1);
    for (int k = 0; k <= Q; ++k) {
        if (k == a || k == b) continue;
        // Columns of S[k] mapped to basis (L_a, L_b)
        Mat X, Y;
        for (int r = 0; r < 2; ++r)
            for (int c = 0; c < 2; ++c) {
                int sx = 0, sy = 0;
                for (int z = 0; z < 4; ++z) {
                    sx += aug[r][4 + z] * S[k][c][z];
                    sy += aug[2 + r][4 + z] * S[k][c][z];
                }
                X[2 * r + c] = modp(sx);
                Y[2 * r + c] = modp(sy);
            }
        int xid = m_enc(X), yid = m_enc(Y);
        assert(inv_id[xid] >= 0 && inv_id[yid] >= 0);
        C.push_back(prod_tbl[yid * SZ + inv_id[xid]]);
    }
    sort(C.begin(), C.end());
    return C;
}

// ---------------------------------------------------------------------------
// Independent S3+ check (all pairs of components, all embedded fields)
// ---------------------------------------------------------------------------

void run_third_carrier_check() {
    vector<vector<int>> fcls(nfields, vector<int>(SZ, -1));
    vector<int> fnsz(nfields, 0);
    for (int f = 0; f < nfields; ++f) {
        int idx = 0;
        for (int x : gl_ids) {
            if (fcls[f][x] >= 0) continue;
            for (int y : fields[f]) {
                int z = prod_tbl[x * SZ + y];
                assert(fcls[f][z] == -1);
                fcls[f][z] = idx;
            }
            ++idx;
        }
        fnsz[f] = idx;
        assert(idx == P * (P - 1));
    }
    vector<set<int>> types;
    if (P == 5)
        types = {{}, {1}, {1, 2}, {1, 4}};
    else
        types = {{}, {1}, {1, 3}, {1, 2}, {1, 6}, {1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 2, 6}};
    for (const auto& U : types) {
        auto S = make_andre_spread(U);
        vector<uint8_t> in0(Q + 1, 0), in1(Q + 1, 0);
        for (int i = 0; i <= Q; ++i) {
            bool ax = (i == 0 || i == Q);
            in0[i] = ax || !U.count(f_norm(i));
            in1[i] = ax || U.count(f_norm(i));
        }
        int best = 0;
        for (int a = 0; a <= Q; ++a)
            for (int b = a + 1; b <= Q; ++b) {
                auto C = compute_chart(S, a, b);
                // Recompute chart in index order so we know which component maps to which coset
                int aug[4][8] = {};
                for (int r = 0; r < 4; ++r) {
                    aug[r][0] = S[a][0][r]; aug[r][1] = S[a][1][r];
                    aug[r][2] = S[b][0][r]; aug[r][3] = S[b][1][r];
                    aug[r][4 + r] = 1;
                }
                for (int c = 0; c < 4; ++c) {
                    int piv = c;
                    while (!aug[piv][c]) ++piv;
                    if (piv != c) swap(aug[piv], aug[c]);
                    int iv = invp(aug[c][c]);
                    for (int k = 0; k < 8; ++k) aug[c][k] = modp(aug[c][k] * iv);
                    for (int r = 0; r < 4; ++r)
                        if (r != c && aug[r][c]) {
                            int f = aug[r][c];
                            for (int k = 0; k < 8; ++k) aug[r][k] = modp(aug[r][k] - f * aug[c][k]);
                        }
                }
                vector<int> comp_sl(Q + 1, -1);
                for (int k = 0; k <= Q; ++k) {
                    if (k == a || k == b) continue;
                    Mat X, Y;
                    for (int r = 0; r < 2; ++r)
                        for (int c = 0; c < 2; ++c) {
                            int sx = 0, sy = 0;
                            for (int z = 0; z < 4; ++z) {
                                sx += aug[r][4 + z] * S[k][c][z];
                                sy += aug[2 + r][4 + z] * S[k][c][z];
                            }
                            X[2 * r + c] = modp(sx);
                            Y[2 * r + c] = modp(sy);
                        }
                    comp_sl[k] = prod_tbl[m_enc(Y) * SZ + inv_id[m_enc(X)]];
                }
                for (int f = 0; f < nfields; ++f) {
                    vector<array<int, 3>> cnt(fnsz[f], {2, (int)in0[a] + in0[b], (int)in1[a] + in1[b]});
                    for (int k = 0; k <= Q; ++k) {
                        if (k == a || k == b) continue;
                        auto& t = cnt[fcls[f][comp_sl[k]]];
                        t[0]++; t[1] += in0[k]; t[2] += in1[k];
                    }
                    for (const auto& t : cnt) {
                        if (t[1] > P + 1 || (!U.empty() && t[2] > P + 1)) continue;
                        if (t[0] > best) best = t[0];
                    }
                }
            }
        cout << "S3+ p " << P << " U";
        for (int u : U) cout << " " << u;
        cout << " max " << best << "\n";
    }
}

// ---------------------------------------------------------------------------
// Independent double-coset canonicalization & literal 4x4-det DD search
// ---------------------------------------------------------------------------

struct CanonData {
    vector<vector<int>> cids, rids, sids;
    vector<vector<int>> csizes, creps;
    vector<vector<int>> freps;
    // Normalizer pairs (H_idx, G_idx) for canonicalization
    vector<vector<pair<int, int>>> conj_canon; // (f, g) -> (H_type, T) sending g->0, f->H_type
    vector<int> h_types;
    // For each H_type, list of elements in H* G0* and their simply-transitive action
    map<int, vector<int>> hg_elems;
    map<int, vector<int>> hg_idx; // matrix id -> index in 0..383
    // All elements of N(H) cap N(G0) that conjugate (H, G0) -> (H, G0)
    map<int, vector<int>> aut_elems;
    // Action tables on hg_elems indices
    map<int, vector<vector<uint16_t>>> acts;
};

int find_field_containing(int nonscalar_id, const vector<int>& owner) {
    return owner[nonscalar_id];
}

CanonData build_canon() {
    CanonData D;
    int nn = nfields * nfields;
    D.freps.resize(nfields);
    vector<int> owner(SZ, -1);
    vector<int> nonscalar(nfields, -1);
    for (int f = 0; f < nfields; ++f) {
        set<int> R;
        for (int x : fields[f]) {
            const Mat& m = mats[x];
            if (m[1] || m[2] || m[0] != m[3]) {
                assert(owner[x] == -1);
                owner[x] = f;
                if (nonscalar[f] < 0) nonscalar[f] = x;
            }
            int lead = 0;
            for (int v : m) if (v) { lead = v; break; }
            R.insert(m_enc(m_scale(m, invp(lead))));
        }
        D.freps[f].assign(R.begin(), R.end());
        assert((int)D.freps[f].size() == P + 1);
    }

    D.cids.assign(nn, vector<int>(SZ, -1));
    D.rids.assign(nn, vector<int>(SZ, -1));
    D.sids.assign(nn, vector<int>(SZ, -1));
    D.csizes.resize(nn);
    D.creps.resize(nn);
    for (int f = 0; f < nfields; ++f)
        for (int g = 0; g < nfields; ++g) {
            int k = f * nfields + g;
            for (int x : gl_ids) {
                if (D.cids[k][x] >= 0) continue;
                int idx = (int)D.csizes[k].size();
                set<int> orb;
                for (int r = 0; r <= P; ++r)
                    for (int s = 0; s <= P; ++s)
                        for (int t = 1; t < P; ++t) {
                            int y = prod_tbl[D.freps[f][r] * SZ + x];
                            int z = prod_tbl[y * SZ + D.freps[g][s]];
                            int u = m_enc(m_scale(mats[z], t));
                            assert(D.cids[k][u] == -1 || D.cids[k][u] == idx);
                            D.cids[k][u] = idx;
                            D.rids[k][u] = r;
                            D.sids[k][u] = s;
                            orb.insert(u);
                        }
                D.csizes[k].push_back((int)orb.size());
                D.creps[k].push_back(x);
                assert((int)orb.size() == Q - 1 || (int)orb.size() == (P - 1) * (P + 1) * (P + 1));
            }
        }

    // Conjugation map
    vector<vector<int>> conj_f(SZ, vector<int>(nfields, -1));
    for (int t : gl_ids)
        for (int f = 0; f < nfields; ++f)
            conj_f[t][f] = owner[prod_tbl[prod_tbl[t * SZ + nonscalar[f]] * SZ + inv_id[t]]];

    D.conj_canon.assign(nfields, vector<pair<int, int>>(nfields, {-1, -1}));
    set<int> hset;
    for (int f = 0; f < nfields; ++f)
        for (int g = 0; g < nfields; ++g)
            if (f != g) {
                int best = nfields, bestT = -1;
                for (int t : gl_ids)
                    if (conj_f[t][g] == 0 && conj_f[t][f] < best) {
                        best = conj_f[t][f];
                        bestT = t;
                    }
                assert(best > 0 && bestT >= 0);
                D.conj_canon[f][g] = {best, bestT};
                if (g == 0) hset.insert(best);
            }
    D.h_types.assign(hset.begin(), hset.end());

    int nondeg_sz = (P - 1) * (P + 1) * (P + 1);
    for (int h : D.h_types) {
        set<int> elems;
        for (int a : fields[h])
            for (int b : fields[0])
                elems.insert(prod_tbl[a * SZ + b]);
        assert((int)elems.size() == nondeg_sz);
        vector<int> ev(elems.begin(), elems.end());
        D.hg_elems[h] = ev;
        vector<int> mp(SZ, -1);
        for (int i = 0; i < (int)ev.size(); ++i) mp[ev[i]] = i;
        D.hg_idx[h] = move(mp);

        // Full normalizer elements T preserving both F[h] and F[0]
        vector<int> auts;
        for (int t : gl_ids)
            if (conj_f[t][h] == h && conj_f[t][0] == 0)
                auts.push_back(t);
        D.aut_elems[h] = auts;

        // Build all distinct permutations induced by Q -> T * (a * Q * b) * T^-1
        // Since H* G0* / F_p* is simply transitive on ev, we only need (a,b) that send
        // a chosen element s0 to I, for each T in auts!
        // Store the action of each aut T on ev indices separately, plus the simply transitive (a,b).
        vector<vector<uint16_t>> act_list;
        set<vector<uint16_t>> seen_a;
        for (int a : fields[h])
            for (int b : D.freps[0]) {
                vector<uint16_t> perm(nondeg_sz);
                for (int i = 0; i < nondeg_sz; ++i) {
                    int z = prod_tbl[prod_tbl[a * SZ + ev[i]] * SZ + b];
                    perm[i] = (uint16_t)D.hg_idx[h][z];
                }
                if (seen_a.insert(perm).second)
                    act_list.push_back(move(perm));
            }
        assert((int)act_list.size() == nondeg_sz);
        D.acts[h] = move(act_list);
    }
    return D;
}

using Key = array<uint64_t, 7>;

Key canon_full(const CanonData& D, int h, const vector<int>& slopes) {
    // Full normalizer canonicalization: invariant under H* G0* AND N(H) cap N(G0).
    // For each s0 in slopes and each T in aut(h), conjugate slopes by T, then apply the
    // unique (a, b) in H* x G0* / F_p* sending T*s0*T^-1 to I!
    const auto& ev = D.hg_elems.at(h);
    const auto& idx_of = D.hg_idx.at(h);
    const auto& auts = D.aut_elems.at(h);
    int nondeg_sz = (int)ev.size();
    int idI = m_enc({1, 0, 0, 1});
    int posI = idx_of[idI];

    // Precompute map: for each u in 0..nondeg_sz-1, which action index sends u -> posI?
    // Even simpler: compute canonical bitmask lazily from (a,b) directly via the single inverse.
    static map<int, vector<int>> send_to_I;
    if (!send_to_I.count(h)) {
        const auto& acts = D.acts.at(h);
        vector<int> mp(nondeg_sz, -1);
        for (int ai = 0; ai < (int)acts.size(); ++ai)
            for (int u = 0; u < nondeg_sz; ++u)
                if (acts[ai][u] == posI) mp[u] = ai;
        for (int u : mp) assert(u >= 0);
        send_to_I[h] = move(mp);
    }
    const auto& acts = D.acts.at(h);
    const auto& toI = send_to_I[h];

    Key best;
    best.fill(UINT64_MAX);
    vector<int> csl(slopes.size());
    for (int t : auts) {
        int ti = inv_id[t];
        for (size_t j = 0; j < slopes.size(); ++j)
            csl[j] = idx_of[prod_tbl[prod_tbl[t * SZ + slopes[j]] * SZ + ti]];
        for (int u : csl) {
            const auto& perm = acts[toI[u]];
            Key k{};
            k[6] = (uint64_t)h;
            for (int w : csl) {
                int p = perm[w];
                k[p >> 6] |= 1ULL << (p & 63);
            }
            if (k < best) best = k;
        }
    }
    return best;
}

int maxflow_cap(int B[16][16]) {
    int n = 2 * (P + 1) + 2, src = n - 2, sink = n - 1;
    int cap[32][32] = {};
    for (int i = 0; i <= P; ++i) {
        cap[src][i] = P - 1;
        cap[i + P + 1][sink] = P - 1;
        for (int j = 0; j <= P; ++j)
            cap[i][j + P + 1] = min(B[i][j], P - 2);
    }
    int flow = 0;
    while (true) {
        int pred[32];
        fill(pred, pred + n, -1);
        pred[src] = src;
        int que[32], l = 0, r = 0;
        que[r++] = src;
        while (l < r && pred[sink] < 0) {
            int u = que[l++];
            for (int v = 0; v < n; ++v)
                if (cap[u][v] > 0 && pred[v] < 0) {
                    pred[v] = u;
                    que[r++] = v;
                }
        }
        if (pred[sink] < 0) break;
        int f = 1000;
        for (int v = sink; v != src; v = pred[v]) f = min(f, cap[pred[v]][v]);
        for (int v = sink; v != src; v = pred[v]) {
            cap[pred[v]][v] -= f;
            cap[v][pred[v]] += f;
        }
        flow += f;
    }
    return flow;
}

// ---------------------------------------------------------------------------
// Independent DD search using literal 4x4 determinant & distinct-slope bound
// ---------------------------------------------------------------------------

constexpr int MAXW = 6; // up to 384 candidates
struct BSet {
    uint64_t w[MAXW] = {};
    inline void set(int i) { w[i >> 6] |= 1ULL << (i & 63); }
    inline bool test(int i) const { return (w[i >> 6] >> (i & 63)) & 1; }
    inline int popcnt() const {
        int c = 0;
        for (int i = 0; i < MAXW; ++i) c += __builtin_popcountll(w[i]);
        return c;
    }
    inline int first() const {
        for (int i = 0; i < MAXW; ++i)
            if (w[i]) return (i << 6) + __builtin_ctzll(w[i]);
        return -1;
    }
    inline void clr(int i) { w[i >> 6] &= ~(1ULL << (i & 63)); }
    inline BSet operator&(const BSet& o) const {
        BSet r;
        for (int i = 0; i < MAXW; ++i) r.w[i] = w[i] & o.w[i];
        return r;
    }
    inline void and_not(const BSet& o) {
        for (int i = 0; i < MAXW; ++i) w[i] &= ~o.w[i];
    }
};

struct Cand { int a, b, s, sidx; };

struct DDSearch {
    vector<Cand> C;
    int n, ns, target;
    vector<BSet> base;
    vector<vector<BSet>> tri;
    vector<uint8_t> tri_ready;
    vector<int> chosen, witness;
    uint64_t nodes = 0;

    DDSearch(const vector<int>& H, const vector<int>& G, const vector<int>& S, int tgt)
        : ns((int)S.size()), target(tgt) {
        map<int, vector<pair<int, int>>> by;
        for (int a : G)
            for (int b : H)
                by[prod_tbl[b * SZ + inv_id[a]]].push_back({a, b});
        for (int si = 0; si < ns; ++si) {
            int s = S[si];
            const auto& v = by[s];
            assert((int)v.size() == P - 1);
            for (auto& pr : v) C.push_back({pr.first, pr.second, s, si});
        }
        n = (int)C.size();
        assert(n <= MAXW * 64);
        base.resize(n);
        tri.resize(n);
        tri_ready.assign(n, 0);
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < i; ++j)
                if (C[i].a != C[j].a && C[i].b != C[j].b && C[i].s != C[j].s) {
                    base[i].set(j);
                    base[j].set(i);
                }
    }

    const vector<BSet>& link(int v) {
        if (tri_ready[v]) return tri[v];
        tri_ready[v] = 1;
        auto& adj = tri[v];
        adj.resize(n);
        vector<Mat> dA(n), dB(n);
        vector<int> active;
        BSet rem = base[v];
        for (int i = rem.first(); i >= 0; i = rem.first()) {
            rem.clr(i);
            dA[i] = mats[sub_tbl[C[i].a * SZ + C[v].a]];
            dB[i] = mats[sub_tbl[C[i].b * SZ + C[v].b]];
            active.push_back(i);
        }
        for (size_t ii = 0; ii < active.size(); ++ii) {
            int j = active[ii];
            for (size_t jj = 0; jj < ii; ++jj) {
                int k = active[jj];
                if (!base[j].test(k)) continue;
                // Literal 4x4 determinant check for triple (v, j, k)!
                if (det4x4(dA[j], dB[j], dA[k], dB[k]) != 0) {
                    adj[j].set(k);
                    adj[k].set(j);
                }
            }
        }
        return adj;
    }

    inline int distinct_slopes(const BSet& P0) const {
        uint64_t mask = 0;
        for (int i = 0; i < ns; ++i) {
            // Check if any lift of slope i is present (p-1 consecutive bits)
            int lo = i * (P - 1);
            for (int r = 0; r < P - 1; ++r) {
                if (P0.test(lo + r)) { mask |= 1ULL << i; break; }
            }
        }
        return __builtin_popcountll(mask);
    }

    bool dfs(BSet P0, const vector<BSet>& A, int need) {
        ++nodes;
        if (need == 0) { witness = chosen; return true; }
        if (distinct_slopes(P0) < need) return false;
        // Branch on greedy independent-set coloring bound (reverse order)
        vector<int> order, col;
        BSet rem = P0;
        int c = 0;
        while (true) {
            int v = rem.first();
            if (v < 0) break;
            ++c;
            BSet avail = rem;
            while (true) {
                int u = avail.first();
                if (u < 0) break;
                order.push_back(u);
                col.push_back(c);
                rem.clr(u);
                avail.clr(u);
                avail.and_not(A[u]);
            }
        }
        for (int l = (int)order.size() - 1; l >= 0; --l) {
            if (col[l] < need) return false;
            int j = order[l];
            if (!P0.test(j)) continue;
            P0.clr(j);
            BSet X = P0 & A[j];
            if (distinct_slopes(X) + 1 < need) continue;
            chosen.push_back(j);
            if (need == 1) { witness = chosen; return true; }
            const auto& L = link(j);
            vector<BSet> nA(n);
            BSet U = X;
            for (int k = U.first(); k >= 0; k = U.first()) {
                U.clr(k);
                nA[k] = A[k] & L[k] & X;
            }
            if (dfs(X, nA, need - 1)) return true;
            chosen.pop_back();
        }
        return false;
    }

    bool solve() {
        for (int v = 0; v < n; v += P - 1) {
            if (ns - C[v].sidx < target) break;
            BSet P0 = base[v];
            for (int j = 0; j < v + P - 1; ++j) P0.clr(j);
            chosen = {v};
            if (dfs(P0, link(v), target - 1)) return true;
        }
        return false;
    }
};

struct CaseItem {
    int h;
    int cap;
    vector<int> slopes;
};

void collect_and_run_dd(const CanonData& D, const vector<set<int>>& types,
                        int target, bool all_marks, bool do_search, const string& label) {
    set<Key> seen;
    vector<CaseItem> items;
    map<Key, int> per_type_new;
    int total_new = 0;
    for (const auto& U : types) {
        auto S = make_andre_spread(U);
        vector<int> first;
        if (all_marks) {
            first.resize(Q + 1);
            for (int i = 0; i <= Q; ++i) first[i] = i;
        } else {
            first = {0, Q};
            for (int m = 1; m < P; ++m)
                for (int f = 1; f < Q; ++f)
                    if (f_norm(f) == m) { first.push_back(f); break; }
        }
        set<vector<int>> uniq_charts;
        int type_new = 0;
        for (int a : first)
            for (int b = 0; b <= Q; ++b) {
                if (a == b) continue;
                auto C = compute_chart(S, a, b);
                if (!uniq_charts.insert(C).second) continue;
                for (int f = 0; f < nfields; ++f)
                    for (int g = 0; g < nfields; ++g) {
                        int k = f * nfields + g;
                        int nc = (int)D.csizes[k].size();
                        int cnt[64] = {};
                        for (int v : C) cnt[D.cids[k][v]]++;
                        for (int z = 0; z < nc; ++z) {
                            if (D.csizes[k][z] <= Q - 1 || cnt[z] < target) continue;
                            int r[16] = {}, s[16] = {}, B[16][16] = {};
                            for (int v : C)
                                if (D.cids[k][v] == z) {
                                    r[D.rids[k][v]]++;
                                    s[D.sids[k][v]]++;
                                    B[D.rids[k][v]][D.sids[k][v]]++;
                                }
                            int u = 0, w = 0;
                            for (int t = 0; t <= P; ++t) { u += min(P - 1, r[t]); w += min(P - 1, s[t]); }
                            int cap = min({u, w, maxflow_cap(B)});
                            if (cap < target) continue;
                            int m = D.creps[k][z];
                            int mi = inv_id[m];
                            // Find h = m^-1 f m, then canon(h, g)
                            int fconj = -1;
                            for (int fi = 0; fi < nfields; ++fi) {
                                // Check first element of fields[f] conjugated by m^-1
                                int probe = -1;
                                for (int x : fields[f]) {
                                    const Mat& mx = mats[x];
                                    if (mx[1] || mx[2] || mx[0] != mx[3]) { probe = x; break; }
                                }
                                int cp = prod_tbl[prod_tbl[mi * SZ + probe] * SZ + m];
                                if (binary_search(fields[fi].begin(), fields[fi].end(), cp)) {
                                    fconj = fi;
                                    break;
                                }
                            }
                            assert(fconj >= 0 && fconj != g);
                            auto [H, T] = D.conj_canon[fconj][g];
                            int L = prod_tbl[T * SZ + mi];
                            int R = inv_id[T];
                            vector<int> sl;
                            sl.reserve(cnt[z]);
                            for (int v : C)
                                if (D.cids[k][v] == z)
                                    sl.push_back(prod_tbl[prod_tbl[L * SZ + v] * SZ + R]);
                            sort(sl.begin(), sl.end());
                            Key key = canon_full(D, H, sl);
                            if (seen.insert(key).second) {
                                ++type_new;
                                ++total_new;
                                items.push_back({H, cap, move(sl)});
                            }
                        }
                    }
            }
        cout << label << " type";
        for (int u : U) cout << " " << u;
        cout << " charts " << uniq_charts.size() << " new_classes " << type_new
             << " total_classes " << total_new << "\n";
    }
    if (do_search) {
        int surv = 0;
        uint64_t total_nodes = 0;
        for (size_t i = 0; i < items.size(); ++i) {
            DDSearch S(fields[items[i].h], fields[0], items[i].slopes, target);
            bool ok = S.solve();
            total_nodes += S.nodes;
            if (ok) {
                ++surv;
                cout << label << " SURVIVOR " << (i + 1) << " H " << items[i].h
                     << " cap " << items[i].cap << " slopes " << items[i].slopes.size();
                for (int idx : S.witness)
                    cout << " (" << S.C[idx].a << "," << S.C[idx].b << "," << S.C[idx].s << ")";
                cout << "\n";
            }
        }
        cout << label << " DD p " << P << " target " << target << " classes " << items.size()
             << " survivors " << surv << " nodes " << total_nodes << "\n";
    }
}

int main(int argc, char** argv) {
    assert(argc >= 2);
    string mode = argv[1];
    if (mode == "s3") {
        init_algebra(5);
        run_third_carrier_check();
        init_algebra(7);
        run_third_carrier_check();
    } else if (mode == "p5") {
        init_algebra(5);
        CanonData D = build_canon();
        vector<set<int>> types = {{}, {1}, {1, 2}, {1, 4}};
        collect_and_run_dd(D, types, 9, false, true, "P5_T9");
        collect_and_run_dd(D, types, 8, false, true, "P5_T8");
    } else if (mode == "p7_3class_dd12") {
        init_algebra(7);
        CanonData D = build_canon();
        vector<set<int>> types = {{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 2, 6}};
        collect_and_run_dd(D, types, 12, false, true, "P7_3CL_T12");
    } else if (mode == "p7_raw_audit") {
        init_algebra(7);
        CanonData D = build_canon();
        vector<set<int>> types = {
            {1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 2, 6},
            {}, {1}, {1, 3}, {1, 2}, {1, 6}
        };
        collect_and_run_dd(D, types, 12, false, false, "P7_NORM1_T12");
        collect_and_run_dd(D, types, 12, true, false, "P7_RAW_T12");
    } else if (mode == "p7_3class_raw_vs_norm1") {
        // Also verify full-normalizer class count equality between norm1 and raw on 3-class types
        init_algebra(7);
        CanonData D = build_canon();
        vector<set<int>> types = {{1, 2, 3}, {1, 2, 4}, {1, 2, 5}, {1, 2, 6}};
        collect_and_run_dd(D, types, 12, false, false, "P7_3CL_NORM1");
        collect_and_run_dd(D, types, 12, true, false, "P7_3CL_RAW");
    } else if (mode == "p7_check_wit11") {
        // Independently verify Dot's target-11 witness slopes embed in a genuine {1,2,3} chart coset.
        init_algebra(7);
        CanonData D = build_canon();
        // Witness from STAERKE5_ANDRE3_DOT.md §3
        vector<array<int, 3>> wit = {
            {344, 190, 190}, {2042, 129, 2217}, {322, 2186, 1996},
            {940, 2247, 1878}, {2386, 958, 1643}, {505, 2388, 1456},
            {1446, 890, 1418}, {688, 2125, 1234}, {758, 344, 1010},
            {161, 1019, 783}, {1628, 534, 705},
        };
        int g_idx = -1, f_idx = -1;
        for (int fi = 0; fi < nfields; ++fi) {
            bool allA = true, allB = true;
            for (auto& w : wit) {
                allA &= binary_search(fields[fi].begin(), fields[fi].end(), w[0]);
                allB &= binary_search(fields[fi].begin(), fields[fi].end(), w[1]);
            }
            if (allA) g_idx = fi;
            if (allB) f_idx = fi;
        }
        assert(g_idx >= 0 && f_idx >= 0 && g_idx != f_idx);
        auto [H, Tw] = D.conj_canon[f_idx][g_idx];
        vector<int> wsl;
        for (auto& w : wit)
            wsl.push_back(prod_tbl[prod_tbl[Tw * SZ + w[2]] * SZ + inv_id[Tw]]);
        sort(wsl.begin(), wsl.end());
        Key wkey = canon_full(D, H, wsl);
        // Check if wkey is a subset of some chart coset of {1,2,3}
        auto S = make_andre_spread({1, 2, 3});
        bool found = false;
        array<int, 5> where{};
        int coset_len = 0;
        for (int a = 0; a <= Q && !found; ++a)
            for (int b = 0; b <= Q && !found; ++b) {
                if (a == b) continue;
                auto C = compute_chart(S, a, b);
                for (int f = 0; f < nfields && !found; ++f)
                    for (int g = 0; g < nfields && !found; ++g) {
                        int k = f * nfields + g;
                        int nc = (int)D.csizes[k].size();
                        int cnt[64] = {};
                        for (int v : C) cnt[D.cids[k][v]]++;
                        for (int z = 0; z < nc && !found; ++z) {
                            if (D.csizes[k][z] <= Q - 1 || cnt[z] < 11) continue;
                            int m = D.creps[k][z], mi = inv_id[m];
                            int probe = -1;
                            for (int x : fields[f]) {
                                const Mat& mx = mats[x];
                                if (mx[1] || mx[2] || mx[0] != mx[3]) { probe = x; break; }
                            }
                            int cp = prod_tbl[prod_tbl[mi * SZ + probe] * SZ + m];
                            int fc = -1;
                            for (int fi = 0; fi < nfields; ++fi)
                                if (binary_search(fields[fi].begin(), fields[fi].end(), cp)) { fc = fi; break; }
                            if (fc < 0 || fc == g) continue;
                            auto [Hc, Tc] = D.conj_canon[fc][g];
                            if (Hc != H) continue;
                            int L = prod_tbl[Tc * SZ + mi], R = inv_id[Tc];
                            vector<int> sl;
                            for (int v : C)
                                if (D.cids[k][v] == z)
                                    sl.push_back(prod_tbl[prod_tbl[L * SZ + v] * SZ + R]);
                            // Check if any aut/action maps wkey into sl's bitmask
                            const auto& idx_of = D.hg_idx.at(Hc);
                            Key mask{};
                            mask[6] = (uint64_t)Hc;
                            for (int v : sl) {
                                int p = idx_of[v];
                                mask[p >> 6] |= 1ULL << (p & 63);
                            }
                            const auto& ev = D.hg_elems.at(Hc);
                            int posI = idx_of[m_enc({1, 0, 0, 1})];
                            const auto& acts = D.acts.at(Hc);
                            vector<int> toI(ev.size(), -1);
                            for (int ai = 0; ai < (int)acts.size(); ++ai)
                                for (int u = 0; u < (int)ev.size(); ++u)
                                    if (acts[ai][u] == posI) toI[u] = ai;
                            vector<int> csl(wsl.size());
                            for (int t : D.aut_elems.at(Hc)) {
                                int ti = inv_id[t];
                                for (size_t j = 0; j < wsl.size(); ++j)
                                    csl[j] = idx_of[prod_tbl[prod_tbl[t * SZ + wsl[j]] * SZ + ti]];
                                // Check whether some (a,b) maps csl into mask
                                for (const auto& perm : acts) {
                                    bool ok = true;
                                    for (int w : csl) {
                                        int p = perm[w];
                                        if (!((mask[p >> 6] >> (p & 63)) & 1)) { ok = false; break; }
                                    }
                                    if (ok) {
                                        found = true;
                                        where = {a, b, f, g, m};
                                        coset_len = cnt[z];
                                        break;
                                    }
                                }
                                if (found) break;
                            }
                        }
                    }
            }
        assert(found);
        cout << "P7_WIT11_EMBEDDED_IN_123 OK axes " << where[0] << " " << where[1]
             << " fields " << where[2] << " " << where[3] << " mid " << where[4]
             << " coset_slopes " << coset_len << "\n";
        (void)wkey;
    } else if (mode == "p7_sample_missing") {
        // Test the 2 missing-orbit cases in {1,3} under full normalizer comparison!
        init_algebra(7);
        CanonData D = build_canon();
        collect_and_run_dd(D, {{1, 3}}, 12, false, false, "P7_13_NORM1");
        collect_and_run_dd(D, {{1, 3}}, 12, true, false, "P7_13_RAW");
    } else {
        cerr << "unknown mode: " << mode << "\n";
        return 1;
    }
    return 0;
}
