/* Messung 3: K7.1-Suchbaum (exakte Überdeckung der zulässigen 3-Muster durch Kandidaten) mit
   dynamischem Orbital-Fixing nach van Doornmalen & Hojny (2024), ungetraut, außerhalb von Lean.

   Suchregel wie lean_export/export.py `ec_np` und mk_segp.py: Muster (zulässig, ungetroffen) mit den
   wenigsten verfügbaren Treffern, bei Gleichstand kleinste Muster-ID; Kinder = alle verfügbaren Treffer,
   aufsteigend. Ein Knoten = ein Record des Checkers (auch Blätter ohne Kinder).

   Orbital-Fixing bis Tiefe D (Knoten der Tiefe d < D): G_d = punktweiser Stabilisator der gewählten
   Wörter u_1..u_d in Aut(X) (Elementliste). Ist der Teilbaum von Kind c abgeschlossen (widerlegt), wird
   die ganze Bahn G_d·c für die restlichen Geschwister und deren Teilbäume auf 0 gesetzt. Zeuge je
   genulltem Wort v: ein g in G_d mit g(c) = v. D = 0: ohne Symmetrie.
   Gültigkeit (Skizze): G_d fixiert u_1..u_d und bildet jede bis dahin genullte Menge auf sich ab
   (sie ist Vereinigung von G_{d'}-Bahnen mit d' <= d und G_d <= G_{d'}); also bildet g^{-1} eine
   Überdeckung T ⊇ {u_1..u_d} ∪ {v} mit T ∩ Z = ∅ auf eine mit c ab, die der Teilbaum von c ausschließt.

   Umgebung: OF_SEL=dyn|stable (Musterwahl), OF_MODE=skip (nur Geschwister überspringen) | today (Wurzel wie
   heute: Muster p0 und Vertreter aus der ROOT-Zeile, sonst ohne Symmetrie; D wird 0).
   Aufruf: ofix EINGABE D [ZEUGENLOG|-] [KNOTENGRENZE]
   Ausgabe: Knoten, Lösungen, Nullungen je Tiefe, übersprungene Kinder, Laufzeit. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define NPAT 20
static int N, NP, NG, D;
static int SKIPONLY = 0;
static int TODAY = 0;         /* OF_MODE=today: Wurzel wie heute (sym.py): Muster p0, nur Vertreter, sonst ohne Symmetrie */
static int ROOTP = -1, NREP = 0, *REPS;      /* OF_MODE=skip: Bahn nur unter den Geschwistern überspringen, nicht in Teilbäumen nullen */
static char *skipmark;
static int STABLE = 0;        /* OF_SEL=stable: Musterwahl nach Zählern ohne Nullungen (Baum ⊆ Baum ohne Symmetrie), Nullmuster zuerst */
static char *avail0; static int *cnt0;
static int (*W)[6];           /* Kandidatenwörter */
static int (*PID)[NPAT];      /* Muster je Kandidat */
static char *adm;
static int (*CM)[6], (*SM)[6][9];
static int *hstart, *hlist;   /* Treffer je Muster (CSR) */
static int *idx;              /* Code (Basis 9) -> Kandidat oder -1 */
static char *avail, *hit;
static int *cnt;
static long long nodes = 0, sols = 0, zeroed[64], skipped[64], nodes_at[64], limit = -1;
static int path[1024];
static long long gsum[64], gnodes[64];   /* Summe |G_d| und Knotenzahl mit |G_d| > 1 je Tiefe */
static FILE *wlog = NULL;
static int *ustack; static int usp = 0;   /* Undo-Stapel: entfernte Kandidaten */
static int *pstack; static int psp = 0;   /* Undo-Stapel: getroffene Muster */

static int apply(int g, int u) {
  int w[6];
  for (int i = 0; i < 6; i++) w[CM[g][i]] = SM[g][i][W[u][i]];
  int e = 0;
  for (int j = 5; j >= 0; j--) e = e * 9 + w[j];
  return idx[e];
}
/* Undo-Eintrag 2v+1: Konflikt (avail0/cnt0, dazu avail/cnt falls noch verfügbar: Bit in zflag); 2v: Nullung (nur avail/cnt) */
static char *zflag;
static void removec(int v) { avail[v] = 0; for (int a = 0; a < NPAT; a++) cnt[PID[v][a]]--; ustack[usp++] = 2 * v; }
static void removeconf(int v) { avail0[v] = 0; for (int a = 0; a < NPAT; a++) cnt0[PID[v][a]]--;
  zflag[v] = avail[v]; if (avail[v]) { avail[v] = 0; for (int a = 0; a < NPAT; a++) cnt[PID[v][a]]--; } ustack[usp++] = 2 * v + 1; }
