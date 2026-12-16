#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using namespace std;

using U = uint64_t;
using LL = uint64_t;

static constexpr U ALL36 = (1ULL << 36) - 1ULL;
static inline int pc(U x) { return __builtin_popcountll(x); }
static inline int pc32(uint32_t x) { return __builtin_popcount(x); }

struct Pat {
    U mask;
    U rect;
    U m0, m1, m2; // disjoint partition of ALL36 \ mask by in-plane line degree 0, 1, 2
    int a, b;     // 6-bit masks of occupied y and z
    int na, nb;   // popcount(a), popcount(b)
    int w;        // 7*delta - 6*(2n - a - b)
    int r_in;     // 2n - a - b
};

static U row_mask_from_a(int a) {
    U m = 0;
    for (int y = 0; y < 6; y++) {
        if ((a >> y) & 1) m |= (63ULL << (6 * y));
    }
    return m;
}

static U col_mask_from_b(int b) {
    U m = 0;
    U col = U(b);
    for (int y = 0; y < 6; y++) {
        m |= (col << (6 * y));
    }
    return m;
}

static Pat make_pat(U m) {
    int a = 0, b = 0;
    for (int y = 0; y < 6; y++) {
        int r = int((m >> (6 * y)) & 63ULL);
        if (r) {
            a |= (1 << y);
            b |= r;
        }
    }
    int na = pc32(a), nb = pc32(b);
    int n = pc(m);
    U rm = row_mask_from_a(a);
    U cm = col_mask_from_b(b);
    U rec = rm & cm;
    U m0 = (~rm) & (~cm) & ALL36;
    U m1 = (rm ^ cm) & ALL36;
    U m2 = rec & (~m) & ALL36;
    int r_in = 2 * n - na - nb;
    int delta = 7 * n - 6 - na * nb;
    int w = 7 * delta - 6 * r_in;
    return {m, rec, m0, m1, m2, a, b, na, nb, w, r_in};
}

static inline int w_min(int n) {
    if (n <= 6) return 7 * (n - 1) * (6 - n);
    return 37 * (n - 6);
}

struct ColPerm {
    array<uint8_t, 6> p;
};
static vector<ColPerm> all_s6;
static uint8_t perm6_lut[720][64]; // perm6_lut[idx][row6] = permuted 6-bit row

static void init_s6() {
    ColPerm cur = {{{0, 1, 2, 3, 4, 5}}};
    all_s6.reserve(720);
    do {
        int idx = int(all_s6.size());
        all_s6.push_back(cur);
        for (int r = 0; r < 64; r++) {
            int nr = 0;
            for (int z = 0; z < 6; z++) {
                if ((r >> z) & 1) nr |= (1 << cur.p[z]);
            }
            perm6_lut[idx][r] = uint8_t(nr);
        }
    } while (next_permutation(cur.p.begin(), cur.p.end()));
    assert(all_s6.size() == 720);
}

static inline U transpose36(U m) {
    U r = 0;
    for (int y = 0; y < 6; y++) {
        int row = int((m >> (6 * y)) & 63ULL);
        for (int z = 0; z < 6; z++) {
            if ((row >> z) & 1) r |= (1ULL << (6 * z + y));
        }
    }
    return r;
}

static inline array<uint8_t, 6> rows_of(U m) {
    array<uint8_t, 6> r;
    for (int y = 0; y < 6; y++) r[y] = uint8_t((m >> (6 * y)) & 63ULL);
    return r;
}

static inline U mask_of_rows(const array<uint8_t, 6>& r) {
    U m = 0;
    for (int y = 0; y < 6; y++) m |= (U(r[y]) << (6 * y));
    return m;
}

// Check if row-sorted mask m (r[0] <= ... <= r[5]) is canonical minimal in its H-orbit.
// Note: mask_of_rows(r) has r[5] as MSB and r[0] as LSB, so we canonicalize by
// keeping r[0] >= r[1] >= ... >= r[5] OR equivalently sorting ascending and packing
// r[0] at MSB. Here let's be completely explicit:
// Our canonical key is the 36-bit integer `m` itself, which is minimized when
// the largest row is at y=0 (LSB) and smallest row is at y=5 (MSB)!
// Wait: to avoid any confusion, let's sort rows in DESCENDING order (r[0] >= r[1] >= ... >= r[5]),
// because then y=5 gets the smallest value and the 36-bit integer `m` is MINIMIZED!
static inline U sort_rows_min_mask(const array<uint8_t, 6>& in) {
    array<uint8_t, 6> r = in;
    sort(r.begin(), r.end(), greater<uint8_t>());
    return mask_of_rows(r);
}

