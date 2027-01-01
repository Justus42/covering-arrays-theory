/* suchraum.c -- exakte Groesse des Normalform-Suchraums fuer additive [q+1,4]-MDS-Codes
 * ueber F_{p^2} (vier Achsen + Diagonale + (q-4) Graphen (I,A,B,C)), p in {3,5}.
 * Zaehlt die mit den fuenf Ankern vertraeglichen Graphen exakt und schaetzt die Dichte
 * vertraeglicher Paare (p = 3 exakt, p = 5 ueber eine feste, deterministische Stichprobe).
 * Nur C-Standardbibliothek.  Aufruf: ./suchraum p
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int P, NM, IDM; static int mdet[625]; static short msub[625][625];
static int md(int x) { x %= P; return x < 0 ? x + P : x; }
static int enc(int a, int b, int c, int d) { return a + P*(b + P*(c + P*d)); }
static void dec(int m, int *a, int *b, int *c, int *d) { *a = m % P; m /= P; *b = m % P; m /= P; *c = m % P; m /= P; *d = m; }
static int rank4(int M[4][4]) { int r = 0; for (int c = 0; c < 4 && r < 4; c++) { int pv = -1; for (int i = r; i < 4; i++) if (M[i][c]) { pv = i; break; } if (pv < 0) continue;
  for (int j = 0; j < 4; j++) { int t = M[r][j]; M[r][j] = M[pv][j]; M[pv][j] = t; }
  int iv = 1; while (md(iv*M[r][c]) != 1) iv++; for (int j = 0; j < 4; j++) M[r][j] = md(M[r][j]*iv);
  for (int i = 0; i < 4; i++) if (i != r && M[i][c]) { int f = M[i][c]; for (int j = 0; j < 4; j++) M[i][j] = md(M[i][j] - f*M[r][j]); } r++; } return r; }
/* [[X,Y],[Z,U]] als 4x4 invertierbar? */
static int blk(int X, int Y, int Z, int U) { int M[4][4]; int a,b,c,d;
  dec(X,&a,&b,&c,&d); M[0][0]=a; M[0][1]=b; M[1][0]=c; M[1][1]=d; dec(Y,&a,&b,&c,&d); M[0][2]=a; M[0][3]=b; M[1][2]=c; M[1][3]=d;
  dec(Z,&a,&b,&c,&d); M[2][0]=a; M[2][1]=b; M[3][0]=c; M[3][1]=d; dec(U,&a,&b,&c,&d); M[2][2]=a; M[2][3]=b; M[3][2]=c; M[3][3]=d;
  return rank4(M) == 4; }
typedef struct { short m[4]; } g_t;   /* (I,A,B,C) */
/* zwei Graphen mit je zwei Ankern: 10 Bedingungen (Ankerpaare aus 4 Achsen + Diagonale) */
static int pair_ok(const g_t *x, const g_t *y) {
  for (int i = 0; i < 4; i++) for (int j = i+1; j < 4; j++)           /* zwei Achsen fehlen -> Koordinaten i,j */
    if (!blk(x->m[i], y->m[i], x->m[j], y->m[j])) return 0;
  for (int k = 0; k < 4; k++) { int r[3], n = 0; for (int t = 0; t < 4; t++) if (t != k) r[n++] = t;   /* Achse k + Diagonale */
    if (!blk(msub[x->m[r[1]]][x->m[r[0]]], msub[y->m[r[1]]][y->m[r[0]]], msub[x->m[r[2]]][x->m[r[0]]], msub[y->m[r[2]]][y->m[r[0]]])) return 0; }
  return 1; }
int main(int argc, char **argv) {
  P = argc > 1 ? atoi(argv[1]) : 5; NM = P*P*P*P; IDM = enc(1,0,0,1);
  for (int m = 0; m < NM; m++) { int a,b,c,d; dec(m,&a,&b,&c,&d); mdet[m] = md(a*d-b*c); }
  for (int m = 0; m < NM; m++) for (int n = 0; n < NM; n++) { int a,b,c,d,e,f,g,h; dec(m,&a,&b,&c,&d); dec(n,&e,&f,&g,&h); msub[m][n] = enc(md(a-e),md(b-f),md(c-g),md(d-h)); }
  int cand[625], nc = 0; for (int m = 0; m < NM; m++) if (mdet[m] && mdet[msub[m][IDM]]) cand[nc++] = m;
  long ng = 0; g_t *G = NULL; long cap = 0;
  for (int i = 0; i < nc; i++) for (int j = 0; j < nc; j++) if (j != i && mdet[msub[cand[i]][cand[j]]])
    for (int k = 0; k < nc; k++) if (k != i && k != j && mdet[msub[cand[i]][cand[k]]] && mdet[msub[cand[j]][cand[k]]]) {
      if (ng == cap) { cap = cap ? 2*cap : 1 << 20; G = realloc(G, sizeof(g_t)*cap); }
      G[ng].m[0] = IDM; G[ng].m[1] = cand[i]; G[ng].m[2] = cand[j]; G[ng].m[3] = cand[k]; ng++; }
  int q = P*P;
  printf("p = %d: Kandidatenmatrizen %d; mit den 5 Ankern vertraegliche Graphen (I,A,B,C): %ld\n", P, nc, ng);
  if (P == 3) { long np = 0; for (long a = 0; a < ng; a++) for (long b = a+1; b < ng; b++) np += pair_ok(&G[a], &G[b]);
    printf("  vertraegliche Paare (exakt): %ld\n", np); }
  else { long tr = 0, ok = 0; uint64_t s = 88172645463325252ULL;   /* xorshift, fester Startwert */
    for (long t = 0; t < 2000000; t++) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; long a = s % ng; s ^= s << 13; s ^= s >> 7; s ^= s << 17; long b = s % ng;
      if (a == b) continue; tr++; ok += pair_ok(&G[a], &G[b]); }
    double dens = (double)ok/tr;
    printf("  Paardichte (Stichprobe %ld Paare, fester Startwert): %.5f -> ca. %.3e vertraegliche Paare\n", tr, dens, dens*ng*(ng-1)/2.0); }
  /* Zahl der Normalformen des RS-Codes: (q+1)q(q-1)(q-2)(q-3) * |GL_2(p)| / |Stab_{GL(8,p)}(RS)| */
  long gl2 = (long)(P*P-1)*(P*P-P);
  long stab = (long)(q*q*q-q)*(q-1)*2;   /* PGL(2,q) x F_q^* x Gal(F_q/F_p): Stabilisator der RS-Geraden in GL(8,p) */
  long ordered = (long)(q+1)*q*(q-1)*(q-2)*(q-3);
  printf("  RS-Normalformen: %ld * %ld / %ld = %.2f\n", ordered, gl2, stab, (double)ordered*gl2/stab);
  printf("  (q-4) = %d Graphen je Normalform\n", q-4);
  return 0; }
