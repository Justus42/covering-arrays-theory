#include "moonshot.h"
#include <map>
#include <set>
#include <sstream>
#ifdef NDEBUG
#error Assertions required
#endif

int inv(int x) {
  assert(x);
  for (int i = 1; i <= 10; i++)
    if (i * x % 11 == 1)
      return i;
  abort();
}
V norm(V x) {
  int s = inv((11 + x[1] - x[0]) % 11), c = x[0];
  for (int &v : x)
    v = (11 + v - c) * s % 11;
  return x;
}
map<V, int> orb;
map<int, V> anchors() {
  set<V> seen;
  map<int, V> result;
  V x = id;
  int k = -1;
  do {
    if (seen.count(x))
      continue;
    k++;
    V y, z;
    for (int i = 0; i < 11; i++)
      y[x[i]] = i;
    for (V p : {x, y})
      for (int s = 1; s <= 10; s++)
        for (int t = 0; t < 11; t++) {
          for (int i = 0; i < 11; i++)
            z[i] = p[(s * i + t) % 11];
          seen.insert(norm(z));
          orb[norm(z)] = k;
        }
    if (!dot(id, x))
      continue;
    for (int c = 0; c < 11; c++) {
      bool odd = true;
      for (int i = 1; i <= 5; i++)
        if ((x[(c + i) % 11] + x[(c + 11 - i) % 11] + 22 - 2 * x[c]) % 11)
          odd = false;
      if (odd) {
        assert(!result.count(k));
        result[k] = x;
      }
    }
  } while (next_permutation(x.begin() + 2, x.end()));
  assert(k == 1836 && result.size() == 50);
  return result;
}

// Projective quotient signature, with 0 for the odd subspace.
int key(V x, int c) {
  int s = 0, k = 0;
  for (int i = 1; i <= 4; i++) {
    int v = (x[(c + i) % 11] + x[(c + 11 - i) % 11] + 22 - 2 * x[c]) % 11;
    if (v && !s)
      s = inv(v);
    k = 11 * k + v * s % 11;
  }
  return k;
}
using Line = array<int, 13>;
vector<Line> lines() {
  vector<Line> out;
  for (int i = 0; i < 4; i++)
    for (int j = i + 1; j < 4; j++) {
      int count = 1;
      for (int l = 0; l < 5 - i - j; l++)
        count *= 11;
      for (int n = 0; n < count; n++) {
        int a[4] = {}, b[4] = {}, u = n;
        a[i] = b[j] = 1;
        for (int l = i + 1; l < 4; l++)
          if (l != j)
            a[l] = u % 11, u /= 11;
        for (int l = j + 1; l < 4; l++)
          b[l] = u % 11, u /= 11;
        assert(!u);
        Line line{};
        for (int t = 0; t < 12; t++)
          for (int l = 0; l < 4; l++)
            line[t + 1] =
                11 * line[t + 1] + (t == 11 ? b[l] : (a[l] + t * b[l]) % 11);
        out.push_back(line);
      }
    }
  assert(out.size() == 16226);
  return out;
}

int indexPair(V a, V b) {
  if (!dot(a, b))
    return 9999;
  V p;
  for (int i = 0; i < 11; i++)
    p[a[i]] = b[i];
  return orb.at(norm(p));
}
bool allowed(V b, V x, V y, int k) {
  return indexPair(id, x) >= k && indexPair(id, y) >= k &&
         indexPair(b, x) >= k && indexPair(b, y) >= k && indexPair(x, y) >= k;
}
using Table = map<int, vector<Col>>;
Table table(V b, int c, int t, int k) {
  V w = combine(id, b, t), x = id;
  Table tab;
  auto visit = [&](auto &self, int i, int sx, int sy) -> void {
    if (i == 11) {
      V y = subtract(w, x);
      if (x < y && (key(x, c) || allowed(b, x, y, k)))
        tab[key(x, c)].push_back({x, column(x, y)});
      return;
    }
    for (int a = 1; a < 11; a++)
      if (!(sx >> a & 1)) {
        int d = (11 + w[i] - a) % 11;
        if (!(sy >> d & 1)) {
          x[i] = a;
          self(self, i + 1, sx | (1 << a), sy | (1 << d));
        }
      }
  };
  visit(visit, 1, 1, 1);
  assert(tab.at(0).front().x == id);
  return tab;
}