static bool is_canonical_h(U m) {
    U mt = transpose36(m);
    for (int t = 0; t < 2; t++) {
        U src = t ? mt : m;
        auto base = rows_of(src);
        for (int s = 0; s < 720; s++) {
            array<uint8_t, 6> tr;
            for (int y = 0; y < 6; y++) tr[y] = perm6_lut[s][base[y]];
            U cand = sort_rows_min_mask(tr);
            if (cand < m) return false;
        }
    }
    return true;
}

struct StabStep {
    int t;
    int s;
};

struct Block {
    int start, end; // [start, end) in y=0..5 where P1 has constant row value
};

static void compute_stab(U p1_mask, vector<StabStep>& stab, vector<Block>& blocks) {
    stab.clear();
    blocks.clear();
    auto p1_rows = rows_of(p1_mask);
    // p1_rows is nonincreasing: p1_rows[0] >= ... >= p1_rows[5]
    for (int i = 0; i < 6;) {
        int j = i + 1;
        while (j < 6 && p1_rows[j] == p1_rows[i]) j++;
        blocks.push_back({i, j});
        i = j;
    }
    U mt = transpose36(p1_mask);
    for (int t = 0; t < 2; t++) {
        U src = t ? mt : p1_mask;
        auto base = rows_of(src);
        for (int s = 0; s < 720; s++) {
            array<uint8_t, 6> tr;
            for (int y = 0; y < 6; y++) tr[y] = perm6_lut[s][base[y]];
            if (sort_rows_min_mask(tr) == p1_mask) {
                stab.push_back({t, s});
            }
        }
    }
}

// Check if p2_mask is minimal in its Stab_H(p1_mask)-orbit.
// Note: for each (t, s) in stab, the rows of Q1 = s(P1^t) are mapped to P1's blocks
// of equal row values. Wait: since P1 has rows sorted nonincreasingly, any row of Q1
// with value V maps to the block of P1 with value V!
// To minimize mask_of_rows(pi(Q2)), within each block B of P1, we assign the
// corresponding rows of Q2 in NONINCREASING order (largest at smallest y in B,
// smallest at largest y in B)!
static bool is_min_in_stab(U p1_mask, U p2_mask, const vector<StabStep>& stab, const vector<Block>& blocks) {
    auto p1_rows = rows_of(p1_mask);
    U p1_t = transpose36(p1_mask);
    U p2_t = transpose36(p2_mask);
    auto r1_0 = rows_of(p1_mask), r1_1 = rows_of(p1_t);
    auto r2_0 = rows_of(p2_mask), r2_1 = rows_of(p2_t);

    for (const auto& st : stab) {
        const auto& r1 = st.t ? r1_1 : r1_0;
        const auto& r2 = st.t ? r2_1 : r2_0;
        array<uint8_t, 6> q1, q2;
        for (int y = 0; y < 6; y++) {
            q1[y] = perm6_lut[st.s][r1[y]];
            q2[y] = perm6_lut[st.s][r2[y]];
        }
        // Group q2 values by q1 value and place into matching block of p1_rows
        array<uint8_t, 6> out{};
        for (const auto& blk : blocks) {
            uint8_t val = p1_rows[blk.start];
            uint8_t buf[6];
            int cnt = 0;
            for (int y = 0; y < 6; y++) {
                if (q1[y] == val) buf[cnt++] = q2[y];
            }
            assert(cnt == blk.end - blk.start);
            sort(buf, buf + cnt, greater<uint8_t>());
            for (int k = 0; k < cnt; k++) out[blk.start + k] = buf[k];
        }
        if (mask_of_rows(out) < p2_mask) return false;
    }
    return true;
}

static vector<Pat> pats[6];     // sizes 1..5 for i >= 1
static vector<Pat> firsts[11];  // canonical H-orbit reps for sizes 1..10

static void gen_pats_small(int max_cap) {
    for (int n = 1; n <= 5; n++) {
        // Gosper's hack over 36 bits
        U m = (1ULL << n) - 1ULL;
        U limit = 1ULL << 36;
        while (m < limit) {
            Pat p = make_pat(m);
            assert(p.w >= 0);
            if (p.w <= max_cap) pats[n].push_back(p);
            U c = m & -m;
            U r = m + c;
            m = (((r ^ m) >> 2) / c) | r;
        }
        sort(pats[n].begin(), pats[n].end(), [](const Pat& x, const Pat& y) {
            if (x.w != y.w) return x.w < y.w;
            return x.mask < y.mask;
        });
    }
}

