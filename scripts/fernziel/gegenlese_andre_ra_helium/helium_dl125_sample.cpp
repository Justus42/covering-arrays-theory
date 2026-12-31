// Independent C++17 DL-test sampler for halving type {1,2,5}/{1,2,6} (own lists,
// own matrix arithmetic, own chart formula without 4x4 Gauss, own pair-orbit calculation,
// own Hopcroft-Karp/Kuhn Hall H/W filter, and own (DD*) backtracking search).
//
// Usage: helium_dl125_sample [step] [offset] [nofilter_step]
//   default: step=50 offset=0 nofilter_step=1000
// Checks:
//   1. Own AB/Q lists for {1,2,5}/{1,2,6}: 1011/40950 and 1407/154350, Q inverse-closed,
//      unique carrier subfield (24 hits), unambiguous axis flags.
//   2. Own explicit simultaneous PGL2(7) pair orbits: 6733647 directed, 6861 swap-fixed,
//      3370254 unordered.
//   3. Independent DL sample on every `step`-th unordered pair orbit (offset `offset`),
//      with Hall H/W filter; plus cross-check WITHOUT filter on every `nofilter_step`-th.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <climits>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <unordered_map>
#include <vector>

static constexpr int P = 7;
static constexpr int SZ = 49 * 49;
using M2 = std::array<int, 4>;
static const M2 I2 = {1, 0, 0, 1};

static inline int md(int x) { x %= P; return x < 0 ? x + P : x; }
static inline int enc(const M2& m) { return ((m[0] * P + m[1]) * P + m[2]) * P + m[3]; }
static inline M2 dec(int x) { return {x / 343, (x / 49) % P, (x / 7) % P, x % P}; }
static inline int det(const M2& m) { return md(m[0] * m[3] - m[1] * m[2]); }
static int INVP[P];
static inline M2 mm(const M2& a, const M2& b) {
  return {md(a[0] * b[0] + a[1] * b[2]), md(a[0] * b[1] + a[1] * b[3]),
          md(a[2] * b[0] + a[3] * b[2]), md(a[2] * b[1] + a[3] * b[3])};
}
static inline M2 msub(const M2& a, const M2& b) {
  return {md(a[0] - b[0]), md(a[1] - b[1]), md(a[2] - b[2]), md(a[3] - b[3])};
}
static inline M2 minv(const M2& a) {
  int d = INVP[det(a)];
  return {md(a[3] * d), md(-a[1] * d), md(-a[2] * d), md(a[0] * d)};
}
static inline int nrm(int f) { int a = f % P, b = f / P; return md(a * a - 3 * b * b); }

struct VH {
  size_t operator()(const std::vector<int>& v) const {
    size_t h = 1469598103934665603ULL;
    for (int x : v) { h ^= (size_t)x + 0x9e3779b97f4a7c15ULL; h *= 1099511628211ULL; }
    return h;
  }
};

static uint16_t DIVM[SZ][SZ]; // DIVM[a][b] = b * a^-1
static uint16_t DIFF[SZ][SZ]; // DIFF[a][b] = a - b
static bool INVOK[SZ];

struct Row { uint8_t ai, bi, qi, g; uint16_t a, b; };

// Kuhn bipartite matching on 48x48
static int max_match(const std::vector<Row>& R, int proj, bool only_zero) {
  uint64_t adj[48] = {};
  for (const auto& r : R) {
    if (only_zero && r.g) continue;
    int u = (proj == 2) ? r.bi : r.ai;
    int v = (proj == 0) ? r.bi : r.qi;
    adj[u] |= 1ULL << v;
  }
  int mt[48];
  std::fill(mt, mt + 48, -1);
  auto aug = [&](auto&& self, int u, uint64_t& vis) -> bool {
    uint64_t m = adj[u] & ~vis;
    while (m) {
      int v = __builtin_ctzll(m);
      m &= m - 1;
      vis |= 1ULL << v;
      if (mt[v] < 0 || self(self, mt[v], vis)) { mt[v] = u; return true; }
    }
    return false;
  };
  int res = 0;
  for (int u = 0; u < 48; u++) {
    if (!adj[u]) continue;
    uint64_t vis = 0;
    if (aug(aug, u, vis)) res++;
  }
  return res;
}