using Fibers = map<int, vector<V>>;
Fibers fibers(int c) {
  Fibers f;
  V x = id;
  do
    f[key(x, c)].push_back(x);
  while (next_permutation(x.begin() + 1, x.end()));
  return f;
}
int refine(V b, const vector<V> &ps) {
  if (b == V{0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 9}) {
    vector<B> reps;
    V w = combine(id, b, 1), y;
    for (V x : ps)
      if (split(w, x, y)) {
        V z = x;
        swap(z[9], z[10]);
        swap(y[9], y[10]);
        if (x <= min(y, z))
          reps.push_back(column(x, subtract(w, x)));
      }
    if (reps.size() <= 330 && independent(reps, 9, 10))
      return 1;
  }
  for (int t : {3, 4, 5, 9, 7, 8, 2, 6, 1, 10}) {
    V w = combine(id, b, t), y;
    vector<Col> keep;
    int count[330] = {};
    for (auto &x : ps)
      if (split(w, x, y)) {
        B col = column(x, y);
        if (x == id)
          keep.insert(keep.begin(), {x, col});
        else
          keep.push_back({x, col});
        for (int j = 0; j < 330; j++)
          count[j] += col[j];
      }
    assert(keep.at(0).x == id);
    B target = keep.front().b;
    auto cost = [&](const Col &col) {
      int m = 10000;
      for (int j = 0; j < 330; j++)
        if (target[j] && col.b[j])
          m = min(m, count[j]);
      return m;
    };
    stable_sort(keep.begin() + 1, keep.end(),
                [&](const Col &u, const Col &v) { return cost(u) < cost(v); });
    vector<B> cs;
    for (auto &col : keep)
      cs.push_back(col.b);
    reverse(cs.begin(), cs.end());
    for (int i = 1; i < (int)keep.size(); i++) {
      V x = keep[i].x;
      y = subtract(w, x);
      if (reject(id, x, ps) || reject(id, y, ps) || reject(b, x, ps) ||
          reject(b, y, ps) || reject(x, y, ps)) {
        cs.erase(cs.begin() + keep.size() - 1 - i);
        if (kill(cs))
          return 2;
      }
    }
  }
  return 0;
}
void odd(const map<int, V> &A) {
  auto L = lines();
  cout << "orbit b center direct swap conditional" << endl;
  for (auto [k, b] : A) {
    int c = 0;
    while (c < 11 && key(b, c))
      c++;
    assert(c < 11);
    vector<int> left(L.size());
    iota(left.begin(), left.end(), 0);
    for (int t : {3, 4, 5, 9, 7, 8, 2, 6, 1, 10}) {
      // For the first two orbits use unrestricted matrices.
      auto tab = table(b, c, t, k <= 3 ? 0 : k);
      vector<B> base;
      for (auto &col : tab[0])
        base.push_back(col.b);
      swap(base.front(), base.back());
      if (!kill(base))
        continue;
      vector<int> next;
      for (int i : left) {
        vector<B> cs;
        for (int p : L[i])
          for (auto &col : tab[p])
            cs.push_back(col.b);
        swap(cs.front(), cs.back());
        if (!kill(cs))
          next.push_back(i);
      }
      left.swap(next);
      if (left.empty())
        break;
    }
    int counts[3] = {};
    if (!left.empty()) {
      auto f = fibers(c);
      for (int i : left) {
        vector<V> ps;
        for (int p : L[i])
          ps.insert(ps.end(), f[p].begin(), f[p].end());
        counts[refine(b, ps)]++;
      }
    }
    assert(!counts[0]);
    cout << k << " " << show(b) << " " << c << " " << L.size() - left.size()
         << " " << counts[1] << " " << counts[2] << endl;
  }
}
bool full(const vector<B> &cs) {
  B piv[330];
  for (auto b : cs) {
    while (b.any()) {
      int i = b._Find_first();
      if (piv[i].none()) {
        piv[i] = b;
        break;
      }
      b ^= piv[i];
    }
    if (b.none())
      return false;
  }
  return true;
}
// Representatives for g modulo constants and h, subject to g.id=g.b=0.
vector<V> complement(V h, V b) {
  int p = 1;
  while (p < 11 && h[p] == h[0])
    p++;
  assert(p < 11 && !dot(h, id) && !dot(h, b) &&
         accumulate(h.begin(), h.end(), 0) % 11 == 0);
  V one{}, e{}, f{};
  one.fill(1);
  e[0] = f[p] = 1;
  V rows[] = {one, id, b, e, f};
  vector<int> piv;
  vector<V> basis;
  for (int j = 0; j < 11; j++) {
    int r = piv.size(), i = r;
    while (i < 5 && !rows[i][j])
      i++;
    if (i == 5)
      continue;
    swap(rows[r], rows[i]);
    int d = inv(rows[r][j]);
    for (int &a : rows[r])
      a = a * d % 11;
    for (int l = 0; l < 5; l++)
      if (l != r)
        rows[l] = combine(rows[l], rows[r], 11 - rows[l][j]);
    piv.push_back(j);
  }
  assert(piv.size() == 5);
  for (int j = 0; j < 11; j++)
    if (find(piv.begin(), piv.end(), j) == piv.end()) {
      V x{};
      x[j] = 1;
      for (int i = 0; i < 5; i++)
        x[piv[i]] = (11 - rows[i][j]) % 11;
      basis.push_back(x);
    }
  return basis;
}
bool even(V h, int c) {
  for (int i = 1; i <= 5; i++)
    if (h[(c + i) % 11] != h[(c + 11 - i) % 11])
      return false;
  return true;
}
void family(V b) {
  vector<Col> C[11];
  for (int t = 1; t <= 9; t++) {
    auto tab = table(b, 3, t, 0);
    for (auto &p : tab)
      C[t].insert(C[t].end(), p.second.begin(), p.second.end());
    assert(C[t][0].x == id);
  }
  vector<V> normals;
  for (int i = 0; i < 11; i++)
    for (int j = i + 1; j < 11; j++)
      for (int k = j + 1; k < 11; k++) {
        V h{};
        h[i] = 11 + j - k;
        h[j] = k - i;
        h[k] = 11 + i - j;
        if (!dot(h, b))
          normals.push_back(h);
      }
  assert(normals.size() == 39);
  istringstream in("06AAA784092 904893A3A37 028336016A5 A1336360968");
  for (int e = 0; e < 2; e++) {
    V h = readV(in), g = readV(in);
    for (int u = 0; u <= 11; u++) {
      V d = u == 11 ? g : combine(h, g, u);
      for (int c = 0; c < 11; c++)
        assert(!even(d, c));
      normals.push_back(d);
    }
  }
  cout << "h spaces singleton binary rank indirect open" << endl;
  for (V d : normals) {
    auto basis = complement(d, b);

    vector<V> left;
    for (int p = 0; p < 6; p++) {
      int n = 1;
      for (int j = p + 1; j < 6; j++)
        n *= 11;
      for (int i = 0; i < n; i++) {
        V x = basis[p];
        int z = i;
        for (int j = p + 1; j < 6; j++)
          x = combine(x, basis[j], z % 11), z /= 11;
        left.push_back(x);
      }
    }
    assert(left.size() == 177156);
    int binary = 0, single = 0, rank = 0, indirect = 0;
    for (int t : {3, 4, 5, 9, 7, 8, 2, 6, 1}) {
      vector<Col> cols;
      for (auto &col : C[t])
        if (!dot(d, col.x))
          cols.push_back(col);
      vector<V> next;
      vector<B> cs;
      for (auto &x : left) {
        cs.clear();
        B cover;
        for (size_t j = 1; j < cols.size(); j++)
          if (!dot(x, cols[j].x)) {
            cs.push_back(cols[j].b);
            cover |= cols[j].b;
          }
        if ((cols[0].b & ~cover).any()) {
          single++;
          continue;
        }
        cs.push_back(cols[0].b);
        if (full(cs))
          binary++;
        else if (kill(cs))
          rank++;
        else
          next.push_back(x);
      }
      left.swap(next);
      if (left.empty())
        break;
    }
    for (auto x : left) {
      vector<V> ps;
      V a = id;
      do
        if (!dot(d, a) && !dot(x, a))
          ps.push_back(a);
      while (next_permutation(a.begin() + 1, a.end()));
      if (refine(b, ps))
        indirect++;
    }
    assert(left.size() == size_t(indirect));
    cout << show(d) << " " << 177156 << " " << single << " " << binary << " "
         << rank << " " << indirect << " " << left.size() - indirect << endl;
  }
}

int main() {
  auto A = anchors();
  odd(A);
  family(A.at(3));
}
