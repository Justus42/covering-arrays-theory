// Gemeinsame Suche (c_P, c_Q) bei q = n (Standard 11). Punkte 0..n-2 = U,
// n-1 = der andere Anker (auf Seite P ist n-1 = Q, auf Seite Q ist n-1 = P). Je Seite die
// Einzelbedingungen aus complete.hpp; dazu die Zellbedingung (Astra §2):
// zwei Bloecke S, S' ⊂ U mit gleichem Farbpaar (c_P, c_Q) sind punktfremd.
// Gespeichert als occP[a][Y] = {X : Zelle (X,Y) hat Block durch a},
// occQ[a][X] = {Y : ...}.
#pragma once
#include "common.hpp"
#include <functional>
#include <random>
struct Joint {
  static const int MO = 220;
  int n, NC, NP, NO;
  uint16_t ALL;
  Geo G;
  int objs_of_edge[55][10], obj_edges[MO][3], obj_ne[MO], obj_pts[MO][3];
  bool inU[MO];
  int col[2][MO];
  uint16_t used[2][55], full2[2][11], occ[2][10][10];
  uint8_t deg[2][11][10];
  long long nodes = 0, sols = 0, node_limit = -1;
  bool aborted = false, use_cells = true;
  std::mt19937_64 rng{1};
  std::function<bool()> on_solution;
  explicit Joint(int n_ = 11) : n(n_), NC(n_ - 1), G(n_) {
    NP = G.ne, NO = G.ne + G.nt, ALL = (1 << NC) - 1;
    for (int e = 0; e < NP; e++) {
      obj_ne[e] = 1, obj_edges[e][0] = e;
      obj_pts[e][0] = G.ea[e], obj_pts[e][1] = G.eb[e], obj_pts[e][2] = -1;
      int k = 0;
      objs_of_edge[e][k++] = e;
      for (int t : G.tri_of_edge[e]) objs_of_edge[e][k++] = NP + t;
    }
    for (int t = 0; t < G.nt; t++) {
      obj_ne[NP + t] = 3;
      for (int i = 0; i < 3; i++) obj_edges[NP + t][i] = G.te[t][i], obj_pts[NP + t][i] = G.tv[t][i];
    }
    for (int o = 0; o < NO; o++) {
      inU[o] = true;
      for (int i = 0; i < 3; i++) if (obj_pts[o][i] == n - 1) inU[o] = false;
    }
    for (int s = 0; s < 2; s++) for (int o = 0; o < NO; o++) col[s][o] = -1;
    memset(used, 0, sizeof used), memset(full2, 0, sizeof full2), memset(occ, 0, sizeof occ), memset(deg, 0, sizeof deg);
  }
  uint16_t allowed(int s, int o) const {
    if (col[s][o] >= 0) return 0;
    uint16_t m = 0;
    for (int i = 0; i < obj_ne[o]; i++) m |= used[s][obj_edges[o][i]];
    if (o < NP) m |= full2[s][G.ea[o]] | full2[s][G.eb[o]];
    if (use_cells && inU[o]) {
      int Y = col[1 - s][o];
      if (Y >= 0)
        for (int i = 0; i < 3 && obj_pts[o][i] >= 0; i++) m |= occ[s][obj_pts[o][i]][Y];
    }
    return (~m) & ALL;
  }
  void cells(int o, int s, int X, bool on) {
    int Y = col[1 - s][o];
    if (!use_cells || !inU[o] || Y < 0) return;
    for (int i = 0; i < 3 && obj_pts[o][i] >= 0; i++) {
      int a = obj_pts[o][i];
      if (on) {
        assert(!(occ[s][a][Y] >> X & 1));
        occ[s][a][Y] |= 1 << X, occ[1 - s][a][X] |= 1 << Y;
      } else
        occ[s][a][Y] &= ~(1 << X), occ[1 - s][a][X] &= ~(1 << Y);
    }
  }
  void assign(int s, int o, int X) {
    col[s][o] = X;
    for (int i = 0; i < obj_ne[o]; i++) used[s][obj_edges[o][i]] |= 1 << X;
    if (o < NP)
      for (int v : {G.ea[o], G.eb[o]})
        if (++deg[s][v][X] == 2) full2[s][v] |= 1 << X;
    cells(o, s, X, true);
  }
  void unassign(int s, int o) {
    int X = col[s][o];
    cells(o, s, X, false);
    for (int i = 0; i < obj_ne[o]; i++) used[s][obj_edges[o][i]] &= ~(1 << X);
    if (o < NP)
      for (int v : {G.ea[o], G.eb[o]})
        if (deg[s][v][X]-- == 2) full2[s][v] &= ~(1 << X);
    col[s][o] = -1;
  }
  struct Br { int s, o, X; };
  void choose(std::vector<Br> &br, bool &dead) {
    br.clear();
    dead = false;
    static thread_local uint16_t al[2][MO];
    int bestc = 99, bs = -1, bo = -1;
    bool any = false;
    for (int s = 0; s < 2; s++)
      for (int o = 0; o < NO; o++) {
        if (col[s][o] >= 0) { al[s][o] = 0; continue; }
        any = true;
        al[s][o] = allowed(s, o);
        int c = __builtin_popcount(al[s][o]);
        if (c < bestc) bestc = c, bs = s, bo = o;
      }
    if (!any) return;
    if (bestc == 0) { dead = true; return; }
    int be = -1, bx = -1, bes = -1;
    for (int s = 0; s < 2; s++)
      for (int e = 0; e < NP && bestc > 1; e++) {
        uint16_t need = (~used[s][e]) & ALL;
        if (!need) continue;
        int cnt[10] = {};
        for (int k = 0; k < NC; k++) {
          uint16_t m = al[s][objs_of_edge[e][k]] & need;
          while (m) cnt[__builtin_ctz(m)]++, m &= m - 1;
        }
        for (uint16_t m = need; m; m &= m - 1) {
          int X = __builtin_ctz(m);
          if (cnt[X] == 0) { dead = true; return; }
          if (cnt[X] < bestc) bestc = cnt[X], be = e, bx = X, bes = s;
        }
      }
    if (be >= 0) {
      for (int k = 0; k < NC; k++) {
        int o = objs_of_edge[be][k];
        if (al[bes][o] >> bx & 1) br.push_back({bes, o, bx});
      }
    } else
      for (uint16_t m = al[bs][bo]; m; m &= m - 1) br.push_back({bs, bo, __builtin_ctz(m)});
  }
  bool dfs() {
    if (node_limit >= 0 && nodes >= node_limit) { aborted = true; return true; }
    nodes++;
    std::vector<Br> br;
    bool dead;
    choose(br, dead);
    if (dead) return false;
    if (br.empty()) { sols++; return on_solution && on_solution(); }
    for (auto b : br) {
      assign(b.s, b.o, b.X);
      bool stop = dfs();
      unassign(b.s, b.o);
      if (stop) return true;
    }
    return false;
  }
  std::pair<double, double> knuth() {
    std::vector<std::pair<int, int>> st;
    double w = 1, en = 0, es = 0;
    while (true) {
      en += w;
      std::vector<Br> br;
      bool dead;
      choose(br, dead);
      if (dead) break;
      if (br.empty()) { es += w; break; }
      auto b = br[rng() % br.size()];
      w *= br.size();
      assign(b.s, b.o, b.X);
      st.push_back({b.s, b.o});
    }
    while (!st.empty()) unassign(st.back().first, st.back().second), st.pop_back();
    return {en, es};
  }
};
