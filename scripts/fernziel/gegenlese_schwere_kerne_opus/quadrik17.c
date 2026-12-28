/* Gegenlese Nachtrag 332 §5.2 (Opus), unabhaengig von Dots disc.c.
 * Liest die 60 Sekantennormalen (normals17.txt aus p17_zert.py).
 * Durchlaeuft ALLE 17^6 - 1 Koeffizientenvektoren (keine projektive Normierung) der
 * ternaeren Quadrik q = c0 X^2 + c1 Y^2 + c2 Z^2 + c3 XY + c4 XZ + c5 YZ und
 *  (i)  zaehlt direkt die q, deren Werte an allen Normalen Quadrate in F_17 sind
 *       (0 eingeschlossen), aufgeschluesselt nach Rang (Gauss-Elimination mod 17);
 *  (ii) zaehlt projektive Klassen mit gleichem quadratischen Charakter aller
 *       Nichtnullwerte (= Dots Kriterium), als Anzahl/16.
 * Kontrolle: dasselbe mit nur den ersten zwei Normalen der Form (1,x,y).
 * Erwartung (i) volle Liste: nur Rang 1, genau 307 * 8 = 2456 Vektoren (c * l^2, c Quadrat). */
#include <stdio.h>
#include <stdlib.h>
#define P 17
static int nx[64][3], nn, issq[P];
static int md(long v) { v %= P; return (int)(v < 0 ? v + P : v); }
static int inv(int a) { for (int b = 1; b < P; b++) if (a * b % P == 1) return b; return 0; }
static int rank3(const int c[6]) {
  int h = inv(2);
  int M[3][3] = {{c[0], md(c[3] * h), md(c[4] * h)},
                 {md(c[3] * h), c[1], md(c[5] * h)},
                 {md(c[4] * h), md(c[5] * h), c[2]}};
  int r = 0;
  for (int col = 0; col < 3 && r < 3; col++) {
    int piv = -1;
    for (int i = r; i < 3; i++) if (M[i][col]) { piv = i; break; }
    if (piv < 0) continue;
    for (int j = 0; j < 3; j++) { int t = M[r][j]; M[r][j] = M[piv][j]; M[piv][j] = t; }
    int iv = inv(M[r][col]);
    for (int i = 0; i < 3; i++) if (i != r && M[i][col]) {
      int f = M[i][col] * iv % P;
      for (int j = 0; j < 3; j++) M[i][j] = md(M[i][j] - f * M[r][j]);
    }
    r++;
  }
  return r;
}
static void scan(int *idx, int m, const char *tag) {
  long sqv[4] = {0}, uni[4] = {0};
  int c[6];
  long total = 0;
  for (long code = 1; code < 24137569L; code++) { /* 17^6 */
    long t = code;
    for (int k = 0; k < 6; k++) { c[k] = (int)(t % P); t /= P; }
    total++;
    int allsq = 1, chs = 0, chn = 0;
    for (int i = 0; i < m; i++) {
      int x = nx[idx[i]][0], y = nx[idx[i]][1], z = nx[idx[i]][2];
      int v = md((long)c[0] * x * x + c[1] * y * y + c[2] * z * z + c[3] * x * y + c[4] * x * z + c[5] * y * z);
      if (v) { if (issq[v]) chs = 1; else { chn = 1; allsq = 0; } }
      if (chs && chn) break;
    }
    if (!(chs && chn)) {
      int r = rank3(c);
      uni[r]++;
      if (allsq) sqv[r]++;
    }
  }
  printf("%s: Normalen=%d Vektoren=%ld | quadratwertig nach Rang 1/2/3: %ld %ld %ld | "
         "projektive Klassen mit einheitlichem Charakter nach Rang 1/2/3: %ld %ld %ld (Summe %ld)\n",
         tag, m, total, sqv[1], sqv[2], sqv[3], uni[1] / 16, uni[2] / 16, uni[3] / 16,
         (uni[1] + uni[2] + uni[3]) / 16);
  for (int r = 1; r <= 3; r++) if (uni[r] % 16) { printf("Fehler: Klassenzahl\n"); exit(1); }
}
int main(void) {
  for (int i = 1; i < P; i++) issq[i * i % P] = 1;
  while (nn < 64 && scanf("%d %d %d", &nx[nn][0], &nx[nn][1], &nx[nn][2]) == 3) nn++;
  if (nn != 60) { printf("Fehler: %d Normalen\n", nn); return 1; }
  int all[60], two[2], k = 0;
  for (int i = 0; i < 60; i++) all[i] = i;
  for (int i = 0; i < 60 && k < 2; i++) if (nx[i][0] == 1) two[k++] = i;
  scan(all, 60, "voll");
  printf("Kontrollpaar (%d,%d,%d) (%d,%d,%d)\n", nx[two[0]][0], nx[two[0]][1], nx[two[0]][2],
         nx[two[1]][0], nx[two[1]][1], nx[two[1]][2]);
  scan(two, 2, "Kontrolle");
  return 0;
}
