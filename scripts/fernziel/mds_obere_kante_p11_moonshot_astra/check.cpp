#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;

using V = array<int, 11>;
using B = bitset<330>;
struct Col {
  V x;
  B b;
};
const V id = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10};
int dot(V a, V b) {
  return inner_product(a.begin(), a.end(), b.begin(), 0) % 11;
}
V combine(V a, V b, int t) {
  for (int i = 0; i < 11; i++)
    a[i] = (a[i] + t * b[i]) % 11;
  return a;
}
V flip(V x) {
  swap(x[5], x[7]);
  return x;
}
V subtract(V x, V y) { return combine(x, y, 10); }

// One row per unordered edge and absolute residue of the difference.
B column(V x, V y) {
  B c;
  int d = 0;
  for (int i = 0; i < 11; i++)
    for (int j = 0; j < i; j++) {
      int v = (22 + x[i] - x[j] - y[i] + y[j]) % 11;
      c.set(d + min(v, 11 - v));
      d += 6;
    }
  return c;
}
// Normalized by entry 0. Membership of y in the space follows from w,x.
bool split(V w, const V &x, V &y) {
  int seen = 0;
  for (int i = 0; i < 11; i++) {
    y[i] = (w[i] + 11 - x[i]) % 11;
    if (seen >> y[i] & 1)
      return false;
    seen |= 1 << y[i];
  }
  return x < y;
}
vector<Col> build(V a, V b, int t) {
  V w = combine(a, b, t), x = id, y;
  assert(dot(w, w));
  vector<Col> cs;
  do {
    if (split(w, x, y))
      cs.push_back({x, column(x, y)});
  } while (next_permutation(x.begin() + 1, x.end()));
  return cs;
}
// Pivot columns modulo 251. Each dependency on earlier columns is
// lifted and checked over Z. Last column is the designated pair.
bool kill(const vector<B> &cs) {
  const int n = cs.size();
  assert(n > 0);
  if (n > 220)
    return false;
  int p[330][550], pivot[330] = {};
  for (int k = 0; k < n; k++) {
    int u[550] = {};
    for (int i = 0; i < 330; i++)
      u[i] = cs[k][i];
    u[330 + k] = 1;
    bool dep = true;
    for (int i = 0; i < 330; i++)
      if (u[i]) {
        if (!pivot[i]) {
          if (k == n - 1)
            return true;
          int inv = 1;
          while (inv * u[i] % 251 != 1)
            inv++;
          for (int j = i; j < 330 + n; j++)
            p[i][j] = u[j] * inv % 251;
          pivot[i] = 1;
          dep = false;
          break;
        }
        int f = 251 - u[i];
        for (int j = i; j < 330 + n; j++)
          u[j] = (u[j] + f * p[i][j]) % 251;
      }
    if (dep) {
      if (k == n - 1)
        return false;
      bool lifted = false;
      for (int d = 1; d <= 8 && !lifted; d++) {
        int sum[330] = {};
        for (int j = 0; j <= k; j++) {
          int z = (u[330 + j] * d + 125) % 251 - 125;
          if (z)
            for (int i = 0; i < 330; i++)
              if (cs[j][i])
                sum[i] += z;
        }
        lifted = all_of(sum, sum + 330, [](int z) { return z == 0; });
      }
      if (!lifted)
        return false;
    }
  }
  return false;
}
bool reject(V a, V b, const vector<V> &ps) {
  if (!dot(a, b))
    return false;
  for (int t = 1; t <= 10; t++) {
    V w, y;
    for (int i = 0; i < 11; i++)
      w[i] = (a[i] + t * b[i]) % 11;
    vector<B> cs;
    for (auto x : ps) {
      if (!split(w, x, y))
        continue;
      B c = column(x, y);
      if (x == a || y == a)
        cs.insert(cs.begin(), c);
      else
        cs.push_back(c);
    }
    assert(!cs.empty());
    swap(cs.front(), cs.back());
    if (kill(cs))
      return true;
  }
  return false;
}
bool second(V a, V b, V h, V g, vector<Col> *C) {
  vector<V> ps;
  V x = a;
  do {
    if (!dot(h, x) && !dot(g, x))
      ps.push_back(x);
  } while (next_permutation(x.begin() + 1, x.end()));
  for (int t : {3, 4, 5, 9, 7, 8, 2, 6, 1}) {
    vector<Col> keep;
    for (auto &c : C[t])
      if (!dot(h, c.x) && !dot(g, c.x)) {
        if (c.x == a)
          keep.insert(keep.begin(), c);
        else
          keep.push_back(c);
      }
    assert(!keep.empty() && keep.front().x == a);
    // Test small rows first
    int cnt[330] = {};
    for (auto c : keep)
      for (int j = 0; j < 330; j++)
        cnt[j] += c.b[j];
    auto cost = [&](Col c) {
      int n = 999;
      for (int j = 0; j < 330; j++)
        if (c.b[j] && keep[0].b[j])
          n = min(n, cnt[j]);
      return n;
    };
    stable_sort(keep.begin() + 1, keep.end(),
                [&](Col u, Col v) { return cost(u) < cost(v); });
    vector<B> cs;
    for (auto c : keep)
      cs.push_back(c.b);
    reverse(cs.begin(), cs.end());
    for (int i = 1; i < (int)keep.size(); i++) {
      auto c = keep[i];
      V y;
      for (int j = 0; j < 11; j++)
        y[j] = (11 + a[j] + t * b[j] - c.x[j]) % 11;
      if (reject(a, c.x, ps) || reject(a, y, ps) || reject(b, c.x, ps) ||
          reject(b, y, ps) || reject(c.x, y, ps)) {
        cs.erase(cs.begin() + (keep.size() - 1 - i));
        if (kill(cs))
          return true;
      }
    }
  }
  return false;
}
void rank7() {
  V a, b, h{};
  iota(a.begin(), a.end(), 0);
  b = {0, 1, 2, 3, 4, 5, 6, 8, 7, 10, 9};
  int indirect = 0;
  vector<Col> C[11];
  for (int t = 1; t <= 9; t++) {
    C[t] = build(a, b, t);
  }
  vector<V> hs;
  for (int k = 1; k < 14641; k++) {
    int s = k;
    int lead = k;
    while (lead % 11 == 0)
      lead /= 11;
    if (lead % 11 != 1)
      continue;
    for (int i = 1; i <= 4; i++) {
      h[(3 + i) % 11] = h[(14 - i) % 11] = s % 11;
      s /= 11;
    }
    h[3] = 0;
    h[3] = (110 - accumulate(h.begin(), h.end(), 0)) % 11;
    hs.push_back(h);
  }
  assert(hs.size() == 1464);
  int left = 0, all = 0;
  for (auto h : hs)
    for (auto g : hs) {
      int i = 1, j = 1;
      while (!h[3 + i])
        i++;
      while (!g[3 + j])
        j++;
      if (i >= j || h[3 + j])
        continue;
      assert(!dot(h, a) && !dot(h, b) && !dot(g, a) && !dot(g, b));
      all++;
      bool ok = false;
      for (int t : {3, 4, 5, 9, 7, 8, 2, 6, 1}) {
        vector<B> cs;
        for (auto &c : C[t])
          if (!dot(h, c.x) && !dot(g, c.x)) {
            if (c.x != a)
              cs.push_back(c.b);
            else
              cs.insert(cs.begin(), c.b);
          }
        assert(!cs.empty());
        swap(cs.front(), cs.back());
        if (kill(cs)) {
          ok = true;
          break;
        }
      }
      if (!ok) {
        indirect++;
        ok = second(a, b, h, g, C);
      }
      if (!ok)
        left++;
    }
  cout << "R7 total " << all << " direct " << all - indirect << " second "
       << indirect - left << " open " << left << endl;
  assert(all == 16226 && !left);
}
// independence of orbit sums
bool independent(const vector<B> &cs, int l, int r) {
  int p[330][330], pivot[330] = {};
  for (auto b : cs) {
    int u[330] = {}, k = 0;
    for (int i = 0; i < 11; i++)
      for (int j = 0; j < i; j++) {
        auto s = [&](int a) { return a == l ? r : (a == r ? l : a); };
        int a = s(i), d = s(j);
        if (a < d)
          swap(a, d);
        for (int z = 0; z < 6; z++, k++)
          u[k] = b[k] + b[6 * (a * (a - 1) / 2 + d) + z];
      }
    bool dep = true;
    for (int i = 0; i < 330; i++)
      if (u[i]) {
        if (!pivot[i]) {
          int inv = 1;
          while (inv * u[i] % 251 != 1)
            inv++;
          for (int j = i; j < 330; j++)
            p[i][j] = u[j] * inv % 251;
          pivot[i] = 1;
          dep = false;
          break;
        }
        int f = 251 - u[i];
        for (int j = i; j < 330; j++)
          u[j] = (u[j] + f * p[i][j]) % 251;
      }
    if (dep)
      return false;
  }
  return true;
}
string show(V h) {
  string s;
  for (int x : h)
    s += "0123456789A"[x];
  return s;
}