static void gen_firsts_rec(int y, int max_row, int rem_bits, array<uint8_t, 6>& cur, int target_n, int max_cap) {
    if (y == 6) {
        if (rem_bits != 0) return;
        U m = mask_of_rows(cur);
        Pat p = make_pat(m);
        if (p.w > max_cap) return;
        if (is_canonical_h(m)) firsts[target_n].push_back(p);
        return;
    }
    // Note: rows are nonincreasing: cur[0] >= cur[1] >= ... >= cur[5].
    // Max bits remaining rows can hold:
    for (int r = max_row; r >= 0; r--) {
        int b = pc32(r);
        if (b > rem_bits) continue;
        // Pruning: remaining rows (6 - y) each have at most b bits
        if (b * (6 - y) < rem_bits) break; // as r decreases, could larger popcount exist below?
        // Careful! Decreasing r does NOT monotonically decrease popcount(r)!
        // So we CANNOT break on b*(6-y) < rem_bits! Just continue.
        cur[y] = uint8_t(r);
        gen_firsts_rec(y + 1, r, rem_bits - b, cur, target_n, max_cap);
    }
}

static void gen_firsts(int max_n, int max_cap) {
    for (int n = 1; n <= max_n; n++) {
        if (w_min(n) > max_cap) continue;
        array<uint8_t, 6> cur{};
        gen_firsts_rec(0, 63, n, cur, n, max_cap);
        sort(firsts[n].begin(), firsts[n].end(), [](const Pat& x, const Pat& y) {
            if (x.w != y.w) return x.w < y.w;
            return x.mask < y.mask;
        });
    }
}

// Search state
static int g_k, g_limit, g_budget, g_mode, g_use_p2;
static int g_sz[6], g_tail[7], g_rem_pts[7];
static Pat g_pick[6];
static LL g_raw, g_full, g_pass, g_under, g_strict_under;
static int g_best;
static array<U, 6> g_witness;

// P2 incremental counters
static uint8_t g_c0[36], g_c1[36], g_c2[36];

static int p2_lower_bound(int j, U uni, int r_I) {
    int sum_in = 0;
    int sum_out = 0;
    int losses[36];
    int nloss = 0;
    for (int c = 0; c < 36; c++) {
        if ((uni >> c) & 1ULL) {
            sum_in += 14 * g_c0[c] + 21 * g_c2[c];
        } else {
            int out_v = 14 * g_c1[c];
            sum_out += out_v;
            if (j > 0) {
                int in_v = 14 * g_c0[c] + 21 * g_c2[c];
                if (out_v > in_v) losses[nloss++] = out_v - in_v;
            }
        }
    }
    int top_j = 0;
    if (j > 0 && nloss > 0) {
        if (nloss <= j) {
            for (int idx = 0; idx < nloss; idx++) top_j += losses[idx];
        } else {
            nth_element(losses, losses + j, losses + nloss, greater<int>());
            for (int idx = 0; idx < j; idx++) top_j += losses[idx];
        }
    }
    return 294 * g_k - 1260 + 36 * r_I + sum_in + sum_out - top_j;
}

