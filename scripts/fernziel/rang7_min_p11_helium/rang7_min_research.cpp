#include <bits/stdc++.h>
using namespace std;

// Reproducible Part 2 research binary for Rang 7 MIN-diagonal analysis at p = 11.
// No external libraries; std-only C++17; fixed seeds; no timestamps in output.

static constexpr int P = 11;
static constexpr int NROWS = 55 * 6; // 330

using V = array<uint8_t, P>;
using Col = bitset<NROWS>;

inline int mod(int a) { a %= P; return a < 0 ? a + P : a; }

static int inv_tab[P];
static int pos_to_row[P][P];
static vector<V> all_perms; // all 9! = 362880 normalized rays (x[0]=0, x[1]=1)
static vector<V> all_v;     // all 1720 canonical nonzero perturbations in S_id
static vector<Col> all_col; // corresponding 330-bit column masks

void init_tables() {
    for (int a = 1; a < P; a++)
        for (int b = 1; b < P; b++)
            if (a * b % P == 1) inv_tab[a] = b;
    int r = 0;
    for (int i = 0; i < P; i++)
        for (int j = 0; j < i; j++) {
            pos_to_row[i][j] = r;
            r += 6;
        }
    V x{}; x[0] = 0; x[1] = 1;
    array<int, 9> pm; iota(pm.begin(), pm.end(), 2);
    all_perms.reserve(362880);
    do {
        for (int k = 0; k < 9; k++) x[k + 2] = pm[k];
        all_perms.push_back(x);
    } while (next_permutation(pm.begin(), pm.end()));
}

inline int dot(const V& a, const V& b) {
    int s = 0;
    for (int i = 0; i < P; i++) s += a[i] * b[i];
    return s % P;
}
inline V norm0(V a) { int z = a[0]; for (int i = 0; i < P; i++) a[i] = mod(a[i] - z); return a; }
inline V neg_v(V a) { for (int i = 0; i < P; i++) a[i] = mod(-a[i]); return norm0(a); }
inline V canon_v(V a) { a = norm0(a); return min(a, neg_v(a)); }
inline V pow_h(int k) {
    V h{};
    for (int i = 0; i < P; i++) {
        int v = 1; for (int e = 0; e < k; e++) v = (v * i) % P;
        h[i] = v;
    }
    return h;
}
string show_v(const V& a) {
    string s;
    for (int i = 0; i < P; i++) s += "0123456789A"[a[i]];
    return s;
}

inline Col col_from_v(const V& v) {
    Col c;
    for (int i = 0; i < P; i++)
        for (int j = 0; j < i; j++) {
            int d = (v[i] - v[j] + P) % P;
            if (d > 5) d = P - d;
            c.set(pos_to_row[i][j] + d);
        }
    return c;
}

V agl_act(const V& v, int a, int b) {
    V out{}; int ai = inv_tab[a];
    for (int i = 0; i < P; i++) out[i] = mod(ai * (v[(a * i + b) % P] - v[b]));
    return canon_v(out);
}

void enum_all_v() {
    V x{}, y{}, v{};
    auto dfs = [&](auto&& self, int i, int ux, int uy) -> void {
        if (i == P) {
            if (x < y) {
                for (int k = 0; k < P; k++) v[k] = mod(x[k] - k);
                all_v.push_back(canon_v(v));
            }
            return;
        }
        for (int a = 1; a < P; a++) {
            if (ux >> a & 1) continue;
            int b = mod(2 * i - a);
            if (b == 0 || (uy >> b & 1)) continue;
            x[i] = a; y[i] = b;
            self(self, i + 1, ux | (1 << a), uy | (1 << b));
        }
    };
    dfs(dfs, 1, 1, 1);
    sort(all_v.begin(), all_v.end());
    all_v.erase(unique(all_v.begin(), all_v.end()), all_v.end());
    all_col.resize(all_v.size());
    for (size_t i = 0; i < all_v.size(); i++) all_col[i] = col_from_v(all_v[i]);
}

