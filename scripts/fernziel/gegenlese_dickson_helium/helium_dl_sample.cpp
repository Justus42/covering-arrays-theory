// Independent DL sampling, chart, stabilizer, Burnside, and CAP verifier
// for GEGENLESE_DICKSON_HELIUM.
// No code reused from staerke5_dickson_anfang_dot/.
//
// Modes:
//   ./helium_dl_sample [step] [offset]
// Default step=10, offset=0 (~10% stratified sample of the 187 A-orbit reps,
// plus geometric exclusion of ALL (3,3)/(3,3) shared-axis pairs via 50 > 48).

#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <unordered_map>
#include <vector>

using namespace std;

static constexpr int P = 7;
static constexpr int Q = 49;
static constexpr int N = 3; // theta^2 = 3
static constexpr int SZ = Q * Q;

using Mat = array<int, 4>;

static inline int mp(int x) {
    x %= P;
    return x < 0 ? x + P : x;
}

static int INV_P[P];

static inline int mdet(const Mat& a) {
    return mp(a[0] * a[3] - a[1] * a[2]);
}

static inline Mat mscale(const Mat& a, int s) {
    return {mp(a[0] * s), mp(a[1] * s), mp(a[2] * s), mp(a[3] * s)};
}

static inline Mat madd(const Mat& a, const Mat& b) {
    return {mp(a[0] + b[0]), mp(a[1] + b[1]), mp(a[2] + b[2]), mp(a[3] + b[3])};
}

static inline Mat msub(const Mat& a, const Mat& b) {
    return {mp(a[0] - b[0]), mp(a[1] - b[1]), mp(a[2] - b[2]), mp(a[3] - b[3])};
}

static inline Mat mmul(const Mat& a, const Mat& b) {
    return {
        mp(a[0] * b[0] + a[1] * b[2]),
        mp(a[0] * b[1] + a[1] * b[3]),
        mp(a[2] * b[0] + a[3] * b[2]),
        mp(a[2] * b[1] + a[3] * b[3]),
    };
}

static inline Mat minv(const Mat& a) {
    int d = mdet(a);
    assert(d != 0);
    return mscale({a[3], -a[1], -a[2], a[0]}, INV_P[d]);
}

static inline int enc(const Mat& a) {
    return ((a[0] * P + a[1]) * P + a[2]) * P + a[3];
}

static inline Mat dec(int x) {
    Mat a{};
    for (int i = 3; i >= 0; --i) {
        a[i] = x % P;
        x /= P;
    }
    return a;
}

static inline int fnorm(int x) {
    int a = x % P, b = x / P;
    return mp(a * a - N * b * b);
}

static inline Mat field_mat(int x, bool anti) {
    int a = x % P, b = x / P;
    int s = anti ? -1 : 1;
    return {a, mp(s * N * b), b, mp(s * a)};
}

static int canon_pgl(const Mat& a) {
    for (int x : a) {
        if (x != 0) return enc(mscale(a, INV_P[x]));
    }
    abort();
}

// Lookup tables over GL_2(7) encoded in 0..2400.
static bool IS_INV[SZ];
static int PROD_BAINV[SZ][SZ]; // [a][b] -> b * a^-1
static int DIFF_AB[SZ][SZ];    // [a][b] -> a - b
static const Mat ID_M = {1, 0, 0, 1};
static int ID_ENC;

struct Row {
    uint8_t ai, bi, qi;
    int16_t a, b;
    uint8_t g;
};

struct Solver {
    vector<Row> rows;
    vector<int> chosen;
    long long local_nodes = 0;
    long long limit = 200000;
    bool hit_cap = false;

    inline bool dd_ok(const Row& r1, const Row& r2, const Row& r3) const {
        int dA1 = DIFF_AB[r1.a][r3.a];
        int dA2 = DIFF_AB[r2.a][r3.a];
        int dB1 = DIFF_AB[r1.b][r3.b];
        int dB2 = DIFF_AB[r2.b][r3.b];
        int s1 = PROD_BAINV[dA1][dB1];
        int s2 = PROD_BAINV[dA2][dB2];
        return IS_INV[DIFF_AB[s1][s2]];
    }

