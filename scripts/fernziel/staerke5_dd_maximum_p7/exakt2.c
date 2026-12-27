/* Exaktes DD-Maximum eines markierten Graphsatzes mit zweistufiger Symmetriereduktion.
   G = {(P,Q,s) : P A Q = A, s = +-1}, Wirkung (d,a) -> (s Q^-1 d Q, P a Q), B -> s P B Q.
   Stufe 1: Kantenbahnen O_0, O_1, ... (aufsteigend nach Groesse). Jede Auswahl S hat ein Element
     in der kleinsten getroffenen Bahn O_o; nach Abbildung enthaelt sie deren Vertreter v und sonst nur
     Kanten aus Bahnen >= o.
   Stufe 2: Stab(v)-Bahnen auf den zulaessigen Zweitkanten; ebenso: Vertreter w der kleinsten
     getroffenen Stab(v)-Bahn, uebrige Kanten aus Stab(v)-Bahnen >= dieser.
   Rest: Russian Doll (rds.h) mit Praefix (v,w).
   Aufruf: exakt2 <typ> <erste> <zweite> [zeitlimit_s] [nur_bahn]
   Umgebung ZBMAX=n: nur die ersten n Zweitbahnen je Stufe-1-Bahn (Ergebnis dann nur Untergrenze). */
