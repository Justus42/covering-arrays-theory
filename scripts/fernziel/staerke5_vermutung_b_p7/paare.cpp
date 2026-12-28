// Vermutung B als Matchingproblem (p = 7, Kalibrierung p = 5).
// Own code, C++17 standard library only.
//
// Coordinates (see docs/fernziel/STAERKE5_VERMUTUNG_B_P7_OPUS.md, section 2):
//   F = F_p(theta), theta^2 = N (non-square); element a + b*theta has code a + p*b.
//   Labels m in F \ F_p. Phi_m(X,Y) = Y - m X (F_p-linear bijection F_p^2 -> F).
//   An element (m, f, g) stands for A_m with rows Phi_m^{-1}(f), Phi_m^{-1}(g); B_m = A_m D_m.
//   c_m(u) = u1 f + u2 g.  Pair at (u = (1,0), P_inf): f_i = f_j.
//
// Modes:
//   verify P                  lemma checks against the direct 6x6 rank test and determinants
//   knuth P T probes seed     Knuth estimate of the exact tree "is there a selection with >= T pairs"
//   exact P T                 exact decision / branch and bound (prints result; used for p = 5)
//   heur P seed iters         large-neighbourhood search maximising pairs at (u=(1,0), P_inf)
//   eval P file               full check of witnesses (6x6 rank, spreads, pairs at all (u, P_s))
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <array>
#include <map>

static int P, Q, NN, TH;
static int ADD[64][64], SUB[64][64], MUL[64][64], INV[64], CONJ[64];
static inline int md(int x) { x %= P; return x < 0 ? x + P : x; }
static inline int fe(int a, int b) { return md(a) + P * md(b); }
static inline int re(int x) { return x % P; }
static inline int im(int x) { return x / P; }
static int inv_p(int x) { x = md(x); for (int y = 1; y < P; y++) if (x * y % P == 1) return y; return 0; }

struct Rng {
  uint64_t s;
  explicit Rng(uint64_t x) : s(x * 0x9E3779B97F4A7C15ULL + 12345) { for (int i = 0; i < 5; i++) next(); }
  uint64_t next() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
  int below(int n) { return (int)(next() % (uint64_t)n); }
  double unif() { return (next() >> 11) * (1.0 / 9007199254740992.0); }
};

static void init_field(int p) {
  P = p; Q = p * p; NN = (p == 7) ? 3 : (p == 5) ? 2 : (p == 3) ? 2 : -1;
  if (NN < 0) { fprintf(stderr, "p in {3,5,7}\n"); exit(1); }
  TH = P;  // theta
  for (int x = 0; x < Q; x++)
    for (int y = 0; y < Q; y++) {
      int a = re(x), b = im(x), c = re(y), d = im(y);
      ADD[x][y] = fe(a + c, b + d);
      SUB[x][y] = fe(a - c, b - d);
      MUL[x][y] = fe(a * c + NN * b * d, a * d + b * c);
    }
  for (int x = 0; x < Q; x++) {
    INV[x] = 0;
    for (int y = 1; y < Q; y++) if (MUL[x][y] == 1) INV[x] = y;
    CONJ[x] = fe(re(x), -im(x));
  }
  // N must be a non-square
  for (int x = 0; x < P; x++) if (md(x * x - NN) == 0) { fprintf(stderr, "N square\n"); exit(1); }
}
static inline int fp(int a) { return md(a); }  // F_p element as field code

// ---------- 2x2 matrices over F_p
struct M2 { int a, b, c, d; };
static inline M2 mk(int a, int b, int c, int d) { return M2{md(a), md(b), md(c), md(d)}; }
static inline M2 mmul(M2 x, M2 y) { return mk(x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d, x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d); }
static inline M2 msub(M2 x, M2 y) { return mk(x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d); }
static inline M2 msc(M2 x, int s) { return mk(s * x.a, s * x.b, s * x.c, s * x.d); }
static inline int mdet(M2 x) { return md(x.a * x.d - x.b * x.c); }
static inline M2 minv(M2 x) { int i = inv_p(mdet(x)); return mk(x.d * i, -x.b * i, -x.c * i, x.a * i); }
static inline bool meq(M2 x, M2 y) { return x.a == y.a && x.b == y.b && x.c == y.c && x.d == y.d; }

// D_m (Dot section 1.1): m = a + b theta,  D = 1/(bN) [[a, a^2 - b^2 N], [-1, -a]]
static M2 D_of(int m) {
  int a = re(m), b = im(m), k = inv_p(b * NN);
  return mk(a * k, (a * a - b * b * NN) * k, -k, -a * k);
}
static int slope_of(M2 D) {
  for (int m = 0; m < Q; m++) if (im(m) && meq(D_of(m), D)) return m;
  return -1;
}

// ---------- vectors of F_p^2 packed v = X + p Y
static inline int vX(int v) { return v % P; }
static inline int vY(int v) { return v / P; }
static inline int vpack(int X, int Y) { return md(X) + P * md(Y); }
static int VADD[64][64], VSUB[64][64], VSC[64][8];
static inline int vadd(int u, int v) { return VADD[u][v]; }
static inline int vsub(int u, int v) { return VSUB[u][v]; }
static inline int vsc(int u, int s) { return VSC[u][s]; }
static void init_vec() {
  for (int u = 0; u < Q; u++) {
    for (int v = 0; v < Q; v++) {
      VADD[u][v] = vpack(vX(u) + vX(v), vY(u) + vY(v));
      VSUB[u][v] = vpack(vX(u) - vX(v), vY(u) - vY(v));
    }
    for (int s = 0; s < P; s++) VSC[u][s] = vpack(s * vX(u), s * vY(u));
  }
}

static std::vector<int> LAB;                 // labels (codes), LAB[0] = theta
static int NL;
static int LIDX[64];
static int PHI[64][64];                      // PHI[label][vec] = Y - m X
static int PHIINV[64][64];                   // PHIINV[label][c] = vec
static uint64_t LINE[64][64];                // LINE[G0][delta] = {G0 + delta s : s in F_p}
static uint64_t ALL;

static void init_tables() {
  init_vec();
  LAB.clear();
  for (int m = 0; m < Q; m++) if (im(m)) LAB.push_back(m);
  NL = (int)LAB.size();
  for (int i = 0; i < 64; i++) LIDX[i] = -1;
  for (int i = 0; i < NL; i++) LIDX[LAB[i]] = i;
  for (int i = 0; i < NL; i++) {
    int m = LAB[i];
    for (int v = 0; v < Q; v++) {
      int c = SUB[fp(vY(v))][MUL[m][fp(vX(v))]];
      PHI[i][v] = c;
      PHIINV[i][c] = v;
    }
  }
  for (int g0 = 0; g0 < Q; g0++)
    for (int d = 0; d < Q; d++) {
      uint64_t mk_ = 0;
      for (int s = 0; s < P; s++) mk_ |= 1ULL << ADD[g0][MUL[d][fp(s)]];
      LINE[g0][d] = mk_;
    }
  ALL = (Q == 64) ? ~0ULL : ((1ULL << Q) - 1);
}

