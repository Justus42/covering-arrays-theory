/* Ziel-t-Entscheidung je Markierungsklasse; mit SYM=0 baumgleich zu staerke5_dd_maximum_p7/ziel41.c
   (identische Knotenzahlen), mit SYM=1 zusaetzlich Vorzeichennormierung an der Wurzel.
   Aufruf: z41f <typ> <t> < Klassenliste (Zeilen "klasse r vertreter f s ...")
   typ wie common.h (andre:<maske> | nearfield | datei:<pfad>). */
#include "z41f.h"
int main(int argc, char **argv) {
  if (argc < 3) { fprintf(stderr, "Aufruf: z41f <typ> <t>\n"); return 2; }
  if (getenv("SYM")) USE_SYM = atoi(getenv("SYM"));
  make_D(); for (int k = 0; k < nD; k++) Dinv[k] = minvm(DC[k]); fast_setup();
  Spread S = load_spread(argv[1]);
  int t = atoi(argv[2]);
  const char *name = getenv("NAME") ? getenv("NAME") : argv[1];
  char line[512]; long long tot = 0; int pos = 0, cnt = 0;
  while (fgets(line, sizeof line, stdin)) {
    int r, f, s;
    if (sscanf(line, "klasse %d vertreter %d %d", &r, &f, &s) != 3) continue;
    M2 A[64]; int n = marked_graphs(&S, f, s, A);
    if (n != 48) { puts("Markierungsfehler"); return 1; }
    setup_A(A, n); fast_setupA();
    for (int k = 0; k < nD; k++) ord[k] = k;
    uint64_t dom[64]; int open[64];
    for (int k = 0; k < nD; k++) { dom[k] = (1ULL << n) - 1; open[k] = k; }
    long long nn; int res = fdecide(t, dom, open, nD, 0, &nn);
    if (res == 1) { Edge E[64]; fsol_edges(E, t);
      if (!verify_witness(E, t)) { puts("FEHLER Zeuge"); return 1; }
      /* Format von pruefe_zeugen.py (staerke5_dd_maximum_p7), unabhaengige Pruefung in Python */
      printf("%s klasse %d marke (%d,%d): Untergrenze %d, Zeuge:", argv[1], r, f, s, t);
      for (int i = 0; i < t; i++) printf(" %d/%d", menc(DC[ord[E[i].d]]), menc(SA[E[i].a]));
      printf("\n"); }
    printf("%s klasse %d marke (%d,%d) ziel %d: %s, Knoten %lld\n", name, r, f, s, t, res ? "AUSWAHL" : "keine", nn);
    fflush(stdout); tot += nn; pos += res; cnt++;
  }
  printf("%s: %d Klassen, Ziel %d, positiv %d, Knoten %lld\n", name, cnt, t, pos, tot);
  return 0;
}
