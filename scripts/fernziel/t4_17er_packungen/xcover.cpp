// Schritt 2 auf Klassenebene: C1 (und C2) fixiert; alle moeglichen Restklassen
// erzeugen (Dreiecke aus dem Tripelvorrat, Restkanten aus dem Paarvorrat,
// Restgrad <= 2); dann exakte Ueberdeckung der uebrigen Objekte durch Klassen
// (jede Klasse deckt jede Kante genau einmal, daher automatisch 10 - #fix Klassen).
// Modi: knuth <Pfade> | full <Sekundenlimit> | nodes <Knotenlimit> [Zufallssamen
// fuer die Reihenfolge der Verzweigung; nur fuer Stichproben].
// Eingabe je Zeile: Kennung, 220 Objektfarben (-1 frei). Objekte wie common.hpp.
#include "lib17.hpp"
#include <chrono>
#include <cmath>
#include <cstdlib>
#include <functional>
#include <random>
#include <sstream>
#include <iostream>
struct R4 { U w[4]; };
inline bool dis(const R4 &a, const R4 &b) { return !((a.w[0] & b.w[0]) | (a.w[1] & b.w[1]) | (a.w[2] & b.w[2]) | (a.w[3] & b.w[3])); }
Geo G(11);
R4 availObj; // freie Objekte
std::vector<R4> rows;
R4 cur;
void setb(R4 &r, int o) { r.w[o >> 6] |= U(1) << (o & 63); }
bool getb(const R4 &r, int o) { return r.w[o >> 6] >> (o & 63) & 1; }
void gen(U freeE, int *deg) {
  if (!freeE) { rows.push_back(cur); return; }
  int e = __builtin_ctzll(freeE), a = G.ea[e], b = G.eb[e];
  if (getb(availObj, e) && deg[a] < 2 && deg[b] < 2) {
    deg[a]++, deg[b]++;
    setb(cur, e);
    gen(freeE ^ (U(1) << e), deg);
    cur.w[0] &= ~(U(1) << e);
    deg[a]--, deg[b]--;
  }
  for (int t : G.tri_of_edge[e]) {
    int o = 55 + t;
    if (getb(availObj, o) && (G.tedges[t] & freeE) == G.tedges[t]) {
      setb(cur, o);
      gen(freeE ^ G.tedges[t], deg);
      cur.w[o >> 6] &= ~(U(1) << (o & 63));
    }
  }
}
std::mt19937_64 rng(7);
long long shuffle_seed = 0; // != 0: Verzweigungsreihenfolge zufaellig (nur Stichproben)
long long nodes = 0, sols = 0, node_cap = -1;
bool timeout_hit = false;
std::chrono::steady_clock::time_point t_end;
std::function<bool(const std::vector<int> &)> on_sol;
std::vector<int> chosen;
// Waehle Objekt mit kleinster Zahl vertraeglicher Zeilen.
int pick(const R4 &rem, const std::vector<int> &rl, std::vector<int> &out) {
  static int cnt[256];
  memset(cnt, 0, sizeof cnt);
  for (int r : rl)
    for (int w = 0; w < 4; w++)
      for (U m = rows[r].w[w]; m; m &= m - 1) cnt[w * 64 + __builtin_ctzll(m)]++;
  int best = INT32_MAX, bo = -1;
  for (int o = 0; o < 220; o++)
    if (getb(rem, o)) {
      if (cnt[o] < best) best = cnt[o], bo = o;
    }
  out.clear();
  if (bo < 0) return -1;
  for (int r : rl) if (getb(rows[r], bo)) out.push_back(r);
  return bo;
}
bool solve(const R4 &rem, const std::vector<int> &rl) {
  nodes++;
  if (node_cap >= 0 ? nodes > node_cap : ((nodes & 1023) == 0 && std::chrono::steady_clock::now() > t_end)) { timeout_hit = true; return true; }
  if (!(rem.w[0] | rem.w[1] | rem.w[2] | rem.w[3])) { sols++; return on_sol && on_sol(chosen); }
  std::vector<int> br;
  if (pick(rem, rl, br) < 0 || br.empty()) return false;
  if (shuffle_seed) std::shuffle(br.begin(), br.end(), rng);
  for (int r : br) {
    R4 nrem = rem;
    for (int w = 0; w < 4; w++) nrem.w[w] &= ~rows[r].w[w];
    std::vector<int> nl;
    for (int s : rl) if (dis(rows[s], rows[r])) nl.push_back(s);
    chosen.push_back(r);
    bool stop = solve(nrem, nl);
    chosen.pop_back();
    if (stop) return true;
  }
  return false;
}
double depth_logsum[16], depth_n[16], death[16];
double knuth_path(R4 rem, std::vector<int> rl, double &solest) {
  double w = 1, est = 0;
  int d = 0;
  while (true) {
    est += w;
    if (!(rem.w[0] | rem.w[1] | rem.w[2] | rem.w[3])) { solest += w; break; }
    std::vector<int> br;
    if (pick(rem, rl, br) < 0 || br.empty()) { death[d]++; break; }
    w *= br.size();
    depth_logsum[d] += log10((double)br.size()), depth_n[d]++;
    d++;
    int r = br[rng() % br.size()];
    for (int k = 0; k < 4; k++) rem.w[k] &= ~rows[r].w[k];
    std::vector<int> nl;
    for (int s : rl) if (dis(rows[s], rows[r])) nl.push_back(s);
    rl.swap(nl);
  }
  return est;
}
int main(int argc, char **argv) {
  // Aufruf: xcover p11.txt <Eingabe: Zeile mit 220 Objektfarben, -1 frei> mode param
  std::string mode = argv[1];
  double param = atof(argv[2]);
  if (argc > 3) shuffle_seed = atoll(argv[3]), rng.seed(shuffle_seed);
  std::string line;
  int li = 0;
  while (std::getline(std::cin, line)) {
    std::istringstream is(line);
    std::string key;
    is >> key;
    int col[220];
    availObj = {{0, 0, 0, 0}};
    int nfix = 0;
    for (int o = 0; o < 220; o++) { is >> col[o]; if (col[o] < 0) setb(availObj, o); else nfix = std::max(nfix, col[o] + 1); }
    rows.clear();
    cur = {{0, 0, 0, 0}};
    int deg[11] = {};
    auto t0 = std::chrono::steady_clock::now();
    gen((U(1) << 55) - 1, deg);
    double tg = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::vector<int> rl(rows.size());
    for (size_t i = 0; i < rows.size(); i++) rl[i] = i;
    printf("%s: fixierte Klassen %d, Restklassen %zu (%.1f s)", key.c_str(), nfix, rows.size(), tg);
    fflush(stdout);
    if (mode == "knuth") {
      double s = 0, s2 = 0, se = 0;
      int P = (int)param;
      t0 = std::chrono::steady_clock::now();
      for (int p = 0; p < P; p++) { double e = knuth_path(availObj, rl, se); s += e, s2 += e * e; }
      double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
      double m = s / P;
      printf(" | Knuth (%d Pfade, %.1f s): Knoten ~ %.3g (Standardfehler %.2g), Loesungen ~ %.3g\n", P, dt, m,
             sqrt(std::max(0.0, s2 / P - m * m) / P), se / P);
      printf("   Tiefe: mittl. log10(Verzweigung) / Pfade gestorben:");
      for (int d = 0; d < 10; d++) printf(" %d:%.2f/%.0f", d, depth_n[d] ? depth_logsum[d] / depth_n[d] : 0.0, death[d]);
      printf("\n");
      memset(depth_logsum, 0, sizeof depth_logsum), memset(depth_n, 0, sizeof depth_n), memset(death, 0, sizeof death);
    } else {
      // Jede gefundene Ergaenzung als vollstaendige Faerbung ausgeben (Zeile "FAERBUNG key c0..c219");
      // feste Farben aus der Eingabe, gewaehlte Klassen erhalten die naechsten freien Farbnummern.
      on_sol = [&](const std::vector<int> &ch) {
        int c[220];
        std::copy(col, col + 220, c);
        int used = 0;
        for (int o = 0; o < 220; o++) if (col[o] >= 0) used |= 1 << col[o];
        int X = 0;
        for (int r : ch) {
          while (used >> X & 1) X++;
          for (int o = 0; o < 220; o++) if (getb(rows[r], o)) c[o] = X;
          used |= 1 << X;
        }
        fprintf(stderr, "FAERBUNG %s", key.c_str());
        for (int o = 0; o < 220; o++) fprintf(stderr, " %d", c[o]);
        fprintf(stderr, "\n");
        return false;
      };
      nodes = sols = 0;
      timeout_hit = false;
      if (mode == "nodes") node_cap = (long long)param; // deterministisch
      else t_end = std::chrono::steady_clock::now() + std::chrono::milliseconds((long long)(param * 1000));
      t0 = std::chrono::steady_clock::now();
      solve(availObj, rl);
      double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
      printf(" | Suche: %s, Knoten %lld, Ergaenzungen %lld, %.1f s\n", timeout_hit ? "Limit" : "vollstaendig", nodes, sols, dt);
    }
    fflush(stdout);
    li++;
  }
}
