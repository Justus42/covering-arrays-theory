// Independent C++17 verification of the DZ (Dreizentrenschranke) for type mixtures
// (|U_i|, |U_j|, |U_k|) in {2, 3}^3, using own F_49 arithmetic with generator-log tables
// and direct PG(2, 49) cross-ratio norm test (no code shared with Opus tri.cpp / independent.cpp).
//
// Usage: helium_dz_mix <nui> <nuj> <nuk>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <vector>

static int LOG[49], EXP[100], ADD[49][49], NEG[49], NORM[49];
static inline int mk(int a, int b) { return ((a % 7 + 7) % 7) + 7 * ((b % 7 + 7) % 7); }
static inline int mulraw(int x, int y) {
  int a = x % 7, b = x / 7, c = y % 7, d = y / 7;
  return ((a * c + 3 * b * d) % 7) + 7 * ((a * d + b * c) % 7);
}
static inline int mul(int x, int y) { return (x && y) ? EXP[LOG[x] + LOG[y]] : 0; }
static inline int inv(int x) { return EXP[48 - LOG[x]]; }
static inline int sub(int x, int y) { return ADD[x][NEG[y]]; }

static void init_gf() {
  for (int x = 0; x < 49; x++) {
    int a = x % 7, b = x / 7;
    NEG[x] = mk(-a, -b);
    NORM[x] = ((a * a - 3 * b * b) % 7 + 7) % 7;
    for (int y = 0; y < 49; y++) ADD[x][y] = mk(a + y % 7, b + y / 7);
  }
  int gen = -1;
  for (int c = 2; c < 49; c++) {
    int v = 1, k = 0;
    do { v = mulraw(v, c); k++; } while (v != 1);
    if (k == 48) { gen = c; break; }
  }
  int v = 1;
  for (int i = 0; i < 100; i++) {
    EXP[i] = v;
    if (i < 48) LOG[v] = i;
    v = mulraw(v, gen);
  }
}

// PG(1, 49): 0..48 finite, 49 = inf. Cross-ratio norm table CL[x][y][m].
static int CL[50][50][50];
static inline int det2(int a1, int a2, int b1, int b2) {
  return sub(mul(a1, b2), mul(a2, b1));
}
static void init_cl() {
  for (int x = 0; x < 50; x++) {
    int xu = (x == 49 ? 1 : x), xv = (x == 49 ? 0 : 1);
    for (int y = 0; y < 50; y++) {
      if (x == y) continue;
      int yu = (y == 49 ? 1 : y), yv = (y == 49 ? 0 : 1);
      int r = 0;
      while (r == x || r == y) r++;
      int ru = (r == 49 ? 1 : r), rv = (r == 49 ? 0 : 1);
      for (int m = 0; m < 50; m++) {
        if (m == x || m == y) { CL[x][y][m] = 0; continue; }
        int mu = (m == 49 ? 1 : m), mv = (m == 49 ? 0 : 1);
        int num = mul(det2(mu, mv, xu, xv), det2(ru, rv, yu, yv));
        int den = mul(det2(mu, mv, yu, yv), det2(ru, rv, xu, xv));
        CL[x][y][m] = NORM[mul(num, inv(den))];
      }
    }
  }
}

// For a given pair (x, y) and reference r = 49 (or any), circle class of p.
struct Form { int ax1, ax2, U; };
static inline bool in_sig(const Form& f, int p) {
  int c = CL[f.ax1][f.ax2][p];
  return c == 0 || ((f.U >> c) & 1);
}

// For a circle C (8 finite points), return all norm-circle axes pairs {x, y}
// via direct cross-ratio constancy check over all 1225 pairs (completely independent of Baer involution).
static inline int slope_idx(int dy, int dx) {
  return dx == 0 ? 49 : mul(dy, inv(dx));
}

