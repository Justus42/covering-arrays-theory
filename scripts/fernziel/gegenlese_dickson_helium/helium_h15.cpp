// Independent H15 verifier for GEGENLESE_DICKSON_HELIUM.
// Reconstructs all 4900 harmonic pencils in PG(1, F_49) using multiplicative
// cosets of mu_12 in cross-ratio form, validates axis uniqueness, and runs
// a complete search over all 4 list types using a b-coordinate-driven DFS
// with precomputed per-point collinearity masks.

#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>

using namespace std;
using Mask = uint64_t;

static constexpr int P = 7;
static constexpr int Q = 49;
static constexpr int INF = 49;

struct GF49 {
    int add[Q][Q]{}, sub[Q][Q]{}, mul[Q][Q]{}, inv[Q]{}, dv[Q][Q]{};
    int pow12[Q]{};

    GF49() {
        for (int x = 0; x < Q; ++x) {
            int x0 = x % P, x1 = x / P;
            for (int y = 0; y < Q; ++y) {
                int y0 = y % P, y1 = y / P;
                add[x][y] = ((x0 + y0) % P) + P * ((x1 + y1) % P);
                sub[x][y] = ((x0 - y0 + P) % P) + P * ((x1 - y1 + P) % P);
                int r0 = (x0 * y0 + 3 * x1 * y1) % P;
                int r1 = (x0 * y1 + x1 * y0) % P;
                mul[x][y] = r0 + P * r1;
            }
        }
        for (int x = 1; x < Q; ++x) {
            for (int y = 1; y < Q; ++y) {
                if (mul[x][y] == 1) {
                    inv[x] = y;
                    break;
                }
            }
            assert(inv[x] != 0);
            int v = 1;
            for (int e = 0; e < 12; ++e) v = mul[v][x];
            pow12[x] = v;
        }
        for (int x = 0; x < Q; ++x) {
            for (int y = 1; y < Q; ++y) {
                dv[x][y] = mul[x][inv[y]];
            }
        }
    }

    int line_slope(int x1, int y1, int x2, int y2) const {
        if (x1 == x2) return INF;
        return dv[sub[y2][y1]][sub[x2][x1]];
    }

    // Cross-ratio sending a -> 0, b -> inf.
    int ratio(int z, int a, int b) const {
        if (z == a) return 0;
        if (z == b) return INF;
        if (a == INF) return inv[sub[z][b]];
        if (b == INF) return sub[z][a];
        if (z == INF) return 1;
        return dv[sub[z][a]][sub[z][b]];
    }

    int det3(const array<int, 3>& u, const array<int, 3>& v, const array<int, 3>& w) const {
        int t0 = mul[u[0]][sub[mul[v[1]][w[2]]][mul[v[2]][w[1]]]];
        int t1 = mul[u[1]][sub[mul[v[0]][w[2]]][mul[v[2]][w[0]]]];
        int t2 = mul[u[2]][sub[mul[v[0]][w[1]]][mul[v[1]][w[0]]]];
        return add[sub[t0][t1]][t2];
    }
};

static GF49 F;
static set<Mask> ALL_HP;
static vector<Mask> HP_0INF;
static array<array<int, 13>, 2> LISTS;

