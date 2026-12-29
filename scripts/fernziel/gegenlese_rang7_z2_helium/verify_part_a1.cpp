// Independent verifier for Part A §1 (50 x 16,226 incidences over O(c))
// and §3 max permutations on a projective line in W over F_11.
// Author: Helium (Google) - written from scratch without reusing scripts/fernziel/.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>

using namespace std;

static constexpr int P = 11;
static constexpr int PRIME_CERT = 251;
static constexpr int NUM_PAIRS = 55; // C(11, 2)
static constexpr int NUM_ROWS = 330; // 55 * 6

using Vec = array<uint8_t, P>;

static array<uint8_t, P> INV11;
static array<pair<int, int>, NUM_PAIRS> DIFF_PAIRS;
static array<int, 256> ABS11;

static inline int mod11(int x) {
    x %= P;
    return x < 0 ? x + P : x;
}

static void init_tables() {
    INV11[0] = 0;
    for (int a = 1; a < P; ++a) {
        for (int b = 1; b < P; ++b) {
            if ((a * b) % P == 1) INV11[a] = static_cast<uint8_t>(b);
        }
    }
    int idx = 0;
    for (int i = 0; i < P; ++i) {
        for (int j = i + 1; j < P; ++j) {
            DIFF_PAIRS[idx++] = {j, i};
        }
    }
    for (int x = -100; x <= 100; ++x) {
        int r = mod11(x);
        ABS11[x + 128] = min(r, P - r);
    }
}

static inline uint64_t pack_vec(const Vec& v) {
    uint64_t k = 0;
    for (int i = 0; i < P; ++i) {
        k = (k << 4) | v[i];
    }
    return k;
}

static inline Vec unpack_vec(uint64_t k) {
    Vec v{};
    for (int i = P - 1; i >= 0; --i) {
        v[i] = static_cast<uint8_t>(k & 0xF);
        k >>= 4;
    }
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
    for (int i = 0; i < P; ++i) {
        int s = a[i] + b[i];
        r[i] = static_cast<uint8_t>(s >= P ? s - P : s);
    }
    return r;
}

static inline Vec sub11(const Vec& a, const Vec& b) {
    Vec r{};
    for (int i = 0; i < P; ++i) {
        int d = a[i] - b[i];
        r[i] = static_cast<uint8_t>(d < 0 ? d + P : d);
    }
    return r;
}

static inline Vec scale11(const Vec& a, int t) {
    Vec r{};
    for (int i = 0; i < P; ++i) r[i] = static_cast<uint8_t>((int(a[i]) * t) % P);
    return r;
}

static inline bool is_perm(const Vec& v) {
    uint16_t mask = 0;
    for (int i = 0; i < P; ++i) {
        uint16_t bit = uint16_t(1u << v[i]);
        if (mask & bit) return false;
        mask |= bit;
    }
    return mask == uint16_t((1u << P) - 1);
}

static inline Vec inv_perm(const Vec& p) {
    Vec inv{};
    for (int i = 0; i < P; ++i) inv[p[i]] = static_cast<uint8_t>(i);
    return inv;
}

static inline Vec norm_perm_01(const Vec& p) {
    int a0 = p[0];
    int s = INV11[mod11(p[1] - a0)];
    Vec r{};
    for (int i = 0; i < P; ++i) r[i] = static_cast<uint8_t>((mod11(p[i] - a0) * s) % P);
    return r;
}

// Compute canonical orbit key (minimum packed 44-bit representation) for a pair
// represented by normalized permutation b (with a = id, b(0)=0, b(1)=1).
static uint64_t canonical_pair_key(const Vec& b) {
    Vec bi = inv_perm(b);
    uint64_t best = UINT64_MAX;
    for (int dir = 0; dir < 2; ++dir) {
        const Vec& g = (dir == 0) ? b : bi;
        for (int m = 1; m < P; ++m) {
            for (int c = 0; c < P; ++c) {
                int gc = g[c];
                int d = mod11(g[(c + m) % P] - gc);
                int invd = INV11[d];
                uint64_t k = 0;
                for (int i = 0; i < P; ++i) {
                    int idx = (c + m * i) % P;
                    int val = (mod11(g[idx] - gc) * invd) % P;
                    k = (k << 4) | uint64_t(val);
                }
                if (k < best) best = k;
            }
        }
    }
    return best;
}

// Normalize arbitrary pair of permutations (x, y) to b = norm_01(y o x^{-1})
static Vec rel_norm_perm(const Vec& x, const Vec& y) {
    Vec xi = inv_perm(x);
    Vec comp{};
    for (int i = 0; i < P; ++i) comp[i] = y[xi[i]];
    return norm_perm_01(comp);
}

static vector<int> centers_of(const Vec& b) {
    vector<int> cs;
    for (int c = 0; c < P; ++c) {
        bool ok = true;
        int bc2 = 2 * b[c];
        for (int d = 1; d <= 5; ++d) {
            int i1 = (c + d) % P;
            int i2 = (c + P - d) % P;
            if ((b[i1] + b[i2] - bc2) % P != 0) {
                ok = false;
                break;
            }
        }
        if (ok) cs.push_back(c);
    }
    return cs;
}

// Bitset-free compact sparse representation of a column of M (55 ones, one per D).
// col[d_idx] in {0..5}, mapped to row 6*d_idx + col[d_idx].
struct Col {
    uint64_t kx, ky; // packed permutation vectors with entry 0 = 0
    uint32_t key;    // fiber key in W/O (0 means both in O)
    array<uint8_t, NUM_PAIRS> diff; // |x(D) - y(D)|_11 in {0..5}
};

