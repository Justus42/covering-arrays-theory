#include <bits/stdc++.h>
using namespace std;
using V = uint64_t;
constexpr V ones = ((1ULL << 55) - 1) / 31, high = 16 * ones;
int inv[11];
int at(V x, int i) { return (x >> (5 * i)) & 31; }
V add(V x, V y) {
  V s = x + y, carry = ((s + 5 * ones) & high) >> 4;
  return s - 11 * carry;
}
V mul(V x, int t) {
  V r = 0;
  for (; t; t >>= 1, x = add(x, x))
    if (t & 1)
      r = add(r, x);
  return r;
}
int dot(V x, V y) {
  int s = 0;
  for (int i = 1; i <= 10; i++)
    s += at(x, i) * at(y, i);
  return s % 11;
}
V norm(V x) { return x ? mul(x, inv[at(x, __builtin_ctzll(x) / 5)]) : 0; }
V unit(int i) { return 1ULL << (5 * i); }
struct Basis {
  V b[11] = {};
  int rank = 0;
  V reduce(V x) const {
    for (int i = 1; i <= 10; i++)
      if (b[i] && at(x, i))
        x = add(x, mul(b[i], 11 - at(x, i)));
    return x;
  }
  void insert(V x) {
    x = norm(reduce(x));
    if (x) {
      b[__builtin_ctzll(x) / 5] = x;
      rank++;
    }
  }
};
V X;
vector<V> reps, points;
unordered_map<V, int> id;
int relative(V y, V z) {
  V w = 0;
  for (int i = 1; i <= 10; i++)
    w |= unit(at(y, i)) * at(z, i);
  return id.at(norm(w));
}
void init() {
  for (int i = 1; i <= 10; i++)
    for (int j = 1; j <= 10; j++)
      if (i * j % 11 == 1)
        inv[i] = j;
  array<int, 11> a;
  iota(a.begin(), a.end(), 0);
  for (int i = 1; i <= 10; i++)
    X += unit(i) * i;
  do {
    V y = 0;
    for (int i = 1; i <= 10; i++)
      y += unit(i) * a[i];
    if (id.count(y))
      continue;
    int k = reps.size();
    reps.push_back(y);
    array<int, 11> rev;
    for (int i = 0; i < 11; i++)
      rev[a[i]] = i;
    for (int flip = 0; flip < 2; flip++)
      for (int s = 1; s <= 10; s++)
        for (int t = 0; t <= 10; t++) {
          V z = 0;
          for (int i = 0; i <= 10; i++) {
            auto &f = flip ? rev : a;
            int u = (i * s + t) % 11, v = (f[u] + 11 - f[t]) % 11;
            z += unit(i) * v;
          }
          z = norm(z);
          auto [it, fresh] = id.emplace(z, k);
          assert(it->second == k);
          if (fresh)
            points.push_back(z);
        }
  } while (next_permutation(a.begin() + 2, a.end()));
  assert(points.size() == 362880 && reps[0] == X);
}
struct Stats {
  long long cases = 0, planes = 0, full = 0, joins = 0, spaces = 0, large = 0,
            survive = 0;
  void show() {
    cout << "pairs " << cases << " planes " << planes << " full " << full
         << " joins " << joins << " spaces " << spaces << " large " << large
         << " survivors " << survive << endl;
  }
};
// S on the remaining possible active set. Keep both anchor points.
bool test(vector<V> p, Stats &st) {
  st.spaces++;
  // Rebuild sampled spaces directly, without quotient buckets.
  if (st.spaces % 10007 == 1) {
    Basis basis;
    for (V v : p)
      basis.insert(v);
    assert(basis.rank == 4);
    vector<V> span{0};
    for (V v : basis.b)
      if (v) {
        size_t n0 = span.size();
        for (size_t i = 0; i < 10 * n0; i++)
          span.push_back(add(span[i], v));
      }
    set<V> actual;
    for (V v : span) {
      int seen = 0;
      for (int i = 0; i < 11; i++)
        seen |= 1 << at(v, i);
      if (seen == 2047 && at(v, 1) == 1)
        actual.insert(v);
    }
    assert(actual.size() == p.size() && actual == set<V>(p.begin(), p.end()));
  }
  if (p.size() < 10)
    return false;
  st.large++;
  int n = p.size();

  // Width test. A nonconstant coordinate needs at least seven values.
  for (int j = 2; j <= 10; j++) {
    int mask = 0;
    for (V x : p)
      mask |= 1 << at(x, j);
    if (mask & (mask - 1) && __builtin_popcount(mask) < 7)
      return false;
  }
  for (int a = 0; a < 11; a++)
    for (int b = a + 1; b < 11; b++) {
      for (int j = 0; j < 11; j++)
        if (j != a && j != b) {
          int mask = 0;
          for (V x : p)
            mask |= 1 << ((at(x, j) + 11 - at(x, a)) *
                          inv[(at(x, b) + 11 - at(x, a)) % 11] % 11);
          if (mask & (mask - 1) && __builtin_popcount(mask) < 7)
            return false;
        }
    }
  // On each transverse slice every active difference needs a second pair.
  vector<vector<bool>> possible(n, vector<bool>(n, true));
  for (int a = 0; a < 11; a++)
    for (int b = a + 1; b < 11; b++) {
      vector<V> z;
      for (V v : p)
        z.push_back(mul(v, inv[(at(v, b) + 11 - at(v, a)) % 11]));
      V diff = add(z[0], mul(z[1], 10));
      bool other = false;
      for (int j = 0; j < n && !other; j++)
        if (j != 1) {
          V u = add(z[j], diff);
          other = find(z.begin(), z.end(), u) != z.end();
        }
      if (!other)
        return false;
      unordered_map<V, int> cnt;
      for (int i = 0; i < n; i++)
        for (int j = 0; j < i; j++) {
          V w = add(z[i], mul(z[j], 10));
          cnt[w]++;
          cnt[mul(w, 10)]++;
        }
      int total = 0;
      for (int i = 0; i < n; i++) {
        int degree = 0;
        V neg = mul(z[i], 10);
        for (int j = 0; j < n; j++)
          if (j != i && possible[i][j]) {
            if (cnt[add(z[j], neg)] == 1)
              possible[i][j] = false;
            else
              degree++;
          }
        if (degree >= 9)
          total++;
        else if (i < 2)
          return false;
      }
      if (total < 10)
        return false;
    }
  unordered_map<V, int> count;
  for (V v : p)
    count[v] = 1000000;
  struct Edge {
    int i, j;
    array<V, 10> w;
    bool live = true;
  };
  vector<Edge> edges;
  for (int i = 0; i < n; i++)
    for (int j = 0; j < i; j++) {
      Edge e{i, j, {}};
      V z = p[i];
      for (V &w : e.w) {
        z = add(z, p[j]);
        w = norm(z);
        count[w]++;
      }
      edges.push_back(e);
    }
  bool changed = true;
  while (changed) {
    changed = false;
    for (auto &e : edges)
      if (e.live) {
        for (V w : e.w)
          if (count[w] == 1) {
            e.live = false;
            changed = true;
            for (V u : e.w)
              count[u]--;
            break;
          }
      }
    if (!edges[0].live)
      return false;
  }
  vector<int> d(n);
  for (auto &e : edges)
    if (e.live) {
      d[e.i]++;
      d[e.j]++;
    }
  Basis b;
  int total = 0;
  for (int i = 0; i < n; i++)
    if (d[i] >= 9) {
      b.insert(p[i]);
      total++;
    }
  if (total < 10 || b.rank < 4 || d[0] < 9 || d[1] < 9)
    return false;
  st.survive++;
  cerr << "survivor";
  for (V v : p)
    cerr << " " << v;
  cerr << endl;
  return true;
}
void isotropic(int k, Stats &st) {
  V y = reps[k];
  st.cases++;
  Basis b;
  b.insert(X);
  b.insert(y);
  map<V, vector<V>> groups;
  vector<V> base{X, y};
  for (V z : points)
    if (z != X && z != y && !dot(X, z) && !dot(y, z)) {
      V q = norm(b.reduce(z));
      if (q)
        groups[q].push_back(z);
      else
        base.push_back(z);
    }
  st.planes += groups.size();
  for (auto i = groups.begin(); i != groups.end(); i++)
    for (auto j = next(i); j != groups.end(); j++) {
      if (dot(i->first, j->first))
        continue;
      st.joins++;
      vector<V> p = base;
      auto append = [&](auto it) {
        p.insert(p.end(), it->second.begin(), it->second.end());
      };
      append(i);
      append(j);
      V u = i->first;
      bool first = true;
      for (int t = 1; t <= 10; t++) {
        u = add(u, j->first);
        auto it = groups.find(norm(u));
        if (it != groups.end()) {
          if (it->first < j->first) {
            first = false;
            break;
          }
          append(it);
        }
      }
      if (first)
        test(p, st);
    }
}

