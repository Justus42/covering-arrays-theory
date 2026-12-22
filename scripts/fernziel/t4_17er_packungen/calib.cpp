// Kalibrierung (Schritt 5): dieselbe Pipeline bei q = 5 und q = 7.
//  1. Alle Klassen auf q Punkten (Dreiecke + Restkanten, Restgrad <= 2).
//     Startklassen: Groesse b0 (q=5: 2 Tripel, Rest C4; q=7: 6 Tripel, Rest
//     Dreieck). Typen zweifach: nauty-Kanonisierung und Union-Find unter S_q.
//  2. C1 = Typvertreter (Farbe 0), C2 = jede vertraegliche Klasse bis auf
//     Aut(C1) (Farbe 1), Farbnamen 2.. am Paar 01, vollstaendige Ergaenzung.
//  3. Faerbungen kanonisieren (nauty, Punkte x Farben), Masse sum q!/|Aut|.
//  4. Partnersuche je Typ und je Bahn des Ankers Q: Seite P fest, Seite Q frei
//     (Farbnamen am Paar 01), Zellbedingung an; ohne Zellbedingung als Kontrolle.
#define MAXN 512
extern "C" {
#include "nauty.h"
}
#include "complete.hpp"
#include "joint.hpp"
#include <cmath>
#include <cstdlib>
#include <map>
#include <numeric>
#include <set>
int q;
struct Cls { std::vector<int> tri; U leave; };
std::vector<Cls> classes;
Geo *G;
void gen(U freeE, U leave, std::vector<int> &cur, int *deg) {
  if (!freeE) { classes.push_back({cur, leave}); return; }
  int e = __builtin_ctzll(freeE);
  int a = G->ea[e], b = G->eb[e];
  if (deg[a] < 2 && deg[b] < 2) {
    deg[a]++, deg[b]++;
    gen(freeE ^ (U(1) << e), leave | (U(1) << e), cur, deg);
    deg[a]--, deg[b]--;
  }
  for (int t : G->tri_of_edge[e])
    if ((G->tedges[t] & freeE) == G->tedges[t]) {
      cur.push_back(t);
      gen(freeE ^ G->tedges[t], leave, cur, deg);
      cur.pop_back();
    }
}
std::vector<int> image(const Cls &c, const std::vector<int> &p, U &lv) {
  std::vector<int> im;
  for (int t : c.tri) im.push_back(G->tid[p[G->tv[t][0]]][p[G->tv[t][1]]][p[G->tv[t][2]]]);
  std::sort(im.begin(), im.end());
  lv = 0;
  for (int e = 0; e < G->ne; e++) if (c.leave >> e & 1) lv |= U(1) << G->eid[p[G->ea[e]]][p[G->eb[e]]];
  return im;
}
// nauty: Graph aus Punkten, optional Farbknoten, Objekten.
std::vector<setword> canon(const std::vector<std::vector<int>> &blocks, const std::vector<int> &bcol, int ncol,
                           double &grp) {
  int nb = blocks.size(), N = q + ncol + nb, m = SETWORDSNEEDED(N);
  std::vector<graph> g(N * m), cg(N * m);
  int lab[MAXN], ptn[MAXN], orbits[MAXN];
  static DEFAULTOPTIONS_GRAPH(opt);
  statsblk st;
  opt.getcanon = TRUE, opt.defaultptn = FALSE;
  EMPTYGRAPH(g.data(), m, N);
  for (int i = 0; i < nb; i++) {
    for (int v : blocks[i]) ADDONEEDGE(g.data(), v, q + ncol + i, m);
    if (ncol) ADDONEEDGE(g.data(), q + bcol[i], q + ncol + i, m);
  }
  // Zellen: Punkte | Farben | Bloecke nach Groesse
  std::vector<int> order;
  for (int i = 0; i < q + ncol; i++) order.push_back(i);
  int k = 0;
  for (int i = 0; i < q; i++) lab[k] = i, ptn[k++] = 1;
  ptn[k - 1] = 0;
  if (ncol) { for (int i = 0; i < ncol; i++) lab[k] = q + i, ptn[k++] = 1; ptn[k - 1] = 0; }
  for (int sz : {2, 3}) {
    int before = k;
    for (int i = 0; i < nb; i++) if ((int)blocks[i].size() == sz) lab[k] = q + ncol + i, ptn[k++] = 1;
    if (k > before) ptn[k - 1] = 0;
  }
  densenauty(g.data(), lab, ptn, orbits, &opt, &st, m, N, cg.data());
  grp = st.grpsize1 * pow(10.0, st.grpsize2);
  return cg;
}
int main(int argc, char **argv) {
  q = atoi(argv[1]);
  int b0 = q == 5 ? 2 : 6;
  G = new Geo(q);
  int NC = q - 1;
  U all = (U(1) << G->ne) - 1;
  std::vector<int> cur;
  int deg[16] = {};
  gen(all, 0, cur, deg);
  std::map<int, int> bysize;
  for (auto &c : classes) bysize[c.tri.size()]++;
  printf("q=%d Klassen insgesamt %zu; nach Tripelzahl:", q, classes.size());
  for (auto [s, c] : bysize) printf(" %d:%d", s, c);
  printf("\n");
  // Schritt 1: Typen der Startklassen
  std::vector<int> start;
  for (size_t i = 0; i < classes.size(); i++) if ((int)classes[i].tri.size() == b0) start.push_back(i);
  std::map<std::pair<std::vector<int>, U>, int> pos;
  for (size_t i = 0; i < start.size(); i++) pos[{classes[start[i]].tri, classes[start[i]].leave}] = i;
  std::vector<int> par(start.size());
  std::iota(par.begin(), par.end(), 0);
  auto find = [&](int a) { while (par[a] != a) a = par[a] = par[par[a]]; return a; };
  std::vector<int> p(q);
  std::iota(p.begin(), p.end(), 0);
  do
    for (size_t i = 0; i < start.size(); i++) {
      U lv;
      auto im = image(classes[start[i]], p, lv);
      int j = pos.at({im, lv});
      par[find(i)] = find(j);
    }
  while (std::next_permutation(p.begin(), p.end()));
  std::map<int, int> uf;
  for (size_t i = 0; i < start.size(); i++) uf[find(i)]++;
  std::map<std::vector<setword>, std::pair<int, double>> nt;
  for (size_t i = 0; i < start.size(); i++) {
    std::vector<std::vector<int>> bl;
    for (int t : classes[start[i]].tri) bl.push_back({G->tv[t][0], G->tv[t][1], G->tv[t][2]});
    double grp;
    auto key = canon(bl, {}, 0, grp);
    if (!nt.count(key)) nt[key] = {(int)i, grp};
  }
  printf("Startklassen (%d Tripel): %zu; Typen Union-Find %zu, nauty %zu\n", b0, start.size(), uf.size(), nt.size());
  // Schritt 2-3
  std::map<std::vector<setword>, std::pair<double, std::vector<int>>> colourings;
  long long nodes = 0, completions = 0;
  for (auto &[key, val] : nt) {
    const Cls &C1 = classes[start[val.first]];
    // Aut(C1) explizit
    std::vector<std::vector<int>> aut;
    std::iota(p.begin(), p.end(), 0);
    do { U lv; if (image(C1, p, lv) == C1.tri && lv == C1.leave) aut.push_back(p); } while (std::next_permutation(p.begin(), p.end()));
    printf("Typ: Vertreter %d, |Aut| nauty %.0f, explizit %zu\n", start[val.first], val.second, aut.size());
    std::set<std::pair<std::vector<int>, U>> seen;
    int reps = 0;
    for (auto &C2 : classes) {
      bool ok = !(C2.leave & C1.leave);
      for (int t : C2.tri) if (std::find(C1.tri.begin(), C1.tri.end(), t) != C1.tri.end()) ok = false;
      if (!ok || seen.count({C2.tri, C2.leave})) continue;
      for (auto &a : aut) { U lv; auto im = image(C2, a, lv); seen.insert({im, lv}); }
      reps++;
      Completer E(q);
      for (int t : C1.tri) E.assign(G->ne + t, 0);
      for (int e = 0; e < G->ne; e++) if (C1.leave >> e & 1) E.assign(e, 0);
      for (int t : C2.tri) E.assign(G->ne + t, 1);
      for (int e = 0; e < G->ne; e++) if (C2.leave >> e & 1) E.assign(e, 1);
      int X = 2;
      bool okn = true;
      for (int k = 0; k < NC; k++) { int o = E.objs_of_edge[0][k]; if (E.col[o] < 0) { if (!E.can(o, X)) okn = false; else E.assign(o, X++); } }
      if (!okn) continue; // Farbnamen am Paar 01 nicht vergebbar: Widerspruch
      E.on_solution = [&](const int *c) {
        completions++;
        std::vector<std::vector<int>> bl;
        std::vector<int> bc;
        for (int o = 0; o < E.NO; o++) {
          if (o < G->ne) bl.push_back({G->ea[o], G->eb[o]});
          else bl.push_back({G->tv[o - G->ne][0], G->tv[o - G->ne][1], G->tv[o - G->ne][2]});
          bc.push_back(c[o]);
        }
        double grp;
        auto k2 = canon(bl, bc, NC, grp);
        if (!colourings.count(k2)) colourings[k2] = {grp, std::vector<int>(c, c + E.NO)};
        return false;
      };
      E.dfs();
      nodes += E.nodes;
    }
    printf("  C2-Vertreter bis auf Aut(C1): %d\n", reps);
  }
  double mass = 0, fact = 1;
  for (int i = 2; i <= q; i++) fact *= i;
  for (auto &[k, v] : colourings) mass += fact / v.first;
  printf("Ergaenzungen %lld (Knoten %lld), Isomorphietypen %zu, beschriftete Faerbungen bis auf Farbnamen %.0f\n",
         completions, nodes, colourings.size(), mass);
  for (auto &[k, v] : colourings) printf("  Typ |Aut| = %.0f\n", v.first);
  // Schritt 4: Partnersuche
  long long partners = 0, controls = 0;
  for (auto &[k, v] : colourings) {
    for (int cells = 1; cells >= 0; cells--) {
      std::set<int> done;
      for (int x = 0; x < q; x++) {
        // Anker Q = Punkt x, umbenannt nach q-1 (Vertauschung). Bahnen unter Aut
        // werden nicht zusammengefasst: alle q Lagen (klein).
        std::vector<int> pi(q);
        std::iota(pi.begin(), pi.end(), 0);
        std::swap(pi[x], pi[q - 1]);
        Joint J(q);
        J.use_cells = cells;
        for (int o = 0; o < J.NO; o++) {
          int img;
          if (o < G->ne) img = G->eid[pi[G->ea[o]]][pi[G->eb[o]]];
          else { auto &t = G->tv[o - G->ne]; img = G->ne + G->tid[pi[t[0]]][pi[t[1]]][pi[t[2]]]; }
          J.assign(0, img, v.second[o]);
        }
        for (int kk = 0; kk < NC; kk++) J.assign(1, J.objs_of_edge[0][kk], kk);
        J.dfs();
        if (cells) partners += J.sols; else controls += J.sols;
      }
    }
  }
  printf("Partnersuche: Loesungen mit Zellbedingung %lld; Kontrolle ohne Zellbedingung %lld (= Typen x q x Zahl der Einzelfaerbungen mit Farbnamen am Paar 01)\n",
         partners, controls);
}
