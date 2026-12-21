#include "signature.hpp"
#include <bitset>
using namespace std;
using Row = bitset<84>;
int q, n, items, pairs, mask[84], edge[84];
vector<int> by[28], occ[84], chosen;
vector<Row> rows;
Signatures *sig;
void generate(int left, int matched, Row b) {
  if (!left) {
    assert(matched == (1 << q) - 1);
    for (int i = 0; i < items; i++)
      if (b[i])
        occ[i].push_back(rows.size());
    rows.push_back(b);
    return;
  }
  for (int i : by[__builtin_ctz(left)]) {
    int p = (i < pairs ? mask[i] : 0);
    if ((matched & p) || (edge[i] & left) != edge[i])
      continue;
    b.set(i);
    generate(left ^ edge[i], matched | p, b);
    b.reset(i);
  }
}
void solve(Row left) {
  if (left.none()) {
    vector<int> c(1 << q, -1);
    assert(chosen.size() == size_t(n));
    for (int i = 0; i < n; i++)
      for (int j = 0; j < items; j++)
        if (rows[chosen[i]][j])
          c[mask[j]] = i;
    sig->add(c);
    return;
  }
  int e = 0;
  while (!left[e])
    e++;
  for (int i : occ[e])
    if ((rows[i] & left) == rows[i]) {
      chosen.push_back(i);
      solve(left ^ rows[i]);
      chosen.pop_back();
    }
}
int main(int argc, char **argv) {
  q = atoi(argv[1]);
  assert(q == 4 || q == 8);
  n = q - 1;
  vector<int> points;
  for (int i = 0; i < n; i++)
    points.push_back(i);
  Signatures signatures(q, points);
  sig = &signatures;
  Row full;
  for (int k : {2, 3}) {
    for (int i = 0; i < (1 << q); i++)
      if (__builtin_popcount(i) == k)
        full.set(items), mask[items++] = i;
    if (k == 2)
      pairs = items;
  }
  for (int i = 0; i < items; i++)
    for (int j = 0; j < pairs; j++)
      if ((mask[i] & mask[j]) == mask[j]) {
        edge[i] |= 1 << j;
        by[j].push_back(i);
      }
  generate((1 << pairs) - 1, 0, {});
  cout << "q=" << q << " rows=" << rows.size() << endl;
  solve(full);
  sig->report();
}
