// Independent complete enumeration of geradeneinfach blocking subsets W in [3]^4.
// Uses explicit 81-point hit-histogram evaluation for D and an explicit
// 1296-element symmetry group table for (S_3)^3 rtimes S_3 orbit canonization.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <vector>

using namespace std;

struct Slice3 {
    uint32_t mask;        // bit i (0..26) set iff word i=(a,b,c) is present
    uint32_t pair_mask;   // bits 0..8: (a,b), 9..17: (a,c), 18..26: (b,c)
    uint8_t size;
    array<uint8_t, 27> words; // list of word indices 0..26
};

static array<array<int, 27>, 1296> sym_perm;
static array<array<int, 9>, 27> dist1_3d; // 1 + 6 = 7 points in [3]^3 at dist <= 1

void build_symmetry_group() {
    array<array<int, 3>, 6> s3 = {{
        {0, 1, 2}, {0, 2, 1}, {1, 0, 2}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
    }};
    int idx = 0;
    for (int cp = 0; cp < 6; ++cp) {
        for (int p0 = 0; p0 < 6; ++p0) {
            for (int p1 = 0; p1 < 6; ++p1) {
                for (int p2 = 0; p2 < 6; ++p2) {
                    array<int, 3> sp[3] = {s3[p0], s3[p1], s3[p2]};
                    for (int w = 0; w < 27; ++w) {
                        int a[3] = {w / 9, (w / 3) % 3, w % 3};
                        int b[3];
                        for (int c = 0; c < 3; ++c) {
                            b[c] = sp[c][a[s3[cp][c]]];
                        }
                        sym_perm[idx][w] = 9 * b[0] + 3 * b[1] + b[2];
                    }
                    ++idx;
                }
            }
        }
    }
    assert(idx == 1296);
}

uint32_t apply_perm(uint32_t mask, const array<int, 27>& perm) {
    uint32_t out = 0;
    while (mask) {
        int b = __builtin_ctz(mask);
        mask &= mask - 1;
        out |= (1u << perm[b]);
    }
    return out;
}

uint32_t canon_slice(uint32_t mask) {
    uint32_t best = mask;
    for (int g = 1; g < 1296; ++g) {
        uint32_t m = apply_perm(mask, sym_perm[g]);
        if (m < best) best = m;
    }
    return best;
}

void build_neighbors() {
    for (int w = 0; w < 27; ++w) {
        int a = w / 9, b = (w / 3) % 3, c = w % 3;
        int k = 0;
        dist1_3d[w][k++] = w;
        for (int t = 0; t < 3; ++t) {
            if (t != a) dist1_3d[w][k++] = 9 * t + 3 * b + c;
            if (t != b) dist1_3d[w][k++] = 9 * a + 3 * t + c;
            if (t != c) dist1_3d[w][k++] = 9 * a + 3 * b + t;
        }
        assert(k == 7);
    }
}

// Row-by-row backtracking over partial 3x3 Latin squares.
// A row is a choice of a subset of columns (0..2) and distinct symbols (0..2)
// such that row is nonempty (blocking on axis 0).
struct RowChoice {
    uint8_t col_mask;
    uint8_t sym_mask;
    uint32_t word_mask;
    uint32_t pair_mask;
    uint8_t len;
};

vector<RowChoice> row_choices[3];
vector<Slice3> all_slices;

void build_row_choices() {
    for (int r = 0; r < 3; ++r) {
        // Assign each col c in {0,1,2} either empty (-1) or symbol s in {0,1,2}
        for (int s0 = -1; s0 < 3; ++s0) {
            for (int s1 = -1; s1 < 3; ++s1) {
                if (s1 != -1 && s1 == s0) continue;
                for (int s2 = -1; s2 < 3; ++s2) {
                    if (s2 != -1 && (s2 == s0 || s2 == s1)) continue;
                    int s[3] = {s0, s1, s2};
                    uint8_t cm = 0, sm = 0, len = 0;
                    uint32_t wm = 0, pm = 0;
                    for (int c = 0; c < 3; ++c) {
                        if (s[c] == -1) continue;
                        cm |= (1u << c);
                        sm |= (1u << s[c]);
                        int w = 9 * r + 3 * c + s[c];
                        wm |= (1u << w);
                        pm |= (1u << (3 * r + c));
                        pm |= (1u << (9 + 3 * r + s[c]));
                        pm |= (1u << (18 + 3 * c + s[c]));
                        ++len;
                    }
                    if (len == 0) continue; // axis 0 must be blocked
                    row_choices[r].push_back({cm, sm, wm, pm, len});
                }
            }
        }
    }
}

void gen_slices(int r, uint8_t col_seen, uint8_t sym_seen, uint32_t wm, uint32_t pm) {
    if (r == 3) {
        if (col_seen == 7 && sym_seen == 7) {
            Slice3 sl{};
            sl.mask = wm;
            sl.pair_mask = pm;
            uint8_t cnt = 0;
            for (int w = 0; w < 27; ++w) {
                if (wm & (1u << w)) sl.words[cnt++] = static_cast<uint8_t>(w);
            }
            sl.size = cnt;
            all_slices.push_back(sl);
        }
        return;
    }
    for (const auto& rc : row_choices[r]) {
        if (pm & rc.pair_mask) continue; // enforces min dist >= 2
        gen_slices(r + 1, col_seen | rc.col_mask, sym_seen | rc.sym_mask,
                   wm | rc.word_mask, pm | rc.pair_mask);
    }
}

