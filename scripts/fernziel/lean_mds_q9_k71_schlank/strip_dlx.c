/* strip_dlx.c -- typfreie Streifensuche (Zweitweg zu Dots stripe.cpp, ohne Vorlagen aus dem 96er-Katalog).
 *
 * Eingabe (stdin): 81 Zeilen mit je 6 Symbolen 0..8, ein (6,9^2,5)-Code X (alte Schicht zum neuen Symbol 0).
 * Aufruf: strip_dlx <spalte i> <symbol a> [--print] [--nolabel]
 *
 * Streifen S(i,a) einer hypothetischen Erweiterung C (7 Spalten, Staerke 3, X = Schicht c_6 = 0):
 *   Woerter von C mit c_i = a, Spalte i gestrichen. S ist ein (6,9^2,5)-Code auf den 5 freien alten
 *   Spalten J und der neuen Spalte 6. Seine Schicht c_6 = 0 sind die 9 Basiswoerter B_c (x in X, x_i = a).
 * Normierung: je freie Spalte j die Symbolabbildung f_j(B_c[j]) = c, also B_c = (c,c,c,c,c).
 * Notwendig fuer jedes Aussenwort w (c_6 != 0) von S (in normierter Form):
 *   (A) w hat 5 paarweise verschiedene Eintraege (sonst Paar doppelt mit einem Basiswort);
 *   (B) Uebereinstimmung von w mit jedem Aussenwort x von X (x_i != a) auf J hoechstens 2
 *       (C hat Mindestabstand 5, Spalte i und 6 verschieden).
 * Die 72 Aussenwoerter ueberdecken jedes Paar (j<k, u != v) genau einmal (720 Elemente): exakte Ueberdeckung.
 * Danach Faerbung: Zerlegung der 72 Woerter in 8 Parallelklassen zu 9 Woertern (je Spalte alle Symbole),
 * das sind die Schichten c_6 = 1..8 (Namen frei). Gezaehlt werden Zerlegungen als ungeordnete Mengen.
 * Ausgabe: Zahl der Ueberdeckungen, Zahl der Streifen (Ueberdeckung + Zerlegung), Suchknoten.
 * Mit --print: jeder Streifen als 81 Woerter in ORIGINALSYMBOLEN von X (Spalten J, dann Label 0..8).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int X[81][6], I, A, J[5], f[5][9], finv[5][9];
static int outer[72][5], nouter;
static int cand[15120][5], ncand;
static int pk[5][5];
/* DLX */
#define MAXN (15120*10 + 800)
static int L[MAXN], R[MAXN], U[MAXN], D[MAXN], C[MAXN], ROW[MAXN], S[820];
static int nn;
static long long nodes = 0, ncover = 0, nstrips = 0, nlabelnodes = 0;
static int sol[72], depth = 0, doprint = 0, nolabel = 0;
static long long limit = -1;
static int dropc = -1;

static int item(int k, int l, int u, int v) { return 1 + pk[k][l] * 81 + u * 9 + v; } /* 1..810 */

static void cover(int c) {
  L[R[c]] = L[c]; R[L[c]] = R[c];
  for (int i = D[c]; i != c; i = D[i])
    for (int j = R[i]; j != i; j = R[j]) { U[D[j]] = U[j]; D[U[j]] = D[j]; S[C[j]]--; }
}
static void uncover(int c) {
  for (int i = U[c]; i != c; i = U[i])
    for (int j = L[i]; j != i; j = L[j]) { S[C[j]]++; U[D[j]] = j; D[U[j]] = j; }
  L[R[c]] = c; R[L[c]] = c;
}

/* Faerbung */
static int used[72], cls[72];
static long long label_enum_print(int nclass);
static void print_strip(void) {
  /* Basiswoerter Label 0, dann Klassen 1..8 */
  for (int c = 0; c < 9; c++) {
    for (int k = 0; k < 5; k++) printf("%d ", finv[k][c]);
    printf("0\n");
  }
  for (int g = 0; g < 8; g++)
    for (int w = 0; w < 72; w++) if (cls[w] == g) {
      for (int k = 0; k < 5; k++) printf("%d ", finv[k][cand[sol[w]][k]]);
      printf("%d\n", g + 1);
    }
  printf("--\n");
}

static void search(void) {
  nodes++;
  if (limit >= 0 && nodes > limit) return;
  if (R[0] == 0) {
    ncover++;
    if (nolabel) return;
    memset(used, 0, sizeof used);
    nstrips += label_enum_print(0);
    return;
  }
  int c = R[0], best = S[c];
  for (int j = R[c]; j != 0; j = R[j]) if (S[j] < best) { best = S[j]; c = j; }
  if (best == 0) return;
  cover(c);
  for (int r = D[c]; r != c; r = D[r]) {
    sol[depth++] = ROW[r];
    for (int j = R[r]; j != r; j = R[j]) cover(C[j]);
    search();
    for (int j = L[r]; j != r; j = L[j]) uncover(C[j]);
    depth--;
  }
  uncover(c);
}

