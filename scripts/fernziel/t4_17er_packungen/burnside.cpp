// Schritt 1, Weg B (ohne nauty): Bahnen der Gruppe G = Stab(C4) = D4 x S_{n-4}
// auf den Zerlegungen von K_n - C4(0123). Jede Isomorphie zweier 17er-Packungen
// mit diesem Rest erhaelt den Rest (einziger Viererzyklus) und liegt daher in G.
// Gezaehlt wird (i) Burnside: (1/|G|) sum_g Fix(g), (ii) explizit per
// Union-Find, mit Stabilisatorordnung je Bahn.
#include "common.hpp"
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <unordered_map>
int main(int argc, char **argv) {
  int n = atoi(argv[1]);
  Geo G(n);
  std::vector<std::vector<int>> D;
  std::string line;
  while (std::getline(std::cin, line)) {
    std::istringstream is(line);
    std::vector<int> t;
    int x;
    while (is >> x) t.push_back(x);
    std::sort(t.begin(), t.end());
    D.push_back(t);
  }
  // Schluessel: Tripelmenge als 3 Maschinenwoerter (165 Bits)
  struct K { U a, b, c; bool operator==(const K &o) const { return a == o.a && b == o.b && c == o.c; } };
  struct KH { size_t operator()(const K &k) const { return k.a * 0x9E3779B97F4A7C15ULL ^ k.b * 0xC2B2AE3D27D4EB4FULL ^ k.c; } };
  auto key = [](const std::vector<int> &t) { U w[3] = {0, 0, 0}; for (int x : t) w[x >> 6] |= U(1) << (x & 63); return K{w[0], w[1], w[2]}; };
  std::unordered_map<K, int, KH> idx;
  for (size_t i = 0; i < D.size(); i++) idx[key(D[i])] = i;
  assert(idx.size() == D.size());
  // D4 auf 0..3 (Zyklus 0-1-2-3): Drehungen und Spiegelungen.
  std::vector<std::array<int, 4>> d4;
  for (int r = 0; r < 4; r++) {
    d4.push_back({r, (r + 1) % 4, (r + 2) % 4, (r + 3) % 4});
    d4.push_back({r, (r + 3) % 4, (r + 2) % 4, (r + 1) % 4});
  }
  std::vector<int> rest(n - 4);
  std::iota(rest.begin(), rest.end(), 4);
  std::vector<int> parent(D.size());
  std::iota(parent.begin(), parent.end(), 0);
  auto find = [&](int a) { while (parent[a] != a) a = parent[a] = parent[parent[a]]; return a; };
  long long fixsum = 0, gsize = 0;
  std::vector<long long> stab(D.size(), 0);
  do {
    for (auto &d : d4) {
      int p[16];
      for (int i = 0; i < 4; i++) p[i] = d[i];
      for (int i = 4; i < n; i++) p[i] = rest[i - 4];
      gsize++;
      for (size_t i = 0; i < D.size(); i++) {
        U w[3] = {0, 0, 0};
        for (int t : D[i]) { int x = G.tid[p[G.tv[t][0]]][p[G.tv[t][1]]][p[G.tv[t][2]]]; w[x >> 6] |= U(1) << (x & 63); }
        auto it = idx.find(K{w[0], w[1], w[2]});
        assert(it != idx.end()); // G bildet die Menge in sich ab
        if (it->second == (int)i) fixsum++, stab[i]++;
        int a = find(i), b = find(it->second);
        if (a != b) parent[a] = b;
      }
    }
  } while (std::next_permutation(rest.begin(), rest.end()));
  std::map<int, std::pair<int, long long>> orb; // Wurzel -> (Groesse, Stab)
  for (size_t i = 0; i < D.size(); i++) {
    auto &o = orb[find(i)];
    o.first++;
    o.second = stab[i];
  }
  printf("n=%d |G|=%lld Zerlegungen %zu Burnside-Bahnen %lld Rest %lld\n", n, gsize, D.size(),
         fixsum / gsize, fixsum % gsize);
  printf("Union-Find-Bahnen %zu:", orb.size());
  for (auto &[r, o] : orb) {
    assert((long long)o.first * o.second == gsize);
    printf(" (Groesse %d, Stab %lld)", o.first, o.second);
  }
  printf("\n");
}
