// Data part 2: own local search for DD selections (p = 7), then the pencil statistic
//   Z(m,j) = #{u in PG(1,7) : u dA || u dB}   (Z == 0 for all pairs  <=>  b0 free for every u).
// Candidate A-sets: "frei" = all of GL(2,7); "andre:<mask>" = Andre spread set at marking (oo,0)
// (mask bit j-1 <-> norm j switched, as in staerke5_dd_maximum_p7/common.h; 0 = regular, 1 = Hall).
// Usage: ddsuche <cands> <runs> <steps> <seed>
#include "geo.h"
using namespace geo;

// Marking (first, second) of the spread {x=0 (index 0), y=0 (index 1), y = x A_i (index 2+i)}:
// first -> x=0, second -> y=0; returns the 48 graph matrices of the other components
// (same convention as staerke5_dd_maximum_p7/common.h, marked_graphs).
std::vector<M2> remark(const std::vector<M2> &A, int first, int second) {
  std::vector<std::array<std::array<int, 4>, 2>> comp;
  comp.push_back({{{0, 0, 1, 0}, {0, 0, 0, 1}}});
  comp.push_back({{{1, 0, 0, 0}, {0, 1, 0, 0}}});
  for (auto &m : A) comp.push_back({{{1, 0, m.a, m.b}, {0, 1, m.c, m.d}}});
  int Qm[4][8];
  for (int t = 0; t < 4; t++) {
    Qm[0][t] = comp[second][0][t]; Qm[1][t] = comp[second][1][t];
    Qm[2][t] = comp[first][0][t]; Qm[3][t] = comp[first][1][t];
  }
  for (int i = 0; i < 4; i++) for (int j = 4; j < 8; j++) Qm[i][j] = (j - 4 == i);
  for (int c = 0; c < 4; c++) {
    int piv = -1;
    for (int i = c; i < 4; i++) if (Qm[i][c]) { piv = i; break; }
    if (piv < 0) { fprintf(stderr, "marking\n"); exit(1); }
    for (int j = 0; j < 8; j++) std::swap(Qm[c][j], Qm[piv][j]);
    int iv = inv7(Qm[c][c]);
    for (int j = 0; j < 8; j++) Qm[c][j] = Qm[c][j] * iv % 7;
    for (int i = 0; i < 4; i++)
      if (i != c && Qm[i][c]) { int fct = Qm[i][c]; for (int j = 0; j < 8; j++) Qm[i][j] = md(Qm[i][j] - fct * Qm[c][j]); }
  }
  std::vector<M2> out;
  for (int c = 0; c < (int)comp.size(); c++) {
    if (c == first || c == second) continue;
    int w[2][4];
    for (int k = 0; k < 2; k++)
      for (int t = 0; t < 4; t++) {
        int acc = 0;
        for (int u = 0; u < 4; u++) acc += comp[c][k][u] * Qm[u][4 + t];
        w[k][t] = md(acc);
      }
    M2 Aa = mk(w[0][0], w[0][1], w[1][0], w[1][1]), Ab = mk(w[0][2], w[0][3], w[1][2], w[1][3]);
    int k = inv7(mdet(Aa));
    M2 Ai = mk(k * Aa.d, -k * Aa.b, -k * Aa.c, k * Aa.a);
    out.push_back(mmul(Ai, Ab));
  }
  return out;
}

std::vector<M2> cand_set(const std::string &t) {
  std::vector<M2> A;
  if (t == "frei") {
    for (int e = 0; e < 2401; e++) { M2 x = dec(e); if (mdet(x)) A.push_back(x); }
  } else if (t.rfind("andre:", 0) == 0) {
    int mask = atoi(t.c_str() + 6);
    int f = 0, s2 = 1;
    size_t at = t.find('@');
    if (at != std::string::npos) sscanf(t.c_str() + at + 1, "%d,%d", &f, &s2);
    M2 TAU = mk(1, 0, 0, 6);
    for (int a0 = 0; a0 < 7; a0++)
      for (int a1 = 0; a1 < 7; a1++) {
        if (!a0 && !a1) continue;
        int nn = md(a0 * a0 - 3 * a1 * a1);
        M2 m = mk(a0, a1, 3 * a1, a0);
        if (mask >> (nn - 1) & 1) m = mmul(TAU, m);
        A.push_back(m);
      }
    if (f != 0 || s2 != 1) A = remark(A, f, s2);
  } else { fprintf(stderr, "cands?\n"); exit(1); }
  return A;
}