// Sparse-row-initialized dense elimination over F_11: returns (diag_in, nz_rank).
pair<bool, int> check_cols_id(const vector<Col>& cs) {
    static uint8_t piv[NROWS][NROWS], piv_nz[NROWS][NROWS];
    static bool has[NROWS], has_nz[NROWS];
    memset(has_nz, 0, sizeof(has_nz));
    int rk_nz = 0;
    for (const auto& c : cs) {
        uint8_t b[NROWS]; memset(b, 0, NROWS);
        for (int r = 0; r < 55; r++) {
            int base = r * 6;
            for (int d = 1; d < 6; d++) if (c.test(base + d)) { b[base + d] = 1; break; }
        }
        for (int k = 0; k < NROWS; k++) {
            uint8_t bk = b[k]; if (!bk) continue;
            if (!has_nz[k]) {
                uint8_t inv = inv_tab[bk];
                for (int l = k; l < NROWS; l++) piv_nz[k][l] = (b[l] * inv) % P;
                has_nz[k] = true; rk_nz++; break;
            }
            const uint8_t* pk = piv_nz[k];
            for (int l = k; l < NROWS; l++) if (pk[l]) {
                int val = b[l] - bk * pk[l]; val %= P; if (val < 0) val += P; b[l] = val;
            }
        }
    }
    if (rk_nz == (int)cs.size()) return {false, rk_nz};
    memset(has, 0, sizeof(has));
    for (const auto& c : cs) {
        uint8_t a[NROWS]; memset(a, 0, NROWS);
        for (int r = 0; r < 55; r++) {
            int base = r * 6;
            for (int d = 0; d < 6; d++) if (c.test(base + d)) { a[base + d] = 1; break; }
        }
        for (int k = 0; k < NROWS; k++) {
            uint8_t ak = a[k]; if (!ak) continue;
            if (!has[k]) {
                uint8_t inv = inv_tab[ak];
                for (int l = k; l < NROWS; l++) piv[k][l] = (a[l] * inv) % P;
                has[k] = true; break;
            }
            const uint8_t* pk = piv[k];
            for (int l = k; l < NROWS; l++) if (pk[l]) {
                int val = a[l] - ak * pk[l]; val %= P; if (val < 0) val += P; a[l] = val;
            }
        }
    }
    uint8_t a[NROWS]; memset(a, 0, NROWS);
    for (int r = 0; r < 55; r++) a[r * 6] = 1;
    for (int k = 0; k < NROWS; k++) {
        uint8_t ak = a[k]; if (!ak) continue;
        if (!has[k]) return {false, rk_nz};
        const uint8_t* pk = piv[k];
        for (int l = k; l < NROWS; l++) if (pk[l]) {
            int val = a[l] - ak * pk[l]; val %= P; if (val < 0) val += P; a[l] = val;
        }
    }
    return {true, rk_nz};
}

tuple<bool, int, int> check_space_id(const V& h1, const V& h2) {
    vector<Col> cs;
    cs.reserve(256);
    for (size_t i = 0; i < all_v.size(); i++) {
        if (dot(all_v[i], h1) == 0 && dot(all_v[i], h2) == 0)
            cs.push_back(all_col[i]);
    }
    if ((int)cs.size() <= 5) return {false, (int)cs.size(), (int)cs.size()};
    auto [din, rk] = check_cols_id(cs);
    return {din, (int)cs.size(), rk};
}

int rank_f11_mod1(vector<V> vecs) {
    for (auto& v : vecs) v = norm0(v);
    int r = 0;
    for (int j = 1; j < P; j++) {
        int piv = -1;
        for (int i = r; i < (int)vecs.size(); i++) if (vecs[i][j]) { piv = i; break; }
        if (piv < 0) continue;
        swap(vecs[r], vecs[piv]);
        int inv = inv_tab[vecs[r][j]];
        for (int l = j; l < P; l++) vecs[r][l] = (vecs[r][l] * inv) % P;
        for (int i = r + 1; i < (int)vecs.size(); i++) {
            if (!vecs[i][j]) continue;
            int f = vecs[i][j];
            for (int l = j; l < P; l++) vecs[i][l] = mod(vecs[i][l] - f * vecs[r][l]);
        }
        r++;
    }
    return r;
}

