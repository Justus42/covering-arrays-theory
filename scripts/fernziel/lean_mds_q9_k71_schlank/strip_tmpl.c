/* strip_tmpl.c -- Zweitprogramm: alle Streifen S(i,a) vom Typ Y zu einer alten Schicht X (unabhaengig von stripe.cpp).
 *
 * Aufruf: strip_tmpl X.txt i a Y.txt
 *   X.txt, Y.txt: je 81 Zeilen mit 6 Symbolen 0..8 ((6,9^2,5)-Codes).
 * Gesucht: alle zu Y aequivalenten (6,9^2,5)-Codes S auf den Spalten J (die 5 Spalten != i von X) und einer
 * neuen Labelspalte, deren Schicht Label = 0 genau die 9 Basiswoerter {x|_J : x in X, x_i = a} ist und deren
 * Aussenwoerter mit jedem Aussenwort von X (x_i != a) auf J hoechstens 2-mal uebereinstimmen.
 * Methode: Eine Aequivalenz phi: Y -> S bildet eine Markierung (Spalte c, Symbol s) von Y auf die Basisschicht ab
 * (54 Markierungen), die uebrigen 5 Spalten von Y bijektiv auf J (120 Reihenfolgen) und die 9 Woerter der
 * Schicht L = {y : y_c = s} bijektiv auf die Basiswoerter (sigma, 9!). Weil L in jeder Spalte alle Symbole hat,
 * sind damit alle Symbolabbildungen der Spalten J festgelegt; die Labels der Aussenschichten sind frei (Klassen).
 * Suche: sigma Wort fuer Wort; Abbruch, sobald ein Aussenwort von S mit einem Aussenwort von X in 3 bereits
 * festgelegten Positionen uebereinstimmt.
 * Ausgabe: jeder gefundene Streifen einmal (Duplikate per Hash entfernt) als eine Zeile:
 *   81 Woerter, je 5 Symbole (Originalsymbole von X in Spaltenfolge J) + Gruppe; Basis zuerst (Gruppe 0),
 *   Aussengruppen in der Reihenfolge der Schichten von Y (Gruppennummer = Rang des Y-Symbols != s).
 *   Die Kanonisierung (Mengen von Gruppen) macht das Python-Skript.
 * stderr: Knotenzahl, Zahl der Treffer (mit Vielfachheit).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int X[81][6], Y[81][6];
static int I, A, J[5], f[5][9], finv[5][9];
static int xo[72][5];           /* Aussenwoerter von X, normiert */
static int ell[81][6];          /* ell[y][col] = Index (0..8) des L-Wortes mit gleichem Symbol in Spalte col */
static int outerY[72], nouterY;
static int ord[5];              /* Spalten von Y in Reihenfolge der Spalten J */
static int sigma[9], usedv[9];
static long long nodes = 0, hits = 0;
static FILE *out;

static int read81(const char *fn, int M[81][6]) {
  FILE *F = fopen(fn, "r"); if (!F) return 0;
  for (int r = 0; r < 81; r++) for (int c = 0; c < 6; c++) if (fscanf(F, "%d", &M[r][c]) != 1) return 0;
  fclose(F); return 1;
}

/* Pruefe: kein Aussenwort von Y (unter der partiellen sigma) hat >= 3 feste Uebereinstimmungen mit einem xo */
static int touch[9][72], ntouch[9];
static int ok_partial(int l0) {
  for (int q = 0; q < ntouch[l0]; q++) {
    int y = outerY[touch[l0][q]], v[5];
    for (int k = 0; k < 5; k++) { int l = ell[y][ord[k]]; v[k] = sigma[l]; }  /* -1 falls offen */
    for (int m = 0; m < 72; m++) {
      int ag = 0;
      for (int k = 0; k < 5; k++) if (v[k] >= 0 && v[k] == xo[m][k]) ag++;
      if (ag > 2) return 0;
    }
  }
  return 1;
}