struct Edge { int m; M2 D, A, B; };

bool pair_ok(const Edge &x, const Edge &y) {
  return x.m != y.m && mdet(msub(x.A, y.A)) && mdet(msub(x.B, y.B));
}
bool triple_ok(const Edge &x, const Edge &y, const Edge &z) {
  M2 D[3] = {x.D, y.D, z.D}, B[3] = {x.B, y.B, z.B};
  return dd6(D, B);
}
int Zpair(const Edge &x, const Edge &y) {
  M2 dA = msub(x.A, y.A), dB = msub(x.B, y.B);
  int z = 0;
  for (int lam = 0; lam < 7; lam++) if (!mdet(msub(dB, msc(dA, lam)))) z++;  // u(dB - lam dA) = 0 solvable
  return z;  // dA invertible, so lam = oo never counts
}


// DD-A (STAERKE5_DD_MAXIMUM_P7_OPUS §1): DD(i,j,k) <=> det(A_k - F - E D_k^{-1}) != 0,
// F = (B_j - B_i)(D_j - D_i)^{-1}, E = B_i - F D_i.  Pair: det(A_k D_k - B_i) != 0, A_k != A_i.
const int W = 32;  // 32*64 = 2048 >= 2016 bits
typedef std::array<uint64_t, W> Mask;
M2 minvm(M2 x) { int k = inv7(mdet(x)); return mk(k * x.d, -k * x.b, -k * x.c, k * x.a); }

