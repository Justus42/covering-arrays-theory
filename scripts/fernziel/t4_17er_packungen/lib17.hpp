// Alle beschrifteten 17er-Packungen auf 11 Punkten: Bild der 15 120 Zerlegungen
// von K_11 - C4(0123) unter je einer Permutation pro Viererzyklus (990 Zyklen).
#pragma once
#include "common.hpp"
#include <fstream>
#include <numeric>
#include <sstream>
#include <string>
struct T3 { U w[3]; };
inline bool inter(const T3 &a, const T3 &b) { return (a.w[0] & b.w[0]) | (a.w[1] & b.w[1]) | (a.w[2] & b.w[2]); }
struct Pack17 { T3 tri; U leave; };
inline void tset(T3 &a, int t) { a.w[t >> 6] |= U(1) << (t & 63); }
inline bool tget(const T3 &a, int t) { return a.w[t >> 6] >> (t & 63) & 1; }
inline std::vector<std::vector<int>> read_packings(const char *path) {
  std::ifstream f(path);
  std::vector<std::vector<int>> D;
  std::string line;
  while (std::getline(f, line)) {
    std::istringstream is(line);
    std::vector<int> t;
    int x;
    while (is >> x) t.push_back(x);
    D.push_back(t);
  }
  return D;
}
inline std::vector<Pack17> all17(const Geo &G, const std::vector<std::vector<int>> &D) {
  std::vector<Pack17> out;
  int n = G.n;
  for (int a = 0; a < n; a++)
    for (int b = 0; b < n; b++)
      for (int c = 0; c < n; c++)
        for (int d = 0; d < n; d++) {
          if (a == b || a == c || a == d || b == c || b == d || c == d) continue;
          // kanonischer Vertreter des Zyklus a-b-c-d-a: a kleinster, b < d
          if (!(a < b && a < c && a < d && b < d)) continue;
          int p[16], k = 4;
          p[0] = a, p[1] = b, p[2] = c, p[3] = d;
          for (int x = 0; x < n; x++)
            if (x != a && x != b && x != c && x != d) p[k++] = x;
          U lv = (U(1) << G.eid[a][b]) | (U(1) << G.eid[b][c]) | (U(1) << G.eid[c][d]) | (U(1) << G.eid[d][a]);
          for (auto &dd : D) {
            Pack17 P{{{0, 0, 0}}, lv};
            for (int t : dd) tset(P.tri, G.tid[p[G.tv[t][0]]][p[G.tv[t][1]]][p[G.tv[t][2]]]);
            out.push_back(P);
          }
        }
  return out;
}

inline std::vector<std::vector<int>> aut_of(const Geo &G, const std::vector<int> &D) {
  // Automorphismen einer Zerlegung von K_11 - C4(0123): liegen in D4 x S7.
  std::vector<std::vector<int>> out;
  std::vector<int> sorted = D;
  std::sort(sorted.begin(), sorted.end());
  std::vector<int> rest(7);
  std::iota(rest.begin(), rest.end(), 4);
  do
    for (int r = 0; r < 4; r++)
      for (int m = 0; m < 2; m++) {
        std::vector<int> p(11);
        for (int i = 0; i < 4; i++) p[i] = m ? (r + 4 - i) % 4 : (r + i) % 4;
        for (int i = 4; i < 11; i++) p[i] = rest[i - 4];
        std::vector<int> im;
        for (int t : D) im.push_back(G.tid[p[G.tv[t][0]]][p[G.tv[t][1]]][p[G.tv[t][2]]]);
        std::sort(im.begin(), im.end());
        if (im == sorted) out.push_back(p);
      }
  while (std::next_permutation(rest.begin(), rest.end()));
  return out;
}
// Bahnvertreter (kleinster Punkt) der Punktbahnen unter einer Gruppe.
inline std::vector<int> point_orbit_reps(const std::vector<std::vector<int>> &aut, int n = 11) {
  std::vector<int> orb(n, -1), reps;
  for (int x = 0; x < n; x++)
    if (orb[x] < 0) {
      reps.push_back(x);
      for (auto &p : aut) orb[p[x]] = x;
    }
  return reps;
}
