/* Vollstaendiger Einzelnachbartest (Ziel t) fuer eine Liste markierter Klassen.
   Aufruf: schranke41 <typ> <t> < Klassenliste (Zeilen "klasse r vertreter f s ...")
   Ausgabe je Klasse: 0 = keine Auswahl der Groesse t (sicher), 1 = gefunden (6x6-geprueft). */
#include "decide.h"
int main(int argc, char **argv) {
  make_D();
  Spread S = load_spread(argv[1]);
  int t = atoi(argv[2]);
  char line[512]; long long tot = 0; int pos = 0, cnt = 0;
  while (fgets(line, sizeof line, stdin)) {
    int r, f, s;
    if (sscanf(line, "klasse %d vertreter %d %d", &r, &f, &s) != 3) continue;
    M2 A[64]; int n = marked_graphs(&S, f, s, A); setup_A(A, n);
    for (int k = 0; k < nD; k++) ord[k] = k;
    uint64_t dom[64]; int open[64];
    for (int k = 0; k < nD; k++) { dom[k] = (1ULL << n) - 1; open[k] = k; }
    long long nn; int res = decide_t(t, dom, open, nD, 0, &nn);
    if (res == 1 && !verify_witness(dsol, t)) { puts("FEHLER Zeuge"); return 1; }
    printf("%s klasse %d marke (%d,%d) ziel %d: %s, Knoten %lld\n", argv[1], r, f, s, t, res ? "AUSWAHL" : "keine", nn);
    fflush(stdout); tot += nn; pos += res; cnt++;
  }
  printf("%s: %d Klassen, Ziel %d, positiv %d, Knoten %lld\n", argv[1], cnt, t, pos, tot);
  return 0;
}