/* Duplikate: kanonischer Schluessel = Aussengruppen als sortierte Mengen kodierter Woerter, Gruppen sortiert */
#define MAXK 4096
static int keys[MAXK][72], nkeys = 0;
static int cmpint(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }
static int cmpgrp(const void *a, const void *b) { return memcmp(a, b, 9 * sizeof(int)) ; }
static void emit(int c, int s) {
  hits++;
  int key[8][9], g0 = 0;
  for (int sym = 0; sym < 9; sym++) if (sym != s) {
    int n = 0;
    for (int y = 0; y < 81; y++) if (Y[y][c] == sym) {
      int h = 0; for (int k = 0; k < 5; k++) h = h * 9 + sigma[ell[y][ord[k]]];
      key[g0][n++] = h;
    }
    qsort(key[g0], 9, sizeof(int), cmpint); g0++;
  }
  /* Gruppen nach erstem Element sortieren (disjunkte Gruppen -> eindeutig) */
  for (int a = 0; a < 8; a++) for (int b = a + 1; b < 8; b++) if (key[b][0] < key[a][0]) {
    int t[9]; memcpy(t, key[a], sizeof t); memcpy(key[a], key[b], sizeof t); memcpy(key[b], t, sizeof t);
  }
  for (int k = 0; k < nkeys; k++) if (!memcmp(keys[k], key, sizeof key)) return;
  if (nkeys >= MAXK) { fprintf(stderr, "MAXK\n"); exit(5); }
  memcpy(keys[nkeys++], key, sizeof key);
  /* Basis */
  for (int b = 0; b < 9; b++) { for (int k = 0; k < 5; k++) fprintf(out, "%d ", finv[k][b]); fprintf(out, "0 "); }
  int g = 0;
  for (int sym = 0; sym < 9; sym++) if (sym != s) {
    g++;
    for (int y = 0; y < 81; y++) if (Y[y][c] == sym) {
      for (int k = 0; k < 5; k++) fprintf(out, "%d ", finv[k][sigma[ell[y][ord[k]]]]);
      fprintf(out, "%d ", g);
    }
  }
  fprintf(out, "\n");
}

static void dfs(int l, int c, int s) {
  nodes++;
  if (l > 0 && !ok_partial(l - 1)) return;
  if (l == 9) { emit(c, s); return; }
  for (int v = 0; v < 9; v++) if (!usedv[v]) {
    usedv[v] = 1; sigma[l] = v;
    dfs(l + 1, c, s);
    usedv[v] = 0; sigma[l] = -1;
  }
}

int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: strip_tmpl X i a Y\n"); return 1; }
  if (!read81(argv[1], X) || !read81(argv[4], Y)) return 2;
  I = atoi(argv[2]); A = atoi(argv[3]); out = stdout;
  int nj = 0; for (int c = 0; c < 6; c++) if (c != I) J[nj++] = c;
  memset(f, -1, sizeof f);
  int nb = 0;
  for (int r = 0; r < 81; r++) if (X[r][I] == A) {
    for (int k = 0; k < 5; k++) { f[k][X[r][J[k]]] = nb; finv[k][nb] = X[r][J[k]]; }
    nb++;
  }
  if (nb != 9) return 3;
  int no = 0;
  for (int r = 0; r < 81; r++) if (X[r][I] != A) { for (int k = 0; k < 5; k++) xo[no][k] = f[k][X[r][J[k]]]; no++; }
  for (int c = 0; c < 6; c++) for (int s = 0; s < 9; s++) {
    int Lw[9], nl = 0;
    for (int y = 0; y < 81; y++) if (Y[y][c] == s) Lw[nl++] = y;
    for (int y = 0; y < 81; y++) for (int col = 0; col < 6; col++) {
      ell[y][col] = -1;
      if (col == c) continue;
      for (int l = 0; l < 9; l++) if (Y[Lw[l]][col] == Y[y][col]) ell[y][col] = l;
    }
    nouterY = 0; for (int y = 0; y < 81; y++) if (Y[y][c] != s) outerY[nouterY++] = y;
    int cols[5], m = 0; for (int col = 0; col < 6; col++) if (col != c) cols[m++] = col;
    /* alle 120 Reihenfolgen */
    int p[5] = {0, 1, 2, 3, 4};
    for (int perm = 0; perm < 120; perm++) {
      for (int k = 0; k < 5; k++) ord[k] = cols[p[k]];
      for (int l = 0; l < 9; l++) {
        ntouch[l] = 0;
        for (int t = 0; t < nouterY; t++) for (int k = 0; k < 5; k++) if (ell[outerY[t]][ord[k]] == l) { touch[l][ntouch[l]++] = t; break; }
      }
      for (int l = 0; l < 9; l++) { sigma[l] = -1; usedv[l] = 0; }
      dfs(0, c, s);
      /* naechste Permutation (lexikographisch) */
      int i = 3; while (i >= 0 && p[i] > p[i + 1]) i--;
      if (i < 0) break;
      int j = 4; while (p[j] < p[i]) j--;
      int t = p[i]; p[i] = p[j]; p[j] = t;
      for (int a = i + 1, b = 4; a < b; a++, b--) { t = p[a]; p[a] = p[b]; p[b] = t; }
    }
  }
  fprintf(stderr, "TMPL i=%d a=%d knoten=%lld treffer=%lld verschieden=%d\n", I, A, nodes, hits, nkeys);
  return 0;
}
