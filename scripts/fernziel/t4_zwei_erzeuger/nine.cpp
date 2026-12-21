#include "signature.hpp"
#include <climits>
using namespace std;
using U = __uint128_t;
int id[512], v[120], f[120], nn;
U e[120];
vector<int> by[36];
vector<U> rep, fixedrows, other, chosen;
vector<int> occ[120];
int order;
bool free_action;
U rotate_row(U row) {
  U image = 0;
  for (int i = 0; i < nn; i++)
    if (row >> i & 1)
      image |= U(1) << f[i];
  return image;
}
// Partition edges into triples and leave edges. Even leave degrees follow
// from 8 neighbours minus twice the number of incident triples.
void gen(U left, int sz, U row) {
  if (sz > 9)
    return;
  if (!left) {
    U r = rotate_row(row);
    if (row == r)
      fixedrows.push_back(row);
    else {
      U group = row;
      for (int h = 1; h < order; h++) {
        if (r < row || (group & r))
          return;
        group |= r;
        r = rotate_row(r);
      }
      for (int i = 0; i < nn; i++)
        if (group >> i & 1)
          occ[i].push_back(other.size());
      rep.push_back(row);
      other.push_back(group);
    }
    return;
  }
  int i = __builtin_ctzll(left);
  for (int j : by[i])
    if ((e[j] & left) == e[j]) {
      if (j < 36) {
        bool bad = false;
        for (int x = v[j]; x; x &= x - 1) {
          int d = 0;
          for (int l = 0; l < 36; l++)
            if ((row >> l & 1) && (v[l] & (x & -x)))
              d++;
          if (d == 2)
            bad = true;
        }
        if (bad)
          continue;
      }
      gen(left ^ e[j], sz + (j < 36), row | (U(1) << j));
    }
}
Signatures *signatures;
void emit() {
  vector<int> colour(512, -1);
  int c = 0;
  for (U a : chosen) {
    U b = a;
    do {
      for (int i = 0; i < 120; i++)
        if (b >> i & 1)
          colour[v[i]] = c;
      c++;
      b = rotate_row(b);
    } while (a != b);
  }
  assert(c == 8);
  signatures->add(colour);
}
// Exact cover of all remaining items by disjoint colour orbits.
void solve(U left) {
  if (!left) {
    emit();
    return;
  }
  int best = INT_MAX, u = -1;
  for (int i = 0; i < 120; i++)
    if ((left >> i & 1) && occ[i].size() < best)
      best = occ[i].size(), u = i;
  for (int j : occ[u])
    if ((other[j] & left) == other[j]) {
      chosen.push_back(rep[j]);
      solve(left ^ other[j]);
      chosen.pop_back();
    }
}
int main(int argc, char **argv) {
  assert(argc == 2);
  free_action = string(argv[1]) == "free";
  order = free_action ? 3 : atoi(argv[1]);
  assert(order == 2 || order == 3);
  Signatures store(9, order == 2 ? vector<int>{0, 2, 4, 6}
                                 : vector<int>{0, 3, 6, 7});
  signatures = &store;
  for (int n : {2, 3})
    for (int z = 0; z < 512; z++)
      if (__builtin_popcount(z) == n)
        id[z] = nn, v[nn++] = z;
  for (int i = 0; i < nn; i++) {
    int z = v[i];
    int moved = 0;
    for (int x = 0; x < 9; x++)
      if (z >> x & 1) {
        int y = free_action || x < (8 / order) * order
                    ? x / order * order + (x + 1) % order
                    : x;
        moved |= 1 << y;
      }
    f[i] = id[moved];
    for (int j = 0; j < 36; j++)
      if ((z & v[j]) == v[j])
        e[i] |= U(1) << j, by[j].push_back(i);
  }
  gen((U(1) << 36) - 1, 0, 0);
  cout << "q=9 C" << order
       << " fixed rows, nontrivial row orbits: " << fixedrows.size() << " "
       << other.size() << endl;
  if (free_action) {
    // No fixed pair to prescribe the number of fixed colours. Allow any.
    for (auto row : fixedrows) {
      for (int i = 0; i < 120; i++)
        if (row >> i & 1)
          occ[i].push_back(other.size());
      rep.push_back(row);
      other.push_back(row);
    }
    solve((U(1) << 120) - 1);
    cout << "q=9 free C3 colourings=" << store.count << endl;
    return 0;
  }
  for (auto a : fixedrows)
    for (auto b : fixedrows)
      if (a < b && !(a & b))
        chosen = {a, b}, solve(((U(1) << 120) - 1) ^ a ^ b);
  store.report();
}
