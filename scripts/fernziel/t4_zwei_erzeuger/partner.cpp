#include <array>
#include <bitset>
#include <cassert>
#include <climits>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
using Wide = __uint128_t;
using Cover = bitset<220>;
int q, n, pairs, items, value[220], colour[220];
U edges[220];
Wide conflict[220];
vector<int> by[55], occ[220], part;
vector<Cover> rows;
long long visits = 0;
using Options = array<uint16_t, 56>;
Options allowed[220], not_incident[11], no_pairs;
void setup() {
  for (int i = 0; i < items; i++)
    for (int j = 0; j < pairs; j++) {
      int mask = 0;
      for (int k : by[j]) {
        mask =
            2 * mask + (!(edges[i] & edges[k]) && !(conflict[i] & conflict[k]));
      }
      allowed[i][j] = mask;
    }
  for (int j = 0; j < pairs; j++) {
    no_pairs[j] = (1 << (q - 2)) - 1;
    for (int i = 0; i < q; i++)
      not_incident[i][j] =
          no_pairs[j] + ((value[j] >> i & 1) ? 0 : (1 << (q - 2)));
  }
}
// Options per edge, from most to least significant: leave, then triples.
// Filter by covered edges, occupied cell positions and leave degrees.
void generate(U free, const Options &opts, int once) {
  if (!free) {
    Cover b;
    for (int i : part)
      b.set(i), occ[i].push_back(rows.size());
    rows.push_back(b);
    return;
  }
  visits++;
  int best = 20, e = -1;
  for (U l = free; l; l &= l - 1) {
    int j = __builtin_ctzll(l), cnt = __builtin_popcount(opts[j]);
    if (!cnt)
      return;
    if (cnt < best)
      best = cnt, e = j;
  }
  for (int r = opts[e]; r; r &= r - 1) {
    int k = by[e][q - 2 - __builtin_ctz(r)];
    int p = k < pairs ? value[k] : 0;
    Options next;
    for (int i = 0; i < 56; i++)
      next[i] = opts[i] & allowed[k][i];
    for (int x = p & once; x; x &= x - 1) {
      int v = __builtin_ctz(x);
      for (int i = 0; i < 56; i++)
        next[i] &= not_incident[v][i];
    }
    part.push_back(k);
    generate(free ^ edges[k], next, once | p);
    part.pop_back();
  }
}
// Select an exact cover of all pairs and triples by compatible rows.
bool solve(Cover remaining) {
  if (remaining.none())
    return true;
  int e = -1, best = INT_MAX;
  for (int i = 0; i < items; i++)
    if (remaining[i]) {
      int size = 0;
      for (int j : occ[i])
        if ((remaining & rows[j]) == rows[j] && ++size >= best)
          break;
      if (size == 0)
        return false;
      if (size < best)
        e = i, best = size;
    }
  for (int j : occ[e])
    if ((remaining & rows[j]) == rows[j]) {
      part.push_back(j);
      if (solve(remaining ^ rows[j]))
        return true;
      part.pop_back();
    }
  return false;
}
int main(int argc, char **argv) {
  assert(argc == 3);
  q = atoi(argv[1]);
  assert(q == 9 || q == 11);
  n = q - 1;
  for (int l : {2, 3}) {
    for (int i = 0; i < (1 << q); i++)
      if (__builtin_popcount(i) == l)
        value[items] = i, items++;
    if (l == 2)
      pairs = items;
  }
  for (int i = 0; i < items; i++)
    for (int j = 0; j < pairs; j++)
      if ((value[i] & value[j]) == value[j]) {
        edges[i] |= 1ULL << j;
        by[j].push_back(i);
      }
  string s;
  int cnt = 0;
  while (cin >> s) {
    assert(s.size() == size_t(items - pairs));
    for (int i = pairs; i < items; i++)
      colour[i] = s[i - pairs] - 48;
    for (int i = 0; i < pairs; i++) {
      colour[i] = n * (n - 1) / 2;
      for (int k : by[i])
        if (k >= pairs)
          colour[i] -= colour[k];
    }
    Cover full;
    for (int i = 0; i < items; i++) {
      assert(colour[i] >= 0 && colour[i] < n);
      full.set(i);
      occ[i].clear();
      // One bit per (colour of the first side, common vertex).
      conflict[i] = value[i] >> n ? 0 : Wide(value[i]) << (n * colour[i]);
    }
    rows.clear();
    setup();
    Options opts;
    opts.fill((1 << (q - 1)) - 1);
    generate((1ULL << pairs) - 1, opts, 0);
    bool ok = solve(full);
    cnt++;

    if (ok) {
      cout << s << endl;
      for (int i = pairs; i < items; i++)
        for (int j = 0; j < n; j++)
          if (rows[part[j]][i])
            cout << j;
      cout << endl;
      return 2;
    }
  }
  assert(cnt == atoi(argv[2]));
  cout << q << " checked " << cnt << " nodes " << visits << endl;
}
