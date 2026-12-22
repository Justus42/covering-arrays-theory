// Messung zur Klassenebene: Zahl der moeglichen Farbklassen (Dreiecke aus dem
// Restvorrat + Restkanten aus dem Paarvorrat, Restgrad <= 2), nach Groesse,
// wenn C1 (und optional C2) fixiert sind. Zerlegung der kleinsten offenen Kante.
#include "lib17.hpp"
#include <chrono>
#include <random>
#include <cstdlib>
Geo G(11);
T3 avail;
U pairs_avail;
long long cnt[20];
void gen(U freeE, int *deg, int nt) {
  if (!freeE) { cnt[nt]++; return; }
  int e = __builtin_ctzll(freeE), a = G.ea[e], b = G.eb[e];
  if ((pairs_avail >> e & 1) && deg[a] < 2 && deg[b] < 2) {
    deg[a]++, deg[b]++;
    gen(freeE ^ (U(1) << e), deg, nt);
    deg[a]--, deg[b]--;
  }
  for (int t : G.tri_of_edge[e])
    if (tget(avail, t) && (G.tedges[t] & freeE) == G.tedges[t]) gen(freeE ^ G.tedges[t], deg, nt + 1);
}
int main(int argc, char **argv) {
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  int r1 = atoi(argv[2]), k = atoi(argv[3]);
  std::mt19937_64 rng(99);
  std::vector<int> comp;
  for (size_t i = 0; i < A.size(); i++)
    if (!inter(A[i].tri, A[r1].tri) && !(A[i].leave & A[r1].leave)) comp.push_back(i);
  for (int p = 0; p <= k; p++) {
    avail = {{~U(0), ~U(0), (U(1) << 37) - 1}};
    pairs_avail = (U(1) << 55) - 1;
    std::vector<int> fixed{r1};
    if (p > 0) fixed.push_back(comp[rng() % comp.size()]);
    for (int r : fixed) {
      for (int w = 0; w < 3; w++) avail.w[w] &= ~A[r].tri.w[w];
      pairs_avail &= ~A[r].leave;
    }
    memset(cnt, 0, sizeof cnt);
    int deg[11] = {};
    auto t0 = std::chrono::steady_clock::now();
    gen((U(1) << 55) - 1, deg, 0);
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    printf("fixiert %zu Klassen: Klassen mit 17/16/15 Tripeln: %lld / %lld / %lld (%.1f s)\n", fixed.size(), cnt[17], cnt[16], cnt[15], dt);
    fflush(stdout);
  }
}
