/* Zerlegungsschranke: D-Klasse in Bloecke zerlegen, exaktes Maximum je Block (Russian Doll),
   DD-Maximum <= Summe der Blockmaxima (Einschraenkung einer Auswahl auf einen Block ist zulaessig).
   Aufruf: teile <typ> <blockgroesse> [verbose] < Klassenliste */
#include "ddmax.h"
#include <time.h>
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
int main(int argc, char **argv) {
  make_D();
  Spread S = load_spread(argv[1]);
  int bs = atoi(argv[2]), verb = argc > 3;
  char line[512]; int worst = 0;
  while (fgets(line, sizeof line, stdin)) {
  int r, f, s; if (sscanf(line, "klasse %d vertreter %d %d", &r, &f, &s) != 3) continue;
  M2 A[64]; int n = marked_graphs(&S, f, s, A); setup_A(A, n);
  double t0 = now(); int sum = 0; long long tot = 0;
  for (int st = 0; st < nD; st += bs) {
    int len = st + bs <= nD ? bs : nD - st;
    for (int q = 0; q < len; q++) ord[q] = st + q;
    npos = len; long long nn;
    int m = ddmax_full(&nn, verb);
    if (!verify_witness(bestsol, m)) { puts("FEHLER Zeuge"); return 1; }
    printf("  Block D[%d..%d]: Maximum %d, Knoten %lld\n", st, st + len - 1, m, nn); fprintf(stderr, "  %.1fs\n", now() - t0);
    fflush(stdout); sum += m; tot += nn;
  }
  printf("%s Marke (%d,%d) Bloecke %d: Schranke DD-Maximum <= %d, Knoten %lld\n", argv[1], f, s, bs, sum, tot); fprintf(stderr, "Zeit %.1fs\n", now() - t0);
  fflush(stdout); if (sum > worst) worst = sum;
  }
  printf("%s Bloecke %d: Schranke ueber alle Klassen DD-Maximum <= %d\n", argv[1], bs, worst);
  return 0;
}