static inline Col make_col(const Vec& x, const Vec& y, uint32_t fkey) {
    Col c{};
    c.kx = pack_vec(x);
    c.ky = pack_vec(y);
    c.key = fkey;
    for (int idx = 0; idx < NUM_PAIRS; ++idx) {
        auto [i, j] = DIFF_PAIRS[idx];
        int dx = int(x[i]) - int(x[j]);
        int dy = int(y[i]) - int(y[j]);
        c.diff[idx] = static_cast<uint8_t>(ABS11[dx - dy + 128]);
    }
    return c;
}

// Encode a 4-tuple in F_11^4 into a canonical projective representative in [0, 11^4).
static inline uint32_t proj_key4(int a, int b, int c, int d) {
    int v[4] = {mod11(a), mod11(b), mod11(c), mod11(d)};
    int first = -1;
    for (int i = 0; i < 4; ++i) {
        if (v[i] != 0) {
            first = i;
            break;
        }
    }
    if (first == -1) return 0;
    int inv = INV11[v[first]];
    uint32_t key = 0;
    for (int i = 0; i < 4; ++i) {
        key = key * P + static_cast<uint32_t>((v[i] * inv) % P);
    }
    return key;
}

// For center c, compute the 4 coordinates in W/O(c): x_{c+i} + x_{c-i} - 2*x_c for i=1..4.
static inline array<uint8_t, 4> coord_wo(const Vec& x, int c) {
    array<uint8_t, 4> r{};
    int xc2 = 2 * x[c];
    for (int i = 1; i <= 4; ++i) {
        int a = (c + i) % P;
        int b = (c + P - i) % P;
        r[i - 1] = static_cast<uint8_t>(mod11(x[a] + x[b] - xc2));
    }
    return r;
}

// Modular inverse mod PRIME_CERT
static array<int, PRIME_CERT> INV_CERT;
static void init_inv_cert() {
    INV_CERT[0] = 0;
    for (int a = 1; a < PRIME_CERT; ++a) {
        for (int b = 1; b < PRIME_CERT; ++b) {
            if ((a * b) % PRIME_CERT == 1) {
                INV_CERT[a] = b;
                break;
            }
        }
    }
}

static inline int mod_p(int x) {
    x %= PRIME_CERT;
    return x < 0 ? x + PRIME_CERT : x;
}

static inline int center_lift(int x) {
    x = mod_p(x);
    return x > PRIME_CERT / 2 ? x - PRIME_CERT : x;
}

// Certified rank increase test: checks whether the LAST column in `cols`
// lies outside span_Q(previous columns).
// Uses Gaussian elimination over F_251 with exact integer lifting check for
// every dependent predecessor column.
static bool cert_last_col_independent(const vector<const Col*>& cols) {
    const int n = static_cast<int>(cols.size());
    if (n == 0) return false;
    if (n == 1) return true; // every column has 55 ones, nonzero over Q

    // Fast singleton check for last column
    {
        const Col* last = cols[n - 1];
        for (int idx = 0; idx < NUM_PAIRS; ++idx) {
            uint8_t d = last->diff[idx];
            bool shared = false;
            for (int j = 0; j < n - 1; ++j) {
                if (cols[j]->diff[idx] == d) {
                    shared = true;
                    break;
                }
            }
            if (!shared) return true;
        }
    }

    if (n > 220) return false;

    static vector<array<int16_t, NUM_ROWS + 220>> basis; // mod 251
    int rank = 0;
    basis.resize(n);
    vector<int> piv_k(n, 0);

    vector<int> pivot_at_row(NUM_ROWS, -1);
    vector<int> active_rows;
    active_rows.reserve(NUM_ROWS);

    for (int k = 0; k < n; ++k) {
        auto& u = basis[rank];
        fill_n(u.begin(), NUM_ROWS + k + 1, int16_t(0));
        const Col* ck = cols[k];
        for (int idx = 0; idx < NUM_PAIRS; ++idx) {
            u[6 * idx + ck->diff[idx]] = 1;
        }
        u[NUM_ROWS + k] = 1;

        for (int r : active_rows) {
            int val = u[r];
            if (val == 0) continue;
            int br = pivot_at_row[r];
            const auto& brow = basis[br];
            int factor = PRIME_CERT - val;
            for (int t = 0; t < NUM_ROWS; ++t) {
                if (brow[t] != 0) u[t] = static_cast<int16_t>((u[t] + factor * brow[t]) % PRIME_CERT);
            }
            int lim = NUM_ROWS + piv_k[br];
            for (int t = NUM_ROWS; t <= lim; ++t) {
                if (brow[t] != 0) u[t] = static_cast<int16_t>((u[t] + factor * brow[t]) % PRIME_CERT);
            }
        }

        int p_row = -1;
        for (int r = 0; r < NUM_ROWS; ++r) {
            if (u[r] != 0) {
                p_row = r;
                break;
            }
        }

        if (p_row != -1) {
            if (k == n - 1) return true; // new pivot for last column!
            int inv = INV_CERT[u[p_row]];
            for (int t = 0; t <= NUM_ROWS + k; ++t) {
                if (u[t] != 0) u[t] = static_cast<int16_t>((u[t] * inv) % PRIME_CERT);
            }
            pivot_at_row[p_row] = rank;
            piv_k[rank] = k;
            active_rows.push_back(p_row);
            ++rank;
        } else {
            if (k == n - 1) return false; // dependent mod 251 -> cannot prove independence
            // Verify exact integer dependency for predecessor column k!
            bool lifted = false;
            static int row_sum[NUM_ROWS];
            for (int mult = 1; mult <= 12; ++mult) {
                fill_n(row_sum, NUM_ROWS, 0);
                for (int j = 0; j <= k; ++j) {
                    int coef = center_lift(u[NUM_ROWS + j] * mult);
                    if (coef == 0) continue;
                    const Col* cj = cols[j];
                    for (int idx = 0; idx < NUM_PAIRS; ++idx) {
                        row_sum[6 * idx + cj->diff[idx]] += coef;
                    }
                }
                bool zero = true;
                for (int r = 0; r < NUM_ROWS; ++r) {
                    if (row_sum[r] != 0) {
                        zero = false;
                        break;
                    }
                }
                if (zero) {
                    lifted = true;
                    break;
                }
            }
            if (!lifted) return false; // conservative: do not claim exclusion
        }
    }
    return false;
}