int main(int argc, char **argv) {
  init_field();
  if (argc < 5) { fprintf(stderr, "usage\n"); return 1; }
  auto C = cand_set(argv[1]);
  int nC = (int)C.size();
  int runs = atoi(argv[2]);
  long steps = atol(argv[3]);
  Rng rng(atoll(argv[4]));
  bool buendel = argc > 5 && std::string(argv[5]) == "buendel";  // enforce Z == 0 on all pairs
  std::vector<int> labels;
  for (int m = 0; m < 49; m++) if (im(m)) labels.push_back(m);
  int nL = (int)labels.size();
  std::vector<M2> DL(nL), DI(nL);
  for (int k = 0; k < nL; k++) { DL[k] = D_of(labels[k]); DI[k] = minvm(DL[k]); }
  // bad[X] = { a : det(C_a - X) == 0 }
  std::vector<Mask> bad(2401);
  for (int e = 0; e < 2401; e++) {
    Mask m{}; M2 X = dec(e);
    for (int a = 0; a < nC; a++) if (!mdet(msub(C[a], X))) m[a / 64] |= 1ULL << (a % 64);
    bad[e] = m;
  }
  Mask full{};
  for (int a = 0; a < nC; a++) full[a / 64] |= 1ULL << (a % 64);
  // rotations E_k^lam = a' I + b' N D_k for lam = k' + theta (the 7 pencil members other than A; b' != 0)
  std::vector<std::vector<M2>> ER(7, std::vector<M2>(nL)), ERI(7, std::vector<M2>(nL));
  for (int r = 0; r < 7; r++)
    for (int k = 0; k < nL; k++) {
      int il = INV[fe(r, 1)];
      ER[r][k] = madd(mk(re(il), 0, 0, re(il)), msc(DL[k], im(il) * NN));
      ERI[r][k] = minvm(ER[r][k]);
    }
  printf("Kandidaten %s (%d Matrizen), %d Laeufe x %ld Schritte%s\n", argv[1], nC, runs, steps,
         buendel ? ", Buendelbedingung erzwungen" : "");
  std::map<int, std::array<long, 4>> stuck;  // size -> (#maximal states, #pairs, #pairs Z>0, #states Z==0)
  int best = 0;
  std::vector<Edge> bestS;
  for (int r = 0; r < runs; r++) {
    std::vector<int> Sk, Sa;  // label index, candidate index
    std::vector<M2> SB;
    std::vector<std::vector<long>> tabu(nL, std::vector<long>(nC, 0));
    for (long it = 1; it <= steps; it++) {
      int ns = (int)Sk.size();
      std::vector<int> used(nL, 0);
      for (int k : Sk) used[k] = 1;
      std::vector<std::pair<int, int>> cand;
      int nfeas = 0;
      for (int k = 0; k < nL; k++) {
        if (used[k]) continue;
        Mask v = full;
        for (int i = 0; i < ns; i++) {
          v[Sa[i] / 64] &= ~(1ULL << (Sa[i] % 64));
          const Mask &ba = bad[enc(C[Sa[i]])];  // det(A_k - A_i) != 0 (automatic inside a spread set)
          for (int w = 0; w < W; w++) v[w] &= ~ba[w];
          const Mask &b = bad[enc(mmul(SB[i], DI[k]))];
          for (int w = 0; w < W; w++) v[w] &= ~b[w];
          if (buendel)  // det(A_k E_k - A_i E_i) != 0  <=>  A_k not in bad[A_i E_i E_k^{-1}]
            for (int r = 0; r < 7; r++) {
              const Mask &b2 = bad[enc(mmul(mmul(C[Sa[i]], ER[r][Sk[i]]), ERI[r][k]))];
              for (int w = 0; w < W; w++) v[w] &= ~b2[w];
            }
        }
        for (int i = 0; i < ns; i++)
          for (int j = 0; j < i; j++) {
            M2 F = mmul(msub(SB[j], SB[i]), minvm(msub(DL[Sk[j]], DL[Sk[i]])));
            M2 E = msub(SB[i], mmul(F, DL[Sk[i]]));
            const Mask &b = bad[enc(madd(F, mmul(E, DI[k])))];
            for (int w = 0; w < W; w++) v[w] &= ~b[w];
          }
        for (int w = 0; w < W; w++) {
          uint64_t x = v[w];
          while (x) {
            int a = w * 64 + __builtin_ctzll(x); x &= x - 1;
            nfeas++;
            if (tabu[k][a] < it) cand.push_back({k, a});
          }
        }
      }
      if (nfeas == 0 && ns > 0) {  // maximal state: record pencil statistic
        long np = 0, pz = 0;
        for (int i = 0; i < ns; i++)
          for (int j = i + 1; j < ns; j++) {
            Edge x{labels[Sk[i]], DL[Sk[i]], C[Sa[i]], SB[i]}, y{labels[Sk[j]], DL[Sk[j]], C[Sa[j]], SB[j]};
            np++; pz += Zpair(x, y) > 0;
          }
        auto &t = stuck[ns];
        t[0]++; t[1] += np; t[2] += pz; t[3] += pz == 0;
      }
      if (!cand.empty()) {
        auto c = cand[rng.below((int)cand.size())];
        Sk.push_back(c.first); Sa.push_back(c.second); SB.push_back(mmul(C[c.second], DL[c.first]));
      } else if (ns) {
        int i = rng.below(ns);
        tabu[Sk[i]][Sa[i]] = it + 5 + rng.below(10);
        Sk.erase(Sk.begin() + i); Sa.erase(Sa.begin() + i); SB.erase(SB.begin() + i);
      }
      if ((int)Sk.size() > best) {
        best = (int)Sk.size(); bestS.clear();
        for (size_t i = 0; i < Sk.size(); i++) bestS.push_back(Edge{labels[Sk[i]], DL[Sk[i]], C[Sa[i]], SB[i]});
      }
    }
  }
  // verify best by 6x6 ranks
  bool ok = true;
  for (size_t i = 0; i < bestS.size(); i++)
    for (size_t j = i + 1; j < bestS.size(); j++) {
      if (!pair_ok(bestS[i], bestS[j])) ok = false;
      for (size_t k = j + 1; k < bestS.size(); k++) if (!triple_ok(bestS[i], bestS[j], bestS[k])) ok = false;
    }
  printf("maximale Zustaende je Groesse: Anzahl, Paare, Paare mit Z>0, Zustaende mit Z==0 ueberall\n");
  for (auto &kv : stuck)
    printf("  %2d: %6ld %8ld %8ld %6ld\n", kv.first, kv.second[0], kv.second[1], kv.second[2], kv.second[3]);
  printf("bester Zeuge (%d, 6x6-Pruefung %s):", best, ok ? "ja" : "NEIN");
  for (auto &e : bestS) printf(" %d/%d", enc(e.D), enc(e.A));
  printf("\n");
  // same witness as data line for zeugen (A-set "frei": arbitrary partial spread set)
  printf("ZEUGE %s%s_%d:", argv[1], buendel ? "+buendel" : "", best);
  for (auto &e : bestS) printf(" %d/%d", enc(e.D), enc(e.A));
  printf("\n");
  return 0;
}