static void build_hp_catalog() {
    // 4 cosets of mu_12 in F_49* are identified by z^12 in F_49*.
    vector<int> classes;
    for (int z = 1; z < Q; ++z) {
        if (find(classes.begin(), classes.end(), F.pow12[z]) == classes.end()) {
            classes.push_back(F.pow12[z]);
        }
    }
    assert(classes.size() == 4);

    // Check uniqueness of the axis pair {a, b} for each HP set.
    set<pair<Mask, pair<int, int>>> with_axes;
    for (int a = 0; a < 50; ++a) {
        for (int b = a + 1; b < 50; ++b) {
            array<Mask, 4> bucket{};
            for (int z = 0; z < 50; ++z) {
                if (z == a || z == b) continue;
                int r = F.ratio(z, a, b);
                assert(r > 0 && r < Q);
                int cls = (int)(find(classes.begin(), classes.end(), F.pow12[r]) - classes.begin());
                bucket[cls] |= (Mask(1) << z);
            }
            for (int cls = 0; cls < 4; ++cls) {
                Mask m = bucket[cls] | (Mask(1) << a) | (Mask(1) << b);
                assert(__builtin_popcountll(m) == 14);
                ALL_HP.insert(m);
                with_axes.insert({m, {a, b}});
            }
        }
    }
    assert(ALL_HP.size() == 4900);
    assert(with_axes.size() == 4900);

    for (Mask m : ALL_HP) {
        if ((m & (Mask(1) << 0)) && (m & (Mask(1) << INF))) {
            HP_0INF.push_back(m);
        }
    }
    assert(HP_0INF.size() == 364);

    // Standard H = {0, inf} U mu_12.
    vector<int> stdH = {0, INF};
    for (int z = 1; z < Q; ++z) {
        if (F.pow12[z] == 1) stdH.push_back(z);
    }
    assert(stdH.size() == 14);
    vector<int> l0, l1;
    for (int z : stdH) {
        if (z != INF) l0.push_back(z);
        if (z != 1) l1.push_back(z == INF ? 0 : F.inv[F.sub[z][1]]);
    }
    sort(l0.begin(), l0.end());
    sort(l1.begin(), l1.end());
    assert(l0.size() == 13 && l1.size() == 13);
    for (int i = 0; i < 13; ++i) {
        LISTS[0][i] = l0[i];
        LISTS[1][i] = l1[i];
    }

    // Verify all 14 automorphisms/orbits: mapping any element of stdH to inf gives L0 or L1 up to affine map.
    auto affine_canon = [](const vector<int>& s) {
        assert(s.size() == 13);
        vector<int> best;
        for (int u = 1; u < Q; ++u) {
            for (int a0 : s) {
                vector<int> t;
                t.reserve(13);
                for (int x : s) t.push_back(F.mul[u][F.sub[x][a0]]);
                sort(t.begin(), t.end());
                if (best.empty() || t < best) best = t;
            }
        }
        return best;
    };
    vector<int> c0 = affine_canon(l0), c1 = affine_canon(l1);
    assert(c0 != c1);
    for (int z0 : stdH) {
        vector<int> img;
        for (int z : stdH) {
            if (z == z0) continue;
            if (z0 == INF) img.push_back(z);
            else if (z == INF) img.push_back(0);
            else img.push_back(F.inv[F.sub[z][z0]]);
        }
        vector<int> ci = affine_canon(img);
        assert(ci == c0 || ci == c1);
    }

    cout << "HP_TOTAL " << ALL_HP.size() << " HP_0INF " << HP_0INF.size() << " AXIS_UNIQUE OK ORBITS_2 OK\n";
}

// Check full 15-arc validity and exact HP center indices.
static vector<int> verify_arc_and_hp(const vector<pair<int, int>>& aff, int& n_triples_checked) {
    vector<array<int, 3>> pts;
    pts.push_back({1, 0, 0});
    pts.push_back({0, 1, 0});
    for (auto [a, b] : aff) pts.push_back({a, b, 1});
    assert(pts.size() == 15);
    for (int i = 0; i < 15; ++i) {
        for (int j = i + 1; j < 15; ++j) {
            for (int k = j + 1; k < 15; ++k) {
                assert(F.det3(pts[i], pts[j], pts[k]) != 0);
                ++n_triples_checked;
            }
        }
    }
    vector<int> centers;
    for (int i = 0; i < 15; ++i) {
        int u = (i == 0) ? 1 : 0;
        int v = (i == 0 || i == 1) ? 2 : 1;
        Mask m = 0;
        for (int w = 0; w < 15; ++w) {
            if (w == i) continue;
            int du = F.det3(pts[i], pts[u], pts[w]);
            int dv = F.det3(pts[i], pts[w], pts[v]);
            int slope = (du == 0) ? INF : F.dv[dv][du];
            m |= (Mask(1) << slope);
        }
        assert(__builtin_popcountll(m) == 14);
        if (ALL_HP.count(m)) centers.push_back(i);
    }
    return centers;
}

// Dual-side (b-coordinate) backtracking solver with exact collinearity bitmasks.
struct SearchState {
    array<int, 13> X, Y;
    int kx, ky, tx, ty;
    // Allowed a-indices for each b-index.
    array<uint16_t, 13> allowed_a{};
    // Precomputed forbidden (a2, b2) pairs when choosing (a1, b1) is done directly via pair table.
    array<int, 13> chosen_a{}; // indexed by depth
    array<int, 13> chosen_b{};
    int depth = 0;
    long long nodes = 0;
    int leaves = 0;
    vector<string> leaf_lines;
    int triples_checked = 0;

    bool collinear(int a1, int b1, int a2, int b2, int a3, int b3) const {
        return F.mul[F.sub[a3][a1]][F.sub[b3][b2]] == F.mul[F.sub[a3][a2]][F.sub[b3][b1]];
    }

