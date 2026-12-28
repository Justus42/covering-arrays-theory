// Gegenlese Opus zu STAERKE5_NACHBAR_STRUKTUR_DOT §3.1 (eigener Code, std-only).
// Unabhaengige Aufzaehlung der gemischten Kerne bei p = 7 im Rahmen
// "C0 = PG(1,7), zweiter Kreis durch 0 und oo".
//  * F_49 = F_7(i), i^2 = -1 (Dot: theta^2 = 3).
//  * Kreise (Baer-Teilgeraden) aus Dreiern ueber projektive Vektoren.
//  * Aufzaehlung ohne Deduplikation: Einschluss/Ausschluss-Partition, jede
//    Kreisfamilie F genau einmal. Gezaehlt werden F mit C0 in F, F trifft die
//    sieben Kreise durch {0,oo}, jeder Punkt von U = Vereinigung mindestens
//    zweimal bedeckt, |U| <= D. Einziger weiterer Schnitt: r <= 3D/(32-D) (A+).
//  * Phasen: direkte Rechnung in PG(3,7). Gegenregulus von R = {alpha W_R},
//    W_R = F_7-Spann zweier passend skalierter Vektoren; exakte Ueberdeckung
//    aller Punkte von PG(3,7) auf den Linien von U, jeder Kreis >= 1 Linie.
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <set>
#include <vector>
using namespace std;
const int P = 7, Q = 49;
struct Fq { int a, b; };  // a + b i
static int md(int x) { x %= P; return x < 0 ? x + P : x; }
static Fq add(Fq x, Fq y) { return {md(x.a + y.a), md(x.b + y.b)}; }
static Fq sub(Fq x, Fq y) { return {md(x.a - y.a), md(x.b - y.b)}; }
static Fq mul(Fq x, Fq y) { return {md(x.a * y.a - x.b * y.b), md(x.a * y.b + x.b * y.a)}; }
static bool z(Fq x) { return !x.a && !x.b; }
static int code(Fq x) { return x.a + P * x.b; }
static Fq el(int c) { return {c % P, c / P}; }
static Fq inv(Fq x) { assert(!z(x)); for (int c = 1; c < Q; c++) { Fq y = el(c); Fq t = mul(x, y); if (t.a == 1 && t.b == 0) return y; } abort(); }
struct V2 { Fq x, y; };
static V2 sc(Fq s, V2 v) { return {mul(s, v.x), mul(s, v.y)}; }
static V2 pl(V2 v, V2 w) { return {add(v.x, w.x), add(v.y, w.y)}; }
static int pt1(V2 v) {  // Punkt von PG(1,49): 0..48 Element, 49 = oo
  if (z(v.x)) { assert(!z(v.y)); return Q; }
  return code(mul(v.y, inv(v.x)));
}
static V2 rep1(int m) { return m == Q ? V2{{0, 0}, {1, 0}} : V2{{1, 0}, el(m)}; }
static Fq det(V2 v, V2 w) { return sub(mul(v.x, w.y), mul(v.y, w.x)); }
map<array<int, 4>, int> ptid;  // PG(3,7): normierter Vektor -> id
static int pt3(V2 v) {
  array<int, 4> c = {v.x.a, v.x.b, v.y.a, v.y.b};
  int f = 0; while (f < 4 && !c[f]) f++; assert(f < 4);
  int s = 1; while (md(s * c[f]) != 1) s++;
  for (auto &t : c) t = md(t * s);
  auto it = ptid.find(c); if (it != ptid.end()) return it->second;
  int id = ptid.size(); ptid[c] = id; return id;
}
struct Circle { uint64_t mask; V2 v, w; };  // R = {[s v + t w]}, (s:t) in PG(1,7)
vector<Circle> cs;
vector<int> through[Q + 1];
vector<vector<vector<int>>> opp;  // opp[c][alpha] -> Punktliste (8 Punkte) einer Gegenreguluslinie
int D, RMAX;
long long fam = 0, famPhase = 0, sols = 0, orbits = 0;
map<pair<int, int>, long long> hist, histPh;
map<pair<int, int>, map<int, long long>> nsolHist;
vector<int> chosen; vector<char> excl; int cnt[Q + 1];
// exakte Ueberdeckung
struct Cand { int c, a; vector<int> pts; };
static long long countCover(const vector<int> &F, vector<vector<int>> *allSol) {
  vector<int> pos; vector<int> loc(400, -1);
  vector<Cand> cand;
  for (int c : F) for (int a = 0; a < 8; a++) cand.push_back({c, a, opp[c][a]});
  for (auto &cd : cand) for (int p : cd.pts) if (loc[p] < 0) { loc[p] = pos.size(); pos.push_back(p); }
  int n = pos.size();
  vector<vector<int>> byPos(n);
  for (int k = 0; k < (int)cand.size(); k++) for (int p : cand[k].pts) byPos[loc[p]].push_back(k);
  vector<char> covered(n, 0), dead(cand.size(), 0); vector<int> pick; long long total = 0;
  // Rekursion
  struct Rec {
    static void go(vector<Cand> &cand, vector<vector<int>> &byPos, vector<int> &loc, vector<char> &covered, vector<char> &dead,
                   vector<int> &pick, long long &total, const vector<int> &F, vector<vector<int>> *all) {
      int best = -1; size_t bs = 1e9;
      for (int i = 0; i < (int)byPos.size(); i++) if (!covered[i]) {
        size_t c = 0; for (int k : byPos[i]) if (!dead[k]) c++;
        if (c < bs) { bs = c; best = i; }
      }
      if (best < 0) {
        set<int> used; for (int k : pick) used.insert(cand[k].c);
        if (used.size() == F.size()) { total++; if (all) all->push_back(pick); }
        return;
      }
      if (bs == 0) return;
      for (int k : byPos[best]) if (!dead[k]) {
        vector<int> kill;
        for (int p : cand[k].pts) { covered[loc[p]] = 1; for (int k2 : byPos[loc[p]]) if (!dead[k2]) { dead[k2] = 1; kill.push_back(k2); } }
        pick.push_back(k);
        go(cand, byPos, loc, covered, dead, pick, total, F, all);
        pick.pop_back();
        for (int p : cand[k].pts) covered[loc[p]] = 0;
        for (int k2 : kill) dead[k2] = 0;
      }
    }
  };
  Rec::go(cand, byPos, loc, covered, dead, pick, total, F, allSol);
  return total;
}
static void record() {
  uint64_t u = 0; for (int c : chosen) u |= cs[c].mask;
  int us = __builtin_popcountll(u), r = chosen.size();
  fam++; hist[{us, r}]++;
  vector<vector<int>> all;
  long long t = countCover(chosen, &all);
  nsolHist[{us, r}][t]++;
  if (t) {
    famPhase++; histPh[{us, r}]++; sols += t;
    // Bahnen unter globaler Skalierung alpha -> alpha*beta: Kanonform = min ueber 8 Verschiebungen
    // (Verschiebung wird an den Punktmengen geprueft, nicht an Phasenindizes)
    set<vector<pair<int, int>>> orb;
    for (auto &pk : all) {
      vector<pair<int, int>> best;
      for (int s = 0; s < 8; s++) {
        vector<pair<int, int>> v;
        for (int k : pk) {
          // Kandidatenindex k -> (Kreis, alpha); Kandidatenliste in countCover: F-Reihenfolge x 8
          int ci = k / 8, a = k % 8; v.push_back({chosen[ci], (a + s) % 8});
        }
        sort(v.begin(), v.end());
        if (best.empty() || v < best) best = v;
      }
      orb.insert(best);
    }
    orbits += orb.size();
  }
}
static void dfs(uint64_t un) {
  int n = chosen.size();
  // einfach bedeckte Punkte
  int bestP = -1; vector<int> pool; bool anySingle = false;
  for (int pnt = 0; pnt <= Q; pnt++) if (cnt[pnt] == 1) {
    anySingle = true;
    vector<int> tmp;
    for (int c : through[pnt]) if (!excl[c] && find(chosen.begin(), chosen.end(), c) == chosen.end() &&
                                   __builtin_popcountll(un | cs[c].mask) <= D) tmp.push_back(c);
    if (tmp.empty()) return;
    if (bestP < 0 || tmp.size() < pool.size()) { bestP = pnt; pool = tmp; }
  }
  if (!anySingle) {
    record();
    for (int c = 0; c < (int)cs.size(); c++)
      if (!excl[c] && find(chosen.begin(), chosen.end(), c) == chosen.end() && __builtin_popcountll(un | cs[c].mask) <= D)
        pool.push_back(c);
  }
  if (n == RMAX) return;
  vector<int> undo;
  for (int c : pool) {
    chosen.push_back(c);
    for (int pnt = 0; pnt <= Q; pnt++) if (cs[c].mask >> pnt & 1) cnt[pnt]++;
    dfs(un | cs[c].mask);
    for (int pnt = 0; pnt <= Q; pnt++) if (cs[c].mask >> pnt & 1) cnt[pnt]--;
    chosen.pop_back();
    excl[c] = 1; undo.push_back(c);
  }
  for (int c : undo) excl[c] = 0;
}
int main(int argc, char **argv) {
  D = argc > 1 ? atoi(argv[1]) : 28; RMAX = 3 * D / (32 - D);
  if (argc > 2) RMAX = atoi(argv[2]);  // Kontrolle ohne (A+)-Schnitt
  // Kreise
  map<uint64_t, int> seen;
  for (int a = 0; a <= Q; a++) for (int b = a + 1; b <= Q; b++) for (int c = b + 1; c <= Q; c++) {
    V2 va = rep1(a), vb = rep1(b), vc = rep1(c);
    Fq d = det(va, vb);  // vc = l va + m vb
    Fq l = mul(det(vc, vb), inv(d)), m = mul(det(va, vc), inv(d));
    V2 v = sc(l, va), w = sc(m, vb);
    uint64_t mask = 0;
    for (int s = 0; s < P; s++) mask |= 1ull << pt1(pl(v, sc(Fq{s, 0}, w)));
    mask |= 1ull << pt1(w);
    assert(__builtin_popcountll(mask) == P + 1);
    if (!seen.count(mask)) { seen[mask] = cs.size(); cs.push_back({mask, v, w}); }
  }
  assert(cs.size() == 350);
  for (int c = 0; c < 350; c++) for (int pnt = 0; pnt <= Q; pnt++) if (cs[c].mask >> pnt & 1) through[pnt].push_back(c);
  for (int pnt = 0; pnt <= Q; pnt++) assert(through[pnt].size() == 56);
  // Gegenreguli: alpha durch Vertreter von F*/F_7*
  // alpha_k = g^k, g Erzeuger von F*: dann ist Multiplikation mit g die Verschiebung k -> k+1 (mod F_7*)
  vector<Fq> alphas;
  for (int c = 1; c < Q; c++) { Fq g = el(c), x = g; int ord = 1; while (!(x.a == 1 && x.b == 0)) { x = mul(x, g); ord++; }
    if (ord == Q - 1) { Fq a = {1, 0}; for (int k = 0; k < 8; k++) { alphas.push_back(a); a = mul(a, g); } break; } }
  assert(alphas.size() == 8);
  opp.resize(350);
  for (int c = 0; c < 350; c++) {
    set<int> allpts;
    for (Fq al : alphas) {
      vector<int> pts;
      for (int s = 0; s < P; s++) pts.push_back(pt3(sc(al, pl(cs[c].v, sc(Fq{s, 0}, cs[c].w)))));
      pts.push_back(pt3(sc(al, cs[c].w)));
      sort(pts.begin(), pts.end()); assert(unique(pts.begin(), pts.end()) == pts.end());
      // jede Gegenlinie trifft jede Reguluslinie in genau einem Punkt
      set<int> lines; for (int s = 0; s < P; s++) lines.insert(pt1(sc(al, pl(cs[c].v, sc(Fq{s, 0}, cs[c].w)))));
      lines.insert(pt1(sc(al, cs[c].w)));
      assert((int)lines.size() == 8);
      for (int x : pts) { assert(!allpts.count(x)); allpts.insert(x); }
      opp[c].push_back(pts);
    }
    assert(allpts.size() == 64);  // 8 Gegenlinien partitionieren die 64 Punkte der 8 Reguluslinien
  }
  // Rahmen: C0 = PG(1,7) u {oo}
  uint64_t m0 = (1ull << Q); for (int s = 0; s < P; s++) m0 |= 1ull << s;
  int c0 = seen.at(m0);
  vector<int> T;
  for (int c = 0; c < 350; c++) if (c != c0 && (cs[c].mask & 1) && (cs[c].mask >> Q & 1)) { assert(__builtin_popcountll(cs[c].mask & m0) == 2); T.push_back(c); }
  assert(T.size() == 7);
  excl.assign(350, 0); excl[c0] = 1;
  for (int i = 0; i < 7; i++) {
    chosen = {c0, T[i]};
    for (int pnt = 0; pnt <= Q; pnt++) cnt[pnt] = (cs[c0].mask >> pnt & 1) + (cs[T[i]].mask >> pnt & 1);
    excl[T[i]] = 1;  // T[i] ist gewaehlt; fuer spaetere Starts ausgeschlossen
    dfs(cs[c0].mask | cs[T[i]].mask);
  }
  printf("D %d rmax %d\n", D, RMAX);
  printf("geschlossene Familien %lld, davon mit Phasenloesung %lld, Loesungen %lld, Bahnen unter globaler Skalierung %lld\n", fam, famPhase, sols, orbits);
  printf("(|U|, r): Familien | mit Loesung | Verteilung Loesungszahl\n");
  for (auto &h : hist) {
    printf("(%d, %d): %lld | %lld |", h.first.first, h.first.second, h.second, histPh.count(h.first) ? histPh[h.first] : 0);
    for (auto &q : nsolHist[h.first]) printf(" %d:%lld", q.first, q.second);
    printf("\n");
  }
}
