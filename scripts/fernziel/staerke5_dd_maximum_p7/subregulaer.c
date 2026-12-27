/* Teil 4: subregulaere Spreizungen der Ordnung 49 ohne Download.
   Regulaere Spreizung = PG(1,49) (Komponente x=0 <-> inf, Graph M_x <-> x). Reguli = Kreise
   (Baer-Teilgeraden) der Miquel-Ebene. Ersetzt man paarweise disjunkte Reguli durch ihre
   Gegenreguli, entsteht eine Spreizung. Ausgabe: Graphmatrizen (in Koordinaten inf, 0 markiert,
   falls inf und 0 Komponenten bleiben; sonst Marke = erste zwei Komponenten) als Datei.
   Aufruf: subregulaer <anzahl_kreise> <seed> <ausgabedatei> */
#include "common.h"
typedef struct { int a0, a1; } F49;      /* a0 + a1 t, t^2 = 3 */
static F49 fa(F49 x, F49 y) { F49 r = { md(x.a0 + y.a0), md(x.a1 + y.a1) }; return r; }
static F49 fs(F49 x, F49 y) { F49 r = { md(x.a0 - y.a0), md(x.a1 - y.a1) }; return r; }
static F49 fm(F49 x, F49 y) { F49 r = { md(x.a0 * y.a0 + 3 * x.a1 * y.a1), md(x.a0 * y.a1 + x.a1 * y.a0) }; return r; }
static F49 fi(F49 x) { int n = fnorm(x.a0, x.a1); int ni = minv(n); F49 r = { md(x.a0 * ni), md(-x.a1 * ni) }; return r; }
static int fz(F49 x) { return !x.a0 && !x.a1; }
static int fenc(F49 x) { return x.a0 * 7 + x.a1; }     /* 0..48; inf = 49 */
static F49 fdec(int e) { F49 r = { e / 7, e % 7 }; return r; }
/* Kreuzverhaeltnis (z1,z2;z3,z) in F49 u {inf}, z ungleich z1,z2,z3; inf = 49 */
static int cross(int z1, int z2, int z3, int z) {
  /* cr = ((z3-z1)(z-z2)) / ((z3-z2)(z-z1)) mit Konvention fuer inf */
  int pts[4] = { z1, z2, z3, z };
  F49 num = { 1, 0 }, den = { 1, 0 };
  /* Faktoren: (z3-z1), (z-z2) im Zaehler; (z3-z2), (z-z1) im Nenner; inf-Faktoren kuerzen sich */
  int fac[4][2] = { { 2, 0 }, { 3, 1 }, { 2, 1 }, { 3, 0 } };
  for (int f = 0; f < 4; f++) {
    int u = pts[fac[f][0]], v = pts[fac[f][1]];
    if (u == 49 || v == 49) continue;
    F49 d = fs(fdec(u), fdec(v));
    if (f < 2) num = fm(num, d); else den = fm(den, d);
  }
  if (fz(den)) return 49;
  return fenc(fm(num, fi(den)));
}
static int isFp(int e) { return e == 49 || (e % 7) == 0; }   /* a1 = 0 */
static uint64_t circ[400]; static int ncirc;                 /* Bitmenge ueber 50 Punkte */
static Line comp_line(int e) { if (e == 49) return inf_line(); F49 x = fdec(e); return graph_line(fieldmat(x.a0, x.a1)); }
/* Punkte eines Zeilenraums (2x4) */
static int line_meets(const Line *l1, const Line *l2) {
  int m[16];
  for (int k = 0; k < 2; k++) for (int t = 0; t < 4; t++) { m[k * 4 + t] = l1->r[k][t]; m[(2 + k) * 4 + t] = l2->r[k][t]; }
  return rankmat(4, 4, m) < 4;
}
/* Gegenregulus: alle Geraden durch einen Punkt von L1, die L2 und L3 treffen */
static int opposite(const Line *L, int nl, Line *out) {
  int no = 0;
  for (int s = 0; s <= 7; s++) {                   /* Punkt P = s*r0 + r1 bzw. r0 */
    int Pp[4];
    for (int t = 0; t < 4; t++) Pp[t] = (s == 7) ? L[0].r[0][t] : md(s * L[0].r[0][t] + L[0].r[1][t]);
    /* Q in L3 mit Q in <P, L2>: Q = u*L3r0 + v*L3r1; Bedingung rank(P,L2r0,L2r1,Q) = 3 */
    int found = 0; int Q[4];
    for (int c = 0; c <= 7 && !found; c++) {
      for (int t = 0; t < 4; t++) Q[t] = (c == 7) ? L[2].r[0][t] : md(c * L[2].r[0][t] + L[2].r[1][t]);
      int m[16]; for (int t = 0; t < 4; t++) { m[t] = Pp[t]; m[4 + t] = L[1].r[0][t]; m[8 + t] = L[1].r[1][t]; m[12 + t] = Q[t]; }
      if (rankmat(4, 4, m) == 3) found = 1;
    }
    if (!found) return -1;
    Line T; for (int t = 0; t < 4; t++) { T.r[0][t] = Pp[t]; T.r[1][t] = Q[t]; }
    for (int i = 0; i < nl; i++) if (!line_meets(&T, &L[i])) return -2;
    out[no++] = T;
  }
  return no;
}
static uint64_t rs = 1;
static uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
int main(int argc, char **argv) {
  int want = atoi(argv[1]); rs = atoll(argv[2]) * 2654435761ULL + 17;
  /* alle Kreise */
  ncirc = 0;
  for (int z1 = 0; z1 < 50; z1++) for (int z2 = z1 + 1; z2 < 50; z2++) for (int z3 = z2 + 1; z3 < 50; z3++) {
    uint64_t c = (1ULL << z1) | (1ULL << z2) | (1ULL << z3);
    for (int z = 0; z < 50; z++) if (z != z1 && z != z2 && z != z3 && isFp(cross(z1, z2, z3, z))) c |= 1ULL << z;
    int dup = 0; for (int i = 0; i < ncirc; i++) if (circ[i] == c) { dup = 1; break; }
    if (!dup) { if (__builtin_popcountll(c) != 8) { printf("Kreisgroesse %d\n", __builtin_popcountll(c)); return 1; } circ[ncirc++] = c; }
  }
  fprintf(stderr, "Kreise: %d\n", ncirc);
  /* zufaellige paarweise disjunkte Auswahl */
  int sel[16], ns = 0; uint64_t used = 0;
  for (int tries = 0; tries < 100000 && ns < want; tries++) {
    int c = rnd() % ncirc; if (circ[c] & used) continue;
    sel[ns++] = c; used |= circ[c];
  }
  if (ns < want) { puts("zu wenige disjunkte Kreise"); return 1; }
  Spread S; S.n = 0;
  for (int z = 0; z < 50; z++) if (!(used >> z & 1)) S.c[S.n++] = comp_line(z);
  for (int i = 0; i < ns; i++) {
    Line L[8]; int nl = 0;
    for (int z = 0; z < 50; z++) if (circ[sel[i]] >> z & 1) L[nl++] = comp_line(z);
    Line O[8]; int no = opposite(L, nl, O);
    if (no != 8) { printf("Gegenregulus-Fehler %d\n", no); return 1; }
    for (int k = 0; k < 8; k++) S.c[S.n++] = O[k];
  }
  if (S.n != 50 || !is_spread(&S)) { puts("keine Spreizung"); return 1; }
  /* Ausgabe: 50 Komponenten als 8 Zahlen */
  FILE *fo = fopen(argv[3], "w");
  for (int c = 0; c < 50; c++) { for (int k = 0; k < 2; k++) for (int t = 0; t < 4; t++) fprintf(fo, "%d ", S.c[c].r[k][t]); fprintf(fo, "\n"); }
  fclose(fo);
  printf("subregulaer: %d disjunkte Kreise:", ns);
  for (int i = 0; i < ns; i++) printf(" %d", sel[i]);
  printf(" -> Spreizung %s\n", argv[3]);
  return 0;
}