// ---------- elements
struct El {
  int lab, f, g;
  int r1, r2, s1, s2;  // rows of A and of B as packed vectors
};
static El make_el(int lab, int f, int g) {
  El e;
  e.lab = lab; e.f = f; e.g = g;
  e.r1 = PHIINV[lab][f]; e.r2 = PHIINV[lab][g];
  int it = INV[TH];
  e.s1 = PHIINV[lab][MUL[f][it]]; e.s2 = PHIINV[lab][MUL[g][it]];
  return e;
}
static M2 A_of(const El &e) { return mk(vX(e.r1), vY(e.r1), vX(e.r2), vY(e.r2)); }
static M2 B_of(const El &e) { return mk(vX(e.s1), vY(e.s1), vX(e.s2), vY(e.s2)); }
static El el_from_AD(M2 A, M2 D) {
  int m = slope_of(D);
  if (m < 0) { fprintf(stderr, "D not in class\n"); exit(1); }
  int l = LIDX[m];
  int f = PHI[l][vpack(A.a, A.b)], g = PHI[l][vpack(A.c, A.d)];
  return make_el(l, f, g);
}

// ---------- direct tests (reference)
static int rankp(int r, int c, int *m) {
  int rk = 0;
  for (int col = 0; col < c && rk < r; col++) {
    int piv = -1;
    for (int i = rk; i < r; i++) if (m[i * c + col]) { piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < c; j++) std::swap(m[rk * c + j], m[piv * c + j]);
    int iv = inv_p(m[rk * c + col]);
    for (int j = 0; j < c; j++) m[rk * c + j] = m[rk * c + j] * iv % P;
    for (int i = 0; i < r; i++)
      if (i != rk && m[i * c + col]) {
        int f = m[i * c + col];
        for (int j = 0; j < c; j++) m[i * c + j] = md(m[i * c + j] - f * m[rk * c + j]);
      }
    rk++;
  }
  return rk;
}
// DD: x D_i + y - u B_i = 0 (i = 1,2,3) has only the trivial solution (same matrix as geo.h dd6)
static bool dd6(const M2 *D, const M2 *B) {
  int m[36];
  for (int i = 0; i < 3; i++) {
    M2 blk[3] = {D[i], mk(1, 0, 0, 1), msc(B[i], -1)};
    for (int r = 0; r < 3; r++) {
      m[(2 * r) * 6 + 2 * i] = blk[r].a; m[(2 * r) * 6 + 2 * i + 1] = blk[r].b;
      m[(2 * r + 1) * 6 + 2 * i] = blk[r].c; m[(2 * r + 1) * 6 + 2 * i + 1] = blk[r].d;
    }
  }
  return rankp(6, 6, m) == 6;
}
static bool dd_direct(const El &a, const El &b, const El &c) {
  M2 D[3] = {D_of(LAB[a.lab]), D_of(LAB[b.lab]), D_of(LAB[c.lab])};
  M2 B[3] = {mmul(A_of(a), D[0]), mmul(A_of(b), D[1]), mmul(A_of(c), D[2])};
  return dd6(D, B);
}
// fast DD: Delta f, Delta g (det [1 m .]) linearly independent over F_p  <=>  Im(Df * conj(Dg)) != 0
static inline int det3(int m1, int x1, int m2, int x2, int m3, int x3) {
  return SUB[MUL[SUB[m2][m1]][SUB[x3][x1]]][MUL[SUB[m3][m1]][SUB[x2][x1]]];
}
static bool dd_fast(const El &a, const El &b, const El &c) {
  int ma = LAB[a.lab], mb = LAB[b.lab], mc = LAB[c.lab];
  int df = det3(ma, a.f, mb, b.f, mc, c.f), dg = det3(ma, a.g, mb, b.g, mc, c.g);
  return im(MUL[df][CONJ[dg]]) != 0;
}
static bool pair_ok_direct(const El &a, const El &b) {
  if (a.lab == b.lab) return false;
  M2 Aa = A_of(a), Ab = A_of(b);
  M2 Da = D_of(LAB[a.lab]), Db = D_of(LAB[b.lab]);
  if (!mdet(Aa) || !mdet(Ab)) return false;
  if (!mdet(msub(Aa, Ab))) return false;
  if (!mdet(msub(mmul(Aa, Da), mmul(Ab, Db)))) return false;
  return true;
}
static bool selection_ok_direct(const std::vector<El> &S) {
  int n = (int)S.size();
  for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++) if (!pair_ok_direct(S[i], S[j])) return false;
  for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
      for (int k = j + 1; k < n; k++) if (!dd_direct(S[i], S[j], S[k])) return false;
  return true;
}
// c_m(u) for u = (u1,u2) in F_p^2
static inline int cval(const El &e, int u1, int u2) { return ADD[MUL[fp(u1)][e.f]][MUL[fp(u2)][e.g]]; }
// u classes: (1,k) k = 0..p-1, (0,1)
static void ucls(int i, int &u1, int &u2) { if (i < P) { u1 = 1; u2 = i; } else { u1 = 0; u2 = 1; } }
// number of secants of K(u) through P_s (s < p: [s:0:1]; s = p: P_inf = [1:0:0]) = number of key values hit twice
static int pairs_at(const std::vector<El> &S, int ui, int s) {
  int u1, u2; ucls(ui, u1, u2);
  std::map<int, int> cnt;
  for (auto &e : S) {
    int c = cval(e, u1, u2);
    int key = (s == P) ? c : MUL[c][INV[SUB[LAB[e.lab]][fp(s)]]];
    cnt[key]++;
  }
  int r = 0;
  for (auto &kv : cnt) r += kv.second * (kv.second - 1) / 2;
  return r;
}
// geometric version: line through the two K(u) points [m:c:1] passes through P_s
static bool pair_through_geo(const El &a, const El &b, int ui, int s) {
  int u1, u2; ucls(ui, u1, u2);
  int pa[3] = {LAB[a.lab], cval(a, u1, u2), 1}, pb[3] = {LAB[b.lab], cval(b, u1, u2), 1};
  int ps[3] = {s == P ? 1 : fp(s), 0, s == P ? 0 : 1};
  // det of the three points
  int t1 = MUL[pa[0]][SUB[MUL[pb[1]][ps[2]]][MUL[pb[2]][ps[1]]]];
  int t2 = MUL[pa[1]][SUB[MUL[pb[0]][ps[2]]][MUL[pb[2]][ps[0]]]];
  int t3 = MUL[pa[2]][SUB[MUL[pb[0]][ps[1]]][MUL[pb[1]][ps[0]]]];
  return ADD[SUB[t1][t2]][t3] == 0;
}

