// Zaehlt fuer jeden Typvertreter C1 die 17er-Packungen C2, die mit C1 in einer
// Faerbung vorkommen koennen (keine gemeinsamen Tripel, Reste kantendisjunkt).
#include "lib17.hpp"
#include <cstdlib>
int main(int argc, char **argv) {
  Geo G(11);
  auto D = read_packings(argv[1]);
  auto A = all17(G, D);
  printf("beschriftete 17er-Packungen: %zu\n", A.size());
  for (int r = 2; r < argc; r++) {
    int row = atoi(argv[r]);
    Pack17 C1 = A[row];
    long long c = 0;
    for (auto &P : A) c += !inter(P.tri, C1.tri) && !(P.leave & C1.leave);
    printf("C1 = Zeile %d: vertraegliche C2 = %lld\n", row, c);
  }
}