static bool pass_H(const std::vector<Row>& R) {
  return max_match(R, 0, false) >= 46 && max_match(R, 1, false) >= 46 && max_match(R, 2, false) >= 46;
}
static bool pass_W(const std::vector<Row>& R) {
  return max_match(R, 0, true) >= 35 && max_match(R, 1, true) >= 35 && max_match(R, 2, true) >= 35;
}

struct Solver {
  std::vector<Row> R;
  std::vector<int> chosen;
  long long nodes = 0, lim = 200000;
  bool capped = false;
  static inline bool dd_ok(const Row& x, const Row& y, const Row& z) {
    int A = DIFF[x.a][z.a], B = DIFF[y.a][z.a];
    int X = DIFF[x.b][z.b], Y = DIFF[y.b][z.b];
    return INVOK[DIFF[DIVM[A][X]][DIVM[B][Y]]];
  }
  bool dfs(const std::vector<int>& act, std::array<uint64_t, 3> used, std::array<int, 3> skip, int gcnt) {
    if (++nodes > lim) { capped = true; return false; }
    if (gcnt > 11) return false;
    if (chosen.size() == 46) return true;
    static thread_local std::vector<int> bk[144];
    for (auto& v : bk) v.clear();
    for (int id : act) {
      const Row& r = R[id];
      bk[r.ai].push_back(id);
      bk[48 + r.bi].push_back(id);
      bk[96 + r.qi].push_back(id);
    }
    int best = -1, bs = INT_MAX, fa = 0, fb = 0;
    for (int j = 0; j < 144; j++) {
      int c = j / 48, idx = j % 48;
      if ((used[c] >> idx) & 1) continue;
      if (bk[j].empty()) {
        if (skip[c] == 2) return false;
        skip[c]++;
        used[c] |= 1ULL << idx;
        continue;
      }
      if (c < 2) {
        bool allg = true;
        for (int id : bk[j]) allg &= (R[id].g != 0);
        if (allg) (c == 0 ? fa : fb)++;
      }
      int d = (int)bk[j].size() + (skip[c] < 2 ? 1 : 0);
      if (d < bs) { bs = d; best = j; }
    }
    if (gcnt + std::max(fa - (2 - skip[0]), fb - (2 - skip[1])) > 11) return false;
    if (best < 0) return false;
    int c = best / 48, idx = best % 48;
    std::vector<int> opts = bk[best];
    for (int id : opts) {
      const Row& r = R[id];
      std::vector<int> nx;
      nx.reserve(act.size());
      for (int id2 : act) {
        const Row& t = R[id2];
        if (r.ai == t.ai || r.bi == t.bi || r.qi == t.qi) continue;
        bool ok = true;
        for (int z : chosen) if (!dd_ok(r, t, R[z])) { ok = false; break; }
        if (ok) nx.push_back(id2);
      }
      chosen.push_back(id);
      auto u2 = used;
      u2[0] |= 1ULL << r.ai;
      u2[1] |= 1ULL << r.bi;
      u2[2] |= 1ULL << r.qi;
      if (dfs(nx, u2, skip, gcnt + r.g)) return true;
      chosen.pop_back();
      if (capped) return false;
    }
    if (skip[c] < 2) {
      std::vector<int> nx;
      for (int id2 : act) {
        const Row& t = R[id2];
        int k = (c == 0) ? t.ai : (c == 1 ? t.bi : t.qi);
        if (k != idx) nx.push_back(id2);
      }
      used[c] |= 1ULL << idx;
      skip[c]++;
      if (dfs(nx, used, skip, gcnt)) return true;
    }
    return false;
  }
  bool run(int one) {
    int fx = -1;
    for (size_t i = 0; i < R.size(); i++) if (R[i].a == one) { assert(fx < 0 && R[i].b == one); fx = (int)i; }
    assert(fx >= 0);
    const Row r0 = R[fx];
    std::vector<int> act;
    for (size_t i = 0; i < R.size(); i++) {
      const Row& r = R[i];
      if (r.ai != r0.ai && r.bi != r0.bi && r.qi != r0.qi) act.push_back((int)i);
    }
    chosen = {fx};
    return dfs(act, {1ULL << r0.ai, 1ULL << r0.bi, 1ULL << r0.qi}, {0, 0, 0}, 1);
  }
};