// Fast exact mod-251 rank check for orbit sums (full column rank mod 251 => over Q and C).
// Here each vector is M_P + M_{sP} (or 2 M_P for fixed points).
static bool full_col_rank_mod251(const vector<array<uint8_t, NUM_PAIRS>>& vecs,
                                 const vector<array<uint8_t, NUM_PAIRS>>& vecs_flip,
                                 const vector<bool>& is_fixed) {
    const int n = static_cast<int>(vecs.size());
    if (n > NUM_ROWS) return false;
    vector<int> pivot_at(NUM_ROWS, -1);
    vector<int> active;
    vector<array<uint8_t, NUM_ROWS>> basis(n);

    for (int k = 0; k < n; ++k) {
        auto& u = basis[k];
        u.fill(0);
        for (int idx = 0; idx < NUM_PAIRS; ++idx) {
            int r1 = 6 * idx + vecs[k][idx];
            if (is_fixed[k]) {
                u[r1] = static_cast<uint8_t>((u[r1] + 2) % PRIME_CERT);
            } else {
                int r2 = 6 * idx + vecs_flip[k][idx];
                u[r1] = static_cast<uint8_t>((u[r1] + 1) % PRIME_CERT);
                u[r2] = static_cast<uint8_t>((u[r2] + 1) % PRIME_CERT);
            }
        }
        for (int r : active) {
            uint8_t val = u[r];
            if (val == 0) continue;
            const auto& brow = basis[pivot_at[r]];
            int factor = PRIME_CERT - val;
            for (int t = 0; t < NUM_ROWS; ++t) {
                if (brow[t] != 0) u[t] = static_cast<uint8_t>((u[t] + factor * brow[t]) % PRIME_CERT);
            }
        }
        int pr = -1;
        for (int r = 0; r < NUM_ROWS; ++r) {
            if (u[r] != 0) {
                pr = r;
                break;
            }
        }
        if (pr == -1) return false;
        int inv = INV_CERT[u[pr]];
        for (int t = 0; t < NUM_ROWS; ++t) {
            if (u[t] != 0) u[t] = static_cast<uint8_t>((u[t] * inv) % PRIME_CERT);
        }
        pivot_at[pr] = k;
        active.push_back(pr);
    }
    return true;
}

// Fast mod-2 filter (necessary condition only; wait, full column rank mod 2 also implies over Q?
// Wait: here we only want to know if last column is independent! If it is independent mod 2,
// it IS independent over Q? NO! Only if PREVIOUS columns had same rank mod 2 as over Q —
// so just use cert_last_col_independent which is 100% sound!).

// Helper: test if a single pair (p, q) of nonzero permutations in W is directly ruled out
// inside a 7-space U represented by the set of allowed fiber keys `fkey_set` (sorted vector/hash)
// WITHOUT any orbit minimality filtering!
// Note: we can pass a precomputed map from (target_vec) -> not needed for small tests.
static vector<Vec> ALL_PERMS;       // all 10! = 3,628,800? No, 0-normalized: 9!? Wait: entry 0 = 0 is 10! = 3,628,800!
static vector<Vec> NORM01_PERMS;    // 9! = 362,880 perms with v[0]=0, v[1]=1
static unordered_map<uint64_t, int> PAIR_ORBIT_MAP; // canonical_key -> orbit_id
static vector<uint64_t> ORBIT_CANON;

static void generate_all_0_perms() {
    // Wait: permutations with entry 0 = 0 have size 10! = 3,628,800.
    // We don't need to store all 10! at once if we only iterate per orbit!
    // Even better: for fixed w = a + t*b, since x + y = w and x, y are permutations with entry 0 = 0,
    // wait: a(0) = 0, b(0) = 0 => w(0) = 0.
    // Storing 10! Vecs is only 40 MB! And indexing by key takes a second.
    // Actually generating all 362,880 norm_01 perms is instant and takes 4 MB.
    // Let's generate ALL 3,628,800 0-perms? Wait: for a fixed orbit's b, we can just iterate
    // over all 10! perms once? No, 10! * 50 is 181M, fine, OR store all 3,628,800 perms in a flat array
    // and check for each (x, t) whether y = w - x is a perm!
    // Checking y = w - x is a perm takes ~10 ns -> 3.6M * 10 = 36M per orbit -> 50 orbits = 1.8B checks ~ 5 sec!
    // Even better: store a bitset/byte array or hash? No, check is_perm directly on y = w - x!
    // First generate all 362,880 perms with p[0]=0, p[1]=1 for orbit classification & §3 line check.
    Vec p{};
    p[0] = 0;
    p[1] = 1;
    array<uint8_t, 9> rest = {2, 3, 4, 5, 6, 7, 8, 9, 10};
    NORM01_PERMS.reserve(362880);
    do {
        for (int i = 0; i < 9; ++i) p[i + 2] = rest[i];
        NORM01_PERMS.push_back(p);
    } while (next_permutation(rest.begin(), rest.end()));
}