    bool search(const vector<int>& active, array<uint64_t, 3> used, array<int, 3> skips, int gcnt) {
        ++local_nodes;
        if (local_nodes > limit) {
            hit_cap = true;
            return false;
        }
        if (gcnt > 11) return false;
        if (chosen.size() == 46) return true;

        array<vector<int>, 144> buckets;
        int forcedA = 0, forcedB = 0;
        for (int idx : active) {
            const Row& r = rows[idx];
            buckets[r.ai].push_back(idx);
            buckets[48 + r.bi].push_back(idx);
            buckets[96 + r.qi].push_back(idx);
        }

        int best = -1;
        int best_cost = 1e9;
        for (int j = 0; j < 144; ++j) {
            int c = j / 48, pos = j % 48;
            if ((used[c] >> pos) & 1ULL) continue;
            if (buckets[j].empty()) {
                if (skips[c] == 2) return false;
                skips[c]++;
                used[c] |= (1ULL << pos);
                continue;
            }
            if (c < 2) {
                bool all_good = true;
                for (int idx : buckets[j]) {
                    if (!rows[idx].g) {
                        all_good = false;
                        break;
                    }
                }
                if (all_good) (c == 0 ? forcedA : forcedB)++;
            }
            int cost = (int)buckets[j].size() + (skips[c] < 2 ? 1 : 0);
            if (cost < best_cost) {
                best_cost = cost;
                best = j;
            }
        }
        int lb = max(forcedA - (2 - skips[0]), forcedB - (2 - skips[1]));
        if (gcnt + lb > 11) return false;
        assert(best >= 0);

        int c = best / 48, pos = best % 48;
        // Branch 1: cover `best` with some row.
        for (int idx : buckets[best]) {
            const Row& r = rows[idx];
            vector<int> next;
            next.reserve(active.size());
            for (int w : active) {
                const Row& t = rows[w];
                if (t.ai == r.ai || t.bi == r.bi || t.qi == r.qi) continue;
                bool ok = true;
                for (int z : chosen) {
                    if (!dd_ok(r, t, rows[z])) {
                        ok = false;
                        break;
                    }
                }
                if (ok) next.push_back(w);
            }
            chosen.push_back(idx);
            auto nu = used;
            nu[0] |= (1ULL << r.ai);
            nu[1] |= (1ULL << r.bi);
            nu[2] |= (1ULL << r.qi);
            if (search(next, nu, skips, gcnt + r.g)) return true;
            chosen.pop_back();
            if (hit_cap) return false;
        }
        // Branch 2: skip `best` if skip budget permits.
        if (skips[c] < 2) {
            vector<int> next;
            next.reserve(active.size());
            for (int w : active) {
                const Row& t = rows[w];
                int tpos = (c == 0) ? t.ai : (c == 1) ? t.bi : t.qi;
                if (tpos != pos) next.push_back(w);
            }
            used[c] |= (1ULL << pos);
            skips[c]++;
            if (search(next, used, skips, gcnt)) return true;
        }
        return false;
    }

    bool solve() {
        int fixed = -1;
        for (int i = 0; i < (int)rows.size(); ++i) {
            if (rows[i].a == ID_ENC && rows[i].b == ID_ENC) {
                fixed = i;
                break;
            }
        }
        assert(fixed >= 0);
        const Row& rf = rows[fixed];
        vector<int> active;
        active.reserve(rows.size());
        for (int i = 0; i < (int)rows.size(); ++i) {
            if (rows[i].ai != rf.ai && rows[i].bi != rf.bi && rows[i].qi != rf.qi) {
                active.push_back(i);
            }
        }
        chosen.push_back(fixed);
        return search(active, {1ULL << rf.ai, 1ULL << rf.bi, 1ULL << rf.qi}, {0, 0, 0}, 1);
    }
};

