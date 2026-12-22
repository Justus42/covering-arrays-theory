// Ergaenzung einer Einzelfaerbung c_P auf n Punkten (n = q, Standard 11),
// q-1 Farben, bei vorgegebenen Klassen. Objekte: NP Paare (0..NP-1), dann die
// Tripel (NP..NO-1), Reihenfolge wie common.hpp.
// Bedingungen (Astra §1): je Paar e und Farbe X genau ein Objekt S ⊇ e mit
// Farbe X; Restgrad (Paare der Farbe X an A) hoechstens 2 (Paritaet folgt).
// Suche: Tiefensuche mit kleinster Auswahl ueber Objekte und Stellen (e,X).
#pragma once
#include "common.hpp"
#include <functional>
#include <random>
struct Completer {
  static const int MO = 220;
  int n, NC, NP, NO;
  uint16_t ALL;
  Geo G;
  int objs_of_edge[55][10]; // die n-1 Objekte ueber e
  int obj_edges[MO][3], obj_ne[MO];
  int col[MO];
  uint16_t used[55];
  uint8_t deg[11][10];
  uint16_t full2[11];
  long long nodes = 0, sols = 0, node_limit = -1;
  bool aborted = false;
  std::mt19937_64 rng{1};
  // Rueckgabe-Haken fuer Loesungen
  std::function<bool(const int *)> on_solution;
  explicit Completer(int n_ = 11) : n(n_), NC(n_ - 1), G(n_) {
    NP = G.ne, NO = G.ne + G.nt, ALL = (1 << NC) - 1;
    for (int e = 0; e < NP; e++) {
      obj_ne[e] = 1, obj_edges[e][0] = e;
      int k = 0;
      objs_of_edge[e][k++] = e;
      for (int t : G.tri_of_edge[e]) objs_of_edge[e][k++] = NP + t;
      assert(k == NC);
    }
    for (int t = 0; t < G.nt; t++) {
      obj_ne[NP + t] = 3;
      for (int i = 0; i < 3; i++) obj_edges[NP + t][i] = G.te[t][i];
    }
    reset();
  }
  void reset() {
    for (int i = 0; i < NO; i++) col[i] = -1;
    memset(used, 0, sizeof used), memset(deg, 0, sizeof deg), memset(full2, 0, sizeof full2);
  }
  uint16_t allowed(int o) const {
    if (col[o] >= 0) return 0;
    uint16_t m = 0;
    for (int i = 0; i < obj_ne[o]; i++) m |= used[obj_edges[o][i]];
    if (o < NP) m |= full2[G.ea[o]] | full2[G.eb[o]];
    return (~m) & ALL;
  }
  bool can(int o, int X) const { return allowed(o) >> X & 1; }
  void assign(int o, int X) {
    col[o] = X;
    for (int i = 0; i < obj_ne[o]; i++) used[obj_edges[o][i]] |= 1 << X;
    if (o < NP)
      for (int v : {G.ea[o], G.eb[o]})
        if (++deg[v][X] == 2) full2[v] |= 1 << X;
  }
  void unassign(int o) {
    int X = col[o];
    for (int i = 0; i < obj_ne[o]; i++) used[obj_edges[o][i]] &= ~(1 << X);
    if (o < NP)
      for (int v : {G.ea[o], G.eb[o]})
        if (deg[v][X]-- == 2) full2[v] &= ~(1 << X);
    col[o] = -1;
  }
  // Waehle Verzweigung: liefert Liste (Objekt, Farbe). Leer + dead=true: Widerspruch.
  // Leer + dead=false: fertig.
  void choose(std::vector<std::pair<int, int>> &br, bool &dead) {
    br.clear();
    dead = false;
    uint16_t al[MO];
    int bestc = 99, bo = -1;
    bool any = false;
    for (int o = 0; o < NO; o++) {
      if (col[o] >= 0) { al[o] = 0; continue; }
      any = true;
      al[o] = allowed(o);
      int c = __builtin_popcount(al[o]);
      if (c < bestc) bestc = c, bo = o;
    }
    if (!any) return;
    if (bestc == 0) { dead = true; return; }
    int be = -1, bx = -1;
    for (int e = 0; e < NP && bestc > 1; e++) {
      uint16_t need = (~used[e]) & ALL;
      if (!need) continue;
      int cnt[10] = {};
      for (int k = 0; k < NC; k++) {
        uint16_t m = al[objs_of_edge[e][k]] & need;
        while (m) cnt[__builtin_ctz(m)]++, m &= m - 1;
      }
      for (uint16_t m = need; m; m &= m - 1) {
        int X = __builtin_ctz(m);
        if (cnt[X] == 0) { dead = true; return; }
        if (cnt[X] < bestc) bestc = cnt[X], be = e, bx = X;
      }
    }
    if (be >= 0) {
      for (int k = 0; k < NC; k++) {
        int o = objs_of_edge[be][k];
        if (al[o] >> bx & 1) br.push_back({o, bx});
      }
    } else {
      for (uint16_t m = al[bo]; m; m &= m - 1) br.push_back({bo, __builtin_ctz(m)});
    }
  }
  bool dfs() { // true = Abbruch angefordert
    if (node_limit >= 0 && nodes >= node_limit) { aborted = true; return true; }
    nodes++;
    std::vector<std::pair<int, int>> br;
    bool dead;
    choose(br, dead);
    if (dead) return false;
    if (br.empty()) {
      sols++;
      if (on_solution && on_solution(col)) return true;
      return false;
    }
    for (auto [o, X] : br) {
      assign(o, X);
      bool stop = dfs();
      unassign(o);
      if (stop) return true;
    }
    return false;
  }
  // Einheitspropagation: erzwungene Zuege (genau eine Option) bis zum Fixpunkt.
  // Rueckgabe false bei Widerspruch; Spur in trail (zum Zuruecknehmen).
  bool propagate(std::vector<int> &trail) {
    std::vector<std::pair<int, int>> br;
    bool dead;
    while (true) {
      choose(br, dead);
      if (dead) return false;
      if (br.size() != 1) return true;
      assign(br[0].first, br[0].second);
      trail.push_back(br[0].first);
    }
  }
  void undo(std::vector<int> &trail, size_t to = 0) {
    while (trail.size() > to) unassign(trail.back()), trail.pop_back();
  }
  // Knuth-Schaetzer: ein Zufallspfad; liefert (Knotenschaetzung, Loesungsschaetzung).
  std::pair<double, double> knuth() {
    std::vector<int> stack;
    double w = 1, est_nodes = 0, est_sols = 0;
    while (true) {
      est_nodes += w;
      std::vector<std::pair<int, int>> br;
      bool dead;
      choose(br, dead);
      if (dead) break;
      if (br.empty()) { est_sols += w; break; }
      auto [o, X] = br[rng() % br.size()];
      w *= br.size();
      assign(o, X);
      stack.push_back(o);
    }
    while (!stack.empty()) unassign(stack.back()), stack.pop_back();
    return {est_nodes, est_sols};
  }
};
