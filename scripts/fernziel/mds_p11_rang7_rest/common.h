// Gemeinsame Grundlagen: Permutationsvektoren ueber F_11, Normierung,
// Paarbahnen (Nummerierung nach erstem lexikographischem Auftreten).
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <string>
#include <vector>
using namespace std;

typedef array<uint8_t, 11> V;
static int INV[11];
static inline int md(int x) { x %= 11; return x < 0 ? x + 11 : x; }
static void init_inv() {
  for (int a = 1; a < 11; a++)
    for (int b = 1; b < 11; b++)
      if (a * b % 11 == 1) INV[a] = b;
}
static inline int dot(const V &a, const V &b) {
  int s = 0;
  for (int i = 0; i < 11; i++) s += a[i] * b[i];
  return s % 11;
}
static inline bool isperm(const V &v) {
  int m = 0;
  for (int i = 0; i < 11; i++) m |= 1 << v[i];
  return m == 2047;
}
static string str(const V &v) {
  string s;
  for (int i = 0; i < 11; i++) s += "0123456789A"[v[i]];
  return s;
}
static V parse(const char *s) {
  V v;
  for (int i = 0; i < 11; i++) v[i] = s[i] == 'A' ? 10 : s[i] - '0';
  return v;
}
// Projektive Normierung modulo Konstanten: Wert 0 an Stelle 0, Wert 1 an
// der ersten Stelle mit Wert != 0.
static V pnorm(const V &x) {
  V y;
  int c = x[0], j = 1;
  for (int i = 0; i < 11; i++) y[i] = md(x[i] - c);
  while (j < 11 && !y[j]) j++;
  if (j == 11) return y;
  int f = INV[y[j]];
  for (int i = 0; i < 11; i++) y[i] = y[i] * f % 11;
  return y;
}
// Rang einer normierten Permutation (x0=0, x1=1) in 0..9!-1 (Lehmer-Code).
static inline int prank(const V &x) {
  int r = 0, used = 3;  // Werte 0,1 vergeben
  for (int i = 2; i < 11; i++) {
    int v = x[i];
    int less = __builtin_popcount((~used) & ((1 << v) - 1));
    r = r * (11 - i) + less;
    used |= 1 << v;
  }
  return r;
}
static const int NP = 362880;
static vector<uint16_t> ORB;    // Bahn der relativen Permutation, 0 = Diagonale
static vector<V> ORBREP;        // erster Vertreter je Bahn
static vector<int> ORBORTH;     // 1 falls Paar orthogonal
// relative normierte Permutation des Paares (u, v) von Permutationsvektoren
static inline V relnorm(const V &u, const V &v) {
  V r;
  for (int i = 0; i < 11; i++) r[u[i]] = v[i];
  int c = r[0], d = INV[md(r[1] - c)];
  for (int i = 0; i < 11; i++) r[i] = md(r[i] - c) * d % 11;
  return r;
}
static inline int pairorb(const V &u, const V &v) { return ORB[prank(relnorm(u, v))]; }
static void init_orbits() {
  ORB.assign(NP, 0xFFFF);
  V x;
  for (int i = 0; i < 11; i++) x[i] = i;
  int n = 0;
  V idv = x;
  do {
    int r = prank(x);
    if (ORB[r] != 0xFFFF) continue;
    int id = n++;
    ORBREP.push_back(x);
    ORBORTH.push_back(id > 0 && dot(idv, x) == 0);
    V g[2], inv;
    for (int i = 0; i < 11; i++) inv[x[i]] = i;
    g[0] = x; g[1] = inv;
    for (int k = 0; k < 2; k++)
      for (int s = 1; s < 11; s++)
        for (int t = 0; t < 11; t++) {
          V z;
          int g0 = g[k][t], den = INV[md(g[k][(s + t) % 11] - g0)];
          for (int i = 0; i < 11; i++) z[i] = md(g[k][(s * i + t) % 11] - g0) * den % 11;
          int rz = prank(z);
          if (ORB[rz] == 0xFFFF) ORB[rz] = id;
          else assert(ORB[rz] == id);
        }
  } while (next_permutation(x.begin() + 2, x.end()));
}
// Zentrum eines Paares (id, b): c mit b(c+i)+b(c-i)=2b(c) fuer alle i, sonst -1
static int center(const V &b) {
  int found = -1;
  for (int c = 0; c < 11; c++) {
    bool ok = true;
    for (int i = 1; i <= 5 && ok; i++) ok = md(b[(c + i) % 11] + b[(c + 11 - i) % 11] - 2 * b[c]) == 0;
    if (ok) { assert(found < 0); found = c; }
  }
  return found;
}