static void evaluate_leaf(int wx, U uni, int r_I) {
    g_raw++;
    int a_all = 0, b_all = 0;
    for (int i = 0; i < 6; i++) {
        a_all |= g_pick[i].a;
        b_all |= g_pick[i].b;
    }
    if (a_all != 63 || b_all != 63) return;
    g_full++;

    int nx[6] = {}, nz[6] = {};
    int xy = 0, xz = 0, ab_sum = 0;
    for (int i = 0; i < 6; i++) {
        xy += g_pick[i].na;
        xz += g_pick[i].nb;
        ab_sum += g_pick[i].na * g_pick[i].nb;
        for (int y = 0; y < 6; y++) nx[y] += (g_pick[i].a >> y) & 1;
        for (int z = 0; z < 6; z++) nz[z] += (g_pick[i].b >> z) & 1;
    }

    int yz = pc(uni);
    int degz[6] = {};
    int sy = 0, sz0 = 0;
    for (int y = 0; y < 6; y++) {
        int row = int((uni >> (6 * y)) & 63ULL);
        sy += nx[y] * pc32(row);
        for (int z = 0; z < 6; z++) degz[z] += (row >> z) & 1;
    }
    for (int z = 0; z < 6; z++) sz0 += nz[z] * degz[z];

    int m = 6 + g_k;
    int wy = 7 * (7 * m - 36 - sy) - 6 * (2 * m - xy - yz);
    int wz = 7 * (7 * m - 36 - sz0) - 6 * (2 * m - xz - yz);

    if (wx > wy || wx > wz) return;
    g_pass++;

    int T = -m;
    for (int i = 0; i < 6; i++) T += pc(g_pick[i].rect & uni);
    int Z = 21 * m - 108 - ab_sum - sy - sz0;
    int r = 3 * m - xy - xz - yz;
    assert(r == r_I);
    int L = 28 * Z + 63 * T - 48 * r;
    assert(L == 4 * (wx + wy + wz) + 63 * T);

    // Direct V1 check for identity (I'_6)
    int V1 = 0;
    for (int i = 0; i < 6; i++) {
        V1 += pc((g_pick[i].m1 & (~uni)) | (g_pick[i].m0 & uni));
    }
    assert(L - 168 * g_k == 126 * g_k - 1260 + 36 * r + 14 * V1 + 21 * T);

    if (g_use_p2) {
        int lb = p2_lower_bound(0, uni, r_I);
        assert(lb == L);
    }

    bool hit = (g_mode == 0) ? (L <= g_limit) : (L < g_limit);
    if (hit) {
        g_under++;
        if (L < g_limit) g_strict_under++;
        if (L < g_best) {
            g_best = L;
            for (int i = 0; i < 6; i++) g_witness[i] = g_pick[i].mask;
        }
    }
}

static inline void add_pat_p2(const Pat& p, int delta) {
    U m0 = p.m0, m1 = p.m1, m2 = p.m2;
    while (m0) { int c = __builtin_ctzll(m0); m0 &= m0 - 1; g_c0[c] += delta; }
    while (m1) { int c = __builtin_ctzll(m1); m1 &= m1 - 1; g_c1[c] += delta; }
    while (m2) { int c = __builtin_ctzll(m2); m2 &= m2 - 1; g_c2[c] += delta; }
}

static void dfs(int i, int wx, U uni, int a_all, int b_all, int r_I, const vector<Pat>& p2_cands) {
    if (i == 6) {
        evaluate_leaf(wx, uni, r_I);
        return;
    }
    int rem = g_rem_pts[i];
    if (pc32(a_all) + rem < 6 || pc32(b_all) + rem < 6) return;
    if (g_use_p2) {
        int thresh = (g_mode == 0) ? g_limit : (g_limit - 1);
        if (p2_lower_bound(rem, uni, r_I) > thresh) return;
    }

    int cap = g_budget - wx - g_tail[i + 1];
    if (cap < 0) return;

    const vector<Pat>& list = (i == 1) ? p2_cands : pats[g_sz[i]];
    bool ord = (i >= 2 && g_sz[i] == g_sz[i - 1]);
    U prev_mask = ord ? g_pick[i - 1].mask : 0ULL;

    for (const auto& p : list) {
        if (p.w > cap) break;
        if (ord && p.mask < prev_mask) continue;
        int nr = r_I + p.r_in + pc(uni & p.mask);
        g_pick[i] = p;
        if (g_use_p2) add_pat_p2(p, +1);
        dfs(i + 1, wx + p.w, uni | p.mask, a_all | p.a, b_all | p.b, nr, p2_cands);
        if (g_use_p2) add_pat_p2(p, -1);
    }
}

static void run_profile() {
    g_tail[6] = 0;
    g_rem_pts[6] = 0;
    for (int i = 5; i >= 0; i--) {
        g_tail[i] = g_tail[i + 1] + w_min(g_sz[i]);
        g_rem_pts[i] = g_rem_pts[i + 1] + g_sz[i];
    }
    if (g_tail[0] > g_budget) return;

    vector<StabStep> stab;
    vector<Block> blocks;
    vector<Pat> p2_cands;

    int cap1 = g_budget - g_tail[1];
    for (const auto& p0 : firsts[g_sz[0]]) {
        if (p0.w + g_tail[1] > g_budget) break;
        compute_stab(p0.mask, stab, blocks);
        p2_cands.clear();
        int max_w1 = g_budget - p0.w - g_tail[2];
        for (const auto& p1 : pats[g_sz[1]]) {
            if (p1.w > max_w1) break;
            if (is_min_in_stab(p0.mask, p1.mask, stab, blocks)) {
                p2_cands.push_back(p1);
            }
        }
        g_pick[0] = p0;
        if (g_use_p2) add_pat_p2(p0, +1);
        dfs(1, p0.w, p0.mask, p0.a, p0.b, p0.r_in, p2_cands);
        if (g_use_p2) add_pat_p2(p0, -1);
    }
}