// Direct 81-point hit count in [3]^4 for three disjoint slices (x, y, z).
int compute_D_direct(const Slice3& x, const Slice3& y, const Slice3& z) {
    array<uint8_t, 81> h{};
    const Slice3* sl[3] = {&x, &y, &z};
    for (int l = 0; l < 3; ++l) {
        for (int i = 0; i < sl[l]->size; ++i) {
            int w = sl[l]->words[i];
            int base = 27 * l;
            for (int t = 0; t < 7; ++t) {
                h[base + dist1_3d[w][t]] += 1;
            }
            for (int l2 = 0; l2 < 3; ++l2) {
                if (l2 != l) h[27 * l2 + w] += 1;
            }
        }
    }
    int D = 0;
    for (int p = 0; p < 81; ++p) {
        if (h[p] > 1) D += h[p] - 1;
    }
    return D;
}

int main() {
    build_symmetry_group();
    build_neighbors();
    build_row_choices();
    gen_slices(0, 0, 0, 0, 0);
    assert(all_slices.size() == 7158);

    // Group slices by size and count size histogram + 3-cube max ratio.
    map<int, int> size_hist;
    int max3_D = 0, max3_e = 1;
    for (const auto& s : all_slices) {
        size_hist[s.size]++;
        array<uint8_t, 27> h{};
        for (int i = 0; i < s.size; ++i) {
            int w = s.words[i];
            for (int t = 0; t < 7; ++t) h[dist1_3d[w][t]]++;
        }
        int D3 = 0;
        for (int p = 0; p < 27; ++p) if (h[p] > 1) D3 += h[p] - 1;
        int e3 = s.size - 3;
        if (e3 == 0) assert(D3 == 0);
        else if (D3 * max3_e > max3_D * e3) { max3_D = D3; max3_e = e3; }
    }

    // Collect orbit representatives for the first slice.
    vector<int> rep_indices;
    map<uint32_t, int> canon_map;
    for (int i = 0; i < static_cast<int>(all_slices.size()); ++i) {
        uint32_t c = canon_slice(all_slices[i].mask);
        if (canon_map.find(c) == canon_map.end()) {
            canon_map[c] = i;
            rep_indices.push_back(i);
        }
    }
    assert(rep_indices.size() == 23);

    // Search all valid unordered triples (x, y, z) with x in rep_indices,
    // x.size <= y.size, x.size <= z.size, pairwise disjoint, all 27 pairs covered.
    const uint32_t ALL_PAIRS = (1u << 27) - 1u;
    int best_D = 0, best_e = 1;
    int count_opt = 0, count_gt4 = 0, count_eq4 = 0;
    long long valid_triples = 0;
    long long tested_pairs = 0;
    map<pair<int, int>, int> ed_top; // (e, D) -> count for D/(3e) >= 4
    // Store one canonical optimal witness (and check if any non-§1 witness attains 25/6)
    array<uint32_t, 3> opt_witness{};

    for (int ri : rep_indices) {
        const Slice3& x = all_slices[ri];
        vector<int> cand;
        for (int j = 0; j < static_cast<int>(all_slices.size()); ++j) {
            if (all_slices[j].size >= x.size && (all_slices[j].mask & x.mask) == 0) {
                cand.push_back(j);
            }
        }
        for (size_t a = 0; a < cand.size(); ++a) {
            const Slice3& y = all_slices[cand[a]];
            uint32_t xy_mask = x.mask | y.mask;
            uint32_t xy_pairs = x.pair_mask | y.pair_mask;
            for (size_t b = a + 1; b < cand.size(); ++b) {
                const Slice3& z = all_slices[cand[b]];
                ++tested_pairs;
                if ((z.mask & xy_mask) != 0) continue;
                if ((xy_pairs | z.pair_mask) != ALL_PAIRS) continue;
                ++valid_triples;
                int n = x.size + y.size + z.size;
                int e = n - 9;
                int D = compute_D_direct(x, y, z);
                if (e == 0) {
                    assert(D == 0);
                    continue;
                }
                if (D > 12 * e) ++count_gt4;
                if (D == 12 * e) ++count_eq4;
                if (D >= 12 * e) ed_top[{e, D}]++;
                if (D * best_e > best_D * e) {
                    best_D = D;
                    best_e = e;
                    count_opt = 1;
                    opt_witness = {x.mask, y.mask, z.mask};
                } else if (D * best_e == best_D * e) {
                    ++count_opt;
                }
            }
        }
    }

    cout << "EXACT_Q3 slices=" << all_slices.size()
         << " orbits=" << rep_indices.size()
         << " tested=" << tested_pairs
         << " valid=" << valid_triples << "\n";
    cout << "EXACT_Q3 max3=" << max3_D << "/" << (3 * max3_e)
         << " (e=" << max3_e << " D=" << max3_D << ")\n";
    cout << "EXACT_Q3 size_hist:";
    for (auto [sz, cnt] : size_hist) cout << " " << sz << ":" << cnt;
    cout << "\n";
    cout << "EXACT_Q3 kappa4_3=" << best_D << "/" << (3 * best_e)
         << " (e=" << best_e << " D=" << best_D
         << " opt_hits=" << count_opt
         << " gt4_hits=" << count_gt4
         << " eq4_hits=" << count_eq4 << ")\n";
    cout << "EXACT_Q3 ge4_ed:";
    for (auto [ed, cnt] : ed_top) {
        cout << " (" << ed.first << "," << ed.second << "):" << cnt;
    }
    cout << "\n";
    cout << "EXACT_Q3 opt_witness";
    for (int l = 0; l < 3; ++l) {
        for (int w = 0; w < 27; ++w) {
            if (opt_witness[l] & (1u << w)) cout << " " << (27 * l + w);
        }
    }
    cout << "\n";
    return 0;
}