// ---------- incremental domains: dom[x][f] = feasible g of label x with first value f
struct Dom {
  uint64_t d[42 * 49];
  Dom() {}
  Dom(const Dom &o) { memcpy(d, o.d, sizeof(uint64_t) * NL * Q); }
  Dom &operator=(const Dom &o) { memcpy(d, o.d, sizeof(uint64_t) * NL * Q); return *this; }
  uint64_t &at(int x, int f) { return d[x * Q + f]; }
};
static void dom_init(Dom &D) {
  memset(D.d, 0, sizeof D.d);
  for (int x = 0; x < NL; x++)
    for (int f = 1; f < Q; f++) D.at(x, f) = ALL & ~LINE[0][f];  // A_x invertible: g not in F_p f
}
// add element e (existing elements S, e not yet in S) and restrict domains of labels not in use
static void dom_add(Dom &D, const std::vector<El> &S, const El &e, const std::vector<char> &busy) {
  int me = LAB[e.lab], it = INV[TH];
  for (int x = 0; x < NL; x++) {
    if (busy[x] || x == e.lab) continue;
    int mx = LAB[x];
    uint64_t *row = &D.d[x * Q];
    for (int f = 0; f < Q; f++) {
      if (!row[f]) continue;
      // spread A: rows of A_x - A_e independent
      int d1 = vsub(PHIINV[x][f], e.r1);
      if (!d1) { row[f] = 0; continue; }
      uint64_t forb = 0;
      for (int s = 0; s < P; s++) forb |= 1ULL << PHI[x][vadd(e.r2, vsc(d1, s))];
      // spread B
      int d1b = vsub(PHIINV[x][MUL[f][it]], e.s1);
      if (!d1b) { row[f] = 0; continue; }
      for (int s = 0; s < P; s++) forb |= 1ULL << MUL[TH][PHI[x][vadd(e.s2, vsc(d1b, s))]];
      row[f] &= ~forb;
    }
    // DD triples (a, e, x)
    for (auto &a : S) {
      int ma = LAB[a.lab];
      int t = MUL[SUB[mx][ma]][INV[SUB[me][ma]]];
      int F0 = ADD[a.f][MUL[SUB[e.f][a.f]][t]];
      int G0 = ADD[a.g][MUL[SUB[e.g][a.g]][t]];
      row[F0] = 0;
      for (int f = 0; f < Q; f++) if (row[f]) row[f] &= ~LINE[G0][SUB[f][F0]];
    }
  }
}
static inline int popc(uint64_t x) { return __builtin_popcountll(x); }
static inline int nth_bit(uint64_t x, int k) {
  while (k--) x &= x - 1;
  return __builtin_ctzll(x);
}

// ---------- exact tree
struct Tree {
  int target;
  bool maxmode;
  bool norm = true;          // root normalisation (label 0 paired, f0 class representative, g0 = theta f0)
  long long limit = -1;      // node limit (heuristic completion only)
  std::vector<int> perm;     // branching order of the labels (identity in the exact search)
  Rng *rng = nullptr;        // random child order (target search only)
  int best = 0;
  std::vector<El> S;
  std::vector<char> busy, excl;
  std::vector<Dom> stack;  // per depth
  long long nodes = 0;
  std::vector<El> bestS;
  int npairs() const { return (int)S.size() / 2; }
  int bound(Dom &D) {
    // pairs still possible among free labels
    std::vector<int> cntF(Q, 0);
    int nl = 0;
    for (int x = 0; x < NL; x++) {
      if (busy[x] || excl[x]) continue;
      bool any = false;
      for (int f = 0; f < Q; f++) if (D.at(x, f)) { cntF[f]++; any = true; }
      nl += any;
    }
    int cf = 0;
    for (int f = 0; f < Q; f++) cf += cntF[f] >= 2;
    return std::min(cf, nl / 2);
  }
};

static int lowest_free(Tree &T) {
  if (!T.perm.empty()) { for (int x : T.perm) if (!T.busy[x] && !T.excl[x]) return x; return -1; }
  for (int x = 0; x < NL; x++) if (!T.busy[x] && !T.excl[x]) return x;
  return -1;
}

// children enumeration helpers
static void rec(Tree &T, int depth, int root_f) {
  T.nodes++;
  if (T.limit >= 0 && T.nodes > T.limit) return;
  if ((T.nodes & ((1LL << 24) - 1)) == 0) fprintf(stderr, "  ... %lld Knoten, bestes %d\n", T.nodes, T.best);
  Dom &D = T.stack[depth];
  bool rootn = depth == 0 && T.norm;
  int np = T.npairs();
  if (np > T.best) { T.best = np; T.bestS = T.S; if (!T.maxmode && T.best >= T.target) return; }
  int x = lowest_free(T);
  if (x < 0) return;
  int need = T.maxmode ? T.best + 1 : T.target;
  if (np + T.bound(D) < need) return;
  // branch 1: x paired (every free label is later than x in the branching order)
  std::vector<std::pair<int, int>> ca;
  for (int f = 1; f < Q; f++) {
    if (rootn && f != root_f) continue;
    uint64_t gm = D.at(x, f);
    while (gm) {
      int gx = __builtin_ctzll(gm); gm &= gm - 1;
      if (rootn && gx != MUL[TH][root_f]) continue;
      ca.push_back({f, gx});
    }
  }
  if (T.rng) for (int i = (int)ca.size() - 1; i > 0; i--) std::swap(ca[i], ca[T.rng->below(i + 1)]);
  for (auto [f, gx] : ca) {
    El ex = make_el(x, f, gx);
    Dom Dx = D;
    dom_add(Dx, T.S, ex, T.busy);
    T.S.push_back(ex); T.busy[x] = 1;
    std::vector<std::pair<int, int>> cb;
    for (int y = 0; y < NL; y++) {
      if (T.busy[y] || T.excl[y]) continue;
      uint64_t hm = Dx.at(y, f);
      while (hm) { int gy = __builtin_ctzll(hm); hm &= hm - 1; cb.push_back({y, gy}); }
    }
    if (T.rng) for (int i = (int)cb.size() - 1; i > 0; i--) std::swap(cb[i], cb[T.rng->below(i + 1)]);
    for (auto [y, gy] : cb) {
      El ey = make_el(y, f, gy);
      T.stack[depth + 1] = Dx;
      dom_add(T.stack[depth + 1], T.S, ey, T.busy);
      T.S.push_back(ey); T.busy[y] = 1;
      rec(T, depth + 1, root_f);
      T.S.pop_back(); T.busy[y] = 0;
      if ((!T.maxmode && T.best >= T.target) || (T.limit >= 0 && T.nodes > T.limit)) { T.S.pop_back(); T.busy[x] = 0; return; }
    }
    T.S.pop_back(); T.busy[x] = 0;
  }
  if (rootn) return;  // root: label 0 is paired (normalisation)
  // branch 2: x not used
  T.excl[x] = 1;
  T.stack[depth + 1] = D;
  rec(T, depth + 1, root_f);
  T.excl[x] = 0;
}

// Knuth estimator on the same tree (two-level: choose (f,gx), then (y,gy)); skip child counts as one child.
// Returns estimated number of rec() calls.
static double knuth_probe(Tree &T, int root_f, Rng &R, int &depth_reached) {
  Dom D; dom_init(D);
  T.S.clear(); std::fill(T.busy.begin(), T.busy.end(), 0); std::fill(T.excl.begin(), T.excl.end(), 0);
  double est = 1, w = 1;
  int depth = 0;
  while (true) {
    int np = T.npairs();
    if (np >= T.target) break;
    int x = lowest_free(T);
    if (x < 0) break;
    if (np + T.bound(D) < T.target) break;
    // level A: (f, gx) choices + skip
    std::vector<std::pair<int, int>> ca;
    for (int f = 1; f < Q; f++) {
      if (depth == 0 && f != root_f) continue;
      uint64_t gm = D.at(x, f);
      while (gm) {
        int gx = __builtin_ctzll(gm); gm &= gm - 1;
        if (depth == 0 && gx != MUL[TH][root_f]) continue;
        ca.push_back({f, gx});
      }
    }
    int nA = (int)ca.size() + (depth == 0 ? 0 : 1);
    if (nA == 0) break;
    w *= nA; est += w;  // intermediate (f,gx) nodes counted as tree nodes
    int pick = R.below(nA);
    if (pick == (int)ca.size()) { T.excl[x] = 1; depth++; est += 0; continue; }
    int f = ca[pick].first, gx = ca[pick].second;
    El ex = make_el(x, f, gx);
    dom_add(D, T.S, ex, T.busy);
    T.S.push_back(ex); T.busy[x] = 1;
    std::vector<std::pair<int, int>> cb;
    for (int y = x + 1; y < NL; y++) {
      if (T.busy[y] || T.excl[y]) continue;
      uint64_t hm = D.at(y, f);
      while (hm) { int gy = __builtin_ctzll(hm); hm &= hm - 1; cb.push_back({y, gy}); }
    }
    if (cb.empty()) break;
    w *= cb.size(); est += w;
    auto [y, gy] = cb[R.below((int)cb.size())];
    El ey = make_el(y, f, gy);
    dom_add(D, T.S, ey, T.busy);
    T.S.push_back(ey); T.busy[y] = 1;
    depth++;
  }
  depth_reached = T.npairs();
  return est;
}

