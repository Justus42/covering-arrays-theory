// Gemeinsame Hilfen: Punkte 0..n-1, Kantennummern, Tripel als Bitmasken.
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <vector>
using U = uint64_t;
struct Geo {
  int n, ne = 0, nt = 0;
  int eid[16][16];
  std::vector<int> ea, eb;            // Kante -> Endpunkte
  std::vector<std::array<int, 3>> tv; // Tripel -> Punkte (aufsteigend)
  std::vector<U> tedges;              // Tripel -> Kantenmaske
  std::vector<std::array<int, 3>> te; // Tripel -> Kanten
  std::vector<std::vector<int>> tri_of_edge;
  int tid[16][16][16];
  explicit Geo(int n_) : n(n_) {
    for (int i = 0; i < n; i++)
      for (int j = i + 1; j < n; j++) {
        eid[i][j] = eid[j][i] = ne++;
        ea.push_back(i), eb.push_back(j);
      }
    assert(ne <= 64);
    tri_of_edge.resize(ne);
    for (int a = 0; a < n; a++)
      for (int b = a + 1; b < n; b++)
        for (int c = b + 1; c < n; c++) {
          tv.push_back({a, b, c});
          te.push_back({eid[a][b], eid[a][c], eid[b][c]});
          tedges.push_back((U(1) << eid[a][b]) | (U(1) << eid[a][c]) | (U(1) << eid[b][c]));
          for (int x : {eid[a][b], eid[a][c], eid[b][c]})
            tri_of_edge[x].push_back(nt);
          int p[3] = {a, b, c};
          std::sort(p, p + 3);
          do tid[p[0]][p[1]][p[2]] = nt; while (std::next_permutation(p, p + 3));
          nt++;
        }
  }
};