// Compute exact orbit ID of pair (x, y) using sorted canonical keys (matches lex order).
static vector<int> NORM_PERM_ORBIT; // not needed globally
static unordered_map<uint64_t, uint64_t> CANON_CACHE;

struct OrbitInfo {
    int id;
    Vec b;
    bool orthogonal;
    vector<int> centers;
};

static vector<OrbitInfo> build_orbits() {
    vector<uint64_t> keys;
    keys.reserve(NORM01_PERMS.size());
    set<uint64_t> seen;
    for (const auto& b : NORM01_PERMS) {
        uint64_t k = canonical_pair_key(b);
        if (seen.insert(k).second) keys.push_back(k);
    }
    sort(keys.begin(), keys.end());
    ORBIT_CANON = keys;
    for (size_t i = 0; i < keys.size(); ++i) PAIR_ORBIT_MAP[keys[i]] = static_cast<int>(i);

    Vec a{};
    for (int i = 0; i < P; ++i) a[i] = static_cast<uint8_t>(i);

    vector<OrbitInfo> infos;
    infos.reserve(keys.size());
    for (size_t i = 0; i < keys.size(); ++i) {
        Vec b = unpack_vec(keys[i]);
        bool orth = (dot11(a, b) == 0);
        auto cs = centers_of(b);
        infos.push_back({static_cast<int>(i), b, orth, cs});
    }
    return infos;
}

static int pair_orbit_id(const Vec& x, const Vec& y) {
    Vec rel = rel_norm_perm(x, y);
    uint64_t k = canonical_pair_key(rel);
    return PAIR_ORBIT_MAP.at(k);
}

// Fast lookup table for orbit ID of any 01-normalized perm? 362880 * 4 bytes = 1.4 MB!
// Wait: we can index by Lehmer code, or just compute on the fly since only key-0 pairs call it!

// Enumerate all 16,226 2-dimensional subspaces of F_11^4 (represented as 2x4 RREF matrices).
struct Line2 {
    array<array<uint8_t, 4>, 2> rows;
    array<uint32_t, 13> keys; // 0 (for O) + 12 projective points u + t*v, v
};

static vector<Line2> build_all_lines() {
    vector<Line2> lines;
    lines.reserve(16226);
    for (int i = 0; i < 4; ++i) {
        for (int j = i + 1; j < 4; ++j) {
            // Free positions in row 0: columns > i and != j
            // Free positions in row 1: columns > j
            vector<int> free0, free1;
            for (int c = i + 1; c < 4; ++c) if (c != j) free0.push_back(c);
            for (int c = j + 1; c < 4; ++c) free1.push_back(c);
            int nf0 = static_cast<int>(free0.size());
            int nf1 = static_cast<int>(free1.size());
            int total0 = 1;
            for (int t = 0; t < nf0; ++t) total0 *= P;
            int total1 = 1;
            for (int t = 0; t < nf1; ++t) total1 *= P;
            for (int m0 = 0; m0 < total0; ++m0) {
                array<uint8_t, 4> u = {0, 0, 0, 0};
                u[i] = 1;
                int tmp = m0;
                for (int f : free0) { u[f] = static_cast<uint8_t>(tmp % P); tmp /= P; }
                for (int m1 = 0; m1 < total1; ++m1) {
                    array<uint8_t, 4> v = {0, 0, 0, 0};
                    v[j] = 1;
                    tmp = m1;
                    for (int f : free1) { v[f] = static_cast<uint8_t>(tmp % P); tmp /= P; }
                    Line2 L{};
                    L.rows[0] = u;
                    L.rows[1] = v;
                    L.keys[0] = 0;
                    for (int t = 0; t < P; ++t) {
                        L.keys[1 + t] = proj_key4(u[0] + t * v[0], u[1] + t * v[1],
                                                  u[2] + t * v[2], u[3] + t * v[3]);
                    }
                    L.keys[12] = proj_key4(v[0], v[1], v[2], v[3]);
                    lines.push_back(L);
                }
            }
        }
    }
    return lines;
}

// Fast lookup: map 0..11^4-1 key to index in 0..1464? Even simpler: array of size 14641 (11^4).
static constexpr int KEYSPACE = 11 * 11 * 11 * 11; // 14641

// Collect all unordered decompositions {x, y} of w with x, y perms, x[0]=y[0]=0,
// grouped by fiber key in W/O(c). Notice we iterate x over all 10! perms?
// Wait: we can map w - x using a 10! perm list, or do recursive backtracking?
// Actually, iterating over all 10! perms ONCE per orbit takes:
// Since for any fixed w, x[0] = 0, x[1..10] is a perm of 1..10.
// Wait: storing all 10! / 10? No, for a given w and t, only ~10! / 11^1?
// Actually ~10!/11 ~ 330k perms have y = w - x also a perm? No, ~10! * 10!/11^10 = 507k!
// Let's check: how many decompositions does w = a + t*b have in ALL of W?
// Around 10^4 to 10^5 unordered pairs! Wait, in a 5-dim O there are only 384 perms;
// in W (dim 9) there are 362,880 projective perms = 3,628,800 scaled perms!
// So for fixed w, # of (x, y) with x + y = w is around 3.6M * (10!/11^10) ~ 508,000 ordered = ~254,000 unordered!
// Better: generate ALL 3,628,800 0-perms ONCE into memory (40 MB)? Wait: checking all 10! for 10 targets * 50 orbits = 1.8B checks.
// With a bitmask is_perm check, 1.8B checks takes ~15 seconds in C++ -O3!
// Wait: even faster! Build a vector of all 3,628,800 0-perms once, or use simple DFS on the 10 positions!
// Actually for a fixed w, we can ALSO use orbit symmetry? No, keep it dead simple and fast:
// For each orbit, loop ONCE over the 10! perms x, and inside that loop test all t = 1..10!
// That way we touch x only 3.6M times per orbit, not 36M times!
// And even faster: x = alpha * p where p has p[0]=0, p[1]=1 and alpha in 1..10!
// For fixed x, w = a + t*b has y = a + t*b - x!
// Wait: for each p (only 362,880!), we still have 10 alphas -> 3.6M x's.
// With -O3, checking `y = (w - x)` for all 10 values of t in a tight loop for 3.6M x's
// uses L1 cache only and runs in ~0.15s per orbit -> 7.5s total for all 50 orbits!
// Let's also verify: can we avoid checking y twice? Keep `kx < ky`!