static void print_sel(const char *tag, const std::vector<El> &S);
static void report_sel(const std::vector<El> &S);
// randomised restarts of the exact tree (random label order, random child order, node budget per restart)
static int mode_ziel(int target, uint64_t seed, int restarts, long long budget) {
  Rng R(seed);
  int best = 0;
  std::vector<El> bestS;
  std::map<int, int> hist;
  for (int r = 0; r < restarts; r++) {
    Tree T; T.target = target; T.maxmode = false; T.norm = false; T.limit = budget; T.rng = &R;
    T.busy.assign(NL, 0); T.excl.assign(NL, 0);
    T.perm.resize(NL);
    for (int i = 0; i < NL; i++) T.perm[i] = i;
    for (int i = NL - 1; i > 0; i--) std::swap(T.perm[i], T.perm[R.below(i + 1)]);
    T.stack.assign(NL + 2, Dom());
    dom_init(T.stack[0]);
    rec(T, 0, 0);
    hist[T.best]++;
    if (T.best > best) { best = T.best; bestS = T.bestS; fprintf(stderr, "restart %d: %d Paare\n", r, best); }
    if (best >= target) break;
  }
  printf("ziel p=%d Ziel %d, Seed %llu, %d Neustarts zu je %lld Knoten: beste Paarzahl %d\n", P, target,
         (unsigned long long)seed, restarts, budget, best);
  printf("  beste Paarzahl je Neustart:");
  for (auto &kv : hist) printf(" %d:%d", kv.first, kv.second);
  printf("\n");
  print_sel("ZEUGE", bestS);
  report_sel(bestS);
  return 0;
}


static El act(const El &e, M2 g, M2 h);
// ---------- symmetric selections: unions of orbits of a group G of pairs (g, h), A -> g A h, D -> h^-1 D h.
// G fixes u = (1,0) and P_inf; its elements multiply f by a constant. Variants (see report section 5):
//   order 6:  h = diag(1, alpha), g = diag(alpha^k, alpha^j)   (alpha generator of F_p^*), k in {1, 3}, j in 0..p-2
//   order 2:  h = diag(1, -1),    g = diag(-1, (-1)^j)
struct Sym {
  std::vector<std::pair<M2, M2>> G;
  std::vector<int> reps;            // label orbit representatives
  std::vector<El> S;
  std::vector<char> busy;
  std::vector<Dom> stack;
  long long nodes = 0, limit = -1;
  int best = 0;
  std::vector<El> bestS;
  Rng *rng = nullptr;
};
static int prim_root() { for (int g = 2; g < P; g++) { int x = 1, o = 0; do { x = x * g % P; o++; } while (x != 1); if (o == P - 1) return g; } return 1; }
static int ipow(int a, int e) { int r = 1; e %= (P - 1); if (e < 0) e += P - 1; while (e--) r = r * a % P; return md(r); }
// cyclic group of the given order: generator h = diag(1, beta), g = diag(beta^k, beta^j), beta of that order in F_p^*
static std::vector<std::pair<M2, M2>> make_group(int order, int k, int j) {
  std::vector<std::pair<M2, M2>> G;
  int beta = ipow(prim_root(), (P - 1) / order);
  for (int e = 0; e < order; e++) {
    int b = ipow(beta, e);
    int bk = 1, bj = 1;
    for (int t = 0; t < k; t++) bk = bk * b % P;
    for (int t = 0; t < j; t++) bj = bj * b % P;
    G.push_back({mk(bk, 0, 0, bj), mk(1, 0, 0, b)});
  }
  return G;
}
// f is multiplied by s(e) = beta^(e(k+1)); kernel order of s must be <= 2 (three equal f values break the arc)
static int kernel_order(int order, int k) {
  int c = 0;
  for (int e = 0; e < order; e++) if ((e * (k + 1)) % order == 0) c++;
  return c;
}
static int pairs_inf(const std::vector<El> &S) { return pairs_at(S, 0, P); }
static void sym_rec(Sym &Y, int idx, int depth) {
  Y.nodes++;
  if (Y.limit >= 0 && Y.nodes > Y.limit) return;
  int np = pairs_inf(Y.S);
  if (np > Y.best) { Y.best = np; Y.bestS = Y.S; }
  if (idx >= (int)Y.reps.size()) return;
  int rem = (int)Y.reps.size() - idx;
  if (np + rem * (int)Y.G.size() <= Y.best) return;
  int x = Y.reps[idx];
  Dom &D = Y.stack[depth];
  if (Y.busy[x]) { Y.stack[depth + 1] = D; sym_rec(Y, idx + 1, depth + 1); return; }
  std::vector<std::pair<int, int>> ca;
  for (int f = 1; f < Q; f++) { uint64_t gm = D.at(x, f); while (gm) { int g = __builtin_ctzll(gm); gm &= gm - 1; ca.push_back({f, g}); } }
  if (Y.rng) for (int i = (int)ca.size() - 1; i > 0; i--) std::swap(ca[i], ca[Y.rng->below(i + 1)]);
  for (auto [f, g] : ca) {
    El e = make_el(x, f, g);
    Dom &N = Y.stack[depth + 1];
    N = D;
    size_t base = Y.S.size();
    bool ok = true;
    for (auto &gh : Y.G) {
      El t = act(e, gh.first, gh.second);
      if (Y.busy[t.lab] || !((N.at(t.lab, t.f) >> t.g) & 1)) { ok = false; break; }
      dom_add(N, Y.S, t, Y.busy);
      Y.S.push_back(t); Y.busy[t.lab] = 1;
    }
    if (ok) sym_rec(Y, idx + 1, depth + 1);
    while (Y.S.size() > base) { Y.busy[Y.S.back().lab] = 0; Y.S.pop_back(); }
    if (Y.limit >= 0 && Y.nodes > Y.limit) return;
  }
  Y.stack[depth + 1] = D;
  sym_rec(Y, idx + 1, depth + 1);
}
static int mode_sym(int order, uint64_t seed, long long limit, int restarts) {
  printf("sym p=%d Gruppenordnung %d, Knotenlimit %lld (-1: vollstaendig), Neustarts %d, Seed %llu\n", P, order, limit, restarts,
         (unsigned long long)seed);
  int gbest = 0;
  std::vector<El> gS;
  Rng R(seed);
  for (int k = 0; k < order; k++)
    for (int j = 0; j < order; j++) {
      if (kernel_order(order, k) > 2) continue;
      int vbest = 0;
      long long vnodes = 0;
      std::map<int, int> hist;
      for (int r = 0; r < (limit < 0 ? 1 : restarts); r++) {
        Sym Y;
        Y.G = make_group(order, k, j);
        Y.busy.assign(NL, 0);
        std::vector<int> seen(NL, 0);
        for (int x = 0; x < NL; x++) {
          if (seen[x]) continue;
          Y.reps.push_back(x);
          El e = make_el(x, 1, TH);
          for (auto &gh : Y.G) { El t = act(e, gh.first, gh.second); if (seen[t.lab]) { fprintf(stderr, "Bahn nicht frei\n"); exit(1); } seen[t.lab] = 1; }
        }
        if (limit >= 0) {
          Y.rng = &R;
          for (int i = (int)Y.reps.size() - 1; i > 0; i--) std::swap(Y.reps[i], Y.reps[R.below(i + 1)]);
        }
        Y.stack.assign(Y.reps.size() + 2, Dom());
        dom_init(Y.stack[0]);
        Y.limit = limit;
        sym_rec(Y, 0, 0);
        vnodes += Y.nodes;
        hist[Y.best]++;
        if (Y.best > vbest) vbest = Y.best;
        if (Y.best > gbest) { gbest = Y.best; gS = Y.bestS; }
      }
      printf("  Variante k=%d j=%d: Knoten %lld, beste Paarzahl %d, je Lauf:", k, j, vnodes, vbest);
      for (auto &kv : hist) printf(" %d:%d", kv.first, kv.second);
      printf("\n");
    }
  printf("sym p=%d Ordnung %d: beste Paarzahl an (u=(1,0),P_inf) = %d\n", P, order, gbest);
  if (!gS.empty()) { print_sel("ZEUGE", gS); report_sel(gS); }
  return 0;
}

