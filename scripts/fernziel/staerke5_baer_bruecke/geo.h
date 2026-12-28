// Geometry of PG(2,49) over F_49 = F_7(theta), theta^2 = 3 (as in Dot / Gegenlese Opus).
// Field elements are ints 0..48, x = a + 7 b  <->  a + b*theta.
// Dual-plane coordinates of the arcs K(u): points [m : c : z]; V = [0:1:0].
// Pi_lam = diag(1, lam, 1) Pi_0, Pi_0 = PG(2,7); Pi_1 = Pi_theta.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <string>
#include <algorithm>
#include <set>
#include <map>
#include <array>

namespace geo {
const int P = 7, Q = 49, NN = 3;  // theta^2 = NN
inline int md(int x) { x %= P; return x < 0 ? x + P : x; }
int ADD[Q][Q], SUB[Q][Q], MUL[Q][Q], INV[Q];
inline int fe(int a, int b) { return md(a) + P * md(b); }
inline int re(int x) { return x % P; }
inline int im(int x) { return x / P; }
const int TH = 7;  // theta

void init_field() {
  for (int x = 0; x < Q; x++)
    for (int y = 0; y < Q; y++) {
      int a = re(x), b = im(x), c = re(y), d = im(y);
      ADD[x][y] = fe(a + c, b + d);
      SUB[x][y] = fe(a - c, b - d);
      MUL[x][y] = fe(a * c + NN * b * d, a * d + b * c);
    }
  INV[0] = 0;
  for (int x = 1; x < Q; x++)
    for (int y = 1; y < Q; y++)
      if (MUL[x][y] == 1) INV[x] = y;
}

typedef std::array<int, 3> V3;
int NPT = 0;
std::vector<V3> PT;              // normalized point vectors (also used for lines)
std::vector<int> IDX;            // code -> index
std::vector<std::array<int, 50>> ON;  // ON[l] = points on line l (line l has vector PT[l])
inline int code(const V3 &v) { return (v[0] * Q + v[1]) * Q + v[2]; }
V3 norm(V3 v) {
  int f = 0;
  for (int i = 0; i < 3; i++) if (v[i]) { f = v[i]; break; }
  if (!f) return v;
  int g = INV[f];
  for (int i = 0; i < 3; i++) v[i] = MUL[v[i]][g];
  return v;
}
inline int dot(const V3 &a, const V3 &b) { return ADD[ADD[MUL[a[0]][b[0]]][MUL[a[1]][b[1]]]][MUL[a[2]][b[2]]]; }
inline int pidx(const V3 &v) { return IDX[code(norm(v))]; }
V3 cross(const V3 &a, const V3 &b) {
  V3 r;
  r[0] = SUB[MUL[a[1]][b[2]]][MUL[a[2]][b[1]]];
  r[1] = SUB[MUL[a[2]][b[0]]][MUL[a[0]][b[2]]];
  r[2] = SUB[MUL[a[0]][b[1]]][MUL[a[1]][b[0]]];
  return r;
}
inline int join(int p, int q) { return pidx(cross(PT[p], PT[q])); }

void init_plane() {
  init_field();
  IDX.assign(Q * Q * Q, -1);
  for (int x = 0; x < Q; x++)
    for (int y = 0; y < Q; y++)
      for (int z = 0; z < Q; z++) {
        V3 v = {x, y, z};
        if (!x && !y && !z) continue;
        V3 n = norm(v);
        if (n == v) { IDX[code(v)] = (int)PT.size(); PT.push_back(v); }
      }
  NPT = (int)PT.size();  // 2451
  ON.resize(NPT);
  for (int l = 0; l < NPT; l++) {
    int k = 0;
    for (int p = 0; p < NPT; p++)
      if (dot(PT[l], PT[p]) == 0) ON[l][k++] = p;
    if (k != Q + 1) { fprintf(stderr, "plane init\n"); exit(1); }
  }
}

// --- 2x2 matrices over F_7, row vectors u*A, code a*343+b*49+c*7+d (rows (a,b),(c,d))
struct M2 { int a, b, c, d; };
inline M2 dec(int e) { M2 r; r.d = e % 7; e /= 7; r.c = e % 7; e /= 7; r.b = e % 7; e /= 7; r.a = e; return r; }
inline int enc(M2 x) { return ((x.a * 7 + x.b) * 7 + x.c) * 7 + x.d; }
inline M2 mk(int a, int b, int c, int d) { return M2{md(a), md(b), md(c), md(d)}; }
inline M2 mmul(M2 x, M2 y) { return mk(x.a * y.a + x.b * y.c, x.a * y.b + x.b * y.d, x.c * y.a + x.d * y.c, x.c * y.b + x.d * y.d); }
inline M2 msub(M2 x, M2 y) { return mk(x.a - y.a, x.b - y.b, x.c - y.c, x.d - y.d); }
inline M2 madd(M2 x, M2 y) { return mk(x.a + y.a, x.b + y.b, x.c + y.c, x.d + y.d); }
inline M2 msc(M2 x, int s) { return mk(s * x.a, s * x.b, s * x.c, s * x.d); }
inline int mdet(M2 x) { return md(x.a * x.d - x.b * x.c); }
inline std::array<int, 2> vm(std::array<int, 2> u, M2 A) { return {md(u[0] * A.a + u[1] * A.c), md(u[0] * A.b + u[1] * A.d)}; }
inline int inv7(int x) { x = md(x); for (int y = 1; y < 7; y++) if (x * y % 7 == 1) return y; return 0; }

// slope m = a + b theta of a trace-free D with D^2 = mu I (Dot §1.1):  D = 1/(bN) [[a, a^2-b^2 N], [-1, -a]]
int slope_of(M2 D) {
  int b = md(-inv7(NN * D.c));
  int a = md(D.a * b * NN);
  if (D.b != md((a * a - b * b * NN) * inv7(b * NN)) || D.d != md(-D.a)) { fprintf(stderr, "D not in class\n"); exit(1); }
  return fe(a, b);
}
M2 D_of(int m) {
  int a = re(m), b = im(m);
  int k = inv7(b * NN);
  return mk(a * k, (a * a - b * b * NN) * k, -k, -a * k);
}

// rank over F_7
int rank7(int r, int c, int *m) {
  int rk = 0;
  for (int col = 0; col < c && rk < r; col++) {
    int piv = -1;
    for (int i = rk; i < r; i++) if (m[i * c + col]) { piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < c; j++) std::swap(m[rk * c + j], m[piv * c + j]);
    int iv = inv7(m[rk * c + col]);
    for (int j = 0; j < c; j++) m[rk * c + j] = m[rk * c + j] * iv % 7;
    for (int i = 0; i < r; i++)
      if (i != rk && m[i * c + col]) {
        int f = m[i * c + col];
        for (int j = 0; j < c; j++) m[i * c + j] = md(m[i * c + j] - f * m[rk * c + j]);
      }
    rk++;
  }
  return rk;
}
// DD: x D_i + y - u B_i = 0 (i = 1,2,3) has only the trivial solution
bool dd6(const M2 *D, const M2 *B) {
  int m[36];
  for (int i = 0; i < 3; i++) {
    M2 blk[3] = {D[i], mk(1, 0, 0, 1), msc(B[i], -1)};
    for (int r = 0; r < 3; r++) {
      m[(2 * r) * 6 + 2 * i] = blk[r].a; m[(2 * r) * 6 + 2 * i + 1] = blk[r].b;
      m[(2 * r + 1) * 6 + 2 * i] = blk[r].c; m[(2 * r + 1) * 6 + 2 * i + 1] = blk[r].d;
    }
  }
  return rank7(6, 6, m) == 6;
}

// K(u)-point of label m with trace (X,Y) = u A_m in beta_0:  [m : Y - m X : 1]
inline int kpoint(int m, int X, int Y) {
  int c = SUB[fe(Y, 0)][MUL[m][fe(X, 0)]];
  return pidx(V3{m, c, 1});
}
const V3 VINF = {0, 1, 0};

// Baer subplane Pi_lam: points [m : lam*c : z] with (m,c,z) in PG(2,7); its lines as point sets
std::vector<int> lam_reps() {  // F_49^* / F_7^*: 1 and k + theta
  std::vector<int> r = {1};
  for (int k = 0; k < 7; k++) r.push_back(fe(k, 1));
  return r;
}
// lines of Pi_lam (57), each as the full line index in PG(2,49)
std::vector<int> baer_lines(int lam) {
  std::set<int> s;
  int il = INV[lam];
  for (int a = 0; a < 7; a++)
    for (int b = 0; b < 7; b++)
      for (int c = 0; c < 7; c++) {
        if (!a && !b && !c) continue;
        // alpha m + beta (c/lam) + gamma z = 0  ->  line vector (alpha, beta/lam, gamma)
        V3 l = {fe(a, 0), MUL[fe(b, 0)][il], fe(c, 0)};
        s.insert(pidx(l));
      }
  return std::vector<int>(s.begin(), s.end());
}
std::vector<int> baer_points(int lam) {
  std::set<int> s;
  for (int a = 0; a < 7; a++)
    for (int b = 0; b < 7; b++)
      for (int c = 0; c < 7; c++) {
        if (!a && !b && !c) continue;
        s.insert(pidx(V3{fe(a, 0), MUL[fe(b, 0)][lam], fe(c, 0)}));
      }
  return std::vector<int>(s.begin(), s.end());
}

// ---- arc analysis
struct ArcInfo {
  bool arc;
  std::vector<int> cnt;      // |line cap K|
  std::vector<int> sec;      // number of secants through each point (points of K: -1)
  std::vector<int> tau;      // number of tangents through each point
};
ArcInfo analyse(const std::vector<int> &K) {
  ArcInfo r;
  r.cnt.assign(NPT, 0);
  std::vector<char> inK(NPT, 0);
  for (int p : K) inK[p] = 1;
  for (int l = 0; l < NPT; l++)
    for (int i = 0; i < Q + 1; i++)
      if (inK[ON[l][i]]) r.cnt[l]++;
  r.arc = true;
  for (int l = 0; l < NPT; l++) if (r.cnt[l] > 2) r.arc = false;
  r.sec.assign(NPT, 0);
  r.tau.assign(NPT, 0);
  for (int l = 0; l < NPT; l++) {
    if (r.cnt[l] == 2)
      for (int i = 0; i < Q + 1; i++) r.sec[ON[l][i]]++;
    if (r.cnt[l] == 1)
      for (int i = 0; i < Q + 1; i++) r.tau[ON[l][i]]++;
  }
  for (int p : K) r.sec[p] = -1;
  return r;
}

// free Baer sublines: all Baer sublines whose 8 points are free (not in K, on no secant)
// returns number of distinct such sublines; collects them (sorted point lists)
int free_sublines(const std::vector<char> &fr, std::set<std::vector<int>> *out) {
  std::set<std::vector<int>> S;
  for (int l = 0; l < NPT; l++) {
    std::vector<int> F;
    for (int i = 0; i < Q + 1; i++) if (fr[ON[l][i]]) F.push_back(ON[l][i]);
    if ((int)F.size() < 8) continue;
    // base a = F[i], b = F[j]: subline {a*s + beta*b*r}, beta chosen so that third point is c
    for (size_t i = 0; i < F.size(); i++)
      for (size_t j = i + 1; j < F.size(); j++)
        for (size_t k = j + 1; k < F.size(); k++) {
          const V3 &a = PT[F[i]], &b = PT[F[j]], &c = PT[F[k]];
          // find alpha, beta with c ~ alpha a + beta b ; try all
          int al = -1, be = -1;
          for (int i1 = 0; i1 < 3 && al < 0; i1++)
            for (int j1 = i1 + 1; j1 < 3 && al < 0; j1++) {
              int det = SUB[MUL[a[i1]][b[j1]]][MUL[a[j1]][b[i1]]];
              if (!det) continue;
              int id = INV[det];
              // x a + y b = c on coords i1, j1
              al = MUL[SUB[MUL[c[i1]][b[j1]]][MUL[c[j1]][b[i1]]]][id];
              be = MUL[SUB[MUL[a[i1]][c[j1]]][MUL[a[j1]][c[i1]]]][id];
            }
          if (al <= 0 || be <= 0) continue;
          if (al < 0) continue;
          std::vector<int> sub;
          bool ok = true;
          for (int s = 0; s < 8 && ok; s++) {
            int ss = s < 7 ? fe(s, 0) : 0, rr = s < 7 ? 1 : 1;
            V3 v;
            if (s < 7) v = {ADD[MUL[MUL[a[0]][al]][ss]][MUL[b[0]][be]], ADD[MUL[MUL[a[1]][al]][ss]][MUL[b[1]][be]], ADD[MUL[MUL[a[2]][al]][ss]][MUL[b[2]][be]]};
            else v = a;
            (void)rr;
            int pt = pidx(v);
            if (!fr[pt]) ok = false;
            sub.push_back(pt);
          }
          if (ok) { std::sort(sub.begin(), sub.end()); S.insert(sub); }
        }
  }
  if (out) *out = S;
  return (int)S.size();
}

// deterministic RNG (portable)
struct Rng {
  uint64_t s;
  explicit Rng(uint64_t x) : s(x * 0x9E3779B97F4A7C15ULL + 1) {}
  uint64_t next() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
  int below(int n) { return (int)(next() % (uint64_t)n); }
};
}  // namespace geo
