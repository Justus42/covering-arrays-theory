/* Boegen der Form in einer Translationsebene der Ordnung q <= 64 (gegeben als Datei
   von ebene.py).  Fuer ein verborgenes Klassenpaar {a,b} zaehlt das Programm alle
   Auswahlen je einer Geraden aus den q-1 sichtbaren Klassen, keine drei kopunktal,
   bei denen die Geraden der ersten beiden sichtbaren Klassen durch den Ursprung gehen
   (= Zahl der Boegen der Form modulo Translationen).
   Vorwaertspruefung, dynamische Klassenwahl (kleinste Restdomaene).
   Aufruf: ./bogen datei [paarindex]   (ohne Index: alle Paare der Datei)
   Nur C-Standardbibliothek. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int q, nk, nvis;
static int *lineof;          /* lineof[j*q*q + P] */
static int *pts;             /* pts[(j*q + l)*q + k] */
static int vis[128];
static unsigned char cnt[64 * 64];
static uint64_t avail[64 + 1][128];
static int used[128];
static long long anz, knoten;
static int *hom;             /* Homothetie mit Erzeuger von GF(p)^*, Punktpermutation */
static int ordh;             /* p - 1 */

static void dfs(int tiefe, int lvl) {
  knoten++;
  if (tiefe == nvis) { anz++; return; }
  int best = -1, bc = 99;
  for (int i = 0; i < nvis; i++) {
    if (used[i]) continue;
    int c = __builtin_popcountll(avail[lvl][i]);
    if (c < bc) { bc = c; best = i; if (c == 0) return; }
  }
  int j = vis[best];
  uint64_t m = avail[lvl][best];
  used[best] = 1;
  while (m) {
    int l = __builtin_ctzll(m); m &= m - 1;
    memcpy(avail[lvl + 1], avail[lvl], sizeof(uint64_t) * nvis);
    int *pp = pts + ((size_t)j * q + l) * q;
    for (int k = 0; k < q; k++) {
      int P = pp[k];
      if (cnt[P] == 1) {
        for (int i = 0; i < nvis; i++)
          if (!used[i]) avail[lvl + 1][i] &= ~(1ULL << lineof[(size_t)vis[i] * q * q + P]);
      }
      cnt[P]++;
    }
    dfs(tiefe + 1, lvl + 1);
    for (int k = 0; k < q; k++) cnt[pp[k]]--;
  }
  used[best] = 0;
}

int main(int argc, char **argv) {
  if (argc < 2) { fprintf(stderr, "Aufruf: bogen datei [paar]\n"); return 2; }
  FILE *f = fopen(argv[1], "r");
  if (!f || fscanf(f, "%d %d", &q, &nk) != 2) return 2;
  if (q > 64 || nk != q + 1) return 2;
  lineof = malloc(sizeof(int) * nk * q * q);
  pts = malloc(sizeof(int) * nk * q * q);
  int *fill = calloc(nk * q, sizeof(int));
  for (int j = 0; j < nk; j++)
    for (int P = 0; P < q * q; P++) {
      int l; if (fscanf(f, "%d", &l) != 1) return 2;
      lineof[j * q * q + P] = l;
      pts[(j * q + l) * q + fill[j * q + l]++] = P;
    }
  for (int i = 0; i < nk * q; i++) if (fill[i] != q) { fprintf(stderr, "Datei kaputt\n"); return 2; }
  if (fscanf(f, "%d", &ordh) != 1) return 2;
  hom = malloc(sizeof(int) * q * q);
  for (int P = 0; P < q * q; P++) if (fscanf(f, "%d", &hom[P]) != 1) return 2;
  int np; if (fscanf(f, "%d", &np) != 1) return 2;
  int nur = argc > 2 ? atoi(argv[2]) : -1;
  for (int z = 0; z < np; z++) {
    int a, b, gr; if (fscanf(f, "%d %d %d", &a, &b, &gr) != 3) return 2;
    if (nur >= 0 && z != nur) continue;
    nvis = 0;
    for (int j = 0; j < nk; j++) if (j != a && j != b) vis[nvis++] = j;
    memset(cnt, 0, sizeof cnt); memset(used, 0, sizeof used);
    for (int i = 0; i < nvis; i++) avail[0][i] = (q == 64) ? ~0ULL : ((1ULL << q) - 1);
    anz = knoten = 0;
    /* erste zwei sichtbare Klassen: Gerade 0 (durch den Ursprung) */
    for (int s = 0; s < 2; s++) {
      int j = vis[s]; int *pp = pts + ((size_t)j * q + 0) * q;
      used[s] = 1;
      for (int k = 0; k < q; k++) {
        int P = pp[k];
        if (cnt[P] == 1)
          for (int i = 0; i < nvis; i++)
            if (!used[i]) avail[0][i] &= ~(1ULL << lineof[(size_t)vis[i] * q * q + P]);
        cnt[P]++;
      }
    }
    /* dritte sichtbare Klasse: nur Bahnvertreter unter den Homothetien (frei auf den
       q-1 Geraden nicht durch 0), Gewicht p-1 */
    {
      int j = vis[2]; uint64_t m = avail[0][2], rest = m; long long summe = 0, kn = 0;
      memcpy(avail[1], avail[0], sizeof(uint64_t) * nvis);
      used[2] = 1;
      while (rest) {
        int l = __builtin_ctzll(rest);
        /* Bahn von l entfernen */
        int l2 = l, len = 0;
        do { rest &= ~(1ULL << l2); len++;
             l2 = lineof[(size_t)j * q * q + hom[pts[((size_t)j * q + l2) * q]]]; } while (l2 != l);
        if (l == 0 || len != ordh) { fprintf(stderr, "Homothetie nicht frei\n"); return 3; }
        memcpy(avail[1], avail[0], sizeof(uint64_t) * nvis);
        int *pp = pts + ((size_t)j * q + l) * q;
        for (int k = 0; k < q; k++) {
          int P = pp[k];
          if (cnt[P] == 1)
            for (int i = 0; i < nvis; i++)
              if (!used[i]) avail[1][i] &= ~(1ULL << lineof[(size_t)vis[i] * q * q + P]);
          cnt[P]++;
        }
        anz = 0; dfs(3, 1); summe += anz;
        for (int k = 0; k < q; k++) cnt[pp[k]]--;
      }
      (void)m; (void)kn;
      anz = summe * ordh;
    }
    printf("paar %d %d bahn %d boegen %lld knoten %lld\n", a, b, gr, anz, knoten);
    fflush(stdout);
  }
  return 0;
}
