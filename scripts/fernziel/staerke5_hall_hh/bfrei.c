// bfrei: k-Boegen in PG(2,q), q = p^2, ohne Sekante durch die Baer-Teilgerade b = PG(1,p) auf l0 = {c = 0}.
// Normierung (Bericht, Abschnitt 4): V_inf = (0:1:0) in K; die uebrigen Punkte sind (m, f(m)) mit m in einer
// vorgegebenen Steigungsmenge M (Teilmenge von F_q \ F_p).  Bedingungen (= Lemma B1 aus STAERKE5_HALL_OPUS):
//   Bogen: keine drei (m,f(m)) kollinear;  b: f(m) != f(n), und der Fuss der Sekante auf l0 liegt nicht in F_p.
// Unabhaengig von rank1.c: anderer Koerper (Log-Tafeln, primitives x), Bitmengen-Bereiche, andere Normierung.
// Eingabe: 'p c0 c1 k' und k Steigungen (Kodierung a0 + a1*p, x^2 = -c1 x - c0, wie ff.py).
// Aufruf: bfrei exist [maxsol] [nodelimit]   alle Steigungen belegen, Loesungen zaehlen
//         bfrei max [nodelimit]               groesste Teilbelegung (Steigungen duerfen ausfallen), exakt
//         bfrei greedy iters seed             Zufallsgier mit Neustarts (heuristisch)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MQ 49
typedef uint64_t bs;
static int p, q, c0_, c1_, k, ms[MQ];
static int ADD[MQ][MQ], MUL[MQ][MQ], NEG[MQ], INV[MQ];
static bs PAIR[MQ][MQ][MQ];            // PAIR[i][v][j]: zulaessige Werte w an j neben (i,v)
static int sub(int a, int b) { return ADD[a][NEG[b]]; }
static int dv(int a, int b) { return MUL[a][INV[b]]; }
static void field(void) {
  int ex[MQ], lg[MQ]; int cur = 1;
  for (int i = 0; i < q - 1; i++) { ex[i] = cur; lg[cur] = i;
    int a0 = cur % p, a1 = cur / p;            // cur * x = a0 x + a1 x^2 = -a1 c0 + (a0 - a1 c1) x
    int r0 = ((-a1 * c0_) % p + p) % p, r1 = ((a0 - a1 * c1_) % p + p) % p; cur = r0 + r1 * p; }
  if (cur != 1) { fprintf(stderr, "x nicht primitiv\n"); exit(1); }
  for (int a = 0; a < q; a++) { NEG[a] = ((p - a % p) % p) + ((p - a / p) % p) * p;
    INV[a] = a ? ex[(q - 1 - lg[a]) % (q - 1)] : -1;
    for (int b = 0; b < q; b++) { ADD[a][b] = (a % p + b % p) % p + ((a / p + b / p) % p) * p;
      MUL[a][b] = (a && b) ? ex[(lg[a] + lg[b]) % (q - 1)] : 0; } }
}
static int pairok(int i, int v, int j, int w) {
  if (v == w) return 0;
  int x = sub(ms[i], dv(MUL[v][sub(ms[j], ms[i])], sub(w, v)));
  return x >= p;                               // x in F_p  <=>  a1 = 0  <=>  x < p
}
static int collval(int i, int v, int j, int w, int l) {
  return ADD[v][dv(MUL[sub(w, v)][sub(ms[l], ms[i])], sub(ms[j], ms[i]))];
}
// unabhaengige Nachpruefung einer (Teil-)Belegung, f[j] < 0 = ausgelassen
static int fullcheck(const int *f) {
  for (int i = 0; i < k; i++) if (f[i] >= 0) for (int j = i + 1; j < k; j++) if (f[j] >= 0) {
    if (f[i] == f[j]) return 0;
    for (int r = 0; r < p; r++) { // f_i/(m_i - r) == f_j/(m_j - r) ?
      if (MUL[f[i]][sub(ms[j], r)] == MUL[f[j]][sub(ms[i], r)]) return 0; }
    for (int l = j + 1; l < k; l++) if (f[l] >= 0) { // det der drei Punkte (m,f,1)
      int d = sub(MUL[sub(ms[j], ms[i])][sub(f[l], f[i])], MUL[sub(ms[l], ms[i])][sub(f[j], f[i])]);
      if (d == 0) return 0; } }
  return 1;
}
static int f[MQ]; static bs dom[MQ + 1][MQ];
static unsigned long long nodes, sols, maxsol, lim; static int stop, best, bestf[MQ];
static int pc(bs x) { return __builtin_popcountll(x); }
static int assign(int L, int i, int v) {  // dom[L] -> dom[L+1]; 0 bei Leerung (nur im exist-Modus relevant)
  memcpy(dom[L + 1], dom[L], sizeof(dom[0])); f[i] = v; int ok = 1;
  for (int j = 0; j < k; j++) if (f[j] < 0 && j != i) {
    bs d = dom[L + 1][j] & PAIR[i][v][j];
    for (int l = 0; l < k; l++) if (f[l] >= 0 && l != i && l != j) d &= ~((bs)1 << collval(i, v, l, f[l], j));
    dom[L + 1][j] = d; if (!d) ok = 0; }
  return ok;
}
static void dfs_exist(int L, int depth) {
  if (stop) return; nodes++; if (lim && nodes > lim) { stop = 2; return; }
  if (depth == k) { if (!fullcheck(f)) { printf("FEHLER: Loesung verletzt Bedingungen\n"); exit(2); }
    sols++; if (sols <= 2) { printf("loesung"); for (int j = 0; j < k; j++) printf(" %d", f[j]); printf("\n"); }
    if (sols >= maxsol) stop = 1; return; }
  int b = -1, bc = 99; for (int j = 0; j < k; j++) if (f[j] < 0 && pc(dom[L][j]) < bc) { bc = pc(dom[L][j]); b = j; }
  for (int v = 0; v < q; v++) if (dom[L][b] >> v & 1) {
    if (depth == 0 && v > 1) break;            // Skalierung c -> a c: erster Wert 0 oder 1
    if (assign(L, b, v)) dfs_exist(L + 1, depth + 1);
    f[b] = -1; if (stop) return; }
}
static int skipd[MQ];
static void dfs_max(int L, int idx, int cnt, int norm) {
  if (stop) return; nodes++; if (lim && nodes > lim) { stop = 2; return; }
  int rest = 0; for (int j = idx; j < k; j++) if (dom[L][j]) rest++;
  if (cnt + rest <= best) return;
  if (idx == k) { if (!fullcheck(f)) { printf("FEHLER\n"); exit(2); }
    best = cnt; memcpy(bestf, f, sizeof(f)); return; }
  bs d = dom[L][idx];
  for (int v = 0; v < q; v++) if (d >> v & 1) {
    if (!norm && v > 1) break;
    assign(L, idx, v); dfs_max(L + 1, idx + 1, cnt + 1, 1); f[idx] = -1; if (stop) return; }
  // Steigung idx auslassen
  memcpy(dom[L + 1], dom[L], sizeof(dom[0])); dom[L + 1][idx] = 0; skipd[idx] = 1;
  dfs_max(L + 1, idx + 1, cnt, norm); skipd[idx] = 0;
}
static unsigned long long rs = 1;
static unsigned rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (unsigned)(rs >> 11); }
int main(int argc, char **argv) {
  if (argc < 2) return 1;
  if (scanf("%d %d %d %d", &p, &c0_, &c1_, &k) != 4) return 1; q = p * p; field();
  for (int j = 0; j < k; j++) { if (scanf("%d", &ms[j]) != 1) return 1; if (ms[j] < p) return 3; f[j] = -1; }
  for (int i = 0; i < k; i++) for (int v = 0; v < q; v++) for (int j = 0; j < k; j++) {
    bs m = 0; if (j != i) for (int w = 0; w < q; w++) if (pairok(i, v, j, w)) m |= (bs)1 << w; PAIR[i][v][j] = m; }
  bs all = (q == 64) ? ~(bs)0 : (((bs)1 << q) - 1);
  for (int j = 0; j < k; j++) dom[0][j] = all;
  if (!strcmp(argv[1], "exist")) {
    maxsol = argc > 2 ? atoll(argv[2]) : 1; lim = argc > 3 ? atoll(argv[3]) : 0;
    dfs_exist(0, 0);
    printf("p=%d k=%d (Bogen %d Punkte): sols=%llu nodes=%llu status=%s\n", p, k, k + 1, sols, nodes,
           stop == 2 ? "limit" : (stop == 1 ? "gestoppt" : "vollstaendig"));
  } else if (!strcmp(argv[1], "max")) {
    lim = argc > 2 ? atoll(argv[2]) : 0; best = 0;
    dfs_max(0, 0, 0, 0);
    printf("p=%d Steigungen=%d: groesster Bogen %d Punkte (mit V_inf), nodes=%llu status=%s\n", p, k, best + 1,
           nodes, stop == 2 ? "limit (untere Schranke)" : "vollstaendig");
  } else {
    int iters = atoi(argv[2]); rs = 88172645463325252ULL ^ (unsigned long long)atoll(argv[3]) * 2654435761ULL;
    int ord[MQ]; best = 0;
    for (int it = 0; it < iters; it++) {
      for (int j = 0; j < k; j++) { ord[j] = j; f[j] = -1; dom[0][j] = all; }
      for (int j = k - 1; j > 0; j--) { int r = rnd() % (j + 1), t = ord[j]; ord[j] = ord[r]; ord[r] = t; }
      int L = 0, cnt = 0;
      for (int s = 0; s < k; s++) { int i = ord[s]; bs d = dom[L][i]; if (!d) continue;
        // Wert mit den meisten verbleibenden Moeglichkeiten unter 3 Zufallskandidaten
        int bv = -1, bscore = -1;
        for (int tr = 0; tr < 3; tr++) { int c = pc(d), r = rnd() % c, v = -1;
          for (int w = 0; w < q; w++) if (d >> w & 1) { if (r-- == 0) { v = w; break; } }
          assign(L, i, v); int sc = 0; for (int j = 0; j < k; j++) if (f[j] < 0 && dom[L + 1][j]) sc += pc(dom[L + 1][j]);
          f[i] = -1; if (sc > bscore) { bscore = sc; bv = v; } }
        assign(L, i, bv); L++; cnt++; }
      if (!fullcheck(f)) { printf("FEHLER\n"); return 2; }
      if (cnt > best) { best = cnt; memcpy(bestf, f, sizeof(f)); }
    }
    printf("p=%d Steigungen=%d: groesster gefundener Bogen %d Punkte (heuristisch, %d Laeufe)\n", p, k, best + 1, iters);
  }
  return 0;
}