#include "rds.h"
#include <time.h>
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
#define NV (64 * 64)
static M2 GP[16384], GQ[16384]; static int nGrp;
static int aidx[NM], didx[NM];
static int act(int g, int s, int v) {   /* Bild der Kante v unter (g,s) */
  int d = v / 64, a = v % 64;
  int d2 = didx[menc(msc(mmul(mmul(minvm(GQ[g]), DC[d]), GQ[g]), s))];
  int a2 = aidx[menc(mmul(mmul(GP[g], RA[a]), GQ[g]))];
  if (d2 < 0 || a2 < 0) { puts("Gruppenfehler"); exit(1); }
  return d2 * 64 + a2;
}
static int pairok(int v, int w) {
  int d1 = v / 64, a1 = v % 64, d2 = w / 64, a2 = w % 64;
  if (d1 == d2 || a1 == a2) return 0;
  return mdet(msub(mmul(RA[a1], DC[d1]), mmul(RA[a2], DC[d2]))) != 0;
}
int main(int argc, char **argv) {
  make_D();
  Spread S = load_spread(argv[1]);
  int f = atoi(argv[2]), s = atoi(argv[3]);
  double tl = argc > 4 ? atof(argv[4]) : 0; int only = argc > 5 ? atoi(argv[5]) : -1;
  M2 A[64]; int n = marked_graphs(&S, f, s, A); rsetup(A, n);
  for (int e = 0; e < NM; e++) { aidx[e] = -1; didx[e] = -1; }
  for (int i = 0; i < n; i++) aidx[menc(RA[i])] = i;
  for (int k = 0; k < nD; k++) didx[menc(DC[k])] = k;
  /* Gruppe */
  nGrp = 0; M2 A0i = minvm(RA[0]);
  for (int e = 0; e < NM; e++) { M2 Pm = mdec(e); if (!mdet(Pm)) continue; M2 Pi = minvm(Pm);
    for (int t = 0; t < n; t++) { M2 Q = mmul(mmul(A0i, Pi), RA[t]); int ok = 1;
      for (int i = 0; i < n && ok; i++) if (aidx[menc(mmul(mmul(Pm, RA[i]), Q))] < 0) ok = 0;
      if (ok) { GP[nGrp] = Pm; GQ[nGrp] = Q; nGrp++; } } }
  /* Stufe-1-Bahnen */
  static int orb[NV]; int norb = 0, osz[4096], orep[4096];
  for (int v = 0; v < NV; v++) orb[v] = -1;
  for (int d = 0; d < nD; d++) for (int a = 0; a < n; a++) { int v = d * 64 + a; if (orb[v] >= 0) continue;
    int o = norb++; orep[o] = v; osz[o] = 0;
    for (int g = 0; g < nGrp; g++) for (int sg = -1; sg <= 1; sg += 2) { int w = act(g, sg, v); if (orb[w] < 0) { orb[w] = o; osz[o]++; } } }
  /* Rang nach Groesse (aufsteigend, dann Index) */
  int rank[4096], byr[4096];
  for (int o = 0; o < norb; o++) byr[o] = o;
  int rev = getenv("TIE") != NULL;   /* bei gleicher Groesse umgekehrte Reihenfolge */
  for (int i = 0; i < norb; i++) for (int j = i + 1; j < norb; j++)
    if (osz[byr[j]] < osz[byr[i]] || (osz[byr[j]] == osz[byr[i]] && (rev ? byr[j] > byr[i] : byr[j] < byr[i]))) { int t = byr[i]; byr[i] = byr[j]; byr[j] = t; }
  for (int r = 0; r < norb; r++) rank[byr[r]] = r;
  printf("%s Marke (%d,%d): (P,Q)-Paare %d, Kantenbahnen %d:", argv[1], f, s, nGrp, norb);
  for (int r = 0; r < norb; r++) printf(" %d", osz[byr[r]]);
  printf("\n"); fflush(stdout);
  double T0 = now(); rclock = now;
  int gmax = 0, gub = 0, aborted = 0; Edge gw[64]; long long gnodes = 0;
  for (int r = 0; r < norb; r++) {
    if (only >= 0 && r != only) continue;
    int o = byr[r], v = orep[o];
    /* Stab(v) */
    static int stg[32768], sts[32768]; int nst = 0;
    for (int g = 0; g < nGrp; g++) for (int sg = -1; sg <= 1; sg += 2) if (act(g, sg, v) == v) { stg[nst] = g; sts[nst] = sg; nst++; }
    /* zulaessige Zweitkanten */
    static char al1[NV]; memset(al1, 0, sizeof al1);
    int nal = 0;
    for (int d = 0; d < nD; d++) for (int a = 0; a < n; a++) { int w = d * 64 + a;
      if (rank[orb[w]] >= r && pairok(v, w)) { al1[w] = 1; nal++; } }
    /* Stab(v)-Bahnen auf al1, Reihenfolge nach Groesse aufsteigend */
    static int o2[NV]; int n2o = 0; static int o2sz[NV], o2rep[NV];
    for (int w = 0; w < NV; w++) o2[w] = -1;
    for (int w = 0; w < NV; w++) { if (!al1[w] || o2[w] >= 0) continue;
      int q = n2o++; o2rep[q] = w; o2sz[q] = 0;
      for (int h = 0; h < nst; h++) { int x = act(stg[h], sts[h], w); if (o2[x] < 0) { o2[x] = q; o2sz[q]++; } } }
    static int r2[NV], b2[NV];
    for (int q = 0; q < n2o; q++) b2[q] = q;
    for (int i = 0; i < n2o; i++) for (int j = i + 1; j < n2o; j++)
      if (o2sz[b2[j]] < o2sz[b2[i]] || (o2sz[b2[j]] == o2sz[b2[i]] && b2[j] < b2[i])) { int t = b2[i]; b2[i] = b2[j]; b2[j] = t; }
    for (int q = 0; q < n2o; q++) r2[b2[q]] = q;
    printf(" Stufe-1-Bahn %d (Groesse %d, Vertreter d=%d a=%d): |Stab| %d, Zweitkanten %d in %d Bahnen\n", r, osz[o], v / 64, v % 64, nst, nal, n2o);
    { int dm[64] = { 0 }; for (int x = 0; x < NV; x++) if (orb[x] >= 0 && rank[orb[x]] >= r) dm[x / 64] = 1;
      printf("   D-Menge des Teilproblems:"); int c = 0; for (int d = 0; d < nD; d++) if (dm[d]) { printf(" %d", d); c++; } printf(" (%d)\n", c); }
    fflush(stdout);
    int omax = 1, oub = 1; long long onodes = 0; double ot = now();
    Edge ow[64]; ow[0].d = v / 64; ow[0].a = v % 64; ow[0].B = mmul(RA[v % 64], DC[v / 64]);
    for (int q2 = 0; q2 < n2o; q2++) {
      if (getenv("ZBMAX") && q2 >= atoi(getenv("ZBMAX"))) { aborted = 1; printf("   Zweitbahnen ab %d/%d nicht gerechnet (ZBMAX)\n", q2, n2o); break; }
      int w = o2rep[b2[q2]];
      rch[0] = ow[0];
      rch[1].d = w / 64; rch[1].a = w % 64; rch[1].B = mmul(RA[w % 64], DC[w / 64]);
      rk = 2;
      /* Positionen: alle d ausser d_v, d_w; Domaenen = al1 mit Stab-Bahn >= q2, gefiltert gegen w (inkl. DD mit v) */
      uint64_t pdom[64]; int np = 0;
      for (int d = 0; d < nD; d++) { if (d == v / 64 || d == w / 64) continue;
        uint64_t m = 0;
        for (int a = 0; a < n; a++) { int x = d * 64 + a; if (al1[x] && r2[o2[x]] >= q2) m |= 1ULL << a; }
        m = rfilter(m, 1, d);
        pord[np] = d; pdom[np] = m; np++; }
      /* Positionen mit leerer Domaene entfernen */
      int np2 = 0; for (int i = 0; i < np; i++) if (pdom[i]) { pord[np2] = pord[i]; pdom[np2] = pdom[i]; np2++; }
      rtlimit = tl > 0 ? tl : 0; rtstart = now();
      int m = rds_run(pdom, np2, getenv("VERB") != NULL);
      onodes += rnodes;
      if (m < 0) {
        int ub = 2 + rg[rlast] + rlast; aborted = 1;
        printf("   Zweitbahn %d/%d: ABBRUCH, Schranke %d\n", q2, n2o, ub);
        if (ub > oub) oub = ub;
        continue;
      }
      if (2 + m > omax) { omax = 2 + m; memcpy(ow, rbestsol, sizeof(Edge) * omax); }
      if (2 + m > oub) oub = 2 + m;
      if (getenv("VERB2")) { printf("   Zweitbahn %d/%d (Groesse %d): %d, Knoten %lld\n", q2, n2o, o2sz[b2[q2]], 2 + m, rnodes); fflush(stdout); }
    }
    printf(" Stufe-1-Bahn %d: Maximum %d (Schranke %d), Knoten %lld\n", r, omax, oub, onodes); fprintf(stderr, "Zeit Bahn %d: %.1fs\n", r, now() - ot);
    fflush(stdout);
    gnodes += onodes;
    if (omax > gmax) { gmax = omax; memcpy(gw, ow, sizeof(Edge) * gmax); }
    if (oub > gub) gub = oub;
  }
  printf("ERGEBNIS %s Marke (%d,%d): DD-Maximum %s %d (Schranke %d), Knoten %lld, Zeuge 6x6: %s\n",
         argv[1], f, s, aborted || only >= 0 ? ">=" : "=", gmax, gub, gnodes, rverify(gw, gmax) ? "ja" : "NEIN");
  fprintf(stderr, "Gesamtzeit %.1fs\n", now() - T0);
  printf("ZEUGE");
  for (int i = 0; i < gmax; i++) printf(" (D=%d,A=%d,B=%d)", menc(DC[gw[i].d]), menc(RA[gw[i].a]), menc(gw[i].B));
  printf("\n");
  return 0;
}
