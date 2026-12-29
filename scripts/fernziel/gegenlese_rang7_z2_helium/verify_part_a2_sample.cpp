// Independent verifier (stratified sample + 1 full three-pos + 1 full Opus normal optional)
// for Part A §2 (Teil (b)): 63 normals x 177,156 7-spaces through L = <a, b> (orbit 3).
// Author: Helium (Google) - written from scratch without reusing scripts/fernziel/.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;

static constexpr int P = 11;
static constexpr int PRIME_CERT = 251;
static constexpr int NUM_PAIRS = 55;
static constexpr int NUM_ROWS = 330;

using Vec = array<uint8_t, P>;
static array<uint8_t, P> INV11;
static array<int, PRIME_CERT> INV_CERT;
static array<pair<int, int>, NUM_PAIRS> DIFF_PAIRS;
static array<int, 256> ABS11;

static inline int mod11(int x) {
    x %= P;
    return x < 0 ? x + P : x;
}

static void init_tables() {
    INV11[0] = 0;
    for (int a = 1; a < P; ++a)
        for (int b = 1; b < P; ++b)
            if ((a * b) % P == 1) INV11[a] = static_cast<uint8_t>(b);
    INV_CERT[0] = 0;
    for (int a = 1; a < PRIME_CERT; ++a)
        for (int b = 1; b < PRIME_CERT; ++b)
            if ((a * b) % PRIME_CERT == 1) { INV_CERT[a] = b; break; }
    int idx = 0;
    for (int i = 0; i < P; ++i)
        for (int j = i + 1; j < P; ++j)
            DIFF_PAIRS[idx++] = {j, i};
    for (int x = -100; x <= 100; ++x) {
        int r = mod11(x);
        ABS11[x + 128] = min(r, P - r);
    }
}

static inline int center_lift(int x) {
    x %= PRIME_CERT;
    if (x < 0) x += PRIME_CERT;
    return x > PRIME_CERT / 2 ? x - PRIME_CERT : x;
}

static inline uint64_t pack_vec(const Vec& v) {
    uint64_t k = 0;
    for (int i = 0; i < P; ++i) k = (k << 4) | v[i];
    return k;
}

static inline Vec unpack_vec(uint64_t k) {
    Vec v{};
    for (int i = P - 1; i >= 0; --i) { v[i] = static_cast<uint8_t>(k & 0xF); k >>= 4; }
    return v;
}

static inline Vec parse_vec(const string& s) {
    Vec v{};
    for (int i = 0; i < P; ++i) v[i] = static_cast<uint8_t>(s[i] == 'A' ? 10 : (s[i] - '0'));
    return v;
}

static inline string vec_to_str(const Vec& v) {
    string s(P, '0');
    for (int i = 0; i < P; ++i) s[i] = (v[i] < 10) ? char('0' + v[i]) : 'A';
    return s;
}

static inline int dot11(const Vec& a, const Vec& b) {
    int s = 0;
    for (int i = 0; i < P; ++i) s += int(a[i]) * int(b[i]);
    return mod11(s);
}

static inline Vec add11(const Vec& a, const Vec& b) {
    Vec r{};
    for (int i = 0; i < P; ++i) { int s = a[i] + b[i]; r[i] = static_cast<uint8_t>(s >= P ? s - P : s); }
    return r;
}

static inline Vec sub11(const Vec& a, const Vec& b) {
    Vec r{};
    for (int i = 0; i < P; ++i) { int d = a[i] - b[i]; r[i] = static_cast<uint8_t>(d < 0 ? d + P : d); }
    return r;
}

static inline Vec scale11(const Vec& a, int t) {
    Vec r{};
    for (int i = 0; i < P; ++i) r[i] = static_cast<uint8_t>((int(a[i]) * t) % P);
    return r;
}

static inline Vec norm_first(const Vec& v) {
    int d = 0;
    while (v[d] == 0) ++d;
    int s = INV11[v[d]];
    Vec r{};
    for (int i = 0; i < P; ++i) r[i] = static_cast<uint8_t>((int(v[i]) * s) % P);
    return r;
}

struct Col {
    uint64_t kx, ky;
    array<uint8_t, NUM_PAIRS> diff;
};

static inline Col make_col(const Vec& x, const Vec& y) {
    Col c{};
    c.kx = pack_vec(x);
    c.ky = pack_vec(y);
    for (int idx = 0; idx < NUM_PAIRS; ++idx) {
        auto [i, j] = DIFF_PAIRS[idx];
        c.diff[idx] = static_cast<uint8_t>(ABS11[int(x[i]) - int(x[j]) - (int(y[i]) - int(y[j])) + 128]);
    }
    return c;
}