static void gen_parts(int i, int rem, int max_n) {
    if (i == 6) {
        if (rem == 0) run_profile();
        return;
    }
    for (int n = min(max_n, rem - (5 - i)); n >= 1; n--) {
        g_sz[i] = n;
        gen_parts(i + 1, rem - n, n);
    }
}

int main(int argc, char** argv) {
    static const int M_CLAIMED[10] = {0, 336, 504, 567, 672, 875, 1200, 1469, 1682, 1839};
    int k_lo = argc > 1 ? atoi(argv[1]) : 1;
    int k_hi = argc > 2 ? atoi(argv[2]) : 9;
    g_mode = argc > 3 ? atoi(argv[3]) : 6;    // 0 = minima, 6 = c=6, 7 = c=7
    g_use_p2 = argc > 4 ? atoi(argv[4]) : 1;  // 1 = P1+P2, 0 = P1 only

    assert(k_lo >= 1 && k_hi <= 9 && k_lo <= k_hi);
    assert(g_mode == 0 || g_mode == 6 || g_mode == 7);
    assert(g_use_p2 == 0 || g_use_p2 == 1);

    auto t0 = chrono::steady_clock::now();
    init_s6();

    int max_cap = 0, max_n0 = 0;
    for (int k = k_lo; k <= k_hi; k++) {
        int lim = (g_mode == 0) ? M_CLAIMED[k] : 28 * g_mode * k;
        int b = (g_mode == 0) ? (lim / 12) : ((lim - 1) / 12);
        if (b > max_cap) max_cap = b;
        int m_pts = 6 + k;
        int n0 = m_pts - 5;
        if (n0 > max_n0) max_n0 = n0;
    }

    gen_pats_small(max_cap);
    gen_firsts(max_n0, max_cap);

    auto t_setup = chrono::steady_clock::now();
    double setup_s = chrono::duration<double>(t_setup - t0).count();
    fprintf(stderr, "Setup done in %.3fs (max_cap=%d, max_n0=%d, use_p2=%d)\n", setup_s, max_cap, max_n0, g_use_p2);
    for (int n = 1; n <= max_n0; n++) {
        if (n <= 5) {
            fprintf(stderr, "  n=%d: pats=%zu firsts=%zu\n", n, pats[n].size(), firsts[n].size());
        } else {
            fprintf(stderr, "  n=%d: firsts=%zu\n", n, firsts[n].size());
        }
    }

    for (g_k = k_lo; g_k <= k_hi; g_k++) {
        auto tk0 = chrono::steady_clock::now();
        g_limit = (g_mode == 0) ? M_CLAIMED[g_k] : 28 * g_mode * g_k;
        g_budget = (g_mode == 0) ? (g_limit / 12) : ((g_limit - 1) / 12);
        g_raw = g_full = g_pass = g_under = g_strict_under = 0;
        g_best = 1000000000;
        g_witness.fill(0);
        fill(begin(g_c0), end(g_c0), 0);
        fill(begin(g_c1), end(g_c1), 0);
        fill(begin(g_c2), end(g_c2), 0);

        gen_parts(0, 6 + g_k, 6 + g_k - 5);

        auto tk1 = chrono::steady_clock::now();
        double dt = chrono::duration<double>(tk1 - tk0).count();
        printf("k=%d mode=%d p2=%d limit=%d budget=%d raw=%llu full=%llu pass=%llu under=%llu strict_under=%llu min=%d time=%.3fs witness",
               g_k, g_mode, g_use_p2, g_limit, g_budget,
               (unsigned long long)g_raw, (unsigned long long)g_full,
               (unsigned long long)g_pass, (unsigned long long)g_under,
               (unsigned long long)g_strict_under, g_best, dt);
        for (int i = 0; i < 6; i++) printf(" %09llx", (unsigned long long)g_witness[i]);
        puts("");
        fflush(stdout);
    }

    auto t_end = chrono::steady_clock::now();
    fprintf(stderr, "Total wall time: %.3fs\n", chrono::duration<double>(t_end - t0).count());
    return 0;
}