static std::vector<El> parse_sel(const char *s);

// maximal extension of a witness: exact branch and bound over the free labels (skip or any (f,g) in the domain)
struct Ext { std::vector<El> S; std::vector<char> busy; std::vector<Dom> st; int best = 0; std::vector<El> bestS; long long nodes = 0, limit = -1; };
static void ext_rec(Ext &E, int x, int depth) {
  E.nodes++;
  if (E.limit >= 0 && E.nodes > E.limit) return;
  if ((int)E.S.size() > E.best) { E.best = (int)E.S.size(); E.bestS = E.S; }
  if (x >= NL) return;
  Dom &D = E.st[depth];
  int avail = 0;
  for (int y = x; y < NL; y++) {
    if (E.busy[y]) continue;
    bool any = false;
    for (int f = 0; f < Q && !any; f++) any = D.at(y, f) != 0;
    avail += any;
  }
  if ((int)E.S.size() + avail <= E.best) return;
  if (E.busy[x]) { E.st[depth + 1] = D; ext_rec(E, x + 1, depth + 1); return; }
  for (int f = 0; f < Q; f++) {
    uint64_t gm = D.at(x, f);
    while (gm) {
      int g = __builtin_ctzll(gm); gm &= gm - 1;
      El e = make_el(x, f, g);
      E.st[depth + 1] = D;
      dom_add(E.st[depth + 1], E.S, e, E.busy);
      E.S.push_back(e); E.busy[x] = 1;
      ext_rec(E, x + 1, depth + 1);
      E.S.pop_back(); E.busy[x] = 0;
      if (E.limit >= 0 && E.nodes > E.limit) return;
    }
  }
  E.st[depth + 1] = D;
  ext_rec(E, x + 1, depth + 1);
}
static int mode_ext(const char *fn, long long limit) {
  FILE *fh = fopen(fn, "r");
  if (!fh) { perror(fn); return 1; }
  char line[1 << 16];
  while (fgets(line, sizeof line, fh)) {
    if (strncmp(line, "ZEUGE", 5)) continue;
    auto W = parse_sel(line + 5);
    Ext E; E.busy.assign(NL, 0); E.st.assign(NL + 2, Dom()); E.limit = limit;
    dom_init(E.st[0]);
    for (auto &e : W) { dom_add(E.st[0], E.S, e, E.busy); E.S.push_back(e); E.busy[e.lab] = 1; }
    ext_rec(E, 0, 0);
    printf("Zeuge |M|=%d, Paare an (u=(1,0),P_inf) %d: groesste DD-Erweiterung %d (%s, Knoten %lld)\n", (int)W.size(), pairs_at(W, 0, P),
           E.best, (limit >= 0 && E.nodes > limit) ? "Knotenlimit erreicht, untere Schranke" : "vollstaendig", E.nodes);
    print_sel("ERWEITERT", E.bestS);
    printf("  direkt geprueft: %s\n", selection_ok_direct(E.bestS) ? "ja" : "NEIN");
    if (E.best == (int)W.size()) {  // inclusion-maximality, checked directly over all free labels and all invertible A
      long long cand = 0, feas = 0;
      std::vector<char> used(NL, 0);
      for (auto &e : W) used[e.lab] = 1;
      for (int x = 0; x < NL; x++) {
        if (used[x]) continue;
        for (int f = 0; f < Q; f++)
          for (int g = 0; g < Q; g++) {
            El e = make_el(x, f, g);
            if (!mdet(A_of(e))) continue;
            cand++;
            bool ok = true;
            for (auto &a : W) if (ok && !pair_ok_direct(a, e)) ok = false;
            for (size_t i = 0; i < W.size() && ok; i++)
              for (size_t j = i + 1; j < W.size() && ok; j++) if (!dd_direct(W[i], W[j], e)) ok = false;
            feas += ok;
          }
      }
      printf("  Inklusionsmaximalitaet direkt: %lld Kandidaten (freie Steigung, A invertierbar), zulaessig %lld\n", cand, feas);
    }
  }
  fclose(fh);
  return 0;
}