// At each of the 10 targets, the designated column must have
// a second witness in each of its 55 rows (unrestricted pair set).
bool covered(V h, vector<Col> *C) {
  for (int t = 1; t <= 10; t++) {
    B target;
    for (auto &c : C[t])
      if (c.x == id)
        target = c.b;
    assert(target.count() == 55);
    for (auto &c : C[t])
      if (c.x != id && !dot(h, c.x)) {
        target &= ~c.b;
        if (target.none())
          break;
      }
    if (target.any())
      return false;
  }
  return true;
}
void rank8() {
  V a, h;
  iota(a.begin(), a.end(), 0);
  V b = flip(a), w = combine(a, b, 1);
  vector<Col> C[11];
  for (int t = 1; t <= 10; t++)
    C[t] = build(a, b, t);
  int total = 0, hits = 0;
  while (cin >> h[0]) {
    for (int i = 1; i < 11; i++)
      if (!(cin >> h[i]))
        abort();
    V type = h;
    total++;
    int tries = 0, success = 0;
    do {
      if (h[5] != h[7] || dot(h, a))
        continue;
      if (++tries > 300)
        break;
      vector<B> cs;
      int fixed = 0;
      for (auto &c : C[1])
        if (!dot(h, c.x)) {
          V z = flip(c.x), u = min(z, subtract(w, z));
          if (c.x == u)
            fixed++;
          if (c.x <= u)
            cs.push_back(c.b);
        }
      assert(fixed >= 1);
      if (cs.size() <= 110 && independent(cs, 5, 7) && covered(h, C)) {
        cout << show(type) << " " << show(h) << " " << cs.size() << " " << fixed
             << endl;
        success = 1;
        hits++;
        break;
      }
    } while (next_permutation(h.begin(), h.end()));
    if (!success)
      cout << show(type) << " - " << min(tries, 300) << endl;
  }
  assert(total == 319);
  cout << "R8 types " << total << " hits " << hits << endl;
}
V readV(istream &in) {
  string s;
  in >> s;
  assert(s.size() == 11);
  V a;
  for (int i = 0; i < 11; i++) {
    a[i] = s[i] == 'A' ? 10 : s[i] - '0';
    assert(0 <= a[i] && a[i] < 11);
  }
  return a;
}
// Check all three edges from scratch. No symmetry assumption on F.
void triangles() {
  ifstream in("triangles.txt");
  int ix, total = 0, uncovered = 0, transpositions = 0;
  while (in >> ix) {
    V h = readV(in), a = readV(in), b = readV(in), c = readV(in);
    assert(h == flip(h) && accumulate(h.begin(), h.end(), 0) % 11 == 0);
    for (auto v : {a, b, c}) {
      assert(!v[0] && !dot(h, v) &&
             (v[5] + 11 - v[7]) % 11 == (a[5] + 11 - a[7]) % 11);
      sort(v.begin(), v.end());
      assert(v == id);
    }
    vector<V> ps;
    V x = id;
    do {
      if (!dot(h, x))
        ps.push_back(x);
    } while (next_permutation(x.begin() + 1, x.end()));
    for (auto [u, v] : {pair{a, b}, pair{a, c}, pair{b, c}}) {
      assert(dot(u, v));
      for (int t = 1; t <= 10; t++) {
        V w = combine(u, v, t), y;
        B target = column(u, combine(V{}, v, t));
        vector<B> cs;
        for (const V &z : ps)
          if (split(w, z, y)) {
            B col = column(z, y);
            if (z != u && y != u)
              target &= ~col;
            if (t == 10) {
              if (z <= min(flip(z), flip(y)))
                cs.push_back(col);
            } else if (target.none())
              break;
          }
        if (target.any())
          uncovered++;
        if (t == 10) {
          assert(w == flip(w) && !cs.empty() && independent(cs, 5, 7));
        }
      }
      // Is this projective pair related by a coordinate transposition?
      for (int i = 0; i < 11; i++)
        for (int j = 0; j < i; j++) {
          V r = u;
          swap(r[i], r[j]);
          for (int t = 1; t <= 10; t++) {
            V d = combine(r, v, t);
            if (count(d.begin(), d.end(), d[0]) == 11)
              transpositions++;
          }
        }
    }
    total++;
  }
  assert(total == 99);
  cout << "R8 triangles " << total << " edges " << 3 * total
       << " transpositions " << transpositions << " targets missing a witness "
       << uncovered << endl;
}
int main() {
  rank8();
  rank7();
  triangles();
}