static void restore_to(int m) { while (usp > m) { int x = ustack[--usp], v = x >> 1;
  if (x & 1) { avail0[v] = 1; for (int a = 0; a < NPAT; a++) cnt0[PID[v][a]]++; if (!zflag[v]) continue; }
  avail[v] = 1; for (int a = 0; a < NPAT; a++) cnt[PID[v][a]]++; } }

static void node(int depth, int *G, int ng) {
  nodes++; nodes_at[depth < 63 ? depth : 63]++;
  if (depth < 64 && ng > 1) { gsum[depth] += ng; gnodes[depth]++; }
  if (limit > 0 && nodes > limit) { fprintf(stderr, "Knotengrenze erreicht\n"); printf("ABBRUCH nodes>%lld\n", limit); exit(2); }
  int best = -1, bc = 1 << 30;
  if (TODAY && depth == 0) best = ROOTP, bc = cnt[ROOTP];
  else if (!STABLE) { for (int p = 0; p < NP; p++) if (adm[p] && !hit[p] && cnt[p] < bc) { bc = cnt[p]; best = p; if (!bc) break; } }
  else {
    for (int p = 0; p < NP; p++) if (adm[p] && !hit[p] && cnt[p] == 0) { best = p; bc = 0; break; }
    if (best < 0) for (int p = 0; p < NP; p++) if (adm[p] && !hit[p] && cnt0[p] < bc) { bc = cnt0[p]; best = p; }
  }
  if (best < 0) { sols++; return; }
  int nch = 0, *ch = malloc(sizeof(int) * (bc + 1));
  if (TODAY && depth == 0) { free(ch); ch = malloc(sizeof(int) * (NREP + 1)); for (int i = 0; i < NREP; i++) ch[nch++] = REPS[i]; }
  else for (int h = hstart[best]; h < hstart[best + 1]; h++) if (avail[hlist[h]]) ch[nch++] = hlist[h];
  int zmark = usp;                 /* Nullungen dieses Knotens */
  int *G2 = NULL;
  if (depth < D && ng > 1) G2 = malloc(sizeof(int) * ng);
  for (int i = 0; i < nch; i++) {
    int c = ch[i];
    if (!avail[c] || (depth < D && skipmark[c] == depth + 1)) { skipped[depth < 63 ? depth : 63]++; continue; }
    int m = usp, pm = psp;
    /* c wählen: alle verfügbaren Wörter mit >= 3 Übereinstimmungen (gemeinsames Muster) entfernen */
    for (int a = 0; a < NPAT; a++) {
      int p = PID[c][a];
      for (int h = hstart[p]; h < hstart[p + 1]; h++) if (avail0[hlist[h]]) removeconf(hlist[h]);
      if (!hit[p]) { hit[p] = 1; pstack[psp++] = p; }
    }
    int ng2 = 0;
    if (depth + 1 < D && ng > 1) for (int j = 0; j < ng; j++) if (apply(G[j], c) == c) G2[ng2++] = G[j];
    if (depth < 1024) path[depth] = c;
    node(depth + 1, G2, ng2);
    restore_to(m);
    while (psp > pm) hit[pstack[--psp]] = 0;
    if (depth < D && ng > 1 && i + 1 < nch)
      for (int j = 0; j < ng; j++) {
        int v = apply(G[j], c);
        if (v >= 0 && SKIPONLY && !skipmark[v]) { skipmark[v] = depth + 1; zeroed[depth]++;
          if (wlog) { fprintf(wlog, "%d", depth); for (int d = 0; d < depth; d++) fprintf(wlog, " %d", path[d]); fprintf(wlog, " | %d %d %d\n", c, v, G[j]); } }
        else if (v >= 0 && !SKIPONLY && avail[v]) {
          removec(v); zeroed[depth]++;
          if (wlog) { fprintf(wlog, "%d", depth); for (int d = 0; d < depth; d++) fprintf(wlog, " %d", path[d]); fprintf(wlog, " | %d %d %d\n", c, v, G[j]); }
        }
      }
  }
  restore_to(zmark);
  if (SKIPONLY && depth < D) for (int i = 0; i < nch; i++) for (int j = 0; j < ng; j++) { int v = apply(G[j], ch[i]); if (v >= 0 && skipmark[v] == depth + 1) skipmark[v] = 0; }
  free(ch); free(G2);
}

