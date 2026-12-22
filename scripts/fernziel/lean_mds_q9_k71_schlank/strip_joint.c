/* strip_joint.c -- Streifentest als EINE exakte Ueberdeckung mit Labels (Messung fuer das Lean-Zertifikat).
 *
 * Aufruf: strip_joint <spalte i> <symbol a> [--limit N] [--count]   (stdin: X, 81 Zeilen x 6 Symbole)
 * Wie strip_dlx.c (Normierung B_c = (c,c,c,c,c), Kandidaten mit (A) verschiedenen Eintraegen und
 * (B) <= 2 Uebereinstimmungen mit jedem Aussenwort von X), aber Zeilen sind Paare (Wort w, Label s), s = 1..8.
 * Elemente: (1) Paare (j<k, u != v) auf J: 720, genau einmal; (2) (s, j, v): Label s hat in Spalte j das Symbol v
 *   genau einmal (8*5*9 = 360). Jede Zeile deckt 10 + 5 = 15 Elemente.
 * Symmetriebrechung (Umbenennung der Labels 1..8): die 8 Aussenwoerter mit w_0 = 0 haben paarweise verschiedene
 * w_1 in {1..8}; das Wort mit w_0 = 0, w_1 = v bekommt Label s = v. Also: Zeile (w,s) mit w_0 = 0 nur fuer s = w_1.
 * Ausgabe: Loesungen (= Streifen bis auf Labelnamen), Suchknoten, Kandidatenzahl.
 * Spaltenwahl: Element mit den wenigsten verbleibenden Zeilen (erstes bei Gleichstand).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define NI 1080
#define MAXR (15120 * 8)
#define MAXN (MAXR * 15 + NI + 2)
static int L_[MAXN], R_[MAXN], U_[MAXN], D_[MAXN], C_[MAXN], S_[NI + 2];
static int nn;
static long long nodes = 0, nsol = 0, limit = -1;
static int maxdepth = 0, depth = 0;
static long long nodes_at[80];

static void cover(int c) {
  L_[R_[c]] = L_[c]; R_[L_[c]] = R_[c];
  for (int i = D_[c]; i != c; i = D_[i])
    for (int j = R_[i]; j != i; j = R_[j]) { U_[D_[j]] = U_[j]; D_[U_[j]] = D_[j]; S_[C_[j]]--; }
}
static void uncover(int c) {
  for (int i = U_[c]; i != c; i = U_[i])
    for (int j = L_[i]; j != i; j = L_[j]) { S_[C_[j]]++; U_[D_[j]] = j; D_[U_[j]] = j; }
  L_[R_[c]] = c; R_[L_[c]] = c;
}
static void search(void) {
  nodes++; if (depth < 80) nodes_at[depth]++;
  if (limit >= 0 && nodes > limit) return;
  if (R_[0] == 0) { nsol++; return; }
  int c = R_[0], best = S_[c];
  for (int j = R_[c]; j != 0; j = R_[j]) if (S_[j] < best) { best = S_[j]; c = j; }
  if (best == 0) return;
  cover(c);
  for (int r = D_[c]; r != c; r = D_[r]) {
    for (int j = R_[r]; j != r; j = R_[j]) cover(C_[j]);
    depth++; if (depth > maxdepth) maxdepth = depth;
    search();
    depth--;
    for (int j = L_[r]; j != r; j = L_[j]) uncover(C_[j]);
  }
  uncover(c);
}
static int row_first;
static void add_node(int c) {
  int x = nn++;
  C_[x] = c; S_[c]++;
  U_[x] = U_[c]; D_[x] = c; D_[U_[c]] = x; U_[c] = x;
  if (row_first < 0) { row_first = x; L_[x] = R_[x] = x; }
  else { L_[x] = L_[row_first]; R_[x] = row_first; R_[L_[row_first]] = x; L_[row_first] = x; }
}

int main(int argc, char **argv) {
  int X[81][6], I = atoi(argv[1]), A = atoi(argv[2]);
  for (int k = 3; k < argc; k++) if (!strcmp(argv[k], "--limit")) limit = atoll(argv[k + 1]);
  for (int r = 0; r < 81; r++) for (int c = 0; c < 6; c++) if (scanf("%d", &X[r][c]) != 1) return 2;
  int J[5], nj = 0, f[5][9], outer[72][5], no = 0, nb = 0;
  for (int c = 0; c < 6; c++) if (c != I) J[nj++] = c;
  memset(f, -1, sizeof f);
  for (int r = 0; r < 81; r++) if (X[r][I] == A) { for (int k = 0; k < 5; k++) f[k][X[r][J[k]]] = nb; nb++; }
  if (nb != 9) return 3;
  for (int r = 0; r < 81; r++) if (X[r][I] != A) { for (int k = 0; k < 5; k++) outer[no][k] = f[k][X[r][J[k]]]; no++; }
  int pk[5][5], p = 0;
  for (int k = 0; k < 5; k++) for (int l = k + 1; l < 5; l++) pk[k][l] = p++;
  /* Kopf: Elemente 1..NI (Paare: 1 + pk*72 + Rang von (u,v) mit u != v; Labels: 721 + (s-1)*45 + j*9 + v) */
  L_[0] = R_[0] = 0;
  for (int c = 1; c <= NI; c++) {
    U_[c] = D_[c] = c; C_[c] = c; S_[c] = 0;
    R_[L_[0]] = c; L_[c] = L_[0]; R_[c] = 0; L_[0] = c;
  }
  nn = NI + 1;
  int ncand = 0, w[5];
  for (w[0] = 0; w[0] < 9; w[0]++) for (w[1] = 0; w[1] < 9; w[1]++) for (w[2] = 0; w[2] < 9; w[2]++)
  for (w[3] = 0; w[3] < 9; w[3]++) for (w[4] = 0; w[4] < 9; w[4]++) {
    int ok = 1;
    for (int k = 0; k < 5 && ok; k++) for (int l = k + 1; l < 5; l++) if (w[k] == w[l]) { ok = 0; break; }
    for (int m = 0; m < no && ok; m++) { int ag = 0; for (int k = 0; k < 5; k++) ag += (w[k] == outer[m][k]); if (ag > 2) ok = 0; }
    if (!ok) continue;
    ncand++;
    for (int s = 1; s <= 8; s++) {
      if (w[0] == 0 && s != w[1]) continue;
      row_first = -1;
      for (int k = 0; k < 5; k++) for (int l = k + 1; l < 5; l++) {
        int u = w[k], v = w[l], rk = u * 8 + (v < u ? v : v - 1);
        add_node(1 + pk[k][l] * 72 + rk);
      }
      for (int j = 0; j < 5; j++) add_node(721 + (s - 1) * 45 + j * 9 + w[j]);
    }
  }
  search();
  printf("JOINT i=%d a=%d kandidaten=%d loesungen=%lld knoten=%lld tiefe=%d%s\n", I, A, ncand, nsol, nodes, maxdepth,
         (limit >= 0 && nodes > limit) ? " ABGEBROCHEN" : "");
  return 0;
}