constexpr int N = 1 << 20;
int table[N], linkto[362880];
V keys[362880];
int hashkey(V x) { return (x * 11400714819323198485ULL) >> 44; }
int slot(V q) {
  int i = hashkey(q);
  while (table[i] && keys[table[i] - 1] != q)
    i = (i + 1) % N;
  return i;
}
struct Plane {
  V q;
  int mask;
};
uint16_t bloom[N];
void secant(int k, Stats &st) {
  st.cases++;
  V y = reps[k], h = norm(add(y, mul(X, 10)));
  int pivot = __builtin_ctzll(h) / 5;
  V shift[11];
  for (int i = 0; i < 11; i++)
    shift[i] = mul(h, (11 - i) % 11);
  vector<int> used;
  // All representatives have coordinate 1 equal to 1.
  V neg = mul(X, 10);
  for (int i = 0; i < (int)points.size(); i++) {
    V z = points[i];
    if (z == X || z == y)
      continue;
    V a = add(z, neg), q = norm(add(a, shift[at(a, pivot)]));
    assert(q);
    int t = slot(q);
    if (!table[t])
      used.push_back(t);
    keys[i] = q;
    linkto[i] = table[t];
    table[t] = i + 1;
  }
  vector<Plane> planes;
  vector<int> pool[10];
  auto check = [&](V a, V b) {
    vector<V> p{X, y};
    auto append = [&](V u) {
      for (int l = table[slot(norm(u))]; l; l = linkto[l - 1])
        p.push_back(points[l - 1]);
    };
    append(a);
    append(b);
    for (int t = 1; t <= 10; t++) {
      a = add(a, b);
      append(a);
    }
    test(p, st);
  };
  for (int t : used) {
    int l = table[t];
    if (!linkto[l - 1])
      continue;
    V q = keys[l - 1];
    vector<pair<int, int>> xy;
    int mask = 0;
    for (; l; l = linkto[l - 1]) {
      V z = points[l - 1];
      if (id.at(z) < k || relative(y, z) < k)
        continue;
      // z = X + c h + d q. h=(y-X)/pivotValue
      V a = add(z, neg);
      int c = at(a, pivot);
      int d = at(add(a, shift[c]), __builtin_ctzll(q) / 5);
      int v = c * inv[at(add(y, neg), pivot)] % 11;
      int r = (12 - v) % 11 * inv[d] % 11, s = v * inv[d] % 11;
      for (auto [u, w] : xy)
        if (r != u && s != w)
          mask |= 1 << ((s + 11 - w) * inv[(r + 11 - u) % 11] % 11 - 1);
      xy.emplace_back(r, s);
    }
    if (!mask)
      continue;
    int idx = planes.size();
    planes.push_back({q, mask});
    for (int j = 0; j < 10; j++)
      if (mask >> j & 1)
        pool[j].push_back(idx);
  }
  st.planes += planes.size();
  for (auto [q, m] : planes) {
    V a = 0;
    for (int i = 1; i <= 10; i++) {
      a = add(a, q);
      bloom[hashkey(a)] |= m;
    }
  }
  int best = 0;
  for (int j = 1; j < 10; j++)
    if (pool[j].size() < pool[best].size())
      best = j;
  for (int i : pool[best]) {
    auto [a, m] = planes[i];
    if (m == 1023) {
      st.full++;

      // Group extensions modulo a. Six exterior rays are necessary.
      int pivotA = __builtin_ctzll(a) / 5;
      V shifts[11];
      for (int c = 0; c < 11; c++)
        shifts[c] = mul(a, (11 - c) % 11);
      static int freq[N];
      static V ext[N];
      for (int l = 0; l < (int)points.size(); l++) {
        if (points[l] == X || points[l] == y || keys[l] == a)
          continue;
        V b = keys[l], q = norm(add(b, shifts[at(b, pivotA)]));
        int pos = hashkey(q);
        while (freq[pos] && ext[pos] != q)
          pos = (pos + 1) % N;
        ext[pos] = q;
        if (++freq[pos] == 6)
          check(a, b);
      }
      memset(freq, 0, sizeof freq);
      continue;
    }
    int second = -1;
    for (int j = 0; j < 10; j++)
      if (!(m >> j & 1) && (second < 0 || pool[j].size() < pool[second].size()))
        second = j;
    st.joins += pool[second].size();
    for (int j : pool[second]) {
      auto [b, n] = planes[j];
      int cover = m | n;
      V u = a;
      for (int r = 1; r <= 10; r++) {
        u = add(u, b);
        cover |= bloom[hashkey(u)];
      }
      if (cover == 1023)
        check(a, b);
    }
  }
  memset(bloom, 0, sizeof bloom);
  for (int t : used)
    table[t] = 0;
}
int main(int argc, char **argv) {
  init();
  cout << "pair orbits " << reps.size() - 1 << endl;
  Stats iso, sec;
  assert(argc == 2);
  int parity = atoi(argv[1]);
  // discard earlier nonorthogonal types only

  vector<int> start(reps.size());
  for (int k = 1; k < (int)reps.size(); k++)
    if (dot(X, reps[k]))
      start[k] = 1;
  for (V z : points)
    if (!start[id.at(z)])
      id[z] = reps.size();
  for (int k = 1 + parity; k < (int)reps.size(); k += 2) {
    if (!start[k])
      isotropic(k, iso);
    else
      secant(k, sec);
  }
  cout << "orthogonal ";
  iso.show();
  cout << "secant ";
  sec.show();
  assert(cerr.good());
  return 0;
}
