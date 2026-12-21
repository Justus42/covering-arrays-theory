#include "signature.hpp"
#include <set>
using namespace std;
using U = uint64_t;
struct Item {
  int vertices;
  U edges;
  int orbit;
};
int number[11][11], orbit_id[2048], orbit_count;
U all, pair_orbits;
vector<Item> orbit[44], triangular[55], selected;
Signatures signatures(11, {0, 5});
int cycles, first_classes;
int shift(int mask, int s) {
  int result = mask & 1024;
  for (int i = 0; i < 10; i++)
    if (mask >> i & 1)
      result |= 1 << (5 * (i / 5) + (i + s) % 5);
  return result;
}
int pairmask(int a, int b) { return (1 << a) | (1 << b); }
U edges(int mask) {
  U result = 0;
  for (int i = 0; i < 11; i++)
    if (mask >> i & 1)
      for (int j = 0; j < i; j++)
        if (mask >> j & 1)
          result |= U(1) << number[i][j];
  return result;
}
void emit() {
  vector<int> colour(2048, -1);
  assert(selected.size() == 44);
  for (int i = 0; i < 44; i++)
    for (int s = 0; s < 5; s++) {
      int t = shift(selected[i].vertices, s);
      assert(colour[t] == -1);
      colour[t] = (i < 21 ? 0 : 5) + s;
    }
  signatures.add(colour);
}
// One member of each remaining orbit must cover the remaining edges exactly.
// The seven orbits of residual pairs are explicit items here.
void second(U left, U free_edges, int once, int twice) {
  if (!left) {
    assert(!free_edges);
    emit();
    return;
  }
  int best = 6, idx = -1;
  for (U l = left; l; l &= l - 1) {
    int i = __builtin_ctzll(l), n = 0;
    for (auto t : orbit[i])
      if ((t.edges & free_edges) == t.edges &&
          (!(pair_orbits >> i & 1) || !(t.vertices & twice)))
        n++;
    if (!n)
      return;
    if (n < best)
      best = n, idx = i;
  }
  for (auto t : orbit[idx]) {
    if ((t.edges & free_edges) != t.edges)
      continue;
    int p = (pair_orbits >> idx & 1) ? t.vertices : 0;
    if (p & twice)
      continue;
    selected.push_back(t);
    second(left ^ (U(1) << idx), free_edges ^ t.edges, once | p,
           twice | (once & p));
    selected.pop_back();
  }
}
// Complete the first colour by decomposing K11 minus a 4-cycle into triangles.
void first(U remaining, U left) {
  if (!remaining) {
    first_classes++;
    // Normalise the second colour by the first available triple orbit.
    int i = __builtin_ctzll(left & ~pair_orbits);
    Item t = orbit[i][0];
    selected.push_back(t);
    second(left ^ (U(1) << i), all ^ t.edges, 0, 0);
    selected.pop_back();
    return;
  }
  int best = 10, idx = -1;
  for (U l = remaining; l; l &= l - 1) {
    int i = __builtin_ctzll(l), n = 0;
    for (auto t : triangular[i])
      if ((remaining & t.edges) == t.edges && (left >> t.orbit & 1))
        n++;
    if (!n)
      return;
    if (n < best)
      best = n, idx = i;
  }
  for (auto t : triangular[idx])
    if ((remaining & t.edges) == t.edges && (left >> t.orbit & 1)) {
      selected.push_back(t);
      first(remaining ^ t.edges, left ^ (U(1) << t.orbit));
      selected.pop_back();
    }
}
int main() {
  int n = 0;
  for (int i = 0; i < 11; i++)
    for (int j = 0; j < i; j++)
      number[i][j] = number[j][i] = n++;
  all = (U(1) << 55) - 1;
  for (int size : {2, 3}) {
    for (int i = 1; i < 2048; i++)
      if (__builtin_popcount(i) == size) {
        bool least = true;
        for (int s = 1; s < 5; s++)
          if (shift(i, s) < i)
            least = false;
        if (!least)
          continue;
        for (int s = 0; s < 5; s++) {
          int v = shift(i, s);
          Item t{v, edges(v), orbit_count};
          orbit_id[v] = orbit_count;
          orbit[orbit_count].push_back(t);
          if (size == 3)
            for (U l = t.edges; l; l &= l - 1)
              triangular[__builtin_ctzll(l)].push_back(t);
        }
        orbit_count++;
      }
    if (size == 2)
      pair_orbits = (U(1) << orbit_count) - 1;
  }
  assert(orbit_count == 44);
  set<U> done;
  for (int a = 0; a < 11; a++)
    for (int b = 0; b < 11; b++)
      for (int c = 0; c < 11; c++)
        for (int d = 0; d < 11; d++) {
          if (set<int>{a, b, c, d}.size() != 4)
            continue;
          selected.clear();
          U used = 0, rot[5] = {};
          for (int v : {pairmask(a, b), pairmask(b, c), pairmask(c, d),
                        pairmask(d, a)}) {
            int i = orbit_id[v];
            used |= U(1) << i;
            selected.push_back({v, edges(v), i});
            for (int s = 0; s < 5; s++)
              rot[s] |= edges(shift(v, s));
          }
          if (__builtin_popcountll(used) != 4 || done.count(rot[0]))
            continue;
          done.insert(rot, rot + 5);
          cycles++;
          first(all ^ rot[0], ((U(1) << 44) - 1) ^ used);
        }
  cout << "q=11 C5 cycle representatives=" << cycles
       << " first classes=" << first_classes << "\n";
  signatures.report();
}