// For `refine` (conditional exclusion inside a specific 7-space U):
// We want to know if a nonorthogonal pair (p, q) in U is directly ruled out by Mz = 0 in U.
// We pre-generate all permutations of U (for a 7-space over O(c), dim U = 7 => around 3,000 to 6,000 projective perms,
// i.e. 30,000 to 60,000 scaled perms with entry 0 = 0!).
// Wait: even simpler, store all 3,628,800 0-perms grouped by `proj_key4(coord_wo(x, c))`!
// For a given center c (there are only 10 possible centers? Wait: for each orbit, its center c in 1..10),
// wait: ALL 50 orbits only use centers c in {1..10}! For a given c, grouping the 3,628,800 0-perms
// by key in [0, 14641) gives ~2,500 perms per fiber!
// Then for ANY 7-space U (13 keys), all 0-perms in U are just the union of those 13 fibers (~35,000 perms)!
// And to test whether (p, q) is ruled out by Mz = 0 at target w = p + t*q in U:
// just put those ~35,000 perms in a tiny hash set (or open-addressing table) and probe `w - x`!
// That takes < 0.2 milliseconds per target!
// Total for the 153 conditional cases (135 in orbit 1 + 18 in orbit 3): < 1 second!

static vector<vector<uint64_t>> PERMS_BY_KEY[P]; // only built for needed centers

static void ensure_center_perms(int c) {
    if (!PERMS_BY_KEY[c].empty()) return;
    PERMS_BY_KEY[c].resize(KEYSPACE);
    // Iterate all 0-perms via 9! normalized * 10 scalars
    for (const auto& p : NORM01_PERMS) {
        for (int alpha = 1; alpha < P; ++alpha) {
            Vec x = scale11(p, alpha);
            auto co = coord_wo(x, c);
            uint32_t k = proj_key4(co[0], co[1], co[2], co[3]);
            PERMS_BY_KEY[c][k].push_back(pack_vec(x));
        }
    }
}

// Compute all 0-perms in a line U over O(c)
static vector<Vec> perms_in_line(const Line2& L, int c) {
    ensure_center_perms(c);
    vector<Vec> out;
    out.reserve(40000);
    for (uint32_t k : L.keys) {
        for (uint64_t pk : PERMS_BY_KEY[c][k]) {
            out.push_back(unpack_vec(pk));
        }
    }
    return out;
}

// Build fast open-addressing hash set for packed 44-bit keys (up to 80,000 elements)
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

// Direct exclusion test for a nonorthogonal pair (p, q) in U (NO minimality filtering!).
static bool direct_kill_in_U(const Vec& p, const Vec& q, const vector<Vec>& permsU, const PackSet& pset) {
    if (dot11(p, q) == 0) return false;
    vector<Col> cols;
    vector<const Col*> ptrs;
    cols.reserve(256);
    ptrs.reserve(256);
    // Try a few values of t; check singleton first before full certified rank
    static const int T_ORD[10] = {3, 4, 5, 9, 7, 8, 2, 6, 1, 10};
    for (int ti = 0; ti < 10; ++ti) {
        int t = T_ORD[ti];
        Vec qt = scale11(q, t);
        Vec w = add11(p, qt);
        uint64_t akx = pack_vec(p), aky = pack_vec(qt);
        if (akx > aky) swap(akx, aky);
        Col ac = make_col(p, qt, 0);

        uint8_t hit[NUM_PAIRS];
        fill_n(hit, NUM_PAIRS, uint8_t(0));
        int hits = 0;

        cols.clear();
        bool overflow = false;
        for (const auto& x : permsU) {
            Vec y = sub11(w, x);
            uint64_t kx = pack_vec(x), ky = pack_vec(y);
            if (kx >= ky) continue;
            if (!pset.contains(ky)) continue;
            if (kx == akx && ky == aky) continue;
            Col col = make_col(x, y, 0);
            for (int idx = 0; idx < NUM_PAIRS; ++idx) {
                if (!hit[idx] && col.diff[idx] == ac.diff[idx]) {
                    hit[idx] = 1;
                    ++hits;
                }
            }
            if (cols.size() < 219) {
                cols.push_back(col);
            } else {
                overflow = true;
                if (hits == NUM_PAIRS) break; // cannot win by singleton or rank (>219)
            }
        }
        if (hits < NUM_PAIRS) return true; // exact singleton!
        if (overflow) continue;
        cols.push_back(ac);
        ptrs.clear();
        for (const auto& col : cols) ptrs.push_back(&col);
        if (cert_last_col_independent(ptrs)) return true;
    }
    return false;
}