// Fast single-pass F_11 check: is the diagonal vector (1 at every d=0 row) in span_{F_11}(cs)?
static bool diag_in_fast(const vector<Col>& cs) {
    static uint8_t piv[NROWS][NROWS];
    static uint64_t nz[NROWS][6];
    static bool has[NROWS];
    memset(has, 0, sizeof(has));
    auto insert_and_reduce = [&](uint8_t a[NROWS], uint64_t m[6], bool store) -> bool {
        for (int w = 0; w < 6; w++) {
            while (m[w]) {
                int bit = __builtin_ctzll(m[w]);
                int k = w * 64 + bit;
                uint8_t ak = a[k];
                if (!ak) { m[w] &= m[w] - 1; continue; }
                if (!has[k]) {
                    if (!store) return false;
                    uint8_t inv = inv_tab[ak];
                    uint64_t mw = m[w];
                    for (int ww = w; ww < 6; ww++) {
                        uint64_t cur = m[ww];
                        nz[k][ww] = cur;
                        while (cur) {
                            int b = __builtin_ctzll(cur);
                            int l = ww * 64 + b;
                            piv[k][l] = (a[l] * inv) % P;
                            cur &= cur - 1;
                        }
                    }
                    has[k] = true;
                    return true;
                }
                const uint8_t* pk = piv[k];
                for (int ww = w; ww < 6; ww++) {
                    uint64_t cur = nz[k][ww];
                    while (cur) {
                        int b = __builtin_ctzll(cur);
                        int l = ww * 64 + b;
                        int val = a[l] - ak * pk[l];
                        val %= P; if (val < 0) val += P;
                        a[l] = (uint8_t)val;
                        if (val) m[ww] |= (1ULL << b);
                        else m[ww] &= ~(1ULL << b);
                        cur &= cur - 1;
                    }
                }
            }
        }
        return true;
    };
    for (const auto& c : cs) {
        uint8_t a[NROWS] = {};
        uint64_t m[6] = {};
        for (int r = 0; r < 55; r++) {
            int base = r * 6;
            for (int d = 0; d < 6; d++) if (c.test(base + d)) {
                int idx = base + d;
                a[idx] = 1;
                m[idx >> 6] |= (1ULL << (idx & 63));
                break;
            }
        }
        insert_and_reduce(a, m, true);
    }
    uint8_t a[NROWS] = {};
    uint64_t m[6] = {};
    for (int r = 0; r < 55; r++) {
        int idx = r * 6;
        a[idx] = 1;
        m[idx >> 6] |= (1ULL << (idx & 63));
    }
    return insert_and_reduce(a, m, false);
}

// True Jacobi iterative MIN diagonal test on a Rang-7 space U = {h1, h2}^perp.
tuple<int, int, int, int> test_iterative_jacobi(const V& h1, const V& h2) {
    vector<V> rays;
    rays.reserve(4096);
    for (const auto& x : all_perms)
        if (dot(x, h1) == 0 && dot(x, h2) == 0) rays.push_back(x);
    int R = (int)rays.size();
    unordered_map<uint64_t, int> ridx;
    ridx.reserve(R * 2 + 1);
    auto pack = [](const V& v) -> uint64_t {
        uint64_t h = 0;
        for (int i = 2; i < P; i++) h = h * 11 + v[i];
        return h;
    };
    for (int i = 0; i < R; i++) ridx[pack(rays[i])] = i;
    auto get_ray_idx = [&](const V& v) -> int {
        V u = norm0(v);
        int inv = inv_tab[u[1]];
        for (int i = 0; i < P; i++) u[i] = (u[i] * inv) % P;
        auto it = ridx.find(pack(u));
        return it == ridx.end() ? -1 : it->second;
    };

    vector<bool> alive(R, true);
    vector<int> surv_list;
    vector<vector<tuple<int, int, Col>>> surv_splits;
    for (int i = 0; i < R; i++) {
        V nw = rays[i];
        int mult[P] = {};
        for (int j = 0; j < P; j++) mult[nw[j]]++;
        array<int, 10> pos; iota(pos.begin(), pos.end(), 1);
        stable_sort(pos.begin(), pos.end(), [&](int u, int v) { return mult[nw[u]] > mult[nw[v]]; });
        V xx{}, yy{};
        vector<tuple<int, int, Col>> sp;
        auto dfs = [&](auto&& self, int k, int ux, int uy, int d1, int d2) -> void {
            if (k == 10) {
                if (d1 == 0 && d2 == 0 && xx < yy) {
                    int iu = get_ray_idx(xx), iv = get_ray_idx(yy);
                    V diff{};
                    for (int j = 0; j < P; j++) diff[j] = mod(xx[j] - yy[j]);
                    sp.push_back({iu, iv, col_from_v(diff)});
                }
                return;
            }
            int idx = pos[k], wi = nw[idx];
            int hv1 = h1[idx], hv2 = h2[idx];
            for (int val = 1; val < P; val++) {
                if (ux >> val & 1) continue;
                int b = mod(wi - val);
                if (uy >> b & 1) continue;
                xx[idx] = val; yy[idx] = b;
                self(self, k + 1, ux | (1 << val), uy | (1 << b),
                     (d1 + val * hv1) % P, (d2 + val * hv2) % P);
            }
        };
        dfs(dfs, 0, 1, 1, 0, 0);
        vector<Col> cs; cs.reserve(sp.size());
        for (auto& [u, v, c] : sp) cs.push_back(c);
        if (diag_in_fast(cs)) {
            surv_list.push_back(i);
            surv_splits.push_back(move(sp));
        } else {
            alive[i] = false;
        }
    }
    int r1 = (int)surv_list.size(), cur = r1, rnd = 1;
    while (cur > 0) {
        rnd++;
        vector<int> kill;
        for (size_t s = 0; s < surv_list.size(); s++) {
            int i = surv_list[s]; if (!alive[i]) continue;
            vector<Col> cs;
            for (auto& [u, v, c] : surv_splits[s]) if (alive[u] && alive[v]) cs.push_back(c);
            if (!diag_in_fast(cs)) kill.push_back(i);
        }
        if (kill.empty()) break;
        for (int i : kill) alive[i] = false;
        cur -= (int)kill.size();
    }
    return {R, r1, cur, rnd};
}