int main(int argc, char** argv) {
  init_gf();
  init_cl();
  int nui = argc > 1 ? atoi(argv[1]) : 2;
  int nuj = argc > 2 ? atoi(argv[2]) : 2;
  int nuk = argc > 3 ? atoi(argv[3]) : 3;

  // Normalise using affine maps fixing infinity:
  //   Achsenform: axes (0, inf) [inf is axis]
  //   Kreisform:  axes (1, 2)  [inf is on circle with norm CL[1][2][49]]
  // Note: deliberately DIFFERENT Kreisform axes (1, 2) than Opus (-1, 0) and (2, 5)!
  auto build_forms = [&](int nu) {
    std::vector<Form> out;
    int c_inf = CL[1][2][49];
    for (int U = 0; U < 128; U += 2) {
      if (__builtin_popcount(U) != nu) continue;
      // Achsenform: scale norm so 1 in U
      if (U & 2) out.push_back({0, 49, U});
      // Kreisform: inf must be in Sigma -> c_inf in U
      if ((U >> c_inf) & 1) out.push_back({1, 2, U});
    }
    return out;
  };
  auto FI = build_forms(nui);
  auto FJ = build_forms(nuj);
  std::vector<int> UK;
  for (int U = 0; U < 128; U += 2) if (__builtin_popcount(U) == nuk) UK.push_back(U);

  // Precompute all 1225 unordered axis pairs
  std::vector<std::pair<int, int>> axp;
  for (int x = 0; x < 50; x++) for (int y = x + 1; y < 50; y++) axp.push_back({x, y});

  auto vcat = [](int c1, int c2) { return (c1 == 0 || c2 == 0) ? 0 : (c1 == c2 ? 1 : 2); };
  const char* nm = "ASD";
  int catmax[27];
  for (int i = 0; i < 27; i++) catmax[i] = -1;
  int globalmax = 0;
  long long total_k = 0;

  for (const auto& fi : FI) for (const auto& fj : FJ) {
    // Non-switched circles at i and j (as 64-bit masks on 0..48)
    uint64_t Ci[7] = {}, Cj[7] = {};
    int si[7] = {}, sj[7] = {};
    for (int p = 0; p < 49; p++) {
      int ci = CL[fi.ax1][fi.ax2][p];
      if (ci && !((fi.U >> ci) & 1)) { Ci[ci] |= 1ULL << p; si[ci]++; }
      int cj = CL[fj.ax1][fj.ax2][p];
      if (cj && !((fj.U >> cj) & 1)) { Cj[cj] |= 1ULL << p; sj[cj]++; }
    }
    // Extract 8-element arrays for each non-switched circle at j
    int cj_pts[7][8];
    for (int n = 1; n <= 6; n++) {
      if (!Cj[n]) continue;
      int t = 0;
      for (int a = 0; a < 49; a++) if ((Cj[n] >> a) & 1) cj_pts[n][t++] = a;
    }
    // All good (rho, tau, nj) entries: rho*Cj[nj] + tau == Ci[ni]
    struct Entry { int rho, tau, nj; };
    std::vector<Entry> ents;
    ents.reserve(128);
    for (int rho = 1; rho < 49; rho++) {
      for (int tau = 0; tau < 49; tau++) {
        for (int nj = 1; nj <= 6; nj++) {
          if (!Cj[nj]) continue;
          uint64_t img = 0;
          for (int t = 0; t < 8; t++) img |= 1ULL << ADD[mul(rho, cj_pts[nj][t])][tau];
          for (int ni = 1; ni <= 6; ni++) if (Ci[ni] == img) ents.push_back({rho, tau, nj});
        }
      }
    }
    // Sanity: exact 8 lines per circle pair
    int expected = (6 - nui) * (6 - nuj) * 8;
    if ((int)ents.size() != expected) {
      fprintf(stderr, "entry count mismatch: %zu vs %d\n", ents.size(), expected);
      return 2;
    }
    // Iterate third centre k = (a0, b0) with a0 in Sigma_j, b0 in Sigma_i
    for (int a0 = 0; a0 < 49; a0++) {
      if (!in_sig(fj, a0)) continue;
      for (int b0 = 0; b0 < 49; b0++) {
        if (!in_sig(fi, b0)) continue;
        total_k++;
        int ci_k = vcat(CL[fi.ax1][fi.ax2][49], CL[fi.ax1][fi.ax2][b0]);
        int cj_k = vcat(CL[fj.ax1][fj.ax2][49], CL[fj.ax1][fj.ax2][a0]);
        // Precompute projected 8-point Baer sublines not passing through k
        struct Proj { int lid; int pts[8]; };
        std::vector<Proj> projs;
        projs.reserve(ents.size());
        for (const auto& e : ents) {
          if (ADD[mul(e.rho, a0)][e.tau] == b0) continue;
          Proj pr;
          pr.lid = e.rho * 49 + e.tau;
          for (int t = 0; t < 8; t++) {
            int a = cj_pts[e.nj][t];
            int b = ADD[mul(e.rho, a)][e.tau];
            pr.pts[t] = slope_idx(sub(b, b0), sub(a, a0));
          }
          projs.push_back(pr);
        }
        // Direct check over all 1225 axis pairs (x, y) at k
        int best = 0;
        // Deduplicate per (pair, norm) via small scratch arrays
        for (const auto& ap : axp) {
          int x = ap.first, y = ap.second;
          const int* cl = CL[x][y];
          int c0 = cl[0], cinf = cl[49];
          int ck = vcat(c0, cinf);
          int cs[3] = {ci_k, cj_k, ck};
          std::sort(cs, cs + 3);
          int key = cs[0] * 9 + cs[1] * 3 + cs[2];
          // Collect (norm, lineid) hits for this axis pair
          int hline[256], hnorm[256], nh = 0;
          for (const auto& pr : projs) {
            int n0 = cl[pr.pts[0]];
            if (!n0) continue;
            bool ok = true;
            for (int t = 1; t < 8; t++) if (cl[pr.pts[t]] != n0) { ok = false; break; }
            if (ok) { hline[nh] = pr.lid; hnorm[nh] = n0; nh++; }
          }
          if (!nh) continue;
          for (int U : UK) {
            if (c0 && !((U >> c0) & 1)) continue;
            if (cinf && !((U >> cinf) & 1)) continue;
            // Count distinct lines whose norm is NOT in U
            int ls[256], nl = 0;
            for (int h = 0; h < nh; h++) if (!((U >> hnorm[h]) & 1)) ls[nl++] = hline[h];
            if (nl <= catmax[key] && nl <= best) continue;
            std::sort(ls, ls + nl);
            int cnt = (int)(std::unique(ls, ls + nl) - ls);
            if (cnt > best) best = cnt;
            if (cnt > catmax[key]) catmax[key] = cnt;
          }
        }
        if (best > globalmax) globalmax = best;
      }
    }
  }
  printf("HELIUM DZ (%d,%d,%d): forms=(%zu,%zu) total_k=%lld MAX=%d\n",
         nui, nuj, nuk, FI.size(), FJ.size(), total_k, globalmax);
  for (int q = 0; q < 27; q++) {
    if (catmax[q] >= 0) printf("cat %c%c%c max %d\n", nm[q / 9], nm[q / 3 % 3], nm[q % 3], catmax[q]);
  }
  return 0;
}