// Compute maximum number of permutation directions on any projective line <a, b> in W.
static void check_max_perms_on_line() {
    Vec a{};
    for (int i = 0; i < P; ++i) a[i] = static_cast<uint8_t>(i);
    int max_cnt = 0;
    Vec best_b{};
    map<int, int> hist;
    for (const auto& b : NORM01_PERMS) {
        if (b == a) continue;
        int cnt = 2; // a and b
        for (int t = 1; t < P; ++t) {
            uint16_t mask = 0;
            bool ok = true;
            for (int i = 0; i < P; ++i) {
                int v = (a[i] + t * b[i]) % P;
                uint16_t bit = uint16_t(1u << v);
                if (mask & bit) { ok = false; break; }
                mask |= bit;
            }
            if (ok) ++cnt;
        }
        hist[cnt]++;
        if (cnt > max_cnt) {
            max_cnt = cnt;
            best_b = b;
        }
    }
    cout << "LINE_MAX_PERMS " << max_cnt << " example=" << vec_to_str(best_b) << " hist=";
    bool first = true;
    for (auto [k, v] : hist) {
        if (!first) cout << ",";
        cout << k << ":" << v;
        first = false;
    }
    cout << "\n";
}

static bool vec_eq_ignore_scale(const Vec& x, const Vec& y) {
    // Both have entry 0 = 0 and are nonzero perms
    int d = 0;
    while (x[d] == 0) ++d;
    int s = (int(y[d]) * INV11[x[d]]) % P;
    if (s == 0) return false;
    for (int i = 0; i < P; ++i) {
        if ((int(x[i]) * s) % P != y[i]) return false;
    }
    return true;
}