// neighbourhood search on G-invariant selections (G cyclic of order 2: h = diag(1,-1), g = diag(-1, (-1)^j))
static int mode_symlns(int j, uint64_t seed, int iters, long long limit, const char *start) {
  Rng R(seed);
  auto G = make_group(2, 1, j);
  std::vector<El> cur;
  if (start) {
    FILE *fh = fopen(start, "r");
    char line[1 << 16];
    while (fh && fgets(line, sizeof line, fh)) if (!strncmp(line, "ZEUGE", 5)) { cur = parse_sel(line + 5); break; }
    if (fh) fclose(fh);
  }
  std::vector<El> best = cur;
  std::map<int, int> hist;
  for (int it = 0; it < iters; it++) {
    // orbits of the current state
    std::vector<int> orbit_of(NL, -1);
    std::vector<std::vector<El>> orbs;
    for (auto &e : cur) {
      if (orbit_of[e.lab] >= 0) continue;
      std::vector<El> o;
      for (auto &gh : G) { El t = act(e, gh.first, gh.second); o.push_back(t); orbit_of[t.lab] = (int)orbs.size(); }
      orbs.push_back(o);
    }
    int r = orbs.empty() ? 0 : 1 + R.below(std::min<int>(5, (int)orbs.size()));
    for (int k = 0; k < r; k++) orbs.erase(orbs.begin() + R.below((int)orbs.size()));
    Sym Y; Y.G = G; Y.busy.assign(NL, 0); Y.rng = &R; Y.limit = limit;
    Y.stack.assign(NL + 2, Dom());
    dom_init(Y.stack[0]);
    for (auto &o : orbs) for (auto &e : o) { dom_add(Y.stack[0], Y.S, e, Y.busy); Y.S.push_back(e); Y.busy[e.lab] = 1; }
    std::vector<int> seen(NL, 0);
    for (int x = 0; x < NL; x++) {
      if (seen[x]) continue;
      Y.reps.push_back(x);
      for (auto &gh : G) seen[act(make_el(x, 1, TH), gh.first, gh.second).lab] = 1;
    }
    for (int i = (int)Y.reps.size() - 1; i > 0; i--) std::swap(Y.reps[i], Y.reps[R.below(i + 1)]);
    Y.best = -1;
    sym_rec(Y, 0, 0);
    int nb = pairs_inf(Y.bestS), nc = pairs_inf(cur);
    hist[nb]++;
    if (nb >= nc || R.unif() < 0.02) cur = Y.bestS;
    if (nb > pairs_inf(best)) { best = Y.bestS; fprintf(stderr, "it %d: %d Paare\n", it, nb); }
  }
  printf("symlns p=%d j=%d Seed %llu, %d Runden, Knotenlimit %lld: beste Paarzahl %d\n", P, j, (unsigned long long)seed, iters, limit,
         pairs_inf(best));
  printf("  Paarzahl je Runde:");
  for (auto &kv : hist) printf(" %d:%d", kv.first, kv.second);
  printf("\n");
  print_sel("ZEUGE", best);
  report_sel(best);
  return 0;
}

// ---------- witness I/O
static void print_sel(const char *tag, const std::vector<El> &S) {
  printf("%s", tag);
  for (auto &e : S) printf(" %d:%d:%d", LAB[e.lab], e.f, e.g);
  printf("\n");
}
static std::vector<El> parse_sel(const char *s) {
  std::vector<El> S;
  int m, f, g, n;
  while (sscanf(s, " %d:%d:%d%n", &m, &f, &g, &n) == 3) { S.push_back(make_el(LIDX[m], f, g)); s += n; }
  return S;
}

static void report_sel(const std::vector<El> &S) {
  bool ok = selection_ok_direct(S);
  printf("  |M|=%d direkt geprueft (6x6-Rang aller Dreier, beide Spreizbedingungen): %s\n", (int)S.size(), ok ? "ja" : "NEIN");
  printf("  Sekantenpaare je (u, P_s), Zeilen u = (1,0..%d),(0,1); Spalten s = 0..%d, inf:\n", P - 1, P - 1);
  int minmax = 1 << 30;
  for (int ui = 0; ui <= P; ui++) {
    printf("   ");
    int mx = 0;
    for (int s = 0; s <= P; s++) { int k = pairs_at(S, ui, s); printf(" %2d", k); mx = std::max(mx, k); }
    printf("   max %d\n", mx);
    minmax = std::min(minmax, mx);
  }
  printf("  min ueber u von max ueber s: %d\n", minmax);
}

// ---------- symmetry group actions (left g, right h): A -> g A h, D -> h^-1 D h
static El act(const El &e, M2 g, M2 h) {
  M2 A = mmul(mmul(g, A_of(e)), h);
  M2 D = mmul(mmul(minv(h), D_of(LAB[e.lab])), h);
  return el_from_AD(A, D);
}
static M2 rand_gl(Rng &R) {
  while (true) { M2 x = mk(R.below(P), R.below(P), R.below(P), R.below(P)); if (mdet(x)) return x; }
}

static El rand_el(Rng &R) {
  while (true) {
    int l = R.below(NL), f = R.below(Q), g = R.below(Q);
    El e = make_el(l, f, g);
    if (mdet(A_of(e))) return e;
  }
}