    bool ok(int ai, int bi) const {
        int a = X[ai], b = Y[bi];
        for (int i = 0; i < depth; ++i) {
            int a1 = X[chosen_a[i]], b1 = Y[chosen_b[i]];
            for (int j = 0; j < i; ++j) {
                int a2 = X[chosen_a[j]], b2 = Y[chosen_b[j]];
                if (collinear(a1, b1, a2, b2, a, b)) return false;
            }
        }
        return true;
    }

    void dfs(uint16_t rem_a, uint16_t rem_b) {
        ++nodes;
        if (rem_b == 0) {
            ++leaves;
            vector<pair<int, int>> aff;
            aff.reserve(13);
            for (int i = 0; i < 13; ++i) aff.push_back({X[chosen_a[i]], Y[chosen_b[i]]});
            sort(aff.begin(), aff.end());
            auto centers = verify_arc_and_hp(aff, triples_checked);
            assert(centers.size() == 3);
            ostringstream o;
            o << "LEAF " << tx << " " << ty << " " << X[kx] << "," << Y[ky] << " ext " << centers.size() << " |";
            for (auto [a, b] : aff) o << " " << a << "," << b;
            leaf_lines.push_back(o.str());
            return;
        }
        // Choose b-index with fewest legal a-candidates (dual MRV vs Dot's a-driven solver).
        int best_b = -1;
        uint16_t best_mask = 0;
        int best_cnt = 99;
        for (int m = rem_b; m; m &= m - 1) {
            int bi = __builtin_ctz(m);
            uint16_t cand = 0;
            for (int am = allowed_a[bi] & rem_a; am; am &= am - 1) {
                int ai = __builtin_ctz(am);
                if (ok(ai, bi)) cand |= (uint16_t(1) << ai);
            }
            int cnt = __builtin_popcount(cand);
            if (cnt < best_cnt) {
                best_cnt = cnt;
                best_b = bi;
                best_mask = cand;
                if (cnt == 0) return;
            }
        }
        for (int am = best_mask; am; am &= am - 1) {
            int ai = __builtin_ctz(am);
            chosen_a[depth] = ai;
            chosen_b[depth] = best_b;
            ++depth;
            dfs(rem_a ^ (uint16_t(1) << ai), rem_b ^ (uint16_t(1) << best_b));
            --depth;
        }
    }
};

int main() {
    build_hp_catalog();
    vector<string> all_leaves;
    int total_leaves = 0;
    int total_triples = 0;

    for (int tx = 0; tx < 2; ++tx) {
        for (int ty = 0; ty < 2; ++ty) {
            SearchState st;
            st.tx = tx;
            st.ty = ty;
            st.X = LISTS[tx];
            st.Y = LISTS[ty];
            long long total_nodes = 0;
            int type_leaves = 0;

            for (int kx = 0; kx < 13; ++kx) {
                for (int ky = 0; ky < 13; ++ky) {
                    st.kx = kx;
                    st.ky = ky;
                    for (Mask pen : HP_0INF) {
                        bool feasible = true;
                        for (int bi = 0; bi < 13; ++bi) {
                            if (bi == ky) {
                                st.allowed_a[bi] = 0;
                                continue;
                            }
                            uint16_t mask = 0;
                            for (int ai = 0; ai < 13; ++ai) {
                                if (ai == kx) continue;
                                int s = F.line_slope(st.X[kx], st.Y[ky], st.X[ai], st.Y[bi]);
                                if (pen & (Mask(1) << s)) mask |= (uint16_t(1) << ai);
                            }
                            if (!mask) {
                                feasible = false;
                                break;
                            }
                            st.allowed_a[bi] = mask;
                        }
                        if (!feasible) continue;
                        st.chosen_a[0] = kx;
                        st.chosen_b[0] = ky;
                        st.depth = 1;
                        uint16_t rem_a = uint16_t(8191 ^ (1 << kx));
                        uint16_t rem_b = uint16_t(8191 ^ (1 << ky));
                        st.dfs(rem_a, rem_b);
                    }
                }
            }
            total_nodes = st.nodes;
            type_leaves = st.leaves;
            total_leaves += type_leaves;
            total_triples += st.triples_checked;
            for (const auto& s : st.leaf_lines) all_leaves.push_back(s);
            cout << "TYPE " << tx << " " << ty << " NODES " << total_nodes << " LEAVES " << type_leaves << "\n";
        }
    }

    sort(all_leaves.begin(), all_leaves.end());
    assert(total_leaves == 8);
    assert(all_leaves.size() == 8);
    cout << "TOTAL_LEAVES " << total_leaves << " MAX_HP_CENTERS 3 ARC_TRIPLES_VERIFIED " << total_triples << "\n";
    for (const auto& s : all_leaves) cout << s << "\n";
    return 0;
}
