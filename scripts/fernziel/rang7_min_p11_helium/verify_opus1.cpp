#include <bits/stdc++.h>
using namespace std;

// Independent C++17 verification of Opus covering space 1 (06AAA784092, 904893A3A37):
// 1. All 2992 normalized permutation rays (x[0]=0, x[1]=1).
// 2. Full MIN diagonal test over F_11 (independent from Dot's phase.cpp).
// 3. Full column rank check of M_{!=0} over F_11.

static constexpr int P = 11;
static constexpr int NROWS = 55 * 6;
using V = array<int, P>;

inline int mod(int a) { a %= P; return a < 0 ? a + P : a; }
static int inv_tab[P];
static V parse_v(const string& s) {
    V a{}; for (int i = 0; i < P; i++) a[i] = (s[i] == 'A' ? 10 : s[i] - '0'); return a;
}
inline int dot(const V& a, const V& b) {
    int s = 0; for (int i = 0; i < P; i++) s += a[i] * b[i]; return s % P;
}
inline bitset<NROWS> col_mask(const V& a, const V& b) {
    bitset<NROWS> c; int r = 0;
    for (int i = 0; i < P; i++)
        for (int j = 0; j < i; j++) {
            int d = mod(a[i] - a[j] - b[i] + b[j]);
            c.set(r + min(d, P - d)); r += 6;
        }
    return c;
}

static bool test_span(const vector<bitset<NROWS>>& cols, bool skip_d0, bool check_diag) {
    static uint8_t piv[NROWS][NROWS];
    static bool has[NROWS];
    memset(has, 0, sizeof(has));
    for (const auto& cm : cols) {
        uint8_t a[NROWS] = {};
        for (int r = 0; r < 55; r++)
            for (int d = skip_d0 ? 1 : 0; d < 6; d++)
                if (cm.test(r * 6 + d)) { a[r * 6 + d] = 1; break; }
        bool ins = false;
        for (int k = 0; k < NROWS; k++) {
            uint8_t ak = a[k]; if (!ak) continue;
            if (!has[k]) {
                uint8_t iv = inv_tab[ak];
                for (int l = k; l < NROWS; l++) piv[k][l] = (a[l] * iv) % P;
                has[k] = true; ins = true; break;
            }
            for (int l = k; l < NROWS; l++) if (piv[k][l]) a[l] = mod(a[l] - ak * piv[k][l]);
        }
        if (!check_diag && !ins) return false;
    }
    if (!check_diag) return true;
    uint8_t a[NROWS] = {};
    for (int r = 0; r < 55; r++) a[r * 6] = 1;
    for (int k = 0; k < NROWS; k++) {
        uint8_t ak = a[k]; if (!ak) continue;
        if (!has[k]) return false;
        for (int l = k; l < NROWS; l++) if (piv[k][l]) a[l] = mod(a[l] - ak * piv[k][l]);
    }
    return true;
}

int main() {
    for (int a = 1; a < P; a++) for (int b = 1; b < P; b++) if (a * b % P == 1) inv_tab[a] = b;
    V h1 = parse_v("06AAA784092"), h2 = parse_v("904893A3A37");
    vector<V> rays;
    V x{}; x[0] = 0; x[1] = 1;
    array<int, 9> pm; iota(pm.begin(), pm.end(), 2);
    do {
        for (int k = 0; k < 9; k++) x[k + 2] = pm[k];
        if (dot(x, h1) == 0 && dot(x, h2) == 0) rays.push_back(x);
    } while (next_permutation(pm.begin(), pm.end()));
    assert(rays.size() == 2992);

    int killed = 0, full_nz = 0, lo = 1e9, hi = 0;
    for (const auto& a : rays) {
        // w = 2*a -> norm_w(2*a) == a since a[0]=0, a[1]=1
        int mult[P] = {}; for (int z : a) mult[z]++;
        array<int, 10> pos; iota(pos.begin(), pos.end(), 1);
        stable_sort(pos.begin(), pos.end(), [&](int u, int v) { return mult[a[u]] > mult[a[v]]; });
        vector<bitset<NROWS>> cols;
        V xx{}, yy{};
        auto dfs = [&](auto&& self, int k, int ux, int uy, int d1, int d2) -> void {
            if (k == 10) {
                if (d1 == 0 && d2 == 0 && xx < yy) {
                    assert(dot(xx, h1) == 0 && dot(xx, h2) == 0);
                    assert(dot(yy, h1) == 0 && dot(yy, h2) == 0);
                    cols.push_back(col_mask(xx, yy));
                }
                return;
            }
            int idx = pos[k], wi = a[idx], hv1 = h1[idx], hv2 = h2[idx];
            for (int v = 1; v < P; v++) {
                if (ux >> v & 1) continue;
                int b = mod(wi - v);
                if (uy >> b & 1) continue;
                xx[idx] = v; yy[idx] = b;
                self(self, k + 1, ux | (1 << v), uy | (1 << b), (d1 + v * hv1) % P, (d2 + v * hv2) % P);
            }
        };
        dfs(dfs, 0, 1, 1, 0, 0);
        int n = (int)cols.size();
        lo = min(lo, n); hi = max(hi, n);
        if (!test_span(cols, false, true)) killed++;
        if (test_span(cols, true, false)) full_nz++;
    }
    assert(killed == 2992 && full_nz == 2992);
    cout << "OPUS1_CPP_FULL: killed=" << killed << "/2992 offdiag_cols=" << lo << ".." << hi
         << " M_ne0_full_col_rank=" << full_nz << "/2992\n";
    return 0;
}