static int mode_verify() {
  Rng R(7 + P);
  printf("verify p=%d q=%d N=%d, %d Steigungen\n", P, Q, NN, NL);
  // (1) Phi_m(x) = theta Phi_m(x D_m), D^2 = mu I, B rows map to f/theta, g/theta
  int bad = 0;
  for (int l = 0; l < NL; l++) {
    M2 D = D_of(LAB[l]);
    M2 D2 = mmul(D, D);
    int mu = inv_p(NN);
    if (!meq(D2, mk(mu, 0, 0, mu)) || md(D.a + D.d) != 0) bad++;
    for (int v = 0; v < Q; v++) {
      int X = vX(v), Y = vY(v);
      int w = vpack(X * D.a + Y * D.c, X * D.b + Y * D.d);
      if (PHI[l][v] != MUL[TH][PHI[l][w]]) bad++;
    }
  }
  printf("(1) D^2 = mu I, Spur 0, Phi_m(x) = theta Phi_m(x D_m) fuer alle m, x: Fehler %d\n", bad);
  // (2) bijection A <-> (f,g); invertible <=> f, g independent
  bad = 0;
  int ninv = 0;
  for (int l = 0; l < NL; l++)
    for (int f = 0; f < Q; f++)
      for (int g = 0; g < Q; g++) {
        El e = make_el(l, f, g);
        M2 A = A_of(e);
        if (PHI[l][vpack(A.a, A.b)] != f || PHI[l][vpack(A.c, A.d)] != g) bad++;
        bool indep = im(MUL[f][CONJ[g]]) != 0;
        if ((mdet(A) != 0) != indep) bad++;
        if (mdet(A)) ninv++;
        if (!meq(B_of(e), mmul(A, D_of(LAB[l])))) bad++;
      }
  printf("(2) A <-> (f,g) bijektiv, A invertierbar <=> f,g F_p-unabhaengig, B-Zeilen = Phi^-1(f/theta), Phi^-1(g/theta): Fehler %d, invertierbar %d (= %d * |GL2|)\n",
         bad, ninv, NL);
  // (3) DD fast vs 6x6 rank on random triples, also triples with equal f (pairs)
  long long agree = 0, tot = 0, ddc = 0;
  for (int it = 0; it < 400000; it++) {
    El a = rand_el(R), b = rand_el(R), c = rand_el(R);
    if (it % 4 == 1) { b = make_el(b.lab, a.f, b.g); if (!mdet(A_of(b))) continue; }
    if (a.lab == b.lab || a.lab == c.lab || b.lab == c.lab) continue;
    bool x = dd_fast(a, b, c), y = dd_direct(a, b, c);
    agree += x == y; tot++; ddc += y;
  }
  printf("(3) DD schnell (Im(Df conj Dg) != 0) gegen 6x6-Rang: %lld/%lld gleich, davon DD %lld\n", agree, tot, ddc);
  // (4) incremental domains vs direct tests on random partial selections
  long long cand = 0, mism = 0;
  for (int it = 0; it < 300; it++) {
    std::vector<El> S;
    std::vector<char> busy(NL, 0);
    Dom D; dom_init(D);
    int target = 2 + R.below(P == 7 ? 7 : 5);
    for (int tries = 0; tries < 2000 && (int)S.size() < target; tries++) {
      El e = rand_el(R);
      if (busy[e.lab]) continue;
      if (!((D.at(e.lab, e.f) >> e.g) & 1)) continue;
      dom_add(D, S, e, busy);
      S.push_back(e); busy[e.lab] = 1;
    }
    if (!selection_ok_direct(S)) mism += 1000000;
    for (int x = 0; x < NL; x++) {
      if (busy[x]) continue;
      for (int k = 0; k < 40; k++) {
        int f = R.below(Q), g = R.below(Q);
        El e = make_el(x, f, g);
        bool dom = (D.at(x, f) >> g) & 1;
        bool dir = mdet(A_of(e)) != 0;
        for (auto &a : S) if (dir && !pair_ok_direct(a, e)) dir = false;
        for (size_t i = 0; i < S.size() && dir; i++)
          for (size_t j = i + 1; j < S.size() && dir; j++) if (!dd_direct(S[i], S[j], e)) dir = false;
        cand++; mism += dom != dir;
      }
    }
  }
  printf("(4) Domaenen dom[x][f] gegen direkte Pruefung (Zufallsauswahlen): %lld Kandidaten, Abweichungen %lld\n", cand, mism);
  // (5) pairs at P_s: key formula vs geometric collinearity, random selections
  long long pc = 0, pbad = 0;
  for (int it = 0; it < 20000; it++) {
    El a = rand_el(R), b = rand_el(R);
    if (a.lab == b.lab) continue;
    if (it % 3 == 0) b = make_el(b.lab, a.f, b.g);
    for (int ui = 0; ui <= P; ui++)
      for (int s = 0; s <= P; s++) {
        std::vector<El> S = {a, b};
        bool k = pairs_at(S, ui, s) == 1, g = pair_through_geo(a, b, ui, s);
        pc++; pbad += k != g;
      }
  }
  printf("(5) Sekante durch P_s: Schluesselformel gegen Kollinearitaet in PG(2,q): %lld Faelle, Abweichungen %lld\n", pc, pbad);
  // (6) symmetry: right Borel acts regularly on labels; actions keep DD, spreads, and pairs at (u=(1,0),P_inf)
  {
    std::vector<int> seen(NL, 0);
    int nb = 0;
    for (int a = 1; a < P; a++)
      for (int b = 0; b < P; b++) {  // h = [[a,b],[0,1]] (Borel mod scalars)
        M2 h = mk(a, b, 0, 1);
        int m = slope_of(mmul(mmul(minv(h), D_of(LAB[0])), h));
        seen[LIDX[m]]++; nb++;
      }
    int reg = 1;
    for (int x = 0; x < NL; x++) if (seen[x] != 1) reg = 0;
    printf("(6a) Borel {[[a,b],[0,1]]} (%d Elemente) bildet theta auf jede Steigung genau einmal ab: %s\n", nb, reg ? "ja" : "nein");
  }
  {
    long long tests = 0, okk = 0;
    for (int it = 0; it < 300; it++) {
      // random DD selection with pairs (greedy)
      std::vector<El> S;
      std::vector<char> busy(NL, 0);
      Dom D; dom_init(D);
      for (int tries = 0; tries < 3000 && S.size() < 8; tries++) {
        El e = rand_el(R);
        if (S.size() % 2 == 1) e = make_el(e.lab, S.back().f, e.g);
        if (busy[e.lab] || !((D.at(e.lab, e.f) >> e.g) & 1)) continue;
        dom_add(D, S, e, busy); S.push_back(e); busy[e.lab] = 1;
      }
      int kind = it % 3;
      M2 g = rand_gl(R), h = rand_gl(R);
      if (kind == 1) { g = mk(1 + R.below(P - 1), 0, R.below(P), 1 + R.below(P - 1)); h = mk(1 + R.below(P - 1), R.below(P), 0, 1 + R.below(P - 1)); }
      if (kind == 2) { g = mk(1, 0, 0, 1); }
      std::vector<El> T;
      for (auto &e : S) T.push_back(act(e, g, h));
      bool ok = selection_ok_direct(T) == selection_ok_direct(S);
      if (kind == 1) ok = ok && pairs_at(T, 0, P) == pairs_at(S, 0, P);
      tests++; okk += ok;
    }
    printf("(6b) A -> gAh, D -> h^-1 D h erhaelt DD und beide Spreizbedingungen; g unten-, h oben-dreieckig erhaelt Paare an (u=(1,0),P_inf): %lld/%lld\n", okk, tests);
  }
  return 0;
}

static int mode_knuth(int target, int probes, uint64_t seed) {
  Rng R(seed);
  Tree T; T.target = target; T.maxmode = false;
  T.busy.assign(NL, 0); T.excl.assign(NL, 0);
  std::vector<double> est;
  std::map<int, int> reach;
  double sum = 0;
  for (int pr = 0; pr < probes; pr++) {
    int rf = fe(1 + R.below(P - 1), 1);  // root f: class representatives k + theta, k != 0
    int dr = 0;
    double e = knuth_probe(T, rf, R, dr) * (P - 1);  // six root classes
    est.push_back(e); sum += e; reach[dr]++;
  }
  std::sort(est.begin(), est.end());
  printf("knuth p=%d Ziel %d Paare, %d Proben (Seed %llu)\n", P, target, probes, (unsigned long long)seed);
  printf("  Schaetzung Knoten: Mittel %.3e, Median %.3e, 90%%-Quantil %.3e, Maximum %.3e\n", sum / probes,
         est[probes / 2], est[(probes * 9) / 10], est.back());
  printf("  erreichte Paarzahl auf dem Zufallspfad:");
  for (auto &kv : reach) printf(" %d:%d", kv.first, kv.second);
  printf("\n");
  return 0;
}

static int mode_exact(int target) {
  Tree T; T.target = target; T.maxmode = (target <= 0);
  T.busy.assign(NL, 0); T.excl.assign(NL, 0);
  T.stack.assign(NL + 2, Dom());
  dom_init(T.stack[0]);
  int bestall = 0;
  long long nodes = 0;
  std::vector<El> bestS;
  for (int k = 1; k < P; k++) {
    int rf = fe(k, 1);
    T.best = T.maxmode ? bestall : 0;
    T.nodes = 0;
    dom_init(T.stack[0]);
    rec(T, 0, rf);
    nodes += T.nodes;
    printf("  Wurzel f0 = %d+theta: Knoten %lld, bestes %d\n", k, T.nodes, T.best);
    if (T.best > bestall) { bestall = T.best; bestS = T.bestS; }
    if (!T.maxmode && bestall >= target) break;
  }
  if (T.maxmode) printf("exact p=%d: Maximum der Paare an (u=(1,0),P_inf) = %d, Knoten %lld\n", P, bestall, nodes);
  else printf("exact p=%d Ziel %d: %s, Knoten %lld\n", P, target, bestall >= target ? "erreicht" : "nicht erreichbar", nodes);
  if (!bestS.empty()) { print_sel("ZEUGE", bestS); report_sel(bestS); }
  return 0;
}