int main(int argc, char** argv) {
    int step = (argc > 1) ? atoi(argv[1]) : 10;
    int offset = (argc > 2) ? atoi(argv[2]) : 0;

    for (int i = 1; i < P; ++i) {
        for (int j = 1; j < P; ++j) {
            if ((i * j) % P == 1) INV_P[i] = j;
        }
    }
    ID_ENC = enc(ID_M);

    vector<int> GL;
    vector<int> PGL;
    map<int, int> pgl_idx;
    for (int x = 0; x < SZ; ++x) {
        Mat m = dec(x);
        if (mdet(m)) {
            IS_INV[x] = true;
            GL.push_back(x);
            if (canon_pgl(m) == x) {
                pgl_idx[x] = (int)PGL.size();
                PGL.push_back(x);
            }
        }
    }
    assert(GL.size() == 2016 && PGL.size() == 336);
    for (int a : GL) {
        Mat ai = minv(dec(a));
        for (int b : GL) {
            PROD_BAINV[a][b] = enc(mmul(dec(b), ai));
            DIFF_AB[a][b] = enc(msub(dec(a), dec(b)));
        }
    }

    // Build conjugation permutations for all 336 PGL_2(7) elements.
    vector<array<int, SZ>> perms(336);
    vector<int> pgl_inv(336);
    vector<vector<int>> pgl_mul(336, vector<int>(336));
    for (int i = 0; i < 336; ++i) {
        Mat g = dec(PGL[i]), gi = minv(g);
        pgl_inv[i] = pgl_idx[canon_pgl(gi)];
        for (int x : GL) perms[i][x] = enc(mmul(mmul(g, dec(x)), gi));
        for (int j = 0; j < 336; ++j) pgl_mul[i][j] = pgl_idx[canon_pgl(mmul(g, dec(PGL[j])))];
    }

    // Dickson spread U = {3, 5, 6}, linear carrier is {0, inf} U norms {1,2,4}.
    auto is_nqr = [](int k) {
        int fn = fnorm(k);
        return fn == 3 || fn == 5 || fn == 6;
    };
    auto flag = [&](int k) {
        return (k == 0 || k == Q) ? 3 : is_nqr(k) ? 2 : 1;
    };
    vector<Mat> S(Q + 1);
    vector<bool> is_inf(Q + 1, false);
    is_inf[Q] = true;
    for (int k = 0; k < Q; ++k) S[k] = field_mat(k, k > 0 && is_nqr(k));

    // Direct block formula for chart(u, v) without 4x4 Gauss.
    auto build_chart = [&](int u, int v) {
        vector<pair<int, int>> out; // (orig_k, matrix_enc)
        out.reserve(48);
        for (int k = 0; k <= Q; ++k) {
            if (k == u || k == v) continue;
            Mat M;
            if (is_inf[u]) {
                M = minv(msub(S[k], S[v]));
            } else if (is_inf[v]) {
                M = msub(S[k], S[u]);
            } else if (is_inf[k]) {
                M = mscale(ID_M, -1);
            } else {
                Mat x = mmul(minv(msub(S[u], S[v])), msub(S[k], S[v]));
                Mat y = mmul(minv(msub(S[v], S[u])), msub(S[k], S[u]));
                M = mmul(y, minv(x));
            }
            out.push_back({k, enc(M)});
        }
        assert(out.size() == 48);
        return out;
    };

    using List48 = array<int, 48>;
    auto generate = [&](bool arb) {
        vector<int> marks = {0, Q};
        for (int k = 1; k < Q; ++k) {
            if (arb || !is_nqr(k)) marks.push_back(k);
        }
        set<List48> base;
        map<List48, pair<int, int>> base_flags;
        for (int u : {0, 1}) {
            for (int v : marks) {
                if (v == u) continue;
                auto ch = build_chart(u, v);
                for (int w : marks) {
                    if (w == u || w == v) continue;
                    int wmat = -1;
                    for (auto [k, m] : ch) {
                        if (k == w) {
                            wmat = m;
                            break;
                        }
                    }
                    assert(wmat >= 0);
                    Mat wi = minv(dec(wmat));
                    List48 R{};
                    for (int t = 0; t < 48; ++t) R[t] = enc(mmul(wi, dec(ch[t].second)));
                    sort(R.begin(), R.end());
                    base.insert(R);
                    pair<int, int> fl = {flag(u), flag(v)};
                    if (!base_flags.count(R)) base_flags[R] = fl;
                }
            }
        }
        // Expand under full PGL_2(7).
        set<List48> all_set;
        map<List48, pair<int, int>> all_flags;
        int flag_amb = 0;
        for (const auto& R : base) {
            auto fl = base_flags[R];
            for (int gi = 0; gi < 336; ++gi) {
                List48 W{};
                for (int t = 0; t < 48; ++t) W[t] = perms[gi][R[t]];
                sort(W.begin(), W.end());
                all_set.insert(W);
                if (!arb) {
                    auto it = all_flags.find(W);
                    if (it == all_flags.end()) all_flags[W] = fl;
                    else if (it->second != fl) ++flag_amb;
                }
            }
        }
        vector<List48> all_lists(all_set.begin(), all_set.end());
        return make_tuple((int)base.size(), all_lists, all_flags, flag_amb);
    };

    auto [ab_base, B, ab_flags, ab_amb] = generate(false);
    auto [q_base, Qlists, q_unused_flags, q_unused_amb] = generate(true);
    assert(ab_base == 325 && B.size() == 6825 && ab_amb == 0);
    assert(q_base == 1225 && Qlists.size() == 25725);
    cout << "CHARTS AB base " << ab_base << " all " << B.size() << " flag_amb " << ab_amb
         << " | Q base " << q_base << " all " << Qlists.size() << "\n";

    // Partition B into PGL_2(7)-orbits and compute stabilizers.
    map<List48, int> b_idx;
    for (int i = 0; i < (int)B.size(); ++i) b_idx[B[i]] = i;
    vector<int> orb(B.size(), -1);
    vector<int> reps;
    vector<vector<int>> stabs;
    map<int, int> stab_hist;
    for (int i = 0; i < (int)B.size(); ++i) {
        if (orb[i] >= 0) continue;
        int oid = (int)reps.size();
        reps.push_back(i);
        vector<int> st;
        for (int gi = 0; gi < 336; ++gi) {
            List48 W{};
            for (int t = 0; t < 48; ++t) W[t] = perms[gi][B[i][t]];
            sort(W.begin(), W.end());
            int k = b_idx.at(W);
            orb[k] = oid;
            if (k == i) st.push_back(gi);
        }
        stabs.push_back(st);
        stab_hist[(int)st.size()]++;
    }
    assert(reps.size() == 187 && stab_hist[8] == 138 && stab_hist[16] == 49);

    // Independent Burnside verification for directed pair orbits.
    vector<int> cls(336, -1), clsize;
    for (int i = 0; i < 336; ++i) {
        if (cls[i] >= 0) continue;
        set<int> cset;
        for (int g = 0; g < 336; ++g) cset.insert(pgl_mul[pgl_mul[g][i]][pgl_inv[g]]);
        for (int x : cset) cls[x] = (int)clsize.size();
        clsize.push_back((int)cset.size());
    }
    vector<long long> fix(clsize.size(), 0);
    for (const auto& st : stabs) {
        vector<int> cnt(clsize.size(), 0);
        for (int g : st) cnt[cls[g]]++;
        int h = (int)st.size();
        for (int c = 0; c < (int)clsize.size(); ++c) {
            fix[c] += (long long)(336 / clsize[c]) * cnt[c] / h;
        }
    }
    long long burnside_directed = 0;
    for (const auto& st : stabs) {
        long long s = 0;
        for (int g : st) s += fix[cls[g]];
        burnside_directed += s / (int)st.size();
    }
    assert(burnside_directed == 197008);

    // Folded unordered pair reps (with orb[j] >= oid) and count explicit (3,3)/(3,3) pairs.
    long long direct_directed = 0, total_unordered = 0, pairs_33 = 0;
    vector<vector<int>> choices(reps.size());
    for (int oid = 0; oid < (int)reps.size(); ++oid) {
        vector<char> seen(B.size(), 0);
        for (int j = 0; j < (int)B.size(); ++j) {
            if (seen[j]) continue;
            for (int g : stabs[oid]) {
                List48 W{};
                for (int t = 0; t < 48; ++t) W[t] = perms[g][B[j][t]];
                sort(W.begin(), W.end());
                seen[b_idx.at(W)] = 1;
            }
            ++direct_directed;
            if (orb[j] >= oid) {
                choices[oid].push_back(j);
                ++total_unordered;
                if (ab_flags[B[reps[oid]]] == make_pair(3, 3) && ab_flags[B[j]] == make_pair(3, 3)) {
                    ++pairs_33;
                }
            }
        }
    }
    assert(direct_directed == 197008 && total_unordered == 99085);
    cout << "ORBITS reps " << reps.size() << " stab 8:" << stab_hist[8] << " 16:" << stab_hist[16]
         << " directed " << direct_directed << " burnside " << burnside_directed
         << " unordered " << total_unordered << " shared_axes_33_pairs " << pairs_33 << "\n";

    // Build all 21 embedded F_49 fields in GL_2(7).
    vector<bitset<SZ>> fields;
    set<vector<int>> seen_f;
    for (int x : GL) {
        Mat T = dec(x);
        if (mmul(T, T) != mscale(ID_M, N)) continue;
        vector<int> fl;
        for (int a = 0; a < P; ++a) {
            for (int b = 0; b < P; ++b) {
                if (a || b) fl.push_back(enc(madd(mscale(ID_M, a), mscale(T, b))));
            }
        }
        sort(fl.begin(), fl.end());
        if (seen_f.insert(fl).second) {
            bitset<SZ> bs;
            for (int v : fl) bs.set(v);
            fields.push_back(bs);
        }
    }
    assert(fields.size() == 21);

    vector<int> b_field(B.size(), -1);
    for (int i = 0; i < (int)B.size(); ++i) {
        bitset<SZ> bs;
        for (int v : B[i]) bs.set(v);
        int found = -1;
        for (int f = 0; f < 21; ++f) {
            if ((bs & fields[f]).count() == 24) {
                assert(found < 0);
                found = f;
            }
        }
        assert(found >= 0);
        b_field[i] = found;
    }

    // Q containment bitsets for the 46-value filter.
    using QBS = bitset<26000>;
    static QBS q_contains[SZ];
    for (int k = 0; k < (int)Qlists.size(); ++k) {
        for (int v : Qlists[k]) q_contains[v].set(k);
    }
    QBS all_q;
    for (int k = 0; k < (int)Qlists.size(); ++k) all_q.set(k);
    vector<int> gl_order = GL;
    sort(gl_order.begin(), gl_order.end(), [&](int a, int b) {
        return q_contains[a].count() > q_contains[b].count();
    });

    // Run independent DL solver on the deterministic sample (step, offset).
    // Note: ALL (3,3)/(3,3) pairs are geometrically excluded by sum C_{rs} = 50 > 48!
    long long s_reps = 0, s_pairs = 0, s_skipped_33 = 0, s_covered = 0, s_triples = 0;
    long long s_degree = 0, s_pass = 0, s_cap = 0, s_nodes = 0;
    for (int oid = offset; oid < (int)reps.size(); oid += step) {
        ++s_reps;
        int ai_list = reps[oid];
        const List48& LA = B[ai_list];
        int fA = b_field[ai_list];
        auto flA = ab_flags[LA];
        for (int j : choices[oid]) {
            ++s_pairs;
            const List48& LB = B[j];
            int fB = b_field[j];
            auto flB = ab_flags[LB];
            if (flA == make_pair(3, 3) && flB == make_pair(3, 3)) {
                ++s_skipped_33;
                continue;
            }
            bitset<SZ> prod_ok;
            array<vector<pair<uint8_t, uint8_t>>, SZ> prods;
            for (int a = 0; a < 48; ++a) {
                for (int b = 0; b < 48; ++b) {
                    if ((LA[a] == ID_ENC) != (LB[b] == ID_ENC)) continue;
                    int c = PROD_BAINV[LA[a]][LB[b]];
                    if (c == ID_ENC && LA[a] != ID_ENC) continue;
                    prod_ok.set(c);
                    prods[c].push_back({(uint8_t)a, (uint8_t)b});
                }
            }
            QBS l0 = all_q, l1, l2;
            for (int x : gl_order) {
                if (!prod_ok.test(x)) {
                    const QBS& C = q_contains[x];
                    l2 = (l2 & ~C) | (l1 & C);
                    l1 = (l1 & ~C) | (l0 & C);
                    l0 &= ~C;
                    if ((l0 | l1 | l2).none()) break;
                }
            }
            QBS live = l0 | l1 | l2;
            if (live.none()) continue;
            ++s_covered;
            s_triples += (long long)live.count();
            for (size_t k = live._Find_first(); k < Qlists.size(); k = live._Find_next(k)) {
                Solver sol;
                uint64_t seenA = 0, seenB = 0;
                const List48& LQ = Qlists[k];
                for (int qi = 0; qi < 48; ++qi) {
                    int c = LQ[qi];
                    for (auto [ai, bi] : prods[c]) {
                        int a = LA[ai], b = LB[bi];
                        uint8_t g = (uint8_t)(fields[fA].test(a) && fields[fB].test(b));
                        sol.rows.push_back({ai, bi, (uint8_t)qi, (int16_t)a, (int16_t)b, g});
                        seenA |= (1ULL << ai);
                        seenB |= (1ULL << bi);
                    }
                }
                if (__builtin_popcountll(seenA) < 46 || __builtin_popcountll(seenB) < 46) continue;
                ++s_degree;
                bool ok = sol.solve();
                s_nodes += sol.local_nodes;
                if (ok) {
                    ++s_pass;
                    cout << "PASS " << oid << " " << j << " " << k << "\n";
                } else if (sol.hit_cap) {
                    ++s_cap;
                    cout << "CAP " << oid << " " << j << " " << k << "\n";
                }
            }
        }
    }
    cout << "SAMPLE step " << step << " offset " << offset
         << " reps " << s_reps << " pairs " << s_pairs
         << " skipped_33 " << s_skipped_33
         << " covered " << s_covered << " triples " << s_triples
         << " degree " << s_degree << " nodes " << s_nodes
         << " pass " << s_pass << " cap " << s_cap << "\n";
    assert(s_pass == 0 && s_cap == 0);
    return 0;
}