static bool has_singleton_last(const vector<const Col*>& cols) {
    const int n = static_cast<int>(cols.size());
    if (n == 0) return false;
    if (n == 1) return true;
    const Col* last = cols[n - 1];
    for (int idx = 0; idx < NUM_PAIRS; ++idx) {
        uint8_t d = last->diff[idx];
        bool shared = false;
        for (int j = 0; j < n - 1; ++j) {
            if (cols[j]->diff[idx] == d) { shared = true; break; }
        }
        if (!shared) return true;
    }
    return false;
}

// Certified rank increase over Q via F_251 + centered integer lifting check.
static bool cert_last_col_independent(const vector<const Col*>& cols) {
    const int n = static_cast<int>(cols.size());
    if (n == 0) return false;
    if (has_singleton_last(cols)) return true;
    if (n > 220) return false;

    static vector<array<int16_t, NUM_ROWS + 220>> basis;
    basis.resize(n);
    vector<int> piv_k(n, 0);
    vector<int> pivot_at_row(NUM_ROWS, -1);
    vector<int> active_rows;
    active_rows.reserve(NUM_ROWS);
    int rank = 0;

    for (int k = 0; k < n; ++k) {
        auto& u = basis[rank];
        fill_n(u.begin(), NUM_ROWS + k + 1, int16_t(0));
        const Col* ck = cols[k];
        for (int idx = 0; idx < NUM_PAIRS; ++idx) u[6 * idx + ck->diff[idx]] = 1;
        u[NUM_ROWS + k] = 1;

        for (int r : active_rows) {
            int val = u[r];
            if (val == 0) continue;
            int br = pivot_at_row[r];
            const auto& brow = basis[br];
            int factor = PRIME_CERT - val;
            for (int t = 0; t < NUM_ROWS; ++t)
                if (brow[t] != 0) u[t] = static_cast<int16_t>((u[t] + factor * brow[t]) % PRIME_CERT);
            int lim = NUM_ROWS + piv_k[br];
            for (int t = NUM_ROWS; t <= lim; ++t)
                if (brow[t] != 0) u[t] = static_cast<int16_t>((u[t] + factor * brow[t]) % PRIME_CERT);
        }

        int p_row = -1;
        for (int r = 0; r < NUM_ROWS; ++r) {
            if (u[r] != 0) { p_row = r; break; }
        }
        if (p_row != -1) {
            if (k == n - 1) return true;
            int inv = INV_CERT[u[p_row]];
            for (int t = 0; t <= NUM_ROWS + k; ++t)
                if (u[t] != 0) u[t] = static_cast<int16_t>((u[t] * inv) % PRIME_CERT);
            pivot_at_row[p_row] = rank;
            piv_k[rank] = k;
            active_rows.push_back(p_row);
            ++rank;
        } else {
            if (k == n - 1) return false;
            bool lifted = false;
            static int row_sum[NUM_ROWS];
            for (int mult = 1; mult <= 12; ++mult) {
                fill_n(row_sum, NUM_ROWS, 0);
                for (int j = 0; j <= k; ++j) {
                    int coef = center_lift(u[NUM_ROWS + j] * mult);
                    if (coef == 0) continue;
                    const Col* cj = cols[j];
                    for (int idx = 0; idx < NUM_PAIRS; ++idx) row_sum[6 * idx + cj->diff[idx]] += coef;
                }
                bool zero = true;
                for (int r = 0; r < NUM_ROWS; ++r) if (row_sum[r] != 0) { zero = false; break; }
                if (zero) { lifted = true; break; }
            }
            if (!lifted) return false;
        }
    }
    return false;
}

struct PackSet {
    vector<uint64_t> tab;
    size_t mask;
    void build(const vector<Vec>& vs) {
        size_t sz = 1;
        while (sz < vs.size() * 2 + 16) sz <<= 1;
        tab.assign(sz, UINT64_MAX);
        mask = sz - 1;
        for (const auto& v : vs) {
            uint64_t k = pack_vec(v);
            size_t h = (k * 11400714819323198485ULL) & mask;
            while (tab[h] != UINT64_MAX) h = (h + 1) & mask;
            tab[h] = k;
        }
    }
    inline bool contains(uint64_t k) const {
        size_t h = (k * 11400714819323198485ULL) & mask;
        while (tab[h] != UINT64_MAX) {
            if (tab[h] == k) return true;
            h = (h + 1) & mask;
        }
        return false;
    }
};