int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "ofix EINGABE D [ZEUGENLOG|-] [KNOTENGRENZE]\n"); return 1; }
  FILE *f = fopen(argv[1], "r"); D = atoi(argv[2]);
  if (argc > 3 && strcmp(argv[3], "-")) wlog = fopen(argv[3], "w");
  if (argc > 4) limit = atoll(argv[4]);
  if (getenv("OF_SEL") && !strcmp(getenv("OF_SEL"), "stable")) STABLE = 1;
  if (getenv("OF_MODE") && !strcmp(getenv("OF_MODE"), "skip")) SKIPONLY = 1;
  if (getenv("OF_MODE") && !strcmp(getenv("OF_MODE"), "today")) { TODAY = 1; D = 0; }
  if (fscanf(f, "%d %d %d", &N, &NP, &NG) != 3) return 1;
  W = malloc(sizeof(*W) * N); PID = malloc(sizeof(*PID) * N); adm = malloc(NP + 1);
  CM = malloc(sizeof(*CM) * NG); SM = malloc(sizeof(*SM) * NG);
  for (int u = 0; u < N; u++) for (int j = 0; j < 6; j++) if (fscanf(f, "%d", &W[u][j]) != 1) return 1;
  for (int u = 0; u < N; u++) for (int a = 0; a < NPAT; a++) if (fscanf(f, "%d", &PID[u][a]) != 1) return 1;
  if (fscanf(f, "%s", adm) != 1) return 1;
  for (int p = 0; p < NP; p++) adm[p] -= '0';
  for (int g = 0; g < NG; g++) { for (int i = 0; i < 6; i++) if (fscanf(f, "%d", &CM[g][i]) != 1) return 1;
    for (int i = 0; i < 6; i++) for (int s = 0; s < 9; s++) if (fscanf(f, "%d", &SM[g][i][s]) != 1) return 1; }
  char tag[8];
  if (fscanf(f, "%7s %d %d", tag, &ROOTP, &NREP) == 3) { REPS = malloc(sizeof(int) * NREP); for (int i = 0; i < NREP; i++) if (fscanf(f, "%d", &REPS[i]) != 1) return 1; }
  fclose(f);
  if (TODAY && ROOTP < 0) { fprintf(stderr, "keine ROOT-Zeile\n"); return 1; }
  idx = malloc(sizeof(int) * 531441); for (int e = 0; e < 531441; e++) idx[e] = -1;
  for (int u = 0; u < N; u++) { int e = 0; for (int j = 5; j >= 0; j--) e = e * 9 + W[u][j]; idx[e] = u; }
  cnt = calloc(NP, sizeof(int)); skipmark = calloc(N, 1); cnt0 = calloc(NP, sizeof(int)); zflag = calloc(N, 1); avail0 = malloc(N); memset(avail0, 1, N); hit = calloc(NP, 1); avail = malloc(N); memset(avail, 1, N);
  for (int u = 0; u < N; u++) for (int a = 0; a < NPAT; a++) { cnt[PID[u][a]]++; cnt0[PID[u][a]]++; }
  hstart = calloc(NP + 1, sizeof(int)); hlist = malloc(sizeof(int) * N * NPAT);
  for (int p = 0; p < NP; p++) hstart[p + 1] = hstart[p] + cnt[p];
  int *fill = calloc(NP, sizeof(int));
  for (int u = 0; u < N; u++) for (int a = 0; a < NPAT; a++) { int p = PID[u][a]; hlist[hstart[p] + fill[p]++] = u; }
  ustack = malloc(sizeof(int) * (2 * N + 16));   /* ein Wort höchstens einmal genullt und einmal per Konflikt entfernt */ pstack = malloc(sizeof(int) * (NP + 16));
  /* Gruppe: jedes Element muss Kandidaten auf Kandidaten abbilden */
  for (int g = 0; g < NG; g++) for (int u = 0; u < N; u++) if (apply(g, u) < 0) { fprintf(stderr, "Element %d bildet Kandidat %d nicht ab\n", g, u); return 1; }
  int *G = malloc(sizeof(int) * NG); for (int g = 0; g < NG; g++) G[g] = g;
  clock_t t0 = clock();
  node(0, G, D > 0 ? NG : 0);
  double sec = (double)(clock() - t0) / CLOCKS_PER_SEC;
  long long z = 0, s = 0; for (int d = 0; d < 64; d++) { z += zeroed[d]; s += skipped[d]; }
  printf("%sN=%d |Aut|=%d D=%d nodes=%lld solutions=%lld zeroed=%lld skipped=%lld time=%.1fs\n", TODAY ? "[today] " : SKIPONLY ? "[skip] " : STABLE ? "[stable] " : "", N, NG, D, nodes, sols, z, s, sec);
  printf("  nodes by depth:"); for (int d = 0; d < 12; d++) printf(" %lld", nodes_at[d]); printf("\n");
  printf("  zeroed by depth:"); for (int d = 0; d < (D < 8 ? D : 8); d++) printf(" %lld", zeroed[d]); printf("\n");
  printf("  nodes with |G_d|>1 by depth (mean |G_d|):"); for (int d = 0; d < (D < 8 ? D : 8); d++) printf(" %lld(%.1f)", gnodes[d], gnodes[d] ? (double)gsum[d] / gnodes[d] : 0.0); printf("\n");
  if (wlog) fclose(wlog);
  return 0;
}