// ---------- heuristic: large neighbourhood search on pair sets
struct HState {
  std::vector<El> S;  // pairs at consecutive positions
  std::vector<char> busy;
  Dom D;
};
static void rebuild(HState &H) {
  dom_init(H.D);
  std::fill(H.busy.begin(), H.busy.end(), 0);
  std::vector<El> S2;
  for (auto &e : H.S) { dom_add(H.D, S2, e, H.busy); S2.push_back(e); H.busy[e.lab] = 1; }
}
static long long dom_mass(Dom &D, const std::vector<char> &busy) {
  long long s = 0;
  for (int x = 0; x < NL; x++) if (!busy[x]) for (int f = 0; f < Q; f++) s += popc(D.at(x, f));
  return s;
}
// try to add one pair; samples candidates, keeps the one with the largest remaining domain mass
static bool add_pair(HState &H, Rng &R, int samples) {
  std::vector<std::pair<int, int>> xf;
  for (int x = 0; x < NL; x++) if (!H.busy[x]) for (int f = 1; f < Q; f++) if (H.D.at(x, f)) xf.push_back({x, f});
  if (xf.empty()) return false;
  long long bestm = -1;
  El bx{}, by{};
  int found = 0;
  for (int t = 0; t < samples * 6 && found < samples; t++) {
    auto [x, f] = xf[R.below((int)xf.size())];
    uint64_t gm = H.D.at(x, f);
    if (!gm) continue;
    int gx = nth_bit(gm, R.below(popc(gm)));
    El ex = make_el(x, f, gx);
    Dom Dx = H.D;
    dom_add(Dx, H.S, ex, H.busy);
    std::vector<std::pair<int, int>> cb;
    for (int y = 0; y < NL; y++) {
      if (H.busy[y] || y == x) continue;
      uint64_t hm = Dx.at(y, f);
      while (hm) { int gy = __builtin_ctzll(hm); hm &= hm - 1; cb.push_back({y, gy}); }
    }
    if (cb.empty()) continue;
    auto [y, gy] = cb[R.below((int)cb.size())];
    El ey = make_el(y, f, gy);
    H.busy[x] = 1;
    std::vector<El> S2 = H.S; S2.push_back(ex);
    Dom Dy = Dx;
    dom_add(Dy, S2, ey, H.busy);
    H.busy[x] = 0;
    std::vector<char> b2 = H.busy; b2[x] = b2[y] = 1;
    long long m = dom_mass(Dy, b2) + (long long)(R.below(64));
    found++;
    if (m > bestm) { bestm = m; bx = ex; by = ey; }
  }
  if (bestm < 0) return false;
  H.S.push_back(bx); H.S.push_back(by);
  rebuild(H);
  return true;
}
static int mode_heur(uint64_t seed, long long iters, long long complete_limit, int keepmax) {
  Rng R(seed);
  HState H; H.busy.assign(NL, 0);
  rebuild(H);
  std::vector<El> best;
  std::map<int, long long> hist;
  int cur = 0;
  for (long long it = 0; it < iters; it++) {
    HState G = H;
    int np = (int)G.S.size() / 2;
    if (np > 0) {
      int r = 1 + R.below(std::min(np, keepmax));
      for (int k = 0; k < r; k++) {
        int i = R.below((int)G.S.size() / 2);
        G.S.erase(G.S.begin() + 2 * i, G.S.begin() + 2 * i + 2);
      }
      rebuild(G);
    }
    if (complete_limit > 0) {
      Tree T; T.maxmode = true; T.norm = false; T.limit = complete_limit; T.target = 0;
      T.busy = G.busy; T.excl.assign(NL, 0); T.S = G.S;
      T.stack.assign(NL + 2, Dom()); T.stack[0] = G.D;
      T.best = (int)G.S.size() / 2; T.bestS = G.S;
      // random relabelling of the branching order is not used; diversity comes from the removed pairs
      rec(T, 0, 0);
      G.S = T.bestS; rebuild(G);
    } else {
      while (add_pair(G, R, 6)) {}
    }
    int nn = (int)G.S.size() / 2;
    hist[nn]++;
    if (nn >= cur || R.unif() < 0.05) { H = G; cur = nn; }
    if (nn > (int)best.size() / 2) {
      best = G.S;
      fprintf(stderr, "it %lld: %d Paare\n", it, nn);
    }
  }
  printf("heur p=%d Seed %llu, %lld Runden, Vervollstaendigung %lld Knoten, bis %d Paare entfernt: beste Paarzahl an (u=(1,0),P_inf) = %d\n", P, (unsigned long long)seed, iters,
         complete_limit, keepmax, (int)best.size() / 2);
  printf("  Paarzahl am Ende der Runden (Histogramm):");
  for (auto &kv : hist) printf(" %d:%lld", kv.first, kv.second);
  printf("\n");
  print_sel("ZEUGE", best);
  report_sel(best);
  return 0;
}

static int mode_eval(const char *fn) {
  FILE *f = fopen(fn, "r");
  if (!f) { perror(fn); return 1; }
  char line[1 << 16];
  while (fgets(line, sizeof line, f)) {
    if (strncmp(line, "ZEUGE", 5)) continue;
    auto S = parse_sel(line + 5);
    printf("Zeuge mit %d Elementen\n", (int)S.size());
    report_sel(S);
  }
  fclose(f);
  return 0;
}

// witnesses in the format of staerke5_baer_bruecke/zeugen.txt: "name: D/A D/A ..." (codes a*343+b*49+c*7+d)
static M2 dec7(int e) { int d = e % 7; e /= 7; int c = e % 7; e /= 7; int b = e % 7; e /= 7; return mk(e, b, c, d); }
static int mode_evalda(const char *fn) {
  FILE *f = fopen(fn, "r");
  if (!f) { perror(fn); return 1; }
  char line[8192];
  while (fgets(line, sizeof line, f)) {
    if (line[0] == '#' || line[0] == '\n') continue;
    char *p = strstr(line, ": ");
    if (!p) continue;
    std::string name(line, p - line);
    p++;
    std::vector<El> S;
    int d, a, n;
    while (sscanf(p, " %d/%d%n", &d, &a, &n) == 2) { S.push_back(el_from_AD(dec7(a), dec7(d))); p += n; }
    printf("%s\n", name.c_str());
    print_sel("ZEUGE", S);
    report_sel(S);
  }
  fclose(f);
  return 0;
}

int main(int argc, char **argv) {
  setvbuf(stdout, nullptr, _IOLBF, 0);
  if (argc < 3) { fprintf(stderr, "usage: paare mode p ...\n"); return 1; }
  std::string mode = argv[1];
  init_field(atoi(argv[2]));
  init_tables();
  if (mode == "verify") return mode_verify();
  if (mode == "knuth") return mode_knuth(atoi(argv[3]), atoi(argv[4]), strtoull(argv[5], 0, 10));
  if (mode == "exact") return mode_exact(atoi(argv[3]));
  if (mode == "heur") return mode_heur(strtoull(argv[3], 0, 10), atoll(argv[4]), argc > 5 ? atoll(argv[5]) : 0, argc > 6 ? atoi(argv[6]) : 3);
  if (mode == "eval") return mode_eval(argv[3]);
  if (mode == "symlns") return mode_symlns(atoi(argv[3]), strtoull(argv[4], 0, 10), atoi(argv[5]), atoll(argv[6]), argc > 7 ? argv[7] : nullptr);
  if (mode == "ext") return mode_ext(argv[3], argc > 4 ? atoll(argv[4]) : -1);
  if (mode == "sym") return mode_sym(atoi(argv[3]), strtoull(argv[4], 0, 10), atoll(argv[5]), argc > 6 ? atoi(argv[6]) : 1);
  if (mode == "ziel") return mode_ziel(atoi(argv[3]), strtoull(argv[4], 0, 10), atoi(argv[5]), atoll(argv[6]));
  if (mode == "evalda") return mode_evalda(argv[3]);
  fprintf(stderr, "unknown mode\n");
  return 1;
}