// Check whether a 7-space contains U_odd(c) for some c in 0..10.
// U_odd(c) subset <h, g>^perp iff BOTH h and g are even around c!
static bool is_even_center(const Vec& h, int c) {
    for (int d = 1; d <= 5; ++d) {
        if (h[(c + d) % P] != h[(c + P - d) % P]) return false;
    }
    return true;
}

// Compute a 6-vector basis for the space of normals g with:
//   g[0] = 0, g[p] = 0 (where h[p] != h[0]), sum(g) = 0, a.g = 0, b.g = 0.
static vector<Vec> basis_for_g(const Vec& h, const Vec& a, const Vec& b) {
    int p = -1;
    for (int i = 1; i < P; ++i) {
        if (h[i] != h[0]) { p = i; break; }
    }
    assert(p != -1);
    // Remaining 9 coordinates: i in {1..10} \ {p}
    vector<int> coords;
    for (int i = 1; i < P; ++i) if (i != p) coords.push_back(i);
    assert(coords.size() == 9);
    // Build 3x9 matrix for sum=0, a.g=0, b.g=0
    int M[3][9];
    for (int j = 0; j < 9; ++j) {
        int c = coords[j];
        M[0][j] = 1;
        M[1][j] = a[c];
        M[2][j] = b[c];
    }
    // RREF
    vector<int> piv_col;
    int r = 0;
    for (int c = 0; c < 9 && r < 3; ++c) {
        int pr = -1;
        for (int i = r; i < 3; ++i) if (M[i][c] != 0) { pr = i; break; }
        if (pr == -1) continue;
        for (int j = 0; j < 9; ++j) swap(M[r][j], M[pr][j]);
        int inv = INV11[M[r][c]];
        for (int j = 0; j < 9; ++j) M[r][j] = (M[r][j] * inv) % P;
        for (int i = 0; i < 3; ++i) {
            if (i != r && M[i][c] != 0) {
                int fac = M[i][c];
                for (int j = 0; j < 9; ++j) M[i][j] = mod11(M[i][j] - fac * M[r][j]);
            }
        }
        piv_col.push_back(c);
        ++r;
    }
    assert(r == 3);
    vector<int> free_col;
    for (int c = 0; c < 9; ++c)
        if (find(piv_col.begin(), piv_col.end(), c) == piv_col.end()) free_col.push_back(c);
    assert(free_col.size() == 6);
    vector<Vec> basis;
    for (int fc : free_col) {
        Vec v{};
        v[coords[fc]] = 1;
        for (int i = 0; i < 3; ++i) v[coords[piv_col[i]]] = static_cast<uint8_t>(mod11(-M[i][fc]));
        assert(dot11(v, a) == 0 && dot11(v, b) == 0);
        int sm = 0;
        for (int x : v) sm += x;
        assert(sm % P == 0);
        assert(v[0] == 0 && v[p] == 0);
        basis.push_back(v);
    }
    return basis;
}

static bool direct_kill_in_U(const Vec& p, const Vec& q, const vector<Vec>& permsU, const PackSet& pset) {
    if (dot11(p, q) == 0) return false;
    vector<Col> cols;
    vector<const Col*> ptrs;
    for (int t = 1; t < P; ++t) {
        Vec qt = scale11(q, t);
        Vec w = add11(p, qt);
        uint64_t akx = pack_vec(p), aky = pack_vec(qt);
        if (akx > aky) swap(akx, aky);
        cols.clear();
        cols.reserve(256);
        bool overflow = false;
        for (const auto& x : permsU) {
            Vec y = sub11(w, x);
            uint64_t kx = pack_vec(x), ky = pack_vec(y);
            if (kx >= ky) continue;
            if (!pset.contains(ky)) continue;
            if (kx == akx && ky == aky) continue;
            cols.push_back(make_col(x, y));
            if (cols.size() > 219) { overflow = true; break; }
        }
        if (overflow) continue;
        cols.push_back(make_col(p, qt));
        ptrs.clear();
        for (const auto& col : cols) ptrs.push_back(&col);
        if (cert_last_col_independent(ptrs)) return true;
    }
    return false;
}

static vector<Vec> NORM01_PERMS;
static void gen_norm01() {
    Vec p{};
    p[0] = 0; p[1] = 1;
    array<uint8_t, 9> rest = {2, 3, 4, 5, 6, 7, 8, 9, 10};
    NORM01_PERMS.reserve(362880);
    do {
        for (int i = 0; i < 9; ++i) p[i + 2] = rest[i];
        NORM01_PERMS.push_back(p);
    } while (next_permutation(rest.begin(), rest.end()));
}