int main(int argc, char** argv) {
    init_tables();
    init_inv_cert();
    generate_all_0_perms();

    bool only_orbit_check = (argc > 1 && string(argv[1]) == "--orbits-only");
    bool single_orbit = (argc > 2 && string(argv[1]) == "--orbit");
    int target_orbit = single_orbit ? stoi(argv[2]) : -1;

    if (!single_orbit) {
        check_max_perms_on_line();
    }

    auto orbits = build_orbits();
    int n_orth = 0, n_nonorth = 0, n_nonorth_center = 0, n_orth_center = 0;
    int n_nonorth_multi_center = 0;
    vector<OrbitInfo> target_orbits;
    for (const auto& oi : orbits) {
        if (oi.id == 0) continue; // a == b (not distinct)
        if (oi.orthogonal) {
            ++n_orth;
            if (!oi.centers.empty()) ++n_orth_center;
        } else {
            ++n_nonorth;
            if (!oi.centers.empty()) {
                ++n_nonorth_center;
                if (oi.centers.size() > 1) ++n_nonorth_multi_center;
                target_orbits.push_back(oi);
            }
        }
    }

    if (!single_orbit) {
        cout << "ORBITS distinct=" << (orbits.size() - 1)
             << " orth=" << n_orth << " nonorth=" << n_nonorth
             << " orth_with_center=" << n_orth_center
             << " nonorth_with_center=" << n_nonorth_center
             << " nonorth_multi_center=" << n_nonorth_multi_center << "\n";
    }
    if (only_orbit_check) return 0;

    auto lines = build_all_lines();
    if (!single_orbit) {
        cout << "LINES_OVER_O " << lines.size() << "\n";
        cout << "orbit b center direct swap conditional open\n";
    }

    Vec a{};
    for (int i = 0; i < P; ++i) a[i] = static_cast<uint8_t>(i);

    // Precompute index of key -> lines containing that key? Even simpler:
    // for each orbit, build tables for each t = 1..10 grouped by fiber key (size 14641).
    // Note: use only key-0 fast prefilter first!
    for (const auto& oi : target_orbits) {
        if (single_orbit && oi.id != target_orbit) continue;
        const int c = oi.centers[0];
        ensure_center_perms(c);

        // Precompute anchor columns and targets w_t = a + t*b
        array<Vec, P> wt, bt;
        array<uint64_t, P> akx, aky;
        array<Col, P> anchor_col;
        for (int t = 1; t < P; ++t) {
            bt[t] = scale11(oi.b, t);
            wt[t] = add11(a, bt[t]);
            uint64_t ka = pack_vec(a), kb = pack_vec(bt[t]);
            if (ka <= kb) { akx[t] = ka; aky[t] = kb; }
            else { akx[t] = kb; aky[t] = ka; }
            anchor_col[t] = make_col(a, bt[t], 0);
        }

        // Build per-t tables indexed by fiber key k in [0, KEYSPACE)
        // Wait: to keep memory tiny (~50 MB), build all 10 tables for this orbit!
        // Each fiber k in [0, KEYSPACE) holds only the cols in that fiber.
        // Wait: in key 0 (O(c)), we apply minimality filter (drop if any pair among {a,b,x,y}
        // is nonorthogonal with orbit < oi.id).
        array<vector<vector<Col>>, P> tab;
        for (int t = 1; t < P; ++t) tab[t].resize(KEYSPACE);

        // Iterate over all nonzero fiber keys using PERMS_BY_KEY[c][k]!
        // Since x + y = w_t and w_t in O(c), x and y MUST lie in the SAME fiber key k!
        // THAT'S A HUGE SPEEDUP: we don't probe all 10! against all 10! — we only probe
        // each fiber k against itself (about 2500 perms per fiber, hash table size 4096)!
        PackSet fset;
        for (int k = 0; k < KEYSPACE; ++k) {
            const auto& pks = PERMS_BY_KEY[c][k];
            if (pks.empty()) continue;
            vector<Vec> fvs;
            fvs.reserve(pks.size());
            for (uint64_t pk : pks) fvs.push_back(unpack_vec(pk));
            fset.build(fvs);

            for (size_t xi = 0; xi < fvs.size(); ++xi) {
                const Vec& x = fvs[xi];
                uint64_t kx = pks[xi];
                for (int t = 1; t < P; ++t) {
                    Vec y = sub11(wt[t], x);
                    uint64_t ky = pack_vec(y);
                    if (kx >= ky) continue;
                    if (!fset.contains(ky)) continue;
                    if (kx == akx[t] && ky == aky[t]) continue; // anchor stored separately

                    // Minimality filter ONLY for key == 0 (inside O(c))
                    if (k == 0 && oi.id > 3) {
                        bool drop = false;
                        // Check pairs (a,x), (a,y), (b,x), (b,y), (x,y)
                        const Vec* vs[4] = {&a, &oi.b, &x, &y};
                        for (int u = 0; u < 4 && !drop; ++u) {
                            for (int v = u + 1; v < 4 && !drop; ++v) {
                                if (u == 0 && v == 1) continue;
                                if (dot11(*vs[u], *vs[v]) == 0) continue;
                                if (vec_eq_ignore_scale(*vs[u], *vs[v])) continue;
                                if (pair_orbit_id(*vs[u], *vs[v]) < oi.id) drop = true;
                            }
                        }
                        if (drop) continue;
                    }
                    tab[t][k].push_back(make_col(x, y, static_cast<uint32_t>(k)));
                }
            }
        }

        // Order targets t to try (put t=3,4,5,9,7,8,2,6,1,10 or natural 1..10)
        // Put t=10 last or anywhere; we check all t in 1..10!
        static const int T_ORDER[10] = {3, 4, 5, 9, 7, 8, 2, 6, 1, 10};

        // Pre-test key-0-only feasibility: if for some t the anchor is already outside
        // the span of key-0 cols, we can skip? No, adding fibers only makes it harder!
        // Conversely, if anchor IS in the span of key-0 cols for a given t, it is ALSO
        // in the span of all cols in ANY line U containing O(c), so skip that t!
        array<bool, P> t_feasible;
        for (int t = 1; t < P; ++t) {
            vector<const Col*> c0;
            c0.reserve(tab[t][0].size() + 1);
            for (const auto& col : tab[t][0]) c0.push_back(&col);
            c0.push_back(&anchor_col[t]);
            // Note: we use cert_last_col_independent only to skip? Wait:
            // to safely skip, we'd need to prove dependency over Q! Instead, mod 251
            // dependence is only heuristic, wait: if it's dependent over Z/Q then it's dependent mod 251.
            // If it's independent mod 251 AND lifts, it's independent over Q -> so we CAN'T skip!
            // Actually just check mod 251 rank: if last col adds NO pivot mod 251, then IF all
            // predecessor cols lifted, it IS dependent over Q. Even safer: don't skip at all unless
            // we have a full integer lift, or simply don't skip! Let's just run all t_order!
            t_feasible[t] = true;
            (void)c0;
        }

        int n_direct = 0, n_swap = 0, n_cond = 0, n_open = 0;

        for (size_t li = 0; li < lines.size(); ++li) {
            const auto& L = lines[li];
            bool killed = false;

            // Quick singleton check across all t first (super fast!)
            for (int ti = 0; ti < 10 && !killed; ++ti) {
                int t = T_ORDER[ti];
                const auto& ac = anchor_col[t];
                uint8_t used[NUM_PAIRS][6];
                // Only check rows where anchor has 1
                for (int idx = 0; idx < NUM_PAIRS; ++idx) used[idx][ac.diff[idx]] = 0;
                for (int m = 0; m < 13; ++m) {
                    const auto& bucket = tab[t][L.keys[m]];
                    for (const auto& col : bucket) {
                        for (int idx = 0; idx < NUM_PAIRS; ++idx) {
                            if (col.diff[idx] == ac.diff[idx]) used[idx][ac.diff[idx]] = 1;
                        }
                    }
                }
                for (int idx = 0; idx < NUM_PAIRS; ++idx) {
                    if (used[idx][ac.diff[idx]] == 0) {
                        killed = true;
                        break;
                    }
                }
            }
            if (killed) {
                ++n_direct;
                continue;
            }

            // Full certified rank test across all t (skip t where #cols > 219)
            vector<const Col*> cols;
            for (int ti = 0; ti < 10 && !killed; ++ti) {
                int t = T_ORDER[ti];
                cols.clear();
                bool overflow = false;
                for (int m = 0; m < 13; ++m) {
                    const auto& bucket = tab[t][L.keys[m]];
                    if (cols.size() + bucket.size() > 219) {
                        overflow = true;
                        break;
                    }
                    for (const auto& col : bucket) cols.push_back(&col);
                }
                if (overflow) continue;
                cols.push_back(&anchor_col[t]);
                if (cert_last_col_independent(cols)) killed = true;
            }
            if (killed) {
                ++n_direct;
                continue;
            }

            // For orbit 1 (center 4): try transposition s = (9 10) at t = 1!
            if (oi.id == 1) {
                // Verify s(a) = b and s(b) = a (so s(a+b) = a+b, {a,b} is fixed)
                // Build orbit sums for t = 1
                vector<const Col*> all_t1;
                for (int m = 0; m < 13; ++m) {
                    for (const auto& col : tab[1][L.keys[m]]) all_t1.push_back(&col);
                }
                all_t1.push_back(&anchor_col[1]);

                // Map each column to its s-flipped pair
                // s swaps indices 9 and 10
                auto flip910 = [](const Vec& v) -> Vec {
                    Vec r = v;
                    swap(r[9], r[10]);
                    return r;
                };
                unordered_map<uint64_t, int> col_idx; // key = min(kx, ky) -> wait, use (kx, ky)
                // Since kx < ky uniquely identifies a pair, pack into pair or check linearly (~100 cols)
                vector<array<uint8_t, NUM_PAIRS>> v1, v2;
                vector<bool> is_fix;
                vector<bool> seen_c(all_t1.size(), false);
                bool swap_ok = true;
                for (size_t i = 0; i < all_t1.size(); ++i) {
                    if (seen_c[i]) continue;
                    Vec x = unpack_vec(all_t1[i]->kx);
                    Vec y = unpack_vec(all_t1[i]->ky);
                    Vec sx = flip910(x), sy = flip910(y);
                    uint64_t skx = pack_vec(sx), sky = pack_vec(sy);
                    if (skx > sky) swap(skx, sky);
                    if (skx == all_t1[i]->kx && sky == all_t1[i]->ky) {
                        seen_c[i] = true;
                        v1.push_back(all_t1[i]->diff);
                        v2.push_back(all_t1[i]->diff);
                        is_fix.push_back(true);
                    } else {
                        int match = -1;
                        for (size_t j = i + 1; j < all_t1.size(); ++j) {
                            if (all_t1[j]->kx == skx && all_t1[j]->ky == sky) {
                                match = static_cast<int>(j);
                                break;
                            }
                        }
                        if (match == -1) {
                            // Unmatched column means s didn't preserve the filtered set -> invalid!
                            swap_ok = false;
                            break;
                        }
                        seen_c[i] = seen_c[match] = true;
                        v1.push_back(all_t1[i]->diff);
                        v2.push_back(all_t1[match]->diff);
                        is_fix.push_back(false);
                    }
                }
                if (swap_ok && full_col_rank_mod251(v1, v2, is_fix)) {
                    ++n_swap;
                    continue;
                }
            }

            // Conditional refinement: assume a, b are active; delete any column {x, y}
            // where one of {a,x}, {a,y}, {b,x}, {b,y}, {x,y} is directly forbidden in U!
            auto permsU = perms_in_line(L, c);
            PackSet pset;
            pset.build(permsU);
            map<pair<uint64_t, uint64_t>, bool> pair_cache; // cache direct_kill_in_U

            auto is_pair_dead = [&](const Vec& p, const Vec& q) -> bool {
                // Normalize p, q projectively (first nonzero = 1)
                auto norm_first = [](const Vec& v) -> Vec {
                    int d = 0;
                    while (v[d] == 0) ++d;
                    int s = INV11[v[d]];
                    Vec r{};
                    for (int i = 0; i < P; ++i) r[i] = static_cast<uint8_t>((int(v[i]) * s) % P);
                    return r;
                };
                if (dot11(p, q) == 0) return false;
                Vec np = norm_first(p), nq = norm_first(q);
                uint64_t k1 = pack_vec(np), k2 = pack_vec(nq);
                if (k1 == k2) return false;
                if (k1 > k2) { swap(k1, k2); swap(np, nq); }
                auto key = make_pair(k1, k2);
                auto it = pair_cache.find(key);
                if (it != pair_cache.end()) return it->second;
                bool dead = direct_kill_in_U(np, nq, permsU, pset);
                pair_cache[key] = dead;
                return dead;
            };

            bool cond_killed = false;
            for (int ti = 0; ti < 10 && !cond_killed; ++ti) {
                int t = T_ORDER[ti];
                vector<const Col*> keep;
                for (int m = 0; m < 13; ++m) {
                    for (const auto& col : tab[t][L.keys[m]]) keep.push_back(&col);
                }
                if (keep.size() > 219) continue;

                // Score each column by sparsest anchor row it shares with anchor_col[t]
                const Col& ac = anchor_col[t];
                int row_cnt[NUM_PAIRS];
                fill_n(row_cnt, NUM_PAIRS, 0);
                for (const Col* col : keep) {
                    for (int idx = 0; idx < NUM_PAIRS; ++idx)
                        if (col->diff[idx] == ac.diff[idx]) ++row_cnt[idx];
                }
                vector<pair<int, size_t>> order;
                order.reserve(keep.size());
                for (size_t i = 0; i < keep.size(); ++i) {
                    int best = 999999;
                    for (int idx = 0; idx < NUM_PAIRS; ++idx)
                        if (keep[i]->diff[idx] == ac.diff[idx] && row_cnt[idx] < best) best = row_cnt[idx];
                    order.push_back({best, i});
                }
                sort(order.begin(), order.end());

                vector<bool> alive(keep.size(), true);
                for (auto [score, idx_col] : order) {
                    const Col* col = keep[idx_col];
                    Vec x = unpack_vec(col->kx);
                    Vec y = unpack_vec(col->ky);
                    bool dead = is_pair_dead(a, x) || is_pair_dead(a, y) ||
                                is_pair_dead(oi.b, x) || is_pair_dead(oi.b, y) ||
                                is_pair_dead(x, y);
                    if (!dead) continue;
                    alive[idx_col] = false;
                    // Build current living columns + anchor at end
                    vector<const Col*> cur;
                    cur.reserve(keep.size() + 1);
                    for (size_t j = 0; j < keep.size(); ++j) if (alive[j]) cur.push_back(keep[j]);
                    cur.push_back(&ac);
                    if (cert_last_col_independent(cur)) {
                        cond_killed = true;
                        break;
                    }
                }
            }
            if (cond_killed) {
                ++n_cond;
            } else {
                ++n_open;
                cerr << "OPEN orbit=" << oi.id << " line=" << li << "\n";
            }
        }

        cout << oi.id << " " << vec_to_str(oi.b) << " " << c << " "
             << n_direct << " " << n_swap << " " << n_cond << " " << n_open << "\n" << flush;
    }

    return 0;
}