int main(int argc, char** argv) {
  int step = argc > 1 ? atoi(argv[1]) : 50;
  int offset = argc > 2 ? atoi(argv[2]) : 0;
  int nf_step = argc > 3 ? atoi(argv[3]) : 1000;

  INVP[0] = 0;
  for (int x = 1; x < P; x++) for (int y = 1; y < P; y++) if (md(x * y) == 1) INVP[x] = y;
  std::vector<int> GL, PGL;
  for (int i = 0; i < SZ; i++) {
    M2 m = dec(i);
    if (det(m)) {
      INVOK[i] = true;
      GL.push_back(i);
      for (int k = 0; k < 4; k++) if (m[k]) { if (m[k] == 1) PGL.push_back(i); break; }
    }
  }
  assert(GL.size() == 2016 && PGL.size() == 336);
  for (int a = 0; a < SZ; a++) for (int b = 0; b < SZ; b++) DIFF[a][b] = (uint16_t)enc(msub(dec(a), dec(b)));
  for (int a : GL) {
    M2 ai = minv(dec(a));
    for (int b : GL) DIVM[a][b] = (uint16_t)enc(mm(dec(b), ai));
  }
  int one = enc(I2);

  // Build conjugation permutations of PGL2(7) on GL2(7)
  std::vector<std::array<int, SZ>> perms(336);
  for (size_t g = 0; g < 336; g++) {
    M2 a = dec(PGL[g]), ai = minv(a);
    for (int x : GL) perms[g][x] = enc(mm(mm(a, dec(x)), ai));
  }
  // Inverse map on PGL indices
  std::vector<int> invg(336, -1);
  int test_pts[3] = {one, enc({1, 1, 0, 1}), enc({1, 0, 1, 1})};
  for (int g = 0; g < 336; g++) {
    for (int h = 0; h < 336; h++) {
      if (perms[h][perms[g][test_pts[0]]] == test_pts[0] &&
          perms[h][perms[g][test_pts[1]]] == test_pts[1] &&
          perms[h][perms[g][test_pts[2]]] == test_pts[2]) { invg[g] = h; break; }
    }
    assert(invg[g] >= 0);
  }

  // 21 F49 subfields of M2(F7)
  std::vector<std::bitset<SZ>> fbs;
  {
    std::set<std::vector<int>> seen;
    for (int g : GL) {
      M2 T = dec(g);
      if (mm(T, T) != M2{3, 0, 0, 3}) continue;
      std::vector<int> f;
      for (int a = 0; a < P; a++) for (int b = 0; b < P; b++) if (a || b)
        f.push_back(enc({md(a + b * T[0]), md(b * T[1]), md(b * T[2]), md(a + b * T[3])}));
      std::sort(f.begin(), f.end());
      if (seen.insert(f).second) {
        std::bitset<SZ> bs;
        for (int x : f) bs[x] = 1;
        fbs.push_back(bs);
      }
    }
  }
  assert(fbs.size() == 21);

  // Direct chart formula (without 4x4 Gauss) for {1,2,5}/{1,2,6}
  auto gen_lists = [&](bool qmode) {
    std::vector<std::set<int>> sels = qmode ? std::vector<std::set<int>>{{1, 2, 5}}
                                            : std::vector<std::set<int>>{{1, 2, 5}, {1, 2, 6}};
    std::map<std::vector<int>, int> base;
    for (const auto& sel : sels) {
      // Spread components 0..48 (graphs), 49 = inf
      std::vector<M2> S(49);
      for (int f = 0; f < 49; f++) {
        int a = f % P, b = f / P;
        bool anti = (f > 0) && !sel.count(nrm(f));
        S[f] = anti ? M2{a, md(-3 * b), b, md(-a)} : M2{a, md(3 * b), b, a};
      }
      // Carrier components (or all for Q)
      std::vector<int> non = {0, 49}, first = {0, 49};
      std::set<int> sn;
      for (int f = 1; f < 49; f++) {
        if (qmode || sel.count(nrm(f))) {
          non.push_back(f);
          if (sn.insert(nrm(f)).second) first.push_back(f);
        }
      }
      for (int u : first) for (int v : non) {
        if (u == v) continue;
        std::vector<std::pair<int, M2>> C;
        C.reserve(48);
        for (int k = 0; k < 50; k++) {
          if (k == u || k == v) continue;
          M2 r;
          if (u == 49) r = minv(msub(S[k], S[v]));
          else if (v == 49) r = msub(S[k], S[u]);
          else if (k == 49) r = {P - 1, 0, 0, P - 1};
          else {
            M2 x = mm(minv(msub(S[u], S[v])), msub(S[k], S[v]));
            M2 y = mm(minv(msub(S[v], S[u])), msub(S[k], S[u]));
            r = mm(y, minv(x));
          }
          assert(det(r));
          C.push_back({k, r});
        }
        std::map<int, M2> Cm(C.begin(), C.end());
        for (int w : non) {
          if (w == u || w == v) continue;
          M2 wi = minv(Cm[w]);
          std::vector<int> L;
          L.reserve(48);
          for (const auto& kv : C) L.push_back(enc(mm(wi, kv.second)));
          std::sort(L.begin(), L.end());
          assert(L.size() == 48 && std::binary_search(L.begin(), L.end(), one));
          int fl = ((u == 0 || u == 49) ? 1 : 0) | ((v == 0 || v == 49) ? 2 : 0);
          base[L] |= 1 << fl;
        }
      }
    }
    std::unordered_map<std::vector<int>, int, VH> idx;
    std::vector<std::vector<int>> reps, allv;
    std::vector<int> rflags, orbof;
    for (const auto& kv : base) {
      auto it = idx.find(kv.first);
      if (it != idx.end()) { rflags[orbof[it->second]] |= kv.second; continue; }
      std::vector<std::vector<int>> orb;
      orb.reserve(336);
      for (int g = 0; g < 336; g++) {
        std::vector<int> W(48);
        for (int t = 0; t < 48; t++) W[t] = perms[g][kv.first[t]];
        std::sort(W.begin(), W.end());
        orb.push_back(std::move(W));
      }
      std::sort(orb.begin(), orb.end());
      orb.erase(std::unique(orb.begin(), orb.end()), orb.end());
      int o = (int)reps.size();
      reps.push_back(orb[0]);
      rflags.push_back(kv.second);
      for (auto& W : orb) {
        idx[W] = (int)allv.size();
        allv.push_back(std::move(W));
        orbof.push_back(o);
      }
    }
    // Sort allv canonically
    std::vector<int> perm(allv.size());
    for (size_t i = 0; i < perm.size(); i++) perm[i] = (int)i;
    std::sort(perm.begin(), perm.end(), [&](int a, int b) { return allv[a] < allv[b]; });
    std::vector<std::vector<int>> sorted_all(allv.size());
    std::vector<int> sorted_flags(allv.size());
    for (size_t i = 0; i < perm.size(); i++) {
      sorted_all[i] = std::move(allv[perm[i]]);
      sorted_flags[i] = rflags[orbof[perm[i]]];
    }
    return std::make_tuple(reps, sorted_all, sorted_flags, rflags);
  };

  auto [AB_reps, AB, AB_flags, AB_rflags] = gen_lists(false);
  auto [Q_reps, Q, Q_flags, Q_rflags] = gen_lists(true);
  int na = (int)AB_reps.size(), nb = (int)AB.size(), nq = (int)Q.size();
  assert(na == 1011 && nb == 40950 && (int)Q_reps.size() == 1407 && nq == 154350);
  int amb = 0;
  for (int f : AB_rflags) if (__builtin_popcount(f) > 1) amb++;
  assert(amb == 0);
  // Check Q inverse-closed
  std::unordered_map<std::vector<int>, int, VH> qidx;
  qidx.reserve(nq * 2);
  for (int i = 0; i < nq; i++) qidx[Q[i]] = i;
  for (int i = 0; i < nq; i++) {
    std::vector<int> V(48);
    for (int t = 0; t < 48; t++) V[t] = enc(minv(dec(Q[i][t])));
    std::sort(V.begin(), V.end());
    assert(qidx.count(V));
  }
  printf("LISTS {1,2,5}/{1,2,6}: AB %d/%d (amb=%d), Q %zu/%d (inv-closed=1) OK\n",
         na, nb, amb, Q_reps.size(), nq);

  // Carrier subfield of every AB list
  std::vector<int> bf(nb, -1);
  for (int i = 0; i < nb; i++) {
    std::bitset<SZ> bs;
    for (int x : AB[i]) bs[x] = 1;
    for (int j = 0; j < 21; j++) {
      if ((bs & fbs[j]).count() == 24) { assert(bf[i] < 0); bf[i] = j; }
    }
    assert(bf[i] >= 0);
  }

  // Exact simultaneous pair orbits
  std::unordered_map<std::vector<int>, int, VH> abidx;
  abidx.reserve(nb * 2);
  for (int i = 0; i < nb; i++) abidx[AB[i]] = i;
  std::vector<std::vector<int>> act(336, std::vector<int>(nb));
  for (int g = 0; g < 336; g++) {
    for (int i = 0; i < nb; i++) {
      std::vector<int> W(48);
      for (int t = 0; t < 48; t++) W[t] = perms[g][AB[i][t]];
      std::sort(W.begin(), W.end());
      act[g][i] = abidx.at(W);
    }
  }
  std::vector<int> repidx(na);
  for (int r = 0; r < na; r++) repidx[r] = abidx.at(AB_reps[r]);
  std::vector<int> orb(nb, -1), tog(nb, -1);
  std::vector<std::vector<int>> stab(na);
  for (int r = 0; r < na; r++) {
    for (int g = 0; g < 336; g++) {
      int j = act[g][repidx[r]];
      if (j == repidx[r]) stab[r].push_back(g);
      if (orb[j] < 0) { orb[j] = r; tog[j] = invg[g]; }
      else assert(orb[j] == r);
    }
  }
  auto canon = [&](int r, int j) {
    int m = j;
    for (int g : stab[r]) m = std::min(m, act[g][j]);
    return m;
  };
  long long directed = 0, sym = 0, unord = 0;
  std::vector<std::pair<int, int>> sample_pairs;
  std::vector<std::pair<int, int>> nf_pairs;
  for (int r = 0; r < na; r++) {
    for (int j = 0; j < nb; j++) {
      if (canon(r, j) != j) continue;
      directed++;
      int r2 = orb[j], j2 = canon(r2, act[tog[j]][repidx[r]]);
      bool keep = false;
      if (r2 == r && j2 == j) { sym++; keep = true; }
      else if (std::make_pair(r, j) < std::make_pair(r2, j2)) keep = true;
      if (keep) {
        if ((unord % step) == offset) sample_pairs.emplace_back(repidx[r], j);
        if ((unord % nf_step) == 0) nf_pairs.emplace_back(repidx[r], j);
        unord++;
      }
    }
  }
  assert(directed == 6733647 && sym == 6861 && unord == 3370254);
  printf("ORBITS {1,2,5}/{1,2,6}: directed=%lld swap-fixed=%lld unordered=%lld OK\n",
         directed, sym, unord);

  // Bit-sliced Q-coverage index
  int nw = (nq + 63) / 64;
  std::vector<uint64_t> cw((size_t)nw * SZ, 0);
  for (int k = 0; k < nq; k++) for (int x : Q[k]) cw[(size_t)x * nw + (k >> 6)] |= 1ULL << (k & 63);

  auto run_batch = [&](const std::vector<std::pair<int, int>>& pairs, bool use_hw, const char* label) {
    std::vector<uint64_t> L0(nw), L1(nw), L2(nw);
    std::vector<int> cntc(SZ), startc(SZ + 1);
    std::vector<std::pair<uint8_t, uint8_t>> prods(48 * 48);
    long long st_pairs = 0, st_pq = 0, st_K = 0, st_F1 = 0, st_H = 0, st_W = 0, st_srch = 0;
    long long st_nodes = 0, st_pass = 0, st_cap = 0, st_bug = 0;
    for (auto [ia, jb] : pairs) {
      st_pairs++;
      const auto& a = AB[ia];
      const auto& b = AB[jb];
      std::fill(cntc.begin(), cntc.end(), 0);
      auto ok = [&](int x, int y) {
        if ((a[x] == one) != (b[y] == one)) return -1;
        int c = DIVM[a[x]][b[y]];
        if (c == one && a[x] != one) return -1;
        return c;
      };
      for (int x = 0; x < 48; x++) for (int y = 0; y < 48; y++) { int c = ok(x, y); if (c >= 0) cntc[c]++; }
      startc[0] = 0;
      for (int c = 0; c < SZ; c++) startc[c + 1] = startc[c] + cntc[c];
      std::vector<int> pos(startc.begin(), startc.end() - 1);
      for (int x = 0; x < 48; x++) for (int y = 0; y < 48; y++) { int c = ok(x, y); if (c >= 0) prods[pos[c]++] = {(uint8_t)x, (uint8_t)y}; }
      std::fill(L0.begin(), L0.end(), ~0ULL);
      if (nq % 64) L0[nw - 1] = (1ULL << (nq % 64)) - 1;
      std::fill(L1.begin(), L1.end(), 0);
      std::fill(L2.begin(), L2.end(), 0);
      for (int x : GL) if (!cntc[x]) {
        const uint64_t* cc = &cw[(size_t)x * nw];
        for (int w = 0; w < nw; w++) {
          uint64_t m = cc[w];
          L2[w] = (L2[w] & ~m) | (L1[w] & m);
          L1[w] = (L1[w] & ~m) | (L0[w] & m);
          L0[w] &= ~m;
        }
      }
      std::vector<int> live;
      for (int w = 0; w < nw; w++) {
        uint64_t m = L0[w] | L1[w] | L2[w];
        while (m) { live.push_back(w * 64 + __builtin_ctzll(m)); m &= m - 1; }
      }
      if (live.empty()) continue;
      st_pq++;
      const auto& ga = fbs[bf[ia]];
      const auto& gb = fbs[bf[jb]];
      for (int k : live) {
        st_K++;
        Solver S;
        uint64_t ca = 0, cb = 0;
        for (int qi = 0; qi < 48; qi++) {
          int c = Q[k][qi];
          for (int t = startc[c]; t < startc[c + 1]; t++) {
            auto [x, y] = prods[t];
            S.R.push_back({x, y, (uint8_t)qi, (uint8_t)(ga[a[x]] && gb[b[y]]), (uint16_t)a[x], (uint16_t)b[y]});
            ca |= 1ULL << x;
            cb |= 1ULL << y;
          }
        }
        if (__builtin_popcountll(ca) < 46 || __builtin_popcountll(cb) < 46) continue;
        st_F1++;
        bool h = pass_H(S.R);
        if (h) st_H++;
        if (use_hw && !h) continue;
        bool w = pass_W(S.R);
        if (h && w) st_W++;
        if (use_hw && !w) continue;
        st_srch++;
        bool res = S.run(one);
        st_nodes += S.nodes;
        if (res && !(h && w)) st_bug++;
        if (res) st_pass++;
        else if (S.capped) st_cap++;
      }
    }
    printf("DL %s: pairs=%lld pairs_Q=%lld K=%lld F1=%lld H=%lld W=%lld searched=%lld nodes=%lld pass=%lld cap=%lld filterbug=%lld\n",
           label, st_pairs, st_pq, st_K, st_F1, st_H, st_W, st_srch, st_nodes, st_pass, st_cap, st_bug);
    assert(st_pass == 0 && st_cap == 0 && st_bug == 0);
  };

  run_batch(sample_pairs, true, "sample_1_in_50_filter");
  run_batch(nf_pairs, false, "sample_1_in_1000_nofilter");
  printf("HELIUM DL125 OK\n");
  return 0;
}