int main(int argc, char** argv) {
    init_tables();
    gen_norm01();

    int per_normal_sample = 500; // 63 * 500 = 31,500 spaces
    if (argc > 1) per_normal_sample = stoi(argv[1]);
    uint64_t seed = 20261229ULL;

    ifstream fin("/tmp/normals63.txt");
    if (!fin) {
        cerr << "Missing /tmp/normals63.txt (run verify_part_a2.py first)\n";
        return 1;
    }
    vector<Vec> normals;
    string line;
    while (fin >> line) {
        if (line.size() == 11) normals.push_back(parse_vec(line));
    }
    assert(normals.size() == 63);

    Vec a{};
    for (int i = 0; i < P; ++i) a[i] = static_cast<uint8_t>(i);
    Vec b = parse_vec("012345687A9");
    assert(dot11(a, b) != 0);

    // Precompute all 177,156 projective coefficient 6-tuples (first nonzero = 1)
    vector<array<uint8_t, 6>> proj6;
    proj6.reserve(177156);
    for (int lead = 0; lead < 6; ++lead) {
        int rem = 5 - lead;
        int total = 1;
        for (int i = 0; i < rem; ++i) total *= P;
        for (int m = 0; m < total; ++m) {
            array<uint8_t, 6> coef = {0, 0, 0, 0, 0, 0};
            coef[lead] = 1;
            int tmp = m;
            for (int j = lead + 1; j < 6; ++j) {
                coef[j] = static_cast<uint8_t>(tmp % P);
                tmp /= P;
            }
            proj6.push_back(coef);
        }
    }
    assert(proj6.size() == 177156);

    static const int T_ORDER[10] = {3, 4, 5, 9, 7, 8, 2, 6, 1, 10};

    mt19937_64 rng(seed);
    int total_tested = 0, total_single = 0, total_rank = 0, total_cond = 0, total_open = 0;
    int total_has_uodd = 0;
    int opus_tested = 0, opus_has_uodd = 0;

    // Sample indices: uniform random without replacement (deterministic seed)
    vector<int> all_idx(177156);
    iota(all_idx.begin(), all_idx.end(), 0);

    for (size_t ni = 0; ni < normals.size(); ++ni) {
        const Vec& h = normals[ni];
        assert(dot11(h, a) == 0 && dot11(h, b) == 0);
        auto gbasis = basis_for_g(h, a, b);

        // Precompute all 0-normalized perms orthogonal to h (group by projective, ~33k)
        vector<Vec> perms_h_proj;
        perms_h_proj.reserve(35000);
        for (const auto& p : NORM01_PERMS) {
            if (dot11(h, p) == 0) perms_h_proj.push_back(p);
        }
        // Build scaled perms_h (~330k)
        vector<Vec> perms_h;
        perms_h.reserve(perms_h_proj.size() * 10);
        for (const auto& p : perms_h_proj)
            for (int al = 1; al < P; ++al) perms_h.push_back(scale11(p, al));

        // Build per-t decompositions of w = a + t*b in h^perp!
        // Note: each decomposition has x + y = w_t, x, y in perms_h, kx < ky, excluding anchor.
        PackSet hset;
        hset.build(perms_h);
        array<Vec, P> wt, bt;
        array<uint64_t, P> akx, aky;
        array<Col, P> anchor_col;
        for (int t = 1; t < P; ++t) {
            bt[t] = scale11(b, t);
            wt[t] = add11(a, bt[t]);
            uint64_t ka = pack_vec(a), kb = pack_vec(bt[t]);
            if (ka <= kb) { akx[t] = ka; aky[t] = kb; }
            else { akx[t] = kb; aky[t] = ka; }
            anchor_col[t] = make_col(a, bt[t]);
        }

        // Group decompositions by g_dot? Even simpler: store vector of cols for each t in h^perp!
        // Wait: in h^perp there are ~5,000 cols per t (1/11 of W? No, 1/11 * 1/11 of 250k ~ 2,000 cols per t)!
        // Filtering 2,000 cols by dot11(g, x) == 0 is INSTANT (~10 microseconds per space)!
        array<vector<pair<Col, Vec>>, P> h_cols;
        for (const auto& x : perms_h) {
            uint64_t kx = pack_vec(x);
            for (int t = 1; t < P; ++t) {
                Vec y = sub11(wt[t], x);
                uint64_t ky = pack_vec(y);
                if (kx >= ky) continue;
                if (!hset.contains(ky)) continue;
                if (kx == akx[t] && ky == aky[t]) continue;
                h_cols[t].push_back({make_col(x, y), x});
            }
        }

        // Pick deterministic sample for this normal
        shuffle(all_idx.begin(), all_idx.end(), rng);
        int take = min(per_normal_sample, static_cast<int>(proj6.size()));
        int n_s = 0, n_r = 0, n_c = 0, n_o = 0, n_uodd = 0;

        for (int si = 0; si < take; ++si) {
            const auto& cf = proj6[all_idx[si]];
            Vec g{};
            for (int j = 0; j < 6; ++j) {
                if (cf[j] == 0) continue;
                for (int c = 0; c < P; ++c) g[c] = static_cast<uint8_t>((g[c] + cf[j] * gbasis[j][c]) % P);
            }
            assert(dot11(g, a) == 0 && dot11(g, b) == 0);
            bool has_uodd = false;
            for (int cc = 0; cc < P; ++cc) {
                if (is_even_center(h, cc) && is_even_center(g, cc)) { has_uodd = true; break; }
            }
            if (has_uodd) { ++n_uodd; if (ni >= 39) ++opus_has_uodd; }
            if (ni >= 39) ++opus_tested;

            int status = 0; // 1=singleton, 2=rank, 3=cond, 0=open
            // 1. Check singleton
            for (int ti = 0; ti < 10 && status == 0; ++ti) {
                int t = T_ORDER[ti];
                vector<const Col*> ptrs;
                for (const auto& [col, x] : h_cols[t]) {
                    if (dot11(g, x) == 0) ptrs.push_back(&col);
                }
                ptrs.push_back(&anchor_col[t]);
                if (has_singleton_last(ptrs)) status = 1;
            }
            // 2. Check certified rank
            if (status == 0) {
                for (int ti = 0; ti < 10 && status == 0; ++ti) {
                    int t = T_ORDER[ti];
                    vector<const Col*> ptrs;
                    for (const auto& [col, x] : h_cols[t]) {
                        if (dot11(g, x) == 0) ptrs.push_back(&col);
                    }
                    if (ptrs.size() > 219) continue;
                    ptrs.push_back(&anchor_col[t]);
                    if (cert_last_col_independent(ptrs)) status = 2;
                }
            }
            // 3. Conditional refinement (no minimality!)
            if (status == 0) {
                vector<Vec> permsU;
                for (const auto& p : perms_h_proj) {
                    if (dot11(g, p) == 0) {
                        for (int al = 1; al < P; ++al) permsU.push_back(scale11(p, al));
                    }
                }
                PackSet pset;
                pset.build(permsU);
                map<pair<uint64_t, uint64_t>, bool> cache;
                auto is_dead = [&](const Vec& p, const Vec& q) -> bool {
                    if (dot11(p, q) == 0) return false;
                    Vec np = norm_first(p), nq = norm_first(q);
                    uint64_t k1 = pack_vec(np), k2 = pack_vec(nq);
                    if (k1 == k2) return false;
                    if (k1 > k2) { swap(k1, k2); swap(np, nq); }
                    auto it = cache.find({k1, k2});
                    if (it != cache.end()) return it->second;
                    bool d = direct_kill_in_U(np, nq, permsU, pset);
                    cache[{k1, k2}] = d;
                    return d;
                };
                for (int ti = 0; ti < 10 && status == 0; ++ti) {
                    int t = T_ORDER[ti];
                    vector<const Col*> filtered;
                    for (const auto& [col, x] : h_cols[t]) {
                        if (dot11(g, x) != 0) continue;
                        Vec y = unpack_vec(col.ky);
                        if (is_dead(a, x) || is_dead(a, y) || is_dead(b, x) || is_dead(b, y) || is_dead(x, y)) continue;
                        filtered.push_back(&col);
                    }
                    filtered.push_back(&anchor_col[t]);
                    if (filtered.size() <= 220 && cert_last_col_independent(filtered)) status = 3;
                }
            }

            if (status == 1) ++n_s;
            else if (status == 2) ++n_r;
            else if (status == 3) ++n_c;
            else {
                ++n_o;
                cerr << "OPEN ni=" << ni << " h=" << vec_to_str(h) << " g=" << vec_to_str(g) << "\n";
            }
        }
        total_tested += take;
        total_single += n_s;
        total_rank += n_r;
        total_cond += n_c;
        total_open += n_o;
        total_has_uodd += n_uodd;
    }

    cout << "SAMPLE per_normal=" << per_normal_sample
         << " seed=" << seed
         << " total=" << total_tested
         << " singleton=" << total_single
         << " rank=" << total_rank
         << " cond=" << total_cond
         << " open=" << total_open
         << " has_uodd=" << total_has_uodd
         << " opus_tested=" << opus_tested
         << " opus_has_uodd=" << opus_has_uodd << "\n";
    return 0;
}