int main() {
    init_tables();
    enum_all_v();
    V idv = pow_h(1);

    // 1. S_id structure, AGL(1,11) orbits, and moment ranks
    auto [din_all, rk_all] = check_cols_id(all_col);
    map<V, vector<int>> orbs;
    for (int i = 0; i < (int)all_v.size(); i++) {
        V best = all_v[i];
        for (int a = 1; a < P; a++)
            for (int b = 0; b < P; b++)
                best = min(best, agl_act(all_v[i], a, b));
        orbs[best].push_back(i);
    }
    map<int, int> sz_hist;
    for (auto& [rep, idxs] : orbs) sz_hist[(int)idxs.size()]++;
    cout << "SID total=" << all_v.size() << " nz_rank=" << rk_all << "/275 diag_in=" << din_all
         << " agl_orbits=" << orbs.size() << " sizes=";
    for (auto& [sz, cnt] : sz_hist) cout << sz << ":" << cnt << " ";
    cout << "\n";

    // Verify moment ranks (v_i - v_j)^{2k} for k = 1..5
    cout << "MOMENT_RANKS";
    for (int k = 1; k <= 5; k++) {
        vector<uint8_t> piv[55];
        int rk = 0, m = (int)all_v.size();
        for (int i = 0; i < P; i++)
          for (int j = 0; j < i; j++) {
              vector<uint8_t> row(m);
              for (int c = 0; c < m; c++) {
                  int d = mod(all_v[c][i] - all_v[c][j]);
                  int pw = 1; for (int e = 0; e < 2 * k; e++) pw = (pw * d) % P;
                  row[c] = pw;
              }
              for (int p = 0; p < rk; p++) {
                  int pc = 0; while (!piv[p][pc]) pc++;
                  if (row[pc]) {
                      int f = row[pc];
                      for (int c = pc; c < m; c++) row[c] = mod(row[c] - f * piv[p][c]);
                  }
              }
              int nz = -1; for (int c = 0; c < m; c++) if (row[c]) { nz = c; break; }
              if (nz >= 0) {
                  int inv = inv_tab[row[nz]];
                  for (int c = nz; c < m; c++) row[c] = (row[c] * inv) % P;
                  piv[rk++] = move(row);
              }
          }
        cout << " k" << k << "=" << rk << "/55";
    }
    cout << "\n";

    // 2. Explicit 14-term RS_6 certificate
    {
        int acc[55][6] = {};
        auto add_term = [&](int coeff, const V& v) {
            int r = 0;
            for (int i = 0; i < P; i++)
              for (int j = 0; j < i; j++, r++) {
                  int d = mod(v[i] - v[j]); if (d > 5) d = P - d;
                  acc[r][d] = (acc[r][d] + coeff) % P;
              }
        };
        for (int b = 0; b < P; b++) {
            V v{};
            for (int i = 0; i < P; i++) {
                int x = mod(i - b), pw = 1;
                for (int e = 0; e < 6; e++) pw = (pw * x) % P;
                v[i] = (3 * pw) % P;
            }
            // Verify id +/- v are permutations and v in S_id
            assert(binary_search(all_v.begin(), all_v.end(), canon_v(v)));
            add_term(1, v);
        }
        for (auto [coeff, c] : vector<pair<int,int>>{{9,2}, {5,3}, {9,4}}) {
            V v{}; for (int i = 0; i < P; i++) v[i] = (c * i) % P;
            assert(binary_search(all_v.begin(), all_v.end(), canon_v(v)));
            add_term(coeff, v);
        }
        for (int r = 0; r < 55; r++) {
            assert(acc[r][0] == 1);
            for (int d = 1; d < 6; d++) assert(acc[r][d] == 0);
        }
        cout << "CERT_RS6_14TERM OK (11 shifts of 3(i-b)^6 + 9*(2id) + 5*(3id) + 9*(4id) = diag mod 11)\n";
    }

    // 3. Three 6-dimensional spaces S1, S2, S3
    for (auto [name, exps] : vector<pair<string, vector<int>>>{
            {"S1={i,i^2,i^3}^perp(RS6)", {1,2,3}},
            {"S2={i,i^6,i^2}^perp",      {1,6,2}},
            {"S3={i,i^6,i^8}^perp",      {1,6,8}}}) {
        vector<Col> cs;
        for (size_t i = 0; i < all_v.size(); i++) {
            bool ok = true;
            for (int e : exps) if (dot(all_v[i], pow_h(e))) { ok = false; break; }
            if (ok) cs.push_back(all_col[i]);
        }
        auto [din, rk] = check_cols_id(cs);
        cout << "SIXSPACE " << name << " nv=" << cs.size() << " nz_rk=" << rk << " diag_in=" << din << "\n";
    }

    // 4. Exhaustive check of ALL projective lines through id with >= 3 permutation rays
    {
        int l3 = 0, l4 = 0, l5 = 0, hits = 0, maxr = 0, maxc = 0;
        for (const auto& y : all_perms) {
            if (y == idv) continue;
            vector<V> lr = {idv, y};
            for (int t = 1; t < P; t++) {
                V z{}; int mask = 0; bool ok = true;
                for (int i = 0; i < P; i++) {
                    z[i] = (idv[i] + t * y[i]) % P;
                    if (mask >> z[i] & 1) { ok = false; break; }
                    mask |= 1 << z[i];
                }
                if (ok) {
                    int inv = inv_tab[z[1]];
                    for (int i = 0; i < P; i++) z[i] = (z[i] * inv) % P;
                    lr.push_back(z);
                }
            }
            if (lr.size() < 3) continue;
            sort(lr.begin(), lr.end());
            lr.erase(unique(lr.begin(), lr.end()), lr.end());
            if (lr[1] != y) continue;
            int nr = (int)lr.size();
            maxr = max(maxr, nr);
            if (nr == 3) l3++; else if (nr == 4) l4++; else if (nr == 5) l5++;
            vector<Col> cs;
            for (int c = 2; c <= 5; c++) {
                V vv{}; for (int i = 0; i < P; i++) vv[i] = (c * idv[i]) % P;
                cs.push_back(col_from_v(vv));
            }
            int k0 = 2; while (y[k0] == k0) k0++;
            for (int a = 1; a < nr; a++)
              for (int b = a; b < nr; b++) {
                  auto r1 = lr[a], r2 = lr[b];
                  int det = mod(r1[1] * r2[k0] - r2[1] * r1[k0]); if (!det) continue;
                  int di = inv_tab[det];
                  int s1 = mod((2 * idv[1] * r2[k0] - 2 * idv[k0] * r2[1]) * di);
                  int s2 = mod((r1[1] * 2 * idv[k0] - r1[k0] * 2 * idv[1]) * di);
                  if (!s1 || !s2) continue;
                  bool eq = true;
                  for (int i = 0; i < P; i++)
                      if (mod(s1 * r1[i] + s2 * r2[i]) != mod(2 * idv[i])) { eq = false; break; }
                  if (!eq) continue;
                  V diff{}; for (int i = 0; i < P; i++) diff[i] = mod(s1 * r1[i] - s2 * r2[i]);
                  if (all_of(diff.begin(), diff.end(), [](uint8_t z){ return !z; })) continue;
                  cs.push_back(col_from_v(diff));
              }
            maxc = max(maxc, (int)cs.size());
            if (check_cols_id(cs).first) hits++;
        }
        cout << "LINES_EXHAUSTIVE max_rays=" << maxr << " max_cols=" << maxc
             << " l3=" << l3 << " l4=" << l4 << " l5=" << l5 << " diag_in_hits=" << hits << "\n";
    }

    // 5. All 5 AGL(1,11)-orbit reps of the 133 Rang-7 extensions of RS_6 (Jacobi iterative MIN)
    {
        V p1 = pow_h(1), p2 = pow_h(2), p3 = pow_h(3);
        auto add_b = [&](int a1, int a2, int a3) {
            V h{}; for (int i = 0; i < P; i++) h[i] = mod(a1 * p1[i] + a2 * p2[i] + a3 * p3[i]);
            return h;
        };
        for (auto [name, c7, c8, c9] : vector<tuple<string,int,int,int>>{
                {"RS6+i^7(1)",       1, 0, 0},
                {"RS6+i^8(11)",      0, 1, 0},
                {"RS6+i^9(11)",      0, 0, 1},
                {"RS6+i^9+i^7(55)",  1, 0, 1},
                {"RS6+i^9+2i^7(55)", 2, 0, 1}}) {
            V h1, h2;
            if (c9 == 1) { h1 = add_b(mod(-c8), 1, 0); h2 = add_b(mod(-c7), 0, 1); }
            else if (c8 == 1) { h1 = add_b(1, 0, 0); h2 = add_b(0, mod(-c7), 1); }
            else { h1 = add_b(1, 0, 0); h2 = add_b(0, 1, 0); }
            auto [R, r1, fin, rnd] = test_iterative_jacobi(h1, h2);
            cout << "RS6_EXT " << name << " R=" << R << " r1=" << r1 << " final=" << fin << " rounds=" << rnd << "\n";
        }
    }

    // 6. All 508 Z_5-invariant Rang-7 spaces through id (and iterative MIN on all 50 hits)
    {
        vector<vector<V>> E(5);
        vector<vector<string>> EL(5);
        E[0].push_back(pow_h(5)); EL[0].push_back("i^5");
        E[4].push_back(pow_h(4)); EL[4].push_back("i^4");
        for (int k = 1; k <= 3; k++) {
            V pk = pow_h(k), pk5 = pow_h(k + 5);
            for (int t = 0; t < P; t++) {
                V h{}; for (int i = 0; i < P; i++) h[i] = (pk[i] + t * pk5[i]) % P;
                E[k].push_back(h);
                EL[k].push_back(t == 0 ? "i^" + to_string(k) : "i^" + to_string(k) + "+" + to_string(t) + "i^" + to_string(k + 5));
            }
            E[k].push_back(pk5); EL[k].push_back("i^" + to_string(k + 5));
        }
        int tot = 0, def = 0, nhits = 0, rad_hits = 0, s1_hits = 0, s2_hits = 0, s3_hits = 0;
        int iter_nz = 0;
        auto is_in_span = [&](const V& v, const vector<V>& basis) -> bool {
            vector<V> bs = basis;
            int r0 = rank_f11_mod1(bs);
            bs.push_back(v);
            return rank_f11_mod1(bs) == r0;
        };
        auto proc = [&](const string& lbl, const V& h1, const V& h2) {
            tot++;
            auto [din, nv, rk] = check_space_id(h1, h2);
            if (rk < nv) def++;
            if (!din) return;
            nhits++;
            bool is_rad = is_in_span(idv, {h1, h2});
            bool in_s1 = is_in_span(h1, {pow_h(1), pow_h(2), pow_h(3)}) && is_in_span(h2, {pow_h(1), pow_h(2), pow_h(3)});
            bool in_s2 = is_in_span(h1, {pow_h(1), pow_h(6), pow_h(2)}) && is_in_span(h2, {pow_h(1), pow_h(6), pow_h(2)});
            bool in_s3 = is_in_span(h1, {pow_h(1), pow_h(6), pow_h(8)}) && is_in_span(h2, {pow_h(1), pow_h(6), pow_h(8)});
            if (is_rad) rad_hits++;
            else if (in_s1) s1_hits++;
            else if (in_s2) s2_hits++;
            else if (in_s3) s3_hits++;
            else cout << "UNCLASSIFIED Z5 HIT: " << lbl << "\n";
            bool full_iter = (getenv("FULL_ITER") != nullptr && string(getenv("FULL_ITER")) == "1");
            bool is_rep = (lbl == "E1" || lbl == "i^1,i^5" || lbl == "i^1,i^4" ||
                           lbl == "i^6,i^2" || lbl == "i^6,i^8" ||
                           lbl == "i^1+1i^6,i^2" || lbl == "i^1+1i^6,i^8");
            if (full_iter || is_rep) {
                auto [R, r1, fin, rnd] = test_iterative_jacobi(h1, h2);
                if (fin > 0) iter_nz++;
                cout << "Z5_HIT " << lbl << " nv=" << nv << " rk=" << rk << " R=" << R << " r1=" << r1
                     << " final=" << fin << " rnd=" << rnd
                     << " cls=" << (is_rad ? "RAD" : in_s1 ? "S1" : in_s2 ? "S2" : in_s3 ? "S3" : "OTHER") << "\n";
            } else {
                cout << "Z5_HIT " << lbl << " nv=" << nv << " rk=" << rk
                     << " cls=" << (is_rad ? "RAD" : in_s1 ? "S1" : in_s2 ? "S2" : in_s3 ? "S3" : "OTHER") << "\n";
            }
        };
        for (int k = 1; k <= 3; k++)
            proc("E" + to_string(k), pow_h(k), pow_h(k + 5));
        for (int a = 0; a < 5; a++)
          for (int b = a + 1; b < 5; b++)
            for (int ia = 0; ia < (int)E[a].size(); ia++)
              for (int ib = 0; ib < (int)E[b].size(); ib++)
                  proc(EL[a][ia] + "," + EL[b][ib], E[a][ia], E[b][ib]);
        cout << "Z5_SUMMARY total=" << tot << " nz_def=" << def << " hits=" << nhits
             << " rad=" << rad_hits << " S1=" << s1_hits << " S2=" << s2_hits << " S3=" << s3_hits
             << " iter_nonzero=" << iter_nz << "\n";
    }

    // 7. Exhaustive scan of ALL 16,226 Rang-7 spaces containing U_odd(0)
    {
        V ev[4];
        for (int t = 1; t <= 4; t++) { V h{}; h[t] = 1; h[P - t] = 1; h[0] = 9; ev[t - 1] = h; }
        int tot = 0, def = 0, nhits = 0, max_nv = 0;
        for (int i = 0; i < 4; i++)
          for (int j = i + 1; j < 4; j++) {
              vector<pair<int,int>> fp;
              for (int c = i + 1; c < 4; c++) if (c != j) fp.push_back({0, c});
              for (int c = j + 1; c < 4; c++) fp.push_back({1, c});
              int total = 1; for (size_t k = 0; k < fp.size(); k++) total *= P;
              for (int code = 0; code < total; code++) {
                  array<int,4> u{}, v{}; u[i] = 1; v[j] = 1;
                  int tmp = code;
                  for (size_t k = 0; k < fp.size(); k++) {
                      int val = tmp % P; tmp /= P;
                      if (fp[k].first == 0) u[fp[k].second] = val; else v[fp[k].second] = val;
                  }
                  V h1{}, h2{};
                  for (int q = 0; q < P; q++) {
                      int s1 = 0, s2 = 0;
                      for (int t = 0; t < 4; t++) { s1 += u[t] * ev[t][q]; s2 += v[t] * ev[t][q]; }
                      h1[q] = s1 % P; h2[q] = s2 % P;
                  }
                  tot++;
                  auto [din, nv, rk] = check_space_id(h1, h2);
                  max_nv = max(max_nv, nv);
                  if (rk < nv) def++;
                  if (din) {
                      nhits++;
                      cout << "UODD0_HIT h1=" << show_v(h1) << " h2=" << show_v(h2) << " nv=" << nv << " rk=" << rk << "\n";
                  }
              }
          }
        cout << "UODD0_SUMMARY total=" << tot << " max_nv=" << max_nv << " nz_def=" << def << " hits=" << nhits << "\n";
    }

    // 8. Exhaustive scan of ALL 3-sparse normal pairs (up to shift: 6390 pairs)
    {
        vector<V> sp3;
        for (int i = 0; i < P; i++)
          for (int j = i + 1; j < P; j++)
            for (int k = j + 1; k < P; k++) {
                V h{}; h[i] = mod(j - k); h[j] = mod(k - i); h[k] = mod(i - j);
                sp3.push_back(h);
            }
        int tot = 0, def = 0, nhits = 0, max_nv = 0;
        for (size_t a = 0; a < sp3.size(); a++) {
            if (sp3[a][0] == 0) continue;
            for (size_t b = 0; b < sp3.size(); b++) {
                if (b == a) continue;
                if (sp3[b][0] != 0 && b < a) continue;
                tot++;
                auto [din, nv, rk] = check_space_id(sp3[a], sp3[b]);
                max_nv = max(max_nv, nv);
                if (rk < nv) def++;
                if (din) nhits++;
            }
        }
        cout << "SP3_SUMMARY total=" << tot << " max_nv=" << max_nv << " nz_def=" << def << " hits=" << nhits << "\n";
    }

    // 9. Controlled random samples (fixed seeds)
    auto make_h = [&](const array<int, 8>& p) {
        V h{}; int s0 = 0, s1 = 0;
        for (int k = 0; k < 8; k++) { int i = k + 3; h[i] = p[k] % P; s0 += h[i]; s1 += i * h[i]; }
        s0 %= P; s1 %= P; h[2] = mod(s0 - s1); h[1] = mod(s1 - 2 * s0); return h;
    };
    {
        mt19937_64 rng(42);
        int tot = 0, def = 0, nhits = 0, min_nv = 1e9, max_nv = 0;
        for (int t = 0; t < 20000; t++) {
            array<int, 8> p1, p2;
            for (int k = 0; k < 8; k++) { p1[k] = rng() % P; p2[k] = rng() % P; }
            V h1 = make_h(p1), h2 = make_h(p2);
            int piv = -1; for (int i = 0; i < P; i++) if (h1[i]) { piv = i; break; }
            if (piv < 0) continue;
            int fac = mod(h2[piv] * inv_tab[h1[piv]]);
            bool indep = false;
            for (int i = 0; i < P; i++) if (mod(h2[i] - fac * h1[i])) { indep = true; break; }
            if (!indep) continue;
            auto [din, nv, rk] = check_space_id(h1, h2);
            tot++; min_nv = min(min_nv, nv); max_nv = max(max_nv, nv);
            if (rk < nv) def++;
            if (din) nhits++;
        }
        cout << "RAND_GEN_SUMMARY seed=42 total=" << tot << " nv=" << min_nv << ".." << max_nv
             << " nz_def=" << def << " hits=" << nhits << "\n";
    }
    {
        mt19937_64 rng(2027);
        int tot = 0, def = 0, nhits = 0, min_nv = 1e9, max_nv = 0;
        int full_scans = 0, full_nonzero_fp = 0;
        bool full_iter = (getenv("FULL_ITER") != nullptr && string(getenv("FULL_ITER")) == "1");
        int max_full = full_iter ? 30 : 3;
        for (int t = 0; t < 2000; t++) {
            array<int, 8> p; for (int k = 0; k < 8; k++) p[k] = rng() % P;
            V g = make_h(p);
            int fac = g[1]; bool indep = false;
            for (int i = 0; i < P; i++) if (mod(g[i] - fac * idv[i])) { indep = true; break; }
            if (!indep) continue;
            auto [din, nv, rk] = check_space_id(idv, g);
            tot++; min_nv = min(min_nv, nv); max_nv = max(max_nv, nv);
            if (rk < nv) def++;
            if (din) nhits++;
            if (full_scans < max_full) {
                full_scans++;
                auto [R, r1, fin, rnd] = test_iterative_jacobi(idv, g);
                if (fin > 0 || r1 > 1) full_nonzero_fp++;
            }
        }
        cout << "RAND_RAD_SUMMARY seed=2027 total=" << tot << " nv=" << min_nv << ".." << max_nv
             << " nz_def=" << def << " hits=" << nhits
             << " full_scans=" << full_scans << " full_gt1_or_fp=" << full_nonzero_fp << "\n";
    }
    return 0;
}