/* Variante mit Ausgabe jeder Zerlegung (rekursiv, klein) */
static long long label_enum_print(int nclass) {
  nlabelnodes++;
  int first = -1;
  for (int i = 0; i < 72; i++) if (!used[i]) { first = i; break; }
  if (first < 0) { if (doprint) print_strip(); return 1; }
  long long tot = 0;
  int memb[9], nm = 1, vals[9], nv = 0, choice[10];
  memb[0] = first; used[first] = 1;
  for (int v = 0; v < 9; v++) if (v != cand[sol[first]][0]) vals[nv++] = v;
  int lvl = 0; choice[0] = -1;
  while (lvl >= 0) {
    if (lvl == nv) {
      for (int m = 0; m < nm; m++) cls[memb[m]] = nclass;
      tot += label_enum_print(nclass + 1);
      lvl--; if (lvl >= 0) { used[memb[nm - 1]] = 0; nm--; }
      continue;
    }
    int found = 0;
    for (int w = choice[lvl] + 1; w < 72; w++) {
      if (used[w] || cand[sol[w]][0] != vals[lvl]) continue;
      int ok = 1;
      for (int m = 0; m < nm && ok; m++)
        for (int c = 0; c < 5; c++) if (cand[sol[w]][c] == cand[sol[memb[m]]][c]) { ok = 0; break; }
      if (!ok) continue;
      choice[lvl] = w; used[w] = 1; memb[nm++] = w; lvl++; if (lvl < 10) choice[lvl] = -1; found = 1; break;
    }
    if (!found) { lvl--; if (lvl >= 0) { used[memb[nm - 1]] = 0; nm--; } }
  }
  used[first] = 0;
  return tot;
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "usage\n"); return 1; }
  I = atoi(argv[1]); A = atoi(argv[2]);
  for (int k = 3; k < argc; k++) {
    if (!strcmp(argv[k], "--print")) doprint = 1;
    if (!strcmp(argv[k], "--nolabel")) nolabel = 1;
    if (!strcmp(argv[k], "--limit") && k + 1 < argc) limit = atoll(argv[k + 1]);
    if (!strcmp(argv[k], "--drop") && k + 1 < argc) { dropc = atoi(argv[k + 1]); nolabel = 1; }
  }
  for (int r = 0; r < 81; r++) for (int c = 0; c < 6; c++) if (scanf("%d", &X[r][c]) != 1) return 2;
  int nj = 0; for (int c = 0; c < 6; c++) if (c != I) J[nj++] = c;
  memset(f, -1, sizeof f);
  int nb = 0;
  for (int r = 0; r < 81; r++) if (X[r][I] == A) {
    for (int k = 0; k < 5; k++) { if (f[k][X[r][J[k]]] != -1) return 3; f[k][X[r][J[k]]] = nb; finv[k][nb] = X[r][J[k]]; }
    nb++;
  }
  if (nb != 9) return 4;
  nouter = 0;
  for (int r = 0; r < 81; r++) if (X[r][I] != A) { for (int k = 0; k < 5; k++) outer[nouter][k] = f[k][X[r][J[k]]]; nouter++; }
  int p = 0; for (int k = 0; k < 5; k++) for (int l = k + 1; l < 5; l++) pk[k][l] = p++;
  /* Kandidaten */
  ncand = 0;
  int w[5];
  for (w[0] = 0; w[0] < 9; w[0]++) for (w[1] = 0; w[1] < 9; w[1]++) for (w[2] = 0; w[2] < 9; w[2]++)
  for (w[3] = 0; w[3] < 9; w[3]++) for (w[4] = 0; w[4] < 9; w[4]++) {
    int ok = 1;
    if (dropc >= 0 && w[dropc] != 0) continue;   /* Teilstreifen: Spalte dropc unbenutzt (fest 0) */
    for (int k = 0; k < 5 && ok; k++) for (int l = k + 1; l < 5; l++) if (k != dropc && l != dropc && w[k] == w[l]) { ok = 0; break; }
    for (int m = 0; m < nouter && ok; m++) {
      int ag = 0; for (int k = 0; k < 5; k++) if (k != dropc) ag += (w[k] == outer[m][k]);
      if (ag > 2) ok = 0;
    }
    if (ok) { memcpy(cand[ncand], w, sizeof w); ncand++; }
  }
  /* DLX aufbauen: Elemente 1..810 (u == v Elemente bleiben ungenutzt und werden nicht eingehaengt) */
  int nitems = 810;
  /* Kopfzeile nur fuer u != v */
  int prev = 0; L[0] = R[0] = 0;
  for (int c = 1; c <= nitems; c++) { U[c] = D[c] = c; C[c] = c; S[c] = 0; }
  for (int k = 0; k < 5; k++) for (int l = k + 1; l < 5; l++) for (int u = 0; u < 9; u++) for (int v = 0; v < 9; v++)
    if (u != v && k != dropc && l != dropc) { int c = item(k, l, u, v); R[prev] = c; L[c] = prev; prev = c; }
  R[prev] = 0; L[0] = prev;
  nn = nitems + 1;
  for (int r = 0; r < ncand; r++) {
    int firstn = -1, last = -1;
    for (int k = 0; k < 5; k++) for (int l = k + 1; l < 5; l++) {
      if (k == dropc || l == dropc) continue;
      int c = item(k, l, cand[r][k], cand[r][l]);
      int x = nn++;
      C[x] = c; ROW[x] = r; S[c]++;
      U[x] = U[c]; D[x] = c; D[U[c]] = x; U[c] = x;
      if (firstn < 0) { firstn = x; L[x] = R[x] = x; }
      else { L[x] = last; R[x] = firstn; R[last] = x; L[firstn] = x; }
      last = x;
    }
  }
  search();
  fprintf(doprint ? stderr : stdout,
          "STRIP i=%d a=%d kandidaten=%d ueberdeckungen=%lld streifen=%lld knoten=%lld faerbknoten=%lld%s\n",
          I, A, ncand, ncover, nstrips, nodes, nlabelnodes, (limit >= 0 && nodes > limit) ? " ABGEBROCHEN" : "");
  return 0;
}
